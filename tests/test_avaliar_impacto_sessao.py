"""Testes unitarios e de CLI do avaliador factual de impacto de sessao (v2)."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys

import pytest

from scripts.ops import avaliar_impacto_sessao as evaluator

RAIZ = Path(__file__).resolve().parents[1]


@pytest.mark.xdist_group("git_raiz")
def test_avaliar_sessao_le_artefatos_reais() -> None:
    relatorio = evaluator.avaliar_sessao(
        raiz=RAIZ,
        horas=24.0,
        pendencias_inicio=1,
        marcos="Reativacao v2",
        dificuldades="Nenhuma",
        conclusoes="Pronto",
    )

    assert relatorio["versao"] == "2.0"
    assert relatorio["identidades_memoria"]["identidades_canonicas"] > 0
    assert relatorio["calibracao"]["ledger_registros"] > 0
    assert relatorio["git"]["branch"]
    assert relatorio["git"]["commits_count"] >= 0
    assert evaluator.medir_git(RAIZ, 24.0 * 365)["commits_count"] > 0
    assert relatorio["saude_pendencias"]["pendencias_inicio"] == 1
    assert relatorio["saude_pendencias"]["delta_pendencias"] is not None

    md = evaluator.renderizar_markdown(relatorio)
    assert "[Medido]" in md
    assert "[Git]" in md
    assert "[Declarado]" in md
    assert "Reativacao v2" in md


@pytest.mark.xdist_group("git_raiz")
def test_cli_markdown_retorna_zero() -> None:
    res = subprocess.run(
        [
            sys.executable,
            str(RAIZ / "scripts" / "ops" / "avaliar_impacto_sessao.py"),
            "--horas",
            "12",
            "--markdown",
        ],
        cwd=RAIZ,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert res.returncode == 0, res.stderr
    assert "[Medido]" in res.stdout
    assert "[Git]" in res.stdout
    assert "Avaliacao de Impacto da Sessao (v2.0)" in res.stdout


def test_medir_saude_e_pendencias_conta_vencidas_e_nao_orfas(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(evaluator.saude_da_malha, "coletar", list)
    monkeypatch.setattr(
        evaluator.record_gate,
        "coletar_pendencias",
        lambda: (
            [
                {"id": "p1", "vencida": True},
                {"id": "p2", "vencida": False},
            ],
            ["orfa-1", "orfa-2", "orfa-3"],
        ),
    )
    res = evaluator.medir_saude_e_pendencias(pendencias_inicio=2)
    assert res["pendencias_abertas"] == 2
    assert res["pendencias_vencidas"] == 1
    assert res["pendencias_orfas"] == 3
    assert res["delta_pendencias"] == 0
