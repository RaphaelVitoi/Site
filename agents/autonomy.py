"""
Governanca de Autonomia do Sistema -- Tetralogia VITOI 3.2.
Controla o nivel de agencia do sistema: stop, default, partial, full.
"""

import ast
import asyncio
import contextlib
import json
import logging
import os
from pathlib import Path
import re
import shlex
import shutil
import sys
import time

import aiofiles

from database.queue_manager import QueueManager

logger = logging.getLogger(__name__)

# TETRALOGIA DE GOVERNANCA VITOI 3.2
# W0 (stop) \u2282 W1 (default) \u2282 W2 (partial - Tier 3)
# \u2282 W2.5 (full_restricted - Tier 2) \u2282 W3 (full - Tier 1)
VALID_AUTONOMY_MODES = {"stop", "default", "partial", "full", "sandbox"}
AUTONOMY_CONFIG_FILENAME = "autonomy.json"

# S1192 (2026-12-07). Estes nomes aparecem na lista de kernel protegido e nos
# adaptadores por especialista. Uma fonte por componente evita que as duas
# politicas divijam calado -- divergencia ali e brecha de escrita, nao estetica.
CLAUDE_DIR = ".claude"
CONFTEST_FILENAME = "conftest.py"
PYPROJECT_FILENAME = "pyproject.toml"
REQUIREMENTS_FILENAME = "requirements.txt"

# BK-02 (auditoria 2026-09-16). A lista anterior era comparada por SUBSTRING do
# caminho absoluto e protegia `autonomy.py`, mas nao `autonomy.json` -- o arquivo
# que define `god_mode_agents` e `sandbox_default`. Tambem deixava gravaveis as
# superficies que EXECUTAM codigo depois: hook de commit, hooks e settings do
# Claude Code, tasks do VS Code, workflows de CI, conftest do pytest e manifestos
# cujos scripts rodam na instalacao. Resposta de LLM carrega conteudo web e RAG,
# entao escrita nessas superficies e injecao de prompt promovida a execucao.
#
# A comparacao agora e por COMPONENTE de caminho relativo a raiz, sem diferenciar
# caixa: `scripts` protege o diretorio `scripts/`, e nao `frontend/src/scripts_x`.
PROTECTED_DIR_COMPONENTS = frozenset(
    {".git", ".venv", "scripts", ".husky", CLAUDE_DIR, ".vscode", ".github", ".secrets", "node_modules"}
)
PROTECTED_FILE_NAMES = frozenset(
    {
        "task_executor.py",
        "do.ps1",
        "_env.ps1",
        "autonomy.py",
        "context_builder.py",
        "execution.py",
        "orchestrator.py",
        "routing.py",
        AUTONOMY_CONFIG_FILENAME,
        CONFTEST_FILENAME,
        "package.json",
        PYPROJECT_FILENAME,
        REQUIREMENTS_FILENAME,
        "setup.py",
        "setup.cfg",
        ".gitattributes",
        ".gitmodules",
    }
)


def is_protected_kernel_path(target_path: Path, base_path: Path) -> bool:
    """Diz se o destino toca superficie de kernel ou de execucao, por componente de caminho."""
    try:
        relative = target_path.relative_to(base_path)
    except ValueError:
        return True
    # O Windows descarta ponto e espaco finais ao criar o arquivo: `autonomy.json.`
    # vira `autonomy.json`. `resolve()` so normaliza isso quando o arquivo ja existe,
    # entao a comparacao normaliza por conta propria (achado da security-review).
    parts = [p.rstrip(". ").lower() for p in relative.parts]
    if not parts:
        return True
    if any(p in PROTECTED_DIR_COMPONENTS for p in parts[:-1]):
        return True
    name = parts[-1]
    return name in PROTECTED_FILE_NAMES or name == ".env" or name.startswith(".env.")


# Modos legados mapeados para o novo sistema
LEGACY_MODE_MAP = {"off": "stop"}
AGENT_CHICO = "@chico"

# Cache com TTL de 5 segundos para evitar I/O excessivo
_AUTONOMY_CACHE = {"mode": "stop", "timestamp": 0.0}


