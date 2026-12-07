# pylint: disable=missing-module-docstring, broad-exception-caught, logging-fstring-interpolation, protected-access, line-too-long, invalid-name

from collections.abc import Callable
from datetime import UTC, datetime
import hashlib
import logging
import os
import time
from typing import Any, cast

import aiohttp

import core.runtime as te
from core.schemas import Task
from database.queue_manager import QueueManager
from llm.budget import (
    COMPRESSION_CIRCUIT_BREAKER,
    OLLAMA_KEYS,
    OPENROUTER_KEYS,
    APIBudgetExhaustedError,
    APIKeysExhaustedError,
    _gemini_key_pool_for_model,
    _is_route_blocked,
    _route_identifier,
    is_cognitive_hibernation_active,
)
from llm.providers import _try_provider
from llm.routing import (
    _apply_model_health_gate,
    _infer_provider_for_model,
    _inject_openrouter_alternatives,
    _reorder_models_for_economy,
)
from llm.session import get_global_http_session, make_client_timeout

logger = logging.getLogger(__name__)

# Fontes unicas de literais repetidos (S1192): modelos, tipos de rota,
# metadados de compressao/S1 e chaves do circuit breaker.
PROVIDER_GEMINI = "gemini"
GEMINI_COMPRESSION_MODEL = "gemini-3.5-flash-lite"
GEMINI_FAST_MODEL = "gemini-3.8-flash"
AGENT_TYPE_FAST = "fast_operations"
AGENT_TYPE_DEEP = "deep_thinking"
COMPRESSION_TASK_FLAG = "compression_task"
COMPRESSION_CACHE_SCOPE = "__compression__"
CB_CONSECUTIVE_FAILURES = "consecutive_failures"
CB_LAST_FAILURE = "last_failure"
META_INTENCAO_S1 = "intencao_s1"

# =========================================================================
# INVARIANCIA MODULAR SOTA: Helpers de Isolamento para Reducao de Entropia
# Todas as logicas originais foram puramente envelopadas em funcoes menores
# para garantir Zero-Regression e baixar a Complexidade Ciclomatica (V(G)).
# =========================================================================


async def _try_compress_gemini(
    session: aiohttp.ClientSession,
    system_prompt: str,
    text: str,
    task_agent: str,
    _c: Callable[[str], str],
    manager: QueueManager,
) -> tuple[str | None, bool]:
    """Tenta a compressao via Gemini, mas usando o motor de resiliencia SOTA (_try_provider)."""
    gemini_compression_keys = _gemini_key_pool_for_model(GEMINI_COMPRESSION_MODEL)
    gemini_model = GEMINI_COMPRESSION_MODEL
    route_gemini = _route_identifier(PROVIDER_GEMINI, gemini_model)

    if not gemini_compression_keys or await _is_route_blocked(route_gemini):
        logger.warning(
            f"[[{_c(task_agent)}]{task_agent}[/]] Rota Gemini Flash para compressao bloqueada ou sem chaves."
        )
        return None, True

    logger.info(
        f"[[{_c(task_agent)}]{task_agent}[/]] Acionando compressao cognitiva via Gemini Nativo ({gemini_model})..."
    )

    # SOTA: Cria uma tarefa dummy para que _try_provider possa registrar metricas de chave
    dummy_task = Task(
        id=f"COMPRESSION-{int(time.time())}",
        description="Context compression task",
        agent=task_agent,
        status="running",
        timestamp=datetime.now(UTC).isoformat(),
        metadata={COMPRESSION_TASK_FLAG: True},
    )

    result = await _try_provider(
        session=session,
        provider=PROVIDER_GEMINI,
        model=gemini_model,
        system_prompt=system_prompt,
        user_prompt=text,
        keys=gemini_compression_keys,
        task=dummy_task,
        manager=manager,
        max_retries=1,  # Compressao deve ser rapida
        timeout=make_client_timeout(total=60.0, connect=10.0, sock_read=50.0),
    )

    if result and result not in ["SKIP_KEY", "ROUTE_BLOCKED"]:
        COMPRESSION_CIRCUIT_BREAKER[CB_CONSECUTIVE_FAILURES] = 0
        return result.get("text"), False

    logger.warning(f"[[{_c(task_agent)}]{task_agent}[/]] Falha na compressao via Gemini. Resultado: {result}")
    return None, True


