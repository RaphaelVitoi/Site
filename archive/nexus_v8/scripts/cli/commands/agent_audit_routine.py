"""Subcomandos agent, voice, audit, routine e aliases de nivel raiz para o Nexus CLI."""

from __future__ import annotations

import json
from pathlib import Path

from rich import box
from rich.table import Table
import typer

import scripts.cli.nexus as _nx

agent_app = typer.Typer(
    name="agent",
    help="Sincronizacao e Handoff Hibrido da Mente Coletiva",
    no_args_is_help=True,
)
voice_app = typer.Typer(name="voice", help="Sintese Neural de Voz e Audio SOTA", no_args_is_help=True)
audit_app = typer.Typer(name="audit", help="Auditorias SOTA v8.0 GOLD", no_args_is_help=True)
routine_app = typer.Typer(name="routine", help="Rotinas SOTA v8.0 GOLD", no_args_is_help=True)


def _coletar_fontes_handoff(claude_dir: Path, agent: str) -> tuple[list[str], list[str], int]:
    """Coleta fontes de governanca e memoria para o handoff."""
    governance_sources: dict[str, list[Path]] = {
        "MODUS OPERANDI v8.0 GOLD": [
            _nx.BASE_DIR.parent / "MODUS_OPERANDI.md",
            _nx.BASE_DIR / "MODUS_OPERANDI.md",
        ],
        "INSTRUCOES GLOBAIS": [
            claude_dir / "GOVERNANCA" / _nx.GLOBAL_INSTRUCTIONS_NAME,
            _nx.BASE_DIR / _nx.GLOBAL_INSTRUCTIONS_NAME,
            claude_dir / _nx.GLOBAL_INSTRUCTIONS_NAME,
        ],
        "COSMOVISAO": [
            claude_dir / "GOVERNANCA" / "COSMOVISAO.md",
            _nx.BASE_DIR.parent / "COSMOVISAO_MALHA_SOTA_v8_GOLD.md",
            claude_dir / "COSMOVISAO.md",
        ],
        "INVARIANTES ARQUITETURAIS": [
            claude_dir / "ARQUITETURA" / _nx.ARCHITECTURAL_INVARIANTS_NAME,
            claude_dir / _nx.ARCHITECTURAL_INVARIANTS_NAME,
            _nx.BASE_DIR / _nx.ARCHITECTURAL_INVARIANTS_NAME,
        ],
        "GOVERNANCA CANONICA (CLAUDE.md)": [
            _nx.BASE_DIR / "CLAUDE.md",
            _nx.BASE_DIR.parent / "CLAUDE.md",
        ],
        "MASTER PROTOCOL GEMINI SOTA (GEMINI.md)": [
            _nx.BASE_DIR / "GEMINI.md",
            _nx.BASE_DIR.parent / "GEMINI.md",
        ],
    }
    context: list[str] = []
    ausentes: list[str] = []
    total_fontes = len(governance_sources)

    for title, candidates in governance_sources.items():
        resolved_path = next((p for p in candidates if p.exists()), None)
        if resolved_path:
            context.append(
                f"\n=================================================================\n## {title}\n=================================================================\n{resolved_path.read_text(encoding='utf-8', errors='replace')}"
            )
        else:
            ausentes.append(f"{title} ({candidates[0]})")

    notepad_file = _nx.BASE_DIR / "memory" / "notepad_active.md"
    if notepad_file.exists() and notepad_file.stat().st_size > 0:
        context.append(
            f"\n=================================================================\n## WORKING SCRATCHPAD (NOTEPAD MEMORY)\n=================================================================\n{notepad_file.read_text(encoding='utf-8', errors='replace')}"
        )

    agent_profile_path = claude_dir / "AGENTS" / f"{agent}.md"
    if not agent_profile_path.exists():
        agent_profile_path = claude_dir / "agents" / f"{agent}.md"

    for label, path in [
        (f"PERFIL ATIVO: {agent}.md", agent_profile_path),
        (f"MEMORIA SIMBIOTICA: {agent}", claude_dir / "agent-memory" / agent / "MEMORY.md"),
    ]:
        if path.exists():
            context.append(
                f"\n=================================================================\n## {label}\n=================================================================\n{path.read_text(encoding='utf-8', errors='replace')}"
            )

    return context, ausentes, total_fontes


