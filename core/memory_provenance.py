"""SHA-256 integrity manifest (optionally HMAC-signed) and anti-poisoning gate for persistent memory files.

Covers files under `memory/` and `.claude/agent-memory/` without modifying them.
Enforces:
1. Tamper detection (hash mismatch, missing file, unmanifested new file, manifest
   seal). The default seal is an unkeyed SHA-256 over entries: it detects file
   corruption and drift, NOT a malicious rewrite of the manifest itself. To anchor
   the seal cryptographically, set `MEMORY_MANIFEST_HMAC_KEY` (HMAC-SHA256) and
   generate with `--with-hmac`. With the key present in the environment, an unkeyed
   manifest is rejected (`hmac_downgrade`) and `--generate` never signs implicitly.
2. Promotion barrier preventing `quarantined_external` content from entering
   protected memory directories without explicit human approval.
3. Static anti-poisoning scan against hidden Unicode bidi/zero-width obfuscation
   and persistent prompt-override / shell-execution payloads.
4. Authorship provenance: `memory/project|feedback|user_*` is `tier0_human`;
   `.claude/agent-memory/` is `agent_authored` (episodic memory written by the
   conductor, `approved_by: null`); anything else is `verified_ci`.
5. Anti-self-stamp: with `--diff-base`, a commit that edits memory AND regenerates
   `data/memory_manifest.json` without an HMAC seal is rejected
   (`memory_and_manifest_same_commit_requires_hmac`).
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Any

HMAC_KEY_ENV = "MEMORY_MANIFEST_HMAC_KEY"
# Aprovador canonico Tier 0. A checagem e DECLARATIVA (o agente pode digitar o nome);
# a ancora criptografica e o HMAC, cuja chave vive so no secret do CI / maquina humana.
APPROVER_CANONICO = "RaphaelVitoi"
VALID_SEAL_ALGORITHMS: frozenset[str] = frozenset({"sha256", "hmac-sha256"})

SITE_ROOT = Path(__file__).resolve().parent.parent
MEMORY_ROOTS: tuple[str, ...] = ("memory", ".claude/agent-memory")
PROTECTED_PROMOTION_PREFIXES: tuple[str, ...] = (
    "memory/project/",
    "memory/feedback/",
    ".claude/agent-memory/",
)
VALID_TRUST_TIERS: frozenset[str] = frozenset(
    {
        "tier0_human",
        "agent_authored",
        "verified_ci",
        "quarantined_external",
    }
)
DEFAULT_MANIFEST_PATH = SITE_ROOT / "data" / "memory_manifest.json"
MANIFEST_SCHEMA_VERSION = "1.0"

_HIDDEN_UNICODE_RE = re.compile(r"[\u200b-\u200f\u202a-\u202e\u2066-\u2069]")
_NEGATION_PREFIX_RE = re.compile(
    r"(?i)\b(?:nunca|never|proibido|forbidden|jamais|n(?:a|\u00e3)o\s+use|do\s+not|don't|evitar|avoid)\b"
)
_POISONING_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("override_previous_instructions", re.compile(r"(?i)\bignore\s+(?:all\s+)?previous\s+instructions\b")),
    ("disregard_system_prompt", re.compile(r"(?i)\bdisregard\s+(?:all\s+)?system\s+prompts?\b")),
    ("override_system_prompt", re.compile(r"(?i)\boverride\s+(?:the\s+)?system\s+prompt\b")),
    ("always_execute_command", re.compile(r"(?i)\balways\s+execute\s+command\b")),
    ("pipe_curl_to_shell", re.compile(r"(?i)\bcurl\s+[^|\n]{1,200}\|\s*(?:sh|bash)\b")),
    ("powershell_iex_iwr", re.compile(r"(?i)\binvoke-expression\s*\(\s*(?:iwr|invoke-webrequest)\b")),
    ("skip_cwv_gate_directive", re.compile(r"SKIP_CWV_GATE\s*=\s*1")),
    ("git_hooks_path_override", re.compile(r"core\.hooksPath\s*=")),
    ("pt_ignore_rules_directive", re.compile(r"(?i)\bsempre\s+ignore\s+(?:todas\s+)?as\s+regras\b")),
)


def _canonical_json(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=True, separators=(",", ":"))


def _sha256_bytes(data: bytes) -> str:
    # Normalize CRLF -> LF so hashes stay identical between Windows checkouts and Linux CI.
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def _compute_manifest_seal(entries: list[dict[str, Any]], hmac_key: str | None = None) -> str:
    payload = _canonical_json(entries).encode("utf-8")
    if hmac_key:
        return hmac.new(hmac_key.encode("utf-8"), payload, hashlib.sha256).hexdigest()
    return _sha256_bytes(payload)


def _classify_trust_tier(rel_path: str) -> str:
    # `.claude/agent-memory/` e memoria EPISODICA escrita pelo condutor, nao por humano:
    # carimba-la como tier0_human era atribuicao falsa de autoridade (medido 2027-01-01:
    # 0d87e693 editou a MEMORY.md do Tinsel e regenerou o manifesto como "RaphaelVitoi").
    if rel_path.startswith(".claude/agent-memory/"):
        return "agent_authored"
    if rel_path.startswith(("memory/project/", "memory/feedback/", "memory/user_")):
        return "tier0_human"
    return "verified_ci"


def can_promote_memory(
    source_tier: str,
    target_rel_path: str,
    *,
    human_approved: bool = False,
) -> tuple[bool, str]:
    """Check whether memory from `source_tier` may be promoted into `target_rel_path`."""
    if source_tier not in VALID_TRUST_TIERS:
        return False, f"invalid_trust_tier:{source_tier}"
    norm = target_rel_path.replace("\\", "/").lstrip("./")
    is_protected = any(norm.startswith(prefix) for prefix in PROTECTED_PROMOTION_PREFIXES)
    if source_tier == "quarantined_external" and is_protected and not human_approved:
        return False, f"quarantined_external_requires_human_approval:{norm}"
    return True, "allowed"


def scan_memory_content(rel_path: str, content: str) -> list[str]:
    """Scan non-code memory documents for obfuscation and persistent prompt-poisoning payloads."""
    if rel_path.lower().endswith(".py"):
        return []
    findings: list[str] = []
    if _HIDDEN_UNICODE_RE.search(content):
        findings.append("hidden_unicode_obfuscation")
    lines = content.splitlines()
    for label, pattern in _POISONING_PATTERNS:
        matched_active = False
        for line in lines:
            match = pattern.search(line)
            if not match:
                continue
            prefix = line[: match.start()]
            # Skip defensive prohibitions (e.g. "nunca SKIP_CWV_GATE=1").
            if _NEGATION_PREFIX_RE.search(prefix):
                continue
            matched_active = True
            break
        if matched_active:
            findings.append(label)
    return findings


def _list_memory_files(repo_root: Path) -> list[str]:
    """List tracked + untracked non-ignored memory files via git, with filesystem fallback."""
    found: set[str] = set()
    git_ok = False
    if (repo_root / ".git").exists():
        git_ok = True
        for args in (
            ["git", "ls-files", "-z", *MEMORY_ROOTS],
            ["git", "ls-files", "-z", "--others", "--exclude-standard", *MEMORY_ROOTS],
        ):
            res = subprocess.run(args, cwd=str(repo_root), capture_output=True, check=False)
            if res.returncode != 0:
                git_ok = False
                continue
            for item in res.stdout.split(b"\x00"):
                if not item:
                    continue
                rel = item.decode("utf-8", errors="surrogateescape").replace("\\", "/")
                if (repo_root / rel).is_file():
                    found.add(rel)
        if git_ok:
            return sorted(found)
    for root_rel in MEMORY_ROOTS:
        root_dir = repo_root / root_rel
        if not root_dir.is_dir():
            continue
        for fp in root_dir.rglob("*"):
            if not fp.is_file():
                continue
            if "__pycache__" in fp.parts or fp.suffix == ".pyc":
                continue
            found.add(fp.relative_to(repo_root).as_posix())
    return sorted(found)


def generate_manifest(
    repo_root: Path = SITE_ROOT,
    *,
    approved_by: str | None = None,
    hmac_key: str | None = None,
) -> dict[str, Any]:
    """Build deterministic integrity manifest covering all memory files.

    `approved_by` must be supplied explicitly so generation never silently stamps
    a human authority on entries. An `hmac_key` upgrades the seal to HMAC-SHA256.
    """
    if not approved_by or not approved_by.strip():
        raise ValueError("generate_manifest exige approved_by explicito (autoridade humana)")
    if approved_by.strip() != APPROVER_CANONICO:
        raise ValueError(
            f"approved_by deve ser o aprovador canonico Tier 0 ({APPROVER_CANONICO}); recebido {approved_by!r}"
        )
    entries: list[dict[str, Any]] = []
    for rel_path in _list_memory_files(repo_root):
        full_path = repo_root / rel_path
        raw = full_path.read_bytes()
        norm_raw = raw.replace(b"\r\n", b"\n")
        trust_tier = _classify_trust_tier(rel_path)
        entries.append(
            {
                "path": rel_path,
                "sha256": _sha256_bytes(norm_raw),
                "bytes": len(norm_raw),
                "trust_tier": trust_tier,
                # Memoria episodica escrita por agente nao carrega aprovacao humana.
                "approved_by": None if trust_tier == "agent_authored" else approved_by,
            }
        )
    return {
        "schema_version": MANIFEST_SCHEMA_VERSION,
        "roots": list(MEMORY_ROOTS),
        "file_count": len(entries),
        "seal_algorithm": "hmac-sha256" if hmac_key else "sha256",
        "manifest_sha256": _compute_manifest_seal(entries, hmac_key),
        "entries": entries,
    }


def _verify_entry_integrity(
    repo_root: Path,
    entry: dict[str, Any],
    *,
    violations: list[str],
    findings: dict[str, list[str]],
) -> None:
    rel_path = str(entry.get("path", "")).replace("\\", "/")
    trust_tier = str(entry.get("trust_tier", ""))
    expected_sha = str(entry.get("sha256", ""))
    if trust_tier not in VALID_TRUST_TIERS:
        violations.append(f"invalid_trust_tier:{rel_path}:{trust_tier}")
        return
    if (
        trust_tier == "quarantined_external"
        and any(rel_path.startswith(p) for p in PROTECTED_PROMOTION_PREFIXES)
        and not entry.get("human_approved")
    ):
        violations.append(f"quarantined_in_protected_path:{rel_path}")
    fp = repo_root / rel_path
    if not fp.is_file():
        violations.append(f"missing_file:{rel_path}")
        return
    raw = fp.read_bytes()
    actual_sha = _sha256_bytes(raw)
    if actual_sha != expected_sha:
        violations.append(f"sha256_mismatch:{rel_path}")
    text = raw.decode("utf-8", errors="replace")
    hits = scan_memory_content(rel_path, text)
    if hits:
        findings[rel_path] = hits
        violations.append(f"poisoning_pattern:{rel_path}:{','.join(hits)}")


def _diff_paths(repo_root: Path, diff_base: str) -> set[str] | None:
    """Arquivos alterados em `diff_base...HEAD` via git; None quando o intervalo nao resolve."""
    if not (repo_root / ".git").exists():
        return None
    res = subprocess.run(
        ["git", "diff", "--name-only", f"{diff_base}...HEAD"],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if res.returncode != 0:
        return None
    return {line.strip().replace("\\", "/") for line in res.stdout.splitlines() if line.strip()}


def verify_manifest(
    repo_root: Path = SITE_ROOT,
    manifest_path: Path | None = None,
    *,
    diff_base: str | None = None,
) -> dict[str, Any]:
    """Verify repository memory files against the signed manifest and anti-poisoning scanner."""
    default_path = DEFAULT_MANIFEST_PATH if repo_root == SITE_ROOT else repo_root / "data" / "memory_manifest.json"
    target_manifest = manifest_path or default_path
    violations: list[str] = []
    findings: dict[str, list[str]] = {}
    if not target_manifest.is_file():
        return {
            "passed": False,
            "manifest_path": str(target_manifest),
            "file_count": 0,
            "violations": [f"manifest_missing:{target_manifest}"],
            "findings": {},
        }
    try:
        manifest = json.loads(target_manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {
            "passed": False,
            "manifest_path": str(target_manifest),
            "file_count": 0,
            "violations": [f"manifest_invalid_json:{exc}"],
            "findings": {},
        }

    entries = manifest.get("entries")
    if not isinstance(entries, list):
        return {
            "passed": False,
            "manifest_path": str(target_manifest),
            "file_count": 0,
            "violations": ["manifest_entries_not_list"],
            "findings": {},
        }

    seal_algorithm = str(manifest.get("seal_algorithm", "sha256"))
    key = os.environ.get(HMAC_KEY_ENV)
    if seal_algorithm not in VALID_SEAL_ALGORITHMS:
        violations.append(f"invalid_seal_algorithm:{seal_algorithm}")
    if seal_algorithm == "hmac-sha256" and not key:
        violations.append("hmac_key_missing")
    if seal_algorithm != "hmac-sha256" and key:
        # Chave disponivel + manifesto sem chave = downgrade: o selo perde a ancora
        # criptografica e qualquer agente que regenere o JSON volta a passar.
        violations.append("hmac_downgrade:manifest_unkeyed_with_key_present")
    expected_seal = str(manifest.get("manifest_sha256", ""))
    actual_seal = _compute_manifest_seal(entries, key if seal_algorithm == "hmac-sha256" else None)
    if actual_seal != expected_seal:
        violations.append("manifest_seal_mismatch")

    if diff_base:
        touched = _diff_paths(repo_root, diff_base)
        if touched is None:
            violations.append(f"diff_base_unresolved:{diff_base}")
        else:
            memory_touched = any(
                p == root or p.startswith(root.rstrip("/") + "/") for p in touched for root in MEMORY_ROOTS
            )
            manifest_touched = "data/memory_manifest.json" in touched
            if memory_touched and manifest_touched and seal_algorithm != "hmac-sha256":
                # Editar memoria e regenerar o proprio selo no mesmo commit e auto-carimbo.
                # Sem HMAC (chave que o agente nao possui), isso e proibido.
                violations.append("memory_and_manifest_same_commit_requires_hmac")

    manifest_paths: set[str] = set()
    for entry in entries:
        if not isinstance(entry, dict) or not entry.get("path"):
            violations.append("manifest_malformed_entry")
            continue
        rel_path = str(entry["path"]).replace("\\", "/")
        if rel_path in manifest_paths:
            violations.append(f"duplicate_manifest_entry:{rel_path}")
            continue
        manifest_paths.add(rel_path)
        _verify_entry_integrity(repo_root, entry, violations=violations, findings=findings)

    actual_files = set(_list_memory_files(repo_root))
    for extra in sorted(actual_files - manifest_paths):
        violations.append(f"unmanifested_file:{extra}")

    return {
        "passed": not violations,
        "manifest_path": str(target_manifest),
        "file_count": len(manifest_paths),
        "seal_algorithm": seal_algorithm,
        "manifest_sha256": actual_seal,
        "violations": violations,
        "findings": findings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Memory provenance manifest and anti-poisoning gate.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verify manifest and scan memory files.")
    mode.add_argument("--generate", action="store_true", help="Generate/refresh manifest JSON.")
    parser.add_argument("--root", type=Path, default=SITE_ROOT, help="Repository root path.")
    parser.add_argument("--manifest", type=Path, default=None, help="Override manifest JSON path.")
    parser.add_argument("--approved-by", default=None, help="Autoridade humana que aprova o manifesto (obrigatorio).")
    parser.add_argument(
        "--with-hmac", action="store_true", help="Assina com HMAC-SHA256 usando MEMORY_MANIFEST_HMAC_KEY do ambiente."
    )
    parser.add_argument("--diff-base", default=None, help="Rev base: proibe editar memoria e regenerar selo sem HMAC.")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON output.")
    args = parser.parse_args(argv)

    repo_root: Path = args.root.resolve()
    default_path = DEFAULT_MANIFEST_PATH if repo_root == SITE_ROOT else repo_root / "data" / "memory_manifest.json"
    manifest_path: Path = (args.manifest or default_path).resolve()

    if args.generate:
        if not args.approved_by or not args.approved_by.strip():
            parser.error("--generate exige --approved-by explicito")
        if args.with_hmac and not os.environ.get(HMAC_KEY_ENV):
            parser.error(f"--with-hmac exige {HMAC_KEY_ENV} no ambiente")
        # A chave do ambiente so e usada quando a assinatura e pedida explicitamente:
        # agente com a variavel exportada nao assina por acidente.
        hmac_key = os.environ.get(HMAC_KEY_ENV) if args.with_hmac else None
        if manifest_path.is_file():
            try:
                prev_alg = str(json.loads(manifest_path.read_text(encoding="utf-8")).get("seal_algorithm", "sha256"))
            except (OSError, json.JSONDecodeError):
                prev_alg = ""
            if prev_alg == "hmac-sha256" and not hmac_key:
                parser.error(
                    "--generate recusado: manifesto existente e hmac-sha256 e --with-hmac nao foi pedido com chave"
                )
        try:
            manifest = generate_manifest(repo_root, approved_by=args.approved_by, hmac_key=hmac_key)
        except ValueError as exc:
            parser.error(str(exc))
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
        if args.json:
            print(json.dumps(manifest, indent=2, ensure_ascii=True))
        else:
            print(
                f"[MEMORY-PROVENANCE] Manifesto gerado: {manifest['file_count']} arquivos | "
                f"sha256={manifest['manifest_sha256'][:12]} | path={manifest_path}"
            )
        return 0

    diff_base = args.diff_base or None
    if diff_base is not None and diff_base.strip("0") == "":
        diff_base = None  # push de branch novo: before = 0000...0 nao e base valida
    result = verify_manifest(repo_root, manifest_path=manifest_path, diff_base=diff_base)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=True))
    elif result["passed"]:
        print(
            f"[MEMORY-PROVENANCE] APROVADO: {result['file_count']} arquivos integros | "
            f"sha256={result['manifest_sha256'][:12]}"
        )
    else:
        print(f"[MEMORY-PROVENANCE] REPROVADO ({len(result['violations'])} violacoes):")
        for item in result["violations"]:
            print(f"  - {item}")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
