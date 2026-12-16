"""Shim de compatibilidade do OpenRouterPoolManager apoiado em ``llm.key_pool``."""

from __future__ import annotations

import asyncio
from datetime import UTC, datetime, timedelta
import logging
import os
import threading
from typing import TypedDict
import weakref

from llm.key_pool import (
    DEFAULT_COOLDOWN_402_S,
    DEFAULT_COOLDOWN_429_S,
    DEFAULT_COOLDOWN_5XX_S,
    NAMED_OPENROUTER_KEY_VARS as _NAMED_OPENROUTER_KEY_VARS,
    RE_OPENROUTER_TIER as RE_TIER_KEY,
    collect_openrouter_tier_keys as _build_openrouter_pools,
    is_real_key_value as _is_real_key_value,
    key_sha8 as _key_sha8,
    read_windows_registry_env,
)

logger = logging.getLogger(__name__)
DEFAULT_COOLDOWN_429 = timedelta(seconds=DEFAULT_COOLDOWN_429_S)
DEFAULT_COOLDOWN_402 = timedelta(seconds=DEFAULT_COOLDOWN_402_S)
DEFAULT_COOLDOWN_SERVER_ERROR = timedelta(seconds=DEFAULT_COOLDOWN_5XX_S)


class KeyStats(TypedDict):
    key: str
    tier: int
    attempts: int
    successes: int
    failures: int
    consecutive_failures: int
    avg_latency_ms: float
    blocked_until: datetime | None
    is_revoked: bool


def _read_windows_registry_openrouter(env_map: dict[str, str]) -> None:
    """Hook patchavel por testes; delega ao leitor unificado de ``llm.key_pool``."""
    read_windows_registry_env(env_map, prefixes=("OPENROUTER_",))


def _init_key_stats(stats: dict[str, KeyStats], pools: dict[int, list[str]]) -> None:
    for tier, keys in pools.items():
        for key in keys:
            s8 = _key_sha8(key)
            if s8 not in stats:
                stats[s8] = {
                    "key": key,
                    "tier": tier,
                    "attempts": 0,
                    "successes": 0,
                    "failures": 0,
                    "consecutive_failures": 0,
                    "avg_latency_ms": 500.0,
                    "blocked_until": None,
                    "is_revoked": False,
                }


