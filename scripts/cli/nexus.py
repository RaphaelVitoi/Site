#!/usr/bin/env python3
# pylint: disable=import-outside-toplevel, invalid-name, too-many-lines
"""
NEXUS ORCHESTRATOR - Membrana Cognitiva SOTA (God Mode W3)
Versao: v7.0 GOLD (Typer, Async, Zero I/O Friccao)
"""

import asyncio
from functools import wraps
import http.client  # pyright: ignore[reportUnusedImport]  # Record-Id: registro-2026-10-19-saneamento-linters-markdown-e-conformidade-tipagem
from pathlib import Path
import re
import shlex
import shutil
import sqlite3
import subprocess  # nosec # noqa: S404
import sys
import time

from loguru import logger
import psutil
from rich.console import Console
import typer

# Integracao Direta com o Kernel (Bypass de Subprocessos)
BASE_DIR = Path(__file__).resolve().parent.parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.append(str(BASE_DIR))

# pylint: disable=wrong-import-position
from database.queue_manager import QueueManager  # noqa: E402
from utils.env_loader import load_env  # noqa: E402

# pylint: enable=wrong-import-position


load_env()

# Nexus Zone: Centralized Volatility (SOTA v7.0 GOLD)
NEXUS_ZONE = BASE_DIR / "temp" / "nexus_zone"
NEXUS_ZONE_LOGS = NEXUS_ZONE / "logs"
NEXUS_ZONE_CACHE = NEXUS_ZONE / "cache"

for d in [NEXUS_ZONE_LOGS, NEXUS_ZONE_CACHE]:
    d.mkdir(parents=True, exist_ok=True)

# Configuracao Loguru (Solo Console + Nexus Zone Backup)
logger.remove()
logger.add(sys.stderr, level="WARNING")
logger.add(
    NEXUS_ZONE_LOGS / "nexus_telemetry.log",
    rotation="10 MB",
    retention="7 days",
    level="INFO",
    encoding="ascii",
    errors="backslashreplace",
    enqueue=True,  # SOTA: Offload I/O para fila de background (Zero Block na Thread Principal)
    backtrace=False,  # SOTA: Impede a retencao do AST e frames locais na RAM
    diagnose=False,  # SOTA: Erradica o vazamento massivo de variaveis (Prompts/Contextos) em excecoes
)

console = Console()

app = typer.Typer(
    name="nexus",
    help="[bold cyan]NEXUS ORCHESTRATOR[/] - Membrana Cognitiva SOTA (v8.0 GOLD)",
    no_args_is_help=True,
    rich_markup_mode="rich",
)
MARKUP_BOLD_CYAN = "[bold cyan]"
STYLE_BOLD_CYAN = "bold cyan"
STYLE_BOLD_MAGENTA = "bold magenta"
STYLE_WHITE = "bold white"
DIR_CEREBRO_NAME = ".cerebro"
GLOBAL_INSTRUCTIONS_NAME = "GLOBAL_INSTRUCTIONS.md"
ARCHITECTURAL_INVARIANTS_NAME = "ARCHITECTURAL_INVARIANTS.md"

DIR_CLAUDE_NAME = ".claude"
DIR_CLAUDE = BASE_DIR / DIR_CLAUDE_NAME
DIR_VENV_NAME = ".venv"

#  Constantes do Orquestrador SOTA
WORKER_SCRIPT_NAME = "task_executor.py"
WORKER_SCRIPT_PATH = BASE_DIR / WORKER_SCRIPT_NAME
WORKER_API_CMD = "worker-api"
MEMORY_RAG_SCRIPT = "memory_rag.py"

TIMESFM_20_500M_KEY = "timesfm-2.0-500m"
TIMESFM_25_200M_KEY = "timesfm-2.5-200m"
TIMESFM_30_330M_KEY = "timesfm-3.0-330m"
HELP_JSON_OUTPUT = "Emitir payload JSON puro"
HELP_USE_WEIGHTS = "Usar pesos neurais pre-treinados locais"
COL_PASSO_FUTURO = "Passo Futuro"
COL_QUANTIL_10 = "Quantil 10%"
COL_QUANTIL_90 = "Quantil 90%"

