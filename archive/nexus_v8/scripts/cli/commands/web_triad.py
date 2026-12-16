"""SOTA Triad Mesh (Exa + Stitch + Jules) and Web/CDP Browse CLI subcommands."""

from __future__ import annotations

import asyncio

from rich import box
from rich.console import Console
from rich.table import Table
import typer

console = Console()
STYLE_BOLD_YELLOW = "bold yellow"
STYLE_BOLD_GREEN = "bold green"

triad_app = typer.Typer(name="triad", help="Orquestracao SOTA Triad Mesh (Exa + Stitch + Jules)")
web_app = typer.Typer(name="web", help="Motor Universal SOTA de Auto-Browse, CDP e Pesquisa Web")


@triad_app.command("status")
def triad_status() -> None:
    """Inspeciona a conectividade, tokens e prontidao de Exa, Stitch e Google Jules."""
    from engine.sota_triad_mesh import SotaTriadOrchestrator

    orchestrator = SotaTriadOrchestrator()
    health = orchestrator.check_health_and_status()

    console.print("\n[bold cyan]=== [SOTA TRIAD MESH: STATUS & CONECTIVIDADE] ===[/]\n")
    tabela = Table(title="Componentes da Triade SOTA", box=box.ROUNDED)
    tabela.add_column("Pilar", style=STYLE_BOLD_YELLOW, justify="left")
    tabela.add_column("Especializacao", style="cyan", justify="left")
    tabela.add_column("Status Operacional", style=STYLE_BOLD_GREEN, justify="center")

    raw_comp = health.get("triad_components")
    comp: dict[str, str] = raw_comp if isinstance(raw_comp, dict) else {}
    tabela.add_row("EXA MCP", "Pesquisa Neural & Deep Web Retrieval", comp.get("exa", "OPERATIONAL"))
    tabela.add_row("STITCH MCP", "UI Generativa & Design System SOTA", comp.get("stitch", "OPERATIONAL"))
    tabela.add_row(
        "GOOGLE JULES",
        "Agente Coding Cloud Assincrono (VM)",
        comp.get("jules", "OPERATIONAL" if health.get("jules_cli_installed") else "STANDBY (CLI)"),
    )

    console.print(tabela)
    console.print(
        f"[dim]Design System: {'[green]OK[/]' if health.get('design_system_ready') else '[red]AUSENTE[/]'} | MCP Config: {'[green]OK[/]' if health.get('mcp_config_ready') else '[red]AUSENTE[/]'}[/]\n"
    )


@triad_app.command("plan")
def triad_plan(objective: str = typer.Argument(..., help="Objetivo funcional da missao")) -> None:
    """Gera um DAG coordenado de 4 fases para Exa, Stitch, Jules e Antigravity."""
    from engine.sota_triad_mesh import SotaTriadOrchestrator

    orchestrator = SotaTriadOrchestrator()
    plan = orchestrator.plan_triad_workflow(objective)

    console.print(f"\n[bold gold1]=== [PLANO INTEGRADO DA TRIADE SOTA] ===[/]\n[bold white]Objetivo:[/] {objective}\n")
    raw_phases = plan.get("dag_phases")
    phases = raw_phases if isinstance(raw_phases, list) else []
    for phase in phases:
        if isinstance(phase, dict):
            console.print(
                f"[bold cyan]Fase {phase.get('phase', '?')}:[/] [bold yellow]{phase.get('agent', '?')}[/] -> [white]{phase.get('action', '')}[/]"
            )
    console.print()


@triad_app.command("run")
def triad_run(objective: str = typer.Argument(..., help="Objetivo funcional a executar")) -> None:
    """Planeja a esteira da Triade e reporta o que foi executado. Sem recibo, nada foi."""
    from engine.sota_triad_mesh import SotaTriadOrchestrator

    orchestrator = SotaTriadOrchestrator()
    console.print(f"\n[bold green]>>> Iniciando esteira SOTA Triad Mesh para:[/] [white]{objective}[/]\n")
    report = orchestrator.execute_triad_dag(objective)

    for pilar, status in (("Exa", report.exa_status), ("Stitch", report.stitch_status), ("Jules", report.jules_status)):
        console.print(f"[cyan]{pilar}:[/] {status}")
    veredito = (
        "[bold green]VERIFICADO[/]" if report.verified else "[bold yellow]NAO VERIFICADO (sem recibos de execucao)[/]"
    )
    console.print(
        f"\n[bold gold1]Convergencia:[/] {report.convergence_rate * 100:.0f}% em {report.total_latency_seconds:.4f}s | Status: {veredito}\n"
    )