def _reportar_handoff(
    handoff_output_file: Path,
    ausentes: list[str],
    handoff_text: str,
    total_fontes: int = 6,
    descartes: dict[str, int] | None = None,
) -> bool:
    """Imprime resumo do handoff e copia para clipboard via Clippy com fallback multicamada."""
    total = total_fontes
    if descartes:
        amostra = ", ".join(
            f"U+{ord(c):04X} x{n}" for c, n in sorted(descartes.items(), key=lambda item: -item[1])[:10]
        )
        _nx.console.print(
            f"[bold yellow] Handoff com perda:[/] [yellow]{sum(descartes.values())} caractere(s) sem equivalente "
            f"ASCII descartado(s), {len(descartes)} distinto(s): {amostra}[/]"
        )
    if ausentes:
        _nx.console.print(
            f"[bold yellow] Handoff PARCIAL:[/] [white]{handoff_output_file.relative_to(_nx.BASE_DIR)}[/] "
            f"[yellow]({total - len(ausentes)} de {total} fontes de governanca; {len(ausentes)} ausente(s))[/]"
        )
        for a in ausentes:
            _nx.console.print(f"  [yellow]-> ausente:[/] {a}")
    else:
        _nx.console.print(
            f"[bold green] Handoff completo:[/] [white]{handoff_output_file.relative_to(_nx.BASE_DIR)}[/] "
            f"[green]({total} de {total} fontes de governanca)[/]"
        )

    try:
        from engine.clippy_clipboard import ClippyClipboard

        if ClippyClipboard.copy(handoff_text):
            _nx.console.print(
                "[bold green][+][/] [bold white]Clippy: Handoff copiado para a Area de Transferencia (Clipboard)![/]"
            )
            return True
        _nx.console.print("[dim] Clippy nao conseguiu acessar o Clipboard (texto preservado em arquivo).[/]")
        return False
    except Exception as e:
        _nx.console.print(f"[dim] Falha no modulo Clippy ({e}). Texto salvo em arquivo.[/]")
        return False


@agent_app.command("handoff")
def execute_handoff(
    web: bool = typer.Option(False, "--web", help="Copia contexto para Clipboard da Web (Claude/Gemini Pro)"),
    agent: str = typer.Option("chico", "--agent", help="Focar contexto num agente especifico"),
) -> bool:
    """Monta contexto hierarquico isolado e realiza o Handoff Cognitivo de Sessao via Clippy."""
    mode_desc = "Web Clipboard (Claude/Gemini Pro)" if web else "Padrao SOTA"
    _nx.console.print(f"\n[bold cyan]=== [PROTOCOLO DE HANDOFF COGNITIVO SOTA v8.0 GOLD ({mode_desc})] ===[/]\n")

    claude_dir = (
        _nx.BASE_DIR / _nx.DIR_CLAUDE_NAME
        if (_nx.BASE_DIR / _nx.DIR_CLAUDE_NAME).exists()
        else _nx.BASE_DIR / _nx.DIR_CEREBRO_NAME
    )
    context, ausentes, total_fontes = _coletar_fontes_handoff(claude_dir, agent)

    if not context:
        _nx.console.print("[bold red][FALHA] Nenhuma fonte de contexto encontrada. Handoff vazio NAO sera gravado.[/]")
        for a in ausentes:
            _nx.console.print(f"  [red]-> ausente:[/] {a}")
        raise typer.Exit(1)

    from utils.text import caracteres_sem_transliteracao, enforce_pure_ascii

    texto_cru = "\n".join(context)
    descartes = caracteres_sem_transliteracao(texto_cru)
    handoff_text = enforce_pure_ascii(texto_cru)
    handoff_output_file = claude_dir / "agent-memory" / agent / "HANDOFF_LATEST.md"
    handoff_output_file.parent.mkdir(parents=True, exist_ok=True)
    handoff_output_file.write_text(handoff_text, encoding="ascii")

    copiado = _reportar_handoff(
        handoff_output_file, ausentes, handoff_text, total_fontes=total_fontes, descartes=descartes
    )
    _nx.console.print("\n[bold cyan]======================== FIM DO HANDOFF ========================[/]\n")
    return copiado