def _read_legacy_autonomy_config() -> str:
    """Le a configuracao mitigando o aninhamento de tratamento de erro.
    (SOTA v6: Diretorios legados do Claude desligados)."""
    config_path = Path(AUTONOMY_CONFIG_FILENAME)
    if config_path.exists():
        try:
            with open(config_path, encoding="utf-8-sig") as f:
                data = json.loads(f.read().lstrip("\ufeff"))
                return data.get("mode", "stop")
        except Exception as e:  # pylint: disable=broad-exception-caught
            logger.debug("[AUTONOMY] Falha ao ler configuracao legada: %s", e)
    return "stop"


async def get_autonomy_mode(manager: QueueManager) -> str:
    """Retorna o modo de autonomia atual, normalizando legados para VITOI 3.2."""
    if time.time() - _AUTONOMY_CACHE["timestamp"] < 5:
        return _AUTONOMY_CACHE["mode"]

    mode = await manager.get_system_state("autonomy_mode")
    if not mode:
        mode = _read_legacy_autonomy_config()
        await manager.set_system_state("autonomy_mode", mode)

    # Normalizacao de legado: "off" -> "stop"
    mode = LEGACY_MODE_MAP.get(mode, mode)
    if mode not in VALID_AUTONOMY_MODES:
        logger.warning(
            "[AUTONOMY] Modo invalido '%s' detectado. Revertendo para 'stop' (W0).",
            mode,
        )
        mode = "stop"

    _AUTONOMY_CACHE["mode"] = mode
    _AUTONOMY_CACHE["timestamp"] = time.time()
    return mode


# Escopo operacional em God Mode (`full`): permite que agentes especializados
# editem superficies de trabalho (codigo/scripts/manifestos de pacote/docs .claude)
# sem abrir o kernel duro (.git, .env*, .secrets, autonomy.*, task_executor.py, .claude/settings/hooks).
# Adaptadores de escopo por especialista (arbitracao do Tier 0 em 2026-12-07):
# cada agente recebe apenas as superficies coerentes com sua funcao. Nenhum
# adaptador amplia a superficie anterior -- todos sao subconjuntos nomeados.
# A chave e o slug do agente sem '@'; o valor e o conjunto de subdiretorios de
# `scripts/` que ele pode materializar em God Mode.
_SCRIPT_SCOPE_ADAPTERS: dict[str, frozenset[str]] = {
    "implementor": frozenset({"ops", "setup", "cli"}),
    "verifier": frozenset({"ops", "tests"}),
    "architect": frozenset({"ops"}),
    "planner": frozenset({"ops"}),
    "auditor": frozenset({"ops", "tests"}),
    "validador": frozenset({"ops", "tests"}),
    "organizador": frozenset({"ops"}),
    "sequenciador": frozenset({"ops"}),
    "maverick": frozenset({"ops", "tests"}),
}
# Manifests de pacote continuam disponiveis apenas ao implementor/verifier:
# sao os unicos especialistas cuja funcao inclui alterar dependencias.
_MANIFEST_SCOPE_ADAPTERS: dict[str, frozenset[str]] = {
    "implementor": frozenset({CONFTEST_FILENAME, PYPROJECT_FILENAME, REQUIREMENTS_FILENAME, "setup.py", "setup.cfg"}),
    "verifier": frozenset({CONFTEST_FILENAME, PYPROJECT_FILENAME, REQUIREMENTS_FILENAME}),
}
# Manifests em subdiretorio de frontend: superficie BK-02 do implementor.
_FRONTEND_MANIFEST_ADAPTERS: dict[str, frozenset[str]] = {
    "implementor": frozenset({"frontend/package.json"}),
}
_CLAUDE_WORK_SUBDIRS = frozenset({"relatorios", "goldfish", "skills", "agents"})
_DENIED_PATH_COMPONENTS = frozenset({".git", ".venv", ".secrets", "node_modules"})


def _is_own_agent_memory(parts: list[str], agent_name: str) -> bool:
    """Permite que o agente atualize exclusivamente seu proprio .claude/agent-memory/<agente>/MEMORY.md."""
    agent_slug = agent_name.lstrip("@").strip().lower()
    return bool(agent_slug) and parts == [CLAUDE_DIR, "agent-memory", agent_slug, "memory.md"]


def _agent_slug(agent_name: str) -> str:
    return agent_name.lstrip("@").strip().lower()


def _has_denied_component(parts: list[str]) -> bool:
    return any(p in _DENIED_PATH_COMPONENTS for p in parts)


