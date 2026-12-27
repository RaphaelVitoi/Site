"""Cliente assincrono OpenAI-compatible para llama-server local (:9931)."""

from __future__ import annotations

from collections.abc import AsyncGenerator, Callable
import json
import logging
import os
import time
from typing import Any

import aiohttp
from fastapi import Request

from engine.inference.ollama_client import ProbeResult, ProviderStreamError

logger = logging.getLogger(__name__)

LLAMA_SERVER_BASE = os.environ.get("SOTA_LLAMA_SERVER_BASE", "http://127.0.0.1:9931").rstrip("/")
_PROBE_TIMEOUT = aiohttp.ClientTimeout(total=2.0, sock_connect=1.0, sock_read=1.5)
_STREAM_TIMEOUT = aiohttp.ClientTimeout(total=300.0, sock_connect=3.0, sock_read=120.0)

LLAMA_SERVER_MODEL_MAP: dict[str, str] = {
    "default": "ggml-org/gemma-4-E4B-it-GGUF:Q8_0",
    "e4b": "ggml-org/gemma-4-E4B-it-GGUF:Q8_0",
    "12b": "Gemma-4-E4B-Uncensored-HauhauCS-Aggressive-Q8_K_P",
    "qwen_1_5b": "qwen2.5-coder-1.5b-q8_0",
    "ling_tiny": "Ling-3.0-tiny-Q4_K_M",
    "minicpm": "MiniCPM5-1B-Q4_K_M",
    "gpt_oss_20b": "ggml-org/gpt-oss-20b-GGUF:MXFP4",
}


class LlamaServerHealthProbe:
    """Sonda real de /health em :9931 com cache TTL."""

    def __init__(
        self,
        probe_ttl_s: float = 5.0,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self.probe_ttl_s = probe_ttl_s
        self._clock = clock
        self._cache: tuple[float, ProbeResult] | None = None

    def invalidate_probe(self) -> None:
        self._cache = None

    async def check(self, session: aiohttp.ClientSession, base_url: str = LLAMA_SERVER_BASE) -> ProbeResult:
        now = self._clock()
        if self.probe_ttl_s > 0 and self._cache is not None:
            ts, cached_res = self._cache
            if (now - ts) < self.probe_ttl_s:
                return ProbeResult(
                    online=cached_res.online,
                    latency_ms=cached_res.latency_ms,
                    error=cached_res.error,
                    cached=True,
                )

        t0 = self._clock()
        url = f"{base_url.rstrip('/')}/health"
        try:
            async with session.get(url, timeout=_PROBE_TIMEOUT) as resp:
                elapsed_ms = round((self._clock() - t0) * 1000.0, 1)
                if resp.status == 200:
                    result = ProbeResult(online=True, latency_ms=elapsed_ms, error=None, cached=False)
                else:
                    result = ProbeResult(
                        online=False,
                        latency_ms=elapsed_ms,
                        error=f"HTTP {resp.status}",
                        cached=False,
                    )
        except Exception as exc:  # noqa: BLE001
            elapsed_ms = round((self._clock() - t0) * 1000.0, 1)
            result = ProbeResult(online=False, latency_ms=elapsed_ms, error=str(exc), cached=False)
        self._cache = (now, result)
        return result


def resolve_llama_server_model(model_alias: str, model_map: dict[str, str] | None = None) -> str:
    """Resolve alias logico para preset real servido por llama-server :9931."""
    mapping = model_map if model_map is not None else LLAMA_SERVER_MODEL_MAP
    return mapping.get(model_alias, mapping.get("default", model_alias))


def _parse_openai_sse_chunk(raw_line: str) -> str:
    """Extrai delta textual de uma linha SSE OpenAI (`data: {...}`)."""
    line = raw_line.strip()
    if not line or not line.startswith("data:"):
        return ""
    payload = line[5:].strip()
    if not payload or payload == "[DONE]":
        return ""
    try:
        data = json.loads(payload)
    except json.JSONDecodeError:
        return ""
    choices = data.get("choices")
    if not isinstance(choices, list) or not choices:
        return ""
    delta = choices[0].get("delta") if isinstance(choices[0], dict) else None
    content = delta.get("content") if isinstance(delta, dict) else None
    return content if isinstance(content, str) else ""


def _invalidar_probe(health_probe: LlamaServerHealthProbe | None) -> None:
    if health_probe is not None:
        health_probe.invalidate_probe()


async def _garantir_llama_online(
    session: aiohttp.ClientSession,
    base_url: str,
    health_probe: LlamaServerHealthProbe | None,
) -> None:
    if health_probe is None:
        return
    probe = await health_probe.check(session, base_url)
    if not probe.online:
        raise ProviderStreamError("llama-server", 503, probe.error or "offline")


async def _validar_resposta_http(
    resp: aiohttp.ClientResponse,
    health_probe: LlamaServerHealthProbe | None,
) -> None:
    if resp.status == 200:
        return
    detail = (await resp.text())[:300]
    _invalidar_probe(health_probe)
    raise ProviderStreamError("llama-server", resp.status, detail)


async def _iterar_chunks_sse(
    resp: aiohttp.ClientResponse,
    request: Request | None,
) -> AsyncGenerator[str, None]:
    async for raw in resp.content:
        if request is not None and await request.is_disconnected():
            return
        text = _parse_openai_sse_chunk(raw.decode("utf-8", errors="replace"))
        if text:
            yield text


async def stream_llama_server(
    session: aiohttp.ClientSession,
    messages: list[dict[str, str]],
    model_alias: str,
    *,
    base_url: str = LLAMA_SERVER_BASE,
    model_map: dict[str, str] | None = None,
    health_probe: LlamaServerHealthProbe | None = None,
    temperature: float = 0.4,
    max_tokens: int = 2048,
    request: Request | None = None,
) -> AsyncGenerator[str, None]:
    """Executa streaming SSE `/v1/chat/completions` no llama-server local (:9931)."""
    await _garantir_llama_online(session, base_url, health_probe)

    model_id = resolve_llama_server_model(model_alias, model_map)
    url = f"{base_url.rstrip('/')}/v1/chat/completions"
    payload: dict[str, Any] = {
        "model": model_id,
        "messages": messages,
        "stream": True,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    emitted = False
    try:
        async with session.post(url, json=payload, timeout=_STREAM_TIMEOUT) as resp:
            await _validar_resposta_http(resp, health_probe)
            async for text in _iterar_chunks_sse(resp, request):
                emitted = True
                yield text
    except ProviderStreamError:
        raise
    except Exception as exc:  # noqa: BLE001
        _invalidar_probe(health_probe)
        if not emitted:
            raise ProviderStreamError("llama-server", 503, str(exc)) from exc
        logger.warning("[LLAMA-SERVER] Stream interrompido apos 1o token: %s", exc)
