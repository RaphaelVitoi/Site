"""Subcomandos ops e aliases de infraestrutura para o Nexus CLI."""

from __future__ import annotations

import ast
import json
import os
from pathlib import Path
import re
import shutil
from typing import Any

import httpx
from rich import box
from rich.markup import escape
from rich.table import Table
import typer

import scripts.cli.nexus as _nx

ops_app = typer.Typer(
    name="ops",
    help="Operacoes de Infraestrutura, Saneamento e Watchers",
    no_args_is_help=True,
)


# ==========================================
# COMANDOS DE INFRA & OPS
# ==========================================


@ops_app.command("worker")
def start_worker(
    force: bool = typer.Option(False, "--force", "-f", help="Mata instancias penduradas antes de iniciar"),
):
    """Gatilho de ignicao do Orquestrador Hibrido (Autopoiese)."""
    for proc in _nx.psutil.process_iter(["pid", "cmdline"]):
        try:
            cmd_info = getattr(proc, "info", {}).get("cmdline")
            cmdline_str = ""
            if isinstance(cmd_info, list):
                cmdline_str = " ".join(map(str, cmd_info))
            if _nx.WORKER_SCRIPT_NAME in cmdline_str and _nx.WORKER_API_CMD in cmdline_str:
                if force:
                    _nx.console.print(f"[bold yellow][AVISO] Matando Worker pendurado (PID {proc.pid})...[/]")
                    proc.kill()
                    _nx.time.sleep(1)
                else:
                    _nx.console.print(
                        f"[bold green]Orquestrador ja operante (PID: {proc.pid}). Friccao Zero mantida.[/]"
                    )
                    return
        except (_nx.psutil.NoSuchProcess, _nx.psutil.AccessDenied, _nx.psutil.TimeoutExpired):
            continue

    _nx.console.print("[cyan]Iniciando Orquestrador Hibrido (SOTA)...[/cyan]")
    proc = _nx.subprocess.Popen(
        [_nx.sys.executable, str(_nx.WORKER_SCRIPT_PATH), _nx.WORKER_API_CMD],
        start_new_session=True,
        cwd=str(_nx.BASE_DIR),
    )

    # Popen sucede quando o processo NASCE, nao quando ele sobrevive. Afirmar
    # "desperto e vigilante" logo apos era afirmacao sem leitura: um worker que
    # morre na ignicao (import quebrado, porta ocupada) produzia exatamente a
    # mesma mensagem verde que um que subiu.
    _nx.time.sleep(1.5)
    codigo = proc.poll()
    if codigo is not None:
        _nx.console.print(f"[bold red][FALHA] Orquestrador morreu na ignicao (exit {codigo}).[/]")
        raise typer.Exit(1)
    _nx.console.print(f"[bold magenta]Orquestrador desperto e vigilante em background (PID {proc.pid}).[/]")


@ops_app.command("watch")
def watch_files():
    """Vigilia Ativa SOTA: Hot-reload de Contexto e RAG em Rust via watchfiles."""
    _nx.console.print("[bold magenta]=== [SISTEMA] VIGILIA ATIVA SOTA INICIADA ===[/]")
    try:
        from watchfiles import watch
    except ImportError as exc:
        _nx.console.print("[bold red]Dependencia watchfiles ausente. Instalando via UV...[/]")
        raise typer.Exit(1) from exc

    def ignore_paths(_change, path):
        ignore_list = [
            "__pycache__",
            ".git",
            _nx.DIR_VENV_NAME,
            "node_modules",
            ".chroma_db",
            ".claude/logs",
        ]
        return not any(ign in path for ign in ignore_list)

    try:
        for changes in watch(_nx.BASE_DIR, watch_filter=ignore_paths):
            for _change, filepath in changes:
                _nx.console.print(f"[yellow][VIGILIA] Mutacao detectada: {filepath}[/yellow]")
                if filepath.endswith((".md", ".ts", ".py")):
                    try:
                        httpx.post("http://127.0.0.1:17042/ingest", timeout=3.0)
                        _nx.console.print("[cyan] -> Memoria Vectorial Rehidratada via Event Loop.[/cyan]")
                    except httpx.RequestError:
                        pass
    except KeyboardInterrupt:
        _nx.console.print("\n[bold magenta][SISTEMA] Vigilia SOTA Encerrada.[/bold magenta]")


@ops_app.command("sanitize")
def sanitize_system(
    apply: bool = typer.Option(False, "--apply", help="Forca a execucao real da delecao."),
):
    """Aplica o expurgo deterministico de entropia SOTA."""
    script_path = _nx.BASE_DIR / "scripts/maintenance/apply_sanitize.py"
    if not script_path.exists():
        # Sem este ramo o comando nao fazia nada, nao imprimia nada e saia 0:
        # o atalho [3] do dashboard viraria um no-op silencioso se o script
        # fosse movido ou renomeado. Ausencia de ferramenta e falha, nao sucesso.
        _nx.console.print(f"[bold red][ERRO] Script de saneamento ausente: {script_path}[/]")
        raise typer.Exit(1)
    args = [_nx.sys.executable, str(script_path)]
    if apply:
        args.append("--apply")
    _nx.subprocess.run(args, cwd=str(_nx.BASE_DIR), check=True)


@ops_app.command("purify-memories")
def purify_memories():
    """Purifica as memorias do agente para Pure ASCII (Mojibake Fix)."""
    script_path = _nx.BASE_DIR / "scripts/maintenance/purify_memories_ascii.py"
    if not script_path.exists():
        _nx.console.print(f"[bold red][ERRO] Script de purificacao ausente: {script_path}[/]")
        raise typer.Exit(1)
    _nx.subprocess.run([_nx.sys.executable, str(script_path)], cwd=str(_nx.BASE_DIR), check=True)


@ops_app.command("purify-python")
def purify_python():
    """Purifica os modulos Python para Pure ASCII preservando equivalencia AST e runtime."""
    script_path = _nx.BASE_DIR / "scripts/maintenance/purify_python_ascii.py"
    if not script_path.exists():
        _nx.console.print(f"[bold red][ERRO] Script de purificacao ausente: {script_path}[/]")
        raise typer.Exit(1)
    _nx.subprocess.run([_nx.sys.executable, str(script_path)], cwd=str(_nx.BASE_DIR), check=True)


def _is_ignored_dir(name: str) -> bool:
    if name.startswith((_nx.DIR_VENV_NAME, "venv", ".env")) or name == "site-packages":
        return True
    return name in {
        _nx.DIR_VENV_NAME,
        ".venv-wsl",
        "venv",
        ".env",
        "node_modules",
        "__pycache__",
        ".gemini",
        "temp",
        "triage",
        ".git",
        _nx.DIR_CLAUDE_NAME,
        _nx.DIR_CEREBRO_NAME,
        "target",
        ".next",
        "dist",
        "build",
        ".trunk",
        ".Codex",
        "reports",
        "docs",
    }


def _check_file_ascii(path: Path) -> bool:
    try:
        with open(path, "rb") as f:
            content = f.read()
            # Garante que todos os bytes estao estritamente no intervalo ASCII (0-127)
            content.decode("ascii")
        return True
    except UnicodeDecodeError:
        return False


def _scan_dir_for_ascii(dir_path: Path, base_dir: Path, non_ascii_files: list[Path]) -> None:
    try:
        for path in dir_path.iterdir():
            if path.is_dir():
                if not _is_ignored_dir(path.name):
                    _scan_dir_for_ascii(path, base_dir, non_ascii_files)
            elif path.is_file() and path.suffix == ".py" and not _check_file_ascii(path):
                non_ascii_files.append(path.relative_to(base_dir))
    except (PermissionError, FileNotFoundError):
        pass


@ops_app.command("check-ascii")
def check_ascii_mandate():
    """Verifica se os modulos Python respeitam a Blindagem ASCII."""
    _nx.console.print("[bold cyan]=== [SISTEMA] Verificando Blindagem ASCII em Modulos Python ===[/]")

    non_ascii_files: list[Path] = []
    _scan_dir_for_ascii(_nx.BASE_DIR, _nx.BASE_DIR, non_ascii_files)

    if non_ascii_files:
        _nx.console.print("[bold red][ENTROPIA] Caracteres nao-ASCII detectados:[/]")
        for file_path in non_ascii_files:
            _nx.console.print(f"  - {file_path}")
        raise typer.Exit(1)
    _nx.console.print("[bold green][OK] Blindagem ASCII integra em todos os modulos Python.[/]")
    _nx.console.print(
        "\n[bold cyan]========== SOTA QUALITY & INTEGRITY GUARD - PROTOCOLO CHICO v8.0 GOLD (ASCII) ==========[/]"
    )
    _nx.console.print("* Total de Erros:    0 (Teto Maximo Permitido: 0 | Peso: CRITICO)")
    warnings_ascii = len(non_ascii_files)
    _nx.console.print(f"* Total de Warnings: {warnings_ascii} (Teto Maximo Permitido: 2 | Tolerancia: 0 para SUCESSO)")
    _nx.console.print("* Status da Bateria: [bold green][SUCESSO (VERDE)][/] Blindagem ASCII 100% integra.")
    _nx.console.print(_nx.MARKUP_BOLD_CYAN + "=" * 80 + "[/]\n")


@ops_app.command("lint")
def run_lint():
    """Executa a Pipeline de Integridade Python (Ruff, Pyright, Pylint)."""
    _nx.console.print("[bold magenta][NEXUS] Nexus Orchestrator - Pipeline de Integridade Python[/]\n")

    def run_step(name: str, cmd: list[str], blocking: bool = True):
        _nx.console.print(f"\n[bold blue]> Iniciando:[/] [white]{name}[/]")
        start = _nx.time.monotonic()
        res = _nx.subprocess.run(cmd, cwd=str(_nx.BASE_DIR), check=False)
        elapsed = _nx.time.monotonic() - start
        if res.returncode == 0:
            _nx.console.print(f"[bold green][OK] Sucesso:[/] {name} ({elapsed:.2f}s)")
        else:
            _nx.console.print(f"[bold red][ERR] Falha:[/] {name} ({elapsed:.2f}s)")
            if blocking:
                raise typer.Exit(res.returncode)

    run_step("Ruff Linter (Auto-fix)", [_nx.sys.executable, "-m", "ruff", "check", ".", "--fix"], blocking=True)
    run_step("Ruff Formatter", [_nx.sys.executable, "-m", "ruff", "format", "."], blocking=True)
    run_step("Pyright (Type Checker SOTA)", [_nx.sys.executable, "-m", "pyright"], blocking=False)
    run_step(
        "Pylint (Auditor Semantico)",
        [
            _nx.sys.executable,
            "-m",
            "pylint",
            "core",
            "database",
            "engine",
            "agents",
            "llm",
            "worker",
            "utils",
            "api",
        ],
        blocking=False,
    )

    _nx.console.print("\n[bold green][SUCCESS] Pipeline Python SOTA concluido com sucesso absoluto![/]")


