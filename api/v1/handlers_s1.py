"""Handlers HTTP da bancada System-1: packs, batch e gold labels.

Complementa ``handle_s1_decide``/``handle_s1_probe`` (handlers.py) sem inflar
aquele modulo. Rotas registradas em ``api/v1/server.py``:

  GET  /api/v1/s1/packs  -> catalogo de packs + telemetria + cache + bandas
  POST /api/v1/s1/batch  -> decide_s1 em lote com resumo p50/p95
  POST /api/v1/s1/gold   -> grava gold label (JSONL append-only em data/)
"""

from __future__ import annotations

import asyncio
from datetime import UTC, datetime
import json
import math
from pathlib import Path
import re
from typing import Any
from uuid import uuid4

from aiohttp import web

from api.v1.handler_support import INVALID_JSON_BODY, _internal_error, read_json_object

__all__ = ["handle_s1_batch", "handle_s1_gold", "handle_s1_packs"]

DATA_DIR = Path(__file__).resolve().parent.parent.parent / "data"
_PACK_ID_RE = re.compile(r"^[a-z0-9_-]{1,40}$")
_MAX_BATCH_ITEMS = 100
_ESCALATION_MODES = ("all", "unsettled_only")


def _error(message: str, status: int = 400) -> web.Response:
    return web.json_response({"status": "ERROR", "error": message}, status=status)


def _percentile(sorted_values: list[float], pct: float) -> float:
    if not sorted_values:
        return 0.0
    idx = min(len(sorted_values) - 1, max(0, math.ceil(pct * len(sorted_values)) - 1))
    return round(sorted_values[idx], 2)


def _summarize_batch(results: list[dict[str, Any]]) -> dict[str, Any]:
    ok_items = [r for r in results if r.get("ok")]
    latencies = sorted(float((r.get("result") or {}).get("latency_ms") or 0.0) for r in ok_items)
    by_engine: dict[str, int] = {}
    for item in ok_items:
        engine = str((item.get("result") or {}).get("engine") or "unknown")
        by_engine[engine] = by_engine.get(engine, 0) + 1
    return {
        "total": len(results),
        "ok": len(ok_items),
        "failed": len(results) - len(ok_items),
        "p50_ms": _percentile(latencies, 0.50),
        "p95_ms": _percentile(latencies, 0.95),
        "by_engine": by_engine,
    }


def _collect_s1_packs_payload() -> dict[str, Any]:
    from llm.gemini_decisions import s1_cache_stats, s1_telemetry_snapshot  # noqa: PLC0415
    from llm.s1_packs import list_s1_packs  # noqa: PLC0415
    from llm.vegaml_bridge import load_review_bands  # noqa: PLC0415

    return {
        "status": "SUCCESS",
        "packs": list_s1_packs(),
        "telemetry": s1_telemetry_snapshot(),
        "cache": s1_cache_stats(),
        "review_bands": load_review_bands(),
    }


async def handle_s1_packs(_request: web.Request) -> web.Response:
    """GET /api/v1/s1/packs -- catalogo, telemetria, cache e bandas de revisao."""
    try:
        payload = await asyncio.to_thread(_collect_s1_packs_payload)
        return web.json_response(payload)
    except Exception as exc:  # noqa: BLE001
        return _internal_error(exc, "handle_s1_packs")


def _resolve_batch_questions(data: dict[str, Any]) -> tuple[dict[str, Any] | None, web.Response | None]:
    """Questions padrao do lote: ``questions`` explicito ou ``pack_ids`` mesclados."""
    questions = data.get("questions")
    if isinstance(questions, dict) and questions:
        return questions, None
    pack_ids = data.get("pack_ids")
    if pack_ids is None:
        return None, None
    if not isinstance(pack_ids, list) or not pack_ids or not all(isinstance(p, str) for p in pack_ids):
        return None, _error("Parametro 'pack_ids' deve ser lista nao vazia de strings.")
    from llm.s1_packs import merge_s1_packs  # noqa: PLC0415

    try:
        return merge_s1_packs(pack_ids), None
    except KeyError as exc:
        return None, _error(str(exc.args[0]))


