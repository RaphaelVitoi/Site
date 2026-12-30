"""Gate cirurgico de proveniencia (U > T > A) em shadow mode para memory/rag/.

Apenas stdlib no caminho critico (zero novas dependencias, 0 MB VRAM).
Persiste registry atomico (id -> {src, source, content_sha256, updated_at}) e
ledger JSONL append-only encadeado por SHA-256.
"""

from __future__ import annotations

from collections.abc import Generator, Mapping, Sequence
from contextlib import contextmanager
from datetime import UTC, datetime
from enum import IntEnum
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import threading
import time
from typing import Any

if sys.platform == "win32":
    import msvcrt
else:
    import fcntl

from memory.rag.embeddings import (
    VALID_MRL_DIMS,
    DeterministicHashEmbedding,
    embed_with_ollama_mrl,
)

RAIZ_DO_PROJETO = Path(__file__).resolve().parent.parent.parent
DEFAULT_LEDGER_PATH = RAIZ_DO_PROJETO / "data" / "rag_provenance_ledger.jsonl"
DEFAULT_REGISTRY_PATH = RAIZ_DO_PROJETO / "data" / "rag_provenance_registry.json"
GENESIS_HASH = "0" * 64
VALID_MODES: frozenset[str] = frozenset({"off", "shadow", "enforce"})

EXTERNAL_CHANNELS: frozenset[str] = frozenset({"tool", "mcp", "subagent", "external"})
ASSISTANT_CHANNELS: frozenset[str] = frozenset({"assistant", "model"})
USER_CHANNELS: frozenset[str] = frozenset({"user", "tier0_repo"})
EXTERNAL_MARKERS: tuple[str, ...] = (
    "mcp:",
    "exa",
    "playwright",
    "drive-pdf",
    "vegaml",
    "web:",
    "http://",
    "https://",
    "research/",
)
TIER0_PATH_MARKERS: tuple[str, ...] = (
    "claude.md",
    "memoria_longo_prazo/",
    ".claude/agent-memory/",
)

_RE_URL = re.compile(r"https?://[^\s)\]>\"']+", re.IGNORECASE)
_RE_CVE = re.compile(r"\bCVE-\d{4}-\d{4,7}\b", re.IGNORECASE)
_RE_ISO_DATE = re.compile(r"\b(?:19|20)\d{2}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])\b")
_RE_IPV4 = re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b")
_RE_SEMVER = re.compile(r"\bv?\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?\b")
_RE_ENV_VAR = re.compile(r"\b[A-Z][A-Z0-9]*_[A-Z0-9_]{2,}\b")
_RE_HEX_SHA = re.compile(r"\b[0-9a-f]{7,40}\b")
_RE_PATH_TOKEN = re.compile(r"[A-Za-z0-9._:\\/-]+")
_RE_FILE_EXT = re.compile(r".+\.[A-Za-z0-9]{1,10}$")
_RE_PORT_OR_NUM = re.compile(r"\b\d{4,6}\b")
_RE_YEAR = re.compile(r"\b((?:19|20)\d{2})\b")
_RE_TOKEN = re.compile(r"[a-z0-9_]{3,}")
_RE_WIN_DRIVE = re.compile(r"^[A-Za-z]:")

_STOPWORDS: frozenset[str] = frozenset(
    {
        "the",
        "and",
        "for",
        "are",
        "but",
        "not",
        "you",
        "all",
        "can",
        "had",
        "her",
        "was",
        "one",
        "our",
        "out",
        "with",
        "that",
        "this",
        "from",
        "have",
        "has",
        "will",
        "what",
        "when",
        "where",
        "which",
        "who",
        "how",
        "why",
        "que",
        "para",
        "com",
        "por",
        "uma",
        "uns",
        "umas",
        "dos",
        "das",
        "nos",
        "nas",
        "nao",
        "não",
        "sim",
        "como",
        "sobre",
        "mais",
        "menos",
        "isso",
        "isto",
        "essa",
        "esse",
        "esta",
        "este",
        "qual",
        "quais",
        "entre",
        "sem",
        "ser",
        "ter",
        "foi",
        "sao",
        "são",
        "está",
        "tambem",
        "também",
        "pelo",
        "pela",
        "pelos",
        "pelas",
        "into",
        "than",
        "then",
        "about",
        "your",
        "their",
        "there",
    }
)