def _tier_from_agent_policy(agent_name: str, is_free_model: bool):
    """Resolve o tier pela politica de agente. Retorna None se nao houver politica."""
    from llm.routing_policy import AGENTES, TierAgente  # noqa: PLC0415

    policy = AGENTES.get(agent_name)
    if policy is None:
        return None
    tier_agente = policy[0]
    if tier_agente == TierAgente.GOVERNANCA:
        return (2, True) if is_free_model else (1, False)
    if tier_agente == TierAgente.ESTRATEGIA:
        return 2, True
    return 3, False


def _resolve_openrouter_tier(task: Task, model: str) -> tuple[int, bool]:
    """Mapeia tarefa e modelo para (tier_openrouter, allow_fallback) protegendo Tier 1."""
    meta = task.metadata if isinstance(task.metadata, dict) else {}
    if meta.get(COMPRESSION_TASK_FLAG):
        return 3, False

    agent_name = (task.agent or "").lstrip("@").strip().lower()
    is_free_model = model.lower().endswith(":free")

    try:
        from core.subagents_mesh import SubagentTier  # noqa: PLC0415

        if meta.get("subagent") or agent_name in {t.value for t in SubagentTier}:
            return 4, True
        from_policy = _tier_from_agent_policy(agent_name, is_free_model)
        if from_policy is not None:
            return from_policy
    except Exception as exc:  # noqa: BLE001
        logger.debug("Fallback para selecao de tier OpenRouter por modelo: %s", exc)

    return (4, True) if is_free_model else (3, False)


def _resolve_openrouter_keys_for_task(task: Task, model: str) -> list[str]:
    """Seleciona chaves saudaveis do tier autorizado via OpenRouterPoolManager."""
    tier, allow_fallback = _resolve_openrouter_tier(task, model)
    try:
        from llm.openrouter_pool import openrouter_pool_manager  # noqa: PLC0415

        ranked = openrouter_pool_manager.get_ranked_keys_for_tier(tier, allow_fallback=allow_fallback)
        if ranked:
            return ranked
        # Se o tier tem chaves provisionadas mas todas estao em cooldown/revogadas,
        # respeitar o isolamento (retorna [] em vez de vazar para Tier 1).
        if openrouter_pool_manager.get_pool_keys(tier):
            return []
    except Exception as exc:  # noqa: BLE001
        logger.debug("Fallback para OPENROUTER_KEYS legado: %s", exc)
    return OPENROUTER_KEYS


async def _try_compress_openrouter(
    session: aiohttp.ClientSession,
    system_prompt: str,
    text: str,
    task_agent: str,
    _c: Callable[[str], str],
    manager: QueueManager,
) -> str | None:
    OPENROUTER_ALTERNATIVE_MODELS = te.OPENROUTER_ALTERNATIVE_MODELS

    compression_model = next(
        (m for m in OPENROUTER_ALTERNATIVE_MODELS if "r1" not in str(m).lower()),
        OPENROUTER_ALTERNATIVE_MODELS[0] if OPENROUTER_ALTERNATIVE_MODELS else "nvidia/nemotron-3.5-lightning:free",
    )
    dummy_task = Task(
        id=f"COMPRESSION-OR-{int(time.time())}",
        description="Context compression task via OpenRouter",
        agent=task_agent,
        status="running",
        timestamp=datetime.now(UTC).isoformat(),
        metadata={COMPRESSION_TASK_FLAG: True},
    )
    compression_keys = _resolve_openrouter_keys_for_task(dummy_task, compression_model)
    if not compression_keys:
        return None

    logger.info(
        f"[[{_c(task_agent)}]{task_agent}[/]] Acionando compressao cognitiva via OpenRouter ({compression_model})..."
    )

    result = await _try_provider(
        session=session,
        provider="openrouter",
        model=compression_model,
        system_prompt=system_prompt,
        user_prompt=text,
        keys=compression_keys,
        task=dummy_task,
        manager=manager,
        max_retries=1,
        timeout=make_client_timeout(total=60.0, connect=15.0, sock_read=45.0),
    )

    if result and result not in ["SKIP_KEY", "ROUTE_BLOCKED"]:
        COMPRESSION_CIRCUIT_BREAKER[CB_CONSECUTIVE_FAILURES] = 0
        return result.get("text")

    logger.warning(f"[[{_c(task_agent)}]{task_agent}[/]] Falha na compressao via OpenRouter.")
    return None