def _parse_batch_params(data: dict[str, Any]) -> tuple[dict[str, Any] | None, web.Response | None]:
    mode = data.get("escalation_mode", "unsettled_only")
    if mode not in _ESCALATION_MODES:
        return None, _error(f"escalation_mode invalido: use {'|'.join(_ESCALATION_MODES)}.")
    min_conf = data.get("min_confidence")
    if min_conf is not None:
        try:
            min_conf = float(min_conf)
        except (TypeError, ValueError):
            return None, _error("Parametro 'min_confidence' deve ser numero entre 0 e 1.")
        if not math.isfinite(min_conf) or not 0.0 <= min_conf <= 1.0:
            return None, _error("Parametro 'min_confidence' deve estar entre 0.0 e 1.0.")
    try:
        concurrency = int(data.get("max_concurrency", 4))
    except (TypeError, ValueError):
        return None, _error("Parametro 'max_concurrency' deve ser inteiro.")
    return {
        "escalation_mode": mode,
        "min_confidence": min_conf,
        "max_concurrency": max(1, min(concurrency, 16)),
        "prefer_cloud": bool(data.get("prefer_cloud", False)),
    }, None


async def handle_s1_batch(request: web.Request) -> web.Response:
    """POST /api/v1/s1/batch -- ``decide_s1`` em lote (1..100 itens) com resumo."""
    data, err_resp = await read_json_object(request, error_envelope=True)
    if err_resp is not None or data is None:
        return err_resp or _error(INVALID_JSON_BODY)
    items = data.get("items")
    if not isinstance(items, list) or not 1 <= len(items) <= _MAX_BATCH_ITEMS:
        return _error(f"Parametro 'items' deve ser lista com 1 a {_MAX_BATCH_ITEMS} itens.")
    if not all(isinstance(it, dict) and it.get("state") not in (None, "") for it in items):
        return _error("Cada item deve ser objeto com 'state' nao vazio.")
    default_questions, q_err = _resolve_batch_questions(data)
    if q_err is not None:
        return q_err
    params, p_err = _parse_batch_params(data)
    if p_err is not None or params is None:
        return p_err or _error("Parametros invalidos.")

    def _run() -> list[dict[str, Any]]:
        from llm.gemini_decisions import decide_s1_batch  # noqa: PLC0415

        return decide_s1_batch(items, default_questions=default_questions, **params)

    try:
        results = await asyncio.to_thread(_run)
    except Exception as exc:  # noqa: BLE001
        return _internal_error(exc, "handle_s1_batch")
    return web.json_response({"status": "SUCCESS", "results": results, "summary": _summarize_batch(results)})


def _gold_path(pack_id: str) -> Path:
    return DATA_DIR / f"vegaml_gold_{pack_id}.jsonl"


def _validate_gold_body(data: dict[str, Any]) -> tuple[dict[str, Any] | None, web.Response | None]:
    pack_id = data.get("pack_id")
    if not isinstance(pack_id, str) or not _PACK_ID_RE.fullmatch(pack_id):
        return None, _error("Parametro 'pack_id' invalido (use [a-z0-9_-], ate 40 chars).")
    state = data.get("state")
    questions = data.get("questions")
    expected = data.get("expected")
    if state in (None, "") or not isinstance(questions, dict) or not questions:
        return None, _error("Parametros 'state' e 'questions' (mapa nao vazio) sao obrigatorios.")
    if not isinstance(expected, dict) or not expected or not set(expected) <= set(questions):
        return None, _error("Parametro 'expected' deve mapear qids existentes em 'questions'.")
    from llm.gemini_decisions import normalize_questions  # noqa: PLC0415

    try:
        normalize_questions(questions)
    except ValueError as exc:
        return None, _error(str(exc)[:300])
    return {"pack_id": pack_id, "state": state, "questions": questions, "expected": expected}, None


async def handle_s1_gold(request: web.Request) -> web.Response:
    """POST /api/v1/s1/gold -- grava gold label em ``data/vegaml_gold_<pack>.jsonl``."""
    data, err_resp = await read_json_object(request, error_envelope=True)
    if err_resp is not None or data is None:
        return err_resp or _error(INVALID_JSON_BODY)
    valid, v_err = _validate_gold_body(data)
    if v_err is not None or valid is None:
        return v_err or _error("Parametros invalidos.")
    record: dict[str, Any] = {
        "id": f"gold-{uuid4().hex[:12]}",
        "state": valid["state"],
        "questions": valid["questions"],
        "expected": valid["expected"],
        "source": "s1-cascade-workbench",
        "pack_id": valid["pack_id"],
        "approved_at": datetime.now(UTC).isoformat(),
    }
    notes = data.get("notes")
    if isinstance(notes, str) and notes.strip():
        record["notes"] = notes.strip()[:500]
    path = _gold_path(valid["pack_id"])

    def _append() -> None:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")

    try:
        await asyncio.to_thread(_append)
    except OSError as exc:
        return _internal_error(exc, "handle_s1_gold")
    return web.json_response({"status": "SUCCESS", "id": record["id"], "file": path.name})
