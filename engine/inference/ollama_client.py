"""Cliente assincrono Ollama, sonda de saude com TTL e opcoes termodinamicas."""

from __future__ import annotations

from collections.abc import AsyncGenerator, Callable
from dataclasses import dataclass
import json
import logging
import os
import time
from typing import Any

import aiohttp
from fastapi import Request

from engine.inference.routing import (
    DEFAULT_STOP_TOKENS,
    GEMMA4_E4B,
    MODEL_INFERENCE_PARAMS,
    OLLAMA_MODEL_MAP,
)

logger = logging.getLogger(__name__)

_OLLAMA_SOCK_READ = float(os.environ.get("SOTA_OLLAMA_SOCK_READ", "240"))
OLLAMA_TIMEOUT = aiohttp.ClientTimeout(total=600.0, sock_connect=3.0, sock_read=_OLLAMA_SOCK_READ)
_PROBE_TIMEOUT = aiohttp.ClientTimeout(total=2.5, sock_connect=1.5, sock_read=2.0)

_STATIC_GPU_LAYERS: dict[str, int] = {"12b": 26, "e4b": 18, "4b": 18, "e2b": 12}


class ProviderStreamError(RuntimeError):
    """Falha recuperavel ocorrida antes do primeiro token do provedor."""

    def __init__(self, provider: str, status_code: int, detail: str, *, retryable: bool = True) -> None:
        super().__init__(f"[{provider}] HTTP {status_code}: {detail}")
        self.provider = provider
        self.status_code = status_code
        self.detail = detail
        self.retryable = retryable


class InferenceUnavailableError(RuntimeError):
    """Todos os motores elegiveis falharam antes de entregar o primeiro token."""

    def __init__(self, detail: str, *, attempted_providers: tuple[str, ...] = ()) -> None:
        super().__init__(detail)
        self.detail = detail
        self.attempted_providers = attempted_providers


@dataclass(frozen=True)
class ProbeResult:
    """Resultado da sonda real ao daemon Ollama."""

    online: bool
    latency_ms: float
    error: str | None = None
    cached: bool = False


