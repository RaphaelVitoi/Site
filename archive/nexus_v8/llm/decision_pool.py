"""Shim de compatibilidade do DecisionPoolManager apoiado em ``llm.key_pool``."""

from __future__ import annotations

import logging
import os
import threading
import time
from typing import Any

from llm.key_pool import (
    DEFAULT_COOLDOWN_429_DECISION_S as _COOLDOWN_429_S,
    DEFAULT_COOLDOWN_5XX_S as _COOLDOWN_5XX_S,
    DEFAULT_GCP_PROJECT_ID,
    DEFAULT_GCP_PROJECT_NAME,
    KeyRecord,
    collect_decision_keys,
    key_sha8 as _sha8,
    read_windows_registry_env,
)

logger = logging.getLogger(__name__)
DECISION_POOL_NAME: str = "decision"


def _collect_decision_keys(env_map: dict[str, str]) -> list[str]:
    return collect_decision_keys(env_map)[0]


def _collect_fallback_keys(env_map: dict[str, str]) -> list[str]:
    return collect_decision_keys(env_map)[1]


class DecisionPoolManager:
    """Facade compativel sobre ``llm.key_pool`` preservando relogio patchavel."""

    def __init__(self, read_registry: bool = True) -> None:
        self._lock = threading.Lock()
        self._states: list[KeyRecord] = []
        self._fallbacks: list[KeyRecord] = []
        self._rr: int = 0
        self._project_id = DEFAULT_GCP_PROJECT_ID
        self._project_name = DEFAULT_GCP_PROJECT_NAME
        self.reload(read_registry=read_registry)

    def reload(self, read_registry: bool = True) -> None:
        env_map: dict[str, str] = dict(os.environ)
        if read_registry:
            read_windows_registry_env(env_map, prefixes=("DECISION_API_", "GEMINI_API_KEY", "GOOGLE_", "GCP_PROJECT"))
        self._project_id = (
            env_map.get("GCP_PROJECT_NUMBER", "").strip()
            or env_map.get("GOOGLE_CLOUD_PROJECT_NUMBER", "").strip()
            or self._project_id
        )
        ded, fb = collect_decision_keys(env_map)
        with self._lock:
            self._states = [
                KeyRecord(key=k, group="gemini_decision", index=i + 1, project_id=self._project_id)
                for i, k in enumerate(ded)
            ]
            self._fallbacks = [
                KeyRecord(key=k, group="gemini_decision_fallback", index=0, project_id=self._project_id) for k in fb
            ]
            self._rr = 0

    @property
    def project_id(self) -> str:
        return self._project_id

    @property
    def project_name(self) -> str:
        return self._project_name

    @property
    def has_credentials(self) -> bool:
        with self._lock:
            return bool(self._states or self._fallbacks)

    def total_dedicated_keys(self) -> int:
        return len(self._states)

    def next_key(self) -> str:
        now = time.monotonic()
        with self._lock:
            for bucket in (self._states, self._fallbacks):
                avail = [s for s in bucket if s.is_available(now)]
                if avail:
                    chosen = avail[self._rr % len(avail)]
                    self._rr += 1
                    return chosen.key
        raise RuntimeError(
            f"[DECISION POOL] Pool '{DECISION_POOL_NAME}' vazio e sem fallback GEMINI_API_KEY/GOOGLE_API_KEY."
        )

    def iter_candidate_keys(self) -> list[str]:
        now = time.monotonic()
        with self._lock:
            ded = [s.key for s in self._states if s.is_available(now)]
            fb = [s.key for s in self._fallbacks if s.is_available(now) and s.key not in ded]
            return ded + fb

    def mark_success(self, key: str) -> None:
        _ = _sha8(key)

    def mark_failure(self, key: str, status_code: int = 500, retry_after_s: float = 0.0) -> None:
        now = time.monotonic()
        with self._lock:
            for s in (*self._states, *self._fallbacks):
                if s.key == key:
                    s.record_failure(
                        now, status_code=status_code, retry_after_s=retry_after_s, default_429_s=_COOLDOWN_429_S
                    )

    def project_of(self, key: str) -> str:
        with self._lock:
            return self._project_id if any(s.key == key for s in (*self._states, *self._fallbacks)) else ""

    def telemetry(self) -> list[dict[str, Any]]:
        now = time.monotonic()
        with self._lock:
            return [
                {
                    "index": s.index,
                    "sha8": s.sha8,
                    "revoked": s.is_revoked,
                    "blocked_s": round(max(0.0, s.blocked_until - now), 1),
                    "dedicated": True,
                }
                for s in self._states
            ]


decision_pool_manager = DecisionPoolManager()