@agent_app.command("clippy")
def execute_clippy_copy(
    agent: str = typer.Option("chico", "--agent", help="Agente do handoff"),
):
    """Copia o ultimo Handoff e Prompt de Continuacao diretamente para o Clipboard."""
    claude_dir = (
        _nx.BASE_DIR / _nx.DIR_CLAUDE_NAME
        if (_nx.BASE_DIR / _nx.DIR_CLAUDE_NAME).exists()
        else _nx.BASE_DIR / _nx.DIR_CEREBRO_NAME
    )
    handoff_file = claude_dir / "agent-memory" / agent / "HANDOFF_LATEST.md"

    if not handoff_file.exists() or handoff_file.stat().st_size == 0:
        _nx.console.print(
            f"[bold yellow][AVISO] Nenhum handoff existente em {handoff_file.name}. Gerando novo handoff...[/]"
        )
        copiado = execute_handoff(web=True, agent=agent)
        if not copiado:
            raise typer.Exit(1)
        return

    from utils.text import enforce_pure_ascii

    content = enforce_pure_ascii(handoff_file.read_text(encoding="utf-8", errors="ignore"))
    from engine.clippy_clipboard import ClippyClipboard

    if ClippyClipboard.copy(content):
        _nx.console.print(
            f"[bold green][+][/] [bold white]Clippy: Handoff de @{agent} copiado para a Area de Transferencia ({len(content)} caracteres)![/]"
        )
    else:
        _nx.console.print("[bold red][ERRO] Clippy nao conseguiu acessar o Clipboard.[/]")
        raise typer.Exit(1)


@agent_app.command("route")
def test_routing(
    description: str = typer.Argument(..., help="Testa o despacho semantico da malha."),
):
    """Avalia para qual agente uma dada instrucao seria roteada usando as heuristicas do config nativamente."""
    try:
        import task_executor

        agent, meta = task_executor.intelligent_route_task(description)
        print(json.dumps({"agent": agent, "metadata": meta}, indent=2))
    except Exception as e:
        _nx.logger.exception("Falha ao analisar rota")
        _nx.console.print(f"[bold red]Erro de roteamento: {e}[/]")
        raise typer.Exit(1) from e


@agent_app.command("calibration-forecast")
def agent_calibration_forecast(
    horizon: int = typer.Option(3, "--horizon", "-h", help="Horizonte de sessoes futuras a projetar"),
    conductor: str | None = typer.Option(None, "--conductor", "-c", help="Filtrar serie temporal por modelo condutor"),
    multimodel: bool = typer.Option(
        False, "--multimodel", "-m", help="Projecao escalonada multivariada por modelo condutor"
    ),
    mode: str = typer.Option("commercial", "--mode", help="Modo: commercial ou research"),
    model: str | None = typer.Option(None, "--model", "-M", help="Modelo TimesFM (2.0, 2.5, 3.0 ou chave completa)"),
    use_weights: bool = typer.Option(
        False, "--use-weights", "-w", help="Usar inferencia direta de pesos neurais pre-treinados locais"
    ),
    json_output: bool = typer.Option(False, "--json", help=_nx.HELP_JSON_OUTPUT),
) -> None:
    """Projecao estocastica de calibracao de agentes via Google Research TimesFM (2.0/2.5/3.0)."""
    from engine.timesfm_engine import (
        ExecutionMode,
        forecast_agent_calibration_trajectory,
        forecast_multimodel_calibration,
    )

    exec_mode = (
        ExecutionMode.RESEARCH_BENCHMARK
        if mode.lower() in ("research", "benchmark") or (model and ("3.0" in model or "330m" in model))
        else ExecutionMode.COMMERCIAL_PRODUCTION
    )
    if model is not None:
        target_model = model
    elif exec_mode == ExecutionMode.RESEARCH_BENCHMARK:
        target_model = _nx.TIMESFM_30_330M_KEY
    elif use_weights:
        target_model = _nx.TIMESFM_25_200M_KEY
    else:
        target_model = _nx.TIMESFM_20_500M_KEY

    ledger_path = _nx.BASE_DIR / "reports" / "agent-calibration" / "feedback-ledger.jsonl"
    if not ledger_path.exists():
        _nx.console.print(f"[bold red][ERRO] Ledger de feedback nao encontrado em {ledger_path}.[/]")
        raise typer.Exit(1)

    scores: list[float] = []
    series_by_model: dict[str, list[float]] = {}

    _nx._ler_series_calibracao(ledger_path, conductor, scores, series_by_model)

    if multimodel:
        results = forecast_multimodel_calibration(
            series_by_model,
            horizon_sessions=horizon,
            mode=exec_mode,
            preferred_model_key=target_model,
            use_pretrained_weights=use_weights,
        )
        if json_output:
            out_dict = {m: r.model_dump() for m, r in results.items()}
            print(json.dumps(out_dict, indent=2))
            return

        _nx._imprimir_calibracao_multimodelo(results, horizon)
        return

    if len(scores) < 4:
        _nx.console.print(
            f"[bold yellow][AVISO] Dados insuficientes para projecao TimesFM (minimo 4 amostras, encontradas {len(scores)}).[/]"
        )
        raise typer.Exit(0)

    res = forecast_agent_calibration_trajectory(
        scores,
        horizon_sessions=horizon,
        conductor_model=conductor,
        mode=exec_mode,
        preferred_model_key=target_model,
        use_pretrained_weights=use_weights,
    )
    if json_output:
        print(res.model_dump_json(indent=2))
        return

    _nx._imprimir_calibracao_unificada(res, horizon)


