"""Google Antigravity SDK & CLI Mesh subcommands."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path

from rich import box
from rich.console import Console
from rich.markup import escape
from rich.table import Table
import typer

console = Console()
STYLE_WHITE = "bold white"
STYLE_BOLD_GREEN = "bold green"
HELP_JSON_OUTPUT = "Emitir payload JSON puro"

antigravity_app = typer.Typer(
    name="antigravity",
    help="Google Antigravity SDK & CLI Mesh (Harness, Streaming, Skills & MCP)",
    no_args_is_help=True,
)


@antigravity_app.command("status")
def antigravity_status(
    as_json: bool = typer.Option(False, "--json", "-j", help=HELP_JSON_OUTPUT),
) -> None:
    """Diagnostico completo do Google Antigravity SDK, localharness.exe, CLI agy e MCP."""
    from llm import AntigravityAgentBridge

    report = AntigravityAgentBridge.audit_ecosystem()
    if as_json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return

    console.print("\n[bold cyan]=== [GOOGLE ANTIGRAVITY SDK & ECOSYSTEM: SOTA STATUS] ===[/]\n")

    table_sdk = Table(title="Google Antigravity SDK & Runtime", box=box.ROUNDED)
    table_sdk.add_column("Componente", style=STYLE_WHITE)
    table_sdk.add_column("Status / Versao", style=STYLE_BOLD_GREEN)
    table_sdk.add_column("Detalhe", style="dim")

    status_ausente = "[bold red]AUSENTE[/]"
    status_presente = "[bold green]PRESENTE[/]"

    sdk_info = report["sdk"]
    table_sdk.add_row(
        "Pacote PyPI",
        escape(str(sdk_info["package"])),
        escape(f"v{sdk_info['version']}"),
    )
    bin_status = status_presente if sdk_info["localharness_exists"] else status_ausente
    bin_size = f"{sdk_info['localharness_size_bytes'] / (1024 * 1024):.1f} MB"
    table_sdk.add_row("Runtime localharness.exe", bin_status, escape(bin_size))

    cli_info = report["cli"]
    cli_version_escaped = escape(str(cli_info["version"]))
    cli_status = f"[bold green]{cli_version_escaped}[/]" if cli_info["binary"] else status_ausente
    table_sdk.add_row("Antigravity CLI (agy)", cli_status, escape(str(cli_info["binary"])))

    local_info = report.get("local_models", {})
    ollama_st = "[bold green]ONLINE (:11434)[/]" if local_info.get("ollama_online") else status_ausente
    table_sdk.add_row(
        "Daemon Ollama",
        ollama_st,
        escape(
            f"{local_info.get('installed_count', 0)} instalados, {local_info.get('active_in_memory_count', 0)} ativos"
        ),
    )

    console.print(table_sdk)

    table_auth = Table(title="Credenciais HKCU/HKLM & Ambiente", box=box.ROUNDED)
    table_auth.add_column("Chave", style=STYLE_WHITE)
    table_auth.add_column("Status", style=STYLE_BOLD_GREEN)
    for k, v in report["auth"].items():
        st = "[bold green]RESOLVIDA[/]" if v else status_ausente
        table_auth.add_row(escape(k), st)
    console.print(table_auth)

    skills_cnt = report["skills"]["discovered_directories_count"]
    total_skills = report["skills"].get("total_skills_count", 0)
    mcp_cnt = report["mcp"]["bridged_servers_count"]
    console.print(
        f"\n[bold gold1]Skills Descobertas:[/] [bold green]{skills_cnt} diretorios ({total_skills} skills)[/] | "
        f"[bold gold1]MCP Servers Integrados:[/] [bold green]{mcp_cnt} servidores[/] "
        f"(Gateway: [cyan]{report['mcp']['shared_gateway']}[/])\n"
    )


@antigravity_app.command("skills")
def antigravity_skills() -> None:
    """Lista todos os diretorios e modulos de skills descobertos pelo Antigravity SDK."""
    from llm import discover_skill_directories

    dirs = discover_skill_directories()
    console.print(f"\n[bold cyan]=== [ANTIGRAVITY SDK: SKILLS DESCOBERTAS ({len(dirs)})] ===[/]\n")

    table = Table(box=box.ROUNDED)
    table.add_column("#", style="dim", justify="right")
    table.add_column("Diretorio Parent", style=STYLE_WHITE)
    table.add_column("Skills Detectadas", style=STYLE_BOLD_GREEN)

    for idx, d_path in enumerate(dirs, 1):
        p = Path(d_path)
        skill_names = sorted(c.name for c in p.iterdir() if c.is_dir() and (c / "SKILL.md").is_file())
        table.add_row(
            str(idx),
            escape(str(p)),
            escape(", ".join(skill_names)),
        )

    console.print(table)
    console.print()


@antigravity_app.command("local-models")
def antigravity_local_models(
    as_json: bool = typer.Option(False, "--json", "-j", help=HELP_JSON_OUTPUT),
) -> None:
    """Audita os modelos locais otimizados no daemon Ollama (:11434)."""
    from llm import LOCAL_OPTIMIZED_MODELS, fetch_ollama_runtime_status

    status = fetch_ollama_runtime_status()
    if as_json:
        print(json.dumps(status, indent=2, ensure_ascii=False))
        return

    console.print("\n[bold cyan]=== [ANTIGRAVITY: MODELOS LOCAIS OTIMIZADOS (OLLAMA)] ===[/]\n")

    st_str = "[bold green]ONLINE[/]" if status["online"] else "[bold red]OFFLINE[/]"
    console.print(f"Daemon Ollama: {st_str} ({status['base_url']})\n")

    table = Table(title="Catalogo SOTA Otimizado", box=box.ROUNDED)
    table.add_column("Alias", style=STYLE_WHITE)
    table.add_column("Tag Ollama", style="cyan")
    table.add_column("Instalado", style=STYLE_BOLD_GREEN)
    table.add_column("Em Memoria (RAM/VRAM)", style="gold1")

    installed_tags = {str(m.get("name", "")) for m in status.get("installed_models", [])}
    active_map = {str(m.get("name", "")): m for m in status.get("active_in_memory", [])}

    for alias, tag in LOCAL_OPTIMIZED_MODELS.items():
        is_inst = "[bold green]SIM[/]" if tag in installed_tags else "[bold red]NAO[/]"
        if tag in active_map:
            act_info = active_map[tag]
            mb = act_info.get("size_mb", 0)
            vram_mb = act_info.get("size_vram_mb", 0)
            in_mem = f"[bold green]ATIVO ({mb:.0f}MB / VRAM {vram_mb:.0f}MB)[/]"
        else:
            in_mem = "[dim]INATIVO[/]"
        table.add_row(escape(alias), escape(tag), is_inst, in_mem)

    console.print(table)
    console.print()


@antigravity_app.command("warmup")
def antigravity_warmup(
    model: str = typer.Argument("qwen-code-surgical", help="Alias ou tag do modelo local para aquecer"),
    keep_alive: str = typer.Option("1h", "--keep-alive", "-k", help="Duracao do keep_alive (ex: 1h, 24h)"),
    timeout: float = typer.Option(60.0, "--timeout", "-t", help="Timeout maximo em segundos"),
) -> None:
    """Pre-carrega modelo local na memoria RAM/VRAM com keep_alive para resposta sub-segundo."""
    from llm import warmup_local_model

    console.print(f"\n[bold cyan]Aquecendo modelo local [gold1]{model}[/] no daemon Ollama...[/]")
    res = warmup_local_model(model=model, keep_alive=keep_alive, timeout_seconds=timeout)
    if res.get("success"):
        console.print(
            f"[bold green]OK![/] Modelo [cyan]{res['model']}[/] carregado em {res['elapsed_seconds']}s (keep_alive: {res['keep_alive']})\n"
        )
    else:
        console.print(f"[bold red]FALHA:[/] {res.get('error')} ({res.get('elapsed_seconds')}s)\n")
        raise typer.Exit(code=1)


@antigravity_app.command("run")
def antigravity_run(
    prompt: str = typer.Argument(..., help="Prompt para execucao no Antigravity Agent"),
    model: str = typer.Option("gemini-3.8-flash", "--model", "-m", help="Modelo Gemini ou endpoint local"),
    local: str | None = typer.Option(
        None, "--local", "-l", help="Alias ou tag de modelo local Ollama (ex: qwen-code-surgical, qwen-pmev-math)"
    ),
    stream: bool = typer.Option(True, "--stream/--no-stream", help="Stream em tempo real dos tokens"),
    allow_cmd: bool = typer.Option(False, "--allow-cmd", help="Permitir execucao de run_command sem confirmacao"),
) -> None:
    """Executa um prompt completo via Google Antigravity SDK com streaming em tempo real."""
    from llm import default_bridge

    target_model = local or model
    console.print(f"\n[bold cyan]=== [ANTIGRAVITY SDK RUNNER: {target_model}] ===[/]\n")
    if local:
        cfg = default_bridge.build_local_ollama_config(model=local, allow_run_command=allow_cmd)
    else:
        cfg = default_bridge.build_hosted_config(model=model, allow_run_command=allow_cmd)

    if stream:

        async def _stream() -> None:
            async for token in default_bridge.stream_prompt(prompt, config=cfg):
                console.print(token, end="", markup=False, highlight=False)
            console.print("\n")

        asyncio.run(_stream())
    else:

        async def _run() -> None:
            res = await default_bridge.run_prompt(prompt, config=cfg)
            console.print(res.text, markup=False, highlight=False)
            console.print()

        asyncio.run(_run())