def _is_notepad_path(parts: list[str]) -> bool:
    return len(parts) == 4 and parts[:3] == ["temp", "nexus_zone", "notepads"] and parts[-1].endswith(".md")


def _is_adapted_code_path(parts: list[str], slug: str) -> bool:
    """Aplica o adaptador do especialista: scripts/<subdir> ou manifest raiz autorizado."""
    if _has_denied_component(parts[:-1]):
        return False
    if len(parts) >= 3 and parts[0] == "scripts" and parts[1] in _SCRIPT_SCOPE_ADAPTERS.get(slug, ()):
        return True
    if len(parts) == 1 and parts[0] in _MANIFEST_SCOPE_ADAPTERS.get(slug, ()):
        return True
    return "/".join(parts) in _FRONTEND_MANIFEST_ADAPTERS.get(slug, ())


def _is_scoped_work_path_allowed(target_path: Path, base_path: Path, effective_mode: str, agent_name: str) -> bool:
    """Libera superficies de trabalho coerentes com o adaptador do especialista em God Mode."""
    try:
        parts = [p.rstrip(". ").lower() for p in target_path.relative_to(base_path).parts]
    except ValueError:
        return False
    if not parts:
        return False
    if _is_own_agent_memory(parts, agent_name) or _is_notepad_path(parts):
        return True
    if effective_mode != "full":
        return False
    if parts[0] == CLAUDE_DIR and len(parts) >= 3 and parts[1] in _CLAUDE_WORK_SUBDIRS:
        return True
    return _is_adapted_code_path(parts, _agent_slug(agent_name))


def _validate_forged_path(
    filepath: str, effective_mode: str, agent_name: str, safe_path_re: re.Pattern
) -> tuple[bool, Path | None]:
    """Valida seguranca e privilegios para o caminho do arquivo a ser forjado."""
    if not safe_path_re.match(filepath):
        logger.error(
            "[SEC] Filepath rejeitado por conter caracteres invalidos (possivel injecao): %s",
            filepath.encode("ascii", "backslashreplace").decode("ascii"),
        )
        return False, None

    if ".." in filepath:
        logger.error("[SEC] Path traversal explicito bloqueado: %s", filepath)
        return False, None

    base_path = Path(__file__).parent.parent.resolve()
    # Relativo a RAIZ, nao ao diretorio de trabalho do processo: o mesmo texto de
    # resposta nao pode materializar em lugares diferentes conforme o cwd.
    target_path = (base_path / filepath).resolve()  # noqa: ASYNC240

    if not target_path.is_relative_to(base_path):
        logger.error("[SEC] Bloqueio de escrita fora da raiz: %s", filepath)
        return False, None

    is_protected = is_protected_kernel_path(target_path, base_path)
    privileged_agents = ["@chico", "@gemma4"]
    if is_protected and not _is_scoped_work_path_allowed(target_path, base_path, effective_mode, agent_name):
        if effective_mode == "full" and agent_name in privileged_agents:
            logger.warning(
                "[GOD MODE W3] Override de Seguranca Absoluto (TIER 1). Re-escrevendo arquivo de Kernel: %s", filepath
            )
        else:
            logger.error(
                "[SEC] Bloqueio de escrita em arquivo protegido. %s nao possui privilegios de Tier 1: %s",
                agent_name,
                filepath,
            )
            return False, None

    return True, target_path


_FORGE_PATTERN = r"(?:Arquivo|File|Caminho|Path):[ \t]*`?([^`\r\n\t ]+)`?[ \t]*\r?\n```[a-z0-9_\-]*\r?\n(.*?)```"
# Allowlist de caracteres validos para caminhos: bloqueia whitespace injetado,
# null bytes, unicode de controle e outros vetores de injecao.
_SAFE_PATH_RE = re.compile(r"^[a-zA-Z0-9_/\\\-. :]+$")


def _is_memory_target(target_path: Path) -> bool:
    return target_path.name.lower() == "memory.md" and "agent-memory" in [p.lower() for p in target_path.parts]