@voice_app.command("speak")
def voice_speak(
    text: str = typer.Argument(
        "Protocolo Chico SOTA v8.0 GOLD operando com sintese de voz padrao ouro em portugues do Brasil sob governanca de Raphael Vitoi.",
        help="Texto a sintetizar em voz alta.",
    ),
    voice: str = typer.Option(
        "pt-BR-FranciscaNeural",
        "--voice",
        "-v",
        help="Voz (pt-BR-FranciscaNeural, pt-BR-ThalitaNeural, Aoede, Kore, Puck)",
    ),
    output: str | None = typer.Option(None, "--output", "-o", help="Arquivo de saida (.mp3/.wav)"),
    no_play: bool = typer.Option(False, "--no-play", help="Desabilita reproducao imediata no speaker"),
):
    """Sintetiza voz neural em PT-BR (Feminina Padrao Ouro) ou Gemini Multimodal Audio."""
    from scripts.cli.nexus_voice import speak_text

    speak_text(text, voice=voice, output_file=output, play=not no_play)


@agent_app.command("dream-optimize")
def agent_dream_optimize(
    domain: str | None = typer.Option(None, "--domain", "-d", help="code_engineering ou pmev_math (padrao: todos)"),
    model: str = typer.Option(
        "2.5", "--model", "-m", help="Modelo TimesFM: 2.5 (producao Apache 2.0) ou 3.0 (pesquisa academica)"
    ),
    research: bool = typer.Option(False, "--research", "-r", help="Ativar modo de pesquisa academica nao-comercial"),
    use_weights: bool = typer.Option(
        True,
        "--weights/--no-weights",
        help="Carrega pesos neurais locais TimesFM em cache quando disponiveis (padrao: ativado)",
    ),
    json_output: bool = typer.Option(False, "--json", help=_nx.HELP_JSON_OUTPUT),
) -> None:
    """Fase de Sonho do Dream-RSI sobre o historico real, com a politica preditiva TimesFM."""
    from core.exploration_policy import AdaptiveDreamPolicy, ParallelRefinePolicy, TimesFMPredictivePolicy
    from engine.discovery_recorder import recorder_do_runtime
    from engine.dream_timesfm_forecaster import DreamTimesFMForecaster
    from engine.timesfm_engine import ExecutionMode

    simulator = recorder_do_runtime().simulator
    historico = simulator.load_trees(domain)
    if not historico:
        _nx.console.print(
            f"[bold yellow]Historico vazio em {simulator.db_path}[/] -- ele e alimentado pelo desfecho das tarefas "
            "e pelas simulacoes PMev. Nada a otimizar ainda."
        )
        raise typer.Exit(0)

    is_research = research or "3.0" in model or "330m" in model
    if is_research:
        forecaster = DreamTimesFMForecaster.for_research(preferred_model_key=model, auto_load_weights=use_weights)
    else:
        forecaster = DreamTimesFMForecaster(
            mode=ExecutionMode.COMMERCIAL_PRODUCTION,
            preferred_model_key=model,
            auto_load_weights=use_weights,
        )

    corrente = ParallelRefinePolicy()
    candidatas = [corrente, AdaptiveDreamPolicy(), TimesFMPredictivePolicy(forecaster=forecaster)]
    vencedora, avaliacoes = simulator.run_dream_optimization(candidatas, corrente, historico)

    if json_output:
        payload = {
            "arvores": len(historico),
            "vencedora": vencedora.name,
            "timesfm_weights_loaded": forecaster.engine.weights_loaded,
            "timesfm_model_used": forecaster.engine.procedencia,
            "avaliacoes": [
                {"politica": a.policy_name, "score": a.total_score, "podados": a.pruned_nodes_count} for a in avaliacoes
            ],
        }
        print(json.dumps(payload, indent=2))
        return

    table = Table(title=f"[bold #50fa7b]FASE DE SONHO DREAM-RSI -- {len(historico)} arvore(s)[/]", box=box.ROUNDED)
    table.add_column("Politica", style=_nx.STYLE_BOLD_CYAN)
    table.add_column("Score", justify="right")
    table.add_column("Nos avaliados", justify="right")
    table.add_column("Podados", justify="right")
    for a in avaliacoes:
        marca = " [bold green]<- vencedora[/]" if a.policy_name == vencedora.name else ""
        table.add_row(
            f"{a.policy_name}{marca}", f"{a.total_score:.4f}", str(a.nodes_evaluated), str(a.pruned_nodes_count)
        )
    _nx.console.print(table)