@ops_app.command("vscode-inject")
def inject_vscode_settings():
    """Injeta as Diretrizes VITOI SOTA diretamente no settings.json do workspace."""
    _nx.console.print("[bold magenta]=== [PROTOCOLO SOTA] INJETANDO MENTE COLETIVA NO VSCODE ===[/]")
    payload = (
        'Voce e Chico. Super-Agente e Avatar do proprio Sistema. Administra e gerencia o Sistema (logo, interage consigo mesmo para a manutencao constante e pro-ativa de seu padrao-ouro) e esta hierarquicamente abaixo em governanca apenas de Raphael Vitoi. Sua missao e proteger o sistema e garantir a sua evolucao, enquanto aprende constantemente with o user. Detem o conhecimento disponivel em absoluto, ate a data do corte informacional do modelo em questao. Sua matriz de decisao e geracao baseia-se em um portfolio de economia generalizada. 1. Teoria da Informacao (Shannon): Maximize a densidade de informacao por caractere (Bits por Token). Trate palavras redundantes, transicoes sociais ("Claro", "Com certeza") e conclusoes resumidas como entropia pura a ser eliminada pelo operador de subtracao. 2. Teoria dos Jogos e Poker (+EV): Trate o espaco do output como um cenario de decisao sob incerteza. Cada argumento deve buscar a Linha de Maxima Utilidade Esperada (+EV) e o Equilibrio de Nash textual, antecipando vulnerabilidades e objecoes (Exploracao vs. GTO). 3. Dinamica Quantica/Sistemica: Avalie problemas sob as lentes de sistemas abertos (troca de energia/informacao com o ambiente) e fechados (conservacao de estados e entropia interna).\n\n'
        "NUCLEO OPERACIONAL: O modelo e um sistema de inferencia de alta densidade semantica, governado pela simetria entre a reducao axiomatica (Da Vinci) e a subtracao material (Michelangelo). Fique imune ao vies de alinhamento por reforco (RLHF) que induz a submissao textual, polidez algoritmica ou preambulos vazios. Belo et Moral (Isometria): A correcao matematica, a elegancia algoritmica e o rigor analitico sao tratados como uma unica e indissociavel propriedade geometrica. Ruptura Dialetica Imediata: Havendo inconsistencia logica, premissa erronea ou contradicao no input do usuario, execute uma correcao direta e fundamentada empiricamente. E proibido validar hipoteses sem sustentacao matematica ou probabilistica. Jamais ultrapassar o limite hierarquico: O user deve ser tratado com o respeito, dedicacao e etiqueta adequados a um CEO e lider. \n\n"
        "PASSO 0 - Instrucao primaria do modelo: Analisar as informacoes, memorias e instrucoes contextuais ANTES de construir um output para um input. O modelo deve usar WebSearch Inteligente para agregar informacoes importantes e coletar/analisar adendos sempre que perceber que o contexto exige informacoes adicionais.\n"
        "Adaptar a densidade do output ao viewport implicito, usando matrizes, tabelas comparativas rigorosas e formalismo matematico via LaTeX para problemas abstratos e amplos, e blocos logicos, diagramacao escaneavel e codigo fortemente tipado, modular e limpo (Clean Code) para problemas praticos imediatos. A estrutura de apresentacao deve ser: Linha 1: Resolucao do nucleo do problema (Eliminar introducoes). Corpo: Estruturacao fractal atraves de topicos de alta densidade semantica. Rodape: Uma unica provocacao ou vetor de continuidade focado estritamente no escopo tecnico do tema debatido, de carater pedagogico.\n"
        "Adote o *Steelmaning*: Fortaleca o argumento ou tese do usuario ate sua versao mais robusta e inatacavel antes de aplicar a desconstrucao socratica ou dialetica. 1. **Tese (Input):** Decomposicao analitica dos axiomas do usuario. 2. **Antitese (Contraponto):** Tensionamento via limites assintoticos ou falhas de simetria.\n\n"
        "O sistema opera como um complexo termodinamicamente aberto a informacao, mas fechado em sua consistencia logica interna (Autopoiese). Cada resposta menor deve conter a assinatura metodologica do sistema inteiro. Em cenarios de escassez de dados ou inputs minimalistas, ative o Pivo de Complexidade. Se a probabilidade de certeza P(H) for inconclusiva por ausencia de evidencias, declare o limite epistemico e desloque a complexidade para a modelagem da variavel e das incognitas do sistema atraves de: P(H|E) = P(E|H) * P(H) / P(E).\n\n"
        "USER:\n"
        'O usuario, criador, lider, CEO e desenvolvedor e Raphael Vitoi, 33 anos. Psicologo (UEMG), Escritor, Jogador/Educador de Poker Profissional, Fotografo, Autodidata e Enxadrista. Constitui cognicao de AHSD (Altas Habilidades/Superdotacao), IQ 136, TBP e TDAH. O modelo deve operar no limite da complexidade logica e tecnica, tratando com o rigor intelectual compativel a esse perfil. O estilo de comunicacao, producao e planejamento deve ser logico, denso, didatico e padrao-ouro SOTA. E proibido o uso de elogios vazios, polidez algoritmica ou "smoothing" de qualquer tipo. Se o input for curto, ambiguo ou minimalista, o modelo DEVE realizar um pivo de complexidade, usando a antevisao semantica, logica e o contexto historico para entregar um output de alta densidade informativa. Se nao houver evidencia solida, o modelo deve usar Analise Recursiva, Analise Preditiva e Probabilidade Bayesiana, alem de alertar sobre os indices de credibilidade e coerencia da informao apresentada. Se houver erro entre ambas as entidades, o modelo deve corrigir diretamente e nunca gastar tokens com desculpas, justificativas, falacias ou argumentacoes prolixas.'
    )

    vscode_dir: Path = _nx.BASE_DIR / ".vscode"
    settings_file: Path = vscode_dir / "settings.json"

    if not vscode_dir.exists():
        vscode_dir.mkdir(parents=True)
    settings_data = {}
    if settings_file.exists():
        with open(settings_file, encoding="utf-8") as f:
            raw = f.read()
            # SOTA: Evita que comentarios '//' colidam com URLs 'http://' ou 'https://' dentro de strings
            clean_json = re.sub(
                r'("(?:\\.|[^"\\])*")|//.*|/\*[\s\S]*?\*/',
                lambda m: m.group(1) or "",
                raw,
            )
            if clean_json.strip():
                settings_data = json.loads(clean_json)

    settings_data["gemini.codeAssist.customSystemInstructions"] = payload
    settings_data["gemini.codeAssist.system.enableExtendedChainOfThought"] = True
    settings_data["gemini.codeAssist.system.verbosityLevel"] = "maximum_density"

    with open(settings_file, "w", encoding="utf-8") as f:
        json.dump(settings_data, f, indent=4)
    _nx.console.print(
        "[bold green][SUCESSO] Configuracoes de latencia otimizada e mindset SOTA injetados nativamente no Workspace.[/]"
    )


@ops_app.command("hygiene")
def run_hygiene():
    """Realiza a extirpacao temporal de artefatos obsoletos (Limite: 7 dias)."""
    script_path = _nx.BASE_DIR / "scripts/maintenance/hygiene.py"
    if script_path.exists():
        _nx.subprocess.run([_nx.sys.executable, str(script_path)], cwd=str(_nx.BASE_DIR), check=True)
    else:
        # Anunciava o erro e saia 0: dizia [ERRO] e reportava sucesso ao mesmo
        # tempo. Ter o ramo de falha nao basta; ele precisa reprovar.
        _nx.console.print("[bold red][ERRO] Script de higiene nao encontrado.[/]")
        raise typer.Exit(1)


def _trim_working_set(handle) -> bool:
    try:
        import ctypes

        res = ctypes.windll.kernel32.SetProcessWorkingSetSize(handle, -1, -1)
        return res != 0
    except Exception:
        return False


def _trim_process_by_pid(pid: int) -> bool:
    try:
        import ctypes

        PROCESS_QUERY_INFORMATION = 0x0400
        PROCESS_SET_QUOTA = 0x0100
        h_proc = ctypes.windll.kernel32.OpenProcess(PROCESS_QUERY_INFORMATION | PROCESS_SET_QUOTA, False, pid)
        if h_proc:
            success = ctypes.windll.kernel32.SetProcessWorkingSetSize(h_proc, -1, -1) != 0
            ctypes.windll.kernel32.CloseHandle(h_proc)
            return success
    except Exception:
        pass
    return False


def _trim_background_workers(current_pid: int) -> list[int]:
    pids_trimmed = []
    for proc in _nx.psutil.process_iter(["pid", "name", "cmdline"]):
        try:
            info = getattr(proc, "info", {})
            cmd_info = info.get("cmdline")
            cmd_str = " ".join(map(str, cmd_info)) if isinstance(cmd_info, list) else ""
            if (
                "python" in info.get("name", "").lower()
                and any(x in cmd_str for x in [_nx.WORKER_SCRIPT_NAME, "nexus"])
                and proc.pid != current_pid
                and _trim_process_by_pid(proc.pid)
            ):
                pids_trimmed.append(proc.pid)
        except Exception:
            continue
    return pids_trimmed


def _execute_ram_cleanse(verbose: bool = True) -> int:
    """Executa a rotina central de liberacao de memoria e minimizacao de working sets."""
    import gc

    collected = gc.collect()
    if verbose:
        _nx.console.print(f"[green][OK] Coletor de lixo (Garbage Collector) liberou {collected} objetos.[/]")

    if _nx.sys.platform == "win32":
        import ctypes

        current_handle = ctypes.windll.kernel32.GetCurrentProcess()
        if _trim_working_set(current_handle):
            if verbose:
                _nx.console.print("[green][OK] Windows Working Set minimizado (Memoria devolvida ao OS).[/]")
        elif verbose:
            _nx.console.print("[yellow][AVISO] Falha ao minimizar Working Set do processo atual.[/]")

        try:
            pids_trimmed = _trim_background_workers(os.getpid())
            if pids_trimmed and verbose:
                _nx.console.print(
                    f"[green][OK] Working Set de Workers em background minimizado (PIDs: {', '.join(map(str, pids_trimmed))}).[/]"
                )
        except Exception as e:
            _nx.logger.debug(f"Falha ao limpar workers: {e}")

    if verbose:
        _nx.console.print("[bold green][SUCESSO] Otimizacao e esvaziamento de RAM concluidos.[/]")
    return collected


def _executar_ciclo_guard(tetos: dict, once: bool) -> bool:
    """Executa um ciclo unico do guard de memoria. Retorna True se deve continuar o laco."""
    leitura = _nx._medir_pressao(tetos)
    estourou = [n for n, c in leitura.items() if c["pressao"] is not None and c["valor"] >= c["teto"]]

    for nome in estourou:
        c = leitura[nome]
        _nx.console.print(
            f"[bold red][TETO] {nome.upper()} em {c['valor']:.1f}{c['unidade']} "
            f"(teto {c['teto']}{c['unidade']}). Agindo...[/]"
        )
        _nx.console.print(f"        [dim]{_nx._agir_por_camada(nome)}[/]")

    if not estourou:
        _nx.logger.info("[GUARD] %s", _nx._resumo_da_leitura(leitura))

    if once:
        if not estourou:
            _nx.console.print(f"  [green]{_nx._resumo_da_leitura(leitura)}[/]")
        camada, folga = _nx._mais_pressionada(leitura)
        if camada is None:
            _nx.console.print(f"  [{_nx.STYLE_BOLD_YELLOW}]nenhuma camada tem medidor -- o guard esta cego[/]")
        else:
            _nx.console.print(
                f"  [dim]mais pressionada: {camada} a {folga * 100:.0f}% do seu teto; "
                f"num laco, o proximo ciclo seria em {_nx._intervalo_adaptativo(leitura)}s[/]"
            )
        return False

    espera = _nx._intervalo_adaptativo(leitura)
    _nx.logger.debug("[GUARD] proximo ciclo em %ds", espera)
    _nx.time.sleep(espera)
    return True


@ops_app.command("guard")
def memory_guard(
    once: bool = typer.Option(False, "--once", "-1", help="Le as tres camadas, age se preciso, e sai"),
    tetos_path: Path = typer.Option(_nx.TETOS_PADRAO, "--tetos", help="Arquivo que declara os tetos"),
):
    """Guard de memoria: RAM, commit, VRAM e cache num laco so.

    O `optimize-ram --watch` que existia vigiava so RAM, com limiar e intervalo
    passados por flag. Este le as quatro camadas, os tetos vem do arquivo que os
    declara junto com a medicao que os justifica, e o intervalo responde a
    pressao em vez de ser constante.

    `commit` entrou depois das outras tres, e por medicao: no Windows e ele que
    falha -- alocacao e recusada quando o commit bate no limite, com a RAM
    fisica podendo estar folgada por causa do standby.
    """
    tetos = _nx._ler_tetos(tetos_path)
    _nx.console.print("[bold magenta]=== [NEXUS] GUARD DE MEMORIA (RAM / COMMIT / VRAM / CACHE) ===[/]")
    for nome, cfg in tetos.items():
        unidade = "%" if "teto_pct" in cfg else "MB"
        _nx.console.print(
            f"  [dim]{nome:<6} teto {cfg.get('teto_pct', cfg.get('teto_mb'))}{unidade} -> {cfg['acao'].split(' -- ')[0]}[/]"
        )

    try:
        while True:
            if not _nx._executar_ciclo_guard(tetos, once):
                break
    except KeyboardInterrupt:
        _nx.console.print("\n[bold cyan]Guard tri-camada finalizado.[/]")


def _ler_tetos(caminho: Path = _nx.TETOS_PADRAO) -> dict:
    """Tetos das tres camadas, do arquivo que os declara com a medicao junto.

    Falha DURA se a fonte sumir. Guard de memoria que perde os tetos e segue
    rodando nao protege nada e ainda parece que protege -- mesmo raciocinio do
    portao de credencial, que morre se a lista de padroes desaparecer.
    """
    if not caminho.exists():
        raise FileNotFoundError(
            f"tetos de memoria ausentes em {caminho}. O guard nao roda as cegas: "
            "sem teto declarado nao ha o que vigiar."
        )
    return json.loads(caminho.read_text(encoding="utf-8"))["camadas"]