async def _append_memory_entry(target_path: Path, content: str, filepath: str) -> bool:
    """Anexa snippet novo ao MEMORY.md sem sobrescrever. Retorna False se ja existia."""
    async with aiofiles.open(target_path, encoding="utf-8") as f:
        existing = await f.read()
    snippet = content.strip()
    if not snippet or snippet in existing:
        logger.info("[MEMORIA] Entrada ja existente preservada: %s", filepath)
        return False
    async with aiofiles.open(target_path, "a", encoding="utf-8") as f:
        sep = "\n\n" if existing and not existing.endswith("\n\n") else ""
        await f.write(f"{sep}{snippet}\n")
    logger.info("[MEMORIA] Entrada anexada (sem sobrescrever): %s", filepath)
    return True


async def _write_forged_file(target_path: Path, content: str, filepath: str) -> bool:
    """Grava arquivo com AST guard para .py. Retorna False se a sintaxe for invalida."""
    if target_path.suffix.lower() == ".py":
        try:
            ast.parse(content)
        except SyntaxError as syn_err:
            logger.exception("[AST GUARD] Bloqueio de escrita Python invalida em %s: %s", filepath, syn_err)
            return False
    async with aiofiles.open(target_path, "w", encoding="utf-8") as f:
        await f.write(content)
    logger.info("[MATERIALIZACAO] Arquivo forjado: %s", filepath)
    return True


async def _forge_files(text: str, effective_mode: str, agent_name: str) -> list[str]:
    """Isola a materializacao em disco e blindagem contra Path Traversal."""
    # SOTA SEC: Sandbox mode nao permite materializacao em disco nativo.
    # Apenas modos com privilegio de escrita direta (partial, full, full_restricted) passam.
    if effective_mode == "sandbox":
        logger.warning(
            "[GOD MODE SANDBOX] Materializacao em disco nativo bloqueada no modo sandbox. "
            "Arquivos devem ser escritos dentro do container Docker."
        )
        return []

    modified_files = []
    for match in re.finditer(_FORGE_PATTERN, text, re.DOTALL | re.IGNORECASE):
        filepath = match.group(1).strip()
        content = match.group(2)

        is_valid, target_path = _validate_forged_path(filepath, effective_mode, agent_name, _SAFE_PATH_RE)
        if not is_valid or not target_path:
            continue

        try:
            target_path.parent.mkdir(parents=True, exist_ok=True)
            written = (
                await _append_memory_entry(target_path, content, filepath)
                if _is_memory_target(target_path) and target_path.exists()
                else await _write_forged_file(target_path, content, filepath)
            )
            if written:
                modified_files.append(target_path.name)
        except Exception:  # pylint: disable=broad-exception-caught
            logger.exception("[FAIL] Falha ao forjar %s", filepath)

    return modified_files


def _validate_command(cmd: str, effective_mode: str, agent_name: str) -> bool:
    forbidden_tokens = [
        "rm -rf /",
        "del /s c:\\",
        "diskpart",
        "format ",
        "mkfs",
        "vssadmin",
    ]
    state_changing_commands = [
        "npm install",
        "npm i",
        "pip install",
        "git reset",
        "git push",
        "git clone",
        "yarn add",
        "pnpm add",
    ]

    # SOTA: Expansao implacavel dos vetores de bypass
    # (sub-expressoes, backticks, redirecionamentos).
    # BK-12: quebra de linha e separador de comando no `powershell -Command` e no
    # `bash -c`; sem ela na lista, um bloco multilinha encadeava comandos no
    # modo partial. Parenteses abrem sub-expressao no PowerShell.
    if effective_mode not in ["full", "full_restricted"] and any(
        char in cmd for char in [";", "|", "&&", "&", "$", "`", ">", "<", "\n", "\r", "(", ")"]
    ):
        error_msg = (
            f"Encadeamento, sub-expressoes ou redirecionamento bloqueado no modo "
            f"'{effective_mode}'. Privilegio insuficiente para {agent_name}."
        )
        logger.error("[SEC] %s", error_msg)
        raise PermissionError(error_msg)

    # Espacos repetidos derrubavam a denylist (`rm -rf  /`). Normaliza antes de comparar.
    normalized_cmd = " ".join(cmd.lower().split())
    if any(f in normalized_cmd for f in forbidden_tokens):
        error_msg = f"Comando destrutivo bloqueado por regras de seguranca: {cmd}"
        logger.error("[SEC] %s", error_msg)
        raise PermissionError(error_msg)

    if effective_mode == "partial" and any(k in normalized_cmd for k in state_changing_commands):
        logger.warning(
            "[SEC TIER 3] O agente %s tentou mutar o estado do ecossistema. Comando interceptado: '%s'",
            agent_name,
            cmd,
        )
        logger.warning("[GOD MODE PARTIAL] Execute manualmente: '%s'", cmd)
        return False

    return True


