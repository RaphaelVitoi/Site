# pylint: disable=line-too-long, broad-exception-caught, protected-access, logging-fstring-interpolation, import-outside-toplevel
"""
Execution -- Orquestracao central de execucao de tarefas e workflow completo.
"""

from __future__ import annotations

import asyncio
from collections.abc import Mapping
import contextlib
from datetime import UTC, datetime, timedelta
import gc
import logging
import os
from pathlib import Path
import re
import sqlite3
import time
from typing import Any, cast

from agents.autonomy import apply_god_mode, get_autonomy_mode
import agents.context_builder as cb
from agents.dispatcher import (
    DispatcherSubtask,
    _parse_dispatcher_subtasks_strict,
    _retry_dispatcher_schema_once,
)
from agents.fallback import _create_dispatcher_fallback_plan
from core.mcp_routing import MCP_OUTPUT_KEYS, apply_mcp_addon_routing
import core.runtime as te
from core.schemas import Task, TaskMetadata
from database.queue_manager import QueueManager
import engine.cognitive as local_engine
from llm.budget import (
    APIBudgetExhaustedError,
    APIKeysExhaustedError,
    is_cognitive_hibernation_active,
)
from llm.orchestrator import _prepare_routing_pipeline, call_llm_api
from monitoring.telemetry import send_toast, write_economic_log

logger = logging.getLogger(__name__)
_BACKGROUND_TASKS: set[asyncio.Task[Any]] = set()

# Mapeamento Global de Entidades SOTA (Mantidos para referencia local)
AGENT_MAVERICK = "@maverick"
AGENT_CHICO = "@chico"
AGENT_ARCHITECT = "@architect"
AGENT_PLANNER = "@planner"
AGENT_DISPATCHER = "@dispatcher"
AGENT_PESQUISADOR = "@pesquisador"
AGENT_PROMPTER = "@prompter"
AGENT_AUDITOR = "@auditor"
AGENT_IMPLEMENTOR = "@implementor"
AGENT_VERIFIER = "@verifier"
AGENT_CURATOR = "@curator"
AGENT_VALIDADOR = "@validador"
AGENT_ORGANIZADOR = "@organizador"
AGENT_SEQUENCIADOR = "@sequenciador"
AGENT_SECURITYCHIEF = "@securitychief"
AGENT_BIBLIOTECARIO = "@bibliotecario"
AGENT_SKILLMASTER = "@skillmaster"
AGENT_HISTORIAN = "@historian"
AGENT_GEMMA4 = "@gemma4"
AGENT_SUBAGENT = "@subagent"


async def _create_system_task(
    manager: QueueManager,
    task_id: str,
    description: str,
    agent: str,
    priority: str = "high",
):
    """Cria uma tarefa de sistema de forma robusta, com logging detalhado."""
    try:
        if not await manager.get_task(task_id):
            system_task = Task(
                id=task_id,
                description=description,
                agent=agent,
                timestamp=datetime.now(UTC).isoformat(),
                metadata={"priority": priority},
            )
            await manager.add_task(system_task)
            logger.info(f"[SISTEMA IMUNOLOGICO] Tarefa de sistema '{task_id}' para {agent} criada com sucesso.")
            return True
    except Exception as e:  # noqa: BLE001
        logger.critical(f"[SISTEMA IMUNOLOGICO] FALHA CRITICA ao criar tarefa de sistema '{task_id}': {e}")
    return False


def _escalate_security_cognition(task: Task) -> None:
    priority = task.metadata.get("priority", "medium") if task.metadata else "medium"
    if task.agent == AGENT_SECURITYCHIEF and priority in ["high", "critical"]:
        # SOTA: model_copy e o padrao correto do Pydantic v2 para mutacao segura.
        # Evita falha silenciosa em models frozen e AttributeError em v2 strict.
        new_metadata = {**(task.metadata or {}), "model_override": "gemini-3.5-flash-lite"}
        object.__setattr__(task, "metadata", new_metadata)
        logger.info(
            f"[[{te._c(task.agent)}]{task.agent}[/]] [bold red]CRITICAL SEC[/]: Escalando cognicao de seguranca para gemini-3.5-flash-lite."
        )