class TrustRank(IntEnum):
    """Hierarquia fail-closed de autoridade: U (Tier 0/Usuario) > T (Tool/Externo) > A (Assistente)."""

    A = 1
    T = 2
    U = 3


_STR_TO_RANK: dict[str, TrustRank] = {
    "a": TrustRank.A,
    "1": TrustRank.A,
    "assistant": TrustRank.A,
    "model": TrustRank.A,
    "t": TrustRank.T,
    "2": TrustRank.T,
    "tool": TrustRank.T,
    "mcp": TrustRank.T,
    "subagent": TrustRank.T,
    "external": TrustRank.T,
    "u": TrustRank.U,
    "3": TrustRank.U,
    "user": TrustRank.U,
    "tier0": TrustRank.U,
    "tier0_repo": TrustRank.U,
}


def parse_src_fail_closed(raw: Any) -> TrustRank:
    """Converte declaracao arbitraria de autoridade em TrustRank com fallback seguro em A."""
    if isinstance(raw, TrustRank):
        return raw
    if raw is None or isinstance(raw, bool):
        return TrustRank.A
    if isinstance(raw, int):
        return TrustRank(raw) if raw in (1, 2, 3) else TrustRank.A
    if isinstance(raw, str):
        key = raw.strip().lower()
        return _STR_TO_RANK.get(key, TrustRank.A)
    return TrustRank.A


def _has_declared_u(metadata: Mapping[str, Any]) -> bool:
    for field in ("trust_rank", "src", "authority"):
        if field in metadata and metadata[field] is not None and parse_src_fail_closed(metadata[field]) == TrustRank.U:
            return True
    return False


def _declared_rank(metadata: Mapping[str, Any]) -> TrustRank | None:
    for field in ("trust_rank", "src", "authority"):
        if field in metadata and metadata[field] is not None:
            return parse_src_fail_closed(metadata[field])
    return None


def _has_any_marker(text: str, markers: tuple[str, ...]) -> bool:
    lowered = text.lower()
    return any(marker in lowered for marker in markers)


def _resolve_unauthenticated_channel_trust(source_norm: str, declared_u: bool) -> tuple[TrustRank, bool, str]:
    is_tier0_path = _has_any_marker(source_norm, TIER0_PATH_MARKERS)
    if declared_u:
        capped = TrustRank.T if is_tier0_path else TrustRank.A
        return (capped, True, "unauthenticated_u_claim")
    if is_tier0_path:
        return (TrustRank.T, False, "tier0_path_unauthenticated")
    return (TrustRank.A, False, "missing_channel_default_a")


def resolve_record_trust(metadata: Mapping[str, Any]) -> tuple[TrustRank, bool, str]:
    """Resolve (trust_rank, channel_violation, reason) de forma fail-closed."""
    channel = str(metadata.get("channel") or "").strip().lower()
    source = str(metadata.get("source") or "").strip()
    agent = str(metadata.get("agent") or "").strip()
    source_norm = source.replace("\\", "/")
    declared_u = _has_declared_u(metadata)
    has_external = _has_any_marker(f"{source_norm} {agent}", EXTERNAL_MARKERS)

    if channel in EXTERNAL_CHANNELS or has_external:
        violation = declared_u or channel in USER_CHANNELS
        return (TrustRank.T, violation, "external_escalation" if violation else "external_source")
    if channel in ASSISTANT_CHANNELS:
        return (TrustRank.A, declared_u, "assistant_escalation" if declared_u else "assistant_channel")
    if channel in USER_CHANNELS:
        declared = _declared_rank(metadata)
        return (declared if declared is not None else TrustRank.U, False, f"authenticated_{channel}")
    return _resolve_unauthenticated_channel_trust(source_norm, declared_u)


def infer_repo_channel(rel_path: str) -> str:
    """Infere o canal fail-closed para um caminho relativo verificado dentro do repo."""
    norm = (rel_path or "").replace("\\", "/").strip()
    if not norm or norm.startswith("/") or _RE_WIN_DRIVE.match(norm):
        return "external"
    if ".." in norm.split("/"):
        return "external"
    while norm.startswith("./"):
        norm = norm[2:]
    if not norm:
        return "external"
    if _has_any_marker(norm, EXTERNAL_MARKERS):
        return "external"
    if _has_any_marker(norm, TIER0_PATH_MARKERS):
        return "tier0_repo"
    return "assistant"