def _resolve_posix_command_parts(cmd: str) -> list[str]:
    """Resolve interpretador e injeta --no-sync em `uv run` (POSIX)."""
    parts = shlex.split(cmd, posix=True)
    if not parts:
        return parts
    if parts[0].lower() in {"python", "python3", "python.exe", "python3.exe"}:
        parts[0] = sys.executable
        return parts
    executable = shutil.which(parts[0])
    if executable:
        parts[0] = executable
    is_uv_run = Path(parts[0]).stem.lower() == "uv" and len(parts) >= 2 and parts[1] == "run"
    if is_uv_run and "--no-sync" not in parts:
        parts.insert(2, "--no-sync")
    return parts


_PYTHON_COMMAND_ALIASES = frozenset({"python", "python3", "python.exe", "python3.exe"})


def _split_leading_token(cmd: str) -> tuple[str, str]:
    """Separa o primeiro token de um comando PowerShell, preservando o restante."""
    texto = cmd.lstrip()
    if not texto:
        return "", ""
    if texto[0] in "\"'":
        aspa = texto[0]
        fim = texto.find(aspa, 1)
        if fim != -1:
            return texto[: fim + 1], texto[fim + 1 :].lstrip()
        return texto, ""
    partes = texto.split(None, 1)
    return partes[0], (partes[1].lstrip() if len(partes) > 1 else "")


def _resolve_windows_command(cmd: str) -> str:
    """Resolve `python` para o interpretador do worker e injeta `--no-sync` em `uv run` no Windows.

    Sem isto, `python` no comando cai no interpretador do PATH (sem pytest-cov do
    projeto) e `uv run` tenta ressincronizar o `.venv` em uso (`nexus.exe: Acesso
    negado`). Como o comando roda via `powershell.exe -Command`, o interpretador
    resolvido entra com o operador de chamada `&`.
    """
    token, resto = _split_leading_token(cmd)
    if not token:
        return cmd
    limpo = token.strip("\"'")
    base = re.split(r"[\\/]+", limpo)[-1].lower()
    stem = base[:-4] if base.endswith(".exe") else base
    if base in _PYTHON_COMMAND_ALIASES or stem in _PYTHON_COMMAND_ALIASES:
        resolvido = f'& "{sys.executable}"'
        return f"{resolvido} {resto}" if resto else resolvido
    if Path(limpo).stem.lower() == "uv" and resto:
        subcomando, resto_sub = _split_leading_token(resto)
        if subcomando.lower() == "run" and "--no-sync" not in resto:
            partes = [token, "run", "--no-sync"]
            if resto_sub:
                partes.append(resto_sub)
            return " ".join(partes)
    return cmd


def _build_native_command_parts(cmd: str) -> list[str]:
    if os.name == "nt":
        return [
            "powershell.exe",
            "-NoProfile",
            "-NonInteractive",
            "-ExecutionPolicy",
            "Bypass",
            "-Command",
            _resolve_windows_command(cmd),
        ]
    return _resolve_posix_command_parts(cmd)


async def _terminate_timed_out_process(process: asyncio.subprocess.Process) -> None:
    """Mata a arvore de processos no Windows; no POSIX, apenas o processo raiz."""
    if os.name == "nt" and process.pid:
        killer = await asyncio.create_subprocess_exec(
            "taskkill",
            "/F",
            "/T",
            "/PID",
            str(process.pid),
            stdout=asyncio.subprocess.DEVNULL,
            stderr=asyncio.subprocess.DEVNULL,
        )
        with contextlib.suppress(TimeoutError, ProcessLookupError, OSError):
            await asyncio.wait_for(killer.communicate(), timeout=5)
    else:
        process.kill()
    with contextlib.suppress(TimeoutError, ProcessLookupError, OSError):
        await asyncio.wait_for(process.communicate(), timeout=5)


def _format_command_failure(returncode: int, stdout_bytes: bytes | None, stderr_bytes: bytes | None) -> str:
    stdout_str = (stdout_bytes or b"").decode(errors="replace").strip()
    stderr_str = (stderr_bytes or b"").decode(errors="replace").strip()
    combined = " | ".join(part for part in (stderr_str, stdout_str[-800:] if stdout_str else "") if part)
    return f"Codigo {returncode} - {combined}"


