"""Ponte programatica entre a casa Nod (e demais hospedeiros) e o braco Fleuma.

A casa Nod orquestra (chat, tasks, schedules, skills, aprovacoes); o braco
Fleuma incide (pulso efemero 10-90 s, in-place, zero daemon, zero memoria
persistente). Esta ponte e a fronteira de menor privilegio entre os dois:

  - o repositorio alvo e sempre o ``Site`` (o chamador nao escolhe repo);
  - Target Lock de 1 a 4 arquivos relativos ao repo (sem path absoluto/escape);
  - a prova e um ``argv`` executado sem shell e restrito a uma allowlist
    (``pytest``, ``python -m pytest``, ``ruff check``); flags que carregam
    plugins/comandos arbitrarios sao recusadas;
  - orcamento maximo de 90 s; nunca faz commit/push; falha reverte edicoes.

O servidor MCP ``fleuma-bridge`` (``engine/fleuma_mcp_server.py``) expoe esta
ponte pelo gateway MCP compartilhado (``http://127.0.0.1:8933/servers/fleuma-bridge/mcp``)
e e declarado em ``nucleo/overlays.json`` (condutor ``todos``).
"""

from __future__ import annotations

from pathlib import Path
import re
import sys
from typing import Any

from engine.fleuma_pulse import (
    MAX_BUDGET_S,
    MAX_TARGET_FILES,
    ROSTER,
    TargetLock,
    build_target_lock,
    run_pulse,
)

SITE_ROOT = Path(__file__).resolve().parents[1]
BRIDGE_SCHEMA = "fleuma-bridge/v1"
GATEWAY_SERVER = "fleuma-bridge"
GATEWAY_URL = "http://127.0.0.1:8933/servers/fleuma-bridge/mcp"

_SAFE_VALUE_RE = re.compile(r"^[A-Za-z0-9_.\-\[\]=,:+/*\s\"']+$")
_PYTHON_BASENAMES = frozenset({"python", "python.exe", "python3", "python3.exe", "py", "py.exe"})
_PYTEST_BASENAMES = frozenset({"pytest", "pytest.exe"})
_RUFF_BASENAMES = frozenset({"ruff", "ruff.exe"})
_PYTEST_FLAGS = frozenset(
    {
        "-q",
        "-v",
        "-x",
        "-s",
        "--no-cov",
        "--disable-warnings",
        "--strict-markers",
        "--no-header",
        "--tb=short",
        "--tb=line",
        "--tb=no",
    }
)
_PYTEST_VALUE_FLAGS = frozenset({"-k", "-m", "--maxfail", "-r", "-W", "--durations"})
_RUFF_FLAGS = frozenset({"--no-cache", "--respect-gitignore"})
_RUFF_VALUE_FLAGS = frozenset({"--select", "--ignore", "--extend-select", "--output-format"})


class BridgePolicyError(ValueError):
    """Pedido recusado pela politica de menor privilegio da ponte."""


def _basename(token: str) -> str:
    return token.replace("\\", "/").rsplit("/", 1)[-1].lower()


def _validate_path_arg(token: str, repo_root: Path) -> str:
    raw = token.strip().replace("\\", "/")
    if not raw or raw.startswith("-"):
        raise BridgePolicyError(f"caminho invalido na prova: {token!r}")
    if raw.startswith(("/", "~")) or (len(raw) >= 2 and raw[1] == ":"):
        raise BridgePolicyError(f"caminho absoluto proibido na prova: {token!r}")
    parts = [p for p in raw.split("/") if p not in ("", ".")]
    if not parts or any(p == ".." for p in parts):
        raise BridgePolicyError(f"caminho fora do repo na prova: {token!r}")
    rel = "/".join(parts)
    resolved = (repo_root / rel).resolve()
    try:
        resolved.relative_to(repo_root.resolve())
    except ValueError as exc:
        raise BridgePolicyError(f"caminho escapa do repo na prova: {token!r}") from exc
    if not resolved.exists():
        raise BridgePolicyError(f"caminho da prova nao existe: {rel}")
    return rel


