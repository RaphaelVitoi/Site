# [VITOI-AUDIT] Level: PARTIAL | Trigger: Monitor_Luna_2026-12-14
"""Regressoes do Monitor Luna (2026-12-14).

Cobre:
- resolucao de `python`/`uv run` no executor nativo Windows (R1/R2);
- supressao da cascata AUTOFIX/RESONANCE em falha ambiental deterministica;
- grounding de schema no alerta do watchdog (R4).
"""

from __future__ import annotations

from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from agents import autonomy, execution
from core.schemas import Task
from database.queue_manager import QueueManager
from monitoring import watchdog


@pytest.mark.parametrize(
    "cmd",
    [
        "python -m pytest tests/ -q",
        "python3 -m pytest tests/ -q",
        'python.exe -c "print(1)"',
        '"python" -m pytest tests/ -q',
        '"C:\\Python312\\python.exe" -m pytest tests/ -q',
    ],
)
def test_windows_command_maps_python_to_sys_executable(cmd: str) -> None:
    resolvido = autonomy._resolve_windows_command(cmd)
    assert resolvido.startswith(f'& "{autonomy.sys.executable}"')
    assert resolvido.endswith(cmd.split(" -m ", 1)[1] if " -m " in cmd else cmd.split(" -c ", 1)[1])


def test_windows_command_injects_no_sync_in_uv_run() -> None:
    resolvido = autonomy._resolve_windows_command("uv run python -m pytest tests/ -q")
    assert resolvido == "uv run --no-sync python -m pytest tests/ -q"


def test_windows_command_preserves_existing_no_sync_and_unrelated_commands() -> None:
    assert autonomy._resolve_windows_command("uv run --no-sync python -m pytest") == (
        "uv run --no-sync python -m pytest"
    )
    assert autonomy._resolve_windows_command("echo python") == "echo python"
    assert autonomy._resolve_windows_command('echo "python -m pytest"') == 'echo "python -m pytest"'


def test_build_native_command_parts_windows_resolves_interpreter() -> None:
    with patch.object(autonomy.os, "name", "nt"):
        parts = autonomy._build_native_command_parts("python -m pytest tests/ -q")
    assert parts[:6] == [
        "powershell.exe",
        "-NoProfile",
        "-NonInteractive",
        "-ExecutionPolicy",
        "Bypass",
        "-Command",
    ]
    assert parts[6] == f'& "{autonomy.sys.executable}" -m pytest tests/ -q'


def test_resolve_posix_command_parts_injects_no_sync() -> None:
    parts = autonomy._resolve_posix_command_parts("uv run python -m pytest -q")
    assert parts[1:4] == ["run", "--no-sync", "python"]


@pytest.mark.parametrize(
    ("mensagem", "esperado"),
    [
        ("Detalhes: Codigo 1 - No module named pytest", True),
        ("unrecognized arguments: --cov-report=term-missing", True),
        ("error: failed to remove file ...nexus.exe`: Acesso negado.", True),
        ("Permission denied: 'C:\\x\\nexus.exe'", True),
        ("sqlite3.OperationalError: no such column: task_id", True),
        ("AssertionError: expected 1 == 2", False),
    ],
)
def test_deterministic_environment_failure_signatures(mensagem: str, esperado: bool) -> None:
    assert execution._is_deterministic_environment_failure(mensagem) is esperado


@pytest.mark.asyncio
@pytest.mark.unit
async def test_environment_failure_suppresses_autofix_cascade() -> None:
    mock_manager = MagicMock(spec=QueueManager)
    mock_manager.update_task_status = AsyncMock()
    mock_manager.update_task_metadata = AsyncMock()
    task = Task(id="T_ENV", description="desc", agent="@implementor", timestamp="2026-12-14", metadata={})
    err = RuntimeError("O comando nativo falhou: python -m pytest tests/\nDetalhes: Codigo 1 - No module named pytest")

    with (
        patch("agents.execution._registrar_desfecho_no_dream_rsi", new=AsyncMock()),
        patch("agents.execution.write_economic_log"),
        patch("agents.execution.send_toast"),
        patch("agents.execution._create_system_task", new=AsyncMock()) as mock_sys,
    ):
        await execution._handle_task_failure(err, task, mock_manager, 0.0, {}, "")

    mock_manager.update_task_status.assert_awaited_once_with("T_ENV", "failed")
    mock_sys.assert_not_awaited()


@pytest.mark.asyncio
@pytest.mark.unit
async def test_generic_failure_keeps_autofix_cascade() -> None:
    mock_manager = MagicMock(spec=QueueManager)
    mock_manager.update_task_status = AsyncMock()
    mock_manager.update_task_metadata = AsyncMock()
    task = Task(id="T_BUG", description="desc", agent="@implementor", timestamp="2026-12-14", metadata={})

    with (
        patch("agents.execution._registrar_desfecho_no_dream_rsi", new=AsyncMock()),
        patch("agents.execution.write_economic_log"),
        patch("agents.execution.send_toast"),
        patch("agents.execution._create_system_task", new=AsyncMock(return_value=True)) as mock_sys,
    ):
        await execution._handle_task_failure(
            ValueError("AssertionError: expected 1 == 2"), task, mock_manager, 0.0, {}, ""
        )

    assert mock_sys.await_count == 2


@pytest.mark.asyncio
@pytest.mark.unit
async def test_watchdog_alert_includes_tasks_schema() -> None:
    mock_manager = MagicMock()
    mock_manager.get_tasks = AsyncMock(return_value=[])
    mock_manager.get_task = AsyncMock(return_value=None)
    mock_manager.add_task = AsyncMock()

    await watchdog._process_watchdog_triggers(mock_manager, "Taxa de Falha Anormal (0.80 falhas/min)", 0, 4, 0.80)

    mock_manager.add_task.assert_awaited_once()
    alerta = mock_manager.add_task.call_args[0][0]
    assert "tasks(id, description, status, timestamp, agent" in alerta.description
    assert "claimed_by" in alerta.description