def _aplicar_reordenacao_laya_s1(models_to_try: list[str], intencao_s1: dict) -> list[str]:
    """Reordena models_to_try pela classificacao zero-download S1 (laya).

    Texto nao-latino (devanagari/han/non-latin) tenta primeiro o modelo local
    multi-script gemma4:e4b (zero $) antes do cloud, promovendo-o para index 0
    mesmo se ja estiver mais abaixo na lista.
    """
    _script = str(intencao_s1.get("script", "") or "")
    target_multiscript = os.environ.get("CHICO_S1_MULTISCRIPT_MODEL", "gemma4:e4b").strip() or "gemma4:e4b"
    if _script in {"devanagari", "han", "non-latin"}:
        if target_multiscript in models_to_try:
            models_to_try.remove(target_multiscript)
        models_to_try.insert(0, target_multiscript)
    return models_to_try


def _resolve_designated_model(agent_clean: str, task: Task) -> str | None:
    # A politica de roteamento e a autoridade aqui desde 2026-08-28. Antes esta
    # linha lia `primary_model` do manifesto direto, e `AGENT_MODEL_MAP` --
    # resolvido pela politica em core/config -- nao tinha consumidor de
    # producao: 19 dos 19 agentes rodavam num modelo que a politica nao havia
    # escolhido. `modelo_do_agente` e a fonte unica dos quatro leitores.
    model_override = (task.metadata or {}).get("model_override")
    raw_model = te.modelo_do_agente(agent_clean, override=model_override)
    designated_model = str(raw_model) if raw_model else None
    if not designated_model or "PYTEST_CURRENT_TEST" in os.environ:
        return designated_model

    if model_override:
        return designated_model

    designated_provider = _infer_provider_for_model(designated_model)
    missing_openai_key = designated_provider == "openai" and not os.environ.get("OPENAI_API_KEY", "").strip()
    # Quando a credencial da politica nao esta ativa ou prefer_cost_saving_mode
    # direciona custom agents para a malha local/free/flash, devolve None para
    # deixar _reorder_models_for_economy aplicar especialidade:
    # locais/free -> 3.5-flash-lite (fast_operations) / 3.8-flash (reasoning).
    if designated_provider == "anthropic" or missing_openai_key:
        return None
    if designated_provider == "openai" and te._feature_enabled("prefer_cost_saving_mode"):
        return None
    if (
        designated_model == GEMINI_FAST_MODEL
        and te.AGENT_ROUTING_MAP.get(task.agent, AGENT_TYPE_FAST) == AGENT_TYPE_FAST
        and te._feature_enabled("prefer_cost_saving_mode")
    ):
        return None
    return designated_model


def _prioritize_model(models_to_try: list[str], model: str | None) -> None:
    if not model:
        return
    if model in models_to_try:
        models_to_try.remove(model)
    models_to_try.insert(0, model)


