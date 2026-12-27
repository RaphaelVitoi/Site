"""Gateway hibrido SOTA (:17043) — Ollama local -> e4b failover/multimodal -> Gemini -> OpenRouter."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncGenerator, Callable
from contextlib import asynccontextmanager
import hmac
import json
import logging
import os
from pathlib import Path
import re
import sys
import threading
import time
from typing import TYPE_CHECKING, Annotated, Any, ClassVar, TypedDict
import uuid

import aiohttp
from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import BaseModel, Field

PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from api.v1.middleware import DEFAULT_TRUSTED_ORIGINS  # noqa: E402
from core.config import AsciiEnforcementFilter  # noqa: E402
from engine.inference.cloud_failover import stream_gemini_with_pool, stream_openrouter_with_pool  # noqa: E402
from engine.inference.llama_server_client import (  # noqa: E402
    LLAMA_SERVER_BASE,
    LLAMA_SERVER_MODEL_MAP,
    LlamaServerHealthProbe,
    stream_llama_server,
)
from engine.inference.ollama_client import (  # noqa: E402
    InferenceUnavailableError,
    OllamaHealthProbe,
    ProviderStreamError,
    build_ollama_options,
    consume_ollama_stream,
    get_target_gpu_layers,
    parse_ollama_chunk,
    prepare_ollama_payload,
    sanitize_messages_for_gemma,
    stream_local_ollama,
)
from engine.inference.routing import (  # noqa: E402
    CLOUD_MODEL_MAP,
    DEFAULT_LOCAL_ALIAS,
    GEMMA4_E4B,
    MODEL_INFERENCE_PARAMS,
    OLLAMA_MODEL_MAP,
    OLLAMA_MODELS_MANIFEST,
    load_ollama_manifest,
    names_local_engine,
    normalize_model,
    resolve_route_plan,
)
from utils.env_loader import load_env  # noqa: E402
from utils.harmonizer import harmonizer  # noqa: E402

if TYPE_CHECKING:
    from memory_rag import MemoryRAG

logger = logging.getLogger(__name__)
for _log_name in ("uvicorn", "uvicorn.access", "uvicorn.error"):
    logging.getLogger(_log_name).addFilter(AsciiEnforcementFilter())

ENV_KEYS = load_env()
API_SECRET_TOKEN = os.environ.get("API_SECRET_TOKEN") or ENV_KEYS.get("API_SECRET_TOKEN")

_MODEL_LOCAL_PADRAO = OLLAMA_MODEL_MAP.get(DEFAULT_LOCAL_ALIAS, GEMMA4_E4B)
MODEL_ID = os.environ.get("SOTA_LOCAL_MODEL", _MODEL_LOCAL_PADRAO)
_CHAT_COMPLETION_CHUNK = "chat.completion.chunk"

# Re-exports para compatibilidade com chamadores e testes existentes
_carregar_manifesto_ollama = load_ollama_manifest
_names_local_engine = names_local_engine
_build_ollama_options = build_ollama_options
_prepare_ollama_payload = prepare_ollama_payload
_parse_ollama_chunk = parse_ollama_chunk
_consume_ollama_stream = consume_ollama_stream
_sanitize_messages_for_gemma = sanitize_messages_for_gemma
_get_target_gpu_layers = get_target_gpu_layers

OLLAMA_HEALTH_PROBE = OllamaHealthProbe(probe_ttl_s=5.0)
LLAMA_SERVER_HEALTH_PROBE = LlamaServerHealthProbe(probe_ttl_s=5.0)
PREFER_LLAMA_SERVER = os.environ.get("SOTA_PREFER_LLAMA_SERVER", "0").strip() == "1"
ENABLE_LLAMA_SERVER = os.environ.get("SOTA_ENABLE_LLAMA_SERVER", "0").strip() == "1"

__all__ = [
    "CLOUD_MODEL_MAP",
    "DEFAULT_LOCAL_ALIAS",
    "GEMMA4_E4B",
    "MODEL_ID",
    "MODEL_INFERENCE_PARAMS",
    "OLLAMA_MODELS_MANIFEST",
    "OLLAMA_MODEL_MAP",
    "CognitiveProfile",
    "InferenceRequest",
    "OpenAICompletionRequest",
    "OpenAIMessage",
    "PhysicsSnapshot",
    "app",
    "generate_response",
    "names_local_engine",
    "normalize_model",
    "openai_chat_completions",
    "resolve_route_plan",
    "verify_sota_auth",
]

VITOI_SYSTEM_PROMPT = (
    "Voce e Chico, avatar operacional do ecossistema Vitoi sob governanca Tier 0 de Raphael Vitoi. "
    "Maximize densidade informacional por token, elimine preambulos vazios, aplique rigor formal "
    "e corrija premissas inconsistentes diretamente com base empirica."
)


def verify_sota_auth(
    request: Request,
    x_vitoi_auth: str | None = Header(default=None, alias="X-Vitoi-Auth"),
    authorization: str | None = Header(default=None, alias="Authorization"),
) -> str:
    """Valida credencial SOTA em tempo constante, falhando fechado sem API_SECRET_TOKEN."""
    _ = request
    api_key = x_vitoi_auth
    if not api_key and authorization and authorization.lower().startswith("bearer "):
        api_key = authorization.split(" ", 1)[1]

    if not API_SECRET_TOKEN:
        raise HTTPException(status_code=503, detail="API_SECRET_TOKEN nao configurada no servidor de inferencia.")
    if not api_key or not hmac.compare_digest(api_key, API_SECRET_TOKEN):
        raise HTTPException(status_code=403, detail="Acesso Negado: Criptografia SOTA exigida.")
    return api_key


class OpenAIMessage(BaseModel):
    """Mensagem OpenAI-compat com extracao de texto, imagens e audios."""

    role: str
    content: str | list[dict[str, Any]] | list[Any] = ""

    @property
    def text_content(self) -> str:
        """Extrai o texto linear da mensagem."""
        if isinstance(self.content, str):
            return self.content
        if isinstance(self.content, list):
            parts: list[str] = []
            for part in self.content:
                if isinstance(part, dict) and part.get("type") == "text":
                    val = part.get("text")
                    if val is not None:
                        parts.append(str(val))
            return "\n".join(parts)
        return str(self.content) if self.content else ""

    @staticmethod
    def _extract_media_url(part: dict[str, Any], key: str, nested_key: str) -> str | None:
        raw = part.get(key)
        val = raw.get(nested_key) if isinstance(raw, dict) else raw
        return val if isinstance(val, str) and val else None

    @property
    def media_attachments(self) -> tuple[list[str], list[str]]:
        """Extrai imagens e audios de blocos multimodais OpenAI."""
        images: list[str] = []
        audios: list[str] = []
        if not isinstance(self.content, list):
            return images, audios
        for part in self.content:
            if not isinstance(part, dict):
                continue
            ptype = part.get("type")
            if ptype == "image_url":
                url = self._extract_media_url(part, "image_url", "url")
                if url:
                    images.append(url)
            elif ptype == "input_audio":
                data = self._extract_media_url(part, "input_audio", "data")
                if data:
                    audios.append(data)
        return images, audios


class OpenAICompletionRequest(BaseModel):
    """Schema OpenAI-compat propagando tools, response_format e think."""

    model: str
    messages: list[OpenAIMessage]
    temperature: float | None = None
    max_tokens: int | None = None
    stream: bool | None = False
    tools: list[dict[str, Any]] | None = None
    response_format: dict[str, Any] | None = None
    think: bool | None = None


class PhysicsSnapshot(BaseModel):
    """Snapshot de estado estrategico de mesa (PMev/ICM)."""

    hero_stack: float = Field(alias="heroStack")
    villain1_stack: float | None = Field(default=None, alias="villain1Stack")
    villain2_stack: float | None = Field(default=None, alias="villain2Stack")
    pot: float
    hero_invested: float = Field(alias="heroInvested")
    edge_factor: float | None = Field(default=1.0, alias="edgeFactor")
    position: str
    reference_status: str = Field(alias="referenceStatus")
    hero_rp: float = Field(default=15.0, alias="heroRp")
    villain_rp: float = Field(default=15.0, alias="villainRp")
    bounty_value: float = Field(default=0.0, alias="bountyValue")


class CognitiveProfile(TypedDict, total=False):
    """Perfil cognitivo do usuario para adaptacao de prompt."""

    aggression_factor: float
    vpip: float
    pfr: float
    tilt_level: float
    open_raise_freq: float
    three_bet_freq: float


class InferenceRequest(BaseModel):
    """Payload nativo de inferencia do gateway :17043."""

    prompt: str
    system_prompt: str | None = None
    messages: list[dict[str, str]] | None = None
    think: bool | None = None
    images: list[str] | None = None
    audios: list[str] | None = None
    physics_snapshot: PhysicsSnapshot | None = None
    predictive_profile: CognitiveProfile | None = None
    max_tokens: int = 2048
    model: str | None = None
    response_format: dict[str, Any] | None = None
    tools: list[dict[str, Any]] | None = None
    temperature: float | None = None


class HTTPSessionManager:
    """Pool compartilhado de ClientSession por event loop sob lifespan FastAPI."""

    session: aiohttp.ClientSession | None = None
    _sessions: ClassVar[dict[int, tuple[asyncio.AbstractEventLoop, aiohttp.ClientSession]]] = {}
    _guard: ClassVar[threading.Lock] = threading.Lock()

    @classmethod
    def get_session(cls) -> aiohttp.ClientSession:
        """Retorna sessao aiohttp ativa para o event loop corrente."""
        loop = asyncio.get_running_loop()
        loop_id = id(loop)
        with cls._guard:
            dead_ids = [lid for lid, (lp, _) in cls._sessions.items() if lp.is_closed() and lp is not loop]
            for lid in dead_ids:
                cls._sessions.pop(lid, None)
            entry = cls._sessions.get(loop_id)
            if entry is None or entry[0] is not loop or entry[1].closed:
                connector = aiohttp.TCPConnector(limit=100, keepalive_timeout=30)
                timeout = aiohttp.ClientTimeout(total=300, connect=10, sock_read=120)
                sess = aiohttp.ClientSession(connector=connector, timeout=timeout)
                cls._sessions[loop_id] = (loop, sess)
                cls.session = sess
                return sess
            return entry[1]

    @classmethod
    async def close(cls) -> None:
        """Fecha sessoes associadas ao loop atual ou todas no shutdown."""
        try:
            current_loop: asyncio.AbstractEventLoop | None = asyncio.get_running_loop()
        except RuntimeError:
            current_loop = None
        to_close: list[aiohttp.ClientSession] = []
        with cls._guard:
            for lid, (lp, sess) in tuple(cls._sessions.items()):
                if current_loop is None or lp is current_loop:
                    cls._sessions.pop(lid, None)
                    if not sess.closed:
                        to_close.append(sess)
            if current_loop is None and cls.session and not cls.session.closed and cls.session not in to_close:
                to_close.append(cls.session)
            cls.session = None
        for sess in to_close:
            await sess.close()


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None, None]:
    """Gerencia ciclo de vida do pool HTTP compartilhado."""
    try:
        yield
    finally:
        await HTTPSessionManager.close()


app = FastAPI(title="SOTA Inference Proxy (Modular Edge-to-Cloud)", lifespan=lifespan)

RAG_AVAILABLE = False
rag_engine: MemoryRAG | None = None
try:
    from memory_rag import MemoryRAG

    rag_engine = MemoryRAG()
    RAG_AVAILABLE = True
except Exception as exc:  # noqa: BLE001 - RAG opcional no boot do gateway
    rag_engine = None
    logger.warning("[INFRA] MemoryRAG nao inicializado; RAG desativado: %s", exc)

ALLOWED_ORIGINS = sorted(
    {
        *DEFAULT_TRUSTED_ORIGINS,
        *[o.strip() for o in os.environ.get("ALLOWED_ORIGINS", "").split(",") if o.strip()],
    }
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "X-Vitoi-Auth", "X-Request-Id"],
)

RATE_LIMIT_STORE: dict[str, float] = {}
RATE_LIMIT_SECONDS = 1


def rate_limit(request: Request) -> str:
    """Rate limiter basico por IP cliente."""
    client_ip = request.client.host if request.client else "unknown"
    now = time.time()
    last = RATE_LIMIT_STORE.get(client_ip)
    if last is not None and (now - last) < RATE_LIMIT_SECONDS:
        raise HTTPException(status_code=429, detail="Too Many Requests")
    RATE_LIMIT_STORE[client_ip] = now
    return client_ip


def _format_snapshot_block(snapshot: PhysicsSnapshot | None) -> str:
    if not snapshot:
        return ""
    return (
        "\n[SOTA_SNAPSHOT_ACTIVE]\n"
        f"Hero Stack: {snapshot.hero_stack}bb\n"
        f"Pot Size: {snapshot.pot}bb\n"
        f"Hero Invested: {snapshot.hero_invested}bb\n"
        f"Position: {snapshot.position}\n"
        f"Psychological Status: {snapshot.reference_status}\n"
        f"Hero RP: {snapshot.hero_rp}\n"
        f"Villain RP: {snapshot.villain_rp}\n"
        f"Bounty Value: {snapshot.bounty_value}\n"
        "[END_SNAPSHOT]\n"
    )


def _format_predictive_profile(profile: CognitiveProfile | None) -> str:
    if not profile:
        return ""
    prof_str = "\n".join(f"- {k}: {v}" for k, v in profile.items())
    return (
        f"\n[PERFIL COGNITIVO (TELEMETRIA BAYESIANA)]\n{prof_str}\n"
        "Diretriz SOTA: Adapte sua argumentacao mitigando as fraquezas numericas deste perfil.\n"
        "[END_PROFILE]\n"
    )


def _resolve_system_prompt(req: InferenceRequest) -> str:
    return req.system_prompt if req.system_prompt is not None else VITOI_SYSTEM_PROMPT


def _build_messages(req: InferenceRequest, rag_context: str) -> list[dict[str, str]]:
    """Constroi lista de mensagens multi-turn ou single-turn com snapshot/perfil."""
    if req.messages:
        msgs = list(req.messages)
        if not msgs or msgs[0].get("role") != "system":
            msgs.insert(0, {"role": "system", "content": _resolve_system_prompt(req)})
        if rag_context:
            for i in range(len(msgs) - 1, -1, -1):
                if msgs[i].get("role") == "user":
                    msgs[i] = {"role": "user", "content": rag_context + msgs[i]["content"]}
                    break
        return msgs

    sys_prompt = _resolve_system_prompt(req)
    if req.system_prompt is not None:
        user_content = (rag_context + req.prompt).strip()
    else:
        user_content = (
            rag_context
            + _format_snapshot_block(req.physics_snapshot)
            + _format_predictive_profile(req.predictive_profile)
            + "\n**TAREFA:**\n[CENARIO/PERGUNTA]:\n"
            + req.prompt
        ).strip()
    return [{"role": "system", "content": sys_prompt}, {"role": "user", "content": user_content}]


@harmonizer.ultra_fast_async
async def _get_rag_context_async(prompt: str, local_only: bool = False) -> str:
    """Busca contexto vetorial no MemoryRAG com bypass de latencia para saudacoes curtas."""
    if not RAG_AVAILABLE or not rag_engine:
        return ""
    clean_q = prompt.strip().lower()
    if len(re.findall(r"\b\w+\b", clean_q)) < 4:
        return ""
    greetings = {"ola", "oi", "hello", "hi", "bom dia", "boa tarde", "boa noite", "como vai", "tudo bem"}
    if any(g in clean_q for g in greetings):
        return ""
    try:
        rag_result = await rag_engine.query_memory(prompt, n_results=3, local_only=local_only)
        if rag_result and "MENTE COLETIVA" in rag_result:
            return f"\n\n[CONTEXTO EPISTEMICO RECUPERADO (RAG)]:\n{rag_result}\n\n"
    except Exception:  # noqa: BLE001 - falha no RAG nao bloqueia inferencia
        logger.exception("[RAG] Falha na busca vetorial.")
    return ""


type _StreamCandidate = tuple[str, Callable[[], AsyncGenerator[str, None]], str]


def _build_local_targets(target_model: str, local_failover_alias: str | None, local_only: bool) -> list[str]:
    if target_model == "31b_cloud":
        return []
    targets = [target_model]
    if local_failover_alias and not local_only and local_failover_alias != target_model:
        targets.append(local_failover_alias)
    return targets


def _iter_local_candidates(
    req: InferenceRequest,
    request: Request,
    session: aiohttp.ClientSession,
    messages: list[dict[str, str]],
    local_targets: list[str],
    local_only: bool,
) -> list[_StreamCandidate]:
    candidates: list[_StreamCandidate] = []
    for alias in local_targets:
        if ENABLE_LLAMA_SERVER and PREFER_LLAMA_SERVER and not local_only:
            candidates.append(
                (
                    f"llama-server:{alias}",
                    lambda a=alias: stream_llama_server(
                        session,
                        messages,
                        a,
                        base_url=LLAMA_SERVER_BASE,
                        model_map=LLAMA_SERVER_MODEL_MAP,
                        health_probe=LLAMA_SERVER_HEALTH_PROBE,
                        request=request,
                    ),
                    f"[HIBRIDO] llama-server {alias} falhou antes do 1o token: %s",
                )
            )
        candidates.append(
            (
                f"ollama:{alias}",
                lambda a=alias: stream_local_ollama(
                    req,
                    request,
                    messages,
                    a,
                    session=session,
                    health_probe=OLLAMA_HEALTH_PROBE,
                    model_map=OLLAMA_MODEL_MAP,
                ),
                f"[HIBRIDO] Local {alias} falhou antes do 1o token: %s",
            )
        )
    return candidates


def _iter_cloud_candidates(
    req: InferenceRequest,
    request: Request,
    session: aiohttp.ClientSession,
    messages: list[dict[str, str]],
    *,
    effective_cloud: str,
    local_failover_alias: str | None,
    target_model: str,
    gemini_key: str | None,
    openrouter_key: str | None,
) -> list[_StreamCandidate]:
    candidates: list[_StreamCandidate] = []
    if ENABLE_LLAMA_SERVER and not PREFER_LLAMA_SERVER:
        llama_alias = local_failover_alias or target_model
        candidates.append(
            (
                f"llama-server:{llama_alias}",
                lambda a=llama_alias: stream_llama_server(
                    session,
                    messages,
                    a,
                    base_url=LLAMA_SERVER_BASE,
                    model_map=LLAMA_SERVER_MODEL_MAP,
                    health_probe=LLAMA_SERVER_HEALTH_PROBE,
                    request=request,
                ),
                f"[HIBRIDO] llama-server {llama_alias} falhou antes do 1o token: %s",
            )
        )
    candidates.append(
        (
            f"gemini:{effective_cloud}",
            lambda: stream_gemini_with_pool(
                req,
                request,
                session,
                messages,
                effective_cloud,
                explicit_key=gemini_key,
            ),
            "[HIBRIDO] Gemini falhou (%s); escalando para OpenRouter.",
        )
    )
    candidates.append(
        (
            f"openrouter:{effective_cloud}",
            lambda: stream_openrouter_with_pool(
                req,
                request,
                session,
                messages,
                effective_cloud,
                explicit_key=openrouter_key,
            ),
            "[HIBRIDO] OpenRouter falhou (%s); cascata exaurida.",
        )
    )
    return candidates


async def _orchestrate_streams(
    req: InferenceRequest,
    request: Request,
    messages: list[dict[str, str]],
    target_model: str,
    gemini_key: str | None = None,
    openrouter_key: str | None = None,
    cloud_model: str | None = None,
    local_only: bool = False,
    local_failover_alias: str | None = None,
) -> AsyncGenerator[str, None]:
    """Orquestra cascata fail-loud: Local -> Local e4b -> Gemini (Pool) -> OpenRouter (Pool)."""
    session = HTTPSessionManager.get_session()
    attempted: list[str] = []
    effective_cloud = cloud_model or CLOUD_MODEL_MAP.get(target_model, "gemma-4-31b-it")
    local_targets = _build_local_targets(target_model, local_failover_alias, local_only)

    for label, factory, warn_fmt in _iter_local_candidates(req, request, session, messages, local_targets, local_only):
        attempted.append(label)
        try:
            async for chunk in factory():
                yield chunk
            return
        except ProviderStreamError as exc:
            logger.warning(warn_fmt, exc)

    if local_only:
        raise InferenceUnavailableError(
            f"Motor local pinado '{req.model}' indisponivel no Ollama; sem substituicao silenciosa.",
            attempted_providers=tuple(attempted),
        )

    last_exc: ProviderStreamError | None = None
    for label, factory, warn_fmt in _iter_cloud_candidates(
        req,
        request,
        session,
        messages,
        effective_cloud=effective_cloud,
        local_failover_alias=local_failover_alias,
        target_model=target_model,
        gemini_key=gemini_key,
        openrouter_key=openrouter_key,
    ):
        attempted.append(label)
        try:
            async for chunk in factory():
                yield chunk
            return
        except ProviderStreamError as exc:
            logger.warning(warn_fmt, exc)
            last_exc = exc

    detail = last_exc.detail if last_exc is not None else "sem provedor disponivel"
    raise InferenceUnavailableError(
        f"Nenhum motor disponivel apos cascata ({', '.join(attempted)}): {detail}",
        attempted_providers=tuple(attempted),
    ) from last_exc


@app.exception_handler(InferenceUnavailableError)
async def _inference_unavailable_handler(_request: Request, exc: InferenceUnavailableError) -> JSONResponse:
    """Converte falha de cascata em HTTP 503 mantendo contrato JSON `detail`."""
    detail: str | dict[str, Any] = (
        {"error": exc.detail, "attempted_providers": list(exc.attempted_providers)}
        if exc.attempted_providers
        else exc.detail
    )
    return JSONResponse(status_code=503, content={"detail": detail})


async def _prime_stream(gen: AsyncGenerator[str, None]) -> AsyncGenerator[str, None]:
    """Consome o 1o chunk antes de abrir StreamingResponse para garantir HTTP 503 em falhas."""
    try:
        first_chunk = await anext(gen)
    except StopAsyncIteration as exc:
        raise InferenceUnavailableError("Motor encerrou stream sem produzir tokens.") from exc

    async def _chained() -> AsyncGenerator[str, None]:
        yield first_chunk
        async for chunk in gen:
            yield chunk

    return _chained()


@app.get("/")
def root_health_check() -> dict[str, str]:
    """Liveness leve do processo FastAPI (sem dependencia do daemon Ollama)."""
    backend = "Ollama Cloud (Zero-RAM)" if "cloud" in MODEL_ID.lower() else "Ollama GGUF (Local)"
    return {
        "status": "Motor SOTA Operacional",
        "health": "ok",
        "modelo": MODEL_ID,
        "backend": backend,
    }


@app.get("/health")
async def deep_health_check() -> JSONResponse:
    """Readiness real sondando Ollama :11434 com cache TTL 5s; retorna 503 quando degradado."""
    ollama_base = os.environ.get("OLLAMA_API_BASE", "http://127.0.0.1:11434")
    probe = await OLLAMA_HEALTH_PROBE.check(HTTPSessionManager.get_session(), ollama_base)
    payload: dict[str, Any] = {
        "status": "Motor SOTA Operacional" if probe.online else "Motor SOTA Degradado",
        "health": "ok" if probe.online else "degraded",
        "ollama_online": probe.online,
        "ollama_latency_ms": probe.latency_ms,
        "probe_cached": probe.cached,
        "modelo": MODEL_ID,
        "backend": "Ollama GGUF (Local)",
    }
    if probe.error:
        payload["ollama_error"] = probe.error
    return JSONResponse(content=payload, status_code=200 if probe.online else 503)


@app.post(
    "/generate",
    response_model=None,
    responses={503: {"description": "Motor de inferencia indisponivel"}},
)
@harmonizer.ultra_fast_async
async def generate_response(
    req: InferenceRequest,
    request: Request,
    _auth: Annotated[str, Depends(verify_sota_auth)],
) -> StreamingResponse:
    """Endpoint principal de streaming textual com fail-loud HTTP 503."""
    _ = _auth
    plan = resolve_route_plan(
        req.model,
        has_multimodal=bool(req.images or req.audios),
        model_map=OLLAMA_MODEL_MAP,
    )
    rag_context = await _get_rag_context_async(req.prompt, local_only=plan.primary_alias in OLLAMA_MODEL_MAP)
    messages = _build_messages(req, rag_context)

    raw_stream = _orchestrate_streams(
        req,
        request,
        messages,
        plan.primary_alias,
        None,
        None,
        plan.cloud_model,
        local_only=plan.local_only,
        local_failover_alias=plan.local_failover_alias,
    )
    primed = await _prime_stream(raw_stream)
    return StreamingResponse(primed, media_type="text/plain")


async def _openai_stream_adapter(gen: AsyncGenerator[str, None], model_name: str) -> AsyncGenerator[str, None]:
    """Adapta chunks de texto para SSE chat.completion.chunk."""
    chat_id = f"chatcmpl-{uuid.uuid4().hex}"
    created = int(time.time())
    init_chunk = {
        "id": chat_id,
        "object": _CHAT_COMPLETION_CHUNK,
        "created": created,
        "model": model_name,
        "choices": [{"index": 0, "delta": {"role": "assistant", "content": ""}, "finish_reason": None}],
    }
    yield f"data: {json.dumps(init_chunk)}\n\n"
    async for chunk in gen:
        data = {
            "id": chat_id,
            "object": _CHAT_COMPLETION_CHUNK,
            "created": created,
            "model": model_name,
            "choices": [{"index": 0, "delta": {"content": chunk}, "finish_reason": None}],
        }
        yield f"data: {json.dumps(data)}\n\n"
    final_chunk = {
        "id": chat_id,
        "object": _CHAT_COMPLETION_CHUNK,
        "created": created,
        "model": model_name,
        "choices": [{"index": 0, "delta": {}, "finish_reason": "stop"}],
    }
    yield f"data: {json.dumps(final_chunk)}\n\n"
    yield "data: [DONE]\n\n"


def _apply_laya_advisory(final_messages: list[dict[str, str]]) -> None:
    """Compoe advisory Laya S1 no system prompt quando disponivel."""
    try:
        from llm.laya_bridge import compor_advisory_s1  # noqa: PLC0415  # import tardio opcional (Laya S1)

        user_msg = next((m["content"] for m in reversed(final_messages) if m.get("role") == "user"), "")
        sys_idx = next((i for i, m in enumerate(final_messages) if m.get("role") == "system"), None)
        sys_msg = final_messages[sys_idx]["content"] if sys_idx is not None else ""
        composed, _ = compor_advisory_s1(sys_msg, user_msg)
        if sys_idx is None:
            final_messages.insert(0, {"role": "system", "content": composed})
        else:
            final_messages[sys_idx] = {"role": "system", "content": composed}
    except Exception as exc:  # noqa: BLE001 - advisory opcional
        logger.debug("Laya advisory indisponivel no gateway: %s", exc)


@app.post(
    "/v1/chat/completions",
    response_model=None,
    responses={503: {"description": "Motor de inferencia indisponivel"}},
)
@harmonizer.ultra_fast_async
async def openai_chat_completions(
    req: OpenAICompletionRequest,
    request: Request,
    _auth: Annotated[str, Depends(verify_sota_auth)],
) -> StreamingResponse | dict[str, Any]:
    """Endpoint OpenAI-compat com suporte a multimodalidade, tools, response_format e HTTP 503."""
    _ = _auth
    prompt_str = req.messages[-1].text_content if req.messages else ""
    messages_dict = [{"role": m.role, "content": m.text_content} for m in req.messages]
    images: list[str] = []
    audios: list[str] = []
    for msg in req.messages:
        msg_imgs, msg_auds = msg.media_attachments
        images.extend(msg_imgs)
        audios.extend(msg_auds)

    inference_req = InferenceRequest(
        prompt=prompt_str,
        messages=messages_dict,
        model=req.model,
        temperature=req.temperature,
        max_tokens=req.max_tokens or 4096,
        tools=req.tools,
        response_format=req.response_format,
        think=req.think,
        images=images or None,
        audios=audios or None,
    )
    plan = resolve_route_plan(
        inference_req.model,
        has_multimodal=bool(images or audios),
        model_map=OLLAMA_MODEL_MAP,
    )
    rag_context = await _get_rag_context_async(
        inference_req.prompt,
        local_only=plan.primary_alias in OLLAMA_MODEL_MAP,
    )
    final_messages = _build_messages(inference_req, rag_context)
    _apply_laya_advisory(final_messages)

    raw_stream = _orchestrate_streams(
        inference_req,
        request,
        final_messages,
        plan.primary_alias,
        None,
        None,
        plan.cloud_model,
        local_only=plan.local_only,
        local_failover_alias=plan.local_failover_alias,
    )
    primed = await _prime_stream(raw_stream)

    if req.stream:
        return StreamingResponse(
            _openai_stream_adapter(primed, plan.primary_alias),
            media_type="text/event-stream",
        )

    chunks = [chunk async for chunk in primed]
    full_text = "".join(chunks)
    prompt_tokens = max(1, sum(len(m.get("content", "")) for m in final_messages) // 4)
    completion_tokens = max(1, len(full_text) // 4) if full_text else 0
    return {
        "id": f"chatcmpl-{uuid.uuid4().hex}",
        "object": "chat.completion",
        "created": int(time.time()),
        "model": plan.primary_alias,
        "choices": [{"index": 0, "message": {"role": "assistant", "content": full_text}, "finish_reason": "stop"}],
        "usage": {
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "total_tokens": prompt_tokens + completion_tokens,
        },
    }


if __name__ == "__main__":
    import uvicorn

    if os.name != "nt":
        try:
            import uvloop  # type: ignore[import-not-found, import-untyped]

            uvloop.install()
        except ImportError:
            logger.warning("[INFRA] uvloop indisponivel; usando loop asyncio padrao.")
    uvicorn.run(app, host="127.0.0.1", port=17043)
