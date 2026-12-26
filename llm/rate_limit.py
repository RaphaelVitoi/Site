"""Rate limiting, pool de chaves e estado global limitado (substitui llm/budget.py)."""

from __future__ import annotations

import asyncio
import contextlib
from datetime import UTC, datetime, timedelta
import hashlib
import hmac
import logging
import os
import sys
import threading
import time
from typing import Any

from monitoring.telemetry import send_toast
from utils.env_loader import is_real_key_value, load_env

logger = logging.getLogger(__name__)

# =================================================
# ORCAMENTO COGNITIVO E EXCECOES
# =================================================
DAILY_API_BUDGET = 5000


class APIBudgetExhaustedError(Exception):
    """Excecao customizada para quando o orcamento de API e esgotado."""


class APIKeysExhaustedError(Exception):
    """Excecao disparada quando o pool de chaves SOTA esgota, exigindo preservacao da tarefa."""


# =================================================
# CARREGAMENTO DE CHAVES (CACHE DE PROCESSO)
# =================================================
ENV_KEYS = load_env()
ALL_ENV_VARS = {**os.environ, **ENV_KEYS}


def _is_real_key_value(value: str) -> bool:
    return is_real_key_value(value, revoked_raw=ALL_ENV_VARS.get("REVOKED_KEY_SUFFIXES", "XfUE"))


def _collect_keys(prefixes: tuple[str, ...], exclude_prefixes: tuple[str, ...] = ()) -> list[str]:
    keys: list[str] = []
    for k, v in ALL_ENV_VARS.items():
        key_name = k.upper()
        if not _is_real_key_value(v):
            continue
        if any(key_name.startswith(ex) for ex in exclude_prefixes):
            continue
        if any(key_name.startswith(pf) for pf in prefixes):
            keys.append(v)
    return list(dict.fromkeys(keys))


GEMINI_PRO_KEYS = _collect_keys(("GEMINI_PRO", "GOOGLE_PRO"))
GEMINI_FLASH_KEYS = _collect_keys(("GEMINI_FLASH", "GOOGLE_FLASH"))
GEMINI_KEYS = _collect_keys(
    ("GEMINI", "GOOGLE_API_KEY", "GOOGLE_KEY"),
    exclude_prefixes=(
        "GEMINI_CLI",
        "GEMINI_PRO",
        "GOOGLE_PRO",
        "GEMINI_FLASH",
        "GOOGLE_FLASH",
        "GEMINI_PROJECT",
        "GOOGLE_CLOUD_PROJECT",
    ),
)


def _collect_all_gemini_keys() -> list[str]:
    keys = list(dict.fromkeys(GEMINI_PRO_KEYS + GEMINI_FLASH_KEYS + GEMINI_KEYS))
    try:
        from llm.key_pool import get_key_pool  # noqa: PLC0415

        for k in get_key_pool().group_keys("gemini_flash_lite"):
            if k not in keys:
                keys.append(k)
    except Exception as exc:  # noqa: BLE001
        logger.debug("Falha ao coletar chaves adicionais do key_pool: %s", exc)
    return keys


GEMINI_ALL_KEYS = _collect_all_gemini_keys()


def _collect_openrouter_tier_keys(tier: int, prefix: str) -> list[str]:
    from llm.key_pool import get_key_pool  # noqa: PLC0415

    pool_keys = get_key_pool().group_keys(f"openrouter_t{tier}")
    if pool_keys:
        return pool_keys
    return _collect_keys((prefix,))


OPENROUTER_TIER1_KEYS = _collect_openrouter_tier_keys(1, "OPENROUTER_TIER1")
OPENROUTER_TIER2_KEYS = _collect_openrouter_tier_keys(2, "OPENROUTER_TIER2")
OPENROUTER_TIER3_KEYS = _collect_openrouter_tier_keys(3, "OPENROUTER_TIER3")
OPENROUTER_TIER4_KEYS = _collect_openrouter_tier_keys(4, "OPENROUTER_TIER4")