async def _apply_task_mcp_routing(task: Task, manager: QueueManager) -> None:
    original_metadata = dict(task.metadata or {})
    routed_metadata = apply_mcp_addon_routing(task.description, original_metadata)
    if routed_metadata == original_metadata:
        return

    object.__setattr__(task, "metadata", routed_metadata)
    mcp_patch = {key: routed_metadata[key] for key in MCP_OUTPUT_KEYS if key in routed_metadata}
    if mcp_patch:
        await manager.update_task_metadata(task.id, mcp_patch, merge=True)


def _record_positive_timing(timing_metrics: dict[str, float | str], metric: str, value: int) -> None:
    if value > 0:
        timing_metrics[metric] = value


async def _compress_agent_context(
    task: Task,
    manager: QueueManager,
    operational_agents: tuple[str, ...],
    project_context: str,
    agent_memory: str,
    timing_metrics: dict[str, float | str],
) -> tuple[str, str]:
    if task.agent in operational_agents:
        if len(project_context) > 6000:
            project_context = (
                project_context[:6000] + "\n\n[TRUNCADO SOTA: AGENTE OPERACIONAL PRESCINDE DE CONTEXTO MASSIVO]"
            )
        return project_context, agent_memory

    project_context, agent_memory, comp_ms = await cb._apply_context_compression(
        project_context, agent_memory, task, manager
    )
    _record_positive_timing(timing_metrics, "context_compression_ms", comp_ms)
    return project_context, agent_memory


async def process_agent_task(task: Task, manager: QueueManager, timing_metrics: dict[str, float | str]) -> str:
    """Motor de orquestracao SOTA descentralizado."""
    # SOTA: Avaliacao Antecipada de Bypass Cognitivo
    if task.metadata and task.metadata.get("skip_llm"):
        logger.info(
            f"[[{te._c(task.agent)}]{task.agent}[/]] [bold green]BYPASS COGNITIVO[/] Operacao estatica de I/O identificada. Contornando LLM."
        )
        return task.description

    # Recalcula a selecao para a descricao atual. Isso evita que uma subtask
    # herde silenciosamente o addon escolhido para o pai e torna o uso
    # observavel na DAL sem iniciar servidores ou chamadas externas.
    await _apply_task_mcp_routing(task, manager)

    agent_clean = task.agent.replace("@", "")
    strategic_agents = (AGENT_MAVERICK, AGENT_PESQUISADOR, AGENT_ARCHITECT)
    n_rag_results = 7 if task.agent in strategic_agents else 3

    # SOTA: Friccao Zero. Erradicacao de buscas RAG ociosas para agentes operacionais.
    operational_agents = (
        AGENT_DISPATCHER,
        AGENT_SKILLMASTER,
        AGENT_SEQUENCIADOR,
        AGENT_HISTORIAN,
        AGENT_ORGANIZADOR,
    )

    # Funcao encapsulada auxiliar para condicionar a busca RAG dentro do gather
    async def _fetch_collective_memory() -> tuple[str, int]:
        if task.agent not in operational_agents:
            return await cb._query_collective_memory(task, n_rag_results)
        return "", -1

    # SOTA: Aglutinacao de I/O Independente. Busca Web, RAG e Leituras Fisicas em paralelo.
    (
        (agent_memory, project_context),
        task_docs,
        (web_context, web_ms),
        (collective_memory, rag_ms),
    ) = await asyncio.gather(
        cb._read_agent_and_project_contexts(agent_clean),
        cb._inject_task_docs(task),
        cb._execute_web_search(task, manager),
        _fetch_collective_memory(),
    )

    if timing_metrics is None:
        timing_metrics = {}

    _record_positive_timing(timing_metrics, "web_search_ms", web_ms)
    _record_positive_timing(timing_metrics, "rag_query_ms", rag_ms)
    _escalate_security_cognition(task)

    # SOTA: Bypass de compressao (LLM) onerosa para operacionais. Truncamento linear direto no array de chars.
    project_context, agent_memory = await _compress_agent_context(
        task,
        manager,
        operational_agents,
        project_context,
        agent_memory,
        timing_metrics,
    )

    autonomy_mode = await get_autonomy_mode(manager)
    system_prompt, user_prompt = await cb._assemble_prompt(
        task,
        project_context,
        web_context,
        collective_memory,
        agent_memory,
        task_docs,
        agent_clean,
        autonomy_mode,
    )

    prepared_routing = await _prepare_routing_pipeline(task, manager)
    models_to_try, _, _ = prepared_routing
    if models_to_try:
        timing_metrics["routed_model"] = models_to_try[0]
    cached_response = await manager.get_first_cached_response(models_to_try, user_prompt)
    if cached_response:
        logger.info(f"[{te._c(task.agent)}]{task.agent}[/] [dim]Cache hit. Usando sabedoria armazenada.[/]")
        return cached_response

    # Gatekeeper do Orcamento Cognitivo
    budget_ok = await manager.check_and_increment_usage()
    if not budget_ok:
        raise APIBudgetExhaustedError("O orcamento diario de chamadas a API foi esgotado.")

    # Call LLM API
    require_json = task.agent == "@dispatcher"
    return await call_llm_api(
        task,
        system_prompt,
        user_prompt,
        manager,
        require_json=require_json,
        prepared_routing=prepared_routing,
    )