def _validate_value(token: str) -> str:
    if not token or len(token) > 200 or not _SAFE_VALUE_RE.match(token):
        raise BridgePolicyError(f"valor de flag recusado na prova: {token!r}")
    return token


def _validate_flags_and_paths(
    args: list[str],
    repo_root: Path,
    *,
    plain_flags: frozenset[str],
    value_flags: frozenset[str],
) -> None:
    i = 0
    while i < len(args):
        token = args[i]
        if token in plain_flags:
            i += 1
            continue
        if token in value_flags:
            if i + 1 >= len(args):
                raise BridgePolicyError(f"flag sem valor na prova: {token}")
            _validate_value(args[i + 1])
            i += 2
            continue
        if token.startswith("-"):
            raise BridgePolicyError(f"flag nao permitida na prova: {token}")
        _validate_path_arg(token, repo_root)
        i += 1


def _tokens_da_prova(proof_argv: list[str] | tuple[str, ...]) -> tuple[str, ...]:
    if not isinstance(proof_argv, (list, tuple)) or not proof_argv:
        raise BridgePolicyError("proof_argv vazio: informe a prova independente (argv)")
    tokens: list[str] = []
    for token in proof_argv:
        if not isinstance(token, str) or not token.strip():
            raise BridgePolicyError("token vazio em proof_argv")
        if any(ch in token for ch in ("\n", "\r", "\x00")):
            raise BridgePolicyError("token com controle em proof_argv")
        tokens.append(token.strip())
    return tuple(tokens)


def _valida_invocacao_python(rest: list[str], root: Path) -> None:
    if len(rest) < 2 or rest[0] != "-m" or rest[1] not in {"pytest", "ruff"}:
        raise BridgePolicyError(
            "python na ponte so pode rodar '-m pytest' ou '-m ruff check' (sem -c, sem script arbitrario)"
        )
    module = rest[1]
    module_args = rest[2:]
    if module == "pytest":
        _validate_flags_and_paths(module_args, root, plain_flags=_PYTEST_FLAGS, value_flags=_PYTEST_VALUE_FLAGS)
        return
    if not module_args or module_args[0] != "check":
        raise BridgePolicyError("ruff na ponte so roda o subcomando 'check' (nunca format/fix)")
    _validate_flags_and_paths(module_args[1:], root, plain_flags=_RUFF_FLAGS, value_flags=_RUFF_VALUE_FLAGS)


def _valida_invocacao_ruff(rest: list[str], root: Path) -> None:
    if not rest or rest[0] != "check":
        raise BridgePolicyError("ruff na ponte so roda o subcomando 'check' (nunca format/fix)")
    _validate_flags_and_paths(rest[1:], root, plain_flags=_RUFF_FLAGS, value_flags=_RUFF_VALUE_FLAGS)


def validate_proof_argv(proof_argv: list[str] | tuple[str, ...], repo_root: Path = SITE_ROOT) -> tuple[str, ...]:
    """Valida a prova contra a allowlist da ponte (sem shell, sem plugin arbitrario)."""
    tokens = _tokens_da_prova(proof_argv)
    root = Path(repo_root).resolve()
    exe_token = tokens[0]
    if "/" in exe_token or "\\" in exe_token:
        venv_root = (root / ".venv").resolve()
        exe_resolved = Path(exe_token).resolve()
        in_repo_venv = False
        try:
            exe_resolved.relative_to(venv_root)
            in_repo_venv = True
        except ValueError:
            in_repo_venv = False
        is_current_python = exe_resolved == Path(sys.executable).resolve()
        if not in_repo_venv and not is_current_python:
            raise BridgePolicyError(f"executavel com caminho fora de .venv recusado na ponte: {exe_token!r}")
    exe = _basename(exe_token)
    rest = list(tokens[1:])
    if exe in _PYTHON_BASENAMES:
        _valida_invocacao_python(rest, root)
        return tokens
    if exe in _PYTEST_BASENAMES:
        _validate_flags_and_paths(rest, root, plain_flags=_PYTEST_FLAGS, value_flags=_PYTEST_VALUE_FLAGS)
        return tokens
    if exe in _RUFF_BASENAMES:
        _valida_invocacao_ruff(rest, root)
        return tokens
    raise BridgePolicyError(
        f"executavel fora da allowlist da ponte: {tokens[0]!r} "
        "(permitidos: pytest, python -m pytest, ruff check, python -m ruff check)"
    )