STYLE_BOLD_WHITE = "bold #f8f8f2"
STYLE_BOLD_YELLOW = "bold yellow"
STYLE_BOLD_RED = "bold red"
STYLE_BOLD_GREEN = "bold green"
STATUS_PASS = "[green]PASS[/]"  # noqa: S105
STATUS_FAIL = "[red]FAIL[/]"
MSG_SEM_MEDIDOR = "sem medidor"
TRI_STATE_GUARD_BANNER = "[bold green] Tri-State Guard:[/] [green]SUCESSO (0E/0W)[/] | [yellow]FRAGIL (0E/1-2W)[/] | [red]FALHOU (>=1E ou >=3W)[/]\n"
TRI_STATE_SCRIPTS_BANNER = "[bold green] Tri-State Guard para Scripts:[/] [green]SUCESSO (0E/0W)[/] | [yellow]FRAGIL (0E/1-2W)[/] | [red]FALHOU (>=1E ou >=3W)[/]\n"

_CMD_PREFIX_PYTHON = "python "
_CMD_PREFIX_PWSH = "pwsh "
_CMD_PREFIX_NODE = "node "
_TECLADO_INDISPONIVEL: bool = False
_VRAM_TOTAL_VULKAN: float | None = None
_VRAM_PS_CACHE: tuple[float, float] | None = None
_PISO_PREDITIVO_COMMIT_PCT = 75.0
TETOS_PADRAO = BASE_DIR / "data" / "TETOS_DE_MEMORIA.json"


def _comando_para_argv(cmd_str: str) -> list[str] | None:
    """Converte o comando de catalogo versionado em argv, sem shell.

    Devolve None para qualquer formato fora dos prefixos conhecidos --
    fail-closed: um comando novo no catalogo nao escapa para o shell por
    omissao. Substitui o `shell=True` cuja divida estava declarada no
    registro-2026-08-29-shell-true-nos-catalogos (quitada na Fase 3 da
    auditoria SOTA): a string vinha de JSON versionado, mas argv elimina a
    classe inteira de injecao por metacaractere.
    """
    cmd = cmd_str.strip()
    for prefixo in (_CMD_PREFIX_PYTHON, _CMD_PREFIX_PWSH, _CMD_PREFIX_NODE):
        if not cmd.startswith(prefixo):
            continue
        if prefixo == _CMD_PREFIX_PYTHON:
            binario = sys.executable
        elif prefixo == _CMD_PREFIX_PWSH:
            binario = shutil.which("pwsh") or shutil.which("powershell") or "powershell"
        else:
            binario = shutil.which("node") or "node"
        return [binario, *shlex.split(cmd[len(prefixo) :], posix=True)]
    return None


# Nao reintroduzir aqui as constantes do Tri-State Guard (MSG_WARNINGS_SOTA,
# STATUS_TRI_STATE_*, FOOTER_DIVIDER_CYAN, PREFIX_*). Existiram sem consumidor
# -- medido em 2026-08-27: uma ocorrencia cada, a propria definicao -- e
# MSG_WARNINGS_SOTA congelava " Total de Warnings: 0" como LITERAL. A fonte
# viva dessa linha e tests/conftest.py, que a DERIVA de len(warnings_list)
# alimentado pelo hook pytest_warning_recorded. Se o guard vier para o CLI,
# ele deve ler daquela contagem, nunca reescrever o texto dela.

_RE_WARNINGS_DECLARADOS = re.compile(r"Total de Warnings:\s*(\d+)")


def _warnings_declarados(saida: str) -> int | None:
    """Contagem de warnings que a propria fase declarou. None = a fase nao declarou.

    Distinguir "declarou zero" de "nao declarou nada" e o ponto inteiro desta
    funcao. Assumir zero para quem nao fala foi exatamente o defeito que ela
    existe para extinguir.
    """
    achados = _RE_WARNINGS_DECLARADOS.findall(saida or "")
    return int(achados[-1]) if achados else None