@web_app.command("status")
def web_status() -> None:
    """Inspeciona o estado do Google Chrome Dev CDP e do motor de busca."""
    from engine.sota_web_browse import CDPBrowserBridge

    bridge = CDPBrowserBridge()
    health = bridge.check_health()

    console.print("\n[bold cyan]=== [SOTA WEB & CDP BROWSER: STATUS] ===[/]\n")
    if health.get("online"):
        console.print(
            f"[bold green][+][/] [bold white]Google Chrome Dev (CDP):[/] [bold green]ONLINE[/] na porta [yellow]{health.get('port')}[/]"
        )
        console.print(f"    Engine: [dim]{health.get('engine')}[/] | Protocol: [dim]{health.get('protocol')}[/]\n")
    else:
        console.print(
            "[bold yellow][!][/] [bold white]Google Chrome Dev (CDP):[/] [yellow]STANDBY / OFFLINE[/] (Portas 9222/9223)\n"
        )


@web_app.command("query")
def web_query(
    prompt: str = typer.Argument(..., help="Query de busca ou URL"),
    tier: int = typer.Option(1, "--tier", "-t", help="Nivel hierarquico do agente (0 a 5)"),
    mode: str = typer.Option(
        "auto_detect", "--mode", "-m", help="Modo (auto_detect, cdp_browser, ai_search, clipboard_handoff)"
    ),
) -> None:
    """Executa consulta com grounding contextual e registro de auditoria."""
    from engine.sota_web_browse import AgentTier, SotaWebBrowseOrchestrator, WebBrowseMode, WebQueryRequest

    orchestrator = SotaWebBrowseOrchestrator()
    req = WebQueryRequest(
        query_or_url=prompt,
        mode=WebBrowseMode(mode),
        tier=AgentTier(tier),
        requester="nexus-cli",
    )
    res = asyncio.run(orchestrator.execute_query(req))

    console.print("\n[bold green]=== [SOTA WEB ENGINE: RESPOSTA] ===[/]")
    console.print(
        f"[bold cyan]Modo:[/] {res.mode_used.value} | [bold yellow]Latencia:[/] {res.latency_ms:.2f}ms | [dim]ID: {res.audit_id}[/]\n"
    )
    console.print(res.content)
    console.print()


@web_app.command("handoff")
def web_handoff(
    task: str = typer.Argument(..., help="Descricao da tarefa a ser preparada para Web LLM"),
    llm: str = typer.Option("claude", "--llm", "-l", help="LLM de destino (claude, gemini, deepseek)"),
    context: str = typer.Option("", "--context", "-c", help="Contexto adicional opcional"),
) -> None:
    """Prepara e copia payload estruturado SOTA para o Clipboard para Paid Web Tiers."""
    from engine.sota_web_browse import AgentTier, SotaWebBrowseOrchestrator, WebBrowseMode, WebQueryRequest

    orchestrator = SotaWebBrowseOrchestrator()
    req = WebQueryRequest(
        query_or_url=task,
        mode=WebBrowseMode.CLIPBOARD_HANDOFF,
        tier=AgentTier.TIER_0_SOVEREIGN,
        context=context or None,
        requester="nexus-handoff",
        target_llm=llm,
    )
    res = asyncio.run(orchestrator.execute_query(req))
    console.print(f"\n[bold green][+][/] [bold white]{res.content}[/]")
    console.print(f"[dim]Destino: {llm.upper()} | Protocolo Chico SOTA v8.0 GOLD ativo.[/]\n")


@web_app.command("audit")
def web_audit(limit: int = typer.Option(5, "--limit", "-n", help="Numero de registros a exibir")) -> None:
    """Exibe os ultimos registros de auditoria de navegacao e busca web."""
    from engine.sota_web_browse import SotaWebBrowseOrchestrator

    orchestrator = SotaWebBrowseOrchestrator()
    audits = orchestrator.get_recent_audits(limit)

    console.print(f"\n[bold cyan]=== [SOTA WEB AUDIT LOG] (Ultimos {len(audits)} registros) ===[/]\n")
    tabela = Table(title="Auditoria de Requisicoes Web", box=box.ROUNDED)
    tabela.add_column("Audit ID", style="dim", justify="left")
    tabela.add_column("Tier", style=STYLE_BOLD_YELLOW, justify="center")
    tabela.add_column("Modo", style="cyan", justify="left")
    tabela.add_column("Prompt / URL", style="white", justify="left")
    tabela.add_column("Status", style=STYLE_BOLD_GREEN, justify="center")
    tabela.add_column("Latencia", style="magenta", justify="right")

    for a in audits:
        tabela.add_row(
            str(a.get("audit_id", "-")),
            str(a.get("tier", "-")),
            str(a.get("mode_used", "-")),
            str(a.get("prompt", "-"))[:40],
            "OK" if a.get("success") else "ERRO",
            f"{a.get('latency_ms', 0):.1f}ms",
        )
    console.print(tabela)
    console.print()
