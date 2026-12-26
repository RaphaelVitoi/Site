"""Failover cloud fail-loud integrado ao UnifiedKeyPool (Gemini -> OpenRouter)."""

from __future__ import annotations

from collections.abc import AsyncGenerator
import json
import logging
import time
from typing import Any

import aiohttp
from fastapi import Request

from engine.inference.ollama_client import ProviderStreamError
from llm.key_pool import UnifiedKeyPool, get_key_pool

logger = logging.getLogger(__name__)

_SSE_PREFIX = "data: "
_SSE_DONE = "[DONE]"
_JSON_CONTENT = "application/json"
_CLOUD_TIMEOUT = aiohttp.ClientTimeout(total=60.0, sock_connect=5.0, sock_read=30.0)
_GEMINI_OPENAI_URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
_OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def build_cloud_payload(req: Any, model_name: str, messages: list[dict[str, str]]) -> dict[str, Any]:
    """Monta payload OpenAI-compat para Gemini e OpenRouter."""
    payload: dict[str, Any] = {
        "model": model_name,
        "messages": messages,
        "stream": True,
        "temperature": req.temperature if req.temperature is not None else 0.0,
        "max_tokens": req.max_tokens,
    }
    if req.response_format:
        if "type" in req.response_format:
            payload["response_format"] = req.response_format
        else:
            payload["response_format"] = {
                "type": "json_schema",
                "json_schema": {"name": "structured_output", "schema": req.response_format, "strict": True},
            }
    if req.tools:
        payload["tools"] = req.tools
    return payload


def resolve_openrouter_model_id(cloud_model: str) -> str:
    """Prefixa google/ apenas quando o identificador ainda nao declara namespace provedor/modelo."""
    cleaned = cloud_model.strip()
    return cleaned if "/" in cleaned else f"google/{cleaned}"


def _parse_sse_chunk(line_str: str, label: str) -> str:
    """Extrai delta.content de linha SSE OpenAI-compat."""
    if not line_str.startswith(_SSE_PREFIX):
        return ""
    data_content = line_str[len(_SSE_PREFIX) :].strip()
    if data_content == _SSE_DONE:
        return _SSE_DONE
    try:
        choices = json.loads(data_content).get("choices") or []
        if not choices:
            return ""
        return str(choices[0].get("delta", {}).get("content") or "")
    except (json.JSONDecodeError, KeyError, IndexError, TypeError) as exc:
        logger.debug("[%s] Chunk SSE ignorado: %s", label, exc)
        return ""


def _parse_retry_after(header_val: str | None) -> float:
    if not header_val:
        return 0.0
    try:
        return max(0.0, float(header_val.strip()))
    except ValueError:
        return 0.0


async def _raise_http_error(resp: aiohttp.ClientResponse, label: str) -> None:
    err_txt = (await resp.text())[:300]
    retry_after = _parse_retry_after(resp.headers.get("Retry-After"))
    err = ProviderStreamError(label, resp.status, err_txt)
    err.retry_after_s = retry_after  # type: ignore[attr-defined]
    raise err


async def _iter_sse_chunks(
    resp: aiohttp.ClientResponse,
    request: Request,
    label: str,
) -> AsyncGenerator[str, None]:
    yielded = 0
    async for line in resp.content:
        if yielded and await request.is_disconnected():
            break
        line_str = line.decode("utf-8", errors="replace").strip()
        if not line_str:
            continue
        parsed = _parse_sse_chunk(line_str, label)
        if parsed == _SSE_DONE:
            break
        if parsed:
            yielded += 1
            yield parsed


def _record_key_failure(
    active_pool: UnifiedKeyPool,
    rec: Any,
    exc: ProviderStreamError,
    label: str,
    model_name: str,
) -> None:
    retry_after_s = float(getattr(exc, "retry_after_s", 0.0))
    active_pool.mark_failure(
        rec.key,
        status_code=exc.status_code,
        retry_after_s=retry_after_s,
        model=model_name,
        project_scope=(label == "GEMINI" and exc.status_code in (402, 429)),
        invalid_key=(exc.status_code in (401, 403)),
    )
    logger.warning("[%s] Chave %s falhou (HTTP %d); rotacionando.", label, rec.sha8, exc.status_code)