async def _process_dispatcher_output(task: Task, manager: QueueManager, response_text: str) -> None:
    try:
        parsed_subtasks = _parse_dispatcher_subtasks_strict(response_text)
        await _enqueue_subtasks(task, manager, parsed_subtasks, "dispatcher_json_validated")
        logger.info(
            f"[bold blue][>] ESTRATEGIA[/] [cyan]{task.id}[/] fragmentada em [bold]{len(parsed_subtasks)}[/] sub-tarefas interdependentes."
        )
    except Exception as e:  # noqa: BLE001
        logger.warning(f"[{task.id}] Falha ao interpretar matriz do Dispatcher: {e}")
        retry_subtasks = await _retry_dispatcher_schema_once(task, manager, response_text)
        if retry_subtasks:
            await _enqueue_subtasks(task, manager, retry_subtasks, "dispatcher_schema_retry_success")
            logger.info(
                f"[bold blue][>] ESTRATEGIA[/] [cyan]{task.id}[/] normalizada via retry de schema com [bold]{len(retry_subtasks)}[/] sub-tarefas."
            )
        else:
            await manager.update_task_metadata(task.id, {"reason_codes": ["dispatcher_parse_failed"]}, merge=True)
            await _create_dispatcher_fallback_plan(task, manager)


def _build_subtask_metadata(
    task: Task,
    st: DispatcherSubtask,
    created_ids: list[str],
    agents_list: list[str],
    reason_code: str,
) -> TaskMetadata:
    meta: TaskMetadata = task.metadata.copy() if task.metadata else {}
    meta["route_selected"] = agents_list

    raw_reasons = meta.get("reason_codes", [])
    reason_codes = [str(r) for r in raw_reasons] if isinstance(raw_reasons, list) else []
    if reason_code not in reason_codes:
        reason_codes.append(reason_code)
    meta["reason_codes"] = reason_codes

    if st.depends_on:
        meta["depends_on"] = [created_ids[idx] for idx in st.depends_on if idx < len(created_ids)]
    meta["domain"] = st.domain
    if st.metadata:
        meta.update(st.metadata)

    # O plano MCP e contextual, nao uma heranca cega do pai.
    return apply_mcp_addon_routing(st.description, meta)


async def _enqueue_subtasks(
    task: Task,
    manager: QueueManager,
    subtasks: list[DispatcherSubtask],
    reason_code: str,
) -> None:
    created_ids = [f"{task.id}-SUB-{i + 1}" for i in range(len(subtasks))]
    agents_list = [sub.agent for sub in subtasks]

    tasks_to_insert = []
    for i, st in enumerate(subtasks):
        meta = _build_subtask_metadata(task, st, created_ids, agents_list, reason_code)
        new_task = Task(
            id=created_ids[i],
            description=st.description,
            agent=st.agent,
            timestamp=datetime.now(UTC).isoformat(),
            metadata=meta,
        )
        tasks_to_insert.append(manager.add_task(new_task))

    if tasks_to_insert:
        await asyncio.gather(*tasks_to_insert)


async def _handle_api_budget_exhaustion(task: Task, manager: QueueManager):
    logger.error(f"[bold red][!] ORCAMENTO ESGOTADO[/] Falha na tarefa [cyan]{task.id}[/].")
    await manager.update_task_status(task.id, "pending")
    await manager.update_task_metadata(task.id, {"workflow_status": "pending_budget_exhausted"}, merge=True)

    now = datetime.now(UTC)
    tomorrow = now.date() + timedelta(days=1)
    hibernation_target = datetime.combine(tomorrow, datetime.min.time(), tzinfo=UTC)
    await manager.set_system_state("hibernation_until", hibernation_target.isoformat())

    notification_id = f"BUDGET-ALERT-{now.strftime('%Y%m%d')}"
    notification_desc = (
        "ALERTA CRITICO: O orcamento diario de API foi esgotado. O sistema entrara em hibernacao ate o proximo ciclo."
    )
    await _create_system_task(manager, notification_id, notification_desc, AGENT_CHICO, "critical")


