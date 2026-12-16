"""
Worker Loop -- Daemon principal de processamento de tarefas (NEXUS ORCHESTRATOR).
"""
# pylint: disable=broad-exception-caught, global-statement, protected-access, invalid-name, missing-function-docstring, line-too-long

from __future__ import annotations

import asyncio
import contextlib
from datetime import UTC, datetime
import logging
import os
import socket
import time
from typing import Any

import aiofiles
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from agents.execution import execute_task_workflow
from core.arbitrator import UniversalArbitrator
import core.config as _core_config
import core.runtime as te
from core.schemas import Task
from database.queue_manager import QueueManager
from llm.budget import (
    _RATE_LIMITERS,
    GEMINI_KEYS,
    GEMINI_MODEL_KEY_BLOCKLIST,
    KEY_BLOCKLIST,
    OPENROUTER_KEYS,
    ROUTE_BLOCKLIST,
    ROUTE_FAILURE_COUNTS,
    get_telemetry_lock,
)
import llm.session as _llm_session_mod
import task_executor as task_exec
from worker.routines import dispatch_deterministic_routine

__all__ = ["start_worker"]

# SOTA: Otimizacao de FFI e Throttle de Terminal (Economia Generalizada)
if os.name == "nt":
    import ctypes

    _SET_CONSOLE_TITLE_W = ctypes.windll.kernel32.SetConsoleTitleW
    _SET_CONSOLE_TITLE_W.argtypes = [ctypes.c_wchar_p]
else:
    _SET_CONSOLE_TITLE_W = None

_LAST_STATUS_UPDATE = 0.0
_BOOT_MONOTONIC = time.monotonic()
_ACTIVE_TASKS_META: dict[str, tuple[str, float]] = {}
MAX_CONCURRENT_TASKS = 4  # Externalizado: ajuste aqui para escalar o paralelismo

#: Identidade deste processo na coluna `claimed_by` (BK-07). Host e PID bastam
#: para decidir, na recuperacao, se o dono de uma reserva ainda esta vivo.
WORKER_ID = f"{socket.gethostname()}:{os.getpid()}"

logger = logging.getLogger(__name__)
# Compartilha a instancia de Console com RichHandler (task_executor) para pausar
# o spinner ao emitir logs e evitar quebra/duplicacao visual no scrollback.
console: Console = getattr(task_exec, "console", None) or Console()


