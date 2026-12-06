"""scripts/ops/sync_local_skills_overlay.py -- Generate machine-local ICM skill overlay.

Discovers deduplicated user-scope skills across ~/.agents/skills, ~/.gemini/config/skills,
~/.gemini/skills, ~/.gemini/antigravity/skills, ~/.claude/skills, ~/.codex/skills, and
calibrated enabled Marketplace plugins in ~/.gemini/config/plugins, skipping any skill
already versioned in Site/skills_library/index.json or retired in skills_denylist.json,
and writes the overlay to ~/.gemini/config/icm_skills_overlay.json.
"""

from __future__ import annotations

import contextlib
import json
from pathlib import Path
import re

import yaml

from utils.text import enforce_pure_ascii

SITE_ROOT = Path(__file__).resolve().parents[2]
_GEMINI_DIR = Path.home() / ".gemini"
BASE_INDEX_PATH = SITE_ROOT / "skills_library" / "index.json"
DEFAULT_OUTPUT_PATH = _GEMINI_DIR / "config" / "icm_skills_overlay.json"
CONFIG_JSON_PATH = _GEMINI_DIR / "config" / "config.json"
PLUGINS_ROOT = _GEMINI_DIR / "config" / "plugins"
DENYLIST_PATH = _GEMINI_DIR / "config" / "skills_denylist.json"

_CHARS_PER_TOKEN = 4

_USER_SKILL_ROOTS: tuple[Path, ...] = (
    Path.home() / ".agents" / "skills",
    _GEMINI_DIR / "config" / "skills",
    _GEMINI_DIR / "skills",
    _GEMINI_DIR / "antigravity" / "skills",
    Path.home() / ".claude" / "skills",
    Path.home() / ".codex" / "skills",
)

_EGM_DOMAIN_ID = "egm-document-engineering"
_CHICO_DOMAIN_ID = "chico-masterpiece-sota"
_GENERAL_DOMAIN_ID = "user-scope-general"
_AI_CLOUD_DOMAIN_ID = "ai-and-cloud-platforms"
_WORKSPACE_DOMAIN_ID = "google-workspace-ops"
_N8N_DOMAIN_ID = "n8n-automation"
_KW_GOOGLE_DOCS = "google docs"

_STATIC_DOMAIN_ASSIGNMENTS: dict[str, tuple[str, dict[str, int]]] = {
    "frontend-design": ("browser-and-ui-design", {"frontend": 5, "design": 4, "ui": 3, "css": 3}),
    "playwright": ("browser-and-ui-design", {"playwright": 5, "browser": 4, "e2e": 3}),
    "debug-live": (
        "runtime-and-credentials",
        {
            "debug live": 6,
            "live debug": 6,
            "debugmcp": 6,
            "breakpoint": 6,
            "traceback": 5,
            "exception": 4,
            "crash": 5,
            "hang": 4,
            "runtime bug": 5,
        },
    ),
    "shared-mcp-gateway": (
        "runtime-and-credentials",
        {
            "mcp gateway": 6,
            "8933": 6,
            "8931": 5,
            "mcp-proxy": 5,
            "connection refused": 4,
            "gateway": 4,
        },
    ),
    "sota-tactical-orchestrator-nanostack": (
        "runtime-and-credentials",
        {"nanostack": 5, "tactical orchestrator": 5, "sota": 3},
    ),
    "test-driven-development": (
        "engineering-and-quality",
        {"tdd": 6, "test-driven": 6, "red-green": 5, "unit test": 4, "failing test": 5},
    ),
    "using-git-worktrees": (
        "engineering-and-quality",
        {"worktree": 6, "git worktree": 6, "branch isolation": 5},
    ),
    "verification-before-completion": (
        "engineering-and-quality",
        {"verification": 5, "before completion": 6, "evidencia": 4},
    ),
    "nexo-sql-studio": ("data-and-knowledge", {"nexo": 5, "sql": 4, "studio": 3, "database": 3}),
    "escada-tratamento-outsiders": (
        "governance-and-handoff",
        {"escada": 5, "outsiders": 5, "arquivar": 4, "excluir": 3},
    ),
    "raphael-vitoi-gpt": (
        "pmev-and-quant",
        {
            "raphael-vitoi-gpt": 6,
            "educador raphael vitoi": 6,
            "toy game": 5,
            "aula icm": 5,
            "bubble factor": 4,
            "risk advantage": 4,
            "hrc pro": 4,
            "gto wizard": 4,
            "late registration": 4,
            "coaching poker": 4,
            "multiway": 4,
            "hu": 3,
            "nlhe": 4,
            "revisao de mao": 5,
        },
    ),
    "raphael-vitoi-sota": (
        _CHICO_DOMAIN_ID,
        {
            "raphael-vitoi-sota": 6,
            "masterpiece": 5,
            "poker racional": 5,
            "smart mda": 5,
            "deepstack": 4,
            "parceria formal": 5,
            "palacio mental": 5,
            "user_id_vip1": 6,
            "piosolver": 4,
            "simple postflop": 4,
            "mlops": 4,
            "cad": 4,
            "apa": 3,
            "mla": 3,
        },
    ),
}