def _imprimir_resumo_tri_state(
    titulo: str,
    erros: int,
    warnings_por_fase: dict[str, int | None],
    homeostase: str,
) -> str:
    """Resumo DERIVADO do que as fases reportaram. Nenhum numero aqui e literal.

    Substitui quatro blocos que imprimiam a contagem como zero fixo. Um deles
    era o do QUALITY GATE, que roda scripts/ops/cwv_gate.ps1 -- e esse script
    declara 2 warnings e sai 0 (amarelo nao bloqueia, por desenho do
    POSTULADO-001). O resumo afirmava zero mesmo assim, o que tornava o estado
    FRAGIL inalcancavel e o tri-state um bi-state: ou estourava, ou dizia
    SUCESSO VERDE. Medido nos dois lados em 2026-08-27.

    Quando uma fase nao declara contagem, o total vira PISO e nao teto, e isso
    e dito em voz alta em vez de ser arredondado para zero.
    """
    declarados = [v for v in warnings_por_fase.values() if v is not None]
    mudas = [nome for nome, v in warnings_por_fase.items() if v is None]
    total_w = sum(declarados)

    if erros > 0 or total_w >= 3:
        tri_state, cor = "FALHOU (VERMELHO)", STYLE_BOLD_RED
    elif total_w > 0:
        tri_state, cor = "FRAGIL (AMARELO)", STYLE_BOLD_YELLOW
    else:
        tri_state, cor = "SUCESSO (VERDE)", STYLE_BOLD_GREEN

    console.print("\n" + "=" * 80)
    console.print(f"[bold cyan]===== SOTA QUALITY & INTEGRITY GUARD  PROTOCOLO CHICO v8.0 GOLD ({titulo}) =====[/]")
    console.print(f" Total de Erros:    {erros} (Teto Maximo Permitido: 0 | Peso: CRITICO)")
    console.print(
        f" Total de Warnings: {total_w} (Teto Maximo Permitido: 2 | Tolerancia: 0 para SUCESSO)"
        f" [declarado por {len(declarados)} de {len(warnings_por_fase)} fase(s)]"
    )
    console.print(f"[{cor}] Status da Bateria: [{tri_state}][/]")
    if mudas:
        amostra = ", ".join(mudas[:3]) + ("..." if len(mudas) > 3 else "")
        console.print(
            f"[yellow] PISO, NAO TETO:    {len(mudas)} fase(s) nao declaram contagem ({amostra}). "
            f"O total acima e um piso.[/]"
        )
    if erros == 0 and total_w == 0 and not mudas:
        console.print(f"[bold green] Homeostase Total:  {homeostase}[/]")
    console.print(MARKUP_BOLD_CYAN + "=" * 80 + "[/]\n")
    return tri_state


#  Utils de Runtime
def coro(f):
    """Wrapper letal para permitir injecao direta de tarefas async no Typer."""

    @wraps(f)
    def wrapper(*args, **kwargs):
        return asyncio.run(f(*args, **kwargs))

    return wrapper