async def _run_native_command(cmd: str) -> None:
    logger.info("[EXECUCAO] Rodando comando nativo: %s", cmd)
    cmd_parts = _build_native_command_parts(cmd)
    if not cmd_parts:
        return

    process = await asyncio.create_subprocess_exec(
        *cmd_parts,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )

    try:
        stdout_bytes, stderr_bytes = await asyncio.wait_for(process.communicate(), timeout=300)
    except TimeoutError as exc:
        await _terminate_timed_out_process(process)
        error_msg = f"O comando nativo excedeu o tempo limite (300s): {cmd}"
        logger.error("[FAIL] %s", error_msg)
        raise RuntimeError(error_msg) from exc

    # `communicate()` normalmente preenche o codigo; None e estado indeterminado
    # e e tratado como falha explicita, nunca como sucesso.
    returncode = process.returncode if process.returncode is not None else -1
    if returncode == 0:
        logger.info("[OK] Comando executado: %s", cmd)
        return
    error_msg = _format_command_failure(returncode, stdout_bytes, stderr_bytes)
    logger.error("[FAIL] Falha no comando '%s': %s", cmd, error_msg)
    raise RuntimeError(f"O comando nativo falhou: {cmd}\nDetalhes: {error_msg}")


async def _run_sandboxed_command(cmd: str, agent_name: str) -> None:
    logger.info("[CASA DE MAQUINAS] Sandbox isolado acionado para %s: %s", agent_name, cmd)
    cmd_parts = [
        "docker",
        "run",
        "--rm",
        "--network",
        "bridge",
        "--security-opt",
        "no-new-privileges",
        "--cap-drop",
        "ALL",
        "opensandbox/execd:v1.0.7",
        "bash",
        "-c",
        cmd,
    ]
    process = None
    try:
        process = await asyncio.create_subprocess_exec(
            *cmd_parts,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        _, stderr_bytes = await asyncio.wait_for(process.communicate(), timeout=120)

        if process.returncode == 0:
            logger.info("[OK] Casa de Maquinas executou com sucesso: %s", cmd)
        else:
            stderr_str = stderr_bytes.decode(errors="replace").strip()
            error_msg = f"Codigo {process.returncode} - {stderr_str}"
            logger.warning("[SANDBOX FAIL] Comando contido na Casa de Maquinas: %s", error_msg)
    except TimeoutError:
        if process:
            process.kill()
            await process.communicate()
        logger.warning("[SANDBOX FAIL] Tempo limite excedido (120s) na Casa de Maquinas: %s", cmd)
    except FileNotFoundError:
        logger.error("[SANDBOX FATAL] Docker ausente. Nao foi possivel instanciar a Casa de Maquinas.")
    except Exception as e:  # pylint: disable=broad-exception-caught
        logger.exception("[SANDBOX FAIL] Erro critico ao executar na Casa de Maquinas: %s", e)


_TAGS_SUFIXO = (
    "</i>",
    "<i>",
    "</b>",
    "<b>",
    "</code>",
    "<code>",
    "</em>",
    "<em>",
    "</strong>",
    "<strong>",
    "</span>",
    "<span>",
)
_CARACTERES_BBCODE = frozenset("abcdefghijklmnopqrstuvwxyz0123456789_ ")


def _strip_trailing_markup(cmd: str) -> str:
    """Remove o sufixo continuo de marcadores anexados ao comando."""
    resultado = cmd.strip()
    while resultado:
        minusculo = resultado.lower()
        tamanho = next((len(tag) for tag in _TAGS_SUFIXO if minusculo.endswith(tag)), 0)
        if tamanho == 0 and resultado.endswith("]"):
            inicio = resultado.rfind("[/")
            if inicio != -1:
                interior = resultado[inicio + 2 : -1]
                if all(ch in _CARACTERES_BBCODE for ch in interior.lower()):
                    tamanho = len(resultado) - inicio
        if tamanho == 0:
            break
        resultado = resultado[:-tamanho]
    return resultado.strip()


async def _execute_commands(text: str, effective_mode: str, agent_name: str) -> None:
    """Isola a orquestracao segura de sub-processos do terminal."""
    if effective_mode in ["stop", "default"]:
        logger.warning(
            "[SEC] Execucao de terminal bloqueada por hardware-lock no modo '%s'.",
            effective_mode,
        )
        return

    cmd_pattern = r"(?:Comando|Command|Executar|Execute):\s*(?:```[a-z]*\n(.*?)\n```|`([^`]+)`)"

    for match in re.finditer(cmd_pattern, text, re.DOTALL | re.IGNORECASE):
        cmd = match.group(1) if match.group(1) else match.group(2)
        # S8786: scanner deterministico substitui o regex de backtracking
        # quadratico. Preserva a semantica medida: so remove o sufixo CONTINUO
        # de marcadores, sem atravessar espacos entre eles.
        cmd = _strip_trailing_markup(cmd)

        if effective_mode == "sandbox":
            await _run_sandboxed_command(cmd, agent_name)
            continue

        if not _validate_command(cmd, effective_mode, agent_name):
            continue

        try:
            await _run_native_command(cmd)
        except Exception:
            logger.exception("[FAIL] Arritmia no comando %s", cmd)
            raise


async def _read_autonomy_levers() -> tuple[list[str], bool]:
    """Extrai alavancas do autonomy.json de forma assincrona e segura."""
    god_mode_agents = [AGENT_CHICO, "@gemma4"]
    sandbox_default = True
    config_path = Path(AUTONOMY_CONFIG_FILENAME)
    if config_path.exists():  # noqa: ASYNC240
        try:
            async with aiofiles.open(config_path, encoding="utf-8-sig") as f:
                content = await f.read()
                cfg = json.loads(content.lstrip("\ufeff"))
                god_mode_agents = cfg.get("god_mode_agents", god_mode_agents)
                sandbox_default = cfg.get("sandbox_default", sandbox_default)
        except Exception as e:  # noqa: S110 # pylint: disable=broad-exception-caught
            logger.warning(
                "[AUTONOMY] Falha ao processar autonomia no autonomy.json. Retornando ao fallback. Erro: %s", e
            )
    return god_mode_agents, sandbox_default


def _resolve_effective_mode(
    global_mode: str, agent_name: str, god_mode_agents: list[str], sandbox_default: bool
) -> str:
    """Resolve o tier de autonomia com base na identidade e estado global."""
    if global_mode in ["stop", "default"]:
        return global_mode
    if agent_name in god_mode_agents:
        logger.info(
            "[TIER 1] %s invocando autoridade executiva maxima (God Mode). Operando sob bypass nativo irrestrito.",
            agent_name,
        )
        return global_mode
    if agent_name == "@maverick":
        return "full_restricted" if global_mode == "full" else global_mode

    if sandbox_default and global_mode in ["partial", "full"]:
        return "sandbox"
    return "partial" if global_mode in ["partial", "full"] else global_mode


async def apply_god_mode(text: str, manager: QueueManager, agent_name: str) -> list[str]:
    """
    Orquestrador VITOI 3.2 de Autonomia (Cortex de Execucao).
    Aplica a hierarquia de privilegios de Tier 0 a Tier 3 dinamicamente.

    `agent_name` e OBRIGATORIO e deve ser o autor da resposta. Ate 2026-09-16 ele
    era opcional e, ausente, deduzido de `get_tasks("running")[0]` -- a tarefa
    running mais recente de QUALQUER agente. Com 4 tarefas concorrentes, a resposta
    de um agente sem privilegio era aplicada com os privilegios de outro (BK-01).
    Identidade nao se deduz do estado da fila: ela vem de quem produziu o texto.
    """
    if not agent_name or not isinstance(agent_name, str):
        raise ValueError("apply_god_mode exige agent_name explicito: a identidade vem do autor da resposta.")

    god_mode_agents, sandbox_default = await _read_autonomy_levers()
    global_mode = await get_autonomy_mode(manager)

    effective_mode = _resolve_effective_mode(global_mode, agent_name, god_mode_agents, sandbox_default)

    if effective_mode == "stop":
        logger.warning("[GOD MODE] W0 (Stop) ativo. Observacao pura. Nenhuma mutacao permitida.")
        return []

    modified_files = await _forge_files(text, effective_mode, agent_name)

    if effective_mode == "default":
        logger.info("[GOD MODE] W1 (Default) ativo. Homeostase. Arquivos forjados, execucao de comandos bloqueada.")
        return modified_files

    await _execute_commands(text, effective_mode, agent_name)
    return modified_files
