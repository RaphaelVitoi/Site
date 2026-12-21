"""Testes de contrato do acoplamento da Trilogia Tier 1 no Site."""

from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def test_pre_commit_verifica_trilogia_em_diffs_nao_triviais() -> None:
    src = (RAIZ / ".husky" / "pre-commit").read_text(encoding="utf-8")
    assert "hook_trilogy_post_compact.py" in src
    assert "--verificar-fechamento" in src
    assert "TRILOGY_GATE_STRICT" in src


def test_register_feedback_expoe_trilogy_state_sem_alterar_ledger() -> None:
    src = (RAIZ / "scripts" / "ops" / "Register-AgentCalibrationFeedback.ps1").read_text(encoding="utf-8")
    assert "trilogy_state.json" in src
    assert "trilogy_state" in src
    assert "sessao_match" in src
    assert "ttl_ok" in src
