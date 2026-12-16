"""Comandos principais e paineis do dashboard para o Nexus CLI."""

from __future__ import annotations

import asyncio
import contextlib
from datetime import UTC, datetime
import json
import os
from pathlib import Path
import platform
import re
from typing import Any, NamedTuple

from rich import box
from rich.align import Align
from rich.console import Group
from rich.live import Live
from rich.markup import escape
from rich.panel import Panel
from rich.table import Table
import typer

from core.mcp_routing import apply_mcp_addon_routing
from core.schemas import Task
import scripts.cli.nexus as _nx

# ==========================================
# COMANDOS CORE: AUTONOMIA E TAREFAS
# ==========================================


@_nx.coro
async def add_task(
    description: list[str] = typer.Argument(..., help="Descricao bruta da tarefa a ser executada pela malha."),
    agent: str = typer.Option(
        "@dispatcher",
        "--agent",
        "-a",
        help="Roteamento explicito (ex: @chico, @implementor)",
    ),
    cortex_override: bool = typer.Option(
        False,
        "--cortex-override",
        help="Bypass da Antevisao Semantica (Forcar execucao)",
    ),
    read_only: bool = typer.Option(
        False,
        "--read-only",
        help="Tarefa de observacao/revisao: sem apply_god_mode, sem handoff, sem observers",
    ),
):
    """
    Enfileira uma nova diretriz no Orquestrador via DAL (Data Access Layer).

    Friccao Zero: Acesso atomico ao QueueManager (SQLite) sem instanciar novo shell.
    Garante ACID estrito.
    """
    desc_text = " ".join(description).strip()

    # Extracao Semantica SOTA de Agente diretamente do payload (Padrao Ouro)
    match = re.match(r"^(@[a-zA-Z0-9_-]+)", desc_text)
    if match:
        agent = match.group(1).lower().strip()
        desc_text = desc_text.replace(agent, "", 1).strip()

    if "\x00" in desc_text:
        _nx.console.print("[bold red][SEC CRITICO] Entropia de Null Byte bloqueada na membrana externa.[/]")
        raise typer.Exit(1)

    metadata: dict[str, dict | list | str | int | float | bool | None] = {}
    if cortex_override:
        rationale = typer.prompt("[SEC ALERTA] CORTEX OVERRIDE. Forneca a justificativa logica rigorosa")
        metadata["cortex_override"] = True
        metadata["cortex_override_rationale"] = rationale
        _nx.console.print(f"[bold red]CORTEX_OVERRIDE ativado. Bypass registrado: {rationale}[/]")

    # Seleciona os addons MCP por intencao no momento da entrada. Nenhum
    # servidor e iniciado aqui; o worker recebe apenas um plano auditavel e
    # lazy, que sera recalculado para cada subtask.
    metadata = apply_mcp_addon_routing(desc_text, metadata)
    if read_only:
        metadata["read_only"] = True

    # Friccao zero: Em vez de sub-processos ou requests falhos, inserimos direto na malha DAG.
    task_id = f"TASK-{datetime.now(UTC).strftime('%Y%m%d-%H%M%S-%f')}"
    new_task = Task(
        id=task_id,
        description=desc_text,
        status="pending",
        timestamp=datetime.now(UTC).isoformat(),
        agent=agent,
        metadata=metadata,
    )

    qm = _nx.QueueManager()
    try:
        await qm.add_task(new_task)
        _nx.console.print(
            f"[bold green][TAREFA ENFILEIRADA SOTA] ID: {task_id} -> {agent} (DAL Sincronizado e Blindado)[/]"
        )
    except Exception as e:
        _nx.logger.exception("Erro de ingestao SOTA DAL.")
        _nx.console.print(f"[bold red]Falha estrutural ao injetar no Kernel: {e}[/]")
    finally:
        await qm.close()


@_nx.coro
async def list_tasks(
    limit: int = typer.Option(5, "--limit", "-l", help="Numero de tarefas recentes"),
):
    """Lista as diretrizes mais recentes injetadas no Orquestrador."""
    db_path = _nx._resolve_tasks_db_path()
    if not db_path:
        _nx.console.print("[red]DAL Inativo ou Banco nao encontrado.[/]")
        return

    try:
        with contextlib.closing(_nx.sqlite3.connect(db_path)) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, agent, status, description FROM tasks ORDER BY timestamp DESC LIMIT ?",
                (limit,),
            )
            rows = cursor.fetchall()

            table = Table(title="[bold]DIRETRIZES RECENTES (SOTA v7.0)[/]")
            table.add_column("ID", style="cyan")
            table.add_column("AGENTE", style="magenta")
            table.add_column("STATUS", style="yellow")
            table.add_column("DESCRICAO", style="white")

            for row in rows:
                desc = row[3][:70] + "..." if len(row[3]) > 70 else row[3]
                table.add_row(row[0], row[1], row[2], desc)
            _nx.console.print(table)
    except _nx.sqlite3.Error as e:
        _nx.console.print(f"[bold red]Erro ao ler DAL: {e}[/]")


@_nx.coro
async def show_status():
    """Painel de Telemetria Hibrida do Sistema (Dashboard Dinamico)."""
    qm = _nx.QueueManager()
    try:
        with Live(console=_nx.console, refresh_per_second=2) as live:
            counts = await qm.get_task_counts()
            worker_alive = False
            for proc in _nx.psutil.process_iter(["pid", "cmdline"]):
                cmd_info = getattr(proc, "info", {}).get("cmdline")
                cmd_str = ""
                if isinstance(cmd_info, list):
                    cmd_str = " ".join(map(str, cmd_info))
                if _nx.WORKER_SCRIPT_NAME in cmd_str and _nx.WORKER_API_CMD in cmd_str:
                    worker_alive = True
                    break

            grid = Table.grid(expand=True, padding=(0, 2))
            grid.add_column(style="cyan", justify="right", width=25)
            grid.add_column()

            grid.add_row(
                "[CORE] Orquestrador",
                "[green]OPERANTE[/]" if worker_alive else "[red]OFFLINE[/]",
            )
            grid.add_row(
                "[DATA] Carga de Tarefas",
                f"[yellow]{counts.get('pending', 0)}[/] Pendentes | [magenta]{counts.get('running', 0)}[/] Rodando | [green]{counts.get('completed', 0)}[/] Concluidas",
            )

            panel = Panel(grid, title="[bold]STATUS VITAL SOTA v8.0 GOLD[/]", border_style="green")
            live.update(panel)
    except Exception as e:
        _nx.console.print(f"[bold red]Erro ao invocar telemetria DAL: {e}[/]")
    finally:
        await qm.close()


@_nx.coro
async def set_autonomy(
    mode: str = typer.Argument(..., help="Nivel de autonomia: stop, default, partial, full"),
):
    """Define o nivel de autonomia do ecossistema."""
    if mode not in ["stop", "default", "partial", "full", "sandbox"]:
        _nx.console.print(f"[bold red]Modo de autonomia invalido: {mode}[/]")
        raise typer.Exit(1)

    qm = _nx.QueueManager()
    try:
        await qm.set_system_state("autonomy_mode", mode)
        _nx.console.print(f"[bold green]Autonomia definida para: {mode}[/]")
    except Exception as e:
        _nx.console.print(f"[bold red]Erro ao definir autonomia no DAL: {e}[/]")
    finally:
        await qm.close()