class OllamaHealthProbe:
    """Sonda real de /api/tags com cache TTL (padrao colhido do hybrid_router)."""

    def __init__(
        self,
        probe_ttl_s: float = 5.0,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self.probe_ttl_s = probe_ttl_s
        self._clock = clock
        self._cache: tuple[float, ProbeResult] | None = None

    def invalidate_probe(self) -> None:
        """Descarta o cache imediatamente apos erro real de conexao/inferencia."""
        self._cache = None

    async def check(self, session: aiohttp.ClientSession, ollama_base: str) -> ProbeResult:
        """Executa probe HTTP real ao Ollama respeitando o cache TTL."""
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
        url = f"{ollama_base.rstrip('/')}/api/tags"
        try:
            async with session.get(url, timeout=_PROBE_TIMEOUT) as resp:
                elapsed_ms = round((self._clock() - t0) * 1000.0, 1)
                if resp.status == 200:
                    result = ProbeResult(online=True, latency_ms=elapsed_ms, error=None, cached=False)
                else:
                    result = ProbeResult(
                        online=False,
                        latency_ms=elapsed_ms,
                        error=f"Ollama retornou HTTP {resp.status}",
                        cached=False,
                    )
        except (aiohttp.ClientError, OSError) as exc:
            elapsed_ms = round((self._clock() - t0) * 1000.0, 1)
            result = ProbeResult(online=False, latency_ms=elapsed_ms, error=str(exc), cached=False)

        self._cache = (self._clock(), result)
        return result


def parse_ollama_chunk(line_str: str) -> tuple[str, bool, str | None]:
    """Decodifica uma linha NDJSON do Ollama em (content, done, error_message)."""
    try:
        data = json.loads(line_str)
    except json.JSONDecodeError:
        return "", False, None
    if "error" in data:
        return "", True, str(data["error"])
    content = data.get("message", {}).get("content", "")
    if not content and "response" in data:
        content = data["response"]
    return str(content or ""), bool(data.get("done", False)), None


def sanitize_messages_for_gemma(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Funde system prompt no primeiro user message para evitar colapso de template Jinja."""
    sanitized: list[dict[str, Any]] = []
    system_prompt = ""
    for msg in messages:
        role = msg.get("role", "user")
        content = str(msg.get("content", "")).strip()
        if not content:
            continue
        if role == "system":
            system_prompt += content + "\n\n"
        elif role == "user":
            if system_prompt:
                content = system_prompt + content
                system_prompt = ""
            sanitized.append({"role": "user", "content": content})
        elif role in ("assistant", "model"):
            sanitized.append({"role": "assistant", "content": content})
    if system_prompt:
        sanitized.append({"role": "user", "content": system_prompt.strip()})
    return sanitized


def calculate_dynamic_context(
    messages: list[dict[str, Any]],
    max_tokens: int | None,
    max_ctx: int,
    default_predict: int,
) -> int:
    """Dimensiona o KV cache em potencias de 2 ate max_ctx."""
    total_chars = sum(len(str(m.get("content", ""))) for m in messages)
    estimated_tokens = (total_chars // 3) + (max_tokens or default_predict)
    target_ctx = 2048
    while target_ctx < estimated_tokens and target_ctx < max_ctx:
        target_ctx *= 2
    return min(target_ctx, max_ctx)


def get_target_gpu_layers(target_model: str) -> int:
    """Retorna -1 (LLAMA_ARG_FIT dinamico) por padrao, respeitando SOTA_GPU_LAYERS."""
    override = os.environ.get("SOTA_GPU_LAYERS", "").strip().lower()
    if override and override not in {"auto", "-1"}:
        if override == "static":
            return next((v for k, v in _STATIC_GPU_LAYERS.items() if k in target_model), -1)
        try:
            return int(override)
        except ValueError:
            logger.warning("[SOTA PERF] SOTA_GPU_LAYERS=%r invalido; usando encaixe automatico.", override)
    return -1


def _resolve_model_params(target_model: str) -> dict[str, Any]:
    """Seleciona parametros com match exato antes de substring e fallback seguro em default."""
    if target_model in MODEL_INFERENCE_PARAMS:
        return MODEL_INFERENCE_PARAMS[target_model].copy()
    matched = next((k for k in MODEL_INFERENCE_PARAMS if k != "default" and k in target_model), "default")
    return MODEL_INFERENCE_PARAMS[matched].copy()


def build_ollama_options(
    req: Any,
    target_model: str,
    messages: list[dict[str, Any]],
) -> dict[str, Any]:
    """Constroi opcoes do Ollama preservando repeat_penalty calibrado e stop tokens limpos."""
    params = _resolve_model_params(target_model)

    if req.temperature is not None:
        params["temperature"] = req.temperature
    elif not req.system_prompt:
        params["temperature"] = 0.0

    static_ctx = os.environ.get("SOTA_STATIC_CONTEXT", "1") == "1"
    if static_ctx:
        num_ctx = int(params["num_ctx"])
    else:
        max_ctx = int(params.get("max_ctx_dynamic", params["num_ctx"]))
        num_ctx = calculate_dynamic_context(messages, req.max_tokens, max_ctx, int(params["num_predict"]))

    return {
        "temperature": params["temperature"],
        "top_p": params["top_p"],
        "top_k": params["top_k"],
        "repeat_penalty": params["repeat_penalty"],
        "num_predict": req.max_tokens or params["num_predict"],
        "num_ctx": num_ctx,
        "num_thread": params["num_thread"],
        "num_batch": 1024,
        "stop": list(DEFAULT_STOP_TOKENS),
        "num_gpu": get_target_gpu_layers(target_model),
        "use_mmap": True,
    }


def prepare_ollama_payload(
    req: Any,
    ollama_model: str,
    messages: list[dict[str, Any]],
    options: dict[str, Any],
) -> dict[str, Any]:
    """Monta payload NDJSON para /api/chat preservando imagens, audios e flag think."""
    sanitized = sanitize_messages_for_gemma(messages)
    if getattr(req, "images", None):
        for msg in reversed(sanitized):
            if msg.get("role") == "user":
                msg["images"] = list(req.images)
                break
    if getattr(req, "audios", None):
        for msg in reversed(sanitized):
            if msg.get("role") == "user":
                msg["audios"] = list(req.audios)
                break

    payload: dict[str, Any] = {
        "model": ollama_model,
        "messages": sanitized,
        "stream": True,
        "options": options,
        "think": req.think if req.think is not None else os.environ.get("SOTA_THINK", "0") == "1",
    }
    if req.response_format:
        payload["format"] = req.response_format
    if getattr(req, "tools", None):
        payload["tools"] = req.tools
    return payload


def _handle_ollama_error(err_msg: str, yielded: int) -> None:
    if not yielded:
        raise ProviderStreamError("ollama", 502, err_msg)
    logger.warning("[ROTEAMENTO LOCAL] Erro mid-stream no Ollama apos %d chunks: %s", yielded, err_msg)


async def consume_ollama_stream(
    response: aiohttp.ClientResponse,
    request: Request,
) -> AsyncGenerator[str, None]:
    """Consome NDJSON do Ollama checando desconexao apenas apos o primeiro chunk."""
    yielded = 0
    async for line in response.content:
        if yielded and await request.is_disconnected():
            logger.info("[ROTEAMENTO LOCAL] Cliente desconectou apos %d chunks; abortando geracao.", yielded)
            break
        line_str = line.decode("utf-8", errors="replace").strip()
        if not line_str:
            continue
        content, done, err_msg = parse_ollama_chunk(line_str)
        if err_msg:
            _handle_ollama_error(err_msg, yielded)
            break
        if content:
            yielded += 1
            yield content
        if done:
            break
    if not yielded:
        raise ProviderStreamError("ollama", 502, "Ollama fechou o stream sem entregar tokens.")


async def stream_local_ollama(
    req: Any,
    request: Request,
    messages: list[dict[str, Any]],
    target_model: str,
    *,
    session: aiohttp.ClientSession,
    health_probe: OllamaHealthProbe | None = None,
    model_map: dict[str, str] | None = None,
) -> AsyncGenerator[str, None]:
    """Executa inferencia local via Ollama /api/chat levantando ProviderStreamError antes do 1o token."""
    active_map = OLLAMA_MODEL_MAP if model_map is None else model_map
    ollama_model = active_map.get(target_model, GEMMA4_E4B)
    options = build_ollama_options(req, target_model, messages)
    payload = prepare_ollama_payload(req, ollama_model, messages, options)
    ollama_base = os.environ.get("OLLAMA_API_BASE", "http://127.0.0.1:11434").rstrip("/")
    url = f"{ollama_base}/api/chat"

    yielded_any = False
    try:
        async with session.post(
            url,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=OLLAMA_TIMEOUT,
        ) as response:
            if response.status != 200:
                err_txt = (await response.text())[:300]
                if health_probe is not None and response.status >= 500:
                    health_probe.invalidate_probe()
                raise ProviderStreamError("ollama", response.status, err_txt)

            async for chunk in consume_ollama_stream(response, request):
                yielded_any = True
                yield chunk
    except ProviderStreamError:
        if not yielded_any:
            raise
    except (aiohttp.ClientError, OSError) as exc:
        if health_probe is not None:
            health_probe.invalidate_probe()
        logger.warning("[ROTEAMENTO LOCAL] Falha de transporte Ollama (%s): %s", ollama_model, exc)
        if not yielded_any:
            raise ProviderStreamError("ollama", 503, str(exc)) from exc
