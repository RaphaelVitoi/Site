"""Observatorio passivo e mascarado de pools e Registro Windows (Fleuma / Site).

Consome ``data/credential_registry.json`` (SSOT) e ``llm.key_pool`` sem daemon e sem
expor segredos em texto claro.
"""

from __future__ import annotations

import asyncio
from datetime import UTC, datetime
import hashlib
import hmac
import logging
import os
import re
import socket
import ssl
import time
from typing import TYPE_CHECKING, Any, TypedDict

import aiohttp
import certifi

from llm.key_pool import (
    get_key_pool,
    mask_secret,
)
from llm.key_pool import key_sha8 as _sha8
from llm.key_pool import load_credential_registry as _load_credential_registry
from llm.key_pool import read_registry_pair as _read_registry_pair_base

if TYPE_CHECKING:
    from database.queue_manager import QueueManager

logger = logging.getLogger(__name__)
_HMAC_BUDGET_SALT = b"sota_budget_pool_salt"


def _build_registry_state() -> tuple[Any, ...]:
    reg = _load_credential_registry()
    pool_policies: dict[str, tuple[str, str]] = {}
    pool_order: list[str] = []
    pool_matchers: list[tuple[str, re.Pattern[str], re.Pattern[str] | None]] = []
    for p in reg.get("pools", ()):
        name = str(p["name"])
        pool_order.append(name)
        pool_policies[name] = (str(p["role"]), str(p["policy"]))
        if m_rx := str(p.get("match_regex", "") or ""):
            f_rx = str(p.get("format_regex", "") or "")
            pool_matchers.append((name, re.compile(m_rx), re.compile(f_rx) if f_rx else None))
    return (
        frozenset(str(v) for v in reg.get("system_ignore_vars", ())),
        frozenset(str(v) for v in reg.get("non_secret_exact", ())),
        re.compile(str(reg["secret_value_regex"])),
        re.compile(str(reg["secret_name_regex"])),
        tuple(frozenset(str(x) for x in grp) for grp in reg.get("expected_alias_groups", ())),
        pool_policies,
        tuple(pool_order),
        tuple(pool_matchers),
        {str(k): str(v) for k, v in reg.get("role_hints", {}).items()},
    )


(
    _SYSTEM_IGNORE,
    _NON_SECRET_EXACT,
    _SECRET_VALUE_RE,
    _SECRET_NAME_RE,
    _EXPECTED_ALIAS_GROUPS,
    _POOL_POLICIES,
    _POOL_ORDER,
    _POOL_MATCHERS,
    _ROLE_HINTS,
) = _build_registry_state()

_AISTUDIO_POOLS = ("Pool Decision", "Gemini Texto", "Multimodal AI Studio")
_PROBE_ENDPOINTS: dict[str, tuple[str, str, str]] = {
    "aistudio": ("https://generativelanguage.googleapis.com/v1beta/models", "AI Studio", "key/quota"),
    "hf": ("https://huggingface.co/api/whoami-v2", "HF", "hf"),
    "ollama_cloud": ("https://ollama.com/api/tags", "ollama.com", "ollama"),
    "github": ("https://api.github.com/user", "GitHub", "github"),
}


class ObservatoryAnomaly(TypedDict):
    severity: str
    variable: str
    pool: str
    issue: str


def _is_secret_var(name: str, value: str | None) -> bool:
    return (
        False
        if name in _NON_SECRET_EXACT
        else bool((value and _SECRET_VALUE_RE.match(value)) or _SECRET_NAME_RE.search(name))
    )


def _mask_value(name: str, value: str | None) -> str:
    return mask_secret(name, value, is_secret=_is_secret_var(name, value))


def _classify_pool(name: str) -> tuple[str, re.Pattern[str] | None]:
    for pool_name, match_rx, fmt_rx in _POOL_MATCHERS:
        if match_rx.match(name):
            return pool_name, fmt_rx
    return "Ecossistema/Outros", None


def _read_registry_pair() -> tuple[dict[str, str], dict[str, str]]:
    return _read_registry_pair_base(ignore_vars=_SYSTEM_IGNORE)


def _compute_sync_state(u: str | None, m: str | None) -> str:
    if u is not None and m is not None and u == m:
        return "BOTH_EMPTY" if not u else "SYNCED"
    if u is not None and m is None:
        return "HKCU_ONLY"
    if m is not None and u is None:
        return "HKLM_ONLY"
    return "DIFF_VALUES"