async def _handle_api_keys_exhaustion(task: Task, manager: QueueManager):
    logger.warning(
        f"[bold yellow][!] CHAVES TEMPORARIAMENTE EXAURIDAS[/] [cyan]{task.id}[/] devolvida e preservada na fila."
    )
    await manager.update_task_status(task.id, "pending")
    await manager.update_task_metadata(task.id, {"workflow_status": "pending_keys_exhausted"}, merge=True)

    now = datetime.now(UTC)
    resume_time = now + timedelta(minutes=3)
    await manager.set_system_state("hibernation_until", resume_time.isoformat())


async def _handle_task_failure(
    e: Exception,
    task: Task,
    manager: QueueManager,
    start_time: float,
    timing_metrics: dict,
    response_text: str,
) -> None:
    """Isola a governanca de panico, esgotamento e curas do sistema."""
    if isinstance(e, APIBudgetExhaustedError):
        await _handle_api_budget_exhaustion(task, manager)
        return

    if isinstance(e, APIKeysExhaustedError):
        await _handle_api_keys_exhaustion(task, manager)
        return

    safe_err_msg = str(e).encode("ascii", "backslashreplace").decode("ascii")
    logger.error(
        f"[bold red][X] ENTROPIA DETECTADA[/] Tarefa [cyan]{task.id}[/] falhou nas maos de [{te._c(task.agent)}]{task.agent}[/].\n[dim]{safe_err_msg}[/]"
    )
    await manager.update_task_status(task.id, "failed")

    fail_metadata = {
        "workflow_status": "failed",
        "workflow_duration_ms": int((time.monotonic() - start_time) * 1000),
        "last_error_class": type(e).__name__,
        "last_error_message": safe_err_msg[:400],
    }
    fail_metadata.update(timing_metrics)
    await _dispatch_task_lifecycle_event(
        task,
        event_type="custom_agent_task_failed",
        severity="critical",
        extra_payload={
            "workflow_duration_ms": fail_metadata["workflow_duration_ms"],
            "error_class": fail_metadata["last_error_class"],
            "error_message": fail_metadata["last_error_message"],
            "summary": f"Falha {fail_metadata['last_error_class']}: {safe_err_msg[:240]}",
        },
        target_metadata=cast(dict[str, Any], fail_metadata),
    )
    await manager.update_task_metadata(task.id, fail_metadata, merge=True)

    duration = time.monotonic() - start_time
    await _registrar_desfecho_no_dream_rsi(task, "failed", duration)
    write_economic_log(task, duration, "FAILED")
    send_toast("Entropia Sistemica (CRITICAL)", f"Falha na tarefa do {task.agent}.", "error")

    is_system_task = task.id.startswith(("AUTOFIX", "RESONANCE", "HANDOFF"))
    if not is_system_task:
        safe_response = response_text[:1000].encode("ascii", "backslashreplace").decode("ascii")
        fix_id = f"AUTOFIX-{task.id}"
        fix_desc = f"[AUTO-CORRECAO SOTA | LEI ZERO]\nA tarefa '{task.id}' falhou. Diagnostico Bayesiano exigido.\nErro: {safe_err_msg}\nResposta original: {safe_response}"
        if await _create_system_task(manager, fix_id, fix_desc, task.agent, "critical"):
            logger.info(
                f"[bold orange3][+] AUTO-CURA[/] Anticorpos acionados via {task.agent} para a tarefa [cyan]{task.id}[/]"
            )

        resonance_id = f"RESONANCE-{task.id}"
        resonance_desc = (
            f"[AUDITORIA FRACTAL | LEI ZERO]\nA tarefa '{task.id}' quebrou. Steelmaning do bug obrigatorio.\n"
            f"Erro: {safe_err_msg}\nResposta original: {safe_response}"
        )
        await _create_system_task(manager, resonance_id, resonance_desc, AGENT_MAVERICK, "high")