VRAM_INFO_CACHE: dict[str, bool | None] = {"nvidia": False, "amd_native": False, "amd_rocm": None}

try:
    import pynvml  # type: ignore # pylint: disable=import-error

    pynvml.nvmlInit()  # type: ignore
    VRAM_INFO_CACHE["nvidia"] = True
except Exception:
    pynvml = None  # type: ignore

try:
    if _nx.sys.platform != "win32":
        import pyamdgpuinfo  # type: ignore # pylint: disable=import-error

        VRAM_INFO_CACHE["amd_native"] = True
    else:
        pyamdgpuinfo = None
except Exception:
    pyamdgpuinfo = None  # type: ignore


def _fetch_nvidia_vram() -> tuple[float, float, float] | None:
    if not VRAM_INFO_CACHE["nvidia"] or pynvml is None:
        return None
    try:
        handle = pynvml.nvmlDeviceGetHandleByIndex(0)  # type: ignore
        info = pynvml.nvmlDeviceGetMemoryInfo(handle)  # type: ignore
        return (info.used / info.total) * 100, info.used / (1024**3), info.total / (1024**3)
    except Exception:
        return None


def _fetch_amd_native_vram() -> tuple[float, float, float] | None:
    if not VRAM_INFO_CACHE["amd_native"] or pyamdgpuinfo is None:
        return None
    try:
        if pyamdgpuinfo.detect_gpus():
            gpu = pyamdgpuinfo.get_gpu(0)
            used_b = gpu.query_vram_usage()
            total_b = gpu.memory_info["vram_size"]
            if total_b > 0:
                return (used_b / total_b) * 100, used_b / (1024**3), total_b / (1024**3)
    except Exception:
        pass
    return None


def _fetch_amd_rocm_vram() -> tuple[float, float, float] | None:
    if VRAM_INFO_CACHE["amd_rocm"] is False:
        return None
    try:
        kwargs: dict[str, Any] = (
            {"creationflags": _nx.subprocess.CREATE_NO_WINDOW} if _nx.sys.platform == "win32" else {}
        )
        res = _nx.subprocess.run(
            ["rocm-smi", "--showmeminfo", "vram", "--json"], capture_output=True, text=True, check=True, **kwargs
        )
        VRAM_INFO_CACHE["amd_rocm"] = True
        for info in json.loads(res.stdout).values():
            if "VRAM Total Memory (B)" in info and "VRAM Total Used Memory (B)" in info:
                total_b = float(info["VRAM Total Memory (B)"])
                used_b = float(info["VRAM Total Used Memory (B)"])
                if total_b > 0:
                    return (used_b / total_b) * 100, used_b / (1024**3), total_b / (1024**3)
    except Exception:
        VRAM_INFO_CACHE["amd_rocm"] = False
    return None


_VRAM_PS_TTL_S = 2.0
_OLLAMA_HOST = "127.0.0.1"
_OLLAMA_PORT = 11434


def _vram_total_do_log_do_ollama() -> float | None:
    """Total de VRAM que o proprio Ollama declara enxergar, em GiB.

    O servidor escreve, ao subir, uma linha `msg="inference compute" ...
    total="8.0 GiB" available="7.2 GiB"`. E a fonte mais honesta do teto: nao e
    a capacidade nominal da placa, e o que o backend de fato pode usar.
    """
    if _nx._VRAM_TOTAL_VULKAN is not None:
        return _nx._VRAM_TOTAL_VULKAN or None

    log = Path(os.environ.get("LOCALAPPDATA", "")) / "Ollama" / "server.log"
    if not log.exists():
        _nx._VRAM_TOTAL_VULKAN = 0.0
        return None
    try:
        texto = log.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        _nx._VRAM_TOTAL_VULKAN = 0.0
        return None

    achado = None
    for m in re.finditer(r'msg="inference compute".*?total="([\d.]+)\s*([GM])iB"', texto):
        valor = float(m.group(1))
        achado = valor if m.group(2) == "G" else valor / 1024
    _nx._VRAM_TOTAL_VULKAN = achado or 0.0
    return achado


def _fetch_vulkan_ollama_vram() -> tuple[float, float, float] | None:
    """VRAM medida pelo backend que esta REALMENTE em uso nesta maquina.

    Os tres leitores acima cobrem NVIDIA (`pynvml`), AMD nativo
    (`pyamdgpuinfo`) e AMD via ROCm (`rocm-smi`). **Nenhum cobre Vulkan** -- e
    Vulkan e o backend do Ollama aqui, numa Radeon RX 570 (Polaris), que nao tem
    ROCm no Windows. Medido em 2026-08-28: os tres devolviam None, e
    `_get_vram_usage` convertia isso em `(None, 0.0, 0.0)`.

    Zero nao e desconhecido. Qualquer teto que consumisse esses numeros
    concluiria que a VRAM esta vazia e nunca reagiria -- exatamente o padrao
    desta base: o medidor reporta um valor plausivel sem estar ligado ao que
    mede.

    Aqui a ocupacao vem de `/api/ps`, que devolve `size_vram` por modelo
    carregado -- e a mesma grandeza com que o Ollama calcula a divisao CPU/GPU
    que ele mostra. Nao precisa de biblioteca de fornecedor nenhuma.

    Limite declarado: mede o que o OLLAMA ocupa, nao o consumo da placa inteira
    (desktop, navegador e outros processos ficam de fora). Para um teto de
    modelos e a grandeza certa; para consumo de dispositivo, nao e.
    """
    total = _nx._vram_total_do_log_do_ollama()
    if not total:
        return None

    agora = _nx.time.monotonic()
    cache = _nx._VRAM_PS_CACHE
    if cache is not None and agora - cache[0] < _VRAM_PS_TTL_S:
        usado = cache[1]
    else:
        conexao = None
        try:
            conexao = _nx.http.client.HTTPConnection(_OLLAMA_HOST, _OLLAMA_PORT, timeout=0.4)
            conexao.request("GET", "/api/ps")
            modelos = json.loads(conexao.getresponse().read()).get("models", [])
        # Servidor fora do ar e ausencia de dado, nao erro.
        except Exception:  # noqa: BLE001
            return None
        finally:
            if conexao is not None:
                with contextlib.suppress(Exception):
                    conexao.close()
        usado = sum(float(m.get("size_vram") or 0) for m in modelos) / (1024**3)
        _nx._VRAM_PS_CACHE = (agora, usado)

    return (usado / total) * 100, usado, total


def _get_vram_usage() -> tuple[float | None, float, float]:
    """Motor SOTA de Extracao VRAM O(1) - Nvidia, AMD nativo, ROCm e Vulkan.

    A ordem nao e arbitraria: as tres primeiras leem o DISPOSITIVO e valem para
    qualquer processo; a de Vulkan le o que o Ollama ocupa, que e um subconjunto.
    Ela entra por ultimo, como a unica que responde nesta maquina.
    """
    res = (
        _nx._fetch_nvidia_vram()
        or _nx._fetch_amd_native_vram()
        or _nx._fetch_amd_rocm_vram()
        or _nx._fetch_vulkan_ollama_vram()
    )
    return res if res else (None, 0.0, 0.0)