class FleumaBridge:
    """Fachada programatica do braco Fleuma para a casa Nod e testes hermeticos."""

    def __init__(self, *, repo_root: str | Path = SITE_ROOT, client: Any = None) -> None:
        self.repo_root = Path(repo_root).resolve()
        self._client = client

    def _resolve_client(self) -> Any:
        if self._client is not None:
            return self._client
        from llm.client import fleuma_client  # noqa: PLC0415  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso

        return fleuma_client

    def roster(self) -> dict[str, Any]:
        from llm.client import FLEUMA_ROLE_PROFILES  # noqa: PLC0415  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso

        return {
            role: {
                "tiers": list(profile[0]),
                "gemini_model": profile[1],
                "openrouter_tier": profile[2],
            }
            for role, profile in FLEUMA_ROLE_PROFILES.items()
        }

    def status(self) -> dict[str, Any]:
        return {
            "schema": BRIDGE_SCHEMA,
            "service": GATEWAY_SERVER,
            "repo": str(self.repo_root),
            "gateway_url": GATEWAY_URL,
            "roster": list(ROSTER),
            "profiles": self.roster(),
            "policy": {
                "repo_fixo": str(self.repo_root),
                "max_arquivos": MAX_TARGET_FILES,
                "orcamento_max_s": MAX_BUDGET_S,
                "prova": "pytest | python -m pytest | ruff check | python -m ruff check (argv, sem shell)",
                "commit_push": "proibidos no pulso",
                "memoria_persistente": "nenhuma",
            },
        }

    def _validated(
        self,
        objective: str,
        target_lock: list[str] | tuple[str, ...],
        proof_argv: list[str] | tuple[str, ...],
        budget_s: float,
        anticipation_min: float,
    ) -> TargetLock:
        if not isinstance(objective, str) or not objective.strip():
            raise BridgePolicyError("objetivo vazio")
        if isinstance(target_lock, str) or not isinstance(target_lock, (list, tuple)):
            raise BridgePolicyError("target_lock deve ser lista de caminhos relativos ao repo")
        if len(target_lock) > MAX_TARGET_FILES:
            raise BridgePolicyError(f"Target Lock com {len(target_lock)} arquivos; maximo {MAX_TARGET_FILES}")
        validated_proof = validate_proof_argv(list(proof_argv), self.repo_root)
        return build_target_lock(
            self.repo_root,
            list(target_lock),
            objective,
            validated_proof,
            budget_s=budget_s,
            anticipation_min=anticipation_min,
        )

    def contract(
        self,
        objective: str,
        target_lock: list[str] | tuple[str, ...],
        proof_argv: list[str] | tuple[str, ...],
        budget_s: float = 90.0,
        anticipation_min: float = 0.75,
    ) -> dict[str, Any]:
        contract = self._validated(objective, target_lock, proof_argv, budget_s, anticipation_min)
        return contract.to_dict()

    async def pulse_async(
        self,
        objective: str,
        target_lock: list[str] | tuple[str, ...],
        proof_argv: list[str] | tuple[str, ...],
        budget_s: float = 90.0,
        anticipation_min: float = 0.75,
    ) -> dict[str, Any]:
        contract = self._validated(objective, target_lock, proof_argv, budget_s, anticipation_min)
        result = await run_pulse(contract, self._resolve_client())
        return result.to_dict()