async def _prepare_routing_pipeline(task: Task, manager: QueueManager) -> tuple[list[str], str, str | None]:
    agent_type = te.AGENT_ROUTING_MAP.get(task.agent, AGENT_TYPE_FAST)
    models_to_try = list(te.DEEP_THINKING_MODELS) if agent_type == AGENT_TYPE_DEEP else list(te.FAST_OPERATIONS_MODELS)

    agent_clean = task.agent.replace("@", "")
    designated_model = _resolve_designated_model(agent_clean, task)
    if designated_model is None:
        designated_model = GEMINI_FAST_MODEL if agent_type == AGENT_TYPE_DEEP else GEMINI_COMPRESSION_MODEL
    _prioritize_model(models_to_try, designated_model)

    recent_failure = (time.time() - COMPRESSION_CIRCUIT_BREAKER[CB_LAST_FAILURE]) < 900
    frequent_failures = COMPRESSION_CIRCUIT_BREAKER[CB_CONSECUTIVE_FAILURES] >= 3
    prefer_local_fallback = recent_failure and frequent_failures

    # Dominio: declarado na tarefa vence; derivado do agente cobre o resto.
    # Antes so o declarado era lido, e NENHUM modulo o declarava -- medido: o
    # roteamento vivia inteiramente no eixo economico. `resolver_dominio` e a
    # fonte unica dos dois caminhos.
    from llm.routing import resolver_dominio  # noqa: PLC0415

    domain_str = resolver_dominio(task)

    models_to_try = _reorder_models_for_economy(
        models_to_try,
        prefer_local=prefer_local_fallback,
        designated_model=designated_model,
        domain=domain_str,
    )
    if (
        agent_type == AGENT_TYPE_DEEP
        and models_to_try
        and models_to_try[0] == GEMINI_FAST_MODEL
        and GEMINI_COMPRESSION_MODEL in models_to_try
    ):
        models_to_try.remove(GEMINI_COMPRESSION_MODEL)
        models_to_try.insert(1, GEMINI_COMPRESSION_MODEL)
    models_to_try = _inject_openrouter_alternatives(models_to_try, designated_model)
    models_to_try = await _apply_model_health_gate(models_to_try, manager, task)

    # [CAMADA S1 -- Laya | CLAUDE.md Secao 6.5 consumidor real | Secao 3 fonte-unica preservada]
    # Uma unica classificacao zero-download (core/arbitrator::_registrar_intencao_s1,
    # em Task.metadata["intencao_s1"]) vira telemetry + fator de reordencao no caminho
    # quente de call_llm_api ("Ponto unico de entrada da Cognicao SOTA"). A fonte-unica
    # (modelo_do_agente/decidir/rotear) NAO e alterada: laya apenas reordena a lista de
    # candidatos. Backward-compatible: sem intenciao_s1, o pipeline segue a politica
    # original (zero regressions em routing_policy / mcp_addon / agents_sota).
    # ROI: texto nao-latino (devanagari/han/non-latin) -> tenta primeiro o modelo local
    # multi-script gemma4:e4b (zero $) antes do cloud; PT/ES (latin, nao ingles) ficam
    # para o primario (claude/gemini). Se o local falhar, call_llm_api faz fallback ao
    # proximo candidato (graceful).
    _intencao_s1 = cast(dict, (task.metadata or {}).get(META_INTENCAO_S1) or {})
    if _intencao_s1:
        models_to_try = _aplicar_reordenacao_laya_s1(models_to_try, _intencao_s1)

    return models_to_try, agent_type, designated_model


# =========================================================================
# ORQUESTRADOR CENTRAL
# =========================================================================