def _collect_duplicate_anomalies(sha_to_vars: dict[str, list[tuple[str, str]]]) -> list[ObservatoryAnomaly]:
    found: list[ObservatoryAnomaly] = []
    for s8, occ in sha_to_vars.items():
        if len(occ) <= 1:
            continue
        var_set = {v for v, _ in occ}
        if any(var_set.issubset(grp) for grp in _EXPECTED_ALIAS_GROUPS):
            continue
        pools_seen = sorted({p for _, p in occ})
        found.append(
            {
                "severity": "FAIL" if len(pools_seen) == 1 else "WARN",
                "variable": ", ".join(sorted(var_set)),
                "pool": " / ".join(pools_seen),
                "issue": f"Chave duplicada/compartilhada (sha8={s8})",
            }
        )
    return found


def _probe_target(var_name: str, pool: str, value: str) -> tuple[str, str] | None:
    if not value:
        return None
    if value.startswith("sk-or-v1-"):
        return ("openrouter", value)
    if value.startswith(("AQ.", "AIza")) and (
        pool in _AISTUDIO_POOLS
        or var_name in ("GOOGLE_JULES_API_KEY", "JULES_API_KEY", "GOOGLE_STITCH_API_KEY", "STITCH_API_KEY")
    ):
        return ("aistudio", value)
    if var_name == "HF_TOKEN":
        return ("hf", value)
    if var_name in ("OLLAMA_API_KEY", "OLLAMA_CLOUD_KEY"):
        return ("ollama_cloud", value)
    return ("github", value) if var_name in ("GITHUB_TOKEN", "GITHUB_PAT_FINE_GRAINED") else None


async def _probe_single(
    session: aiohttp.ClientSession, sem: asyncio.Semaphore, kind: str, secret: str
) -> tuple[str, bool, float | None, str]:
    async with sem:
        t0 = time.monotonic()
        try:
            if kind == "openrouter":
                async with session.get(
                    "https://openrouter.ai/api/v1/auth/key", headers={"Authorization": f"Bearer {secret}"}
                ) as resp:
                    ms = round((time.monotonic() - t0) * 1000.0, 1)
                    if resp.status != 200:
                        return f"HTTP {resp.status}", False, ms, "auth err"
                    info = (await resp.json(content_type=None)).get("data", {})
                    return "200 OK", True, ms, ("free" if info.get("is_free_tier") else "paid")
            url, ok_note, err_note = _PROBE_ENDPOINTS[kind]
            if kind == "aistudio":
                req = session.get(url, params={"pageSize": "1", "key": secret})
            else:
                headers = {"Authorization": f"Bearer {secret}"}
                if kind == "github":
                    headers["User-Agent"] = "sota-observatory"
                req = session.get(url, headers=headers)
            async with req as resp:
                ms = round((time.monotonic() - t0) * 1000.0, 1)
                if resp.status == 200:
                    return "200 OK", True, ms, ok_note
                return f"HTTP {resp.status}", False, ms, err_note
        except TimeoutError:
            return "TIMEOUT", False, None, ">8s"
        except aiohttp.ClientError as exc:
            return "OFFLINE", False, None, type(exc).__name__


async def _run_live_probes(items: list[tuple[str, str, str]]) -> dict[str, tuple[str, bool, float | None, str]]:
    unique: dict[tuple[str, str], list[str]] = {}
    for vn, pool, val in items:
        if tgt := _probe_target(vn, pool, val):
            unique.setdefault(tgt, []).append(vn)
    if not unique:
        return {}
    ssl_ctx = ssl.create_default_context(cafile=certifi.where())
    ssl_ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    out: dict[str, tuple[str, bool, float | None, str]] = {}
    async with aiohttp.ClientSession(
        connector=aiohttp.TCPConnector(ssl=ssl_ctx, family=socket.AF_INET),
        timeout=aiohttp.ClientTimeout(total=8.0),
        trust_env=True,
    ) as session:
        targets = list(unique.items())
        sem = asyncio.Semaphore(8)
        results = await asyncio.gather(*(_probe_single(session, sem, k, s) for (k, s), _ in targets))
        for idx, (_t, names) in enumerate(targets):
            for vn in names:
                out[vn] = results[idx]
    return out


async def _load_db_health_map(manager: QueueManager | None) -> dict[str, dict[str, Any]]:
    if manager is None:
        return {}
    try:
        return {f"{r['provider']}:{r['key_hash']}": r for r in await manager.get_key_health_report(window_minutes=1440)}
    except Exception as exc:  # noqa: BLE001
        logger.debug("Falha ao consultar get_key_health_report: %s", exc)
        return {}