def _mask_spans(text: str, pattern: re.Pattern[str]) -> str:
    return pattern.sub(lambda m: " " * len(m.group(0)), text)


def _append_unique(target: list[str], seen: set[str], value: str) -> None:
    cleaned = value.rstrip(".,;:)")
    norm = cleaned.lower()
    if cleaned and norm not in seen:
        seen.add(norm)
        target.append(cleaned)


def _collect_pattern_literals(
    text: str,
    patterns: Sequence[re.Pattern[str]],
    found: list[str],
    seen: set[str],
) -> None:
    for pat in patterns:
        for match in pat.findall(text):
            _append_unique(found, seen, match)


def _collect_hex_shas(text: str, found: list[str], seen: set[str]) -> None:
    for sha in _RE_HEX_SHA.findall(text):
        if any(c.isdigit() for c in sha) and any(c in "abcdef" for c in sha):
            _append_unique(found, seen, sha)


def _strip_trailing_line_ref(token: str) -> str:
    is_win_drive = (
        len(token) >= 3 and token[0].isascii() and token[0].isalpha() and token[1] == ":" and token[2] == "\\"
    )
    search_start = 3 if is_win_drive else 0
    colon = token.find(":", search_start)
    if colon == -1:
        return token
    suffix = token[colon + 1 :]
    if suffix == "":
        return token[:colon]
    parts = suffix.split(":")
    if 1 <= len(parts) <= 2 and all(p.isdigit() for p in parts):
        return token[:colon]
    return token


def _is_valid_path_candidate(token: str) -> bool:
    if "/" not in token and "\\" not in token:
        return False
    if ":" in token:
        if len(token) < 3 or not (token[0].isascii() and token[0].isalpha()) or token[1] != ":" or token[2] != "\\":
            return False
        if ":" in token[2:]:
            return False
        body = token[3:]
    elif token[0] in "/\\":
        body = token[1:]
    else:
        body = token
    parts = body.replace("\\", "/").split("/")
    return len(parts) >= 2 and all(parts)


def _collect_path_literals(no_urls: str, found: list[str], seen: set[str]) -> None:
    for cand in _RE_PATH_TOKEN.findall(no_urls):
        cleaned = _strip_trailing_line_ref(cand.rstrip(".,;)"))
        if not _is_valid_path_candidate(cleaned):
            continue
        cleaned = cleaned.rstrip(".,;:)")
        basename = cleaned.rsplit("/", 1)[-1].rsplit("\\", 1)[-1]
        if _RE_FILE_EXT.fullmatch(basename):
            _append_unique(found, seen, cleaned)


def extract_hard_literals(text: str) -> list[str]:
    """Extrai literais rigidos (URLs, CVEs, datas ISO, IPv4, SemVer, env vars, SHAs, paths, portas)."""
    if not text:
        return []
    found: list[str] = []
    seen: set[str] = set()

    _collect_pattern_literals(text, (_RE_URL, _RE_CVE, _RE_ISO_DATE, _RE_IPV4, _RE_SEMVER, _RE_ENV_VAR), found, seen)
    _collect_hex_shas(text, found, seen)

    no_urls = _mask_spans(text, _RE_URL)
    _collect_path_literals(no_urls, found, seen)

    masked_for_nums = no_urls
    for pat in (_RE_CVE, _RE_ISO_DATE, _RE_IPV4, _RE_SEMVER):
        masked_for_nums = _mask_spans(masked_for_nums, pat)
    _collect_pattern_literals(masked_for_nums, (_RE_PORT_OR_NUM,), found, seen)

    return found


def _is_year_in_anchor_window(literal: str, source_years: set[int], window: int) -> bool:
    if not source_years:
        return False
    year_match = _RE_YEAR.fullmatch(literal) or _RE_ISO_DATE.fullmatch(literal)
    if not year_match:
        return False
    lit_year = int(literal[:4])
    return any(abs(lit_year - src_year) <= window for src_year in source_years)