async def _compress_context(
    text: str,
    task_agent: str,
    manager: QueueManager,
    prefer_local_fallback: bool = False,
) -> str:
    """Usa um LLM rapido para comprimir um contexto longo, preservando a essencia."""
    if len(text) < 3000:
        return text

    _c = te._c
    # Cache por conteudo: project_context e agent_memory sao estaveis entre tasks
    # do mesmo agente; sem isto cada task pagava 2 chamadas de compressao identicas.
    # O hash inclui o system_prompt, entao mudanca de instrucao invalida sozinho.
    cache_prompt = (
        "COMPRESSION::"
        + hashlib.sha256(
            (te.SYSTEM_CONFIG.get("compression_system_prompt", "") + "\x00" + text).encode("utf-8")
        ).hexdigest()
    )
    try:
        cached = await manager.get_first_cached_response([COMPRESSION_CACHE_SCOPE], cache_prompt)
        if cached:
            return cached
    except Exception:  # noqa: BLE001,S110
        pass
    try:
        system_prompt = te.SYSTEM_CONFIG.get(
            "compression_system_prompt",
            "Voce e um especialista em sumarizacao. Resuma o texto a seguir de forma densa e informativa, preservando todos os pontos criticos, nomes de arquivos, decisoes chave e a intencao original. O output deve ser em portugues (Pure ASCII).",
        )
        session = get_global_http_session()

        gemini_failed = False
        if not prefer_local_fallback:
            response, gemini_failed = await _try_compress_gemini(session, system_prompt, text, task_agent, _c, manager)
            if response:
                await manager.update_llm_cache(COMPRESSION_CACHE_SCOPE, cache_prompt, response)
                return response
        else:
            gemini_failed = True

        if prefer_local_fallback or gemini_failed:
            response = await _try_compress_openrouter(session, system_prompt, text, task_agent, _c, manager)
            if response:
                await manager.update_llm_cache(COMPRESSION_CACHE_SCOPE, cache_prompt, response)
                return response

        logger.warning(
            f"[[{_c(task_agent)}]{task_agent}[/]] Compressao indisponivel (nenhum provedor respondeu). Usando contexto original."
        )
        COMPRESSION_CIRCUIT_BREAKER[CB_CONSECUTIVE_FAILURES] += 1
        COMPRESSION_CIRCUIT_BREAKER[CB_LAST_FAILURE] = time.time()
        return text
    except Exception as e:  # noqa: BLE001
        safe_err = str(e).encode("ascii", "backslashreplace").decode("ascii")
        logger.warning(
            f"[[{_c(task_agent)}]{task_agent}[/]] Falha na compressao cognitiva. Usando contexto original: {safe_err}"
        )
        COMPRESSION_CIRCUIT_BREAKER[CB_CONSECUTIVE_FAILURES] += 1
        COMPRESSION_CIRCUIT_BREAKER[CB_LAST_FAILURE] = time.time()
        return text


def _resolve_provider_keys(provider: str | None, model: str, task: Task) -> list[str] | None:
    """Resolve o pool de chaves por provider. None = provider pulado."""
    if provider == PROVIDER_GEMINI:
        return _gemini_key_pool_for_model(model)
    if provider == "openrouter":
        return _resolve_openrouter_keys_for_task(task, model)
    if provider == "anthropic":
        logger.debug("Provedor 'anthropic' indisponivel no momento; pulando modelo %s.", model)
        return None
    if provider == "ollama":
        return OLLAMA_KEYS
    if provider == "local":
        return ["local-dummy-key"]
    return None


async def _dispatch_llm_provider(
    session: Any,
    provider: str | None,
    model: str,
    system_prompt: str,
    user_prompt: str,
    task: Task,
    manager: QueueManager,
    provider_retries: int,
    request_timeout: Any,
    require_json: bool = False,
    **kwargs,
) -> dict | None:
    """Resolve a pool de keys do provider e delega para _try_provider.

    Abstrai o dispatch if/elif de providers (gemini/openrouter/anthropic/local)
    para manter call_llm_api dentro do teto de complexidade cognitiva SOTA GOLD.
    """
    # _resolve_provider_keys devolve None para provider desconhecido, inclusive
    # None. Tornar o narrowing explicito satisfaz o Pyrefly sem mudar o contrato:
    # _try_provider exige str, e passar None nunca foi um caminho valido.
    if provider is None:
        return None
    keys = _resolve_provider_keys(provider, model, task)
    if keys is None:
        return None
    retries = 1 if provider == "local" else provider_retries
    return await _try_provider(
        session,
        provider,
        model,
        system_prompt,
        user_prompt,
        keys,
        task,
        manager,
        retries,
        request_timeout,
        require_json=require_json,
        **kwargs,
    )


