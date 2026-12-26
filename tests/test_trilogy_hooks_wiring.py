"""Testes de contrato do acoplamento da Trilogia Tier 1 no Site."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent


def test_pre_commit_verifica_trilogia_em_diffs_nao_triviais() -> None:
    src = (RAIZ / ".husky" / "pre-commit").read_text(encoding="utf-8")
    assert "hook_trilogy_post_compact.py" in src
    assert "--verificar-fechamento" in src
    assert "--modelo" in src
    assert "TRILOGY_SESSION_ID" in src
    assert "TRILOGY_GATE_STRICT" in src


def test_register_feedback_expoe_trilogy_state_sem_alterar_ledger() -> None:
    src = (RAIZ / "scripts" / "ops" / "Register-AgentCalibrationFeedback.ps1").read_text(encoding="utf-8")
    assert "trilogy_state.json" in src
    assert "trilogy_state" in src
    assert "sessao_match" in src
    assert "ttl_ok" in src


def test_gemini_4_helium_integrado_em_config_e_thinking_level() -> None:
    from llm.client import _gemini_thinking_config

    cfg = json.loads((RAIZ / "data" / "system_config.json").read_text(encoding="utf-8"))
    assert "gemini-4-helium" in cfg["model_health_gate"]["protect_models"]
    for bucket in ("deep_thinking", "fast_operations", "coding", "general_purpose"):
        assert "gemini-4-helium" in cfg["model_routing"][bucket], bucket
    assert _gemini_thinking_config("gemini-4-helium") == {"thinkingLevel": "minimal"}
    assert _gemini_thinking_config("gemini-4-helium", heavy=True) == {"thinkingLevel": "high"}


def _assert_trilogy_hooks_contract(hooks_path: Path) -> None:
    data = json.loads(hooks_path.read_text(encoding="utf-8"))
    assert "trilogy-tier1" in data
    trilogy = data["trilogy-tier1"]
    for ev in ("SessionStart", "PreInvocation", "PostToolUse", "Stop"):
        assert ev in trilogy, f"evento {ev} ausente em trilogy-tier1"
    serialized = json.dumps(trilogy)
    assert "hook_trilogy_post_compact.py" in serialized
    assert "--client antigravity" in serialized


def test_antigravity_hooks_json_wires_trilogy_tier1() -> None:
    """Pula o teste se hooks.json nao existir em checkout isolado."""
    hooks_path = RAIZ.parent / "config" / "hooks.json"
    if not hooks_path.is_file() and not (RAIZ.parent / "nucleo").is_dir():
        pytest.skip("checkout isolado sem raiz-multiprojeto (config/hooks.json ausente)")
    assert hooks_path.is_file(), f"hooks.json ausente em {hooks_path}"
    _assert_trilogy_hooks_contract(hooks_path)


def test_antigravity_hooks_json_contract_schema_isolated(tmp_path: Path) -> None:
    fixture = tmp_path / "hooks.json"
    cmd_base = "python hook_trilogy_post_compact.py --client antigravity"
    fixture.write_text(
        json.dumps(
            {
                "trilogy-tier1": {
                    "SessionStart": [{"type": "command", "command": f"{cmd_base} --event session-start"}],
                    "PreInvocation": [{"type": "command", "command": f"{cmd_base} --event pre-invocation"}],
                    "PostToolUse": [
                        {
                            "matcher": "*",
                            "hooks": [{"type": "command", "command": f"{cmd_base} --event post-tool-use"}],
                        }
                    ],
                    "Stop": [{"type": "command", "command": f"{cmd_base} --event stop"}],
                }
            }
        ),
        encoding="utf-8",
    )
    _assert_trilogy_hooks_contract(fixture)
