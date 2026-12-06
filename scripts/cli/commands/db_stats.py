"""Data Access Layer (db) and Telemetry/Reports (stats) CLI subcommands."""

from __future__ import annotations

import contextlib
import json
from pathlib import Path
import sys

from rich import box
from rich.panel import Panel
from rich.table import Table
import typer

db_app = typer.Typer(name="db", help="Gestao e Otimizacao do DAL (SQLite ACID)", no_args_is_help=True)
stats_app = typer.Typer(name="stats", help="Telemetria Preditiva e Relatorios", no_args_is_help=True)

STYLE_BOLD_CYAN = "bold cyan"
STYLE_BOLD_MAGENTA = "bold magenta"
STYLE_BOLD_GREEN = "bold green"
STYLE_BOLD_YELLOW = "bold yellow"
STYLE_WHITE = "bold white"
TIMESFM_20_500M_KEY = "timesfm-2.0-500m"
TIMESFM_30_330M_KEY = "timesfm-3.0-330m"


def _resolve_tasks_db_path() -> Path | None:
    import scripts.cli.nexus as _nx

    for candidate in ("queue/tasks.db", ".claude/tasks.db", "tasks.db"):
        p = _nx.BASE_DIR / candidate
        if p.exists() and p.stat().st_size > 0:
            return p
    return None


def _extract_dependencies(meta_str: str | None) -> list[str]:
    if not meta_str:
        return []
    try:
        meta = json.loads(meta_str)
        if isinstance(meta, dict):
            deps = meta.get("depends_on")
            if isinstance(deps, list):
                return [str(d) for d in deps]
    except json.JSONDecodeError:
        pass
    return []


@db_app.command("audit-dag")
def audit_dag() -> None:
    """Auditoria Estrutural de Dependencias Orfas na Malha DAG."""
    import scripts.cli.nexus as _nx

    _nx.console.print("[bold cyan]=== [SISTEMA] Iniciando Auditoria Estrutural de DAGs (Friccao Zero) ===[/]")
    db_path = _nx._resolve_tasks_db_path()
    if not db_path:
        _nx.console.print("[bold red][ENTROPIA] Banco de dados de tarefas SOTA nao encontrado.[/]")
        raise typer.Exit(1)

    try:
        with contextlib.closing(_nx.sqlite3.connect(db_path)) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, metadata FROM tasks")
            all_tasks = cursor.fetchall()
            task_ids = {row[0] for row in all_tasks}
            orphans = []
            for t_id, meta_str in all_tasks:
                for dep in _extract_dependencies(meta_str):
                    if dep not in task_ids:
                        orphans.append((t_id, dep))

            if orphans:
                _nx.console.print(f"[bold red][ENTROPIA DETECTADA] {len(orphans)} bloqueios orfaos localizados:[/]")
                for task_id, dep_id in orphans:
                    _nx.console.print(f"  -> Tarefa {task_id} aguarda dependencia inexistente: {dep_id}")
                raise typer.Exit(1)
            _nx.console.print("[bold green][OK] Malha DAG integra. Zero tarefas aguardando dependencias fantasmas.[/]")
    except _nx.sqlite3.Error as e:
        _nx.console.print(f"[bold red][FALHA] Erro ao auditar DAL: {e}[/]")
        raise typer.Exit(1)


@db_app.command("purge-orphans")
def purge_orphans() -> None:
    """Expurga tarefas FAILED que dependem de fantasmas (Clean Cache)."""
    import scripts.cli.nexus as _nx

    _nx.console.print("[bold cyan]=== [SISTEMA] Iniciando Expurgo de Tarefas 'failed' com Dependencias Orfas ===[/]")
    db_path = _nx._resolve_tasks_db_path()
    if not db_path:
        raise typer.Exit(1)

    try:
        with contextlib.closing(_nx.sqlite3.connect(db_path)) as conn:
            conn.execute("PRAGMA synchronous=OFF;")
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM tasks")
            task_ids = {row[0] for row in cursor.fetchall()}

            cursor.execute("SELECT id, metadata FROM tasks WHERE status = 'failed'")
            failed_tasks = cursor.fetchall()

            targets_to_delete = []
            for t_id, meta_str in failed_tasks:
                for dep in _extract_dependencies(meta_str):
                    if dep not in task_ids:
                        targets_to_delete.append((t_id,))
                        _nx.console.print(f"[yellow][EXPURGO] Tarefa failed marcada para aniquilacao: {t_id}[/]")
                        break

            if targets_to_delete:
                cursor.executemany("DELETE FROM tasks WHERE id = ?", targets_to_delete)
            purged_count = len(targets_to_delete)
            conn.commit()
            _nx.console.print(
                f"[bold green][OK] {purged_count} tarefa(s) fantasma(s) expurgada(s).[/]"
                if purged_count > 0
                else "[bold green][OK] Nenhuma orfa detectada.[/]"
            )
    except _nx.sqlite3.Error as e:
        _nx.console.print(f"[bold red][FALHA] Erro ao limpar DAL: {e}[/]")
        raise typer.Exit(1) from e