@audit_app.callback(invoke_without_command=True)
def run_or_list_audits(
    list_all: bool = typer.Option(False, "--list", "-l", help="Lista todas as auditorias"),
    audit_id: str = typer.Option("all", "--run", "-r", help="Executa auditoria especifica ou 'all'"),
):
    """Executa e valida as Auditorias do Sistema sob o SOTA Guard Tri-State."""
    manifest_path = _nx.BASE_DIR / "data" / "SYSTEM_OPERATIONS_MANIFEST.json"
    if not manifest_path.exists():
        _nx.console.print("[bold red][ERRO] SYSTEM_OPERATIONS_MANIFEST.json ausente.[/]")
        raise typer.Exit(1)

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    audits = manifest.get("audits", {})

    if list_all:
        _nx._render_operations_catalog(
            "CATALOGO DE AUDITORIAS SOTA v8.0 GOLD", "Auditorias do Ecossistema", "Audit ID", audits
        )
        return

    targets = _nx._resolver_targets_operacao(audits, audit_id)
    if targets is None:
        _nx.console.print(f"[bold red][ERRO] Auditoria '{audit_id}' desconhecida. Use 'nexus audit --list'.[/]")
        raise typer.Exit(1)

    _nx._executar_bloco_operacoes(
        "AUDITORIAS",
        "Auditoria",
        targets,
        "AUDITS",
        "Todas as auditorias selecionadas aprovadas com excelencia.",
    )


@routine_app.callback(invoke_without_command=True)
def run_or_list_routines(
    list_all: bool = typer.Option(False, "--list", "-l", help="Lista todas as rotinas"),
    routine_id: str = typer.Option("all", "--run", "-r", help="Executa rotina especifica ou 'all'"),
):
    """Executa e valida as Rotinas do Sistema sob o SOTA Guard Tri-State."""
    manifest_path = _nx.BASE_DIR / "data" / "SYSTEM_OPERATIONS_MANIFEST.json"
    if not manifest_path.exists():
        _nx.console.print("[bold red][ERRO] SYSTEM_OPERATIONS_MANIFEST.json ausente.[/]")
        raise typer.Exit(1)

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    routines = manifest.get("routines", {})

    if list_all:
        _nx._render_operations_catalog(
            "CATALOGO DE ROTINAS SOTA v8.0 GOLD", "Rotinas Operacionais", "Routine ID", routines
        )
        return

    targets = _nx._resolver_targets_operacao(routines, routine_id)
    if targets is None:
        _nx.console.print(f"[bold red][ERRO] Rotina '{routine_id}' desconhecida. Use 'nexus routine --list'.[/]")
        raise typer.Exit(1)

    _nx._executar_bloco_operacoes(
        "ROTINAS",
        "Rotina",
        targets,
        "ROUTINES",
        "Todas as rotinas selecionadas executadas com excelencia.",
    )