OPENROUTER_KEYS = list(
    dict.fromkeys(
        OPENROUTER_TIER1_KEYS
        + OPENROUTER_TIER2_KEYS
        + OPENROUTER_TIER3_KEYS
        + OPENROUTER_TIER4_KEYS
        + [
            v
            for k, v in ALL_ENV_VARS.items()
            if _is_real_key_value(v)
            and (
                k.upper().startswith("OPENROUTER") or k.upper().startswith("DEEPSEEK") or k.upper().startswith("LLAMA")
            )
            and "MODELS" not in k.upper()
            and "," not in v
            and "/" not in v
        ]
    )
)
ANTHROPIC_KEYS = _collect_keys(("ANTHROPIC", "CLAUDE"))


def _read_ollama_keys_from_reg_key(winreg_mod: Any, hkey: int, subkey: str) -> list[str]:
    found: list[str] = []
    try:
        with winreg_mod.OpenKey(hkey, subkey) as reg_key:
            for var_name in ("OLLAMA_API_KEY", "OLLAMA_CLOUD_KEY"):
                try:
                    val, _ = winreg_mod.QueryValueEx(reg_key, var_name)
                    if isinstance(val, str) and _is_real_key_value(val):
                        found.append(val.strip())
                except OSError:
                    pass
    except OSError:
        pass
    return found


