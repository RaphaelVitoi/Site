"""Testes da Onda 1B: worker.routines (L0_DET), worker.loop, task_executor e queue_manager."""

from __future__ import annotations

import asyncio
from datetime import UTC, datetime, timedelta
import os
from pathlib import Path
import socket
import sqlite3
from types import SimpleNamespace
from typing import Any, Literal
from unittest.mock import AsyncMock, MagicMock
from uuid import uuid4

import pytest

from core.schemas import Task
from database.queue_manager import QueueManager
import task_executor as te
import worker.loop as wl
from worker.routines import (
    collect_daily_stats,
    dispatch_deterministic_routine,
    extract_dependencies,
    probe_unified_bus,
    run_db_audit_dag,
    run_db_purge_orphans,
    run_db_vacuum,
)


def _make_task(
    task_id: str = "T-1",
    agent: str = "@implementor",
    status: Literal["pending", "running", "completed", "failed", "cancelled"] = "pending",
    metadata: dict[str, Any] | None = None,
    description: str = "tarefa teste",
) -> Task:
    return Task(
        id=task_id,
        description=description,
        status=status,
        timestamp=datetime.now(UTC).isoformat(),
        agent=agent,
        metadata=metadata or {},
    )


async def _seed_db(tmp_path: Path, name: str | None = None) -> tuple[QueueManager, Path]:
    db_name = name or f"onda1b_{uuid4().hex[:8]}.db"
    db_file = tmp_path / db_name
    qm = QueueManager(str(db_file))
    await qm._ensure_initialized()
    return qm, Path(str(qm.db_path))


# ==========================================
# 1. WORKER ROUTINES (L0_DET)
# ==========================================


def test_extract_dependencies_variants() -> None:
    assert extract_dependencies(None) == []
    assert extract_dependencies("{bad json") == []
    assert extract_dependencies("[1, 2]") == []
    assert extract_dependencies('{"depends_on": "not-list"}') == []
    assert extract_dependencies('{"depends_on": ["A", 2]}') == ["A", "2"]


@pytest.mark.asyncio
async def test_routines_db_audit_purge_vacuum_and_stats(tmp_path: Path) -> None:
    qm, db_file = await _seed_db(tmp_path)
    try:
        await qm.add_task(_make_task("T-OK", status="completed"))
        await qm.add_task(_make_task("T-ORPHAN", status="failed", metadata={"depends_on": ["T-MISSING"]}))

        audit = run_db_audit_dag(db_file)
        assert audit["total_tasks"] == 2
        assert audit["orphans"] == [{"task_id": "T-ORPHAN", "status": "failed", "missing_dep": "T-MISSING"}]

        purge = run_db_purge_orphans(db_file)
        assert purge["purged"] == 1
        assert purge["purged_ids"] == ["T-ORPHAN"]

        audit_after = run_db_audit_dag(db_file)
        assert audit_after["orphans"] == []

        vac = run_db_vacuum(db_file)
        assert vac["status"] == "ok"

        stats = collect_daily_stats(db_file, hours=24)
        assert stats["counts"]["completed"] == 1
        assert len(stats["recent_tasks"]) == 1
    finally:
        await qm.close()


def test_probe_unified_bus_detects_open_and_closed_ports() -> None:
    # `unused` fica aberto durante todo o teste: fechar o socket antes do bind
    # do servidor liberava a porta efêmera, e o SO podia reutilizá-la como
    # open_port (closed == open), tornando o probe "fechado" vivo — flaky
    # observado no CI (run 49302579666, job Python 3.13). Com `unused` aberto
    # (bound, sem listen), a porta segue ocupada, a conexão é recusada e a
    # distinção open != closed é garantida pelo próprio bind.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as unused:
        unused.bind(("127.0.0.1", 0))
        closed_port = unused.getsockname()[1]

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
            srv.bind(("127.0.0.1", 0))
            srv.listen(5)
            open_port = srv.getsockname()[1]
            assert open_port != closed_port

            res_partial = probe_unified_bus(worker_port=open_port, mcp_gateway_port=closed_port, timeout_s=0.25)
            assert res_partial["worker_api"]["alive"] is True
            assert res_partial["mcp_gateway"]["alive"] is False
            assert res_partial["unified_ok"] is False

            res_ok = probe_unified_bus(worker_port=open_port, mcp_gateway_port=open_port, timeout_s=0.25)
            assert res_ok["unified_ok"] is True