def _color_threshold(value: float, thresholds: tuple[float, float], reverse: bool = False) -> str:
    """Retorna cor verde, amarela ou vermelha com base em limites O(1)."""
    if reverse:
        if value >= thresholds[1]:
            return "#50fa7b"
        if value >= thresholds[0]:
            return "#f1fa8c"
        return "#ff5555"
    if value <= thresholds[0]:
        return "#50fa7b"
    if value <= thresholds[1]:
        return "#f1fa8c"
    return "#ff5555"


def _get_worker_alive_status() -> bool:
    """Auxiliar O(1) para checar o status do worker."""
    for proc in _nx.psutil.process_iter(["pid", "cmdline"]):
        try:
            cmd_info = getattr(proc, "info", {}).get("cmdline")
            cmd_str = " ".join(map(str, cmd_info)) if isinstance(cmd_info, list) else ""
            if _nx.WORKER_SCRIPT_NAME in cmd_str and _nx.WORKER_API_CMD in cmd_str:
                return True
        except (_nx.psutil.NoSuchProcess, _nx.psutil.AccessDenied, _nx.psutil.TimeoutExpired):
            continue
    return False


def _is_port_open(port: int, host: str = "127.0.0.1") -> bool:
    import socket

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.2)
            return s.connect_ex((host, port)) == 0
    except Exception:
        return False


def _build_system_status_panel() -> Panel:
    sys_table = Table.grid(expand=True, padding=(0, 1))
    sys_table.add_column(style=_nx.STYLE_BOLD_WHITE, justify="left", no_wrap=True, min_width=16)
    sys_table.add_column(overflow="fold")

    cpu_raw: Any = _nx.psutil.cpu_percent()
    cpu_val = float(cpu_raw) if isinstance(cpu_raw, (int, float)) else 0.0
    cpu_color = _color_threshold(cpu_val, (50, 85))

    mem = _nx.psutil.virtual_memory()
    mem_color = _color_threshold(mem.percent, (70, 90))

    swap = _nx.psutil.swap_memory()
    swap_color = _color_threshold(swap.percent, (60, 85))

    disk = _nx.psutil.disk_usage(str(_nx.BASE_DIR))
    disk_color = _color_threshold(disk.percent, (75, 90))

    vram_percent, vram_used, vram_total = _get_vram_usage()
    if vram_percent is not None:
        vram_color = _color_threshold(vram_percent, (75, 90))
        vram_str = f"[{vram_color}]{vram_percent:.1f}%[/] [dim #6272a4]({vram_used:.1f}G/{vram_total:.1f}G)[/]"
    else:
        vram_str = "[dim #6272a4]N/A (Vulkan/AMD Off)[/]"

    worker_alive = _get_worker_alive_status()

    boot_time = _nx.psutil.boot_time()
    uptime_seconds = _nx.time.time() - boot_time
    uptime_hours = uptime_seconds // 3600

    sys_table.add_row("Orquestrador", "[bold #50fa7b]ONLINE[/]" if worker_alive else "[bold #ff5555]OFFLINE[/]")
    sys_table.add_row("CPU Load", f"[{cpu_color}]{cpu_val:.1f}%[/]")
    sys_table.add_row(
        "RAM Usage",
        f"[{mem_color}]{mem.percent:.1f}%[/] [dim #6272a4]({mem.used / 1024**3:.1f}G/{mem.total / 1024**3:.1f}G)[/]",
    )
    sys_table.add_row("VRAM Usage", vram_str)
    sys_table.add_row(
        "SWAP / Cache", f"[{swap_color}]{swap.percent:.1f}%[/] [dim #6272a4]({swap.used / 1024**3:.1f}G)[/]"
    )
    sys_table.add_row(
        "Disk Usage", f"[{disk_color}]{disk.percent:.1f}%[/] [dim #6272a4]({disk.free / 1024**3:.1f}G livre)[/]"
    )
    sys_table.add_row("System Uptime", f"[bold #f1fa8c]{int(uptime_hours)}h {int((uptime_seconds % 3600) // 60)}m[/]")
    sys_table.add_row("OS Platform", f"[dim #6272a4]{platform.system()} {platform.release()}[/]")

    return Panel(
        sys_table, title="[bold #8be9fd]TELEMETRIA SOTA[/]", border_style="#6272a4", padding=(1, 2), box=box.ROUNDED
    )


def _build_task_status_panel(counts: dict) -> Panel:
    task_table = Table.grid(expand=True, padding=(0, 1))
    task_table.add_column(style=_nx.STYLE_BOLD_WHITE, justify="left", no_wrap=True, min_width=16)
    task_table.add_column(justify="right", overflow="fold")

    pending = counts.get("pending", 0)
    running = counts.get("running", 0)
    completed = counts.get("completed", 0)
    failed = counts.get("failed", 0)
    total = sum(counts.values())

    db_path = _nx._resolve_tasks_db_path()
    db_size_kb = (db_path.stat().st_size / 1024) if db_path and db_path.exists() else 0
    db_color = _color_threshold(db_size_kb, (10240, 51200))

    task_table.add_row("Pendentes", f"[bold #f1fa8c]{pending}[/]")
    task_table.add_row("Em Execucao", f"[bold #8be9fd]{running}[/]")
    task_table.add_row("Concluidas", f"[bold #50fa7b]{completed}[/]")
    task_table.add_row("Falhas", f"[bold #ff5555]{failed}[/]")
    task_table.add_row("Total na Malha", f"[bold #f8f8f2]{total}[/]")
    # Taxa DERIVADA das contagens; sem tarefa decidida nao ha taxa, e nao se inventa uma.
    decididas = completed + failed
    if decididas:
        taxa = completed / decididas * 100
        task_table.add_row("Taxa de Sucesso", f"[bold {_color_threshold(taxa, (70, 90), reverse=True)}]{taxa:.1f}%[/]")
    task_table.add_row("", "")
    task_table.add_row("Volume do DAL", f"[{db_color}]{db_size_kb:.1f} KB[/]")

    return Panel(
        task_table, title="[bold #ff79c6]ESTADO DO KERNEL[/]", border_style="#ff79c6", padding=(1, 2), box=box.ROUNDED
    )


# Servicos que o dashboard MEDE (porta aberta). Antes o painel exibia como fatos
# "Friccao Zero ATIVADO", "Quantum Metrics ATIVO", "Antevisao Sem. ONLINE" e
# "DAG Integrity SINC": literais sem medidor por tras -- o padrao que esta base
# ja reprovou em outros lugares (o medidor que reporta sem estar ligado ao que mede).
_DASH_SERVICES: tuple[tuple[str, int], ...] = (
    ("Ollama", 11434),
    ("Gemma Server", 17043),
    ("Backend API", 17042),
    ("Llama.cpp 1.0", 9931),
    ("Llama MoE :8080", 8080),
)


def _probe_services() -> dict[str, bool]:
    """Sonda as portas em paralelo: o custo do quadro e o da mais lenta, nao a soma."""
    from concurrent.futures import ThreadPoolExecutor

    with ThreadPoolExecutor(max_workers=len(_DASH_SERVICES)) as pool:
        abertas = list(pool.map(lambda s: _nx._is_port_open(s[1]), _DASH_SERVICES))
    return {nome: aberta for (nome, _), aberta in zip(_DASH_SERVICES, abertas, strict=True)}