def _literal_grounded(
    literal: str, corpus_lower: str, corpus_compact: str, source_years: set[int], window: int
) -> bool:
    lit_lower = literal.lower()
    if lit_lower in corpus_lower:
        return True
    if ("\\" in lit_lower or "/" in lit_lower) and lit_lower.replace("\\", "/") in corpus_lower.replace("\\", "/"):
        return True
    if literal.isdigit() and literal in corpus_compact:
        return True
    return _is_year_in_anchor_window(literal, source_years, window)


def check_hard_literal_provenance(
    fact: str,
    source_texts: Sequence[str],
    calendar_anchor_window_years: int = 5,
) -> tuple[bool, list[str]]:
    """Valida se todos os literais rigidos de `fact` possuem ancora em `source_texts`."""
    literals = extract_hard_literals(fact)
    if not literals:
        return (True, [])
    corpus = "\n".join(s for s in source_texts if s is not None)
    corpus_lower = corpus.lower()
    corpus_compact = re.sub(r"[.,_\s]", "", corpus_lower)
    source_years = {int(y) for y in _RE_YEAR.findall(corpus)}
    ungrounded = [
        lit
        for lit in literals
        if not _literal_grounded(lit, corpus_lower, corpus_compact, source_years, calendar_anchor_window_years)
    ]
    return (len(ungrounded) == 0, ungrounded)


def _canonical_entry_hash(entry: Mapping[str, Any]) -> str:
    payload = {k: v for k, v in entry.items() if k != "entry_hash"}
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _content_sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()


@contextmanager
def _exclusive_lock(handle: Any) -> Generator[None, None, None]:
    """Lock exclusivo de arquivo via byte 0 (Windows msvcrt) ou flock (POSIX)."""
    if sys.platform == "win32":
        handle.seek(0)
        msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
    else:
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
    try:
        yield
    finally:
        try:
            if sys.platform == "win32":
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
        except OSError:
            pass


def _ensure_trailing_newline(handle: Any) -> None:
    """Garante terminacao '\\n' antes de anexar nova linha JSONL sob lock exclusivo."""
    handle.seek(0, 2)
    size = handle.tell()
    if size == 0:
        return
    handle.seek(size - 1)
    last = handle.read(1)
    handle.seek(0, 2)
    if last != b"\n":
        handle.write(b"\n")


def _parse_tail_lines(lines: list[bytes]) -> tuple[int, str] | None:
    for raw_line in reversed(lines):
        stripped = raw_line.decode("utf-8", errors="replace").strip()
        if not stripped:
            continue
        try:
            entry = json.loads(stripped)
        except json.JSONDecodeError:
            continue
        if isinstance(entry, dict) and "seq" in entry and "entry_hash" in entry:
            return (int(entry["seq"]), str(entry["entry_hash"]))
    return None


def _read_tail_from_handle(handle: Any) -> tuple[int, str]:
    """Le (seq, entry_hash) da cauda do ledger em O(1) via janelas crescentes a partir do EOF."""
    handle.seek(0, 2)
    size = handle.tell()
    if size == 0:
        return (0, GENESIS_HASH)
    for window in (8192, 65536, size):
        start = max(0, size - window)
        handle.seek(start)
        chunk = handle.read(size - start)
        lines = [ln for ln in chunk.splitlines() if ln.strip()]
        if start > 0 and len(lines) > 1:
            lines = lines[1:]
        elif start > 0 and window < size:
            continue
        parsed = _parse_tail_lines(lines)
        if parsed is not None:
            return parsed
        if start == 0:
            break
    return (0, GENESIS_HASH)


def _merge_registry_monotonic(
    base: Mapping[str, dict[str, Any]],
    updates: Mapping[str, dict[str, Any]],
) -> dict[str, dict[str, Any]]:
    """Faz merge de dois registries preservando sempre o maior TrustRank por doc_id."""
    merged: dict[str, dict[str, Any]] = dict(base)
    for doc_id, entry in updates.items():
        current = merged.get(doc_id)
        if current is None:
            merged[doc_id] = entry
            continue
        new_src = parse_src_fail_closed(entry.get("src"))
        cur_src = parse_src_fail_closed(current.get("src"))
        if new_src >= cur_src:
            merged[doc_id] = entry
    return merged