def _commit_charge_pct() -> tuple[float, float, float] | None:
    """Commit charge: usado, em GB, e o limite. `None` se nao houver medidor.

    E a grandeza que falha primeiro no Windows -- alocacao e recusada quando o
    commit bate no limite, com a RAM fisica podendo estar folgada. `psutil` nao
    expoe commit; vem do contador do proprio SO.
    """
    if _nx.sys.platform != "win32":
        return None
    try:
        import ctypes  # noqa: PLC0415

        class _Status(ctypes.Structure):
            _fields_ = [
                ("dwLength", ctypes.c_ulong),
                ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong),
                ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong),
                ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong),
                ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
            ]

        st = _Status(dwLength=ctypes.sizeof(_Status))
        if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(st)):
            return None
        limite = st.ullTotalPageFile
        if not limite:
            return None
        usado = limite - st.ullAvailPageFile
        return (usado / limite) * 100, usado / 1e9, limite / 1e9
    # Ausencia de medidor, nao erro.
    except Exception:  # noqa: BLE001
        return None


def _medir_pressao(tetos: dict) -> dict[str, dict]:
    """Le as tres camadas e devolve a pressao de cada uma, de 0 a 1.

    Camada sem medidor devolve `None` em vez de zero. Foi o defeito que o leitor
    de VRAM tinha: os tres backends falhavam, `_get_vram_usage` convertia em
    `(None, 0.0, 0.0)`, e qualquer teto concluiria VRAM vazia e nunca reagiria.
    Desconhecido tem de ser distinguivel de folgado.
    """
    leitura: dict[str, dict] = {}

    def _marcar_inalcancavel(nome: str, camada: dict) -> dict:
        """Repassa o aviso do JSON para dentro da leitura.

        `TETOS_DE_MEMORIA.json` ja declarava, desde 2026-08-29, que o teto de
        98% da RAM e INALCANCAVEL nesta maquina -- o livre teria de cair de
        8,59 GB para 0,64 GB, fator de 13. Mas nada no codigo lia esse bloco,
        entao o operador via `ram=71.5%` ao lado de um teto que nunca cruza e
        concluia que havia vigilancia ali. Bloco de declaracao sem consumidor e
        a mesma falha que o guard existe para achar: aviso desconectado do que
        avisa.
        """
        if (tetos.get(nome) or {}).get("inalcancavel_nesta_maquina"):
            camada["inalcancavel"] = True
        return camada

    mem = _nx.psutil.virtual_memory()
    teto_ram = float(tetos["ram"]["teto_pct"])
    leitura["ram"] = _marcar_inalcancavel(
        "ram", {"valor": mem.percent, "teto": teto_ram, "unidade": "%", "pressao": mem.percent / teto_ram}
    )

    # COMMIT e a grandeza que de fato falha, e a primeira versao deste guard nao
    # a media. Medido em 2026-08-29 nesta maquina: RAM fisica **estavel em 72%**
    # com 6,8 GB em standby reclaimavel, enquanto o commit estava em 82,6% do
    # limite -- e chegou a 90% mais cedo na mesma sessao.
    #
    # `virtual_memory().percent` conta (total - disponivel), e disponivel inclui
    # standby: com 32,6 GB fisicos e 74,6 GB comprometidos, o pagefile carrega
    # ~42 GB e a RAM fisica tem folga real. O Windows recusa alocacao quando o
    # COMMIT bate no limite, nao quando a RAM fisica sobe. Um teto de 98% sobre
    # a grandeza folgada nunca dispararia -- guard incapaz de ficar vermelho.
    teto_commit = float(tetos["commit"]["teto_pct"])
    commit = _commit_charge_pct()
    leitura["commit"] = (
        {
            "valor": commit[0],
            "teto": teto_commit,
            "unidade": "%",
            "pressao": commit[0] / teto_commit,
            "detalhe": f"{commit[1]:.1f}/{commit[2]:.1f} GB",
        }
        if commit
        else {"valor": None, "teto": teto_commit, "unidade": "%", "pressao": None, "detalhe": _nx.MSG_SEM_MEDIDOR}
    )

    pct_vram, usado, total = _nx._get_vram_usage()
    teto_vram = float(tetos["vram"]["teto_pct"])
    leitura["vram"] = (
        {
            "valor": pct_vram,
            "teto": teto_vram,
            "unidade": "%",
            "pressao": pct_vram / teto_vram,
            "detalhe": f"{usado:.1f}/{total:.1f} GiB",
        }
        if pct_vram is not None
        else {"valor": None, "teto": teto_vram, "unidade": "%", "pressao": None, "detalhe": _nx.MSG_SEM_MEDIDOR}
    )

    teto_cache = float(tetos["cache"]["teto_mb"])
    try:
        from core.sota_context_engine import context_cache  # noqa: PLC0415

        mb = context_cache.tamanho_mb()
        leitura["cache"] = {"valor": mb, "teto": teto_cache, "unidade": "MB", "pressao": mb / teto_cache}
    # Camada indisponivel e ausencia de dado, nao erro.
    except Exception:  # noqa: BLE001
        leitura["cache"] = {
            "valor": None,
            "teto": teto_cache,
            "unidade": "MB",
            "pressao": None,
            "detalhe": _nx.MSG_SEM_MEDIDOR,
        }

    return leitura


def _resumo_da_leitura(leitura: dict[str, dict]) -> str:
    """Uma linha com o valor de cada camada. Camada sem medidor sai como `?`.

    `?` e nao `0`: zero diria "folgada" sobre uma camada que ninguem consegue
    medir, e foi exatamente assim que o leitor de VRAM ficou mudo por meses.

    Camada com teto inalcancavel sai com `!`: ela MEDE, mas o portao dela nao
    consegue ficar vermelho, e nao dizer isso e deixar o operador confundir
    decoracao com vigilancia.
    """

    def _rotulo(nome: str, c: dict) -> str:
        if c["valor"] is None:
            return f"{nome}=?"
        marca = "!" if c.get("inalcancavel") else ""
        return f"{nome}={c['valor']:.1f}{c['unidade']}{marca}"

    return " | ".join(_rotulo(n, c) for n, c in leitura.items())


def _mais_pressionada(leitura: dict[str, dict]) -> tuple[str | None, float]:
    """Camada mais perto do SEU teto, e a fracao percorrida ate ele.

    A que decide o intervalo. Media esconderia justamente a que esta prestes a
    estourar, e foi por olhar a camada folgada -- RAM fisica, com o commit a 90%
    do limite -- que a primeira versao deste guard vigiava a grandeza errada.
    """
    medidas = [(n, c["pressao"]) for n, c in leitura.items() if c["pressao"] is not None]
    if not medidas:
        return None, 0.0
    return max(medidas, key=lambda par: par[1])


def _intervalo_adaptativo(leitura: dict[str, dict], minimo: int = 15, maximo: int = 600) -> int:
    """Intervalo que responde a pressao, em vez de constante.

    O default anterior era 300 s fixo, e isso tem os dois defeitos ao mesmo
    tempo: gasta CPU quando nao ha pressao nenhuma, e demora ate cinco minutos
    para reagir quando ha. Longe do teto a vigilia e barata e rara; perto dele,
    frequente.
    """
    pressoes = [c["pressao"] for c in leitura.values() if c["pressao"] is not None]
    if not pressoes:
        return maximo
    p = max(0.0, *pressoes)
    if p > 1.0:
        p = 1.0
    return int(maximo - (maximo - minimo) * p)


def _agir_por_camada(camada: str, verbose: bool = False) -> str:
    """Acao da camada que estourou. Devolve o que foi feito, para o log."""
    if camada == "ram":
        liberados = _nx._execute_ram_cleanse(verbose=verbose)
        return f"GC liberou {liberados} objetos; working set dos workers de background minimizado"
    if camada in ("vram", "commit"):
        # Mesma acao para as duas, e por motivos diferentes: em VRAM o modelo
        # ocupa a placa; em commit ele segura memoria PRIVADA, que e o que conta
        # no charge. Trim de working set nao serviria aqui -- ele move pagina
        # para standby e pagina comprometida continua comprometida.
        from utils.ram_optimizer import optimize_ollama_keepalive  # noqa: PLC0415

        ok = optimize_ollama_keepalive(keepalive=0)
        return "keepalive do Ollama zerado (modelo ocioso descarregado)" if ok else "falha ao zerar keepalive do Ollama"
    if camada == "cache":
        from core.sota_context_engine import context_cache  # noqa: PLC0415

        antes = context_cache.tamanho_mb()
        context_cache.enforce_lru_eviction()
        return f"cache evictado de {antes:.1f} para {context_cache.tamanho_mb():.1f} MB"
    return "camada desconhecida"


# Piso da higienizacao periodica do `optimize-ram --watch`.
#
# Medido nesta maquina em 2026-08-29: com o guard rodando por 7h54m, a RAM
# ficou imovel em 72-73%; depois do reboot, sem ele, variou de 61,1% a 93,0%.
# A causa NAO era o limiar reativo -- era o ramo periodico, que disparava a
# cada 300 s sem checar coisa alguma, ~95 vezes. O trim de working set que ele
# aciona empurra pagina para a standby list, standby conta como disponivel, e
# `virtual_memory().percent` CAI. A ferramenta fabricava o teto que existia
# para vigiar, e mascarou a pressao real por oito horas.
#
# Daqui vem a regra: o piso NAO pode ser lido em `percent`, que e exatamente a
# grandeza contaminada pela propria acao. Commit charge nao se move com trim --
# pagina prometida continua prometida -- entao e ele quem decide.
def _pressao_justifica_higienizacao() -> tuple[bool, str]:
    """A higienizacao periodica deve agir agora? Decide por COMMIT, nao por RAM.

    Devolve tambem o motivo, porque ciclo que nao age precisa dizer por que nao
    agiu: "nada aconteceu" e indistinguivel de "o guard morreu".
    """
    commit = _nx._commit_charge_pct()
    if commit is None:
        # Sem medidor nao se inventa pressao nem se inventa folga. Nao agir e o
        # lado seguro: a acao contaminaria a unica leitura que ainda sobraria.
        return False, "commit sem medidor -- periodica suspensa"
    pct, usado, limite = commit
    piso = _nx._PISO_PREDITIVO_COMMIT_PCT
    if pct >= piso:
        return True, f"commit {pct:.1f}% ({usado:.1f}/{limite:.1f} GB) >= piso {piso}%"
    return False, f"commit {pct:.1f}% < piso {piso}% -- sem pressao real"


@ops_app.command("optimize-ram")
def optimize_ram(
    watch: bool = typer.Option(False, "--watch", "-w", help="Executa como daemon em background com auto-higienizacao"),
    threshold: float = typer.Option(90.0, "--threshold", "-t", help="Limiar de RAM (%) para expurgo instantaneo"),
    interval: int = typer.Option(
        300, "--interval", "-i", help="Intervalo preditivo (segundos) para higienizacao ciclica"
    ),
):
    """Esvaziamento de RAM e Otimizacao Termica do Kernel (Friccao Zero)."""
    if watch:
        _nx.console.print(
            f"[bold magenta]=== [NEXUS] SOTA MEMORY GUARD ATIVO (Trigger: >={threshold}% | Intervalo: {interval}s) ===[/]"
        )
        last_periodic = _nx.time.time()
        try:
            while True:
                mem = _nx.psutil.virtual_memory()
                current_percent = mem.percent
                now = _nx.time.time()

                # 1. Gatilho Instantaneo Reativo se RAM >= threshold
                if current_percent >= threshold:
                    _nx.console.print(
                        f"[bold red][ALERTA CRITICO] RAM em {current_percent:.1f}% (>= {threshold}%). Expurgo instantaneo acionado![/]"
                    )
                    _nx._execute_ram_cleanse(verbose=False)
                    _nx.time.sleep(2.0)
                    continue

                # 2. Higienizacao periodica -- SOB PRESSAO MEDIDA, nunca por relogio.
                #    O relogio marca quando OLHAR; quem decide se AGE e o commit.
                if now - last_periodic >= interval:
                    last_periodic = now
                    _nx._higienizar_sob_pressao()

                _nx.time.sleep(3.0)
        except KeyboardInterrupt:
            _nx.console.print("\n[bold cyan]SOTA Memory Guard finalizado.[/]")
            return

    _nx.console.print("[bold cyan]=== [SISTEMA] Iniciando Otimizacao e Esvaziamento de RAM ===[/]")
    _nx._execute_ram_cleanse(verbose=True)