def record_index_command(
    rebuild: bool = typer.Option(False, "--rebuild", help="Regenera data/RECORD_INDEX.json"),
    suspeitos: bool = typer.Option(False, "--suspeitos", help="Lista registros SUSPEITO e OBSOLETO"),
):
    """Indice ancorado dos registros -- M.O. secao 13.C."""
    from scripts.ops.record_index import VIGENTE, construir, escrever

    indice = construir(_nx.BASE_DIR)

    if rebuild:
        destino = escrever(indice, _nx.BASE_DIR / "data" / "RECORD_INDEX.json")
        _nx.console.print(f"[green][INDICE][/] {destino.relative_to(_nx.BASE_DIR).as_posix()} regenerado.")

    t = indice["totais"]
    tabela = Table(title="Indice Ancorado de Registros (M.O. 13.C)", box=box.ROUNDED)
    tabela.add_column("Estado", style="bold")
    tabela.add_column("Registros", justify="right")
    tabela.add_row("[green]VIGENTE[/]", str(t["vigente"]))
    tabela.add_row("[yellow]SUSPEITO[/]", str(t["suspeito"]))
    tabela.add_row("[red]OBSOLETO[/]", str(t["obsoleto"]))
    tabela.add_row("[dim]sem frontmatter[/]", str(t["sem_frontmatter"]))
    _nx.console.print(tabela)
    _nx.console.print(
        f"[dim]{indice['arquivos_varridos']} arquivos varridos em docs/ e reports/, HEAD {indice['commit_do_head']}.[/]"
    )

    if suspeitos:
        problematicos = [r for r in indice["registros"] if r["estado"] != VIGENTE]
        if not problematicos:
            _nx.console.print("[green]Nenhum registro suspeito ou obsoleto.[/]")
            return
        for r in problematicos:
            cor = "red" if r["estado"] == "OBSOLETO" else "yellow"
            _nx.console.print(f"\n[bold {cor}][{r['estado']}][/] {r['arquivo']}")
            for motivo in r["motivos"]:
                _nx.console.print(f"    [dim]-[/] {motivo}")
    elif not rebuild:
        _nx.console.print("[dim]Use --rebuild para regenerar o arquivo, --suspeitos para detalhar.[/]")


def audit_task_pipeline():
    """Valida o ciclo de vida completo da fila de tarefas sob o SOTA Guard Tri-State."""
    _nx.console.print("\n[bold cyan]=== [AUDITORIA DA FILA DE TAREFAS & WATCHDOG MDA SOTA v8.0 GOLD] ===[/]\n")
    test_cmd = [
        _nx.sys.executable,
        "-m",
        "pytest",
        "tests/test_database_sota.py",
        "tests/test_monitoring_sota.py",
        "tests/test_stress_circuit_breaker.py",
        "-v",
    ]
    res = _nx.subprocess.run(test_cmd, cwd=str(_nx.BASE_DIR), check=False)
    if res.returncode != 0:
        raise typer.Exit(res.returncode)


def trigger_homeostasis():
    """Aciona o Motor de Autopoiese e Homeostase Sistemica (Zero Entropia & Autocura)."""
    from core.autopoiesis_engine import run_homeostasis

    run_homeostasis()


def register_agent_audit_routine(app: typer.Typer, ops_app: typer.Typer) -> None:
    """Registra aliases de raiz e subcomandos cruzados sem acoplamento circular."""
    app.command("handoff")(execute_handoff)
    app.command("clippy")(execute_clippy_copy)
    app.command("calib-forecast")(agent_calibration_forecast)
    app.command("audit")(run_or_list_audits)
    app.command("routine")(run_or_list_routines)
    app.command("index")(record_index_command)
    app.command("task-audit")(audit_task_pipeline)
    app.command("homeostasis")(trigger_homeostasis)
    app.command("autopoiesis")(trigger_homeostasis)
    ops_app.command("homeostasis")(trigger_homeostasis)