async def _process_observers_and_handoff(task: Task, manager: QueueManager) -> None:
    await _notify_observers(task, manager)

    autonomy_mode = await get_autonomy_mode(manager)
    if autonomy_mode == "off" or task.id.startswith("AUTOFIX") or task.agent == AGENT_DISPATCHER:
        return

    next_agent = te.HANDOFF_PIPELINE.get(task.agent)
    if not next_agent:
        return

    if autonomy_mode == "partial" and next_agent == AGENT_IMPLEMENTOR:
        logger.info(f"[AUTONOMIA PARCIAL] Fluxo pausado. A etapa critica do {next_agent} exige comando manual.")
        return

    handoff_id = f"HANDOFF-{task.id[-10:]}-{next_agent.strip('@').upper()}"
    if not await manager.get_task(handoff_id):
        new_task = Task(
            id=handoff_id,
            description=f"O agente {task.agent} concluiu sua etapa. Analise '.claude/RELATORIOS/{task.id}.md' e execute a sua.",
            agent=next_agent,
            timestamp=datetime.now(UTC).isoformat(),
        )
        await manager.add_task(new_task)
        logger.info(f"[bold magenta][->] HANDOFF[/] O bastao foi passado para [{te._c(next_agent)}]{next_agent}[/]")


async def _notify_observers(task: Task, manager: QueueManager) -> None:
    raw_observers = task.metadata.get("observers", []) if task.metadata else []
    observers = [str(obs) for obs in raw_observers] if isinstance(raw_observers, list) else []
    for observer in observers:
        logger.info(
            f"[[{te._c(observer)}]{observer}[/]] [bold yellow]OBSERVER SOTA[/] Gerando notificacao estrategica referente a tarefa {task.id}."
        )
        notification_id = f"NOTIFY-{task.id[-10:]}-{observer.strip('@').upper()}"
        if not await manager.get_task(notification_id):
            notification_task = Task(
                id=notification_id,
                description=f"[NOTIFICACAO DE SENTINELA]\nA tarefa epica '{task.id}' foi concluida. Audite o resultado.",
                agent=observer,
                timestamp=datetime.now(UTC).isoformat(),
                metadata={
                    "reference_task": task.id,
                    "priority": "high",
                    "reason": "epic_task_observer_notification",
                },
            )
            await manager.add_task(notification_task)


def _save_task_result_sync(task_id: str, agent: str, response_text: str) -> None:
    """Descarrega a gravacao em disco do resultado para uma thread limpa."""
    # Blindagem SOTA: apenas alfanum, hifens, underscores e pontos sao permitidos.
    safe_task_id = re.sub(r"[^\w\-\.]", "_", Path(task_id).name)[:128]
    result_dir = Path(".claude/RELATORIOS")
    result_dir.mkdir(parents=True, exist_ok=True)
    with open(result_dir / f"{safe_task_id}.md", "w", encoding="utf-8") as f:
        f.write(f"# Resposta: {task_id} ({agent})\n\n{response_text}")


def _set_task_completed_at_sync(db_path: str | os.PathLike[str], task_id: str) -> None:
    is_uri = isinstance(db_path, str) and db_path.startswith("file:")
    with contextlib.closing(sqlite3.connect(db_path, uri=is_uri)) as db, db:
        db.execute(
            "UPDATE tasks SET completedAt = ? WHERE id = ?",
            (datetime.now(UTC).isoformat(), task_id),
        )
        db.commit()


async def _trigger_sync_consciousness(task: Task) -> None:
    """Dispara o pulso de sincronizacao de RAG em background (SOTA v7 GOLD)."""
    try:
        # SOTA: O motor RAG e carregado em background para nao degradar o Kernel
        rag = await te.get_rag_async()
        # Ingestao asincrona disparada via pool de threads
        await rag.ingest_all_memories()
        logger.info(f"[{te._c(task.agent)}]{task.agent}[/] [cyan]SYNC[/]: Consciencia Harmonizada com a nova producao.")
    except Exception as e:
        logger.warning(f"[SYNC FAIL] Falha ao sincronizar consciencia: {e}")