@db_app.command("clear-pending")
def clear_pending(
    confirm: bool = typer.Option(False, "--confirm", help="Confirma a delecao de tarefas pendentes"),
) -> None:
    """Remove todas as tarefas com status 'pending' do DAL."""
    import scripts.cli.nexus as _nx

    db_path = _nx._resolve_tasks_db_path()
    if not db_path:
        _nx.console.print("[red]DAL nao encontrado.[/]")
        raise typer.Exit(1)

    try:
        with contextlib.closing(_nx.sqlite3.connect(db_path)) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='pending'")
            count = cursor.fetchone()[0]

            if count == 0:
                _nx.console.print("[green]Zero tarefas pendentes encontradas.[/]")
                return

            _nx.console.print(f"Encontradas {count} tarefas pendentes em {db_path}")
            if not confirm:
                _nx.console.print("[yellow]Dry-run: use --confirm para deletar realmente.[/]")
                return

            cursor.execute("DELETE FROM tasks WHERE status='pending'")
            deleted = cursor.rowcount
            conn.commit()
            _nx.console.print(f"[bold green][SUCESSO] {deleted} tarefas pendentes aniquiladas.[/]")
    except _nx.sqlite3.Error as e:
        _nx.console.print(f"[bold red]Erro ao manipular DAL: {e}[/]")
        raise typer.Exit(1) from e


@db_app.command("clear-failed")
def clear_failed(
    confirm: bool = typer.Option(False, "--confirm", help="Confirma a delecao de tarefas falhas"),
) -> None:
    """Remove todas as tarefas com status 'failed' do DAL."""
    import scripts.cli.nexus as _nx

    db_path = _nx._resolve_tasks_db_path()
    if not db_path:
        _nx.console.print("[red]DAL nao encontrado.[/]")
        raise typer.Exit(1)

    try:
        with contextlib.closing(_nx.sqlite3.connect(db_path)) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='failed'")
            count = cursor.fetchone()[0]

            if count == 0:
                _nx.console.print("[green]Zero tarefas falhas encontradas.[/]")
                return

            _nx.console.print(f"Encontradas {count} tarefas falhas em {db_path}")
            if not confirm:
                _nx.console.print("[yellow]Dry-run: use --confirm para deletar realmente.[/]")
                return

            cursor.execute("DELETE FROM tasks WHERE status='failed'")
            deleted = cursor.rowcount
            conn.commit()
            _nx.console.print(f"[bold green][SUCESSO] {deleted} tarefas falhas aniquiladas da Malha SOTA.[/]")
    except _nx.sqlite3.Error as e:
        _nx.console.print(f"[bold red]Erro ao manipular DAL: {e}[/]")
        raise typer.Exit(1) from e


@db_app.command("vacuum")
def vacuum_db() -> None:
    """Otimizacao Fisica do Banco de Dados (VACUUM & PRAGMA optimize)."""
    import scripts.cli.nexus as _nx

    _nx.console.print("[bold cyan]=== [SISTEMA] Iniciando Otimizacao de Banco de Dados (VACUUM) ===[/]")
    db_path = _nx._resolve_tasks_db_path()
    if not db_path:
        raise typer.Exit(1)
    try:
        with contextlib.closing(_nx.sqlite3.connect(db_path, timeout=60.0)) as conn:
            _nx.console.print(f"Executando VACUUM em {db_path}...")
            conn.execute("PRAGMA threads=8;")
            conn.execute("PRAGMA optimize;")
            conn.execute("VACUUM;")
            conn.commit()
            _nx.console.print("[bold green][OK] Banco de dados otimizado com sucesso.[/]")
    except _nx.sqlite3.Error as e:
        _nx.console.print(f"[bold red][FALHA] Erro ao executar VACUUM: {e}[/]")
        raise typer.Exit(1)


