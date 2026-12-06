"""Rotinas deterministicas L0_DET para o daemon fino do Nexus (zero chamadas LLM)."""

from __future__ import annotations

from collections.abc import Callable
import contextlib
from datetime import UTC, datetime, timedelta
import json
from pathlib import Path
import socket
import sqlite3
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from core.schemas import Task
    from database.queue_manager import QueueManager


def extract_dependencies(meta_str: str | None) -> list[str]:
    """Extrai a lista `depends_on` do JSON de metadados da tarefa."""
    if not meta_str:
        return []
    try:
        meta = json.loads(meta_str)
    except json.JSONDecodeError:
        return []
    if not isinstance(meta, dict):
        return []
    deps = meta.get("depends_on")
    if isinstance(deps, list):
        return [str(d) for d in deps]
    return []


def run_db_audit_dag(db_path: Path) -> dict[str, Any]:
    """Audita dependencias orfas na tabela `tasks` sem encerrar o processo."""
    with contextlib.closing(sqlite3.connect(db_path, timeout=30.0)) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, status, metadata FROM tasks")
        rows = cursor.fetchall()

    task_ids = {str(r[0]) for r in rows}
    orphans: list[dict[str, str]] = []
    for t_id, status, meta_str in rows:
        for dep in extract_dependencies(meta_str):
            if dep not in task_ids:
                orphans.append({"task_id": str(t_id), "status": str(status), "missing_dep": dep})
    return {"total_tasks": len(rows), "orphans": orphans}


def run_db_purge_orphans(db_path: Path) -> dict[str, Any]:
    """Remove tarefas `failed` que dependem de IDs inexistentes."""
    with contextlib.closing(sqlite3.connect(db_path, timeout=30.0)) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, status, metadata FROM tasks")
        rows = cursor.fetchall()

        task_ids = {str(r[0]) for r in rows}
        purged_ids: list[str] = []
        for t_id, status, meta_str in rows:
            if status != "failed":
                continue
            for dep in extract_dependencies(meta_str):
                if dep not in task_ids:
                    purged_ids.append(str(t_id))
                    break

        if purged_ids:
            cursor.executemany("DELETE FROM tasks WHERE id = ?", [(tid,) for tid in purged_ids])
        conn.commit()
    return {"purged": len(purged_ids), "purged_ids": purged_ids}


def run_db_vacuum(db_path: Path) -> dict[str, Any]:
    """Executa PRAGMA optimize e VACUUM no SQLite de tarefas."""
    with contextlib.closing(sqlite3.connect(db_path, timeout=60.0)) as conn:
        conn.execute("PRAGMA optimize;")
        conn.execute("VACUUM;")
        conn.commit()
    return {"db_path": str(db_path), "status": "ok"}


def collect_daily_stats(db_path: Path, hours: int = 24) -> dict[str, Any]:
    """Coleta contagens por status e tarefas recentes na janela de `hours` horas."""
    cutoff_iso = (datetime.now(UTC) - timedelta(hours=hours)).isoformat()
    with contextlib.closing(sqlite3.connect(db_path, timeout=30.0)) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT status, COUNT(*) FROM tasks GROUP BY status")
        counts = {str(row[0]): int(row[1]) for row in cursor.fetchall()}

        cursor.execute(
            "SELECT id, agent, status, description, timestamp FROM tasks WHERE timestamp >= ? "
            "ORDER BY timestamp DESC LIMIT 100",
            (cutoff_iso,),
        )
        recent_tasks = [
            {
                "id": str(t_id),
                "agent": str(agent),
                "status": str(status),
                "description": str(desc)[:200],
                "timestamp": str(ts),
            }
            for t_id, agent, status, desc, ts in cursor.fetchall()
        ]
    return {"window_hours": hours, "counts": counts, "recent_tasks": recent_tasks}


def _probe_tcp(host: str, port: int, timeout_s: float) -> bool:
    try:
        with socket.create_connection((host, port), timeout=timeout_s):
            return True
    except OSError:
        return False


def probe_unified_bus(
    worker_port: int = 17042,
    mcp_gateway_port: int = 8933,
    host: str = "127.0.0.1",
    timeout_s: float = 0.35,
) -> dict[str, Any]:
    """Sonda TCP nao-bloqueante para o barramento unificado (:17042 e :8933)."""
    worker_alive = _probe_tcp(host, worker_port, timeout_s)
    gateway_alive = _probe_tcp(host, mcp_gateway_port, timeout_s)
    return {
        "worker_api": {"port": worker_port, "alive": worker_alive},
        "mcp_gateway": {"port": mcp_gateway_port, "alive": gateway_alive},
        "unified_ok": worker_alive and gateway_alive,
    }


DETERMINISTIC_ROUTINES: dict[str, Callable[..., dict[str, Any]]] = {
    "db_audit_dag": run_db_audit_dag,
    "db_purge_orphans": run_db_purge_orphans,
    "db_vacuum": run_db_vacuum,
    "daily_stats": collect_daily_stats,
    "bus_health": probe_unified_bus,
}


async def dispatch_deterministic_routine(task: Task, manager: QueueManager) -> dict[str, Any] | None:
    """Executa fast-path L0_DET para rotinas deterministicas registradas, sem LLM."""
    meta = task.metadata or {}
    routine_name = meta.get("routine")
    if not isinstance(routine_name, str) or routine_name not in DETERMINISTIC_ROUTINES:
        return None
    if meta.get("execution_tier", "L0_DET") != "L0_DET":
        return None

    fn = DETERMINISTIC_ROUTINES[routine_name]
    result = fn() if routine_name == "bus_health" else fn(Path(str(manager.db_path)))

    await manager.update_task_metadata(
        task.id,
        {
            "workflow_status": "completed",
            "execution_tier": "L0_DET",
            "routine_result": result,
        },
        merge=True,
    )
    await manager.update_task_status(task.id, "completed")
    return result