def _build_metrics_panel() -> Panel:
    table = Table.grid(expand=True, padding=(0, 1))
    table.add_column(style=_nx.STYLE_BOLD_WHITE, justify="left", no_wrap=True, min_width=16)
    table.add_column(justify="right", overflow="fold")

    table.add_row("Autonomia (politica)", "[bold #bd93f9]W3 (GOD MODE)[/]")
    # Dizia "LanceDB (Hybrid)". O motor e ChromaDB: `memory_rag.py` usa
    # chromadb.PersistentClient com ONNXMiniLM_L6_V2, e `lancedb` nao esta
    # instalado neste ambiente. Medido em 2026-08-28.
    table.add_row("RAG Engine", "[bold #8be9fd]ChromaDB (ONNX MiniLM-L6-v2)[/]")
    table.add_row("CLI Version", "[bold #f8f8f2]v8.0 GOLD[/]")
    table.add_row("", "")
    estado = _probe_services()
    for nome, porta in _DASH_SERVICES:
        if estado[nome]:
            table.add_row(nome, f"[bold #50fa7b]ONLINE[/] [dim #6272a4]:{porta}[/]")
        else:
            table.add_row(nome, f"[dim #6272a4]standby :{porta}[/]")

    return Panel(
        table, title="[bold #bd93f9]SERVICOS & PARAMETROS[/]", border_style="#bd93f9", padding=(1, 2), box=box.ROUNDED
    )


def _adicionar_nota_painel(entry: dict, scores: list[float], distinct_sessions: set[str]) -> None:
    if entry.get("record_type") == "feedback" and entry.get("score") is not None:
        scores.append(float(entry["score"]))
        sess = entry.get("session_id")
        if sess:
            distinct_sessions.add(sess)


def _ler_notas_painel(ledger_path: Path, scores: list[float], distinct_sessions: set[str]) -> None:
    if ledger_path.exists():
        try:
            with open(ledger_path, encoding="utf-8") as f:
                for line in f:
                    line_str = line.strip()
                    if not line_str:
                        continue
                    entry = json.loads(line_str)
                    _adicionar_nota_painel(entry, scores, distinct_sessions)
        except Exception:
            pass


def _cor_deriva(direcao: str, expansao: str, estavel: str, retracao: str) -> str:
    if direcao == "EXPANSAO":
        return expansao
    if direcao == "ESTAVEL":
        return estavel
    return retracao


def _higienizar_sob_pressao() -> None:
    agir, motivo = _nx._pressao_justifica_higienizacao()
    if not agir:
        _nx.logger.info("[MEMORY-GUARD] Ciclo sem acao -- %s", motivo)
    else:
        antes = _nx._commit_charge_pct()
        _nx._execute_ram_cleanse(verbose=False)
        depois = _nx._commit_charge_pct()
        # O efeito e declarado em commit, e nao em `percent`: o
        # trim derruba `percent` mesmo quando nao liberou nada,
        # entao "melhorou" lido ali seria a acao se auto-elogiando.
        efeito = (
            f"{antes[0]:.1f}% -> {depois[0]:.1f}% ({depois[0] - antes[0]:+.1f} pontos)"
            if antes and depois
            else "nao medido"
        )
        _nx.logger.info("[MEMORY-GUARD] Higienizacao por %s. Commit %s", motivo, efeito)


def _contagem_antes_de_warning(texto: str) -> int:
    for ocorrencia in re.finditer("warning", texto, re.IGNORECASE):
        fim = ocorrencia.start()
        while fim > 0 and texto[fim - 1].isspace():
            fim -= 1
        if fim == ocorrencia.start():
            continue
        inicio = fim
        while inicio > 0 and texto[inicio - 1].isdecimal():
            inicio -= 1
        if inicio < fim:
            return int(texto[inicio:fim])
    return 0


def _warnings_da_fase(name: str, texto_unificado: str, linhas: list[str]) -> int:
    # Fallback semantico deterministico para ferramentas que nao emitem o banner nativo
    if "eslint" in name.lower() or "lint" in name.lower():
        warnings_count = _contagem_antes_de_warning(texto_unificado)
    elif "build" in name.lower() or "next" in name.lower():
        warn_lines = [
            line
            for line in linhas
            if re.search(r"\bwarn(?:ing)?\b", line, re.IGNORECASE)
            and not line.strip().startswith(("\u2713", "[OK]", "v"))
        ]
        warnings_count = len(warn_lines)
    else:
        warnings_count = 0
    return warnings_count


def _adicionar_nota_serie(
    entry: dict, conductor: str | None, scores: list[float], series_by_model: dict[str, list[float]]
) -> None:
    if entry.get("record_type") == "feedback" and entry.get("score") is not None:
        sc = float(entry["score"])
        cm = entry.get("conductor_model") or "unspecified"
        series_by_model.setdefault(cm, []).append(sc)
        if not conductor or cm == conductor:
            scores.append(sc)


def _ler_series_calibracao(
    ledger_path: Path, conductor: str | None, scores: list[float], series_by_model: dict[str, list[float]]
) -> None:
    with open(ledger_path, encoding="utf-8") as f:
        for line in f:
            line_str = line.strip()
            if not line_str:
                continue
            try:
                entry = json.loads(line_str)
                _adicionar_nota_serie(entry, conductor, scores, series_by_model)
            except Exception:
                continue


def _imprimir_calibracao_multimodelo(results: dict, horizon: int) -> None:
    table = Table(
        title=f"[bold #50fa7b]ESCALONAMENTO MULTIVARIADO TIMESFM - CALIBRACAO DE AGENTES (H={horizon})[/]",
        box=box.ROUNDED,
    )
    table.add_column("Modelo Condutor", style=_nx.STYLE_BOLD_CYAN)
    table.add_column("Amostras (N)", style=_nx.STYLE_WHITE, justify="right")
    table.add_column("Trajetoria Prevista", style=_nx.STYLE_BOLD_YELLOW, justify="center")
    table.add_column("Deriva/Sessao", style=_nx.STYLE_BOLD_MAGENTA, justify="right")
    table.add_column("Direcao", style=_nx.STYLE_BOLD_GREEN, justify="center")
    table.add_column("Risco Degradacao", style=_nx.STYLE_BOLD_RED, justify="right")
    table.add_column("Status", style=_nx.STYLE_WHITE, justify="center")

    for m_name, res in results.items():
        traj_str = ", ".join(f"{v:.2f}" for v in res.mean_trajectory) if res.mean_trajectory else "-"
        dir_color = _cor_deriva(res.drift_direction, "green", "yellow", "red")
        risk_color = "green" if not res.risk_of_degradation else "red"
        status_color = "green" if res.status == "PROJECTION_ACTIVE" else "yellow"

        table.add_row(
            m_name,
            str(res.history_points),
            traj_str,
            f"{res.drift_per_session:+.3f}",
            f"[{dir_color}]{res.drift_direction}[/]",
            f"[{risk_color}]{res.risk_of_degradation * 100:.1f}%[/]",
            f"[{status_color}]{res.status}[/]",
        )
    _nx.console.print(table)