def _format_uptime(elapsed_s: float) -> str:
    total_s = max(0, int(elapsed_s))
    hours, rem = divmod(total_s, 3600)
    minutes, seconds = divmod(rem, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def _active_tasks_summary(now: float) -> str:
    if not _ACTIVE_TASKS_META:
        return "[dim]IDLE // DAG Watch[/]"
    parts = [f"{agent}:{tid}({int(max(0.0, now - started))}s)" for tid, (agent, started) in _ACTIVE_TASKS_META.items()]
    summary = ", ".join(parts)
    if len(summary) > 72:
        summary = f"{summary[:69]}..."
    return f"[cyan]{summary}[/]"


def _build_boot_panel(counts: dict[str, int]) -> Panel:
    """Constroi painel SOTA compacto de inicializacao do Nexus Worker."""
    deep_head = (getattr(_core_config, "DEEP_THINKING_MODELS", ()) or ("?",))[0]
    fast_head = (getattr(_core_config, "FAST_OPERATIONS_MODELS", ()) or ("?",))[0]
    or_alts = getattr(_core_config, "OPENROUTER_ALTERNATIVE_MODELS", ()) or ()
    or_head = or_alts[0] if or_alts else "n/a"

    grid = Table.grid(padding=(0, 2))
    grid.add_column(style="bold cyan", no_wrap=True)
    grid.add_column(style="white")

    grid.add_row(
        "CORE",
        f"[bold white]NEXUS ORCHESTRATOR[/] | [magenta]Kernel SOTA v8.0 GOLD[/] | "
        f"Worker [dim]{WORKER_ID}[/] | Slots [bold]{MAX_CONCURRENT_TASKS}[/]",
    )
    grid.add_row(
        "MESH",
        f"Pools [green]Gemini:{len(GEMINI_KEYS)}[/] / [cyan]OpenRouter:{len(OPENROUTER_KEYS)}[/] | "
        f"Deep [dim]{deep_head}[/] | Fast [dim]{fast_head}[/] | OR [dim]{or_head}[/]",
    )
    grid.add_row(
        "QUEUE",
        f"Pendentes [yellow]{counts.get('pending', 0)}[/] | "
        f"Rodando [magenta]{counts.get('running', 0)}[/] | "
        f"Completas [green]{counts.get('completed', 0)}[/] | "
        f"Falhas [red]{counts.get('failed', 0)}[/]",
    )
    return Panel(
        grid,
        border_style="cyan",
        title="[bold]ESTABILIDADE OPERACIONAL COMPROVADA[/]",
        subtitle="[dim]Hot-Reload Config | Anti-Overlap Spinner | Circuit Breaker 404/429[/]",
        expand=False,
    )


def _claim_owner_is_dead(claimed_by: str | None) -> bool:
    """Decide se a reserva de uma tarefa 'running' ficou orfa.

    Sem dono registrado (linha anterior a coluna) -> orfa: e o comportamento
    antigo, restrito agora a quem nao tem dono. Dono em OUTRO host -> nao se
    decide daqui; `recover_stalled_tasks` cobre pelo tempo. Dono neste host ->
    orfa se o PID nao existe mais.
    """
    if not claimed_by:
        return True
    host, _, pid_text = claimed_by.rpartition(":")
    if host != socket.gethostname() or not pid_text.isdigit():
        return False
    pid = int(pid_text)
    if pid == os.getpid():
        return True  # reserva deste mesmo PID numa vida anterior do processo
    try:
        import psutil  # pylint: disable=import-outside-toplevel # noqa: PLC0415
    except ImportError:
        return False  # sem como provar a morte, nao se toma a tarefa de ninguem
    return not psutil.pid_exists(pid)


async def _recover_zombies(manager: QueueManager) -> None:
    """SOTA: Crash Recovery -- devolve a fila so as reservas cujo dono morreu.

    BK-07 (auditoria 2026-09-16): o UPDATE anterior resetava TODA tarefa
    'running', de qualquer worker. `claim_task` existe para varios workers; subir
    um segundo processo devolvia a fila o que o primeiro executava, e a tarefa
    rodava duas vezes.
    """
    try:
        claims = await manager.get_running_claims()
        orphan_ids = [task_id for task_id, owner in claims if _claim_owner_is_dead(owner)]
        recovered_count = await manager.release_running_tasks(orphan_ids)
        if recovered_count > 0:
            logger.warning(
                "[CRASH RECOVERY SOTA] %d tarefas orfas ('running' sem dono vivo) foram resgatadas para 'pending'.",
                recovered_count,
            )
    except Exception:  # noqa: BLE001
        logger.exception("[SISTEMA] Falha ao executar Crash Recovery no SQLite")


async def _handle_hibernation(manager: QueueManager, status_line: Any) -> bool:
    """Gerencia a homeostase de limite de budget. Retorna True se o worker deve aguardar."""
    hibernation_ts = await manager.get_system_state("hibernation_until")
    if not hibernation_ts:
        return False

    try:
        hibernation_until = datetime.fromisoformat(hibernation_ts)
        # SOTA: Correcao de tzinfo  apenas adiciona UTC se o datetime for naive.
        # .replace(tzinfo=UTC) num datetime tz-aware substitui sem converter, gerando
        # comparacao incorreta. A forma correta e testar tzinfo antes de substituir.
        if hibernation_until.tzinfo is None:
            hibernation_until = hibernation_until.replace(tzinfo=UTC)
        if datetime.now(UTC) < hibernation_until:
            status_line.update(
                f"[red]HIBERNACAO[/] Orcamento de API esgotado. Retorno as {hibernation_until.strftime('%H:%M')}."
            )
            await asyncio.sleep(60)
            return True

        # SOTA: Reset absoluto da memoria de bloqueios ao acordar da hibernacao
        await manager.set_system_state("hibernation_until", "")
        for limiter in _RATE_LIMITERS.values():
            limiter.reset()
        async with get_telemetry_lock():
            ROUTE_BLOCKLIST.clear()
            KEY_BLOCKLIST.clear()
            GEMINI_MODEL_KEY_BLOCKLIST.clear()
            ROUTE_FAILURE_COUNTS.clear()
        with _core_config._BLOCKLIST_LOCK:
            _core_config.KEY_BLOCKLIST.clear()
        logger.info(
            "[SISTEMA IMUNOLOGICO] Hibernacao concluida. Amnesia de bloqueios induzida. "
            "Rotas, chaves e rate limits restaurados para Friccao Zero."
        )
    except (ValueError, TypeError):
        await manager.set_system_state("hibernation_until", "")  # Reseta estado invalido
    return False


def _update_terminal_status(counts: dict[str, int], running_tasks_count: int, status_line: Any) -> None:
    """Atualiza o terminal com metricas operacionais de forma otimizada (Throttle anti-overhead)."""
    global _LAST_STATUS_UPDATE  # pylint: disable=global-statement
    now = time.monotonic()
    if now - _LAST_STATUS_UPDATE < 1.0:
        return
    _LAST_STATUS_UPDATE = now

    reload_fn = getattr(te, "_maybe_reload_config", None)
    if callable(reload_fn):
        with contextlib.suppress(Exception):
            reload_fn()

    pending_count = counts.get("pending", 0)
    completed_count = counts.get("completed", 0)
    failed_count = counts.get("failed", 0)
    uptime = _format_uptime(now - _BOOT_MONOTONIC)
    blocked_routes = len(ROUTE_BLOCKLIST)
    blocked_keys = len(KEY_BLOCKLIST)
    active_summary = _active_tasks_summary(now)

    if _SET_CONSOLE_TITLE_W:
        current_time = datetime.now(UTC).astimezone().strftime("%H:%M:%S")
        _SET_CONSOLE_TITLE_W(
            f"NEXUS WORKER | P:{pending_count} R:{running_tasks_count}/{MAX_CONCURRENT_TASKS} "
            f"OK:{completed_count} F:{failed_count} | Blk:{blocked_routes}r/{blocked_keys}k | "
            f"Up:{uptime} | {current_time}"
        )

    if status_line:
        status_line.update(
            f"[bold cyan]Vigilia SOTA[/] [dim]up {uptime}[/] | "
            f"P:[yellow]{pending_count}[/] R:[magenta]{running_tasks_count}/{MAX_CONCURRENT_TASKS}[/] "
            f"OK:[green]{completed_count}[/] F:[red]{failed_count}[/] | "
            f"Blk:[dim]{blocked_routes}r/{blocked_keys}k[/] | {active_summary}"
        )


def _format_display_id(task_id: str) -> str:
    if task_id.startswith("NOTIFY-"):
        return f"[bold orange3] {task_id}[/]"
    if task_id.startswith("AUTOFIX-"):
        return f"[bold red] {task_id}[/]"
    if task_id.startswith("RESONANCE-"):
        return f"[bold magenta] {task_id}[/]"
    if task_id.startswith("HANDOFF-"):
        return f"[bold cyan] {task_id}[/]"
    return task_id


async def _process_task_error(e: Exception, task: Task, manager: QueueManager, safe_release: Any = None) -> None:
    error_str = str(e).lower()
    error_class = type(e).__name__

    if error_class == "APIKeysExhaustedError" or "exhaust" in error_str:
        yield_time = task_exec.global_yield_manager.apply_exhaustion_yield(task)
        if callable(safe_release):
            safe_release()
        await asyncio.sleep(yield_time)
        try:
            await manager.update_task_status(task.id, "pending")
        except Exception as db_err:  # noqa: BLE001
            logger.exception(
                "[[%s]%s] Falha ao retornar tarefa %s para pending no SQLite: %s",
                getattr(te, "_c", lambda _: "")(task.agent),
                task.agent,
                task.id,
                db_err,
            )
        return

    if any(
        k in error_str
        for k in [
            "depend",
            "lock",
            "starvation",
            "wait",
            "file not found",
            "no such file",
        ]
    ):
        yield_time = await task_exec.global_yield_manager.apply_yield(task, manager)
        if callable(safe_release):
            safe_release()
        await asyncio.sleep(yield_time)
        try:
            await manager.update_task_status(task.id, "pending")
        except Exception as db_err:  # noqa: BLE001
            logger.exception(
                "[[%s]%s] Falha ao retornar tarefa %s para pending no SQLite: %s",
                getattr(te, "_c", lambda _: "")(task.agent),
                task.agent,
                task.id,
                db_err,
            )
        return

    logger.error(
        "[[%s]%s] Falha catastrofica: %s",
        getattr(te, "_c", lambda _: "")(task.agent),
        task.agent,
        e,
    )
    if callable(safe_release):
        safe_release()
    try:
        await manager.update_task_status(task.id, "failed")
        await manager.update_task_metadata(
            task.id,
            {
                "workflow_status": "failed",
                "last_error_class": error_class,
                "last_error_message": str(e)[:400],
            },
            merge=True,
        )
    except Exception as db_err:  # noqa: BLE001
        logger.exception(
            "[[%s]%s] Falha ao persistir status 'failed' para tarefa %s no SQLite: %s",
            getattr(te, "_c", lambda _: "")(task.agent),
            task.agent,
            task.id,
            db_err,
        )


async def _task_wrapper(task: Task, manager: QueueManager, sem: asyncio.Semaphore) -> None:
    released = False
    _ACTIVE_TASKS_META[task.id] = (task.agent, time.monotonic())

    def _safe_release() -> None:
        nonlocal released
        if not released:
            released = True
            sem.release()

    try:
        routine_result = await dispatch_deterministic_routine(task, manager)
        if routine_result is not None:
            logger.info("[L0_DET] Rotina deterministica concluida para %s.", task.id)
        else:
            await execute_task_workflow(task, manager)
        if hasattr(task_exec, "global_yield_manager"):
            await task_exec.global_yield_manager.clear_yield(task.id)
    except Exception as e:  # noqa: BLE001
        await _process_task_error(e, task, manager, _safe_release)
    finally:
        _ACTIVE_TASKS_META.pop(task.id, None)
        _safe_release()


async def _handle_deadlock(pending_tasks: list[Task], manager: QueueManager) -> None:
    if pending_tasks and not any(t.agent == "@chico" and "DEADLOCK-DAG" in t.id for t in pending_tasks):
        alert_task = Task(
            id=f"DEADLOCK-DAG-{int(time.time())}",
            description=(
                "O Arbitrador Universal detectou um Deadlock Topologico (Ciclo in_degree > 0). "
                "Arbitrar a fila, remover dependencias circulares e restaurar fluxo."
            ),
            agent="@chico",
            status="pending",
            timestamp=datetime.now(UTC).isoformat(),
            metadata={"priority": "critical"},
        )
        await manager.add_task(alert_task)
        logger.error("[STARVATION FATAL] Ciclo Topologico detectado na fila. @chico acionado para arbitrar.")


async def _fail_upstream_dependents(
    tasks: list[Task], dependency_status: dict[str, str | None], manager: QueueManager
) -> None:
    """Marca como 'failed' as tarefas cuja dependencia falhou (semantica upstream_failed)."""
    for task in tasks:
        failed_deps = [d for d in UniversalArbitrator.dependency_ids(task) if dependency_status.get(d) == "failed"]
        await manager.update_task_status(task.id, "failed")
        await manager.update_task_metadata(
            task.id,
            {"workflow_status": "upstream_failed", "failed_dependencies": failed_deps},
            merge=True,
        )
        logger.error("[DAG] Tarefa '%s' falhou por dependencia falha: %s", task.id, ", ".join(failed_deps))


async def _dispatch_optimal_task(
    manager: QueueManager, semaphore: asyncio.Semaphore, running_tasks: set[asyncio.Future[Any]]
) -> None:
    """Extrai e despacha a tarefa de maior utilidade usando o Grafo Topologico CPU com Claim Atomico."""
    pending_tasks = await manager.get_tasks(status="pending")
    if not pending_tasks:
        semaphore.release()
        await asyncio.sleep(0.5)  # Friccao Zero
        return

    # BK-04: o status das dependencias que ja sairam da fila pendente decide se
    # quem depende delas pode rodar. Dependente de tarefa 'failed' nunca ficara
    # pronto; falha-lo explicitamente evita espera eterna e silenciosa.
    external_deps = UniversalArbitrator.external_dependency_ids(pending_tasks)
    dependency_status = await manager.get_task_statuses(external_deps) if external_deps else {}
    upstream_failed = UniversalArbitrator.upstream_failed_tasks(pending_tasks, dependency_status)
    if upstream_failed:
        await _fail_upstream_dependents(upstream_failed, dependency_status, manager)
        semaphore.release()
        return

    loop = asyncio.get_running_loop()
    task = (
        await loop.run_in_executor(None, UniversalArbitrator.extract_optimal_task, pending_tasks, dependency_status)
        if loop
        else None
    )

    if task:
        claimed = await manager.claim_task(task.id, WORKER_ID)
        if not claimed:
            # Outro worker ou processo concorrente ja reivindicou a tarefa
            semaphore.release()
            await asyncio.sleep(0.1)
            return

        display_id = _format_display_id(task.id)
        prio = str((task.metadata or {}).get("priority", "medium")).upper()
        slot_used = len(running_tasks) + 1
        logger.info(
            "[bold magenta][>] ESPACO DE ENTRADA VITAL REQUISITADO:[/] [%s]%s[/] (ID: %s | Prio: %s | Slot: %d/%d)",
            te._c(task.agent),
            task.agent,
            display_id,
            prio,
            slot_used,
            MAX_CONCURRENT_TASKS,
        )

        future = asyncio.create_task(_task_wrapper(task, manager, semaphore))
        running_tasks.add(future)
        future.add_done_callback(running_tasks.discard)
    elif UniversalArbitrator.has_dependency_cycle(pending_tasks):
        await _handle_deadlock(pending_tasks, manager)
        semaphore.release()
        await asyncio.sleep(2.0)
    else:
        # Espera legitima: as prontas dependem de tarefa ainda em execucao. Antes
        # isto disparava alerta de deadlock -- e uma tarefa de LLM para @chico.
        semaphore.release()
        await asyncio.sleep(1.0)


async def _cleanup_worker(manager: QueueManager, running_tasks: set[asyncio.Future[Any]]) -> None:
    """Mitigacao de orfanizacao de tarefas e processos zombies no encerramento."""
    if running_tasks:
        logger.info(
            "[SISTEMA] Cancelando %d tarefas em andamento (Graceful Shutdown)...",
            len(running_tasks),
        )
        for task_future in running_tasks.copy():
            task_future.cancel()
        try:
            _ = await asyncio.wait(running_tasks, timeout=5.0)
        except Exception as e:  # noqa: BLE001
            logger.warning("[SISTEMA] Cancelamento interrompido: %s", e)

    try:
        # So as reservas DESTE worker (BK-07); as de outro processo seguem com ele.
        released = await manager.release_tasks_claimed_by(WORKER_ID)
        logger.info("[SISTEMA] %d tarefas deste worker revertidas para 'pending'.", released)
    except Exception:  # noqa: BLE001
        logger.exception("[SISTEMA] Falha ao curar estado zombie no banco de dados")

    if te.PID_FILE and te.PID_FILE.exists():
        with contextlib.suppress(OSError):
            te.PID_FILE.unlink()  # type: ignore

    close_fn = getattr(_llm_session_mod, "close_all_http_sessions", None)
    if callable(close_fn):
        await close_fn()  # type: ignore[misc]
        await asyncio.sleep(0.250)  # SOTA: Respiro para expurgo de sockets e conexoes SSL do aiohttp


async def start_worker(manager: QueueManager | None = None) -> None:
    if manager is None:
        manager = QueueManager()

    # SOTA: Escreve o PID para permitir parada graciosa e robusta via stop-worker
    if te.PID_FILE:
        try:
            async with aiofiles.open(te.PID_FILE, mode="w", encoding="utf-8") as f:  # type: ignore
                await f.write(str(os.getpid()))
        except OSError:
            logger.exception("Nao foi possivel escrever o arquivo PID em %s", te.PID_FILE)

    # 1. Limpa o terminal via Rich sem spawnar shell externo
    console.clear()

    await _recover_zombies(manager)

    # 2. Varredura inicial da Fila
    counts = await manager.get_task_counts()

    # Painel de Boas-vindas SOTA
    console.print(_build_boot_panel(counts))

    status_line = console.status(
        "[cyan]A imergir os fluxos da rede interligada global de neuronios ciberneticos...[/]",
        spinner="dots",
    )
    status_line.start()

    semaphore = asyncio.Semaphore(MAX_CONCURRENT_TASKS)
    running_tasks = set()

    try:
        while True:
            try:
                if await _handle_hibernation(manager, status_line):
                    continue

                counts = await manager.get_task_counts()
                _update_terminal_status(counts, len(running_tasks), status_line)

                await semaphore.acquire()
                try:
                    await _dispatch_optimal_task(manager, semaphore, running_tasks)
                except Exception:
                    semaphore.release()
                    raise
            except Exception:  # noqa: BLE001
                logger.exception("[bold red]FATAL[/] Arritmia no loop central do worker")
                await asyncio.sleep(5)
    except (KeyboardInterrupt, asyncio.CancelledError):
        status_line.stop()
        logger.info("Pulso encerrado pelo usuario. Hibernando...")
    finally:
        status_line.stop()
        await _cleanup_worker(manager, running_tasks)