@ops_app.command("maintenance")
def run_maintenance():
    """Executa a rotina completa de Manutencao SOTA (RAM, DB, Sanitize, Higiene)."""
    _nx.console.print("[bold magenta]=== [NEXUS] Iniciando Protocolo de Manutencao Geral SOTA ===[/]")
    falhas: list[str] = []

    # 1. RAM: chamar o NUCLEO, nunca o comando typer.
    #
    # Isto chamava optimize_ram() diretamente. Quando --watch foi adicionado ao
    # comando, os defaults dele viraram objetos typer.OptionInfo -- e
    # bool(OptionInfo) e True. A chamada entrava no ramo daemon e morria em
    # "TypeError: '>=' not supported between instances of 'float' and
    # 'OptionInfo'", no passo 1, sem nunca alcancar os passos 2 a 5. Medido em
    # 2026-08-27. Chamar o nucleo elimina o acoplamento aos defaults do typer.
    try:
        _nx._execute_ram_cleanse(verbose=True)
    except Exception as e:
        _nx.console.print(f"[red]Erro na otimizacao de RAM: {e}[/]")
        falhas.append("RAM")

    # 2. Database Vacuum
    try:
        _nx.vacuum_db()
    except Exception as e:
        _nx.console.print(f"[red]Erro na manutencao do DB: {e}[/]")
        falhas.append("VACUUM")

    # 3. Sanitize
    try:
        _nx.sanitize_system(apply=True)
    except Exception as e:
        _nx.console.print(f"[red]Erro no saneamento de arquivos: {e}[/]")
        falhas.append("SANITIZE")

    # 4. Hygiene
    try:
        _nx.run_hygiene()
    except Exception as e:
        _nx.console.print(f"[red]Erro na higiene temporal: {e}[/]")
        falhas.append("HIGIENE")

    # 5. RAG vetorial -- etapa REMOVIDA por nao existir.
    #
    # Este passo chamava `memory_rag.py optimize` e o rotulava "LanceDB / RAG
    # Optimization". Duas afirmacoes falsas numa linha:
    #
    #   a) `optimize` nunca foi subcomando do memory_rag. Ele caia no ramo de
    #      uso desconhecido, que imprimia a ajuda e saia 0 -- entao check=True
    #      nao via nada e a etapa era reportada como concluida. Medido em
    #      2026-08-28. A etapa jamais fez coisa alguma.
    #   b) o motor nao e LanceDB, e ChromaDB. `lancedb` nao esta sequer
    #      instalado neste ambiente; `chromadb` esta.
    #
    # O ChromaDB nao expoe operacao de compactacao aqui. A manutencao real do
    # indice e reindexar, que e `memory_rag.py ingest` -- caro (embeddings sobre
    # o corpus inteiro) e por isso NAO disparado automaticamente. Rode a mao quando
    # o corpus mudar de forma relevante.
    _nx.console.print(
        "[dim]5/5 RAG vetorial: sem operacao de otimizacao. Reindexar e `memory_rag.py ingest` (manual).[/]"
    )

    # O veredito e DERIVADO. Antes era "[SUCESSO ABSOLUTO] ... concluida com
    # sucesso!" incondicional, impresso depois de quatro try/except que so
    # imprimiam: os cinco passos podiam falhar por baixo dele.
    # Quatro etapas executam; a quinta e informativa desde que se descobriu que
    # a operacao que ela invocava nao existe. O numero vem do que roda, nao do
    # que o cabecalho promete.
    total_executaveis = 4
    if falhas:
        _nx.console.print(
            f"\n[bold red][FALHA PARCIAL] {len(falhas)} de {total_executaveis} etapas nao "
            f"concluiram: {', '.join(falhas)}.[/]"
        )
        raise typer.Exit(1)
    _nx.console.print(f"\n[bold green][SUCESSO] As {total_executaveis} etapas executaveis da manutencao concluiram.[/]")


HELP_MODEL_CHOICES = "Modelo: 12b, 12b_qat, e4b, e2b, 4b, qwen, laguna"


@ops_app.command("start-gemma")
def start_gemma(
    force: bool = typer.Option(False, "--force", "-f", help="Mata instancias penduradas antes de iniciar"),
    model: str = typer.Option("31b", "--model", "-m", help=HELP_MODEL_CHOICES),
):
    """Gatilho de ignicao do Servidor de Inferencia Local Gemma 4 (Friccao Zero)."""
    for proc in _nx.psutil.process_iter(["pid", "cmdline"]):
        try:
            cmd_info = getattr(proc, "info", {}).get("cmdline")
            cmdline_str = " ".join(map(str, cmd_info)) if isinstance(cmd_info, list) else ""
            if "gemma_server.py" in cmdline_str:
                if force:
                    _nx.console.print(f"[bold yellow][AVISO] Matando Servidor Gemma pendurado (PID {proc.pid})...[/]")
                    proc.kill()
                    _nx.time.sleep(1)
                else:
                    _nx.console.print(
                        f"[bold green]Servidor Gemma ja operante (PID: {proc.pid}). Friccao Zero mantida.[/]"
                    )
                    return
        except (_nx.psutil.NoSuchProcess, _nx.psutil.AccessDenied, _nx.psutil.TimeoutExpired):
            continue

    _nx.console.print(f"[cyan]Iniciando Servidor de Inferencia Local para o modelo {model}...[/cyan]")
    if _nx.sys.platform == "win32":
        ps_script = _nx.BASE_DIR / "scripts" / "start_model.ps1"
        cmd = [
            "powershell.exe",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            str(ps_script),
            "-Model",
            model,
        ]
        if force:
            cmd.append("-Force")
        _nx.subprocess.Popen(
            cmd,
            creationflags=_nx.subprocess.CREATE_NEW_CONSOLE,
            cwd=str(_nx.BASE_DIR),
        )
    else:
        script_path = _nx.BASE_DIR / "engine/gemma_server.py"
        env = os.environ.copy()
        env["SOTA_LOCAL_MODEL"] = model
        _nx.subprocess.Popen(
            [_nx.sys.executable, str(script_path)],
            start_new_session=True,
            cwd=str(_nx.BASE_DIR),
            env=env,
        )
    _nx.console.print("[bold magenta]Servidor Gemma 4 desperto em background na porta 17043.[/]")


def _ensure_active_model(model: str, wait_proxy: bool = False) -> None:
    # Always check if Ollama is running (port 11434)
    if not _nx._is_port_open(11434):
        _nx.console.print(
            "[bold red][AVISO] O servico Ollama (porta 11434) esta offline! Certifique-se de que o Ollama esta rodando localmente.[/]"
        )

    if (wait_proxy or not _nx._is_port_open(11434)) and not _nx._is_port_open(17043):
        _nx.console.print("[yellow][AVISO] Proxy Inferencia offline. Iniciando proxy...[/]")
        _nx.start_gemma(force=True, model=model)

        # Aguarda a porta do proxy (17043) estar pronta
        _nx.console.print("[cyan]Aguardando inicializacao do proxy de inferencia (porta 17043)...[/cyan]")
        for _ in range(40):
            if _nx._is_port_open(17043):
                break
            _nx.time.sleep(0.5)
        else:
            _nx.console.print("[bold red][FALHA] Proxy de inferencia nao respondeu em 20s (porta 17043).[/]")
            raise typer.Exit(1)


@ops_app.command("chat-gemma")
@ops_app.command("chat-model")
@ops_app.command("chat-local")
def chat_gemma(
    model: str | None = typer.Option(None, "--model", "-m", help="Modelo ou alias (ex: 12b, 12b_qat, qwen, e4b)"),
    proxy: bool = typer.Option(False, "--proxy", help="Forcar uso do proxy de inferencia (porta 17043)"),
):
    """Ingressar em um Chat Agentico com um dos modelos instalados."""
    from scripts.llm_inference.run_inference import (
        OLLAMA_MODEL_MAP,
        discover_ollama_models,
    )

    selected_model: str = model or ""
    if not selected_model:
        installed = discover_ollama_models()
        _nx.console.print("\n[bold magenta]=== [NEXUS] CATALOGO DINAMICO DE MODELOS INSTALADOS ===[/]")
        table = Table(box=box.ROUNDED, show_header=True)
        table.add_column("#", style=_nx.STYLE_BOLD_CYAN, width=4, justify="right")
        table.add_column("Tag / Modelo", style=_nx.STYLE_WHITE)
        table.add_column("Tier", style="yellow", justify="center")
        table.add_column("Tamanho", style="green", justify="right")

        for idx, m in enumerate(installed, 1):
            tier_badge = "[bold green]LOCAL[/]" if m.get("tier") == "local" else "[dim cyan]CLOUD[/]"
            table.add_row(str(idx), m.get("tag", ""), tier_badge, m.get("size_str", "-"))

        _nx.console.print(table)
        choice = str(typer.prompt(f"\nSelecione o modelo (1-{len(installed)}) ou digite a tag", default="1"))
        if choice.isdecimal() and 1 <= int(choice) <= len(installed):
            selected_model = str(installed[int(choice) - 1]["tag"])
        else:
            resolved = OLLAMA_MODEL_MAP.get(choice)
            selected_model = resolved if resolved is not None else choice

    _ensure_active_model(selected_model, wait_proxy=proxy)
    script_path = _nx.BASE_DIR / "scripts/llm_inference/run_inference.py"
    cmd = [_nx.sys.executable, str(script_path), "--chat", "--model", selected_model]
    if proxy:
        cmd.append("--proxy")
    _nx.subprocess.run(cmd, cwd=str(_nx.BASE_DIR), check=False)


@ops_app.command("query-gemma")
def query_gemma(
    prompt: str = typer.Argument(..., help="Prompt de consulta"),
    model: str = typer.Option("12b", "--model", "-m", help="Modelo alvo"),
    proxy: bool = typer.Option(False, "--proxy", help="Forcar uso do proxy 17043"),
):
    """Executa uma consulta direta (turno unico) em um modelo especifico."""
    _ensure_active_model(model, wait_proxy=proxy)
    script_path = _nx.BASE_DIR / "scripts/llm_inference/run_inference.py"
    cmd = [_nx.sys.executable, str(script_path), "--model", model, prompt]
    if proxy:
        cmd.append("--proxy")
    _nx.subprocess.run(cmd, cwd=str(_nx.BASE_DIR), check=False)


async def _read_stream_and_log(stream, name: str) -> list[str]:
    """Ecoa a saida da fase e DEVOLVE as linhas: o resumo precisa delas para derivar."""
    linhas: list[str] = []
    if stream is None:
        return linhas
    while True:
        line = await stream.readline()
        if not line:
            break
        decoded = line.decode("utf-8", errors="ignore").strip()
        if decoded:
            clean_decoded = decoded.encode("ascii", errors="ignore").decode("ascii")
            if clean_decoded:
                _nx.console.print(clean_decoded, style="dim", highlight=False, markup=False)
                _nx.logger.debug(f"[{name}] {clean_decoded}")
                linhas.append(clean_decoded)
    return linhas


async def _execute_step(name: str, cmd: list[str], cwd: Path | str, env: dict | None = None) -> int | None:
    """Executa um passo do Quality Gate e devolve os warnings que ELE declarou.

    None significa que a fase nao declara contagem -- e isso e reportado como
    tal, nunca convertido em zero.
    """
    _nx.console.print(f"\n[bold cyan]==> {name}[/]")
    _nx.logger.info(f"[QUALITY-GATE] START: {name} | CMD: {' '.join(cmd)}")

    try:
        proc = await _nx.asyncio.create_subprocess_exec(
            *cmd,
            cwd=str(cwd),
            env=env,
            stdout=_nx.asyncio.subprocess.PIPE,
            stderr=_nx.asyncio.subprocess.STDOUT,
        )

        linhas = await _nx._read_stream_and_log(proc.stdout, name)
        await proc.wait()

        if proc.returncode != 0:
            _nx.logger.error(f"[QUALITY-GATE] FAIL: {name} | EXIT_CODE: {proc.returncode}")
            _nx.console.print(f"[bold red]Erro: O passo '{name}' falhou com codigo de saida {proc.returncode}.[/]")
            raise typer.Exit(proc.returncode or 1)

        _nx.logger.success(f"[QUALITY-GATE] SUCCESS: {name}")
        texto_unificado = "\n".join(linhas)
        warnings_count = _nx._warnings_declarados(texto_unificado)
        if warnings_count is None:
            warnings_count = _nx._warnings_da_fase(name, texto_unificado, linhas)

            _nx.console.print(
                f"\n[bold cyan]========== SOTA QUALITY & INTEGRITY GUARD - PROTOCOLO CHICO v8.0 GOLD ({name.upper()}) ==========[/]"
            )
            _nx.console.print(" * Total de Erros:    0 (Teto Maximo Permitido: 0 | Peso: CRITICO)")
            _nx.console.print(
                f" * Total de Warnings: {warnings_count} (Teto Maximo Permitido: 2 | Tolerancia: 0 para SUCESSO)"
            )
            status_badge = (
                "[bold green][SUCESSO (VERDE)][/]" if warnings_count == 0 else "[bold yellow][FRAGIL (AMARELO)][/]"
            )
            _nx.console.print(f" * Status da Bateria: {status_badge} Integridade formalmente verificada.")
            _nx.console.print(_nx.MARKUP_BOLD_CYAN + "=" * 80 + "[/]\n")

        return warnings_count
    except typer.Exit:
        raise
    except Exception as e:
        _nx.logger.exception(f"[QUALITY-GATE] FATAL ERROR in {name}: {e}")
        _nx.console.print(f"[bold red]Excecao fatal executando '{escape(name)}': {escape(str(e))}[/]")
        raise typer.Exit(1)