def _read_ollama_registry_keys() -> list[str]:
    if sys.platform != "win32":
        return []
    try:
        import winreg  # noqa: PLC0415
    except ImportError:
        return []

    found: list[str] = []
    for hkey, subkey in (
        (winreg.HKEY_CURRENT_USER, r"Environment"),
        (winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment"),
    ):
        found.extend(_read_ollama_keys_from_reg_key(winreg, hkey, subkey))
    return found


def _collect_ollama_keys() -> list[str]:
    keys = [
        v
        for k, v in ALL_ENV_VARS.items()
        if k.upper() in {"OLLAMA_API_KEY", "OLLAMA_CLOUD_KEY"} and _is_real_key_value(v)
    ]
    keys.extend(_read_ollama_registry_keys())
    return list(dict.fromkeys(keys))


OLLAMA_KEYS = _collect_ollama_keys()
TAVILY_KEYS = _collect_keys(("TAVILY",))
PERPLEXITY_KEYS = _collect_keys(("PERPLEXITY",))
API_SECRET_TOKEN = ALL_ENV_VARS.get("API_SECRET_TOKEN", "")


def get_openrouter_key_for_tier(tier: int) -> tuple[str | None, int]:
    """Obtem chave OpenRouter mais saudavel para o tier solicitado via UnifiedKeyPool."""
    from llm.key_pool import get_key_pool  # noqa: PLC0415

    rec = get_key_pool().acquire(f"openrouter_t{tier}")
    return (rec.key, rec.index) if rec is not None else (None, 0)


# =================================================
# BLOCKLISTS, CACHES E LOCKS LIMITADOS
# =================================================
KEY_BLOCK_DURATION = timedelta(minutes=5)
KEY_BLOCKLIST: dict[str, datetime] = {}
GEMINI_MODEL_KEY_BLOCKLIST: dict[str, datetime] = {}

ROUTE_COOLDOWN_DURATION = timedelta(minutes=int(os.environ.get("ROUTE_COOLDOWN_MINUTES", "5")))
ROUTE_FAILURE_THRESHOLD = int(os.environ.get("ROUTE_FAILURE_THRESHOLD", "5"))
DEEPSEEK_ROUTE_COOLDOWN_DURATION = timedelta(minutes=int(os.environ.get("DEEPSEEK_ROUTE_COOLDOWN_MINUTES", "10")))
DEEPSEEK_ROUTE_FAILURE_THRESHOLD = int(os.environ.get("DEEPSEEK_ROUTE_FAILURE_THRESHOLD", "1"))
ROUTE_BLOCKLIST: dict[str, datetime] = {}
ROUTE_FAILURE_COUNTS: dict[str, int] = {}

_BLOCKLIST_MAX = 1024


def _purgar_blocklist_expirados(bloco: dict[str, datetime], agora: datetime) -> None:
    if len(bloco) <= _BLOCKLIST_MAX:
        return
    for chave in [k for k, exp in bloco.items() if exp <= agora]:
        bloco.pop(chave, None)
    while len(bloco) > _BLOCKLIST_MAX:
        bloco.pop(next(iter(bloco)), None)


async def _is_key_blocked(provider_key: str) -> bool:
    async with get_telemetry_lock():
        agora = datetime.now(UTC)
        _purgar_blocklist_expirados(KEY_BLOCKLIST, agora)
        expiry = KEY_BLOCKLIST.get(provider_key)
        if expiry:
            if expiry > agora:
                return True
            KEY_BLOCKLIST.pop(provider_key, None)
        return False


SYSTEM_PROMPT_CACHE: dict[str, str] = {}
SYSTEM_PROMPT_CACHE_MAX = 64


def cache_put_bounded(cache: dict[Any, Any], chave: object, valor: object, max_size: int) -> None:
    """Insere em dict global limitado com eviction FIFO ao atingir `max_size`."""
    if len(cache) >= max_size and chave not in cache:
        cache.pop(next(iter(cache)), None)
    cache[chave] = valor


_TELEMETRY_LOCKS: dict[int, tuple[asyncio.AbstractEventLoop, asyncio.Lock]] = {}
_TELEMETRY_THREADING_LOCK = threading.Lock()


def get_telemetry_lock() -> asyncio.Lock:
    loop = asyncio.get_running_loop()
    loop_id = id(loop)
    with _TELEMETRY_THREADING_LOCK:
        dead = [lid for lid, (loop_obj, _) in _TELEMETRY_LOCKS.items() if loop_obj.is_closed() and loop_obj is not loop]
        for lid in dead:
            _TELEMETRY_LOCKS.pop(lid, None)
        par = _TELEMETRY_LOCKS.get(loop_id)
        if par is None or par[0] is not loop:
            par = (loop, asyncio.Lock())
            _TELEMETRY_LOCKS[loop_id] = par
        return par[1]


_HMAC_BUDGET_SALT: bytes = b"sota_budget_pool_salt"


def _key_fingerprint(provider: str, key: str) -> str:
    msg = f"{provider}:{key}".encode()
    return hmac.new(_HMAC_BUDGET_SALT, msg, hashlib.sha256).hexdigest()[:24]


def _route_identifier(provider: str, model: str) -> str:
    return f"{provider}:{model}"


# =================================================
# TOKEN BUCKET ASSINCRONO MULTI-LOOP
# =================================================
class AsyncTokenBucket:
    """Rate limiter Token Bucket assincrono com estado compartilhado e lock por event loop."""

    def __init__(self, capacity: int, fill_rate_per_minute: int) -> None:
        self.capacity = capacity
        self.tokens = float(capacity)
        self.fill_rate_per_sec = fill_rate_per_minute / 60.0
        self.last_fill = time.monotonic()
        self._locks: dict[int, tuple[asyncio.AbstractEventLoop, asyncio.Lock]] = {}
        self._locks_guard = threading.Lock()
        self._state_guard = threading.Lock()
        self.starvation_events = 0
        self.last_consume = 0.0

    def _lock_for_loop(self) -> asyncio.Lock:
        loop = asyncio.get_running_loop()
        loop_id = id(loop)
        with self._locks_guard:
            dead = [
                lid for lid, (loop_obj, _) in _locks_items(self._locks) if loop_obj.is_closed() and loop_obj is not loop
            ]
            for lid in dead:
                self._locks.pop(lid, None)
            par = self._locks.get(loop_id)
            if par is None or par[0] is not loop:
                par = (loop, asyncio.Lock())
                self._locks[loop_id] = par
            return par[1]

    def reset(self) -> None:
        with self._state_guard:
            self.tokens = float(self.capacity)
            self.last_fill = time.monotonic()
            self.starvation_events = 0

    def _token_wait(self, tokens: float) -> float:
        if self.tokens >= tokens:
            return 0.0
        if self.fill_rate_per_sec > 0:
            return (tokens - self.tokens) / self.fill_rate_per_sec
        return 3600.0

    async def consume(self, tokens: float = 1.0) -> None:
        effective_tokens = max(0.0, min(float(tokens), float(self.capacity)))
        async with self._lock_for_loop():
            min_spacing = 1.0 / self.fill_rate_per_sec if self.fill_rate_per_sec > 0 else 4.2
            while True:
                with self._state_guard:
                    now = time.monotonic()
                    elapsed = now - self.last_fill
                    self.tokens = min(self.capacity, self.tokens + elapsed * self.fill_rate_per_sec)
                    self.last_fill = now

                    spacing_wait = max(0.0, min_spacing - (now - self.last_consume))
                    if self.tokens >= effective_tokens and spacing_wait <= 0.0:
                        self.tokens -= effective_tokens
                        self.last_consume = now
                        return

                    token_wait = self._token_wait(effective_tokens)
                    wait_time = max(spacing_wait, token_wait)
                    starved = self.tokens < effective_tokens
                    if starved:
                        self.starvation_events += 1
                    starvation_events = self.starvation_events

                if starved and starvation_events % 5 == 1:
                    with contextlib.suppress(ImportError):
                        send_toast(
                            "[WARN] Rate Limit Fallback SOTA",
                            f"Cota de API esgotada. Aguardando {wait_time:.1f}s para resfriar chaves.",
                            "warning",
                        )

                if starved:
                    logger.warning(
                        "[Rate Limiter SOTA] Starvation detectado. Aguardando %.2fs para %.2f tokens.",
                        wait_time,
                        effective_tokens,
                    )
                await asyncio.sleep(wait_time)

    def get_metrics(self) -> dict[str, Any]:
        return {
            "current_tokens": round(self.tokens, 2),
            "capacity": self.capacity,
            "starvation_events": self.starvation_events,
        }


def _locks_items(
    locks: dict[int, tuple[asyncio.AbstractEventLoop, asyncio.Lock]],
) -> list[tuple[int, tuple[asyncio.AbstractEventLoop, asyncio.Lock]]]:
    return list(locks.items())


GEMINI_PRO_RPM_PER_KEY = int(os.environ.get("GEMINI_PRO_RPM_PER_KEY", "4"))
GEMINI_FLASH_RPM_PER_KEY = int(os.environ.get("GEMINI_FLASH_RPM_PER_KEY", "14"))
TOTAL_PRO_RPM = GEMINI_PRO_RPM_PER_KEY * max(1, len(GEMINI_PRO_KEYS) + len(GEMINI_KEYS))
TOTAL_FLASH_RPM = GEMINI_FLASH_RPM_PER_KEY * max(1, len(GEMINI_FLASH_KEYS) + len(GEMINI_KEYS))

_RATE_LIMITERS: dict[str, AsyncTokenBucket] = {
    "gemini-pro": AsyncTokenBucket(capacity=TOTAL_PRO_RPM, fill_rate_per_minute=TOTAL_PRO_RPM),
    "gemini-flash": AsyncTokenBucket(capacity=TOTAL_FLASH_RPM, fill_rate_per_minute=TOTAL_FLASH_RPM),
}


def get_rate_limiter_for_model(model: str) -> AsyncTokenBucket:
    """Retorna o balde de tokens correto para o modelo."""
    if "pro" in model.lower():
        return _RATE_LIMITERS["gemini-pro"]
    return _RATE_LIMITERS["gemini-flash"]


global_rate_limiter = _RATE_LIMITERS["gemini-flash"]