@app.callback()
def main():
    """Nexus CLI: Gateway de Soberania Cognitiva."""
    # SOTA Hygiene Trigger (Silent Execution)
    script_path = BASE_DIR / "scripts/maintenance/hygiene.py"
    if script_path.exists():
        # Execucao em background ou silenciosa O(n) sobre a Nexus Zone
        subprocess.Popen(
            [sys.executable, str(script_path)],
            cwd=str(BASE_DIR),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        # Best-effort por desenho: roda a cada invocacao do CLI, entao gritar no
        # console seria ruido em cada comando. Mas sumir sem deixar rastro nao e
        # opcao -- o gatilho pararia de existir sem ninguem notar. Vai para o log.
        logger.warning(f"[HIGIENE] Gatilho silencioso NAO executado: {script_path} ausente.")


# ==========================================
# REGISTRO MODULAR DE SUBCOMANDOS (ONDA 1A)
# ==========================================

if __name__ == "__main__":
    sys.modules.setdefault("scripts.cli.nexus", sys.modules[__name__])

from scripts.cli.commands.agent_audit_routine import (  # noqa: E402
    _coletar_fontes_handoff,
    _reportar_handoff,
    agent_app,
    audit_app,
    execute_clippy_copy,
    execute_handoff,
    register_agent_audit_routine,
    routine_app,
    voice_app,
)
from scripts.cli.commands.antigravity import antigravity_app  # noqa: E402
from scripts.cli.commands.control_and_code_mode import code_mode_app, control_plane_app  # noqa: E402
from scripts.cli.commands.core import (  # noqa: E402
    _build_calibration_panel,
    _build_footer_panel,
    _build_metrics_panel,
    _build_notifications_panel,
    _build_system_status_panel,
    _build_task_status_panel,
    _execute_shortcut,
    _fetch_amd_native_vram,
    _fetch_amd_rocm_vram,
    _fetch_nvidia_vram,
    _fetch_vulkan_ollama_vram,
    _generate_dashboard_ui,
    _get_key,
    _get_vram_usage,
    _higienizar_sob_pressao,
    _imprimir_calibracao_multimodelo,
    _imprimir_calibracao_unificada,
    _is_port_open,
    _ler_notas_painel,
    _ler_series_calibracao,
    _vram_total_do_log_do_ollama,
    _warnings_da_fase,
    register_core_commands,
)
from scripts.cli.commands.db_stats import (  # noqa: E402
    _extract_dependencies,
    _resolve_tasks_db_path,
    db_app,
    stats_app,
    vacuum_db,
)
from scripts.cli.commands.ops import (  # noqa: E402
    _agir_por_camada,
    _commit_charge_pct,
    _ensure_active_model,
    _executar_bloco_operacoes,
    _executar_ciclo_guard,
    _execute_ram_cleanse,
    _execute_step,
    _intervalo_adaptativo,
    _ler_tetos,
    _mais_pressionada,
    _medir_pressao,
    _pressao_justifica_higienizacao,
    _read_stream_and_log,
    _render_operations_catalog,
    _resolver_targets_operacao,
    _resumo_da_leitura,
    ops_app,
    optimize_ram,
    register_ops_aliases,
    run_hygiene,
    sanitize_system,
    start_gemma,
)
from scripts.cli.commands.timesfm import timesfm_app  # noqa: E402
from scripts.cli.commands.web_triad import triad_app, web_app  # noqa: E402

__all__ = [
    "QueueManager",
    "_PISO_PREDITIVO_COMMIT_PCT",
    "_VRAM_PS_CACHE",
    "_VRAM_TOTAL_VULKAN",
    "_agir_por_camada",
    "_build_calibration_panel",
    "_build_footer_panel",
    "_build_metrics_panel",
    "_build_notifications_panel",
    "_build_system_status_panel",
    "_build_task_status_panel",
    "_coletar_fontes_handoff",
    "_commit_charge_pct",
    "_ensure_active_model",
    "_executar_bloco_operacoes",
    "_executar_ciclo_guard",
    "_execute_ram_cleanse",
    "_execute_shortcut",
    "_execute_step",
    "_extract_dependencies",
    "_fetch_amd_native_vram",
    "_fetch_amd_rocm_vram",
    "_fetch_nvidia_vram",
    "_fetch_vulkan_ollama_vram",
    "_generate_dashboard_ui",
    "_get_key",
    "_get_vram_usage",
    "_higienizar_sob_pressao",
    "_imprimir_calibracao_multimodelo",
    "_imprimir_calibracao_unificada",
    "_intervalo_adaptativo",
    "_is_port_open",
    "_ler_notas_painel",
    "_ler_series_calibracao",
    "_ler_tetos",
    "_mais_pressionada",
    "_medir_pressao",
    "_pressao_justifica_higienizacao",
    "_read_stream_and_log",
    "_render_operations_catalog",
    "_reportar_handoff",
    "_resolve_tasks_db_path",
    "_resolver_targets_operacao",
    "_resumo_da_leitura",
    "_vram_total_do_log_do_ollama",
    "_warnings_da_fase",
    "agent_app",
    "antigravity_app",
    "app",
    "asyncio",
    "audit_app",
    "code_mode_app",
    "control_plane_app",
    "db_app",
    "execute_clippy_copy",
    "execute_handoff",
    "http",
    "ops_app",
    "optimize_ram",
    "psutil",
    "routine_app",
    "run_hygiene",
    "sanitize_system",
    "sqlite3",
    "start_gemma",
    "stats_app",
    "subprocess",
    "sys",
    "time",
    "timesfm_app",
    "triad_app",
    "vacuum_db",
    "voice_app",
    "web_app",
]

register_core_commands(app)
register_ops_aliases(app)
register_agent_audit_routine(app, ops_app)

app.add_typer(ops_app)
app.add_typer(agent_app)
app.add_typer(voice_app)
app.add_typer(audit_app)
app.add_typer(routine_app)
app.add_typer(db_app)
app.add_typer(stats_app)
app.add_typer(timesfm_app)
app.add_typer(control_plane_app)
app.add_typer(code_mode_app)
app.add_typer(triad_app, name="triad")
app.add_typer(web_app, name="web")
app.add_typer(antigravity_app, name="antigravity")


# ==========================================
# ENTRYPOINT TYPER
# ==========================================

if __name__ == "__main__":
    app()