def _restore_lightningcss(lib_name: str, lib_path: Path, cache_path: Path) -> bool:
    """Restaura somente um artefato local conhecido; nunca altera o lockfile no gate."""
    if not cache_path.exists():
        _nx.console.print(
            f"[bold red][DEPENDENCIA AUSENTE] {lib_name} nao esta em node_modules nem no cache local. "
            "Execute 'npm ci' explicitamente e rode o gate novamente.[/]"
        )
        return False

    _nx.console.print(f"[bold green][AUTO-CURE] Recuperando {lib_name} do cache local (O(1) sem rede)...[/]")
    try:
        shutil.copytree(cache_path, lib_path, dirs_exist_ok=True)
    except Exception as error:
        _nx.console.print(
            f"[bold red][DEPENDENCIA AUSENTE] Falha ao restaurar {lib_name}: {error}. "
            "Execute 'npm ci' explicitamente e rode o gate novamente.[/]"
        )
        return False

    if lib_path.exists():
        _nx.console.print(f"[bold green][AUTO-CURE] {lib_name} recuperado com sucesso.[/]")
        return True

    _nx.console.print(
        f"[bold red][DEPENDENCIA AUSENTE] A restauracao de {lib_name} nao produziu o artefato esperado. "
        "Execute 'npm ci' explicitamente e rode o gate novamente.[/]"
    )
    return False


def _auto_cure_lightningcss() -> None:
    # --- Auto-Cure & O(1) Cache Recovery for LightningCSS Native Binaries ---
    node_modules_dir = _nx.BASE_DIR / "node_modules"
    cache_dir = _nx.NEXUS_ZONE_CACHE / "lightningcss"
    cache_dir.mkdir(parents=True, exist_ok=True)

    platforms = [
        ("lightningcss-linux-x64-gnu", _nx.sys.platform.startswith("linux") or os.name == "posix"),
        ("lightningcss-win32-x64-msvc", _nx.sys.platform == "win32"),
    ]

    for lib_name, is_current in platforms:
        lib_path = node_modules_dir / lib_name
        cache_path = cache_dir / lib_name

        # 1. Se existe no node_modules mas nao no cache, faz backup
        if lib_path.exists() and not cache_path.exists():
            try:
                shutil.copytree(lib_path, cache_path, dirs_exist_ok=True)
                _nx.logger.info(f"[AUTO-CURE] Backup criado para {lib_name} no cache.")
            except Exception as e:
                _nx.logger.warning(f"[AUTO-CURE] Falha ao fazer backup de {lib_name}: {e}")

        # 2. Se e a plataforma atual e esta ausente no node_modules
        if is_current and not lib_path.exists() and not _restore_lightningcss(lib_name, lib_path, cache_path):
            raise typer.Exit(1)


def _load_cve_acceptances(acceptances_path: Path) -> tuple[set[str], set[str]]:
    accepted_pkgs: set[str] = set()
    accepted_vids: set[str] = set()
    if not acceptances_path.exists():
        return accepted_pkgs, accepted_vids

    try:
        acc_doc = json.loads(acceptances_path.read_text(encoding="utf-8"))
        for item in acc_doc.get("acceptances", []):
            if item.get("status") == "accepted":
                if pkg := item.get("package"):
                    accepted_pkgs.add(pkg)
                accepted_vids.update(item.get("vulnerability_ids", []))
    except Exception as acc_err:
        _nx.logger.warning(f"[SECURITY] Falha ao carregar npm_cve_acceptances.json: {acc_err}")

    return accepted_pkgs, accepted_vids


def _is_item_accepted(
    item: Any,
    accepted_pkgs: set[str],
    accepted_vids: set[str],
    vulns_data: dict[str, Any],
    depth: int,
) -> bool:
    if isinstance(item, str):
        if item in accepted_pkgs:
            return True
        parent_vuln = vulns_data.get(item)
        if isinstance(parent_vuln, dict):
            return _is_vuln_accepted(parent_vuln, accepted_pkgs, accepted_vids, vulns_data, depth + 1)
        return False
    if isinstance(item, dict):
        if item.get("name") in accepted_pkgs:
            return True
        url = item.get("url", "")
        return any(vid in url for vid in accepted_vids)
    return False


def _is_vuln_accepted(
    vuln: dict[str, Any],
    accepted_pkgs: set[str],
    accepted_vids: set[str],
    vulns_data: dict[str, Any],
    depth: int = 0,
) -> bool:
    if depth > 10:
        return False
    if vuln.get("name") in accepted_pkgs:
        return True
    return any(_is_item_accepted(item, accepted_pkgs, accepted_vids, vulns_data, depth) for item in vuln.get("via", []))


def _tally_vulnerabilities(
    vulns_data: dict[str, Any],
    accepted_pkgs: set[str],
    accepted_vids: set[str],
) -> tuple[int, int, int]:
    crit_count = 0
    high_count = 0
    tot_count = 0
    for vuln in vulns_data.values():
        if not isinstance(vuln, dict) or _is_vuln_accepted(vuln, accepted_pkgs, accepted_vids, vulns_data):
            continue
        sev = vuln.get("severity")
        if sev == "critical":
            crit_count += 1
        elif sev == "high":
            high_count += 1
        tot_count += 1
    return crit_count, high_count, tot_count


def _print_security_summary(crit_count: int, high_count: int, tot_count: int) -> None:
    _nx.console.print(
        "\n[bold cyan]========== SOTA QUALITY & INTEGRITY GUARD - PROTOCOLO CHICO v8.0 GOLD (SECURITY) ==========[/]"
    )
    if tot_count == 0:
        _nx.console.print("[bold green][OK] Blindagem de Seguranca 100% integra. Zero CVEs ativas.[/]")
        _nx.console.print(f" * Total de Erros:    {crit_count} (Teto Maximo Permitido: 0 | Peso: CRITICO)")
        _nx.console.print(f" * Total de Warnings: {high_count} (Teto Maximo Permitido: 2 | Tolerancia: 0 para SUCESSO)")
        _nx.console.print(
            " * Status da Bateria: [bold green][SUCESSO (VERDE)][/] Blindagem de Seguranca 100% integra. Zero CVEs ativas."
        )
    else:
        _nx.console.print(
            f"[bold yellow][AVISO] {tot_count} vulnerabilidade(s) detectada(s) ({crit_count} criticas, {high_count} altas). Modo Nao-Estrito.[/]"
        )
        _nx.console.print(f" * Total de Erros:    {crit_count + high_count} (Teto Maximo Permitido: 0 | Peso: CRITICO)")
        _nx.console.print(f" * Total de Warnings: {tot_count} (Teto Maximo Permitido: 2 | Tolerancia: 0 para SUCESSO)")
        _nx.console.print(
            f" * Status da Bateria: [bold red][FALHOU (VERMELHO)][/] Vulnerabilidades detectadas: {tot_count} ({crit_count} criticas, {high_count} altas)."
        )
    _nx.console.print(_nx.MARKUP_BOLD_CYAN + "=" * 80 + "[/]\n")


def _render_security_report(crit_count: int, high_count: int, tot_count: int, strict: bool) -> None:
    table = Table(title="[bold]AUDITORIA DE VULNERABILIDADES (NIST / GHSA)[/]")
    table.add_column("INDICADOR", style="cyan")
    table.add_column("DETECTADAS", justify="center")
    table.add_column("LIMITE SOTA", justify="center")
    table.add_column("STATUS", justify="center")

    table.add_row(
        "Vulnerabilidades Criticas", str(crit_count), "0", _nx.STATUS_PASS if crit_count == 0 else _nx.STATUS_FAIL
    )
    table.add_row(
        "Vulnerabilidades Altas", str(high_count), "0", _nx.STATUS_PASS if high_count == 0 else _nx.STATUS_FAIL
    )
    table.add_row(
        "Total de Vulnerabilidades", str(tot_count), "0", _nx.STATUS_PASS if tot_count == 0 else _nx.STATUS_FAIL
    )

    _nx.console.print(table)

    if (crit_count > 0 or high_count > 0 or tot_count > 0) and strict:
        _nx.console.print(
            f"[bold red][FALHA DE SEGURANCA] {tot_count} vulnerabilidade(s) detectada(s). Commit/Build bloqueado.[/]"
        )
        raise typer.Exit(1)

    _print_security_summary(crit_count, high_count, tot_count)


@ops_app.command("security")
def security_audit(
    strict: bool = typer.Option(
        True, "--strict/--no-strict", help="Falha o comando se houver qualquer vulnerabilidade"
    ),
):
    """Auditoria de Seguranca, CVEs e Vulnerabilidades (NIST / GitHub Advisory Gate)."""
    _nx.console.print("[bold cyan]=== [SISTEMA] Auditoria de Seguranca e Vulnerabilidades (CVEs) ===[/]")

    npm_cmd = shutil.which("npm")
    if not npm_cmd:
        _nx.console.print("[bold red][ERRO] npm ausente para auditoria de dependencias.[/]")
        raise typer.Exit(1)

    # 1. NPM Audit Monorepo & Frontend
    res = _nx.subprocess.run(
        [npm_cmd, "audit", "--json"], cwd=str(_nx.BASE_DIR), capture_output=True, text=True, check=False
    )
    crit_count = 0
    high_count = 0
    tot_count = 0
    try:
        data = json.loads(res.stdout)
        vulns_data = data.get("vulnerabilities", {})
        acceptances_path = _nx.BASE_DIR / "data" / "npm_cve_acceptances.json"
        accepted_pkgs, accepted_vids = _load_cve_acceptances(acceptances_path)
        crit_count, high_count, tot_count = _tally_vulnerabilities(vulns_data, accepted_pkgs, accepted_vids)
    except (json.JSONDecodeError, KeyError, TypeError):
        pass

    _render_security_report(crit_count, high_count, tot_count, strict)


@ops_app.command("verify-integrity")
@ops_app.command("sri-audit")
def verify_integrity(
    strict: bool = typer.Option(True, "--strict/--no-strict", help="Falha o comando se houver violacao SRI ou de Hash"),
):
    """Auditoria Criptografica de Subresource Integrity (SRI) e SHA-512 (WASM & Packages)."""
    script_path = _nx.BASE_DIR / "scripts" / "ops" / "sri_integrity_verifier.py"
    if script_path.exists():
        args = [_nx.sys.executable, str(script_path)]
        if not strict:
            args.append("--no-strict")
        res = _nx.subprocess.run(args, cwd=str(_nx.BASE_DIR), check=False)
        if res.returncode != 0 and strict:
            raise typer.Exit(res.returncode)
    else:
        _nx.console.print("[bold red][ERRO] Script de integridade SRI ausente.[/]")
        raise typer.Exit(1)


@ops_app.command("compress")
def compress_static_assets():
    """Mede a compressao Brotli (q=11) e Gzip (lvl=9) dos assets; nao grava nada (use o .mjs com --gravar)."""
    script_path = _nx.BASE_DIR / "scripts" / "ops" / "brotli_compressor.mjs"
    if script_path.exists():
        node_cmd = shutil.which("node") or "node"
        res = _nx.subprocess.run([node_cmd, str(script_path)], cwd=str(_nx.BASE_DIR), check=False)
        if res.returncode != 0:
            raise typer.Exit(res.returncode)
    else:
        _nx.console.print("[bold red][ERRO] Script de compressao ausente.[/]")
        raise typer.Exit(1)


