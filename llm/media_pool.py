"""Shim de compatibilidade do MediaPoolManager apoiado em ``llm.key_pool``."""

from __future__ import annotations

from dataclasses import dataclass
import logging
import os
import threading
import time
from typing import Any

from llm.key_pool import DEFAULT_COOLDOWN_429_DECISION_S as _COOLDOWN_429_S
from llm.key_pool import (
    MEDIA_MODALITIES,
    MEDIA_PROVIDERS,
    KeyRecord,
    read_windows_registry_env,
)
from llm.key_pool import collect_media_keys as _collect_modality_keys
from llm.key_pool import key_sha8 as _sha8

logger = logging.getLogger(__name__)


def _validate_modality(modality: str) -> str:
    mod = (modality or "").strip().lower()
    if mod not in MEDIA_MODALITIES:
        raise ValueError(f"Modalidade invalida '{modality}'. Aceitas: {MEDIA_MODALITIES}")
    return mod


@dataclass(frozen=True)
class MediaKeySelection:
    key: str
    provider: str
    modality: str
    sha8: str


class MediaPoolManager:
    """Facade compativel sobre ``llm.key_pool`` para pools multimodais."""

    def __init__(self, read_registry: bool = True) -> None:
        self._lock = threading.Lock()
        self._states: dict[str, list[KeyRecord]] = {}
        self._rr: dict[str, int] = {}
        self._preferred_provider = "auto"
        self.reload(read_registry=read_registry)

    def _provider_order(self) -> tuple[str, ...]:
        if self._preferred_provider == "auto":
            return MEDIA_PROVIDERS
        return (self._preferred_provider, *(p for p in MEDIA_PROVIDERS if p != self._preferred_provider))

    def reload(self, read_registry: bool = True) -> None:
        env_map: dict[str, str] = dict(os.environ)
        if read_registry:
            read_windows_registry_env(env_map, prefixes=("GEMINI_", "OPENROUTER_", "GOOGLE_API_KEY", "MEDIA_POOL_"))
        pref = (env_map.get("MEDIA_POOL_PROVIDER") or "auto").strip().lower()
        if pref in MEDIA_PROVIDERS or pref == "auto":
            self._preferred_provider = pref
        with self._lock:
            self._states, self._rr = {}, {}
            for mod in MEDIA_MODALITIES:
                per_prov = _collect_modality_keys(env_map, mod)
                recs: list[KeyRecord] = []
                idx = 0
                for prov in self._provider_order():
                    for k in per_prov.get(prov, []):
                        idx += 1
                        recs.append(KeyRecord(key=k, group=f"media_{mod}", index=idx, provider=prov))
                self._states[mod] = recs
                self._rr[mod] = 0

    def next_key(self, modality: str) -> MediaKeySelection:
        mod = _validate_modality(modality)
        now = time.monotonic()
        with self._lock:
            states = self._states.get(mod, [])
            avail = [s for s in states if s.is_available(now)]
            if not avail:
                soonest = min((s.blocked_until for s in states if not s.is_revoked and s.blocked_until), default=0.0)
                wait = max(0.0, soonest - now) if soonest else 0.0
                raise RuntimeError(
                    f"[MEDIA POOL] Pool '{mod}' vazio ou todas as {len(states)} chaves em cooldown (proxima em {wait:.1f}s)."
                )
            chosen = avail[self._rr[mod] % len(avail)]
            self._rr[mod] += 1
            return MediaKeySelection(key=chosen.key, provider=chosen.provider, modality=mod, sha8=chosen.sha8)

    def iter_candidates(self, modality: str) -> list[MediaKeySelection]:
        mod = _validate_modality(modality)
        with self._lock:
            return [
                MediaKeySelection(key=s.key, provider=s.provider, modality=mod, sha8=s.sha8)
                for s in self._states.get(mod, [])
            ]

    def mark_success(self, modality: str, key: str) -> None:
        _validate_modality(modality)
        _ = _sha8(key)

    def mark_failure(self, modality: str, key: str, status_code: int = 500, retry_after_s: float = 0.0) -> None:
        mod = _validate_modality(modality)
        now = time.monotonic()
        with self._lock:
            for s in self._states.get(mod, []):
                if s.key == key:
                    s.record_failure(
                        now, status_code=status_code, retry_after_s=retry_after_s, default_429_s=_COOLDOWN_429_S
                    )
                    return

    def telemetry(self, modality: str | None = None) -> dict[str, list[dict[str, Any]]]:
        mods = (modality,) if modality else MEDIA_MODALITIES
        now = time.monotonic()
        with self._lock:
            return {
                _validate_modality(m): [
                    {
                        "index": s.index,
                        "sha8": s.sha8,
                        "provider": s.provider,
                        "revoked": s.is_revoked,
                        "blocked_s": round(max(0.0, s.blocked_until - now), 1),
                    }
                    for s in self._states.get(_validate_modality(m), [])
                ]
                for m in mods
            }

    def total_keys(self, modality: str) -> int:
        return len(self._states.get(_validate_modality(modality), []))


media_pool_manager = MediaPoolManager()