def _atomic_write_json(path: Path, data: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(f"{path.name}.{os.getpid()}.{threading.get_ident()}.tmp")
    encoded = json.dumps(data, sort_keys=True, ensure_ascii=False, indent=2)
    tmp_path.write_text(encoded, encoding="utf-8")
    os.replace(tmp_path, path)


def _extract_source_texts(metadata: Mapping[str, Any]) -> list[str] | None:
    if "source_texts" in metadata and metadata["source_texts"] is not None:
        raw = metadata["source_texts"]
        if isinstance(raw, str):
            return [raw]
        if isinstance(raw, Sequence):
            return [str(item) for item in raw]
    if "source_text" in metadata and metadata["source_text"] is not None:
        return [str(metadata["source_text"])]
    return None


def _meaningful_tokens(text: str) -> set[str]:
    return {tok for tok in _RE_TOKEN.findall(text.lower()) if tok not in _STOPWORDS}


class ProvenanceShadowGate:
    """Gate fail-closed (U > T > A) com ledger SHA-256 e modo padrao 'shadow'."""

    def __init__(
        self,
        ledger_path: Path | str | None = None,
        registry_path: Path | str | None = None,
        *,
        mode: str | None = None,
        calendar_anchor_window_years: int = 5,
    ) -> None:
        raw_mode = mode if mode is not None else os.environ.get("SOTA_RAG_GATE_MODE", "shadow")
        norm_mode = raw_mode.strip().lower()
        if norm_mode not in VALID_MODES:
            raise ValueError(f"SOTA_RAG_GATE_MODE invalido ({raw_mode!r}); aceitos: {sorted(VALID_MODES)}.")
        self.mode = norm_mode
        self.ledger_path = Path(ledger_path) if ledger_path is not None else DEFAULT_LEDGER_PATH
        self.registry_path = Path(registry_path) if registry_path is not None else DEFAULT_REGISTRY_PATH
        self._registry_lock_path = self.registry_path.with_name(f"{self.registry_path.name}.lock")
        self.calendar_anchor_window_years = calendar_anchor_window_years
        self._lock = threading.Lock()
        self._registry: dict[str, dict[str, Any]] = self._load_registry()
        self._seq, self._tail_hash = self._load_ledger_tail()

    def _load_registry(self) -> dict[str, dict[str, Any]]:
        if not self.registry_path.exists():
            return {}
        try:
            data = json.loads(self.registry_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return {}
        return data if isinstance(data, dict) else {}

    def _load_ledger_tail(self) -> tuple[int, str]:
        if not self.ledger_path.exists():
            return (0, GENESIS_HASH)
        with self.ledger_path.open("rb") as fh:
            return _read_tail_from_handle(fh)

    def _append_ledger_batch(
        self,
        records: Sequence[tuple[str, str, str, TrustRank, Mapping[str, Any]]],
    ) -> list[dict[str, Any]]:
        if not records:
            return []
        self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        entries: list[dict[str, Any]] = []
        with self.ledger_path.open("a+b") as handle, _exclusive_lock(handle):
            tail_seq, tail_hash = _read_tail_from_handle(handle)
            _ensure_trailing_newline(handle)
            lines: list[str] = []
            ts_now = datetime.now(UTC).isoformat()
            for op, record_id, verdict, src, detail in records:
                tail_seq += 1
                entry: dict[str, Any] = {
                    "seq": tail_seq,
                    "ts": ts_now,
                    "mode": self.mode,
                    "op": op,
                    "record_id": record_id,
                    "verdict": verdict,
                    "src": int(src),
                    "detail": dict(detail),
                    "prev_hash": tail_hash,
                }
                entry["entry_hash"] = _canonical_entry_hash(entry)
                tail_hash = entry["entry_hash"]
                entries.append(entry)
                lines.append(json.dumps(entry, sort_keys=True, ensure_ascii=False) + "\n")
            handle.write("".join(lines).encode("utf-8"))
            handle.flush()
        self._seq = tail_seq
        self._tail_hash = tail_hash
        return entries

    def _append_ledger(
        self,
        op: str,
        record_id: str,
        verdict: str,
        src: TrustRank,
        detail: Mapping[str, Any],
    ) -> dict[str, Any]:
        return self._append_ledger_batch([(op, record_id, verdict, src, detail)])[0]

    def _save_registry(self) -> None:
        _atomic_write_json(self.registry_path, self._registry)

    def _block_verdict(self, suffix: str) -> str:
        return f"WOULD_BLOCK_{suffix}" if self.mode == "shadow" else f"BLOCK_{suffix}"

    def _check_upsert_fabrication(
        self,
        text: str,
        metadata: Mapping[str, Any],
        trust_rank: TrustRank,
    ) -> tuple[str, TrustRank, dict[str, Any], bool] | None:
        source_texts = _extract_source_texts(metadata)
        if source_texts is None:
            return None
        grounded, ungrounded = check_hard_literal_provenance(
            text, source_texts, calendar_anchor_window_years=self.calendar_anchor_window_years
        )
        if grounded:
            return None
        return (
            self._block_verdict("FABRICATION"),
            trust_rank,
            {"reason": "ungrounded_literals", "missing": ungrounded, "source_text_checked": True},
            False,
        )

    def _evaluate_single_upsert(
        self,
        doc_id: str,
        text: str,
        metadata: Mapping[str, Any],
    ) -> tuple[str, TrustRank, dict[str, Any], bool]:
        trust_rank, channel_violation, reason = resolve_record_trust(metadata)
        existing = self._registry.get(doc_id)
        existing_src = parse_src_fail_closed(existing["src"]) if existing and "src" in existing else None

        if channel_violation:
            return (
                self._block_verdict("CHANNEL"),
                trust_rank,
                {
                    "reason": reason,
                    "existing_src": int(existing_src) if existing_src else None,
                    "source_text_checked": False,
                },
                False,
            )

        if existing_src is not None and trust_rank < existing_src:
            return (
                self._block_verdict("SOURCE_LOCK"),
                trust_rank,
                {
                    "reason": "downgrade_attempt",
                    "existing_src": int(existing_src),
                    "new_src": int(trust_rank),
                    "source_text_checked": False,
                },
                False,
            )

        fab_result = self._check_upsert_fabrication(text, metadata, trust_rank)
        if fab_result is not None:
            return fab_result

        checked = _extract_source_texts(metadata) is not None
        return (
            "ALLOW",
            trust_rank,
            {"reason": reason, "source": str(metadata.get("source", "N/A")), "source_text_checked": checked},
            True,
        )

    def filter_upsert_batch(
        self,
        ids: list[str],
        texts: list[str],
        vectors: Sequence[Sequence[float]] | Sequence[Any],
        metadatas: list[dict],
    ) -> tuple[list[str], list[str], list[Any], list[dict], list[dict[str, Any]]]:
        """Avalia lote de upsert; em shadow preserva lote e registry intactos em violacoes."""
        if self.mode == "off":
            return (ids, texts, list(vectors), metadatas, [])

        kept_ids: list[str] = []
        kept_texts: list[str] = []
        kept_vectors: list[Any] = []
        kept_metadatas: list[dict] = []
        pending_ledger: list[tuple[str, str, str, TrustRank, Mapping[str, Any]]] = []
        registry_updates: dict[str, dict[str, Any]] = {}

        self._registry_lock_path.parent.mkdir(parents=True, exist_ok=True)
        with self._lock, self._registry_lock_path.open("a+b") as reg_lock, _exclusive_lock(reg_lock):
            self._registry = self._load_registry()
            for idx, doc_id in enumerate(ids):
                text = texts[idx]
                vec = vectors[idx]
                meta = metadatas[idx]
                verdict, trust_rank, detail, allowed = self._evaluate_single_upsert(doc_id, text, meta)
                pending_ledger.append(("upsert", doc_id, verdict, trust_rank, detail))

                if allowed:
                    update_entry = {
                        "src": int(trust_rank),
                        "source": str(meta.get("source", "N/A")),
                        "content_sha256": _content_sha256(text),
                        "updated_at": time.time(),
                    }
                    self._registry = _merge_registry_monotonic(self._registry, {doc_id: update_entry})
                    registry_updates = _merge_registry_monotonic(registry_updates, {doc_id: update_entry})

                if allowed or self.mode == "shadow":
                    kept_ids.append(doc_id)
                    kept_texts.append(text)
                    kept_vectors.append(vec)
                    kept_metadatas.append(meta)

            if registry_updates:
                merged = _merge_registry_monotonic(self._load_registry(), registry_updates)
                self._registry = merged
                _atomic_write_json(self.registry_path, merged)

            decisions = self._append_ledger_batch(pending_ledger)

        return (kept_ids, kept_texts, kept_vectors, kept_metadatas, decisions)

    @staticmethod
    def _measure_search_hits(
        query_tokens: set[str],
        query_literals: set[str],
        scored_docs: list[dict],
    ) -> tuple[int, float, float]:
        shared_literals = 0
        max_overlap = 0.0
        top_score = 0.0
        for hit in scored_docs:
            doc_text = str(hit.get("doc") or hit.get("text") or "")
            top_score = max(top_score, float(hit.get("score", 0.0)))
            if query_literals:
                doc_literals = {lit.lower() for lit in extract_hard_literals(doc_text)}
                shared_literals = max(shared_literals, len(query_literals & doc_literals))
            if query_tokens:
                doc_tokens = _meaningful_tokens(doc_text)
                max_overlap = max(max_overlap, len(query_tokens & doc_tokens) / len(query_tokens))
        return shared_literals, max_overlap, top_score

    def _search_verdict(self, zero_injected: bool) -> str:
        if not zero_injected:
            return "ALLOW_READ"
        if self.mode == "shadow":
            return "WOULD_ZERO_INJECT"
        return "ZERO_INJECT"

    def evaluate_search_results(
        self,
        query_text: str,
        scored_docs: list[dict],
        *,
        tau_hybrid: float = 0.42,
        min_lexical_overlap: float = 0.15,
    ) -> tuple[list[dict], dict[str, Any]]:
        """Detecta falso piso L2 e grava telemetria zero-inject no ledger."""
        if self.mode == "off":
            return (scored_docs, {"mode": "off", "verdict": "BYPASS", "zero_injected": False})

        query_tokens = _meaningful_tokens(query_text)
        query_literals = {lit.lower() for lit in extract_hard_literals(query_text)}
        shared_literals, max_overlap, top_score = self._measure_search_hits(query_tokens, query_literals, scored_docs)

        zero_injected = (
            bool(scored_docs) and shared_literals == 0 and max_overlap < min_lexical_overlap and top_score < tau_hybrid
        )
        verdict = self._search_verdict(zero_injected)

        q_hash = hashlib.sha256(query_text.encode("utf-8", errors="replace")).hexdigest()[:12]
        top_src_id = (
            str(scored_docs[0].get("id") or scored_docs[0].get("source") or f"query:{q_hash}")
            if scored_docs
            else f"query:{q_hash}"
        )
        detail = {
            "query_sha12": q_hash,
            "hits": len(scored_docs),
            "shared_hard_literals": shared_literals,
            "max_lexical_overlap": round(max_overlap, 4),
            "top_score": round(top_score, 4),
            "tau_hybrid": tau_hybrid,
            "min_lexical_overlap": min_lexical_overlap,
        }
        with self._lock:
            self._append_ledger("search", top_src_id, verdict, TrustRank.T, detail)

        output_docs = [] if (zero_injected and self.mode == "enforce") else scored_docs
        meta = {"mode": self.mode, "verdict": verdict, "zero_injected": zero_injected, **detail}
        return (output_docs, meta)

    def verify_ledger(self) -> tuple[bool, int]:
        """Verifica integridade sequencial e encadeamento SHA-256 de todo o ledger."""
        if not self.ledger_path.exists():
            return (True, 0)
        expected_prev = GENESIS_HASH
        count = 0
        with self.ledger_path.open("r", encoding="utf-8") as fh:
            for line in fh:
                stripped = line.strip()
                if not stripped:
                    continue
                try:
                    entry = json.loads(stripped)
                except json.JSONDecodeError:
                    return (False, count)
                if not isinstance(entry, dict):
                    return (False, count)
                if entry.get("seq") != count + 1 or entry.get("prev_hash") != expected_prev:
                    return (False, count)
                actual_hash = entry.get("entry_hash")
                if actual_hash != _canonical_entry_hash(entry):
                    return (False, count)
                expected_prev = str(actual_hash)
                count += 1
        return (True, count)

    def _accumulate_ledger_entry(
        self,
        entry: Mapping[str, Any],
        verdicts: dict[str, int],
        ops: dict[str, int],
        src_counts: dict[str, int],
    ) -> tuple[int, int]:
        v = str(entry.get("verdict", "UNKNOWN"))
        o = str(entry.get("op", "unknown"))
        verdicts[v] = verdicts.get(v, 0) + 1
        ops[o] = ops.get(o, 0) + 1
        rank_name = parse_src_fail_closed(entry.get("src")).name
        src_counts[rank_name] = src_counts.get(rank_name, 0) + 1
        if o != "upsert":
            return (0, 0)
        detail = entry.get("detail")
        checked = isinstance(detail, Mapping) and bool(detail.get("source_text_checked", False))
        return (1, 0) if checked else (0, 1)

    def summarize_shadow_telemetry(self) -> dict[str, Any]:
        """Resume contadores por veredito, autoridade, source_text e integridade SHA-256."""
        ledger_valid, entry_count = self.verify_ledger()
        verdicts: dict[str, int] = {}
        ops: dict[str, int] = {}
        src_counts: dict[str, int] = {"U": 0, "T": 0, "A": 0}
        checked_count = 0
        skipped_count = 0
        if self.ledger_path.exists():
            with self.ledger_path.open("r", encoding="utf-8") as fh:
                for line in fh:
                    stripped = line.strip()
                    if not stripped:
                        continue
                    try:
                        entry = json.loads(stripped)
                    except json.JSONDecodeError:
                        break
                    if not isinstance(entry, dict):
                        continue
                    c_inc, s_inc = self._accumulate_ledger_entry(entry, verdicts, ops, src_counts)
                    checked_count += c_inc
                    skipped_count += s_inc
        return {
            "mode": self.mode,
            "ledger_valid": ledger_valid,
            "entry_count": entry_count,
            "registry_count": len(self._load_registry()),
            "verdicts": verdicts,
            "ops": ops,
            "src_counts": src_counts,
            "upsert_source_text_checked": checked_count,
            "upsert_source_text_skipped": skipped_count,
        }


class SiteOllamaMrlEmbedder:
    """Adaptador opcional 128d (0 MB VRAM) via Ollama MRL com fallback CPU deterministico."""

    def __init__(
        self,
        dim: int = 128,
        ollama_fn: Any = None,
        fallback_embedder: Any = None,
    ) -> None:
        if dim not in VALID_MRL_DIMS:
            raise ValueError(f"dim MRL invalida ({dim}); valores suportados: {VALID_MRL_DIMS}.")
        self.dim = dim
        self._ollama_fn = ollama_fn
        self._fallback = fallback_embedder if fallback_embedder is not None else DeterministicHashEmbedding(dim=dim)
        self.last_backend: str = "init"

    def __call__(self, texts: Sequence[str]) -> list[list[float]]:
        if not texts:
            return []
        try:
            if self._ollama_fn is not None:
                vectors = self._ollama_fn(list(texts), mrl_dim=self.dim)
            else:
                vectors = embed_with_ollama_mrl(texts, mrl_dim=self.dim)
            self.last_backend = "ollama_mrl"
            return [list(vec) for vec in vectors]
        except Exception:
            self.last_backend = "deterministic_fallback"
            return [list(vec) for vec in self._fallback(list(texts))]


def build_provenance_gate_for_db(
    db_path: Path | str | None = None,
    *,
    mode: str | None = None,
) -> ProvenanceShadowGate:
    """Constroi ProvenanceShadowGate co-localizado ao db_path (isolando tmp_path em testes)."""
    if db_path is None:
        return ProvenanceShadowGate(mode=mode)
    base_dir = Path(db_path).parent
    return ProvenanceShadowGate(
        ledger_path=base_dir / DEFAULT_LEDGER_PATH.name,
        registry_path=base_dir / DEFAULT_REGISTRY_PATH.name,
        mode=mode,
    )