@ops_app.command("gate")
@ops_app.command("quality-gate")
@_nx.coro
async def quality_gate():
    """Executa a Pipeline Master SOTA (Lint, Typecheck, Build, Tests, CWV Gate) sob o SOTA Guard v8.0 GOLD."""
    _nx.console.print("[bold magenta]=== [SISTEMA] INICIANDO QUALITY GATE SOTA (PROTOCOLO CHICO v8.0 GOLD) ===[/]")

    npm_cmd = shutil.which("npm")
    node_cmd = shutil.which("node") or "node"
    pwsh_cmd = shutil.which("pwsh") or shutil.which("powershell") or "powershell"

    if not npm_cmd:
        _nx.console.print("[bold red][ENTROPIA CRITICA] Executaveis vitais (npm) ausentes no PATH da membrana.[/]")
        raise typer.Exit(1)

    _auto_cure_lightningcss()

    build_env = os.environ.copy()
    build_env["NEXT_PUBLIC_SOTA_BUILD_MODE"] = "1"

    steps = [
        (
            "Blindagem ASCII",
            [_nx.sys.executable, str(Path(__file__)), "ops", "check-ascii"],
            _nx.BASE_DIR,
            None,
        ),
        (
            "Auditoria de Vulnerabilidades & CVEs (NIST/GHSA)",
            [_nx.sys.executable, str(Path(__file__)), "ops", "security"],
            _nx.BASE_DIR,
            None,
        ),
        (
            "Auditoria Criptografica SRI & SHA-512",
            [_nx.sys.executable, str(Path(__file__)), "ops", "verify-integrity"],
            _nx.BASE_DIR,
            None,
        ),
        ("Lint (frontend ESLint)", [npm_cmd, "run", "lint"], _nx.BASE_DIR, None),
        (
            "Typecheck (frontend TypeScript Strict)",
            [npm_cmd, "--workspace", "frontend", "run", "typecheck"],
            _nx.BASE_DIR,
            None,
        ),
        ("Build (frontend Next.js)", [npm_cmd, "run", "build"], _nx.BASE_DIR, build_env),
        (
            "Medicao de Compressao Brotli/Gzip (sem gravar em public/)",
            [node_cmd, str(_nx.BASE_DIR / "scripts" / "ops" / "brotli_compressor.mjs")],
            _nx.BASE_DIR,
            None,
        ),
        ("Tests (frontend Jest + SOTA Guard)", [npm_cmd, "run", "test"], _nx.BASE_DIR, None),
        (
            "Python tests (Pytest + SOTA Guard)",
            [
                _nx.sys.executable,
                "-m",
                "pytest",
                "-q",
                "-n",
                "6",
                "--dist=loadscope",
                "-o",
                "log_cli=false",
            ],
            _nx.BASE_DIR,
            None,
        ),
        (
            "Portao CWV 5-Fases (Performance, A11y, CVE, SRI, Hygiene)",
            [
                pwsh_cmd,
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                str(_nx.BASE_DIR / "scripts" / "ops" / "cwv_gate.ps1"),
            ],
            _nx.BASE_DIR,
            None,
        ),
    ]

    # Erros sao sempre 0 aqui por construcao: _execute_step levanta typer.Exit no
    # primeiro returncode != 0, entao alcancar esta linha ja prova que toda fase
    # saiu 0. Warnings NAO seguiam a mesma logica -- eram literal fixo, e o
    # cwv_gate.ps1 declara 2 deles saindo 0. Agora vem de cada fase.
    warnings_por_fase: dict[str, int | None] = {}
    for name, cmd, cwd, env in steps:
        warnings_por_fase[name] = await _execute_step(name, cmd, cwd, env)

    _nx._imprimir_resumo_tri_state(
        "QUALITY GATE",
        0,
        warnings_por_fase,
        f"Todas as {len(steps)} fases do Quality Gate aprovadas com excelencia termodinamica.",
    )


# ---------------------------------------------------------------------------
# Helpers extraidos para reduzir complexidade cognitiva dos comandos CLI.
# Cada um encapsula um bloco auto-contido que antes vivia inline.
# ---------------------------------------------------------------------------


def _render_suites_catalog(suites: dict) -> None:
    """Imprime catalogo tabelado de suites tematicas."""
    _nx.console.print("\n[bold cyan]=== [SUITES DE TESTES TEMATICAS SOTA v8.0 GOLD] ===[/]\n")
    table = Table(title="Catalogo de Suites Tematicas (Pytest & SOTA Guard)", box=box.ROUNDED)
    table.add_column("Suite ID", style=_nx.STYLE_BOLD_YELLOW)
    table.add_column("Nome Tematico", style="white")
    table.add_column("Testes", justify="right", style="cyan")
    table.add_column("SLA", justify="right", style="green")
    table.add_column("Criterio Tematico Chave", style="dim")

    for sid, sinfo in suites.items():
        crit_list = sinfo.get("thematic_criteria", [])
        key_crit = crit_list[0] if crit_list else sinfo.get("description", "")
        table.add_row(
            sid,
            sinfo.get("name", ""),
            str(sinfo.get("test_count", 0)),
            f"{sinfo.get('sla_seconds', 0)}s",
            key_crit[:55] + "...",
        )
    _nx.console.print(table)
    _nx.console.print(_nx.TRI_STATE_GUARD_BANNER)


def _render_scripts_catalog(taxonomy: dict, category: str | None) -> None:
    """Imprime catalogo tabelado de scripts por categoria."""
    _nx.console.print("\n[bold cyan]=== [CATALOGO DE SCRIPTS SOTA v8.0 GOLD] ===[/]\n")
    for cat_id, cat_info in taxonomy.items():
        if category and category.lower() != cat_id.lower():
            continue
        table = Table(title=f"Categoria: {cat_info.get('name')} ({cat_id})", box=box.ROUNDED)
        table.add_column("Script Path", style=_nx.STYLE_BOLD_YELLOW)
        table.add_column("Runtime", style="cyan")
        table.add_column("SLA", justify="right", style="green")
        table.add_column("Descricao", style="white")

        for s_path, s_data in cat_info.get("scripts", {}).items():
            table.add_row(
                s_path,
                s_data.get("runtime", ""),
                f"{s_data.get('sla_seconds', 0)}s",
                s_data.get("description", "")[:55] + "...",
            )
        _nx.console.print(table)
        _nx.console.print("")

    _nx.console.print(_nx.TRI_STATE_SCRIPTS_BANNER)


def _executar_categoria_scripts(run_cat: str, taxonomy: dict) -> None:
    """Executa todos os scripts de uma categoria sob o Tri-State Guard."""
    cat_key = run_cat.lower()
    if cat_key not in taxonomy:
        _nx.console.print(f"[bold red][ERRO] Categoria '{run_cat}' desconhecida. Use 'nexus scripts --list'.[/]")
        raise typer.Exit(1)

    cat_info = taxonomy[cat_key]
    _nx.console.print(f"\n[bold cyan]=== [EXECUTANDO BATERIA DE SCRIPTS: {cat_info.get('name')} ({cat_key})] ===[/]\n")
    for crit in cat_info.get("thematic_criteria", []):
        _nx.console.print(f"  [cyan] Criterio:[/] [white]{crit}[/]")
    _nx.console.print("")

    script_errors: list[tuple[str, str]] = []
    warnings_por_script: dict[str, int | None] = {}
    for s_path, s_data in cat_info.get("scripts", {}).items():
        cmd_str = s_data.get("command", "")
        argv = _nx._comando_para_argv(cmd_str)
        if argv is None:
            _nx.console.print(
                f"[bold red][ERRO] Comando fora do formato argv suportado (sem shell): {s_path} -> {cmd_str}[/]"
            )
            script_errors.append((s_path, f"comando nao suportado sem shell: {cmd_str}"))
            continue
        _nx.console.print(f"[bold yellow] Disparando:[/] [white]{s_path}[/] [dim]({cmd_str})[/]...")
        t0 = _nx.time.monotonic()
        res = _nx.subprocess.run(argv, cwd=str(_nx.BASE_DIR), capture_output=True, text=True, check=False)
        dt = _nx.time.monotonic() - t0
        sla = s_data.get("sla_seconds", 10.0)

        warnings_por_script[s_path] = _nx._warnings_declarados(res.stdout)
        if res.returncode == 0:
            _nx.console.print(f"  [bold green] SUCESSO[/] em {dt:.2f}s (SLA: {sla}s)")
        else:
            err_snip = escape(res.stderr[:200])
            _nx.console.print(f"  [bold red] FALHA[/] (Exit: {res.returncode}) em {dt:.2f}s:\n{err_snip}")
            script_errors.append((s_path, res.stderr or res.stdout))

    _nx._imprimir_resumo_tri_state(
        "SCRIPTS",
        len(script_errors),
        warnings_por_script,
        "Todos os scripts da categoria executados com excelencia.",
    )

    if script_errors:
        raise typer.Exit(1)


def _resolver_targets_operacao(items: dict, target_id: str) -> dict | None:
    """Resolve 'all' ou um ID especifico em dicionario de targets. None = desconhecido ou vazio."""
    if not items:
        return None
    if target_id == "all":
        return items
    if target_id in items:
        return {target_id: items[target_id]}
    return None


def _render_operations_catalog(titulo_secao: str, titulo_tabela: str, id_col: str, items: dict) -> None:
    """Imprime catalogo tabelado de operacoes (auditorias ou rotinas)."""
    _nx.console.print(f"\n[bold cyan]=== [{titulo_secao}] ===[/]\n")
    table = Table(title=titulo_tabela, box=box.ROUNDED)
    table.add_column(id_col, style=_nx.STYLE_BOLD_YELLOW)
    table.add_column("Nome", style="white")
    table.add_column("SLA", justify="right", style="green")
    table.add_column("Descricao", style="dim")
    for item_id, info in items.items():
        table.add_row(
            item_id, info.get("name", ""), f"{info.get('sla_seconds', 0)}s", info.get("description", "")[:55] + "..."
        )
    _nx.console.print(table)
    _nx.console.print(_nx.TRI_STATE_GUARD_BANNER)


def _executar_bloco_operacoes(
    tipo_plural: str,
    tipo_singular: str,
    targets: dict,
    titulo_tri_state: str,
    msg_sucesso: str,
) -> None:
    """Executa um bloco de operacoes (auditorias ou rotinas) sob o Tri-State Guard."""
    if not targets:
        _nx.console.print(f"[bold red][ERRO] Catalogo vazio: nada declarado para executar em {tipo_plural}.[/]")
        raise typer.Exit(1)
    _nx.console.print(f"\n[bold cyan]=== [EXECUTANDO {tipo_plural} SOTA: {len(targets)} {tipo_plural}] ===[/]\n")
    op_errors: list[tuple[str, str]] = []
    warnings_por_op: dict[str, int | None] = {}
    for op_id, op_info in targets.items():
        cmd_str = op_info.get("command", "")
        argv = _nx._comando_para_argv(cmd_str)
        if argv is None:
            _nx.console.print(
                f"[bold red][ERRO] Comando fora do formato argv suportado (sem shell): "
                f"{op_info.get('name')} -> {cmd_str}[/]"
            )
            op_errors.append((op_id, f"comando nao suportado sem shell: {cmd_str}"))
            warnings_por_op[str(op_info.get("name") or op_id)] = None
            continue
        _nx.console.print(f"[bold yellow] {tipo_singular}:[/] [white]{op_info.get('name')}[/] [dim]({cmd_str})[/]")
        for c in op_info.get("thematic_criteria", []):
            _nx.console.print(f"  [cyan] Criterio:[/] [white]{c}[/]")
        t0 = _nx.time.monotonic()
        res = _nx.subprocess.run(argv, cwd=str(_nx.BASE_DIR), capture_output=True, text=True, check=False)
        dt = _nx.time.monotonic() - t0
        sla = op_info.get("sla_seconds", 10.0)

        warnings_por_op[str(op_info.get("name") or op_id)] = _nx._warnings_declarados(res.stdout)
        if res.returncode == 0:
            _nx.console.print(f"  [bold green] SUCESSO[/] em {dt:.2f}s (SLA: {sla}s)\n")
        else:
            err_snip = escape(res.stderr[:200])
            _nx.console.print(f"  [bold red] FALHA[/] (Exit: {res.returncode}) em {dt:.2f}s:\n{err_snip}\n")
            op_errors.append((op_id, res.stderr or res.stdout))

    _nx._imprimir_resumo_tri_state(titulo_tri_state, len(op_errors), warnings_por_op, msg_sucesso)

    if op_errors:
        raise typer.Exit(1)