async def _try_apply_s1_advisory(task: Task, manager: QueueManager, system_prompt: str, user_prompt: str) -> str:
    """Aplica System-1 Laya ao system_prompt e registra intencao_s1 em metadata."""
    try:
        from llm.laya_bridge import compor_advisory_s1  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

        updated_prompt, laya_metadata = compor_advisory_s1(system_prompt, user_prompt)
        if laya_metadata:
            task.metadata[META_INTENCAO_S1] = laya_metadata
            await manager.update_task_metadata(task.id, {META_INTENCAO_S1: laya_metadata}, merge=True)
        return updated_prompt
    except Exception as laya_error:  # pylint: disable=broad-exception-caught
        logger.debug("[laya-s1] advisory unavailable for task %s: %s", task.id, laya_error)
        return system_prompt


async def _save_route_telemetry(
    task: Task,
    manager: QueueManager,
    models_to_try: list[str],
    agent_type: str,
    designated_model: str | None,
    provider_retries: int,
    timeout_seconds: int,
    response: dict,
) -> None:
    """Registra telemetria de selecao de rota e procedencia S1 no QueueManager."""
    route_selected = {
        "route_selected": models_to_try,
        "reason_codes": [
            f"agent_type:{agent_type}",
            f"designated_model:{designated_model}" if designated_model else "designated_model:none",
            f"provider_retries:{provider_retries}",
            f"timeout_seconds:{timeout_seconds}",
        ],
        "model_used": response.get("model"),
        "provider_used": response.get("provider"),
        "latency_ms": response.get("latency_ms"),
        "retry_count": response.get("retry_count", 0),
    }
    _s1 = cast(dict, (task.metadata or {}).get(META_INTENCAO_S1) or {})
    if _s1:
        route_selected["reason_codes"].append(
            f"s1:{_s1.get('modelo_sugerido', 'multilingual')}|{_s1.get('script', 'unknown')}"
        )
    await manager.update_task_metadata(task.id, route_selected, merge=True)


# Funcao para chamar a API da LLM, tratando diferentes modelos e chaves de API.
async def call_llm_api(
    task: Task,
    system_prompt: str,
    user_prompt: str,
    manager: QueueManager,
    require_json: bool = False,
    **kwargs,
) -> str:
    """Ponto unico de entrada da Cognicao SOTA. Roteia, protege e executa."""
    te._maybe_reload_config()
    _c = te._c

    if await is_cognitive_hibernation_active(manager, task):
        raise APIBudgetExhaustedError("Sistema em hibernacao cognitiva.")

    system_prompt = await _try_apply_s1_advisory(task, manager, system_prompt, user_prompt)
    prepared_routing = kwargs.pop("prepared_routing", None)
    if prepared_routing is not None:
        models_to_try, agent_type, designated_model = prepared_routing
    else:
        models_to_try, agent_type, designated_model = await _prepare_routing_pipeline(task, manager)

    logger.info(f"[[{_c(task.agent)}]{task.agent}[/]] Rota de modelos selecionada: {agent_type} -> {models_to_try}")

    timeout_seconds = te._agent_sla_value(task.agent, "llm_timeout_seconds", 600)
    provider_retries = te._agent_sla_value(task.agent, "provider_retries", 2)
    request_timeout = make_client_timeout(total=timeout_seconds, connect=15, sock_read=min(300, timeout_seconds))

    session = get_global_http_session()

    for model in models_to_try:
        provider = _infer_provider_for_model(model)
        if provider and await _is_route_blocked(_route_identifier(provider, model)):
            logger.warning(
                f"[[{_c(task.agent)}]{task.agent}[/]] Rota em cooldown: {provider}:{model}. Pulando temporariamente."
            )
            continue

        response = await _dispatch_llm_provider(
            session,
            provider,
            model,
            system_prompt,
            user_prompt,
            task,
            manager,
            provider_retries,
            request_timeout,
            require_json=require_json,
            **kwargs,
        )

        if response:
            await _save_route_telemetry(
                task,
                manager,
                models_to_try,
                agent_type,
                designated_model,
                provider_retries,
                timeout_seconds,
                response,
            )
            return response["text"]

    logger.error(f"[[{_c(task.agent)}]{task.agent}[/]] Esgotamento absoluto do pool de APIs/Chaves.")
    raise APIKeysExhaustedError(
        "As chaves de API falharam sucessivamente ou estao temporariamente sob Rate Limit severo."
    )