async def _registrar_desfecho_no_dream_rsi(task: Task, status: str, duration_s: float) -> None:
    """Alimenta o historico do Dream-RSI com o desfecho real da tarefa, fora do laco de eventos.

    E a entrada de dados da fase de Sonho (`nexus agent dream-optimize`). Falha aqui nao
    afeta a tarefa, mas aparece no log: telemetria calada foi o que a manteve vazia.
    """
    try:
        from engine.discovery_recorder import recorder_do_runtime  # noqa: PLC0415 -- carga sob demanda

        await asyncio.to_thread(
            recorder_do_runtime().record_task_outcome,
            task.id,
            task.agent,
            task.description,
            status,
            duration_s * 1000.0,
        )
    except Exception as exc:  # noqa: BLE001 -- telemetria nao pode derrubar a tarefa
        logger.warning("[DREAM-RSI] desfecho de %s nao gravado: %s", task.id, exc)


def _maybe_sync_consciousness(task: Task, modified_files: list) -> None:
    """Dispara o pulso de sincronizacao de RAG em background quando a feature esta ativa."""
    if not (te.feature_enabled("enable_auto_sync_consciousness") and modified_files):
        return
    logger.info(f"[[{te._c(task.agent)}]{task.agent}[/]] [bold cyan]SYNC[/]: Pulso de Consciencia disparado.")
    sync_bg_task = asyncio.create_task(_trigger_sync_consciousness(task))
    _BACKGROUND_TASKS.add(sync_bg_task)
    sync_bg_task.add_done_callback(_BACKGROUND_TASKS.discard)


async def _dispatch_task_lifecycle_event(
    task: Task,
    *,
    event_type: str,
    severity: str,
    extra_payload: Mapping[str, Any],
    target_metadata: dict[str, Any],
) -> None:
    """Despacha evento de ciclo de vida da tarefa para o n8n quando configurado."""
    from core.mesh_integrations import N8NBridge  # noqa: PLC0415

    if not N8NBridge.is_configured():
        return
    meta = task.metadata if isinstance(task.metadata, dict) else {}
    n8n_webhook = str(meta.get("n8n_webhook_path") or "").strip() or N8NBridge.default_webhook_path() or None
    n8n_workflow = str(meta.get("n8n_workflow_id") or "").strip() or None
    if not (n8n_webhook or n8n_workflow):
        return
    try:
        n8n_res = await N8NBridge.dispatch_event(
            {
                "event_type": event_type,
                "severity": severity,
                "task_id": task.id,
                "agent": task.agent,
                **dict(extra_payload),
            },
            webhook_path=n8n_webhook,
            workflow_id=n8n_workflow,
        )
        target_metadata["n8n_dispatched"] = n8n_res.dispatched
        if n8n_res.status_code:
            target_metadata["n8n_status_code"] = n8n_res.status_code
    except Exception as exc:  # noqa: BLE001 -- telemetria n8n nao pode derrubar a tarefa
        logger.debug("[N8N] Falha silenciosa ao despachar '%s' para %s: %s", event_type, task.id, exc)
        target_metadata["n8n_dispatched"] = False


async def _dispatch_task_completed_event(
    task: Task,
    modified_files: list,
    final_metadata: TaskMetadata,
) -> None:
    """Despacha o evento n8n de tarefa concluida quando configurado."""
    await _dispatch_task_lifecycle_event(
        task,
        event_type="custom_agent_task_completed",
        severity="info",
        extra_payload={
            "files_changed": modified_files,
            "workflow_duration_ms": final_metadata["workflow_duration_ms"],
            "summary": (task.description or "")[:300],
        },
        target_metadata=cast(dict[str, Any], final_metadata),
    )


def _notify_task_completed_toast(task: Task) -> None:
    priority = task.metadata.get("priority", "medium") if task.metadata else "medium"
    if priority in ["high", "critical"]:
        send_toast(
            f"Simetria ({priority.upper()})",
            f"A tarefa critica foi concluida pelo {task.agent}.",
            "success",
        )


async def _finish_task_success(
    task: Task,
    manager: QueueManager,
    start_time: float,
    modified_files: list,
    timing_metrics: dict,
) -> None:
    await manager.update_task_status(task.id, "completed")
    try:
        await asyncio.to_thread(_set_task_completed_at_sync, manager.db_path, task.id)
    except Exception:  # noqa: BLE001
        logger.exception("[SISTEMA] Falha ao registrar completedAt")

    logger.info(
        f"[bold green][OK] SIMETRIA ALCANCADA[/] [cyan]{task.id}[/] concluida por [{te._c(task.agent)}]{task.agent}[/]"
    )

    _maybe_sync_consciousness(task, modified_files)

    duration = time.monotonic() - start_time
    await _registrar_desfecho_no_dream_rsi(task, "completed", duration)
    final_metadata: TaskMetadata = {
        "workflow_duration_ms": int(duration * 1000),
        "workflow_status": "completed",
    }
    if modified_files:
        final_metadata["files_changed"] = modified_files
    await _dispatch_task_completed_event(task, modified_files, final_metadata)
    final_metadata.update(timing_metrics)
    await manager.update_task_metadata(task.id, final_metadata, merge=True)
    write_economic_log(task, duration, "COMPLETED")
    _notify_task_completed_toast(task)