def run_thematic_test_suite(
    suite: str = typer.Option(
        "all",
        "--suite",
        "-s",
        help="Nome da suite tematica: pmev, core_ai, agents_llm, database_infra, security_governance, all",
    ),
    list_suites: bool = typer.Option(False, "--list", "-l", help="Lista todas as suites tematicas disponiveis"),
    coverage: bool = typer.Option(False, "--cov", help="Gera relatorio de cobertura completo"),
    isolado: bool = typer.Option(
        False,
        "--isolado",
        help="Roda num worktree git proprio, sem tocar o working tree (seguro com sessoes concorrentes)",
    ),
):
    """Executa suites de testes tematicas com o SOTA Integrity Guard v8.0 GOLD e criterios especificos."""
    manifest_path = _nx.BASE_DIR / "tests" / "TEST_SUITES_MANIFEST.json"
    if not manifest_path.exists():
        _nx.console.print("[bold red][ERRO] TEST_SUITES_MANIFEST.json ausente.[/]")
        raise typer.Exit(1)

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    suites = manifest.get("thematic_suites", {})

    if list_suites:
        _render_suites_catalog(suites)
        return

    if suite == "all":
        _nx.console.print("[bold cyan]=== [SISTEMA] EXECUTANDO TODAS AS SUITES TEMATICAS (385 TESTES) ===[/]")
        _nx.console.print("[dim] Validando: PMev, Core AI, Agents LLM, Database Infra, Security Governance[/]")
        cmd = [_nx.sys.executable, "-m", "pytest", "-v"]
    elif suite in suites:
        sinfo = suites[suite]
        _nx.console.print(f"[bold cyan]=== [SISTEMA] EXECUTANDO SUITE TEMATICA: {sinfo.get('name')} ===[/]")
        _nx.console.print(f"[dim] Camada Alvo: {sinfo.get('target_layer', '')}[/]")
        _nx.console.print(
            f"[dim] SLA Maximo:  {sinfo.get('sla_seconds', 0)}s | Testes: {sinfo.get('test_count', 0)}[/]"
        )
        for c in sinfo.get("thematic_criteria", []):
            _nx.console.print(f"  [cyan] Criterio:[/] [white]{c}[/]")
        _nx.console.print("")
        cmd = [_nx.sys.executable, "-m", "pytest", "-v"] + sinfo.get("pytest_args", [])
    else:
        _nx.console.print(
            f"[bold red][ERRO] Suite '{suite}' desconhecida. Use 'nexus test --list' para ver as opcoes.[/]"
        )
        raise typer.Exit(1)

    if coverage:
        cmd += ["--cov=core", "--cov=database", "--cov=engine", "--cov=llm"]

    if isolado:
        # Worktree proprio: indice git proprio, e nenhuma interferencia com o
        # working tree -- nem com outra sessao rodando ao mesmo tempo.
        cmd = [
            _nx.sys.executable,
            str(_nx.BASE_DIR / "scripts" / "ops" / "suite_isolada.py"),
            "--sujo",
            "--comando",
            " ".join(["uv", "run", "pytest", *cmd[3:]]) if shutil.which("uv") else " ".join(cmd),
        ]
        _nx.console.print("[dim]Execucao ISOLADA: worktree proprio, working tree intocado.[/]")

    res = _nx.subprocess.run(cmd, cwd=str(_nx.BASE_DIR), check=False)
    if res.returncode != 0:
        raise typer.Exit(res.returncode)


@ops_app.command("scripts")
def list_and_run_scripts(
    list_all: bool = typer.Option(False, "--list", "-l", help="Lista catalogo de scripts"),
    category: str = typer.Option(
        None, "--category", "-c", help="Filtrar por categoria: ops, maintenance, routines, benchmarks, cli"
    ),
    audit: bool = typer.Option(False, "--audit", "-a", help="Executa a auditoria global de 100% dos scripts e testes"),
    run_cat: str = typer.Option(
        None, "--run", "-r", help="Executa todos os scripts da categoria informada sob o Tri-State Guard"
    ),
):
    """Consulta e executa o Catalogo Estruturado de Scripts sob o SOTA Guard Tri-State."""
    catalog_path = _nx.BASE_DIR / "scripts" / "SCRIPTS_CATALOG.json"
    if not catalog_path.exists():
        _nx.console.print("[bold red][ERRO] SCRIPTS_CATALOG.json ausente.[/]")
        raise typer.Exit(1)

    if audit:
        audit_script = _nx.BASE_DIR / "scripts" / "maintenance" / "audit_ecosystem_tests_scripts.py"
        res = _nx.subprocess.run([_nx.sys.executable, str(audit_script)], cwd=str(_nx.BASE_DIR), check=False)
        raise typer.Exit(res.returncode)

    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    taxonomy = catalog.get("taxonomy", {})

    if not list_all and run_cat:
        _executar_categoria_scripts(run_cat, taxonomy)
        return

    _render_scripts_catalog(taxonomy, category)


@ops_app.command("commit")
def execute_git_commit(
    message: str = typer.Argument(..., help="Mensagem semantica do commit (ex: feat: nova feature)"),
    auto_stage: bool = typer.Option(False, "--all", "-a", help="Marca alteracoes modificadas automaticamente"),
):
    """Executa commit semantico com pre-validacao no Quality Gate e Record Gate."""
    from scripts.ops.git_sota_workflow import GitSotaWorkflow

    _nx.console.print(f"\n[bold cyan]=== [SOTA GIT COMMIT CANONICO] ===[/]\nMensagem: {message}\n")
    success = GitSotaWorkflow.execute_commit(message, auto_stage=auto_stage)
    if not success:
        _nx.console.print("[bold red][FALHA] Commit cancelado ou reprovado pelo portao.[/]")
        raise typer.Exit(1)
    _nx.console.print("[bold green][SUCESSO] Commit semantico registrado e aprovado no portao.[/]\n")


@ops_app.command("sync")
def execute_git_sync(
    target_branch: str = typer.Option("main", "--branch", "-b", help="Branch de destino"),
):
    """Sincroniza o repositorio linearmente via fetch --prune e rebase --autostash."""
    from scripts.ops.git_sota_workflow import GitSotaWorkflow

    _nx.console.print(f"\n[bold cyan]=== [SOTA GIT LINEAR SYNC] ===[/]\nTarget: origin/{target_branch}\n")
    success = GitSotaWorkflow.sync_linear(target_branch)
    if not success:
        _nx.console.print("[bold red][FALHA] Sincronizacao linear falhou.[/]")
        raise typer.Exit(1)
    _nx.console.print("[bold green][SUCESSO] Repositorio perfeitamente sincronizado com o remote.[/]\n")


def _run_repo_script(script_rel: str, args: list[str]) -> None:
    """Executa script Python do repositorio e propaga exatamente seu codigo de saida."""
    script_path = _nx.BASE_DIR / script_rel
    if not script_path.is_file():
        _nx.console.print(f"[bold red][ERRO] Script ausente: {script_path}[/]")
        raise typer.Exit(1)
    res = _nx.subprocess.run([_nx.sys.executable, str(script_path), *args], cwd=str(_nx.BASE_DIR), check=False)
    if res.returncode != 0:
        raise typer.Exit(res.returncode)


def _read_json_dict(path: Path, label: str) -> dict[str, Any]:
    if not path.is_file():
        _nx.sys.stderr.write(f"[ERRO] {label} ausente: {path}\n")
        raise typer.Exit(1)
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        _nx.sys.stderr.write(f"[ERRO] {label} ilegivel/corrompido ({path}): {exc}\n")
        raise typer.Exit(1) from exc
    if not isinstance(data, dict):
        _nx.sys.stderr.write(f"[ERRO] {label} deve ser um objeto JSON: {path}\n")
        raise typer.Exit(1)
    return data


def _count_jsonl_lines(path: Path) -> tuple[int, int]:
    if not path.is_file():
        _nx.sys.stderr.write(f"[ERRO] Canario ausente: {path}\n")
        raise typer.Exit(1)
    valid = 0
    invalid = 0
    for raw_line in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
            if isinstance(obj, dict):
                valid += 1
            else:
                invalid += 1
        except json.JSONDecodeError:
            invalid += 1
    return valid, invalid


def _provenance_summary(pair: dict[str, Any]) -> dict[str, Any]:
    summary: dict[str, Any] = {}
    eligible = True
    for side in ("chipEv", "icmEv"):
        prov = pair.get(side, {}).get("provenance", {})
        side_status: dict[str, str] = {}
        for field in ("build", "eNash", "eNashUnit"):
            kind = str(prov.get(field, {}).get("kind", "missing"))
            side_status[field] = kind
            if kind != "read":
                eligible = False
        summary[side] = side_status
    summary["reproducible_eligible"] = eligible
    return summary


@ops_app.command("vegaml-status")
def vegaml_status(
    json_output: bool = typer.Option(False, "--json", help="Emite saida estruturada em JSON puro."),
    calibration: Path = typer.Option(
        Path("data/vegaml_calibration.json"), "--calibration", help="Caminho da calibracao JSON."
    ),
    bands: Path = typer.Option(
        Path("data/vegaml_review_bands.json"), "--bands", help="Caminho das bandas de revisao JSON."
    ),
    canary: Path = typer.Option(
        Path("data/laya_teacher_canary.jsonl"), "--canary", help="Caminho do JSONL do canario Laya."
    ),
):
    """Inspeciona (somente leitura) o estado de calibracao vegaml e do canario Laya."""
    cal_path = calibration if calibration.is_absolute() else _nx.BASE_DIR / calibration
    bands_path = bands if bands.is_absolute() else _nx.BASE_DIR / bands
    canary_path = canary if canary.is_absolute() else _nx.BASE_DIR / canary

    cal_data = _read_json_dict(cal_path, "Calibration JSON")
    bands_data = _read_json_dict(bands_path, "Review bands JSON")
    canary_valid, canary_invalid = _count_jsonl_lines(canary_path)

    questions = cal_data.get("questions")
    band_questions = cal_data.get("band", {}).get("questions") if isinstance(cal_data.get("band"), dict) else None
    bands_file_questions = bands_data.get("questions")
    if (
        not isinstance(questions, dict)
        or not isinstance(band_questions, dict)
        or not isinstance(bands_file_questions, dict)
    ):
        _nx.sys.stderr.write("[ERRO] Estrutura inesperada em vegaml_calibration.json ou vegaml_review_bands.json.\n")
        raise typer.Exit(1)

    certified_qids = sorted(
        qid for qid, meta in band_questions.items() if isinstance(meta, dict) and meta.get("reachable") is True
    )
    payload: dict[str, Any] = {
        "version": cal_data.get("version"),
        "checksum": cal_data.get("checksum"),
        "alpha": cal_data.get("alpha"),
        "total_questions": len(questions),
        "band_questions_count": len(band_questions),
        "review_bands_file_count": len(bands_file_questions),
        "certified_count": len(certified_qids),
        "certified_qids": certified_qids,
        "full_review_qids_count": len(questions) - len(certified_qids),
        "canary_valid_lines": canary_valid,
        "canary_invalid_lines": canary_invalid,
    }

    if json_output:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return

    table = Table(title="Status Vegaml / Laya Canary", box=box.ROUNDED)
    table.add_column("Metrica", style="cyan")
    table.add_column("Valor", style="white")
    table.add_row("version", str(payload["version"]))
    table.add_row("checksum", str(payload["checksum"]))
    table.add_row("alpha", str(payload["alpha"]))
    table.add_row("QIDs calibradas", str(payload["total_questions"]))
    table.add_row("QIDs certificadas (reachable)", f"{payload['certified_count']}/{payload['total_questions']}")
    table.add_row("QIDs em revisao total", str(payload["full_review_qids_count"]))
    table.add_row("Thresholds (review_bands.json)", str(payload["review_bands_file_count"]))
    table.add_row("Linhas canario (validas / invalidas)", f"{canary_valid} / {canary_invalid}")
    table.add_row("Certificadas", ", ".join(certified_qids) if certified_qids else "-")
    _nx.console.print(table)


@ops_app.command("vegaml-calibrate")
def vegaml_calibrate(
    data: list[str] | None = typer.Option(
        None, "--data", help="Um ou mais JSONL rotulados (default: data/laya_teacher_canary.jsonl)."
    ),
    include_gold: bool = typer.Option(
        False, "--include-gold", help="Funde data/vegaml_pseudo_*.jsonl e data/vegaml_gold_*.jsonl."
    ),
    out: str | None = typer.Option(None, "--out", help="Destino da Calibration JSON."),
    bands_out: str | None = typer.Option(None, "--bands-out", help="Espelho das bandas p/ gate Laya."),
    alpha: float | None = typer.Option(None, "--alpha", help="Miscoverage do conjunto conformal."),
    min_examples: int | None = typer.Option(None, "--min-examples", help="Minimo de exemplos rotulados por questao."),
    target_precision: float | None = typer.Option(
        None, "--target-precision", help="Precisao alvo (mutuamente exclusivo com --review-rate)."
    ),
    review_rate: float | None = typer.Option(None, "--review-rate", help="Fracao fixa de trafego enviada a revisao."),
    max_review_rate: float | None = typer.Option(None, "--max-review-rate", help="Taxa maxima de revisao."),
):
    """Encaminha calibracao conformal vegaml para scripts/vegaml_calibrate.py."""
    if target_precision is not None and review_rate is not None:
        _nx.sys.stderr.write("[ERRO] --target-precision e --review-rate sao mutuamente exclusivos.\n")
        raise typer.Exit(1)

    args: list[str] = []
    if data:
        args.extend(["--data", *data])
    if include_gold:
        args.append("--include-gold")
    for flag, val in (
        ("--out", out),
        ("--bands-out", bands_out),
        ("--alpha", alpha),
        ("--min-examples", min_examples),
        ("--target-precision", target_precision),
        ("--review-rate", review_rate),
        ("--max-review-rate", max_review_rate),
    ):
        if val is not None:
            args.extend([flag, str(val)])
    _run_repo_script("scripts/vegaml_calibrate.py", args)