def _lookup_db_stat(primary: str, db_map: dict[str, dict[str, Any]]) -> dict[str, Any] | None:
    if not primary or not db_map:
        return None
    for prov in ("openrouter", "gemini", "ollama", "local"):
        fp = hmac.new(_HMAC_BUDGET_SALT, f"{prov}:{primary}".encode(), hashlib.sha256).hexdigest()[:24]
        if stat := (db_map.get(f"{prov}:{fp}") or db_map.get(f"{prov}:{prov}:sha256:{fp}")):
            return stat
    return None


RegistryMeta = tuple[str, str, bool, str | None, str | None, str | None, bool | None, str]
LiveProbeResult = tuple[str, bool, float | None, str]


def _collect_sync_anomalies(name: str, pool: str, is_secret: bool, sync: str) -> list[ObservatoryAnomaly]:
    if sync == "DIFF_VALUES":
        return [
            {
                "severity": "FAIL" if is_secret else "WARN",
                "variable": name,
                "pool": pool,
                "issue": "Valor HKCU difere de HKLM",
            }
        ]
    if sync in ("HKCU_ONLY", "HKLM_ONLY") and is_secret:
        return [{"severity": "WARN", "variable": name, "pool": pool, "issue": f"Espelhamento incompleto ({sync})"}]
    return []


def _collect_entry_anomalies(
    name: str, pool: str, is_secret: bool, fmt_ok: bool | None, sync: str
) -> list[ObservatoryAnomaly]:
    found = _collect_sync_anomalies(name, pool, is_secret, sync)
    if fmt_ok is False:
        found.append({"severity": "FAIL", "variable": name, "pool": pool, "issue": "Formato invalido para o pool"})
    return found


def _classify_registry_entry(
    name: str, u: str | None, m: str | None, flt: str
) -> tuple[str, str, bool, bool | None, str] | None:
    pool, rx = _classify_pool(name)
    if flt and flt not in pool.lower() and flt not in name.lower():
        return None
    primary = u if (u is not None and u != "") else (m or "")
    is_secret = _is_secret_var(name, u) or _is_secret_var(name, m)
    fmt_ok = bool(rx.match(primary)) if (rx and primary) else None
    sync = _compute_sync_state(u, m)
    return pool, primary, is_secret, fmt_ok, sync


def _collect_registry_metadata(
    hkcu: dict[str, str], hklm: dict[str, str], pool_filter: str
) -> tuple[dict[str, str], list[tuple[str, str, str]], list[RegistryMeta], list[ObservatoryAnomaly]]:
    all_names = sorted({*hkcu.keys(), *hklm.keys()}, key=lambda s: re.sub(r"\d+", lambda m: m.group(0).zfill(4), s))
    flt = pool_filter.strip().lower()
    raw_values: dict[str, str] = {}
    probe_items: list[tuple[str, str, str]] = []
    meta: list[RegistryMeta] = []
    anomalies: list[ObservatoryAnomaly] = []
    sha_to_vars: dict[str, list[tuple[str, str]]] = {}

    for name in all_names:
        u, m, process_value = hkcu.get(name), hklm.get(name), os.environ.get(name)
        classified = _classify_registry_entry(name, u, m, flt)
        if classified is None:
            continue
        pool, primary, is_secret, fmt_ok, sync = classified
        anomalies.extend(_collect_entry_anomalies(name, pool, is_secret, fmt_ok, sync))
        if is_secret and primary:
            raw_values[name] = primary
            probe_items.append((name, pool, primary))
            sha_to_vars.setdefault(_sha8(primary), []).append((name, pool))
        meta.append((name, pool, is_secret, u, m, process_value, fmt_ok, sync))

    anomalies.extend(_collect_duplicate_anomalies(sha_to_vars))
    return raw_values, probe_items, meta, anomalies


def _entry_health(
    name: str,
    primary: str,
    fmt_ok: bool | None,
    live_map: dict[str, LiveProbeResult],
    db_map: dict[str, dict[str, Any]],
) -> tuple[str, bool | None, float | None, str]:
    hint = _ROLE_HINTS.get(name, f"len={len(primary)}" if primary else "empty")
    live_result = live_map.get(name)
    if live_result is not None:
        health_label, health_ok, latency, note = live_result
        role_hint = f"{hint} \u00b7 {note}" if note else hint
        return health_label, health_ok, latency, role_hint

    db_stat = _lookup_db_stat(primary, db_map)
    if db_stat:
        attempts = int(db_stat.get("attempts", 0))
        successes = int(db_stat.get("successes", 0))
        percentage = round(100.0 * successes / attempts) if attempts else 0
        raw_latency = db_stat.get("avg_latency_ms")
        latency = round(float(raw_latency), 1) if raw_latency is not None else None
        return f"DB {percentage}% ({successes}/{attempts})", percentage >= 70, latency, hint
    return "READY", fmt_ok, None, hint