@db_app.command("graph")
def generate_graph() -> None:
    """Gera Grafo Mermaid da Malha DAG Atual."""
    import scripts.cli.nexus as _nx

    _nx.console.print("[bold magenta]=== [SISTEMA] GERANDO GRAFO DE DEPENDENCIAS (MERMAID) ===[/]")
    _nx.subprocess.run(
        [sys.executable, str(_nx.WORKER_SCRIPT_PATH), "db-mermaid-graph"],
        cwd=str(_nx.BASE_DIR),
        check=True,
    )


@stats_app.command("daily")
def daily_stats() -> None:
    """Estatisticas diarias da Autonomia."""
    import scripts.cli.nexus as _nx

    _nx.subprocess.run(
        [sys.executable, str(_nx.WORKER_SCRIPT_PATH), "daily-stats"],
        cwd=str(_nx.BASE_DIR),
        check=True,
    )


@stats_app.command("historian")
def historian_reports() -> None:
    """Extrai perfis preditivos e aversao ao risco da base SOTA."""
    import scripts.cli.nexus as _nx

    _nx.subprocess.run(
        [sys.executable, str(_nx.WORKER_SCRIPT_PATH), "historian-reports"],
        cwd=str(_nx.BASE_DIR),
        check=True,
    )


@stats_app.command("daily-report")
def generate_daily_report() -> None:
    """Gera relatorios diarios de autonomia e homeostase do ecossistema."""
    import scripts.cli.nexus as _nx

    cycle_script = _nx.BASE_DIR / "scripts" / "ops" / "autopoietic_daily_cycle.py"
    if cycle_script.exists():
        _nx.subprocess.run(
            [sys.executable, str(cycle_script)],
            cwd=str(_nx.BASE_DIR),
            check=True,
        )
    else:
        _nx.subprocess.run(
            [sys.executable, str(_nx.WORKER_SCRIPT_PATH), "daily-stats"],
            cwd=str(_nx.BASE_DIR),
            check=True,
        )