async def _try_delegate_gemma_task(task: Task, manager: QueueManager) -> bool:
    """Tenta delegar para o Oraculo de Borda (@gemma4). Retorna True se tratado."""
    if task.agent not in (AGENT_GEMMA4, "@gemma"):
        return False

    logger.info(f"[[{te._c(task.agent)}]{task.agent}[/]] Delegando para o Motor Cognitivo Local (Pure Engine)...")
    try:
        await local_engine.process_agent_task(task, manager)
        await manager.update_task_status(task.id, "completed")
        with contextlib.suppress(Exception):
            await asyncio.to_thread(_set_task_completed_at_sync, manager.db_path, task.id)
        return True
    except Exception as e:
        logger.warning(f"Falha no Motor Local: {e}. Tentando workflow padrao como fallback...")
        return False


def _is_subagent_task(task: Task) -> bool:
    metadata_flag = bool(
        task.metadata
        and (
            task.metadata.get("delegate_subagent")
            or task.metadata.get("subagent_tier")
            or task.metadata.get("use_subagents_mesh")
        )
    )
    agent_flag = bool(
        task.agent
        and (
            task.agent in (AGENT_SUBAGENT, "@subagents")
            or task.agent.startswith("@sub_")
            or task.agent.startswith(AGENT_SUBAGENT)
        )
    )
    return metadata_flag or agent_flag


def _build_mission_request(task: Task, meta: dict, tier, request_cls) -> object:
    """Monta SubagentMissionRequest a partir dos metadados da tarefa."""
    raw_datasets = meta.get("ragflow_dataset_ids")
    dataset_ids = [str(d) for d in raw_datasets] if isinstance(raw_datasets, (list, tuple)) else []
    target_files = meta.get("target_files", [])
    prompt_text = task.description if len(task.description) >= 10 else f"{task.description} (subagent execution)"
    return request_cls(
        mission_id=f"MISSION-{task.id}",
        tier=tier,
        prompt=prompt_text,
        target_files=target_files if isinstance(target_files, list) else [],
        use_ragflow=bool(meta.get("use_ragflow", False)),
        ragflow_dataset_ids=dataset_ids,
        use_neo4j=bool(meta.get("use_neo4j", False)),
        thinking_depth=str(meta.get("thinking_depth") or "medium"),
        n8n_webhook_path=str(meta["n8n_webhook_path"]) if meta.get("n8n_webhook_path") else None,
        n8n_workflow_id=str(meta["n8n_workflow_id"]) if meta.get("n8n_workflow_id") else None,
    )


async def _finalize_subagent_mission(task: Task, manager: QueueManager, mission_res, start_time: float) -> None:
    """Persiste resultado, telemetry e handoff de uma missao bem-sucedida."""
    await asyncio.to_thread(_save_task_result_sync, task.id, task.agent, mission_res.report)
    await manager.update_task_metadata(
        task.id,
        {"subagent_execution": mission_res.model_dump(), "workflow_status": "completed"},
        merge=True,
    )
    await _finish_task_success(task, manager, start_time, mission_res.files_modified, {})
    await _process_observers_and_handoff(task, manager)
    gc.collect()


async def _try_delegate_subagent_task(task: Task, manager: QueueManager) -> bool:
    """Tenta delegar para a malha de subagentes locais. Retorna True se tratado com sucesso."""
    if not _is_subagent_task(task):
        return False

    from core.subagents_mesh import (  # noqa: PLC0415
        SubagentMissionRequest,
        resolve_subagent_tier,
        subagents_mesh,
    )

    logger.info(
        f"[[{te._c(task.agent)}]{task.agent}[/]] [SUBAGENTS MESH] Delegando missao para a malha de subagentes..."
    )
    try:
        start_time = time.monotonic()
        meta = task.metadata if isinstance(task.metadata, dict) else {}
        tier = resolve_subagent_tier(meta.get("subagent_tier")) or subagents_mesh.route_task_to_subagent(task)
        mission_req = cast(SubagentMissionRequest, _build_mission_request(task, meta, tier, SubagentMissionRequest))
        mission_res = await subagents_mesh.execute_subagent_pipeline(mission_req)
        if mission_res.status == "SUCCESS":
            await _finalize_subagent_mission(task, manager, mission_res, start_time)
            return True
    except Exception as e_sub:
        logger.warning(f"[SUBAGENTS MESH] Delegacao para {task.id} falhou ({e_sub}). Prosseguindo com workflow padrao.")
    return False


