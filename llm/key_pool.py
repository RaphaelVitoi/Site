"""Motor unificado de pools de credenciais, higiene SSOT e circuit breaker (Fleuma / Site).

Centraliza leitura de os.environ + Registro Windows (HKCU/HKLM), fingerprint sha8,
mascaramento sem segredo em claro, SSOT ``data/credential_registry.json`` e rotacao
das 44+ chaves com circuit breaker 401/403 (revogacao), 402 (1800s), 429 (chave, modelo
e projeto GCP compartilhado 913870412920) e 5xx (15s).
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from functools import lru_cache
import hashlib
import json
import logging
import os
from pathlib import Path
import re
import sys
import threading
import time
from typing import Any

logger = logging.getLogger(__name__)

DEFAULT_COOLDOWN_429_S: float = 60.0
DEFAULT_COOLDOWN_429_DECISION_S: float = 45.0
DEFAULT_COOLDOWN_402_S: float = 1800.0
DEFAULT_COOLDOWN_5XX_S: float = 15.0
DEFAULT_GCP_PROJECT_ID: str = "projects/913870412920"
DEFAULT_GCP_PROJECT_NAME: str = "original-498419"
# Uma unica conta OpenRouter sustenta as chaves do ecossistema: elas isolam
# atribuicao, revogacao e limite por chave, mas NAO multiplicam a cota diaria
# `:free` nem o saldo. O id entra em `project_id` para o cooldown de conta.
DEFAULT_OPENROUTER_ACCOUNT: str = "openrouter:default"
GEMINI_PROJECT_MAP_ENV: str = "GEMINI_PROJECT_MAP"
KEY_HEALTH_PATH_ENV: str = "SOTA_KEY_HEALTH_PATH"
KEY_HEALTH_SCHEMA: str = "sota-key-health/v1"
KEY_HEALTH_PROMOTED_BONUS: float = 50.0
KEY_HEALTH_DEMOTED_PENALTY: float = 50.0
_KEY_HEALTH_REVOKED_MARKERS: tuple[str, ...] = (
    "api key not valid",
    "api_key_invalid",
    "api key expired",
    "leaked",
)
_KEY_HEALTH_DISABLED_VALUES: frozenset[str] = frozenset({"0", "off", "none", "false", "disabled"})


def _project_map(env_map: dict[str, str]) -> dict[str, str]:
    """Mapa opcional variavel/sha8 -> projeto GCP, em JSON no GEMINI_PROJECT_MAP.

    Ex.: {"GEMINI_API_KEY_3": "projects/111", "sha8:abcd1234": "projects/222"}
    Permite dois projetos Gemini conviverem no mesmo grupo sem carimbo global.
    """
    raw = (env_map.get(GEMINI_PROJECT_MAP_ENV) or "").strip()
    if not raw:
        return {}
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        logger.warning("[KEY POOL] %s invalido; usando o projeto default.", GEMINI_PROJECT_MAP_ENV)
        return {}
    return {str(k): str(v) for k, v in data.items() if str(v).strip()} if isinstance(data, dict) else {}


def _names_by_key(env_map: dict[str, str]) -> dict[str, tuple[str, ...]]:
    idx: dict[str, list[str]] = {}
    for name, value in env_map.items():
        if is_real_key_value(value, min_len=12):
            idx.setdefault(value, []).append(name)
    return {key: tuple(names) for key, names in idx.items()}


def _project_of(key: str, names: tuple[str, ...], project_map: dict[str, str], default: str) -> str:
    for name in names:
        if project_map.get(name):
            return project_map[name]
    return project_map.get(f"sha8:{key_sha8(key)}") or default


REGISTRY_PATH: Path = Path(__file__).resolve().parents[1] / "data" / "credential_registry.json"
RE_OPENROUTER_TIER = re.compile(r"^OPENROUTER_TIER(?P<tier>[1-4])_KEY_(?P<idx>\d+)$")
NAMED_OPENROUTER_KEY_VARS: tuple[str, ...] = (
    "OPENROUTER_ANTIGRAVITY_KEY",
    "OPENROUTER_DEVIN_KEY",
    "OPENROUTER_HERMES_KEY",
    "OPENROUTER_GEMINI_IMAGE_KEY",
    "OPENROUTER_GEMINI_TRANSLATE_KEY",
    "OPENROUTER_GEMINI_TTS_KEY",
    "OPENROUTER_GEMINI_VIDEO_KEY",
)
DEDICATED_OPENROUTER_VARS: tuple[str, ...] = (
    "OPENROUTER_ANTIGRAVITY_KEY",
    "OPENROUTER_DEVIN_KEY",
    "OPENROUTER_HERMES_KEY",
)
AUXILIARY_GEMINI_KEY_VARS: tuple[str, ...] = (
    "GEMINI_IMAGE_KEY",
    "GEMINI_TRANSLATE_KEY",
    "GEMINI_TTS_KEY",
    "GEMINI_VIDEO_KEY",
)
DECISION_FALLBACK_VARS: tuple[str, ...] = ("GEMINI_API_KEY", "GOOGLE_API_KEY", "GOOGLE_GENAI_API_KEY")
MEDIA_MODALITIES: tuple[str, ...] = ("tts", "video", "image", "translate")
MEDIA_PROVIDERS: tuple[str, ...] = ("aistudio", "openrouter")
MEDIA_PROVIDER_TEMPLATES: dict[str, str] = {"aistudio": "GEMINI_{MOD}_KEY", "openrouter": "OPENROUTER_GEMINI_{MOD}_KEY"}
MEDIA_PROVIDER_FALLBACKS: dict[str, tuple[str, ...]] = {
    "aistudio": ("GEMINI_API_KEY", "GOOGLE_API_KEY"),
    "openrouter": ("OPENROUTER_API_KEY",),
}
_PLACEHOLDERS: tuple[str, ...] = ("SUA_CHAVE", "YOUR_KEY", "PLACEHOLDER")


def key_sha8(secret: str) -> str:
    """Fingerprint deterministico de 8 hex chars (zero exposicao do segredo)."""
    return hashlib.sha256(secret.encode("utf-8")).hexdigest()[:8] if secret else ""


def is_real_key_value(value: str, *, min_len: int = 12) -> bool:
    v = (value or "").strip()
    return len(v) >= min_len and not any(m in v.upper() for m in _PLACEHOLDERS)


def normalize_model_key(model: str | None) -> str:
    return model.strip().lower().removeprefix("models/") if model else ""


def mask_secret(_name: str, value: str | None, *, is_secret: bool = True) -> str:
    if value is None:
        return "<unset>"
    if not value:
        return "<empty>"
    if not is_secret:
        return value
    return f"{value[:10]}...{value[-4:]}" if len(value) >= 20 else f"<masked len={len(value)}>"


@lru_cache(maxsize=1)
def load_credential_registry() -> dict[str, Any]:
    """Carrega o SSOT canonico de credenciais (data/credential_registry.json)."""
    return json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))


def read_winreg_hive(root: int, subkey: str, *, ignore_vars: frozenset[str] = frozenset()) -> dict[str, str]:
    out: dict[str, str] = {}
    if sys.platform != "win32":
        return out
    try:
        import winreg  # noqa: PLC0415

        with winreg.OpenKey(root, subkey) as reg_key:
            idx = 0
            while True:
                try:
                    name, val, _ = winreg.EnumValue(reg_key, idx)
                    idx += 1
                    if name and name not in ignore_vars:
                        out[name] = "" if val is None else str(val)
                except OSError:
                    break
    except (ImportError, OSError):
        pass
    return out


def read_registry_pair(*, ignore_vars: frozenset[str] = frozenset()) -> tuple[dict[str, str], dict[str, str]]:
    if sys.platform != "win32":
        return {}, {}
    try:
        import winreg  # noqa: PLC0415

        return (
            read_winreg_hive(winreg.HKEY_CURRENT_USER, "Environment", ignore_vars=ignore_vars),
            read_winreg_hive(
                winreg.HKEY_LOCAL_MACHINE,
                r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment",
                ignore_vars=ignore_vars,
            ),
        )
    except ImportError:
        return {}, {}


def read_windows_registry_env(env_map: dict[str, str], *, prefixes: tuple[str, ...] | None = None) -> None:
    """Mescla HKCU -> HKLM em ``env_map`` sem sobrescrever ``os.environ``."""
    hkcu, hklm = read_registry_pair()
    for hive in (hkcu, hklm):
        for name, val in hive.items():
            if val and (prefixes is None or name.upper().startswith(prefixes)):
                env_map.setdefault(name, val)


@dataclass
class KeyRecord:
    """Estado de saude, latencia EMA (0.7/0.3) e circuit breaker de uma chave."""

    key: str
    group: str
    index: int
    provider: str = ""
    project_id: str = ""
    attempts: int = 0
    successes: int = 0
    failures: int = 0
    consecutive_failures: int = 0
    avg_latency_ms: float = 250.0
    blocked_until: float = 0.0
    model_blocked_until: dict[str, float] = field(default_factory=dict)
    is_revoked: bool = False
    sha8: str = field(init=False)

    def __post_init__(self) -> None:
        self.sha8 = key_sha8(self.key)

    def is_available(self, now: float, model: str | None = None) -> bool:
        if self.is_revoked or now < self.blocked_until:
            return False
        norm = normalize_model_key(model)
        return not (norm and now < self.model_blocked_until.get(norm, 0.0))

    def health_score(self, now: float, model: str | None = None) -> float:
        if self.is_revoked:
            return -1000.0
        if not self.is_available(now, model=model):
            return -500.0
        if self.attempts == 0:
            return 80.0
        rate = (self.successes / self.attempts) * 100.0
        return max(0.0, rate - min(self.avg_latency_ms / 100.0, 30.0) - min(self.consecutive_failures * 15.0, 50.0))

    def record_success(self, latency_ms: float | None = None, model: str | None = None) -> None:
        self.attempts += 1
        self.successes += 1
        self.consecutive_failures = 0
        self.blocked_until = 0.0
        if norm := normalize_model_key(model):
            self.model_blocked_until.pop(norm, None)
        if latency_ms is not None:
            self.avg_latency_ms = (self.avg_latency_ms * 0.7) + (latency_ms * 0.3)

    def record_failure(
        self,
        now: float,
        *,
        status_code: int = 500,
        retry_after_s: float = 0.0,
        default_429_s: float = DEFAULT_COOLDOWN_429_S,
        model: str | None = None,
        invalid_key: bool = False,
    ) -> None:
        self.attempts += 1
        self.failures += 1
        self.consecutive_failures += 1
        norm = normalize_model_key(model)
        if status_code in (401, 403) or invalid_key:
            self.is_revoked = True
        elif status_code == 402:
            self.blocked_until = max(self.blocked_until, now + DEFAULT_COOLDOWN_402_S)
        elif status_code == 429:
            until = now + (retry_after_s if retry_after_s > 0 else default_429_s)
            if norm:
                self.model_blocked_until[norm] = max(self.model_blocked_until.get(norm, 0.0), until)
            else:
                self.blocked_until = max(self.blocked_until, until)
        elif status_code >= 500:
            self.blocked_until = max(self.blocked_until, now + DEFAULT_COOLDOWN_5XX_S)


def _append_unique(target: list[str], seen: set[str], raw: str, *, min_len: int = 12) -> None:
    val = (raw or "").strip()
    if is_real_key_value(val, min_len=min_len) and val not in seen:
        target.append(val)
        seen.add(val)


def collect_openrouter_tier_keys(env_map: dict[str, str]) -> dict[int, list[str]]:
    pools: dict[int, list[str]] = {1: [], 2: [], 3: [], 4: []}
    numbered = [
        (int(m.group("tier")), int(m.group("idx")), val.strip())
        for name, val in env_map.items()
        if is_real_key_value(val) and (m := RE_OPENROUTER_TIER.match(name.upper()))
    ]
    for tier, _idx, val in sorted(numbered, key=lambda x: (x[0], x[1])):
        if val not in pools[tier]:
            pools[tier].append(val)
    known = {k for ks in pools.values() for k in ks}
    _append_unique(pools[1 if not pools[1] else 4], known, env_map.get("OPENROUTER_API_KEY", ""))
    for var_name in NAMED_OPENROUTER_KEY_VARS:
        _append_unique(pools[4], known, env_map.get(var_name, ""))
    return pools


def collect_gemini_flash_keys(env_map: dict[str, str], *, include_auxiliary: bool = False) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for i in range(1, 21):
        for prefix in ("GEMINI_API_KEY_", "GEMINI_FLASH_KEY_", "GEMINI_KEY_"):
            _append_unique(out, seen, env_map.get(f"{prefix}{i}", ""), min_len=20)
    _append_unique(out, seen, env_map.get("GEMINI_API_KEY", ""), min_len=20)
    if include_auxiliary:
        for var_name in AUXILIARY_GEMINI_KEY_VARS:
            _append_unique(out, seen, env_map.get(var_name, ""), min_len=20)
    return out


def collect_decision_keys(env_map: dict[str, str]) -> tuple[list[str], list[str]]:
    ded: list[str] = []
    seen_d: set[str] = set()
    for i in range(1, 10):
        _append_unique(ded, seen_d, env_map.get(f"DECISION_API_{i}", ""), min_len=20)
    fb: list[str] = []
    seen_f: set[str] = set()
    for name in DECISION_FALLBACK_VARS:
        _append_unique(fb, seen_f, env_map.get(name, ""), min_len=20)
    return ded, fb


def collect_media_keys(env_map: dict[str, str], modality: str) -> dict[str, list[str]]:
    mod = modality.strip().lower()
    if mod not in MEDIA_MODALITIES:
        raise ValueError(f"Modalidade invalida '{modality}'. Aceitas: {MEDIA_MODALITIES}")
    out: dict[str, list[str]] = {}
    for prov, tmpl in MEDIA_PROVIDER_TEMPLATES.items():
        base = tmpl.format(MOD=mod.upper())
        ded: list[str] = []
        seen: set[str] = set()
        for nm in (base, *(f"{base}_{i}" for i in range(1, 6))):
            _append_unique(ded, seen, env_map.get(nm, ""), min_len=20)
        if not ded:
            for fb in MEDIA_PROVIDER_FALLBACKS[prov]:
                for nm in (fb, *(f"{fb}_{i}" for i in range(1, 6))):
                    _append_unique(ded, seen, env_map.get(nm, ""), min_len=20)
        out[prov] = ded
    return out


def _build_media_groups(
    env_map: dict[str, str], project_of: Callable[[str], str], or_account: str
) -> dict[str, list[KeyRecord]]:
    pref = (env_map.get("MEDIA_POOL_PROVIDER") or "auto").strip().lower()
    media_order = (
        MEDIA_PROVIDERS
        if pref not in MEDIA_PROVIDERS
        else (pref, *(provider for provider in MEDIA_PROVIDERS if provider != pref))
    )
    groups: dict[str, list[KeyRecord]] = {}
    for modality in MEDIA_MODALITIES:
        per_provider = collect_media_keys(env_map, modality)
        groups[f"media_{modality}"] = [
            KeyRecord(
                key,
                f"media_{modality}",
                index,
                provider,
                project_of(key) if provider == "aistudio" else or_account,
            )
            for index, (provider, key) in enumerate(
                ((provider, key) for provider in media_order for key in per_provider.get(provider, [])), 1
            )
        ]
    return groups


@dataclass(frozen=True)
class _KeyHealthSnapshot:
    """Visao imutavel e fail-open do arquivo ``key-health.json`` do Cockpit."""

    promoted: frozenset[str] = frozenset()
    demoted: frozenset[str] = frozenset()
    quarantine: dict[str, float] = field(default_factory=dict)
    windows: dict[tuple[str, str], float] = field(default_factory=dict)
    revoked: frozenset[str] = frozenset()


_EMPTY_KEY_HEALTH = _KeyHealthSnapshot()


def default_key_health_path(env_map: dict[str, str] | None = None) -> Path | None:
    """Resolve ``SOTA_KEY_HEALTH_PATH`` com fallback para ``<SOTA_DATA_DIR>/key-health.json``."""
    src = env_map if env_map is not None else os.environ
    explicit = (src.get(KEY_HEALTH_PATH_ENV) or "").strip()
    if explicit.lower() in _KEY_HEALTH_DISABLED_VALUES:
        return None
    if explicit:
        return Path(explicit)
    data_dir = (src.get("SOTA_DATA_DIR") or "").strip()
    if data_dir:
        return Path(data_dir) / "key-health.json"
    base = Path(src.get("LOCALAPPDATA") or (Path.home() / ".local" / "share"))
    return base / "SOTA" / "key-health.json"


class _KeyHealthOverlay:
    """Leitor ``mtime``-cached e estritamente fail-open de ``key-health.json``."""

    def __init__(self, path: Path | None = None) -> None:
        self._path: Path | None = path
        self._sig: tuple[int, int] | None = None
        self._snapshot: _KeyHealthSnapshot = _EMPTY_KEY_HEALTH

    @property
    def path(self) -> Path | None:
        return self._path

    def configure(self, path: Path | None) -> None:
        if path != self._path:
            self._path = path
            self._sig = None
            self._snapshot = _EMPTY_KEY_HEALTH

    @staticmethod
    def _parse_health_overrides(raw: dict[str, Any]) -> tuple[frozenset[str], frozenset[str], dict[str, float]]:
        ov_raw = raw.get("overrides")
        ov: dict[str, Any] = ov_raw if isinstance(ov_raw, dict) else {}
        promoted = frozenset(str(x) for x in (ov.get("promoted") or ()) if isinstance(x, str))
        demoted = frozenset(str(x) for x in (ov.get("demoted") or ()) if isinstance(x, str))
        q_raw = ov.get("quarantine")
        raw_q: dict[str, Any] = q_raw if isinstance(q_raw, dict) else {}
        quarantine = {str(k): float(v) for k, v in raw_q.items() if isinstance(v, (int, float))}
        return promoted, demoted, quarantine

    @staticmethod
    def _parse_health_windows(raw: dict[str, Any]) -> dict[tuple[str, str], float]:
        w_raw = raw.get("windows")
        raw_w: dict[str, Any] = w_raw if isinstance(w_raw, dict) else {}
        windows: dict[tuple[str, str], float] = {}
        for composite, until in raw_w.items():
            if not isinstance(composite, str) or not isinstance(until, (int, float)):
                continue
            fp, sep, model_name = composite.partition(":")
            norm_model = normalize_model_key(model_name)
            if sep and fp and norm_model:
                windows[(fp, norm_model)] = max(windows.get((fp, norm_model), 0.0), float(until))
        return windows

    @staticmethod
    def _parse_health_revoked(raw: dict[str, Any]) -> frozenset[str]:
        m_raw = raw.get("metrics")
        raw_m: dict[str, Any] = m_raw if isinstance(m_raw, dict) else {}
        revoked_fps: set[str] = set()
        for fp, entry in raw_m.items():
            if not isinstance(entry, dict):
                continue
            err = str(entry.get("lastError") or "").lower()
            if any(marker in err for marker in _KEY_HEALTH_REVOKED_MARKERS):
                revoked_fps.add(str(fp))
        return frozenset(revoked_fps)

    def snapshot(self) -> _KeyHealthSnapshot:
        if self._path is None:
            return _EMPTY_KEY_HEALTH
        try:
            st = self._path.stat()
        except OSError:
            self._sig = None
            self._snapshot = _EMPTY_KEY_HEALTH
            return _EMPTY_KEY_HEALTH
        sig = (st.st_mtime_ns, st.st_size)
        if sig == self._sig:
            return self._snapshot
        try:
            raw = json.loads(self._path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            self._sig = sig
            self._snapshot = _EMPTY_KEY_HEALTH
            return _EMPTY_KEY_HEALTH
        if not isinstance(raw, dict) or raw.get("schema") != KEY_HEALTH_SCHEMA:
            self._sig = sig
            self._snapshot = _EMPTY_KEY_HEALTH
            return _EMPTY_KEY_HEALTH

        promoted, demoted, quarantine = self._parse_health_overrides(raw)
        self._sig = sig
        self._snapshot = _KeyHealthSnapshot(
            promoted=promoted,
            demoted=demoted,
            quarantine=quarantine,
            windows=self._parse_health_windows(raw),
            revoked=self._parse_health_revoked(raw),
        )
        return self._snapshot


class UnifiedKeyPool:
    """Pool unificado das 44+ credenciais com circuit breaker por chave, modelo e projeto GCP."""

    def __init__(
        self,
        *,
        read_registry: bool = True,
        clock: Callable[[], float] = time.monotonic,
        key_health_path: str | Path | None = None,
        wall_clock: Callable[[], float] = time.time,
    ) -> None:
        self._lock = threading.RLock()
        self._clock = clock
        self._wall_clock = wall_clock
        self._explicit_key_health_path: Path | None = Path(key_health_path) if key_health_path is not None else None
        self._key_health = _KeyHealthOverlay(self._explicit_key_health_path)
        self._groups: dict[str, list[KeyRecord]] = {}
        self._by_sha8: dict[str, list[KeyRecord]] = {}
        self._cursors: dict[str, int] = {}
        self._project_blocked_until: dict[tuple[str, str], float] = {}
        self.gcp_project_id: str = DEFAULT_GCP_PROJECT_ID
        self.gcp_project_name: str = DEFAULT_GCP_PROJECT_NAME
        self.reload(read_registry=read_registry)

    @staticmethod
    def _build_groups(env_map: dict[str, str], gcp_id: str, include_auxiliary: bool) -> dict[str, list[KeyRecord]]:
        or_tiers = collect_openrouter_tier_keys(env_map)
        gem_flash = collect_gemini_flash_keys(env_map, include_auxiliary=include_auxiliary)
        dec_ded, dec_fb = collect_decision_keys(env_map)
        or_ded, seen_od = [], set()
        for name in DEDICATED_OPENROUTER_VARS:
            _append_unique(or_ded, seen_od, env_map.get(name, ""))
        ollama_keys, seen_ol = [], set()
        for name in ("OLLAMA_API_KEY", "OLLAMA_CLOUD_KEY"):
            _append_unique(ollama_keys, seen_ol, env_map.get(name, ""), min_len=12)
        project_map = _project_map(env_map)
        names_by_key = _names_by_key(env_map)
        or_account = (env_map.get("OPENROUTER_ACCOUNT_ID") or "").strip() or DEFAULT_OPENROUTER_ACCOUNT

        def _proj(key: str) -> str:
            return _project_of(key, names_by_key.get(key, ()), project_map, gcp_id)

        groups: dict[str, list[KeyRecord]] = {
            f"openrouter_t{tier}": [
                KeyRecord(key, f"openrouter_t{tier}", index + 1, "openrouter", or_account, avg_latency_ms=500.0)
                for index, key in enumerate(or_tiers[tier])
            ]
            for tier in (1, 2, 3, 4)
        }
        groups["openrouter_dedicated"] = [
            KeyRecord(key, "openrouter_dedicated", index + 1, "openrouter", or_account, avg_latency_ms=500.0)
            for index, key in enumerate(or_ded)
        ]
        groups["gemini_flash_lite"] = [
            KeyRecord(key, "gemini_flash_lite", index + 1, "aistudio", _proj(key))
            for index, key in enumerate(gem_flash)
        ]
        groups["gemini_decision"] = [
            KeyRecord(key, "gemini_decision", index + 1, "aistudio", _proj(key)) for index, key in enumerate(dec_ded)
        ]
        groups["gemini_decision_fallback"] = [
            KeyRecord(key, "gemini_decision_fallback", index + 1, "aistudio", _proj(key))
            for index, key in enumerate(dec_fb)
        ]
        groups.update(_build_media_groups(env_map, _proj, or_account))
        groups["ollama_cloud"] = [
            KeyRecord(key, "ollama_cloud", index + 1, "ollama_cloud") for index, key in enumerate(ollama_keys)
        ]
        return groups

    def _resolve_key_health_path(
        self,
        *,
        read_registry: bool,
        env_override: dict[str, str] | None,
        env_map: dict[str, str],
        key_health_path: str | Path | None,
    ) -> Path | None:
        if key_health_path is not None:
            self._explicit_key_health_path = Path(key_health_path)
            return self._explicit_key_health_path
        if self._explicit_key_health_path is not None:
            return self._explicit_key_health_path
        if env_override is not None:
            return default_key_health_path(env_override) if KEY_HEALTH_PATH_ENV in env_override else None
        if read_registry:
            return default_key_health_path(env_map)
        return None

    def reload(
        self,
        *,
        read_registry: bool = True,
        env_override: dict[str, str] | None = None,
        key_health_path: str | Path | None = None,
    ) -> None:
        env_map: dict[str, str] = dict(env_override) if env_override is not None else dict(os.environ)
        if read_registry and env_override is None:
            read_windows_registry_env(env_map)
        gcp_id = (
            env_map.get("GEMINI_PROJECT_ID", "").strip()
            or env_map.get("GCP_PROJECT_NUMBER", "").strip()
            or env_map.get("GOOGLE_CLOUD_PROJECT_NUMBER", "").strip()
            or DEFAULT_GCP_PROJECT_ID
        )
        gcp_name = (
            env_map.get("GEMINI_PROJECT_NAME", "").strip()
            or env_map.get("GCP_PROJECT_ID", "").strip()
            or DEFAULT_GCP_PROJECT_NAME
        )
        new_groups = self._build_groups(env_map, gcp_id, include_auxiliary=read_registry and env_override is None)
        resolved_kh = self._resolve_key_health_path(
            read_registry=read_registry,
            env_override=env_override,
            env_map=env_map,
            key_health_path=key_health_path,
        )

        by_sha8: dict[str, list[KeyRecord]] = {}
        for recs in new_groups.values():
            for rec in recs:
                by_sha8.setdefault(rec.sha8, []).append(rec)
        with self._lock:
            self._key_health.configure(resolved_kh)
            self.gcp_project_id, self.gcp_project_name = gcp_id, gcp_name
            self._groups, self._by_sha8 = new_groups, by_sha8
            for g in new_groups:
                self._cursors.setdefault(g, 0)

    def _is_project_blocked(self, project_id: str, now: float, model: str | None = None) -> bool:
        if not project_id:
            return False
        if now < self._project_blocked_until.get((project_id, "*"), 0.0):
            return True
        norm = normalize_model_key(model)
        return bool(norm and now < self._project_blocked_until.get((project_id, norm), 0.0))

    def mark_project_cooldown(
        self, project_id: str | None = None, *, cooldown_s: float = DEFAULT_COOLDOWN_429_S, model: str | None = None
    ) -> None:
        pid, scope, now = project_id or self.gcp_project_id, normalize_model_key(model) or "*", self._clock()
        with self._lock:
            self._project_blocked_until[(pid, scope)] = max(
                self._project_blocked_until.get((pid, scope), 0.0), now + cooldown_s
            )
        logger.warning("[KEY POOL] Cooldown projeto GCP (%s, escopo=%s) ativo por %.1fs.", pid, scope, cooldown_s)

    def is_project_available(self, project_id: str | None = None, model: str | None = None) -> bool:
        with self._lock:
            return not self._is_project_blocked(project_id or self.gcp_project_id, self._clock(), model=model)

    def group_keys(self, group: str) -> list[str]:
        with self._lock:
            return [r.key for r in self._groups.get(group, ())]

    def total_keys(self, group: str | None = None) -> int:
        with self._lock:
            return len(self._groups.get(group, ())) if group is not None else len(self._by_sha8)

    def _is_record_available(
        self,
        rec: KeyRecord,
        now: float,
        wall_now: float,
        model: str | None,
        snap: _KeyHealthSnapshot,
    ) -> bool:
        if not rec.is_available(now, model=model) or self._is_project_blocked(rec.project_id, now, model=model):
            return False
        if rec.sha8 in snap.revoked:
            return False
        if wall_now < snap.quarantine.get(rec.sha8, 0.0):
            return False
        norm = normalize_model_key(model)
        return not (norm and wall_now < snap.windows.get((rec.sha8, norm), 0.0))

    def _effective_health_score(
        self,
        rec: KeyRecord,
        now: float,
        wall_now: float,
        model: str | None,
        snap: _KeyHealthSnapshot,
    ) -> float:
        if rec.is_revoked or rec.sha8 in snap.revoked:
            return -1000.0
        if not self._is_record_available(rec, now, wall_now, model, snap):
            return -500.0
        score = rec.health_score(now, model=model)
        if rec.sha8 in snap.promoted and rec.sha8 not in snap.demoted:
            return score + KEY_HEALTH_PROMOTED_BONUS
        if rec.sha8 in snap.demoted and rec.sha8 not in snap.promoted:
            return score - KEY_HEALTH_DEMOTED_PENALTY
        return score

    def available_count(self, group: str, *, model: str | None = None) -> int:
        now, wall_now = self._clock(), self._wall_clock()
        with self._lock:
            snap = self._key_health.snapshot()
            return sum(
                1 for r in self._groups.get(group, ()) if self._is_record_available(r, now, wall_now, model, snap)
            )

    def _select_from_available(
        self,
        g: str,
        avail: list[KeyRecord],
        recs: list[KeyRecord] | tuple[()],
        *,
        now: float,
        wall_now: float,
        model: str | None,
        snap: _KeyHealthSnapshot,
        adaptive: bool,
        prefer_key: str | None,
        prefer_sha: str,
    ) -> KeyRecord:
        if prefer_key:
            # Chave fixa do pulso (KV cache): aceita sha8 mascarado ou chave crua,
            # sem girar o cursor e sem expor segredo.
            for rec in avail:
                if rec.sha8 == prefer_key or rec.sha8 == prefer_sha:
                    return rec
        cur = self._cursors.get(g, 0) % len(avail)
        if adaptive:
            rotated = sorted(
                ((i, avail[(cur + i) % len(avail)]) for i in range(len(avail))),
                key=lambda it: (
                    -round(self._effective_health_score(it[1], now, wall_now, model, snap), 3),
                    it[0],
                ),
            )
            chosen = rotated[0][1]
        else:
            chosen = avail[cur]
        self._cursors[g] = (cur + 1) % max(1, len(recs))
        return chosen

    def acquire(
        self,
        group: str,
        *,
        model: str | None = None,
        fallback_groups: tuple[str, ...] = (),
        adaptive: bool = True,
        prefer_key: str | None = None,
    ) -> KeyRecord | None:
        now, wall_now = self._clock(), self._wall_clock()
        prefer_sha = key_sha8(prefer_key) if prefer_key else ""
        with self._lock:
            snap = self._key_health.snapshot()
            for g in (group, *fallback_groups):
                recs = self._groups.get(g, ())
                avail = [r for r in recs if self._is_record_available(r, now, wall_now, model, snap)]
                if not avail:
                    continue
                return self._select_from_available(
                    g,
                    avail,
                    recs,
                    now=now,
                    wall_now=wall_now,
                    model=model,
                    snap=snap,
                    adaptive=adaptive,
                    prefer_key=prefer_key,
                    prefer_sha=prefer_sha,
                )
        return None

    def mark_success(self, key: str, *, latency_ms: float | None = None, model: str | None = None) -> None:
        with self._lock:
            for rec in self._by_sha8.get(key_sha8(key), ()):
                rec.record_success(latency_ms=latency_ms, model=model)

    def mark_failure(
        self,
        key: str,
        *,
        status_code: int = 500,
        retry_after_s: float = 0.0,
        model: str | None = None,
        project_scope: bool = False,
        invalid_key: bool = False,
    ) -> None:
        now, affected = self._clock(), set()
        with self._lock:
            for rec in self._by_sha8.get(key_sha8(key), ()):
                d429 = (
                    DEFAULT_COOLDOWN_429_DECISION_S
                    if rec.group.startswith("gemini_decision")
                    else DEFAULT_COOLDOWN_429_S
                )
                rec.record_failure(
                    now,
                    status_code=status_code,
                    retry_after_s=retry_after_s,
                    default_429_s=d429,
                    model=model,
                    invalid_key=invalid_key,
                )
                if project_scope and rec.project_id and status_code in (402, 429):
                    affected.add(rec.project_id)
        for pid in affected:
            if status_code == 402:
                cooldown = DEFAULT_COOLDOWN_402_S
            elif retry_after_s > 0:
                cooldown = retry_after_s
            else:
                cooldown = DEFAULT_COOLDOWN_429_S
            self.mark_project_cooldown(pid, cooldown_s=cooldown, model=model)

    def telemetry(self, group: str | None = None, *, model: str | None = None) -> list[dict[str, Any]]:
        now, wall_now = self._clock(), self._wall_clock()
        with self._lock:
            snap = self._key_health.snapshot()
            groups = (group,) if group is not None else tuple(self._groups.keys())
            return [
                {
                    "group": r.group,
                    "index": r.index,
                    "provider": r.provider,
                    "sha8": r.sha8,
                    "attempts": r.attempts,
                    "successes": r.successes,
                    "failures": r.failures,
                    "avg_latency_ms": round(r.avg_latency_ms, 1),
                    "available": self._is_record_available(r, now, wall_now, model, snap),
                    "is_revoked": r.is_revoked or (r.sha8 in snap.revoked),
                    "health_score": round(self._effective_health_score(r, now, wall_now, model, snap), 1),
                }
                for g in groups
                for r in self._groups.get(g, ())
            ]

    def telemetry_overview(self) -> dict[str, dict[str, int]]:
        now, wall_now = self._clock(), self._wall_clock()
        with self._lock:
            snap = self._key_health.snapshot()
            return {
                g: {
                    "total": len(recs),
                    "available": sum(1 for r in recs if self._is_record_available(r, now, wall_now, None, snap)),
                    "revoked": sum(1 for r in recs if r.is_revoked or (r.sha8 in snap.revoked)),
                }
                for g, recs in self._groups.items()
            }


unified_key_pool = UnifiedKeyPool()


def get_key_pool() -> UnifiedKeyPool:
    return unified_key_pool