_PLUGIN_DOMAIN_ASSIGNMENTS: dict[str, tuple[str, dict[str, int]]] = {
    "gemini-api-dev": (
        _AI_CLOUD_DOMAIN_ID,
        {
            "gemini": 5,
            "gemini api": 6,
            "google-genai": 6,
            "structured output": 5,
            "function calling": 4,
            "multimodal": 4,
            "gemini-api-dev": 6,
        },
    ),
    "gcloud": (
        _AI_CLOUD_DOMAIN_ID,
        {"gcloud": 6, "cloud run": 5, "gcp": 4, "deploy": 3},
    ),
    "google-cloud-recipe-auth": (
        _AI_CLOUD_DOMAIN_ID,
        {"iam": 5, "adc": 6, "application default credentials": 6, "oauth": 4},
    ),
    "retrieving-developer-knowledge": (
        _AI_CLOUD_DOMAIN_ID,
        {"developer knowledge": 6, _KW_GOOGLE_DOCS: 4, "official documentation": 4},
    ),
    "google-antigravity-sdk": (
        _AI_CLOUD_DOMAIN_ID,
        {"antigravity sdk": 6, "agy sdk": 6, "google-antigravity-sdk": 6},
    ),
    "modern-web-guidance": (
        "browser-and-ui-design",
        {
            "modern web": 6,
            "modern-web-guidance": 6,
            "popover": 5,
            "view transitions": 5,
            "css": 4,
            "html": 4,
            "accessibility": 4,
        },
    ),
    "code-review": (
        "engineering-and-quality",
        {"code review": 6, "coderabbit": 6, "pr review": 5, "diff": 3},
    ),
    "coderabbit-secure": (
        "engineering-and-quality",
        {"deep scan": 6, "security findings": 6, "coderabbit-secure": 6, "secrets": 4},
    ),
    "autofix": (
        "engineering-and-quality",
        {"autofix": 6, "review thread": 5, "coderabbit": 4},
    ),
    "tavily-search": (
        "data-and-knowledge",
        {"tavily": 6, "tavily-search": 6, "web search": 4, "current facts": 4},
    ),
    "tavily-research": (
        "data-and-knowledge",
        {"tavily-research": 6, "deep research": 5, "literature": 4},
    ),
    "gmail": (_WORKSPACE_DOMAIN_ID, {"gmail": 6, "email": 5, "inbox": 5}),
    "gdrive": (_WORKSPACE_DOMAIN_ID, {"gdrive": 6, "google drive": 6, "drive": 4}),
    "gcalendar": (_WORKSPACE_DOMAIN_ID, {"gcalendar": 6, "google calendar": 6, "agenda": 5, "calendar": 5}),
    "gdocs": (_WORKSPACE_DOMAIN_ID, {"gdocs": 6, _KW_GOOGLE_DOCS: 6, "docs.google.com": 5}),
    "gsheets": (_WORKSPACE_DOMAIN_ID, {"gsheets": 6, "google sheets": 6, "spreadsheet": 5, "planilha": 5}),
    "gslides": (_WORKSPACE_DOMAIN_ID, {"gslides": 6, "google slides": 6, "slides": 5}),
    "using-n8n-skills-official": (_N8N_DOMAIN_ID, {"n8n": 6, "n8n workflow": 6, "n8n agent": 5}),
}

_STOPWORDS = frozenset({"para", "with", "this", "that", "from", "when", "used", "onde", "como", "mais", "entre"})
_YAML_BLOCK_MARKERS = frozenset({">-", ">", "|", "|-"})