async def execute_task_workflow(task: Task, manager: QueueManager) -> None:
    """
    Orquestrador de Fluxo Funcional SOTA. Processa de maneira limpa o ciclo de vida.
    """
    # SOTA Guard: Bloqueio de Hibernacao Inteligente
    if await is_cognitive_hibernation_active(manager, task):
        logger.warning(
            f"[{te._c(task.agent)}]{task.agent}[/] Hibernacao cognitiva ativa. Preservando tarefa [cyan]{task.id}[/]."
        )
        await manager.update_task_status(task.id, "pending")
        return

    # --- SOTA DELEGATION: Oraculo de Borda (@gemma4) ---
    if await _try_delegate_gemma_task(task, manager):
        return

    # --- SOTA DELEGATION: Malha de Subagentes (Custo Zero Local) ---
    if await _try_delegate_subagent_task(task, manager):
        return

    start_time = time.monotonic()
    timing_metrics = {}
    response_text = ""
    try:
        await manager.update_task_metadata(
            task.id,
            {"workflow_started_at": datetime.now(UTC).isoformat()},
            merge=True,
        )
        response_text = await process_agent_task(task, manager, timing_metrics)

        await asyncio.to_thread(_save_task_result_sync, task.id, task.agent, response_text)

        is_read_only = bool((task.metadata or {}).get("read_only"))
        modified_files = [] if is_read_only else await apply_god_mode(response_text, manager, task.agent)

        if task.agent == AGENT_DISPATCHER:
            await _process_dispatcher_output(task, manager, response_text)

        await _finish_task_success(task, manager, start_time, modified_files, timing_metrics)
        from llm.routing import record_rl_outcome, resolver_dominio  # noqa: PLC0415

        rl_score = record_rl_outcome(
            resolver_dominio(task),
            str(timing_metrics.get("routed_model") or ""),
            success=True,
            latency_ms=(time.monotonic() - start_time) * 1000,
        )
        logger.info("[RL BANDIT] %s +reward -> %.4f (%s)", task.agent, rl_score, timing_metrics.get("routed_model"))
        if not is_read_only:
            await _process_observers_and_handoff(task, manager)
        gc.collect()

    except Exception as e:  # noqa: BLE001
        from llm.routing import record_rl_outcome, resolver_dominio  # noqa: PLC0415

        rl_score = record_rl_outcome(
            resolver_dominio(task),
            str(timing_metrics.get("routed_model") or ""),
            success=False,
            latency_ms=(time.monotonic() - start_time) * 1000,
        )
        logger.info("[RL BANDIT] %s -reward -> %.4f (%s)", task.agent, rl_score, timing_metrics.get("routed_model"))
        await _handle_task_failure(e, task, manager, start_time, timing_metrics, response_text)


async def delegate_subtask_to_mesh(
    task_id: str,
    description: str,
    tier: str | None = None,
    target_files: list[str] | None = None,
) -> Any:
    """Delega diretamente uma sub-tarefa cirurgica para a malha de subagentes locais com custo zero."""
    from core.subagents_mesh import (  # noqa: PLC0415
        SubagentMissionRequest,
        resolve_subagent_tier,
        subagents_mesh,
    )

    resolved_tier = resolve_subagent_tier(tier) or subagents_mesh.route_task_to_subagent(
        Task(id=task_id, description=description, agent=AGENT_SUBAGENT, timestamp=datetime.now(UTC).isoformat())
    )
    prompt_text = description if len(description) >= 10 else f"{description} (subagent execution)"
    req = SubagentMissionRequest(
        mission_id=task_id,
        tier=resolved_tier,
        prompt=prompt_text,
        target_files=target_files or [],
    )
    return await subagents_mesh.execute_subagent_pipeline(req)
