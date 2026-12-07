# [VITOI-AUDIT] Level: FULL | Derived_From: PARTIAL | Trigger: Arbitracao_Tier0_2026-12-07
"""Contra-prova dos adaptadores de escopo por especialista em God Mode."""

from pathlib import Path

import pytest

from agents import autonomy  # noqa: F401  -- garante import antes do BASE abaixo

from agents import autonomy


BASE = Path("C:/Users/rapha/.gemini/Site")


@pytest.mark.parametrize(
    "relpath,agent,expected",
    [
        # Adaptadores nomeados: cada especialista so acessa seu subdominio.
        ("scripts/ops/foo.ps1", "@implementor", True),
        ("scripts/setup/bar.ps1", "@implementor", True),
        ("scripts/tests/check.py", "@implementor", False),
        ("scripts/ops/foo.ps1", "@verifier", True),
        ("scripts/setup/bar.ps1", "@verifier", False),
        ("pyproject.toml", "@implementor", True),
        ("pyproject.toml", "@architect", False),
        # Kernel duro permanece proibido mesmo para especialista autorizado.
        ("scripts/.git/config", "@implementor", False),
        ("scripts/node_modules/x.js", "@implementor", False),
        (".git/config", "@chico", False),
        ("autonomy.json", "@implementor", False),
        # Superficies universais (independentes do agente).
        (".claude/agent-memory/verifier/MEMORY.md", "@verifier", True),
        (".claude/agent-memory/verifier/MEMORY.md", "@auditor", False),
        ("temp/nexus_zone/notepads/TASK-1.md", "@auditor", True),
        ("temp/nexus_zone/notepads/TASK-1.exe", "@auditor", False),
    ],
)
def test_scope_adapter_allows_only_named_surface(relpath: str, agent: str, expected: bool) -> None:
    allowed = autonomy._is_scoped_work_path_allowed(BASE / relpath, BASE, "full", agent)
    assert allowed is expected, f"{agent} -> {relpath}"


@pytest.mark.parametrize("mode", ["stop", "default", "partial", "sandbox", "full_restricted"])
def test_scope_adapter_requires_full_mode(mode: str) -> None:
    assert not autonomy._is_scoped_work_path_allowed(BASE / "scripts/ops/x.ps1", BASE, mode, "@implementor")


def test_outside_base_is_always_denied() -> None:
    outside = BASE.parent / "fora-da-raiz" / "x.dll"
    assert not autonomy._is_scoped_work_path_allowed(outside, BASE, "full", "@chico")