def _status_previsao(m_val: float) -> str:
    if m_val >= 9.0:
        gate_status = "[bold green]EXCELENTE (>=9.0)[/]"
    elif m_val >= 8.5:
        gate_status = "[green]APROVADO (>=8.5)[/]"
    elif m_val >= 8.0:
        gate_status = "[yellow]ATENCAO (<8.5)[/]"
    else:
        gate_status = "[bold red]DEGRADADO (<8.0)[/]"
    return gate_status


def _imprimir_calibracao_unificada(res: Any, horizon: int) -> None:
    table = Table(
        title=f"[bold #50fa7b]PROJECAO TEMPORAL DE CALIBRACAO - GOOGLE TIMESFM ({res.intended_model or 'TimesFM'}) (H={horizon})[/]",
        box=box.ROUNDED,
    )
    table.add_column("Sessao Futura", style=_nx.STYLE_BOLD_CYAN, justify="center")
    table.add_column("Previsao Media", style=_nx.STYLE_BOLD_YELLOW, justify="right")
    table.add_column("Quantil 10% (Pior Caso)", style=_nx.STYLE_BOLD_RED, justify="right")
    table.add_column("Quantil 90% (Melhor Caso)", style=_nx.STYLE_BOLD_GREEN, justify="right")
    table.add_column("Limiar do Portao (8.5)", style=_nx.STYLE_WHITE, justify="center")

    for i in range(res.horizon_sessions):
        m_val = res.mean_trajectory[i] if i < len(res.mean_trajectory) else 0.0
        q10 = res.quantile_10[i] if i < len(res.quantile_10) else 0.0
        q90 = res.quantile_90[i] if i < len(res.quantile_90) else 0.0
        gate_status = _status_previsao(m_val)
        table.add_row(
            f"Sessao t+{i + 1}",
            f"{m_val:.2f}",
            f"{q10:.2f}",
            f"{q90:.2f}",
            gate_status,
        )

    _nx.console.print(table)

    drift_color = _cor_deriva(res.drift_direction, "green", "yellow", "red")
    if res.risk_of_degradation <= 0.05:
        risk_color = "green"
    elif res.risk_of_degradation <= 0.20:
        risk_color = "yellow"
    else:
        risk_color = "red"

    weights_tag = (
        "[bold green][Pesos Neurais Carregados][/]"
        if getattr(res, "weights_loaded", False)
        else "[dim][Backend Anal\u00edtico][/]"
    )
    summary_panel = Panel(
        f"[bold #50fa7b]* Amostras Analisadas:[/] [white]{res.history_points} sessoes registradas no ledger[/]\n"
        f"[bold #50fa7b]* Taxa de Deriva Temporal:[/] [{drift_color}]{res.drift_per_session:+.4f} pontos/sessao ({res.drift_direction})[/]\n"
        f"[bold #8be9fd]* Risco Estocastico de Degradacao (< 8.5):[/] [{risk_color}]{res.risk_of_degradation * 100:.1f}%[/]\n"
        f"[bold #bd93f9]* Modelo & Licenca:[/] [magenta]{res.model_used} ({res.license_tier})[/] {weights_tag}\n"
        f"[bold #f1fa8c]* Modelo Condutor:[/] [cyan]{res.conductor_model or 'Consolidado Geral (Multimodel Default)'}[/]\n"
        f"[dim #6272a4]* Dominio da Metrica:[/] [white]Escala estrita [0.0, 10.0] governada pelo Tier 0 (Raphael Vitoi)[/]",
        title="[bold #f1fa8c]DIAGNOSTICO QUANTITATIVO DO MOTOR TEMPORAL[/]",
        border_style="#50fa7b",
        box=box.ROUNDED,
    )
    _nx.console.print(summary_panel)


def _build_calibration_panel() -> Panel:
    """Painel Executivo de Calibracao de Agentes & Projecao Temporal TimesFM."""
    ledger_path = _nx.BASE_DIR / "reports" / "agent-calibration" / "feedback-ledger.jsonl"
    scores: list[float] = []
    distinct_sessions: set[str] = set()

    _ler_notas_painel(ledger_path, scores, distinct_sessions)

    table = Table.grid(expand=True, padding=(0, 2))
    table.add_column(style=_nx.STYLE_BOLD_WHITE, ratio=1)
    table.add_column(ratio=2)

    total_feedbacks = len(scores)
    total_sess = len(distinct_sessions)
    avg_score = (sum(scores) / total_feedbacks) if total_feedbacks > 0 else 0.0
    gate_status = (
        "[bold #50fa7b]ABERTO (Apto a Microcalibrar)[/]"
        if total_sess >= 3
        else f"[bold #f1fa8c]EM ACUMULACAO ({total_sess}/3 sessoes)[/]"
    )

    from engine.timesfm_engine import forecast_agent_calibration_trajectory

    if len(scores) >= 4:
        fc = forecast_agent_calibration_trajectory(scores, horizon_sessions=3)
        traj_str = " -> ".join(f"{v:.2f}" for v in fc.mean_trajectory)
        drift_color = _cor_deriva(fc.drift_direction, "#50fa7b", "#f1fa8c", "#ff5555")
        risk_color = "#50fa7b" if not fc.risk_of_degradation else "#ff5555"

        c1 = (
            f"[bold #8be9fd]Portao de Calibracao:[/] {gate_status}\n"
            f"[dim]Amostras:[/] [white]{total_feedbacks} notas[/] em [white]{total_sess} sessoes[/] | [dim]Media Recente:[/] [bold #50fa7b]{avg_score:.2f}/10[/]"
        )
        c2 = (
            f"[bold #bd93f9]Google TimesFM 2.0 (H=3):[/] [yellow]{traj_str}[/]\n"
            f"[dim]Deriva Temporal:[/] [{drift_color}]{fc.drift_per_session:+.3f} pts/sess ({fc.drift_direction})[/] | [dim]Risco Degradacao (<8.5):[/] [{risk_color}]{fc.risk_of_degradation * 100:.1f}%[/]"
        )
        table.add_row(c1, c2)
    else:
        c1 = (
            f"[bold #8be9fd]Portao de Calibracao:[/] {gate_status}\n"
            f"[dim]Amostras:[/] [white]{total_feedbacks} notas[/] em [white]{total_sess} sessoes[/]"
        )
        c2 = "[dim #6272a4]TimesFM: Aguardando historico minimo (4 amostras) para projecao temporal.[/]"
        table.add_row(c1, c2)

    return Panel(
        table,
        title="[bold #50fa7b]CALIBRACAO DE AGENTES & TIMESFM  [K][/]",
        border_style="#50fa7b",
        padding=(0, 2),
        box=box.ROUNDED,
    )


