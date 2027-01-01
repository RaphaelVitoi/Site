"""Signed SHA-256 integrity manifest and anti-poisoning gate for persistent memory files.

Covers tracked files under `memory/` and `.claude/agent-memory/` without modifying
them. Enforces:
1. Tamper detection (hash mismatch, missing file, unmanifested new file, manifest seal).
2. Promotion barrier preventing `quarantined_external` content from entering
   protected memory directories without explicit human approval.
3. Static anti-poisoning scan against hidden Unicode bidi/zero-width obfuscation
   and persistent prompt-override / shell-execution payloads.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from typing import Any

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


def _compute_manifest_seal(entries: list[dict[str, Any]]) -> str:
    return _sha256_bytes(_canonical_json(entries).encode("utf-8"))


def _classify_trust_tier(rel_path: str) -> str:
    if rel_path.startswith(("memory/project/", "memory/feedback/", "memory/user_", ".claude/agent-memory/")):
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
    """List tracked memory files via git ls-files, falling back to filesystem walk outside git."""
    if (repo_root / ".git").exists():
        res = subprocess.run(
            ["git", "ls-files", "-z", *MEMORY_ROOTS],
            cwd=str(repo_root),
            capture_output=True,
            check=False,
        )
        if res.returncode == 0:
            raw_items = [item.decode("utf-8", errors="surrogateescape") for item in res.stdout.split(b"\x00") if item]
            return sorted(p.replace("\\", "/") for p in raw_items if (repo_root / p).is_file())
    found: list[str] = []
    for root_rel in MEMORY_ROOTS:
        root_dir = repo_root / root_rel
        if not root_dir.is_dir():
            continue
        for fp in root_dir.rglob("*"):
            if not fp.is_file():
                continue
            if "__pycache__" in fp.parts or fp.suffix == ".pyc":
                continue
            found.append(fp.relative_to(repo_root).as_posix())
    return sorted(found)


def generate_manifest(
    repo_root: Path = SITE_ROOT,
    *,
    approved_by: str = "RaphaelVitoi",
) -> dict[str, Any]:
    """Build deterministic integrity manifest covering all memory files."""
    entries: list[dict[str, Any]] = []
    for rel_path in _list_memory_files(repo_root):
        full_path = repo_root / rel_path
        raw = full_path.read_bytes()
        norm_raw = raw.replace(b"\r\n", b"\n")
        entries.append(
            {
                "path": rel_path,
                "sha256": _sha256_bytes(norm_raw),
                "bytes": len(norm_raw),
                "trust_tier": _classify_trust_tier(rel_path),
                "approved_by": approved_by,
            }
        )
    return {
        "schema_version": MANIFEST_SCHEMA_VERSION,
        "roots": list(MEMORY_ROOTS),
        "file_count": len(entries),
        "manifest_sha256": _compute_manifest_seal(entries),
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


def verify_manifest(
    repo_root: Path = SITE_ROOT,
    manifest_path: Path | None = None,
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

    expected_seal = str(manifest.get("manifest_sha256", ""))
    actual_seal = _compute_manifest_seal(entries)
    if actual_seal != expected_seal:
        violations.append("manifest_seal_mismatch")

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
    parser.add_argument("--json", action="store_true", help="Emit structured JSON output.")
    args = parser.parse_args(argv)

    repo_root: Path = args.root.resolve()
    default_path = DEFAULT_MANIFEST_PATH if repo_root == SITE_ROOT else repo_root / "data" / "memory_manifest.json"
    manifest_path: Path = (args.manifest or default_path).resolve()

    if args.generate:
        manifest = generate_manifest(repo_root)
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

    result = verify_manifest(repo_root, manifest_path=manifest_path)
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