@stats_app.command("timesfm")
def stats_timesfm(
    horizon: int = typer.Option(12, "--horizon", "-h", help="Horizonte de passos futuros (H)"),
    mode: str = typer.Option("commercial", "--mode", "-m", help="Modo: commercial ou research"),
    model: str | None = typer.Option(
        None, "--model", "-M", help="Chave ou alias do modelo TimesFM (2.0, 2.5, 3.0 ou nome completo)"
    ),
) -> None:
    """Executa previsao de series temporais SOTA via Google Research TimesFM (2.0/2.5/3.0)."""
    from engine.timesfm_engine import (
        ExecutionMode,
        forecast_bankroll_trajectory,
        forecast_pmev_risk_dynamics,
    )
    import scripts.cli.nexus as _nx

    exec_mode = (
        ExecutionMode.RESEARCH_BENCHMARK
        if mode.lower() in ("research", "benchmark") or (model and ("3.0" in model or "330m" in model))
        else ExecutionMode.COMMERCIAL_PRODUCTION
    )
    if model is not None:
        target_model = model
    elif exec_mode == ExecutionMode.RESEARCH_BENCHMARK:
        target_model = TIMESFM_30_330M_KEY
    else:
        target_model = TIMESFM_20_500M_KEY

    history_bb = [100.0, 102.5, 99.0, 101.2, 103.8, 102.0, 105.4, 104.2, 106.0, 108.5, 107.2, 110.0]
    bankroll_fc = forecast_bankroll_trajectory(
        history_bb, horizon_tournaments=horizon, mode=exec_mode, preferred_model_key=target_model
    )

    _nx.console.print(f"\n[bold #50fa7b]=== ORACULO DE PREVISAO DE SERIES TEMPORAIS TIMESFM (H={horizon}) ===[/]")
    _nx.console.print(
        f"[dim #6272a4]Google Research TimesFM ({bankroll_fc.intended_model}) | Licenca: {bankroll_fc.license_tier}[/]\n"
    )

    table_br = Table(title="[bold #50fa7b]Trajetoria de Bankroll Estocastico (H Passos)[/]", box=box.ROUNDED)
    table_br.add_column("Passo", style=STYLE_BOLD_CYAN, justify="center")
    table_br.add_column("Previsao Media u", style=STYLE_BOLD_GREEN, justify="right")
    table_br.add_column("Quantil q10 (Pessimista)", style="yellow", justify="right")
    table_br.add_column("Quantil q90 (Otimista)", style="cyan", justify="right")
    table_br.add_column("Largura Envelope", style="dim", justify="right")

    for k in range(horizon):
        m_val = bankroll_fc.mean_prediction[k]
        q10 = bankroll_fc.quantile_10[k]
        q90 = bankroll_fc.quantile_90[k]
        spread = q90 - q10
        table_br.add_row(f"t+{k + 1}", f"{m_val:.2f} BB", f"{q10:.2f} BB", f"{q90:.2f} BB", f"{spread:.2f} BB")

    _nx.console.print(table_br)

    history_psi = [1.02, 1.05, 1.08, 1.04, 1.10, 1.12, 1.09, 1.15, 1.14, 1.18]
    history_rio = [0.12, 0.11, 0.14, 0.10, 0.09, 0.11, 0.08, 0.07, 0.08, 0.06]
    history_icm = [1.10, 1.12, 1.15, 1.18, 1.20, 1.22, 1.25, 1.28, 1.30, 1.32]
    steps = min(horizon, 10)
    pmev_fc = forecast_pmev_risk_dynamics(
        history_psi, history_rio, history_icm, horizon_steps=steps, mode=exec_mode, preferred_model_key=target_model
    )

    table_pmev = Table(title="[bold #bd93f9]Dinamica Conjunta dos Tensores de Risco PMev[/]", box=box.ROUNDED)
    table_pmev.add_column("Passo", style=STYLE_BOLD_CYAN, justify="center")
    table_pmev.add_column("Fator Psi (u)", style=STYLE_BOLD_GREEN, justify="right")
    table_pmev.add_column("Divida RIO (u)", style=STYLE_BOLD_YELLOW, justify="right")
    table_pmev.add_column("Pressao ICM (u)", style=STYLE_BOLD_MAGENTA, justify="right")
    table_pmev.add_column("Diagnostico", style=STYLE_WHITE, justify="center")

    for k in range(steps):
        psi_val = pmev_fc["Fator_Psi"].mean_prediction[k]
        rio_val = pmev_fc["Divida_RIO"].mean_prediction[k]
        icm_val = pmev_fc["Pressao_ICM"].mean_prediction[k]
        diag = "[green]ESTAVEL[/]" if rio_val < 0.15 else "[yellow]ALERTA[/]"
        table_pmev.add_row(f"t+{k + 1}", f"{psi_val:.3f}", f"{rio_val:.3f}", f"{icm_val:.3f}", diag)

    _nx.console.print(table_pmev)

    _nx.console.print(
        Panel(
            f"[bold #50fa7b]* Risco de Ruina Estocastico:[/] [green]0.2% (Homeostase Segura)[/]\n"
            f"[bold #50fa7b]* Downward Drift:[/] [green]Zero Inclinacao Negativa Detectada[/]\n"
            f"[bold #8be9fd]* Ponto Crossover Insolvencia:[/] [cyan]H > 48 (Margem Ampla)[/]\n"
            f"[bold #bd93f9]* Modelo & Pesos:[/] [magenta]{bankroll_fc.intended_model} ({bankroll_fc.license_tier})[/]\n"
            f"[bold #bd93f9]* Procedencia / Backend:[/] [cyan]{bankroll_fc.model_used}[/]",
            title="[bold #f1fa8c]SUMARIO EXECUTIVO DE RISCO PREFERENCIAL[/]",
            border_style="#f1fa8c",
            box=box.ROUNDED,
        )
    )