def _build_notifications_panel() -> Panel:
    """Painel Executivo de Notificacoes em Tempo Real & Recomendacoes Acionaveis."""
    from engine.dashboard_notifications import DashboardNotificationsEngine

    engine = DashboardNotificationsEngine(base_dir=_nx.BASE_DIR)
    report = engine.evaluate()

    grid = Table.grid(expand=True, padding=(0, 2))
    grid.add_column(ratio=1)
    grid.add_column(ratio=2)

    health_color = "#50fa7b" if "HOMEOSTASE" in report.health_status else "#f1fa8c"
    health_col = (
        f"[bold #50fa7b]Dream-RSI:[/] [white]{report.dream_trees_count} arvores[/] ([white]{report.dream_nodes_count} nos[/])\n"
        f"[bold #8be9fd]Token Headroom:[/] [white]{report.token_budget_consumed:,} / {report.token_budget_limit:,}[/] ([bold #50fa7b]+{report.token_headroom_percent:.1f}% livre[/])\n"
        f"[bold #bd93f9]Integridade Global:[/] [bold {health_color}]{report.health_status}[/]"
    )

    recs_lines: list[str] = []
    for rec in report.recommendations[:3]:
        if rec.urgency == "CRITICA":
            urg_color = "#ff5555"
        elif rec.urgency == "ALTA":
            urg_color = "#f1fa8c"
        else:
            urg_color = "#50fa7b"
        recs_lines.append(
            f"[bold {urg_color}][{rec.shortcut_key}][/] [bold white]{rec.action_name}:[/] {rec.description} [dim]({rec.impact})[/]"
        )
    recs_str = "\n".join(recs_lines) if recs_lines else "[dim #6272a4]Nenhuma recomendacao pendente.[/]"

    grid.add_row(health_col, recs_str)
    corpo: Any = grid if _nx.console.width >= 100 else Group(health_col, "", recs_str)

    return Panel(
        corpo,
        title="[bold #ff79c6]NOTIFICACOES, STATUS DINAMICO & RECOMENDACOES  [D] [T] [K][/]",
        border_style="#ff79c6",
        padding=(0, 2),
        box=box.ROUNDED,
    )


class _Atalho(NamedTuple):
    """Fonte UNICA dos atalhos: alimenta o rodape, o despacho e as teclas validas."""

    tecla: str
    grupo: str
    comando: str
    descricao: str
    argv: tuple[str, ...]
    destrutivo: bool = False


_GRP_OPERACOES = "OPERACOES"
_GRP_AGENTES = "AGENTES"
_GRP_ESTATISTICAS = "ESTATISTICAS"
_GRP_BANCO = "BANCO (DAL)"


_DASHBOARD_SHORTCUTS: tuple[_Atalho, ...] = (
    _Atalho("1", _GRP_OPERACOES, "ops worker", "Ligar Orquestrador", ("ops", "worker", "-f")),
    _Atalho("2", _GRP_OPERACOES, "ops watch", "Hot-reload / Vigilia", ("ops", "watch")),
    _Atalho("3", _GRP_OPERACOES, "ops sanitize", "Higiene SOTA", ("ops", "sanitize")),
    _Atalho("4", _GRP_OPERACOES, "ops quality-gate", "Validar Pipeline CI", ("ops", "quality-gate")),
    _Atalho("r", _GRP_OPERACOES, "ops optimize-ram", "Esvaziar e Otimizar RAM", ("ops", "optimize-ram")),
    _Atalho("m", _GRP_OPERACOES, "ops maintenance", "Manutencao Geral SOTA", ("ops", "maintenance")),
    _Atalho("a", _GRP_OPERACOES, "ops check-ascii", "Blindagem ASCII", ("ops", "check-ascii")),
    _Atalho("g", _GRP_OPERACOES, "ops start-gemma", "Servidor Gemma local", ("ops", "start-gemma", "-f")),
    _Atalho("i", _GRP_OPERACOES, "ops chat-gemma", "Chat Gemma interativo", ("ops", "chat-gemma")),
    _Atalho("5", _GRP_AGENTES, "agent handoff", "Sessao Web (Clipboard)", ("agent", "handoff")),
    _Atalho(
        "6",
        _GRP_AGENTES,
        "agent route",
        "Testar Roteamento",
        ("agent", "route", "Teste de roteamento do dashboard"),
    ),
    _Atalho(
        "d",
        _GRP_AGENTES,
        "agent dream-optimize",
        "Fase de Sonho (TimesFM 3.0)",
        ("agent", "dream-optimize", "--model", "3.0", "--research"),
    ),
    _Atalho("k", _GRP_AGENTES, "calib-forecast", "Calibracao & TimesFM", ("agent", "calibration-forecast")),
    _Atalho("p", _GRP_AGENTES, "triad status", "Triade (Exa/Stitch/Jules)", ("triad", "status")),
    _Atalho("t", _GRP_ESTATISTICAS, "stats timesfm", "Oraculo de Series Temporais", ("stats", "timesfm")),
    _Atalho("7", _GRP_ESTATISTICAS, "stats daily", "Status Diario", ("stats", "daily")),
    _Atalho("8", _GRP_ESTATISTICAS, "stats historian", "Motor Preditivo", ("stats", "historian")),
    _Atalho("s", _GRP_ESTATISTICAS, "status", "Status Vital", ("status",)),
    _Atalho("9", _GRP_BANCO, "db audit-dag", "Auditoria DAG", ("db", "audit-dag")),
    _Atalho("v", _GRP_BANCO, "db vacuum", "Otimizar DB (VACUUM)", ("db", "vacuum")),
    _Atalho("0", _GRP_BANCO, "db purge-orphans", "Limpar Orfas FAILED", ("db", "purge-orphans"), True),
    _Atalho("c", _GRP_BANCO, "db clear-pending", "Aniquilar Pendentes", ("db", "clear-pending", "--confirm"), True),
    _Atalho("f", _GRP_BANCO, "db clear-failed", "Aniquilar Falhas", ("db", "clear-failed", "--confirm"), True),
)
_ATALHOS_POR_TECLA: dict[str, _Atalho] = {a.tecla: a for a in _DASHBOARD_SHORTCUTS}
_COR_GRUPO: dict[str, str] = {
    _GRP_OPERACOES: "#50fa7b",
    _GRP_AGENTES: "#8be9fd",
    _GRP_ESTATISTICAS: "#bd93f9",
    _GRP_BANCO: "#f1fa8c",
}


def _build_footer_panel() -> Panel:
    """Rodape DERIVADO de _DASHBOARD_SHORTCUTS, com colunas que acompanham a largura do terminal."""
    largura = _nx.console.width
    if largura >= 110:
        n_cols = 3
    elif largura >= 72:
        n_cols = 2
    else:
        n_cols = 1

    grupos: dict[str, list[_Atalho]] = {}
    for atalho in _DASHBOARD_SHORTCUTS:
        grupos.setdefault(atalho.grupo, []).append(atalho)

    colunas: list[list[Table]] = [[] for _ in range(n_cols)]
    alturas = [0] * n_cols
    for nome, itens in grupos.items():
        bloco = Table.grid(padding=(0, 1))
        bloco.add_column(no_wrap=True)
        bloco.add_column()
        bloco.add_row("", f"[bold underline {_COR_GRUPO[nome]}]{nome}[/]")
        for a in itens:
            cor = "#ff5555" if a.destrutivo else _COR_GRUPO[nome]
            bloco.add_row(
                f"[{cor}]{escape('[' + a.tecla.upper() + ']')}[/]",
                f"[bold {cor}]nexus {a.comando}[/] [dim #6272a4]{a.descricao}[/]",
            )
        destino = alturas.index(min(alturas))
        colunas[destino].append(bloco)
        alturas[destino] += len(itens) + 2

    grade = Table.grid(expand=True, padding=(0, 2))
    for _ in range(n_cols):
        grade.add_column(ratio=1)
    grade.add_row(*[Group(*[parte for b in col for parte in (b, "")]) for col in colunas])

    legenda = Align.center(
        "[dim #f8f8f2]Pressione a [bold]TECLA[/] do atalho  |  [bold]Q[/] ou [bold]Ctrl+C[/] sai  |  "
        "[#ff5555]vermelho[/] = pede confirmacao[/]"
    )
    return Panel(
        Group(grade, legenda),
        title="[bold #50fa7b]COMANDOS CEO[/]",
        border_style="#50fa7b",
        box=box.ROUNDED,
    )