async def stream_openai_compat(
    request: Request,
    session: aiohttp.ClientSession,
    url: str,
    headers: dict[str, str],
    payload: dict[str, Any],
    label: str,
) -> AsyncGenerator[str, None]:
    """Consome stream SSE OpenAI-compat e levanta ProviderStreamError se falhar antes do 1o token."""
    yielded = 0
    try:
        async with session.post(url, json=payload, headers=headers, timeout=_CLOUD_TIMEOUT) as resp:
            if resp.status != 200:
                await _raise_http_error(resp, label)
            async for parsed in _iter_sse_chunks(resp, request, label):
                yielded += 1
                yield parsed
    except ProviderStreamError:
        if not yielded:
            raise
    except (aiohttp.ClientError, OSError) as exc:
        logger.warning("[%s] Falha de transporte: %s", label, exc)
        if not yielded:
            raise ProviderStreamError(label, 503, str(exc)) from exc

    if not yielded:
        raise ProviderStreamError(label, 502, f"{label} fechou stream sem entregar tokens.")


async def _stream_with_pool_rotation(
    *,
    req: Any,
    request: Request,
    session: aiohttp.ClientSession,
    messages: list[dict[str, str]],
    url: str,
    model_name: str,
    label: str,
    primary_group: str,
    fallback_groups: tuple[str, ...],
    explicit_key: str | None = None,
    pool: UnifiedKeyPool | None = None,
    max_attempts: int = 3,
) -> AsyncGenerator[str, None]:
    """Rotaciona chaves saudaveis no UnifiedKeyPool em falhas pre-primeiro-token."""
    active_pool = pool or get_key_pool()
    payload = build_cloud_payload(req, model_name, messages)

    if explicit_key:
        headers = {"Authorization": f"Bearer {explicit_key}", "Content-Type": _JSON_CONTENT}
        async for chunk in stream_openai_compat(request, session, url, headers, payload, label):
            yield chunk
        return

    tried_keys: set[str] = set()
    last_error: ProviderStreamError | None = None
    for _ in range(max_attempts):
        rec = active_pool.acquire(primary_group, model=model_name, fallback_groups=fallback_groups)
        if rec is None or rec.sha8 in tried_keys:
            break
        tried_keys.add(rec.sha8)
        headers = {"Authorization": f"Bearer {rec.key}", "Content-Type": _JSON_CONTENT}
        t0 = time.perf_counter()
        yielded = False
        try:
            async for chunk in stream_openai_compat(request, session, url, headers, payload, label):
                yielded = True
                yield chunk
        except ProviderStreamError as exc:
            last_error = exc
            _record_key_failure(active_pool, rec, exc, label, model_name)
            continue

        if yielded:
            active_pool.mark_success(rec.key, latency_ms=(time.perf_counter() - t0) * 1000.0, model=model_name)
            return

    if last_error is not None:
        raise last_error
    raise ProviderStreamError(label, 503, f"Nenhuma chave disponivel no pool ({primary_group}).")


async def stream_gemini_with_pool(
    req: Any,
    request: Request,
    session: aiohttp.ClientSession,
    messages: list[dict[str, str]],
    cloud_model: str,
    *,
    explicit_key: str | None = None,
    pool: UnifiedKeyPool | None = None,
) -> AsyncGenerator[str, None]:
    """Streaming Gemini via UnifiedKeyPool (gemini_flash_lite -> gemini_decision_fallback)."""
    async for chunk in _stream_with_pool_rotation(
        req=req,
        request=request,
        session=session,
        messages=messages,
        url=_GEMINI_OPENAI_URL,
        model_name=cloud_model,
        label="GEMINI",
        primary_group="gemini_flash_lite",
        fallback_groups=("gemini_decision_fallback",),
        explicit_key=explicit_key,
        pool=pool,
    ):
        yield chunk


async def stream_openrouter_with_pool(
    req: Any,
    request: Request,
    session: aiohttp.ClientSession,
    messages: list[dict[str, str]],
    cloud_model: str,
    *,
    explicit_key: str | None = None,
    pool: UnifiedKeyPool | None = None,
) -> AsyncGenerator[str, None]:
    """Streaming OpenRouter via UnifiedKeyPool (openrouter_t1..t4)."""
    or_model = resolve_openrouter_model_id(cloud_model)
    async for chunk in _stream_with_pool_rotation(
        req=req,
        request=request,
        session=session,
        messages=messages,
        url=_OPENROUTER_URL,
        model_name=or_model,
        label="OPENROUTER",
        primary_group="openrouter_t1",
        fallback_groups=("openrouter_t2", "openrouter_t3", "openrouter_t4"),
        explicit_key=explicit_key,
        pool=pool,
    ):
        yield chunk