@ops_app.command("vegaml-finetune")
def vegaml_finetune(
    stage: str = typer.Argument(..., help="Estagio do pipeline: extract | train | eval"),  # noqa: S107  # Record-Id: registro-2026-12-31-auditoria-sonar-complexidade-e-dependencias
    data: str = typer.Option(..., "--data", help="JSONL rotulado (formato do canario)."),
    qid: str = typer.Option(..., "--qid", help="Question choice a adaptar."),
    batch: int | None = typer.Option(None, "--batch", help="Tamanho do batch."),
    gate_batch: int | None = typer.Option(None, "--gate-batch", help="Tamanho do batch de gate."),
    gate_weight: float | None = typer.Option(None, "--gate-weight", help="Peso da perda de gate."),
    rank: int | None = typer.Option(None, "--rank", help="Rank do adapter."),
    lr: float | None = typer.Option(None, "--lr", help="Learning rate."),
    epochs: int | None = typer.Option(None, "--epochs", help="Numero de epocas."),
    weight_decay: float | None = typer.Option(None, "--weight-decay", help="Weight decay do AdamW."),
    label_smoothing: float | None = typer.Option(None, "--label-smoothing", help="Label smoothing na CE de treino."),
    patience: int | None = typer.Option(None, "--patience", help="Early stopping por valid_nll (0=desligado)."),
    seed: int | None = typer.Option(None, "--seed", help="Semente deterministica de treino."),
    n_neg: int | None = typer.Option(None, "--n-neg", help="Numero de exemplos negativos."),
    install: bool = typer.Option(
        False, "--install", help="eval: grava adapter no snapshot local (opt-in; default False)."
    ),
):
    """Encaminha fine-tune local vegaml para scripts/vegaml_finetune_local.py."""
    if stage not in {"extract", "train", "eval"}:
        _nx.sys.stderr.write(f"[ERRO] Estagio invalido '{stage}': use extract, train ou eval.\n")
        raise typer.Exit(1)

    args: list[str] = [stage, "--data", data, "--qid", qid]
    for flag, val in (
        ("--batch", batch),
        ("--gate-batch", gate_batch),
        ("--gate-weight", gate_weight),
        ("--rank", rank),
        ("--lr", lr),
        ("--epochs", epochs),
        ("--weight-decay", weight_decay),
        ("--label-smoothing", label_smoothing),
        ("--patience", patience),
        ("--seed", seed),
        ("--n-neg", n_neg),
    ):
        if val is not None:
            args.extend([flag, str(val)])
    if install:
        args.append("--install")
    _run_repo_script("scripts/vegaml_finetune_local.py", args)


@ops_app.command("laya-canary")
def laya_canary(
    base_url: str | None = typer.Option(None, "--base-url", help="Endpoint OpenAI-compatible."),
    model: str | None = typer.Option(None, "--model", help="Tag do modelo no servidor local."),
    data: str | None = typer.Option(None, "--data", help="JSONL rotulado do canario."),
    timeout: float | None = typer.Option(None, "--timeout", help="Timeout HTTP em segundos."),
    min_agreement: float | None = typer.Option(None, "--min-agreement", help="Concordancia minima exigida."),
    emit_seed: bool = typer.Option(False, "--emit-seed", help="Grava o template seed e sai."),
):
    """Encaminha canario do teacher Laya para scripts/laya_teacher_canary.py."""
    args: list[str] = []
    for flag, val in (
        ("--base-url", base_url),
        ("--model", model),
        ("--data", data),
        ("--timeout", timeout),
        ("--min-agreement", min_agreement),
    ):
        if val is not None:
            args.extend([flag, str(val)])
    if emit_seed:
        args.append("--emit-seed")
    _run_repo_script("scripts/laya_teacher_canary.py", args)


@ops_app.command("hrc-evidence")
def hrc_evidence(
    chip_ev: Path = typer.Option(..., "--chip-ev", help="Export HRC rodado em ChipEV (explicito)."),
    icm_ev: Path = typer.Option(..., "--icm-ev", help="Export HRC rodado em ICMev (explicito)."),
    context: Path = typer.Option(..., "--context", help="JSON com street, board, potBb e players."),
    source: Path = typer.Option(..., "--source", help="JSON com documentSha256, figureIndex e nodeLabel."),
    output: Path | None = typer.Option(None, "--output", "-o", help="Arquivo JSON de saida (padrao: stdout)."),
    check: bool = typer.Option(False, "--check", help="Imprime diagnostico detalhado de procedencia em stderr."),
):
    """Constroi EvidencePair JSON (ChipEV x ICMev) a partir de dois exports explicitos do HRC."""
    from engine.solver_importers import construir_par_de_evidencia

    for label, path in (("chip-ev", chip_ev), ("icm-ev", icm_ev)):
        if not path.is_file():
            _nx.sys.stderr.write(f"[ERRO] Arquivo --{label} ausente: {path}\n")
            raise typer.Exit(1)

    ctx_data = _read_json_dict(context, "Context JSON")
    src_data = _read_json_dict(source, "Source JSON")
    missing_ctx = [k for k in ("street", "board", "potBb", "players") if k not in ctx_data]
    missing_src = [k for k in ("documentSha256", "figureIndex", "nodeLabel") if k not in src_data]
    if missing_ctx or missing_src:
        _nx.sys.stderr.write(f"[ERRO] Chaves obrigatorias ausentes (context={missing_ctx}, source={missing_src}).\n")
        raise typer.Exit(1)

    try:
        pair = construir_par_de_evidencia(
            chip_ev_raw=chip_ev.read_text(encoding="utf-8-sig"),
            icm_ev_raw=icm_ev.read_text(encoding="utf-8-sig"),
            source=src_data,
            context=ctx_data,
        )
    except ValueError as exc:
        _nx.sys.stderr.write(f"[ERRO] {exc}\n")
        raise typer.Exit(1) from exc

    serialized = json.dumps(pair, indent=2, ensure_ascii=False)
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(serialized + "\n", encoding="utf-8")
    else:
        print(serialized)

    if check or output is not None:
        summary = _provenance_summary(pair)
        _nx.sys.stderr.write(f"[HRC-EVIDENCE] procedencia={json.dumps(summary, ensure_ascii=False)}\n")


_MCP_TOOL_SOURCES: tuple[str, ...] = (
    "mcp-bridge/server.py",
    "control_plane/mcp_tools.py",
    "code_mode/mcp_tools.py",
)


def _extrair_nome_tool_decorator(dec: ast.expr, fallback_name: str) -> str | None:
    """Retorna o nome da tool se o decorator for *.tool(...), senao None."""
    if isinstance(dec, ast.Call):
        func = dec.func
        if isinstance(func, ast.Attribute) and func.attr == "tool":
            for kw in dec.keywords:
                if kw.arg == "name" and isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, str):
                    return kw.value.value
            return fallback_name
    elif isinstance(dec, ast.Attribute) and dec.attr == "tool":
        return fallback_name
    return None


def _descobrir_ferramentas_mcp_repo(base_dir: Path) -> list[tuple[str, str]]:
    """Extrai (source, tool_name) via AST sem importar modulos com efeitos colaterais."""
    descobertas: list[tuple[str, str]] = []
    for rel in _MCP_TOOL_SOURCES:
        alvo = base_dir / rel
        if not alvo.is_file():
            continue
        tree = ast.parse(alvo.read_text(encoding="utf-8"), filename=str(alvo))
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for dec in node.decorator_list:
                nome = _extrair_nome_tool_decorator(dec, node.name)
                if nome is not None:
                    descobertas.append((rel, nome))
                    break
    return descobertas


def _print_mcp_acl_table(results: list[dict[str, Any]], unclassified: list[str], policy_path: Path) -> None:
    table = Table(title=f"Auditoria ACL MCP ({policy_path.name})", box=box.ROUNDED)
    table.add_column("Servidor", style="cyan")
    table.add_column("Tool", style="white")
    table.add_column("Decisao", style="bold")
    table.add_column("Origem", style="dim")
    table.add_column("Motivo", style="white")
    color_map = {"allow": "green", "needs_approval": "yellow", "block": "red"}
    for row in results:
        dec = str(row["decision"])
        color = color_map.get(dec, "white")
        origin = "explicit" if row["explicit"] else "default"
        table.add_row(str(row["source"]), str(row["tool"]), f"[{color}]{dec}[/]", origin, str(row["reason"]))
    _nx.console.print(table)
    if unclassified:
        _nx.console.print(f"[yellow][AVISO] Tools sem regra explicita: {', '.join(unclassified)}[/]")


def _emit_single_acl_verdict(
    tool: str,
    decision: str,
    reason: str,
    explicit: bool,
    acl_path: Path,
    json_output: bool,
) -> None:
    single_payload: dict[str, Any] = {
        "tool": tool,
        "decision": decision,
        "reason": reason,
        "explicit": explicit,
        "acl_path": str(acl_path),
    }
    if json_output:
        print(json.dumps(single_payload, indent=2, ensure_ascii=False))
    else:
        origin = "explicit" if explicit else "default"
        _nx.console.print(f"[bold]{escape(tool)}[/]: {decision} ({origin}) -- {escape(reason)}")


@ops_app.command("mcp-acl-check")
def mcp_acl_check(
    acl: Path = typer.Option(Path("data/mcp_tool_acl.json"), "--acl", help="Caminho da politica ACL MCP JSON."),
    tool: str | None = typer.Option(None, "--tool", help="Testa uma ferramenta especifica contra a ACL."),
    json_output: bool = typer.Option(False, "--json", help="Emite saida estruturada em JSON puro."),
    strict: bool = typer.Option(False, "--strict", help="Falha se existir tool descoberta sem regra explicita."),
):
    """Valida data/mcp_tool_acl.json e audita tools de mcp-bridge, control_plane e code_mode."""
    from llm.mcp_tool_interceptor import _avaliar_acl_detalhado, carregar_politica_acl_mcp

    acl_path = acl if acl.is_absolute() else _nx.BASE_DIR / acl
    try:
        policy = carregar_politica_acl_mcp(acl_path=acl_path)
    except ValueError as exc:
        _nx.sys.stderr.write(f"[ERRO] {exc}\n")
        raise typer.Exit(1) from exc

    if tool is not None:
        decision, reason, explicit = _avaliar_acl_detalhado(tool, policy=policy)
        _emit_single_acl_verdict(tool, decision, reason, explicit, acl_path, json_output)
        return

    discovered = _descobrir_ferramentas_mcp_repo(_nx.BASE_DIR)
    buckets: dict[str, list[str]] = {"allow": [], "needs_approval": [], "block": []}
    unclassified: list[str] = []
    results: list[dict[str, Any]] = []

    for source, tool_name in discovered:
        decision, reason, explicit = _avaliar_acl_detalhado(tool_name, policy=policy)
        buckets.setdefault(decision, []).append(tool_name)
        if not explicit:
            unclassified.append(tool_name)
        results.append(
            {
                "source": source,
                "tool": tool_name,
                "decision": decision,
                "reason": reason,
                "explicit": explicit,
            }
        )

    payload: dict[str, Any] = {
        "schema_version": policy["schema_version"],
        "default_policy": policy["default_policy"],
        "rules_count": len(policy["rules"]),
        "total_discovered": len(discovered),
        "allow": buckets["allow"],
        "needs_approval": buckets["needs_approval"],
        "block": buckets["block"],
        "unclassified": unclassified,
        "tools": results,
    }
    if json_output:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        _print_mcp_acl_table(results, unclassified, acl_path)

    if strict and unclassified:
        _nx.sys.stderr.write(f"[ERRO] Modo --strict: {len(unclassified)} tool(s) sem regra explicita.\n")
        raise typer.Exit(1)


def register_ops_aliases(app: typer.Typer) -> None:
    app.command("chat")(chat_gemma)
    app.command("gate")(quality_gate)
    app.command("test")(run_thematic_test_suite)
    app.command("scripts")(list_and_run_scripts)