def _generate_dashboard_ui(counts: dict) -> Group:
    agora = datetime.now(UTC)
    cabecalho = (
        "[bold #ff79c6]NEXUS SOTA GOD MODE DASHBOARD v8.0 GOLD[/]\n"
        f"[#8be9fd]CEO: Raphael Vitoi[/] | [#f1fa8c]{agora:%Y-%m-%d %H:%M:%S} UTC[/]"
    )
    header = Panel(Align.center(cabecalho, vertical="middle"), style="#6272a4", box=box.ROUNDED)

    sistema = _build_system_status_panel()
    tarefas = _build_task_status_panel(counts)
    servicos = _build_metrics_panel()

    if _nx.console.width >= 110:
        # Largo: tres colunas lado a lado.
        col_table = Table.grid(expand=True, padding=(0, 2))
        for _ in range(3):
            col_table.add_column(ratio=1)
        col_table.add_row(sistema, tarefas, servicos)
        corpo: list[Any] = [col_table]
    else:
        # Estreito: empilha. Tres colunas a 80 colunas truncavam os valores com "...".
        corpo = [sistema, tarefas, servicos]

    return Group(
        header,
        *corpo,
        _build_notifications_panel(),
        _build_calibration_panel(),
        _build_footer_panel(),
    )


# Flag de modulo, e nao atributo pendurado na propria funcao. As duas formas do
# atributo sao reprovadas por ferramentas diferentes -- `setattr(f, "x", True)`
# pelo ruff (B010) e `f.x = True` pelo Pyright (reportFunctionMemberAccess) --
# e trocar uma pela outra so muda quem reclama. Estado de modulo mora no modulo.
_nx._TECLADO_INDISPONIVEL = False


def _get_key() -> str | None:
    # Degradava em silencio: qualquer excecao do msvcrt virava "nenhuma tecla",
    # para sempre, e o dashboard parecia travado sem nada explicar. Agora degrada
    # UMA vez, dizendo o motivo, e para de tentar. So ImportError e OSError sao
    # esperados (modulo ausente, processo sem console); o resto deve aparecer.
    if _nx.sys.platform != "win32" or _nx._TECLADO_INDISPONIVEL:
        return None
    try:
        import msvcrt

        if msvcrt.kbhit():
            return msvcrt.getch().decode("utf-8", errors="ignore").lower()
    except (ImportError, OSError) as e:
        _nx._TECLADO_INDISPONIVEL = True
        _nx.console.print(f"[yellow][AVISO] Atalhos de teclado indisponiveis ({e}). Use Ctrl+C para sair.[/]")
    return None


def _execute_shortcut(key: str) -> int | None:
    """Executa o atalho e DEVOLVE o codigo de saida (None = nada foi executado)."""
    if key == "q":
        return None
    atalho = _ATALHOS_POR_TECLA.get(key)
    if atalho is None:
        return None

    _nx.console.clear()
    _nx.console.print(
        f"[bold #ff79c6]=== EXECUTANDO ATALHO SOTA: {escape('[' + key.upper() + ']')} nexus {atalho.comando} ===[/]"
    )
    if atalho.destrutivo:
        resposta = _nx.console.input("[bold #ff5555]Acao DESTRUTIVA e irreversivel. Digite SIM para confirmar: [/]")
        if resposta.strip().upper() != "SIM":
            _nx.console.print("[yellow]Cancelado. Nada foi alterado.[/]")
            return None

    cmd = [_nx.sys.executable, __file__, *atalho.argv]
    inicio = _nx.time.perf_counter()
    try:
        codigo = getattr(_nx.subprocess.run(cmd, cwd=str(_nx.BASE_DIR), check=False), "returncode", None)
    except KeyboardInterrupt:
        _nx.console.print("\n[yellow]Atalho interrompido (Ctrl+C). Retornando ao dashboard.[/]")
        return 130
    duracao = _nx.time.perf_counter() - inicio
    if codigo == 0:
        _nx.console.print(f"\n[bold #50fa7b]{escape('[OK]')}[/] [dim]concluido em {duracao:.1f}s[/]")
    else:
        _nx.console.print(
            f"\n[bold #ff5555]{escape('[FALHA]')}[/] [dim]codigo de saida {codigo} apos {duracao:.1f}s[/]"
        )
    return codigo


async def _poll_for_action(live: Live, qm: _nx.QueueManager) -> str | None:
    counts = await qm.get_task_counts()
    live.update(_generate_dashboard_ui(counts))
    valid_keys = {a.tecla for a in _DASHBOARD_SHORTCUTS} | {"q"}
    for _ in range(50):
        await asyncio.sleep(0.1)
        key = _get_key()
        if key in valid_keys:
            return key
    return None


@_nx.coro
async def render_dashboard(
    once: bool = typer.Option(
        False,
        "--once",
        "-1",
        help="Gera um snapshot instantaneo estatico do Dashboard sem entrar no loop interativo.",
    ),
    notify: bool = typer.Option(
        False,
        "--notify",
        "-n",
        help="Exibe apenas o painel sintetizado de notificacoes e recomendacoes acionaveis para automacoes.",
    ),
):
    """Painel Executivo SOTA (CEO Level). Dinamico, Responsivo e Interativo."""
    if notify:
        _nx.console.print(_build_notifications_panel())
        return

    qm = _nx.QueueManager()
    # cpu_percent() sem leitura previa devolve 0.0: o primeiro quadro mostrava CPU zerada.
    _nx.psutil.cpu_percent(interval=None)

    try:
        if once:
            await asyncio.sleep(0.2)
            counts = await qm.get_task_counts()
            _nx.console.print(_generate_dashboard_ui(counts))
            return

        while True:
            action_to_run = None
            with Live(console=_nx.console, refresh_per_second=0.2, screen=True) as live:
                while not action_to_run:
                    action_to_run = await _poll_for_action(live, qm)

            if action_to_run == "q":
                _nx.console.print("[dim #6272a4]Dashboard SOTA encerrado com sucesso.[/]")
                break

            _execute_shortcut(action_to_run)
            _nx.console.input("\n[bold #8be9fd]Pressione ENTER para retornar ao Dashboard SOTA...[/]")

    except KeyboardInterrupt:
        pass
    except Exception as e:
        _nx.console.print(f"[bold #ff5555]Erro ao renderizar dashboard: {e}[/]")
    finally:
        await qm.close()


def search_rag(
    query: str = typer.Argument(..., help="Pergunta ou termo para buscar na Mente Coletiva"),
):
    """Realiza busca hibrida semantica no RAG do Orquestrador."""
    _nx.console.print(f"[cyan]Pesquisando na Mente Coletiva SOTA por: '{query}'...[/cyan]")
    rag_script = _nx.BASE_DIR / _nx.MEMORY_RAG_SCRIPT
    _nx.subprocess.run([_nx.sys.executable, str(rag_script), "query", query], cwd=str(_nx.BASE_DIR), check=True)