class OpenRouterPoolManager:
    """Facade compativel sobre o coletor e politicas de ``llm.key_pool``."""

    def __init__(self) -> None:
        self._loop_locks: dict[int, tuple[asyncio.AbstractEventLoop, asyncio.Lock]] = {}
        self._loop_locks_guard = threading.Lock()
        self._loop_refs: dict[int, weakref.ref[asyncio.AbstractEventLoop]] = {}
        self._sync_lock = threading.RLock()
        self._pools: dict[int, list[str]] = {1: [], 2: [], 3: [], 4: []}
        self._stats: dict[str, KeyStats] = {}
        self._tier_cursors: dict[int, int] = {1: 0, 2: 0, 3: 0, 4: 0}
        self.reload_from_environment()

    def _get_lock(self) -> asyncio.Lock:
        loop = asyncio.get_running_loop()
        lid = id(loop)
        with self._loop_locks_guard:
            for dead in [k for k, (lp, _) in self._loop_locks.items() if lp.is_closed() and lp is not loop]:
                self._loop_locks.pop(dead, None)
                self._loop_refs.pop(dead, None)
            entry = self._loop_locks.get(lid)
            ref = self._loop_refs.get(lid)
            if entry is None or entry[0] is not loop or (ref() if ref else None) is not loop:
                lock = asyncio.Lock()
                self._loop_locks[lid] = (loop, lock)
                self._loop_refs[lid] = weakref.ref(loop)
                return lock
            return entry[1]

    def reload_from_environment(self) -> None:
        env_map: dict[str, str] = dict(os.environ)
        _read_windows_registry_openrouter(env_map)
        with self._sync_lock:
            self._pools = _build_openrouter_pools(env_map)
            _init_key_stats(self._stats, self._pools)

    def get_pool_keys(self, tier: int) -> list[str]:
        with self._sync_lock:
            return list(self._pools.get(tier, []))

    def _score_key(self, s8: str) -> float:
        st = self._stats.get(s8)
        if not st:
            return 50.0
        if st["is_revoked"]:
            return -1000.0
        if st["blocked_until"] and datetime.now(UTC) < st["blocked_until"]:
            return -500.0
        if st["attempts"] == 0:
            return 80.0
        return (
            (st["successes"] / st["attempts"]) * 100.0
            - min(st["avg_latency_ms"] / 100.0, 30.0)
            - min(st["consecutive_failures"] * 15.0, 50.0)
        )

    @staticmethod
    def _authorized_tier_order(tier: int, allow_fallback: bool) -> list[int]:
        order = [tier]
        if allow_fallback:
            if tier == 2:
                order.extend([4, 1])
            elif tier == 4:
                order.append(3)
        return order

    def is_key_available(self, key: str) -> bool:
        with self._sync_lock:
            return self._score_key(_key_sha8(key)) > -400.0

    def has_available_key(self, tier: int | None = None) -> bool:
        tiers = [tier] if tier is not None else [1, 2, 3, 4]
        with self._sync_lock:
            return any(self._score_key(_key_sha8(k)) > -400.0 for t in tiers for k in self._pools.get(t, []))

    def get_ranked_keys_for_tier(self, tier: int, allow_fallback: bool = True) -> list[str]:
        ordered: list[str] = []
        seen: set[str] = set()
        with self._sync_lock:
            for t in self._authorized_tier_order(tier, allow_fallback):
                cands = self._pools.get(t, [])
                if not cands:
                    continue
                n = len(cands)
                cur = self._tier_cursors.get(t, 0) % n
                ranked = sorted(
                    ((i, cands[(cur + i) % n]) for i in range(n)),
                    key=lambda it: (-round(self._score_key(_key_sha8(it[1])), 3), it[0]),
                )
                for _, k in ranked:
                    if k not in seen and self._score_key(_key_sha8(k)) > -400.0:
                        ordered.append(k)
                        seen.add(k)
                self._tier_cursors[t] = (cur + 1) % n
        return ordered

    async def get_key_for_tier(self, tier: int, allow_fallback: bool = True) -> tuple[str | None, int]:
        async with self._get_lock():
            with self._sync_lock:
                for t in self._authorized_tier_order(tier, allow_fallback):
                    cands = self._pools.get(t, [])
                    if not cands:
                        continue
                    n = len(cands)
                    cur = self._tier_cursors.get(t, 0) % n
                    ranked = sorted(
                        ((i, cands[(cur + i) % n]) for i in range(n)),
                        key=lambda it: (-round(self._score_key(_key_sha8(it[1])), 3), it[0]),
                    )
                    for _, best in ranked:
                        if self._score_key(_key_sha8(best)) > -400.0:
                            self._tier_cursors[t] = (cur + 1) % n
                            return best, t
        return None, 0

    async def mark_success(self, key: str, latency_ms: float) -> None:
        s8 = _key_sha8(key)
        async with self._get_lock():
            st = self._stats.get(s8)
            if not st:
                return
            st["attempts"] += 1
            st["successes"] += 1
            st["consecutive_failures"] = 0
            st["blocked_until"] = None
            st["avg_latency_ms"] = (st["avg_latency_ms"] * 0.7) + (latency_ms * 0.3)

    async def mark_failure(self, key: str, status_code: int = 500, retry_after_s: float = 0.0) -> None:
        s8 = _key_sha8(key)
        now = datetime.now(UTC)
        async with self._get_lock():
            st = self._stats.get(s8)
            if not st:
                return
            st["attempts"] += 1
            st["failures"] += 1
            st["consecutive_failures"] += 1
            if status_code in (401, 403):
                st["is_revoked"] = True
            elif status_code == 402:
                st["blocked_until"] = now + DEFAULT_COOLDOWN_402
            elif status_code == 429:
                st["blocked_until"] = now + (
                    timedelta(seconds=retry_after_s) if retry_after_s > 0 else DEFAULT_COOLDOWN_429
                )
            elif status_code >= 500:
                st["blocked_until"] = now + DEFAULT_COOLDOWN_SERVER_ERROR

    def get_telemetry_summary(self) -> list[dict[str, str | int | float | bool]]:
        now = datetime.now(UTC)
        with self._sync_lock:
            return [
                {
                    "sha8": s8,
                    "tier": st["tier"],
                    "attempts": st["attempts"],
                    "successes": st["successes"],
                    "failures": st["failures"],
                    "avg_latency_ms": round(st["avg_latency_ms"], 1),
                    "is_blocked": bool(st["blocked_until"] and now < st["blocked_until"]),
                    "is_revoked": st["is_revoked"],
                    "score": round(self._score_key(s8), 1),
                }
                for s8, st in sorted(self._stats.items(), key=lambda x: (x[1]["tier"], x[0]))
            ]


openrouter_pool_manager = OpenRouterPoolManager()


def get_openrouter_pool() -> OpenRouterPoolManager:
    return openrouter_pool_manager