@pytest.mark.asyncio
async def test_dispatch_deterministic_routine_fast_path(tmp_path: Path) -> None:
    qm, _ = await _seed_db(tmp_path)
    try:
        non_routine = _make_task("T-LLM", metadata={"priority": "medium"})
        assert await dispatch_deterministic_routine(non_routine, qm) is None

        non_l0 = _make_task("T-L2", metadata={"routine": "db_audit_dag", "execution_tier": "L2_CLOUD"})
        assert await dispatch_deterministic_routine(non_l0, qm) is None

        routine_task = _make_task("T-DET", metadata={"routine": "db_audit_dag"})
        await qm.add_task(routine_task)
        res = await dispatch_deterministic_routine(routine_task, qm)
        assert res is not None
        assert res["total_tasks"] == 1

        stored = await qm.get_task("T-DET")
        assert stored is not None
        assert stored.status == "completed"
        assert stored.metadata["execution_tier"] == "L0_DET"

        bus_task = _make_task("T-BUS", metadata={"routine": "bus_health"})
        await qm.add_task(bus_task)
        bus_res = await dispatch_deterministic_routine(bus_task, qm)
        assert bus_res is not None
        assert "unified_ok" in bus_res
    finally:
        await qm.close()


# ==========================================
# 2. WORKER LOOP
# ==========================================


def test_worker_loop_formatting_and_claim_owner(monkeypatch: pytest.MonkeyPatch) -> None:
    assert wl._format_uptime(3661) == "01:01:01"
    assert wl._format_display_id("NOTIFY-1").startswith("[bold orange3]")
    assert wl._format_display_id("AUTOFIX-1").startswith("[bold red]")
    assert wl._format_display_id("RESONANCE-1").startswith("[bold magenta]")
    assert wl._format_display_id("HANDOFF-1").startswith("[bold cyan]")
    assert wl._format_display_id("TASK-1") == "TASK-1"

    wl._ACTIVE_TASKS_META.clear()
    assert "IDLE" in wl._active_tasks_summary(100.0)
    wl._ACTIVE_TASKS_META["T-LONG-" + ("X" * 80)] = ("@implementor", 90.0)
    assert wl._active_tasks_summary(100.0).endswith("...[/]")
    wl._ACTIVE_TASKS_META.clear()

    panel = wl._build_boot_panel({"pending": 1, "running": 0, "completed": 2, "failed": 0})
    assert panel is not None

    assert wl._claim_owner_is_dead(None) is True
    assert wl._claim_owner_is_dead("other-host:9999") is False
    host = socket.gethostname()
    assert wl._claim_owner_is_dead(f"{host}:{os.getpid()}") is True
    assert wl._claim_owner_is_dead(f"{host}:99999999") is True


