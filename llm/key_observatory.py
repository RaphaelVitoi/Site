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
    return (
        "HKCU_ONLY"
        if (u is not None and m is None)
        else ("HKLM_ONLY" if (m is not None and u is None) else "DIFF_VALUES")
    )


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
            req = (
                session.get(url, params={"pageSize": "1", "key": secret})
                if kind == "aistudio"
                else session.get(
                    url,
                    headers={
                        "Authorization": f"Bearer {secret}",
                        **({"User-Agent": "sota-observatory"} if kind == "github" else {}),
                    },
                )
            )
            async with req as resp:
                ms = round((time.monotonic() - t0) * 1000.0, 1)
                return (
                    ("200 OK", True, ms, ok_note)
                    if resp.status == 200
                    else (f"HTTP {resp.status}", False, ms, err_note)
                )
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


async def collect_observatory_snapshot(
    manager: QueueManager | None = None, *, live: bool = False, pool_filter: str = ""
) -> dict[str, Any]:
    """Coleta snapshot mascarado de pools, Registro Windows, runtime unificado e DB."""
    hkcu, hklm = _read_registry_pair()
    all_names = sorted({*hkcu.keys(), *hklm.keys()}, key=lambda s: re.sub(r"\d+", lambda m: m.group(0).zfill(4), s))
    flt = pool_filter.strip().lower()
    db_map = await _load_db_health_map(manager)
    raw_values, probe_items, meta, anomalies, sha_to_vars = {}, [], [], [], {}

    for name in all_names:
        pool, rx = _classify_pool(name)
        if flt and flt not in pool.lower() and flt not in name.lower():
            continue
        u, m, p = hkcu.get(name), hklm.get(name), os.environ.get(name)
        primary = u if (u is not None and u != "") else (m or "")
        is_secret = _is_secret_var(name, u) or _is_secret_var(name, m)
        fmt_ok = bool(rx.match(primary)) if (rx and primary) else None
        sync = _compute_sync_state(u, m)
        if sync == "DIFF_VALUES":
            anomalies.append(
                {
                    "severity": "FAIL" if is_secret else "WARN",
                    "variable": name,
                    "pool": pool,
                    "issue": "Valor HKCU difere de HKLM",
                }
            )
        elif sync in ("HKCU_ONLY", "HKLM_ONLY") and is_secret:
            anomalies.append(
                {"severity": "WARN", "variable": name, "pool": pool, "issue": f"Espelhamento incompleto ({sync})"}
            )
        if fmt_ok is False:
            anomalies.append(
                {"severity": "FAIL", "variable": name, "pool": pool, "issue": "Formato invalido para o pool"}
            )
        if is_secret and primary:
            raw_values[name] = primary
            probe_items.append((name, pool, primary))
            sha_to_vars.setdefault(_sha8(primary), []).append((name, pool))
        meta.append((name, pool, is_secret, u, m, p, fmt_ok, sync))

    anomalies.extend(_collect_duplicate_anomalies(sha_to_vars))
    live_map = await _run_live_probes(probe_items) if live else {}
    runtime_overview = get_key_pool().telemetry_overview()

    entries = []
    for name, pool, is_secret, u, m, p, fmt_ok, sync in meta:
        if not is_secret:
            continue
        primary = raw_values.get(name, "")
        hint = _ROLE_HINTS.get(name, f"len={len(primary)}" if primary else "empty")
        if live_res := live_map.get(name):
            h_lbl, h_ok, lat, note = live_res
            role_hint = f"{hint} \u00b7 {note}" if note else hint
        elif db_stat := _lookup_db_stat(primary, db_map):
            att, ok_c = int(db_stat.get("attempts", 0)), int(db_stat.get("successes", 0))
            pct = round(100.0 * ok_c / att) if att else 0
            raw_lat = db_stat.get("avg_latency_ms")
            h_lbl, h_ok, lat, role_hint = (
                f"DB {pct}% ({ok_c}/{att})",
                pct >= 70,
                (round(float(raw_lat), 1) if raw_lat is not None else None),
                hint,
            )
        else:
            h_lbl, h_ok, lat, role_hint = "READY", fmt_ok, None, hint
        entries.append(
            {
                "pool": pool,
                "variable": name,
                "mask": _mask_value(name, primary or u or m),
                "sha8": _sha8(primary),
                "sync": sync,
                "process": "UNSET" if p is None else ("MATCH" if p == primary else "STALE_OR_DIFF"),
                "format_valid": fmt_ok,
                "health_label": h_lbl,
                "health_ok": h_ok,
                "latency_ms": lat,
                "role_hint": role_hint,
            }
        )

    has_live = bool(live and live_map)
    summaries = []
    for p_name in _POOL_ORDER:
        pe = [e for e in entries if e["pool"] == p_name]
        if not pe:
            continue
        lats = [e["latency_ms"] for e in pe if e["latency_ms"] is not None]
        ok_cnt = sum(1 for e in pe if e["health_ok"] is True)
        role_desc, policy = _POOL_POLICIES[p_name]
        summaries.append(
            {
                "pool": p_name,
                "total_vars": len(pe),
                "synced": sum(1 for e in pe if e["sync"] == "SYNCED"),
                "invalid_fmt": sum(1 for e in pe if e["format_valid"] is False),
                "role": role_desc,
                "policy": policy,
                "health_label": (
                    f"{ok_cnt}/{len(pe)} OK"
                    if has_live
                    else (f"DB {ok_cnt}/{len(pe)} OK" if lats else "READY (offline)")
                ),
                "avg_latency_ms": round(sum(lats) / len(lats), 1) if lats else None,
            }
        )

    all_lats = sorted(e["latency_ms"] for e in entries if e["latency_ms"] is not None)
    p95 = all_lats[max(0, min(len(all_lats) - 1, int((len(all_lats) - 1) * 0.95)))] if all_lats else None
    return {
        "timestamp": datetime.now(UTC).isoformat(),
        "mode": "live" if live else "offline",
        "total_vars": len(entries),
        "total_synced": sum(1 for e in entries if e["sync"] == "SYNCED"),
        "anomalies_count": len(anomalies),
        "fails_count": sum(1 for a in anomalies if a["severity"] == "FAIL"),
        "warns_count": sum(1 for a in anomalies if a["severity"] == "WARN"),
        "p95_latency_ms": p95,
        "openrouter_runtime_keys": sum(
            runtime_overview.get(f"openrouter_t{t}", {}).get("total", 0) for t in (1, 2, 3, 4)
        ),
        "runtime_pools": runtime_overview,
        "summaries": summaries,
        "entries": entries,
        "anomalies": anomalies,
    }
