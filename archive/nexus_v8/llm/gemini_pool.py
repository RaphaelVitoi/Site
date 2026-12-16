"""Shim de compatibilidade do GeminiPoolManager apoiado em ``llm.key_pool``."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from enum import StrEnum
import logging
import os
import threading
from typing import Any

from llm.key_pool import (
    DEFAULT_COOLDOWN_429_S,
    DEFAULT_COOLDOWN_5XX_S,
    DEFAULT_GCP_PROJECT_ID,
    DEFAULT_GCP_PROJECT_NAME,
    collect_gemini_flash_keys as _collect_gemini_keys_from_map,
    is_real_key_value as _is_real_key_value,
    key_sha8 as _key_sha8,
    normalize_model_key as _normalize_model_key,
    read_windows_registry_env,
)

logger = logging.getLogger(__name__)
DEFAULT_COOLDOWN_429 = timedelta(seconds=DEFAULT_COOLDOWN_429_S)
DEFAULT_COOLDOWN_SERVER_ERROR = timedelta(seconds=DEFAULT_COOLDOWN_5XX_S)


class GeminiWorkload(StrEnum):
    ATOMIC_EDITS = "atomic_edits"
    TRIAGEM = "triagem"
    LINTING = "linting"
    GENERAL = "general"


class KeyStats:
    """Metricas por chave Gemini com isolamento de 429 por modelo."""

    def __init__(self, key: str, index: int) -> None:
        self.key = key
        self.sha8 = _key_sha8(key)
        self.index = index
        self.attempts = 0
        self.successes = 0
        self.failures = 0
        self.consecutive_failures = 0
        self.avg_latency_ms = 250.0
        self.blocked_until: datetime | None = None
        self.model_blocked_until: dict[str, datetime] = {}
        self.is_revoked = False
        self.last_used: datetime | None = None
        self.workload_counts: dict[str, int] = {w: 0 for w in GeminiWorkload}

    def is_available(self, model: str | None = None) -> bool:
        now = datetime.now(UTC)
        if self.is_revoked or (self.blocked_until and now < self.blocked_until):
            return False
        norm = _normalize_model_key(model)
        if norm:
            exp = self.model_blocked_until.get(norm)
            if exp and now < exp:
                return False
        return True

    def calculate_health_score(self, model: str | None = None) -> float:
        if self.is_revoked or not self.is_available(model=model):
            return 0.0
        if self.attempts == 0:
            return 90.0
        rate = (self.successes / self.attempts) * 100.0
        return max(0.0, rate - min(self.avg_latency_ms / 150.0, 25.0) - min(self.consecutive_failures * 15.0, 45.0))


class GeminiPoolManager:
    """Facade compativel sobre o coletor e primitivas de ``llm.key_pool``."""

    def __init__(self, read_registry: bool = True) -> None:
        self._lock = threading.RLock()
        self._keys: list[str] = []
        self._stats: dict[str, KeyStats] = {}
        self._round_robin_idx = 0
        self._project_id = DEFAULT_GCP_PROJECT_ID
        self._project_name = DEFAULT_GCP_PROJECT_NAME
        self.reload_from_environment(read_registry=read_registry)

    def reload_from_environment(self, read_registry: bool = True) -> None:
        env_map: dict[str, str] = dict(os.environ)
        if read_registry:
            read_windows_registry_env(env_map, prefixes=("GEMINI_",))
        with self._lock:
            self._project_id = env_map.get("GEMINI_PROJECT_ID", self._project_id)
            self._project_name = env_map.get("GEMINI_PROJECT_NAME", self._project_name)
            self._keys = _collect_gemini_keys_from_map(env_map, include_auxiliary=read_registry)
            for i, key in enumerate(self._keys):
                sha = _key_sha8(key)
                if sha not in self._stats:
                    self._stats[sha] = KeyStats(key=key, index=i + 1)

    def ensure_keys(self, keys: list[str]) -> None:
        with self._lock:
            for key in keys:
                val = (key or "").strip()
                if not _is_real_key_value(val):
                    continue
                sha = _key_sha8(val)
                if val not in self._keys:
                    self._keys.append(val)
                if sha not in self._stats:
                    self._stats[sha] = KeyStats(key=val, index=len(self._stats) + 1)

    def total_keys(self) -> int:
        with self._lock:
            return len(self._keys)

    def available_keys_count(self, model: str | None = None) -> int:
        with self._lock:
            return sum(1 for st in self._stats.values() if st.is_available(model=model))

    def get_key_for_workload(
        self, workload: GeminiWorkload | str = GeminiWorkload.TRIAGEM, model: str | None = None
    ) -> tuple[str, str]:
        norm = _normalize_model_key(model)
        with self._lock:
            if not self._keys:
                raise RuntimeError("[GEMINI POOL] Nenhuma chave Gemini configurada no ambiente.")
            avail = [st for st in self._stats.values() if st.is_available(model=model)]
            if not avail:
                expiries = [
                    max(dt for dt in (st.blocked_until, st.model_blocked_until.get(norm)) if dt)
                    for st in self._stats.values()
                    if not st.is_revoked and (st.blocked_until or st.model_blocked_until.get(norm))
                ]
                wait_s = max(0.0, (min(expiries) - datetime.now(UTC)).total_seconds()) if expiries else 0.0
                raise RuntimeError(
                    f"[GEMINI POOL] Todas as {len(self._keys)} chaves estao em cooldown (429). "
                    f"Proxima liberada em {wait_s:.1f}s."
                )
            healthy = [st for st in avail if st.calculate_health_score(model=model) >= 60.0]
            cands = sorted(healthy or avail, key=lambda st: st.index)
            chosen = cands[self._round_robin_idx % len(cands)]
            self._round_robin_idx = (self._round_robin_idx + 1) % 1_000_000
            chosen.last_used = datetime.now(UTC)
            w_key = str(workload)
            chosen.workload_counts[w_key if w_key in chosen.workload_counts else GeminiWorkload.GENERAL] += 1
            return chosen.key, chosen.sha8

    def mark_success(self, key: str, latency_ms: float, model: str | None = None) -> None:
        sha, norm = _key_sha8(key), _normalize_model_key(model)
        with self._lock:
            st = self._stats.get(sha)
            if not st:
                return
            st.attempts += 1
            st.successes += 1
            st.consecutive_failures = 0
            st.blocked_until = None
            if norm:
                st.model_blocked_until.pop(norm, None)
            st.avg_latency_ms = (st.avg_latency_ms * 0.7) + (latency_ms * 0.3)

    def mark_failure(
        self,
        key: str,
        status_code: int = 500,
        retry_after_s: float = 0.0,
        error_msg: str = "",
        model: str | None = None,
    ) -> None:
        sha, norm, now = _key_sha8(key), _normalize_model_key(model), datetime.now(UTC)
        with self._lock:
            st = self._stats.get(sha)
            if not st:
                return
            st.attempts += 1
            st.failures += 1
            st.consecutive_failures += 1
            if error_msg:
                logger.debug("[GEMINI POOL] sha8=%s: %s", sha, error_msg)
            if status_code in (401, 403):
                st.is_revoked = True
            elif status_code == 429:
                cd = timedelta(seconds=retry_after_s) if retry_after_s > 0 else DEFAULT_COOLDOWN_429
                if norm:
                    st.model_blocked_until[norm] = now + cd
                else:
                    st.blocked_until = now + cd
            elif status_code >= 500:
                st.blocked_until = now + DEFAULT_COOLDOWN_SERVER_ERROR

    def get_telemetry_summary(self, model: str | None = None) -> list[dict[str, Any]]:
        now, norm = datetime.now(UTC), _normalize_model_key(model)
        with self._lock:
            out: list[dict[str, Any]] = []
            for sha, st in sorted(self._stats.items(), key=lambda it: it[1].index):
                exps = [d for d in (st.blocked_until,) if d and d > now]
                if norm:
                    m_exp = st.model_blocked_until.get(norm)
                    if m_exp and m_exp > now:
                        exps.append(m_exp)
                else:
                    exps.extend(d for d in st.model_blocked_until.values() if d > now)
                out.append(
                    {
                        "index": st.index,
                        "sha8": sha,
                        "attempts": st.attempts,
                        "successes": st.successes,
                        "failures": st.failures,
                        "avg_latency_ms": round(st.avg_latency_ms, 1),
                        "is_blocked": bool(exps),
                        "cooldown_s": round((max(exps) - now).total_seconds(), 1) if exps else 0.0,
                        "is_revoked": st.is_revoked,
                        "health_score": round(st.calculate_health_score(model=model), 1),
                        "atomic_edits": st.workload_counts[GeminiWorkload.ATOMIC_EDITS],
                        "triagem": st.workload_counts[GeminiWorkload.TRIAGEM],
                        "linting": st.workload_counts[GeminiWorkload.LINTING],
                    }
                )
            return out

    def format_markdown_table(self) -> str:
        lines = [
            "| Chave | SHA-8 | Score | Sucessos / Tentativas | Latencia | Status | Carga (Edits / Triagem / Lint) |",
            "| :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
        for s in self.get_telemetry_summary():
            status = (
                "Revogada" if s["is_revoked"] else (f"Cooldown ({s['cooldown_s']}s)" if s["is_blocked"] else "Ativa")
            )
            lines.append(
                f"| #{s['index']} | `{s['sha8']}` | **{s['health_score']}** | "
                f"{s['successes']}/{s['attempts']} | {s['avg_latency_ms']} ms | {status} | "
                f"{s['atomic_edits']} / {s['triagem']} / {s['linting']} |"
            )
        return "\n".join(lines)


gemini_pool_manager = GeminiPoolManager()