@pytest.mark.asyncio
async def test_worker_loop_recover_zombies_and_hibernation(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    qm, _ = await _seed_db(tmp_path)
    try:
        host = socket.gethostname()
        t1 = _make_task("T-ORPHAN-CLAIM")
        await qm.add_task(t1)
        await qm.claim_task("T-ORPHAN-CLAIM", f"{host}:99999999")

        await wl._recover_zombies(qm)
        recovered = await qm.get_task("T-ORPHAN-CLAIM")
        assert recovered is not None
        assert recovered.status == "pending"

        status_line = MagicMock()
        assert await wl._handle_hibernation(qm, status_line) is False

        future_iso = (datetime.now(UTC) + timedelta(minutes=10)).isoformat()
        await qm.set_system_state("hibernation_until", future_iso)
        monkeypatch.setattr(wl.asyncio, "sleep", AsyncMock())
        assert await wl._handle_hibernation(qm, status_line) is True

        past_iso = (datetime.now(UTC) - timedelta(minutes=10)).replace(tzinfo=None).isoformat()
        await qm.set_system_state("hibernation_until", past_iso)
        assert await wl._handle_hibernation(qm, status_line) is False
        assert await qm.get_system_state("hibernation_until") == ""

        await qm.set_system_state("hibernation_until", "not-a-date")
        assert await wl._handle_hibernation(qm, status_line) is False
        assert await qm.get_system_state("hibernation_until") == ""
    finally:
        await qm.close()


def test_worker_loop_update_terminal_status(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(wl, "_LAST_STATUS_UPDATE", 0.0)
    status_line = MagicMock()
    monkeypatch.setattr(wl, "_SET_CONSOLE_TITLE_W", MagicMock())
    wl._update_terminal_status({"pending": 1, "completed": 2, "failed": 0}, 1, status_line)
    status_line.update.assert_called_once()
    wl._update_terminal_status({"pending": 1, "completed": 2, "failed": 0}, 1, status_line)
    assert status_line.update.call_count == 1  # throttled within 1s


@pytest.mark.asyncio
async def test_worker_loop_error_wrapper_and_dispatch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    qm, _ = await _seed_db(tmp_path)
    monkeypatch.setattr(wl.asyncio, "sleep", AsyncMock())
    try:
        # 1. Exhaustion error
        t_ex = _make_task("T-EX")
        await qm.add_task(t_ex)
        monkeypatch.setattr(te.global_yield_manager, "apply_exhaustion_yield", lambda _t: 0.0)
        rel = MagicMock()
        await wl._process_task_error(RuntimeError("quota exhausted"), t_ex, qm, rel)
        rel.assert_called_once()

        # 2. Yieldable lock/depend error
        t_dep = _make_task("T-DEP")
        await qm.add_task(t_dep)
        monkeypatch.setattr(te.global_yield_manager, "apply_yield", AsyncMock(return_value=0.0))
        rel2 = MagicMock()
        await wl._process_task_error(RuntimeError("database lock wait"), t_dep, qm, rel2)
        rel2.assert_called_once()

        # 3. Catastrophic failure
        t_fail = _make_task("T-FAIL")
        await qm.add_task(t_fail)
        rel3 = MagicMock()
        await wl._process_task_error(ValueError("boom"), t_fail, qm, rel3)
        rel3.assert_called_once()
        stored_fail = await qm.get_task("T-FAIL")
        assert stored_fail is not None
        assert stored_fail.status == "failed"

        # 4. _task_wrapper L0_DET fast-path (no LLM workflow called)
        t_det = _make_task("T-WRAP-DET", metadata={"routine": "db_audit_dag"})
        await qm.add_task(t_det)
        sem = asyncio.Semaphore(0)
        wf_mock = AsyncMock()
        monkeypatch.setattr(wl, "execute_task_workflow", wf_mock)
        await wl._task_wrapper(t_det, qm, sem)
        wf_mock.assert_not_awaited()

        # 5. _task_wrapper normal path + error path
        t_norm = _make_task("T-WRAP-NORM")
        await qm.add_task(t_norm)
        await wl._task_wrapper(t_norm, qm, asyncio.Semaphore(0))
        wf_mock.assert_awaited_once()

        monkeypatch.setattr(wl, "execute_task_workflow", AsyncMock(side_effect=RuntimeError("boom")))
        await wl._task_wrapper(t_norm, qm, asyncio.Semaphore(0))

        # 6. _fail_upstream_dependents and _handle_deadlock
        t_up = _make_task("T-UP", metadata={"depends_on": ["T-FAIL"]})
        await qm.add_task(t_up)
        await wl._fail_upstream_dependents([t_up], {"T-FAIL": "failed"}, qm)
        stored_up = await qm.get_task("T-UP")
        assert stored_up is not None
        assert stored_up.status == "failed"

        await wl._handle_deadlock([_make_task("T-CYCLE")], qm)

        # 7. _dispatch_optimal_task empty & populated & _cleanup_worker
        for t in await qm.get_tasks():
            await qm.delete_task(t.id)
        s = asyncio.Semaphore(1)
        await s.acquire()
        await wl._dispatch_optimal_task(qm, s, set())

        t_ready = _make_task("T-READY")
        await qm.add_task(t_ready)
        monkeypatch.setattr(wl, "_task_wrapper", AsyncMock())
        await s.acquire()
        running: set[asyncio.Future[Any]] = set()
        await wl._dispatch_optimal_task(qm, s, running)
        if running:
            await asyncio.gather(*running, return_exceptions=True)

        await wl._cleanup_worker(qm, set())
    finally:
        await qm.close()


# ==========================================
# 3. TASK EXECUTOR & YIELD MANAGER
# ==========================================


@pytest.mark.asyncio
async def test_dynamic_yield_and_telemetry_helpers(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    qm, _ = await _seed_db(tmp_path)
    try:
        ym = te.DynamicYieldManager()
        # Orphan dependency aborts immediately
        t_orphan = _make_task("T-ORPH", metadata={"depends_on": ["NOPE"]})
        await qm.add_task(t_orphan)
        assert await ym.apply_yield(t_orphan, qm) == 0.0

        # Normal backoff + deadlock alert at max_yield_seconds on 3rd attempt
        ym.max_yield_seconds = 2.0
        t_dep = _make_task("T-BLOCKER", status="pending")
        await qm.add_task(t_dep)
        t_wait = _make_task("T-WAIT", metadata={"depends_on": ["T-BLOCKER"]})
        await qm.add_task(t_wait)
        assert await ym.apply_yield(t_wait, qm) == 2.0
        assert await ym.apply_yield(t_wait, qm) == 2.0
        assert await ym.apply_yield(t_wait, qm) == 2.0
        await ym.clear_yield("T-WAIT")
        assert ym.apply_exhaustion_yield(t_wait) == 60.0

        # _build_profile
        prof = te._build_profile(0.2, SimpleNamespace(get_predictive_profile=lambda: {"Desvio de Nash": 0.5}))
        assert prof["Desvio de Nash"] == 0.5
        prof_err = te._build_profile(
            0.2, SimpleNamespace(get_predictive_profile=MagicMock(side_effect=RuntimeError("x")))
        )
        assert "Aversao ao Risco" in prof_err

        # _process_telemetry_file
        tfile = tmp_path / "telemetry.jsonl"
        tfile.write_text('{"a": 1}\n{bad\n', encoding="utf-8")
        rows = await te._process_telemetry_file(tfile)
        assert rows == [{"a": 1}]

        # _generate_historian_reports_async
        await qm.add_task(_make_task("T-HIST-OK", status="completed"))
        await te._generate_historian_reports_async(qm)
    finally:
        await qm.close()


def test_task_executor_cli_handlers_and_resolve(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    assert te._resolve_tasks_db_path() is None
    assert te._extract_dependencies('{"depends_on": ["X"]}') == ["X"]

    # Create queue/tasks.db
    qdir = tmp_path / "queue"
    qdir.mkdir()
    db_file = qdir / "tasks.db"
    with sqlite3.connect(db_file) as conn:
        conn.execute(
            "CREATE TABLE tasks (id TEXT PRIMARY KEY, description TEXT, status TEXT, timestamp TEXT, agent TEXT, metadata TEXT)"
        )
        conn.execute(
            "INSERT INTO tasks VALUES ('T1', 'desc', 'completed', ?, '@chico', '{}')",
            (datetime.now(UTC).isoformat(),),
        )
        conn.commit()

    assert te._resolve_tasks_db_path() == Path("queue/tasks.db")

    for fn in (te._cli_daily_stats, te._cli_db_audit_dag, te._cli_db_purge_orphans, te._cli_db_vacuum):
        with pytest.raises(SystemExit) as exc:
            fn()
        assert exc.value.code == 0

    with pytest.raises(SystemExit) as exc_route:
        te._cli_route_task(["task_executor.py", "route-task", "@implementor corrigir bug"])
    assert exc_route.value.code == 0


# ==========================================
# 4. QUEUE MANAGER EXTRA COVERAGE
# ==========================================


@pytest.mark.asyncio
async def test_queue_manager_statuses_claims_cache_and_purge(tmp_path: Path) -> None:
    qm, _ = await _seed_db(tmp_path)
    try:
        t1 = _make_task("QM-1")
        t2 = _make_task("QM-2")
        await qm.add_task(t1)
        await qm.add_task(t2)

        statuses = await qm.get_task_statuses(["QM-1", "QM-MISSING"])
        assert statuses == {"QM-1": "pending", "QM-MISSING": None}
        assert await qm.get_task_statuses([]) == {}

        assert await qm.claim_task("QM-1", "worker-A") is True
        claims = await qm.get_running_claims()
        assert claims == [("QM-1", "worker-A")]

        assert await qm.release_tasks_claimed_by("worker-A") == 1
        assert await qm.claim_task("QM-2", "worker-B") is True
        assert await qm.release_running_tasks(["QM-2"]) == 1
        assert await qm.release_running_tasks([]) == 0

        await qm.update_task_metadata("QM-1", {"k": "v1"}, merge=True)
        await qm.update_task_metadata("QM-1", {"k2": "v2"}, merge=False)
        await qm.update_task_metadata("QM-NONEXISTENT", {"k": 1})
        got = await qm.get_task("QM-1")
        assert got is not None
        assert got.metadata == {"k2": "v2"}

        filtered = await qm.get_tasks(status="pending", since_hours=24, limit=10)
        assert len(filtered) == 2
        with pytest.raises(ValueError, match="limit"):
            await qm.get_tasks(limit=999)

        assert await qm.get_performance_history() == []

        await qm.update_llm_cache("gemini-test", "hello", "world")
        cached = await qm.get_first_cached_response(["other", "gemini-test"], "hello")
        assert cached == "world"

        await qm.record_key_usage_metric("k1", "gemini", "success", latency_ms=12)
        batch = await qm.get_keys_recent_stats_batch("gemini", ["k1", "k2"])
        assert "k1" in batch

        # Backup retention + obsolete file purge
        qm.base_path = tmp_path
        bdir = tmp_path / "backups"
        bdir.mkdir()
        stem = Path(str(qm.db_path)).stem
        for i in range(4):
            (bdir / f"{stem}_2026010{i}.db").write_text("x", encoding="utf-8")
        qm._enforce_backup_retention_policy(bdir, max_backups=2)
        assert len(list(bdir.glob(f"{stem}_*.db"))) == 2

        empty_dir = tmp_path / ".claude" / "logs" / "nested"
        empty_dir.mkdir(parents=True)
        (empty_dir / "empty.log").write_text("", encoding="utf-8")
        qm._purge_obsolete_files(datetime.now(UTC))
        assert not empty_dir.exists()
    finally:
        await qm.close()