def graph_rag(
    query: str = typer.Argument("list", help="Foco conceitual, 'bootstrap-pmev', 'list' ou ID do no causal"),
):
    """Consulta e forja as relacoes do Grafo Causal (Knowledge Graph)."""
    from core.causal_graph import CausalGraphEngine

    engine = CausalGraphEngine()

    if query in ["bootstrap", "bootstrap-pmev", "init"]:
        count = engine.bootstrap_pmev_axioms()
        _nx.console.print(
            f"[bold green] Grafo Causal Primordial PMev forjado com sucesso! ({count} nos axiomicos indexados)[/]"
        )
        return

    if query == "list":
        nodes = engine.list_nodes()
        if not nodes:
            # Auto bootstrap se vazio
            engine.bootstrap_pmev_axioms()
            nodes = engine.list_nodes()

        table = Table(title=" GRAFO CAUSAL SOTA  NOS DE CONHECIMENTO & PMev", box=box.ROUNDED)
        table.add_column("ID", style=_nx.STYLE_BOLD_CYAN)
        table.add_column("Categoria", style=_nx.STYLE_BOLD_MAGENTA)
        table.add_column("Conceito / Axioma", style="white")
        table.add_column("Propriedades", style="dim")

        for n in nodes:
            table.add_row(n["id"], n["category"], n["label"], str(n["properties"]))
        _nx.console.print(table)
        return

    # Consulta direta a um no
    result = engine.query_node(query)
    if result and result.get("node"):
        node = result["node"]
        causes = result.get("causes", [])
        effects = result.get("effects", [])

        grid = Table.grid(expand=True, padding=(0, 2))
        grid.add_column(style=_nx.STYLE_WHITE, ratio=1)
        grid.add_column(ratio=2)

        causes_str = (
            "\n".join([f" [{c['relation']}] {c['label']} ({c['id']})" for c in causes])
            or "[dim]Nenhuma causa direta[/]"
        )
        effects_str = (
            "\n".join([f" [{e['relation']}] {e['label']} ({e['id']})" for e in effects])
            or "[dim]Nenhum efeito direto[/]"
        )

        grid.add_row("[bold cyan]Origens / Causas:[/]", causes_str)
        grid.add_row("[bold green]Impactos / Efeitos:[/]", effects_str)

        panel = Panel(
            grid,
            title=f"[bold gold1]CONCEITO: {node['label']} ({node['id']})  {node['category']}[/]",
            border_style="cyan",
            box=box.ROUNDED,
        )
        _nx.console.print(panel)
        return

    # Fallback para extracao via MemoryRAG
    _nx.console.print(f"[cyan]Forjando Grafo Causal dinamico para: '{query}'...[/cyan]")
    rag_script = _nx.BASE_DIR / _nx.MEMORY_RAG_SCRIPT
    _nx.subprocess.run([_nx.sys.executable, str(rag_script), "graph", query], cwd=str(_nx.BASE_DIR), check=True)


def sync_consciousness():
    """Sincroniza a Mente Coletiva (RAG) com a producao tecnica e teorica atual."""
    _nx.console.print("[bold cyan]=== [SINCRONIZACAO DE CONSCIENCIA SOTA] ===[/]")
    try:
        # Tenta disparar o script PowerShell de workflow caso disponivel, senao vai via Python direto
        ps_workflow = _nx.BASE_DIR / "scripts" / "sota_workflows" / "sync_consciousness.ps1"
        if ps_workflow.exists() and platform.system() == "Windows":
            _nx.console.print("[dim]Acionando Workflow via PowerShell...[/]")
            _nx.subprocess.run(
                ["pwsh.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ps_workflow)],
                check=True,
            )
        else:
            rag_script = _nx.BASE_DIR / _nx.MEMORY_RAG_SCRIPT
            _nx.console.print(f"[dim]Iniciando ingestao direta em: {rag_script.name}[/]")
            _nx.subprocess.run([_nx.sys.executable, str(rag_script), "ingest"], cwd=str(_nx.BASE_DIR), check=True)
            _nx.console.print("\n[bold green][SUCCESS] Consciencia Harmonizada. Mente Coletiva atualizada![/]")
    except Exception as e:
        _nx.console.print(f"\n[bold red][FAIL] Colapso na sincronizacao: {e}[/]")
        raise typer.Exit(code=1)


def cli_translate(
    text: str = typer.Argument("", help="Texto para traducao/normalizacao via TranslateGemma 4B"),
    tgt: str = typer.Option("pt-BR", "--tgt", "-t", help="Idioma destino (ex: pt-BR, en, es, ja)"),
    src: str = typer.Option("auto", "--src", "-s", help="Idioma origem (default: auto)"),
    domain: str = typer.Option("poker", "--domain", "-d", help="Dominio semantico (poker, tech, general)"),
    image: Path | None = typer.Option(None, "--image", "-i", help="Imagem/screenshot opcional para traducao visual"),
    local_only: bool = typer.Option(False, "--local-only", help="Bloqueia failover cloud e usa apenas Ollama local"),
    json_out: bool = typer.Option(False, "--json", help=_nx.HELP_JSON_OUTPUT),
) -> None:
    """Traduz texto ou captura de tela localmente via TranslateGemma 4B ($0.00 cloud)."""
    from llm.translategemma import translate_image, translate_text

    if domain not in ("general", "poker", "tech"):
        _nx.console.print("[bold red]Dominio invalido. Use: general, poker ou tech.[/]")
        raise typer.Exit(code=2)
    if image is not None:
        if not image.is_file():
            _nx.console.print(f"[bold red]Arquivo de imagem nao encontrado:[/] {image}")
            raise typer.Exit(code=2)
        res = translate_image(
            image,
            target_lang=tgt,
            source_lang="en" if src == "auto" else src,
            domain=domain,  # type: ignore[arg-type]
            allow_cloud_fallback=not local_only,
        )
    else:
        if not text.strip():
            _nx.console.print("[bold red]Informe um texto ou passe --image <caminho>.[/]")
            raise typer.Exit(code=2)
        res = translate_text(
            text,
            target_lang=tgt,
            source_lang=src,
            domain=domain,  # type: ignore[arg-type]
            allow_cloud_fallback=not local_only,
        )

    if json_out:
        print(json.dumps(res.to_dict(), ensure_ascii=False, indent=2))
        if res.error:
            raise typer.Exit(code=1)
        return

    if res.error:
        _nx.console.print(f"[bold red]Erro TranslateGemma:[/] {escape(res.error)}")
        raise typer.Exit(code=1)

    _nx.console.print(
        Panel(
            escape(res.text),
            title=f"TranslateGemma ({res.source_lang} -> {res.target_lang} | {res.latency_ms:.0f}ms)",
            border_style="cyan",
        )
    )


def register_core_commands(app: typer.Typer) -> None:
    app.command("task")(add_task)
    app.command("list")(list_tasks)
    app.command("status")(show_status)
    app.command("autonomy")(set_autonomy)
    app.command("dashboard")(render_dashboard)
    app.command("search")(search_rag)
    app.command("graph")(graph_rag)
    app.command("sync-consciousness")(sync_consciousness)
    app.command("translate")(cli_translate)