def _extract_frontmatter_lines(text: str) -> list[str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return []
    for idx, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return lines[1:idx]
    return []


def _clean_scalar(raw: object) -> str:
    return " ".join(str(raw).split()) if raw is not None else ""


def _parse_frontmatter_yaml(fm_lines: list[str]) -> tuple[str, str]:
    if not fm_lines:
        return "", ""
    try:
        parsed = yaml.safe_load("\n".join(fm_lines))
    except yaml.YAMLError:
        return "", ""
    if not isinstance(parsed, dict):
        return "", ""
    return _clean_scalar(parsed.get("name")), _clean_scalar(parsed.get("description"))


def _parse_frontmatter_lines_fallback(fm_lines: list[str]) -> tuple[str, str]:
    extracted: dict[str, str] = {}
    for line in fm_lines:
        key, sep, value = line.partition(":")
        if not sep:
            continue
        norm_key = key.strip().lower()
        clean_val = value.strip().strip("'\"")
        if norm_key in ("name", "description") and clean_val and clean_val not in _YAML_BLOCK_MARKERS:
            extracted.setdefault(norm_key, clean_val)
    return extracted.get("name", ""), extracted.get("description", "")


def _parse_frontmatter(skill_md: Path) -> tuple[str, str]:
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    fm_lines = _extract_frontmatter_lines(text)
    name, desc = _parse_frontmatter_yaml(fm_lines)
    if not name or not desc:
        fb_name, fb_desc = _parse_frontmatter_lines_fallback(fm_lines)
        name = name or fb_name
        desc = desc or fb_desc
    return (
        enforce_pure_ascii(name or skill_md.parent.name),
        enforce_pure_ascii(desc or f"User-scope skill {skill_md.parent.name}"),
    )


def _derive_keywords(skill_id: str, description: str) -> dict[str, int]:
    keywords: dict[str, int] = {skill_id.lower(): 5}
    for part in skill_id.lower().split("-"):
        if len(part) >= 4 and part not in _STOPWORDS:
            keywords.setdefault(part, 2)
    tokens = re.findall(r"[a-z0-9_]{4,}", description.lower())
    for tok in tokens[:8]:
        if tok not in _STOPWORDS:
            keywords.setdefault(tok, 1)
    return keywords


def _classify_user_skill(skill_id: str, description: str) -> tuple[str, dict[str, int]]:
    if skill_id.startswith("egm-"):
        kw = _derive_keywords(skill_id, description)
        kw.update({"egm": 5, "document": 3, "review": 2})
        return _EGM_DOMAIN_ID, kw
    if skill_id in _STATIC_DOMAIN_ASSIGNMENTS:
        return _STATIC_DOMAIN_ASSIGNMENTS[skill_id]
    if skill_id in _PLUGIN_DOMAIN_ASSIGNMENTS:
        return _PLUGIN_DOMAIN_ASSIGNMENTS[skill_id]
    return _GENERAL_DOMAIN_ID, _derive_keywords(skill_id, description)


def _load_denylist_retired() -> tuple[set[str], dict[str, set[str]], set[str]]:
    if not DENYLIST_PATH.is_file():
        return set(), {}, set()
    try:
        data = json.loads(DENYLIST_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return set(), {}, set()
    retired = {str(x) for x in data.get("retired_skills", [])}
    disabled_plugins = {str(x) for x in data.get("disabled_plugins", [])}
    plugin_deny = {
        str(k): {str(s) for s in v} for k, v in (data.get("plugin_skill_denylist") or {}).items() if isinstance(v, list)
    }
    return retired, plugin_deny, disabled_plugins


def _discover_user_skills(
    roots: tuple[Path, ...],
    base_skills: set[str],
    retired: set[str],
) -> dict[str, Path]:
    discovered: dict[str, Path] = {}
    for root in roots:
        if not root.is_dir():
            continue
        for entry in sorted(root.iterdir()):
            if not entry.is_dir() or entry.name.startswith("."):
                continue
            skill_md = entry / "SKILL.md"
            if skill_md.is_file() and entry.name not in base_skills and entry.name not in retired:
                discovered.setdefault(entry.name, skill_md)
    return discovered


def _load_config_plugins() -> dict[str, object]:
    if not CONFIG_JSON_PATH.is_file():
        return {}
    try:
        raw = json.loads(CONFIG_JSON_PATH.read_text(encoding="utf-8")).get("plugins", {})
    except (OSError, json.JSONDecodeError):
        return {}
    return raw if isinstance(raw, dict) else {}


def _is_plugin_enabled(pdir: Path, cfg_plugins: dict[str, object]) -> bool:
    entry = cfg_plugins.get(pdir.name, {})
    entry_dict = entry if isinstance(entry, dict) else {}
    pj_disabled = False
    pj = pdir / "plugin.json"
    if pj.is_file():
        with contextlib.suppress(OSError, json.JSONDecodeError):
            pj_disabled = bool(json.loads(pj.read_text(encoding="utf-8")).get("disabled", False))
    return bool(entry_dict.get("enabled", not pj_disabled))


def _collect_plugin_skills(
    pdir: Path,
    base_skills: set[str],
    retired: set[str],
    pdeny: set[str],
) -> list[tuple[str, Path]]:
    sroot = pdir / "skills"
    if not sroot.is_dir():
        return []
    found: list[tuple[str, Path]] = []
    for skill_md in sorted(sroot.rglob("SKILL.md")):
        sid = skill_md.parent.name
        if sid in base_skills or sid in retired or sid in pdeny:
            continue
        if sid in _PLUGIN_DOMAIN_ASSIGNMENTS:
            found.append((sid, skill_md))
    return found


def _discover_enabled_plugin_skills(
    base_skills: set[str],
    retired: set[str],
    plugin_deny: dict[str, set[str]],
    disabled_plugins: set[str],
) -> dict[str, Path]:
    if not PLUGINS_ROOT.is_dir():
        return {}
    cfg_plugins = _load_config_plugins()
    discovered: dict[str, Path] = {}
    for pdir in sorted(PLUGINS_ROOT.iterdir()):
        if not pdir.is_dir() or pdir.name in disabled_plugins:
            continue
        if not _is_plugin_enabled(pdir, cfg_plugins):
            continue
        pdeny = plugin_deny.get(pdir.name, set())
        for sid, skill_md in _collect_plugin_skills(pdir, base_skills, retired, pdeny):
            discovered.setdefault(sid, skill_md)
    return discovered


def _build_overlay_domains(used_domains: set[str]) -> dict[str, object]:
    overlay_domains: dict[str, object] = {}
    if _EGM_DOMAIN_ID in used_domains:
        overlay_domains[_EGM_DOMAIN_ID] = {
            "id": _EGM_DOMAIN_ID,
            "title": "EGM Document Engineering & Review",
            "context_path": "",
            "default_cookbook": "",
            "keywords": {
                "egm": 6,
                "brainstorm": 4,
                "spec draft": 4,
                "drift": 4,
                "goldfish": 6,
                "egm-review": 5,
                "review-loop": 5,
            },
            "anti_keywords": {"hkcu": 3, "pmev": 3},
        }
    if _CHICO_DOMAIN_ID in used_domains:
        overlay_domains[_CHICO_DOMAIN_ID] = {
            "id": _CHICO_DOMAIN_ID,
            "title": "Chico MasterPiece & Sistema Totalizante SOTA",
            "context_path": "",
            "default_cookbook": "",
            "keywords": {
                "raphael-vitoi-sota": 6,
                "masterpiece": 5,
                "poker racional": 5,
                "smart mda": 5,
                "parceria formal": 5,
                "palacio mental": 5,
                "user_id_vip1": 6,
            },
            "anti_keywords": {"hkcu": 3, "cdp": 3, "pmev": 2},
        }
    if _AI_CLOUD_DOMAIN_ID in used_domains:
        overlay_domains[_AI_CLOUD_DOMAIN_ID] = {
            "id": _AI_CLOUD_DOMAIN_ID,
            "title": "Gemini API, Antigravity SDK & Google Cloud",
            "context_path": "",
            "default_cookbook": "",
            "keywords": {
                "gemini": 4,
                "gemini api": 6,
                "google-genai": 6,
                "structured output": 5,
                "gcloud": 5,
                "cloud run": 5,
                "gcp": 4,
                "iam": 4,
                "adc": 4,
                "antigravity sdk": 5,
                "developer knowledge": 5,
            },
            "anti_keywords": {"pmev": 2, "hkcu": 3},
        }
    if _WORKSPACE_DOMAIN_ID in used_domains:
        overlay_domains[_WORKSPACE_DOMAIN_ID] = {
            "id": _WORKSPACE_DOMAIN_ID,
            "title": "Google Workspace Operations (Gmail, Drive, Docs, Sheets, Slides, Calendar)",
            "context_path": "",
            "default_cookbook": "",
            "keywords": {
                "gmail": 6,
                "email": 4,
                "gdrive": 6,
                "google drive": 6,
                "gcalendar": 6,
                "google calendar": 6,
                "gdocs": 6,
                _KW_GOOGLE_DOCS: 6,
                "gsheets": 6,
                "google sheets": 6,
                "gslides": 6,
                "google slides": 6,
            },
            "anti_keywords": {"pmev": 2, "hkcu": 3},
        }
    if _N8N_DOMAIN_ID in used_domains:
        overlay_domains[_N8N_DOMAIN_ID] = {
            "id": _N8N_DOMAIN_ID,
            "title": "n8n Workflow & Agent Automation",
            "context_path": "",
            "default_cookbook": "",
            "keywords": {"n8n": 6, "n8n workflow": 6, "n8n agent": 5},
            "anti_keywords": {"pmev": 2},
        }
    if _GENERAL_DOMAIN_ID in used_domains:
        overlay_domains[_GENERAL_DOMAIN_ID] = {
            "id": _GENERAL_DOMAIN_ID,
            "title": "User-Scope General Skills",
            "context_path": "",
            "default_cookbook": "",
            "keywords": {"user-scope": 4},
            "anti_keywords": {},
        }
    return overlay_domains


def build_overlay(
    *,
    base_index_path: Path = BASE_INDEX_PATH,
    roots: tuple[Path, ...] = _USER_SKILL_ROOTS,
    include_plugins: bool | None = None,
) -> dict[str, object]:
    """Scan user-scope roots (and calibrated enabled plugins) into a deduplicated ICM overlay dict."""
    base = json.loads(base_index_path.read_text(encoding="utf-8"))
    base_skills = set(base.get("skills", {}).keys())
    retired, plugin_deny, disabled_plugins = _load_denylist_retired()
    discovered = _discover_user_skills(roots, base_skills, retired)

    should_include_plugins = (roots == _USER_SKILL_ROOTS) if include_plugins is None else include_plugins
    if should_include_plugins:
        plugin_skills = _discover_enabled_plugin_skills(base_skills, retired, plugin_deny, disabled_plugins)
        for sid, smd in plugin_skills.items():
            discovered.setdefault(sid, smd)

    overlay_skills: dict[str, object] = {}
    used_domains: set[str] = set()
    for skill_id, skill_md in sorted(discovered.items()):
        _name, desc = _parse_frontmatter(skill_md)
        domain_id, keywords = _classify_user_skill(skill_id, desc)
        used_domains.add(domain_id)
        raw_len = len(skill_md.read_text(encoding="utf-8", errors="replace"))
        overlay_skills[skill_id] = {
            "domain": domain_id,
            "scope": "user-overlay",
            "source_path": skill_md.resolve().as_posix(),
            "summary": desc[:220],
            "keywords": keywords,
            "explicit_aliases": [skill_id],
            "cookbooks": [],
            "token_estimate": max(1, (raw_len + _CHARS_PER_TOKEN - 1) // _CHARS_PER_TOKEN),
        }

    return {
        "schema_version": "1.0.0",
        "domains": _build_overlay_domains(used_domains),
        "skills": overlay_skills,
    }


def write_overlay(output_path: Path = DEFAULT_OUTPUT_PATH) -> dict[str, object]:
    """Generate and persist the machine-local ICM overlay JSON."""
    payload = build_overlay()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    return payload


def main() -> int:
    payload = write_overlay(DEFAULT_OUTPUT_PATH)
    skills = payload.get("skills", {})
    domains = payload.get("domains", {})
    skill_cnt = len(skills) if isinstance(skills, dict) else 0
    dom_cnt = len(domains) if isinstance(domains, dict) else 0
    print(
        json.dumps(
            {"status": "ok", "overlay_path": DEFAULT_OUTPUT_PATH.as_posix(), "skills": skill_cnt, "domains": dom_cnt}
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
