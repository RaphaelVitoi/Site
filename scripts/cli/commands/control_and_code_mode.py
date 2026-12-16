"""Control Plane (NEXUS-OMNIKERNEL) and Code Mode CLI subcommands."""

from __future__ import annotations

import json
from typing import Any

import typer

control_plane_app = typer.Typer(
    name="control-plane",
    help="NEXUS-OMNIKERNEL v1.1-EVOLVED — Plano de Controle Deterministico Local",
    no_args_is_help=True,
)
code_mode_app = typer.Typer(
    name="code-mode",
    help="Code Mode Gateway & Sandbox Deterministica SOTA",
    no_args_is_help=True,
)


@control_plane_app.command("init")
def control_plane_init() -> None:
    """Inicializa banco SQLite WAL do control plane e semeia os 7 buckets ICM."""
    from control_plane.service import ControlPlaneService

    svc = ControlPlaneService()
    buckets = svc.store.list_bucket_ids()
    svc.close()
    print(json.dumps({"status": "OK", "db_path": str(svc.store.db_path), "buckets": buckets}, indent=2))


@control_plane_app.command("status")
def control_plane_status() -> None:
    """Exibe buckets ativos e KPIs Go/No-Go medidos do control plane."""
    from control_plane.service import ControlPlaneService

    svc = ControlPlaneService()
    payload = {
        "db_path": str(svc.store.db_path),
        "buckets": svc.store.list_bucket_ids(),
        "kpis": svc.store.compute_kpis(),
    }
    svc.close()
    print(json.dumps(payload, indent=2))


@control_plane_app.command("run-slow-loop")
def control_plane_run_slow_loop(
    bucket_id: str = typer.Option("engineering-and-quality", "--bucket", "-b"),
    top_k: int = typer.Option(5, "--top-k", "-k"),
    dry_run: bool = typer.Option(False, "--dry-run"),
    tier0_present: bool = typer.Option(False, "--tier0-present"),
) -> None:
    """Executa ciclo offline de recalibracao CRC, SPACE SVD e PER/GEPA."""
    from control_plane.service import ControlPlaneService

    svc = ControlPlaneService()
    res = svc.run_slow_loop_cycle(
        bucket_id=bucket_id,
        top_k_per=top_k,
        dry_run=dry_run,
        tier0_present=tier0_present,
    )
    svc.close()
    print(json.dumps(res, indent=2))


@control_plane_app.command("kpis")
def control_plane_kpis(bucket_id: str | None = typer.Option(None, "--bucket", "-b")) -> None:
    """Imprime KPIs Go/No-Go acumulados."""
    from control_plane.service import ControlPlaneService

    svc = ControlPlaneService()
    res = svc.store.compute_kpis(bucket_id=bucket_id)
    svc.close()
    print(json.dumps(res, indent=2))


@control_plane_app.command("benchmark-latency")
def control_plane_benchmark_latency(
    iterations: int = typer.Option(40, "--iterations", "-n"),
) -> None:
    """Executa benchmark local CPU-only do control plane em banco temporario em memoria."""
    from control_plane.config import ControlPlaneConfig
    from control_plane.service import ControlPlaneService

    svc = ControlPlaneService(config=ControlPlaneConfig(db_path=":memory:"))
    res = svc.benchmark_local_latency(iterations=iterations)
    svc.close()
    print(json.dumps(res, indent=2))


@control_plane_app.command("benchmark-ab")
def control_plane_benchmark_ab(
    live: bool = typer.Option(False, "--live/--mock", help="Executa com Gemini API real (--live) ou mocks (--mock)"),
    tasks: int = typer.Option(30, "--tasks", "-n", help="Quantidade de tarefas (max 30)"),
    write_report: bool = typer.Option(
        False, "--write-report", help="Grava reports/VALIDACAO-2026-11-27-omnikernel-v1-1-ab-benchmark.md"
    ),
) -> None:
    """Executa benchmark pareado A/B (Baseline vs NEXUS-OMNIKERNEL v1.1-EVOLVED)."""
    from control_plane.benchmark_ab import run_ab_benchmark

    res = run_ab_benchmark(live=live, task_limit=tasks, write_report=write_report)
    print(json.dumps(res, indent=2))


@code_mode_app.command("status")
def code_mode_status() -> None:
    """Exibe catalogo ativo, backend de sandbox, status do Gateway :8933 e telemetria."""
    import httpx

    from code_mode.mcp_tools import get_code_mode_service

    svc = get_code_mode_service()
    gateway_status: dict[str, Any] = {"reachable": False}
    try:
        with httpx.Client(timeout=2.0) as client:
            resp = client.get(f"{svc.config.gateway_base_url.rstrip('/')}/status")
            gateway_status = {"reachable": resp.status_code == 200, "status_code": resp.status_code}
    except Exception as exc:  # noqa: BLE001
        gateway_status = {"reachable": False, "error": str(exc)}

    summary_fn = svc.registry.get("telemetry_code_mode_summary")
    telemetry = summary_fn.handler(24.0) if summary_fn is not None else {}
    payload = {
        "catalog_tools": svc.registry.count(),
        "tool_names": svc.registry.list_names(),
        "defer_threshold": svc.config.prompt_caching_defer_threshold,
        "gateway": gateway_status,
        "telemetry_24h": telemetry,
    }
    print(json.dumps(payload, indent=2))


@code_mode_app.command("search")
def code_mode_search(
    query: str = typer.Argument(..., help="Termo ou servico para buscar no catalogo Code Mode"),
    service: str = typer.Option("", "--service", "-s", help="Filtro opcional por servico"),
    limit: int = typer.Option(15, "--limit", "-n"),
) -> None:
    """Busca ferramentas no catalogo Code Mode sem carregar schemas completos."""
    from code_mode.mcp_tools import get_code_mode_service

    svc = get_code_mode_service()
    res = svc.search_tools(query, service=service, limit=limit)
    print(json.dumps(res, indent=2))


@code_mode_app.command("benchmark")
def code_mode_benchmark(
    iterations: int = typer.Option(3, "--iterations", "-n", help="Repeticoes de execucao na sandbox"),
) -> None:
    """Executa benchmark deterministico 3-bracos (Convencional vs Tool Retrieval vs Code Mode)."""
    from code_mode.benchmark import run_code_mode_benchmark

    res = run_code_mode_benchmark(iterations=iterations)
    print(json.dumps(res, indent=2))