def _process_state(process_value: str | None, primary: str) -> str:
    if process_value is None:
        return "UNSET"
    if process_value == primary:
        return "MATCH"
    return "STALE_OR_DIFF"


def _build_observatory_entries(
    meta: list[RegistryMeta],
    raw_values: dict[str, str],
    live_map: dict[str, LiveProbeResult],
    db_map: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    entries = []
    for name, pool, is_secret, user_value, machine_value, process_value, fmt_ok, sync in meta:
        if not is_secret:
            continue
        primary = raw_values.get(name, "")
        health_label, health_ok, latency, role_hint = _entry_health(name, primary, fmt_ok, live_map, db_map)
        entries.append(
            {
                "pool": pool,
                "variable": name,
                "mask": _mask_value(name, primary or user_value or machine_value),
                "sha8": _sha8(primary),
                "sync": sync,
                "process": _process_state(process_value, primary),
                "format_valid": fmt_ok,
                "health_label": health_label,
                "health_ok": health_ok,
                "latency_ms": latency,
                "role_hint": role_hint,
            }
        )
    return entries


def _build_pool_summaries(entries: list[dict[str, Any]], has_live: bool) -> list[dict[str, Any]]:
    summaries = []
    for pool_name in _POOL_ORDER:
        pool_entries = [entry for entry in entries if entry["pool"] == pool_name]
        if not pool_entries:
            continue
        latencies = [entry["latency_ms"] for entry in pool_entries if entry["latency_ms"] is not None]
        ok_count = sum(1 for entry in pool_entries if entry["health_ok"] is True)
        role_desc, policy = _POOL_POLICIES[pool_name]
        if has_live:
            health_label = f"{ok_count}/{len(pool_entries)} OK"
        elif latencies:
            health_label = f"DB {ok_count}/{len(pool_entries)} OK"
        else:
            health_label = "READY (offline)"
        summaries.append(
            {
                "pool": pool_name,
                "total_vars": len(pool_entries),
                "synced": sum(1 for entry in pool_entries if entry["sync"] == "SYNCED"),
                "invalid_fmt": sum(1 for entry in pool_entries if entry["format_valid"] is False),
                "role": role_desc,
                "policy": policy,
                "health_label": health_label,
                "avg_latency_ms": round(sum(latencies) / len(latencies), 1) if latencies else None,
            }
        )
    return summaries


def _p95_latency(entries: list[dict[str, Any]]) -> float | None:
    latencies = sorted(entry["latency_ms"] for entry in entries if entry["latency_ms"] is not None)
    if not latencies:
        return None
    index = max(0, min(len(latencies) - 1, int((len(latencies) - 1) * 0.95)))
    return latencies[index]


async def collect_observatory_snapshot(
    manager: QueueManager | None = None, *, live: bool = False, pool_filter: str = ""
) -> dict[str, Any]:
    """Coleta snapshot mascarado de pools, Registro Windows, runtime unificado e DB."""
    hkcu, hklm = _read_registry_pair()
    raw_values, probe_items, meta, anomalies = _collect_registry_metadata(hkcu, hklm, pool_filter)
    db_map = await _load_db_health_map(manager)
    live_map = await _run_live_probes(probe_items) if live else {}
    runtime_overview = get_key_pool().telemetry_overview()
    entries = _build_observatory_entries(meta, raw_values, live_map, db_map)
    has_live = bool(live and live_map)
    summaries = _build_pool_summaries(entries, has_live)
    return {
        "timestamp": datetime.now(UTC).isoformat(),
        "mode": "live" if live else "offline",
        "total_vars": len(entries),
        "total_synced": sum(1 for entry in entries if entry["sync"] == "SYNCED"),
        "anomalies_count": len(anomalies),
        "fails_count": sum(1 for anomaly in anomalies if anomaly["severity"] == "FAIL"),
        "warns_count": sum(1 for anomaly in anomalies if anomaly["severity"] == "WARN"),
        "p95_latency_ms": _p95_latency(entries),
        "openrouter_runtime_keys": sum(
            runtime_overview.get(f"openrouter_t{tier}", {}).get("total", 0) for tier in (1, 2, 3, 4)
        ),
        "runtime_pools": runtime_overview,
        "summaries": summaries,
        "entries": entries,
        "anomalies": anomalies,
    }
