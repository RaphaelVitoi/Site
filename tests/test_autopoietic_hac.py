"""Guarda do HAC (autopoietic_daily_cycle): janela recente do ledger RL e tetos.

O ledger RL e append-only e carrega legado sem medicao. Sem janela, cada registro
novo herdava os 70 antigos nulos e o `--promote` nunca destravava. Estes testes
fixam a semantica: a janela recente mede o sinal atual, e o legado continua
visivel no relatorio (`ledger_total`/`ledger_valid`) sem decidir o veredito.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
import json
from pathlib import Path

import pytest

from scripts.ops import autopoietic_daily_cycle as ciclo


def _ledger(base: Path, eventos: Sequence[Mapping[str, object] | str]) -> None:
    pasta = base / "data"
    pasta.mkdir(parents=True)
    linhas = [e if isinstance(e, str) else json.dumps(e) for e in eventos]
    (pasta / "orca_rl_ledger.jsonl").write_text("\n".join(linhas) + "\n", encoding="utf-8")


def test_legado_nulo_nao_trava_a_janela_recente(tmp_path: Path) -> None:
    _ledger(tmp_path, [{"actual_s": None}] * 70 + [{"actual_s": 12.0}] * ciclo.ORCA_RL_JANELA_RECENTE)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert rel["passed"], rel["reasons"]
    stats = rel["orca_rl_ledger"]
    assert stats["janela"] == ciclo.ORCA_RL_JANELA_RECENTE
    assert stats["total"] == ciclo.ORCA_RL_JANELA_RECENTE
    assert stats["null_rate"] == 0.0
    assert stats["ledger_total"] > stats["total"]
    assert stats["ledger_valid"] == ciclo.ORCA_RL_JANELA_RECENTE


def test_janela_recente_nula_continua_bloqueando(tmp_path: Path) -> None:
    _ledger(tmp_path, [{"actual_s": 12.0}] * 70 + [{"actual_s": None}] * ciclo.ORCA_RL_JANELA_RECENTE)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert not rel["passed"]
    assert any(r.startswith("orca_rl_incomplete") for r in rel["reasons"]), rel["reasons"]


def test_lavra_manual_nao_conta_como_nula_mas_sem_evidencia_reprova(tmp_path: Path) -> None:
    """Lavra manual (`stamp_unavailable`) nao e nula; sem despacho medido tambem nao ha prova."""
    _ledger(
        tmp_path,
        [{"actual_s": None, "actual_unknown_reason": "stamp_unavailable"}] * ciclo.ORCA_RL_JANELA_RECENTE,
    )
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert not rel["passed"]
    assert any(r.startswith("orca_rl_incomplete") for r in rel["reasons"]), rel["reasons"]
    stats = rel["orca_rl_ledger"]
    assert stats["lavra_manual"] == ciclo.ORCA_RL_JANELA_RECENTE
    assert stats["medidos"] == 0
    assert stats["null_rate"] is None


def test_rajada_de_lavras_nao_esconde_despachos_nulos(tmp_path: Path) -> None:
    """A janela conta despachos: 20 lavras depois nao apagam 9 nulos + 1 ok."""
    _ledger(
        tmp_path,
        [{"actual_s": None, "actual_unknown_reason": "pending_close"}] * 9
        + [{"actual_s": 42.0}]
        + [{"actual_s": None, "actual_unknown_reason": "stamp_unavailable"}] * ciclo.ORCA_RL_JANELA_RECENTE,
    )
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert not rel["passed"]
    assert rel["orca_rl_ledger"]["null_rate"] == 0.9


def test_dez_despachos_validos_passam_apos_rajada_de_lavras(tmp_path: Path) -> None:
    """Com 10 despachos medidos na janela de despachos, a lavra posterior nao derruba o portao."""
    _ledger(
        tmp_path,
        [{"actual_s": 42.0}] * 10
        + [{"actual_s": None, "actual_unknown_reason": "stamp_unavailable"}] * ciclo.ORCA_RL_JANELA_RECENTE,
    )
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert rel["passed"], rel["reasons"]
    assert rel["orca_rl_ledger"]["valid"] == 10


def test_despacho_sem_actual_s_entre_lavras_continua_bloqueando(tmp_path: Path) -> None:
    """So a lavra manual sai do denominador; despacho real sem medicao segue bloqueando."""
    _ledger(
        tmp_path,
        [{"actual_s": None, "actual_unknown_reason": "stamp_unavailable"}] * (ciclo.ORCA_RL_JANELA_RECENTE - 5)
        + [{"actual_s": None, "actual_unknown_reason": "pending_close"}] * 5,
    )
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert not rel["passed"]
    assert any(r.startswith("orca_rl_incomplete") for r in rel["reasons"]), rel["reasons"]


def test_recorte_por_bot_nomeia_quem_alimenta_o_sinal(tmp_path: Path) -> None:
    """A janela global esconde bot ocioso; o recorte por bot o nomeia."""
    _ledger(
        tmp_path,
        [{"bot": "Ars", "actual_s": 10.0}] * 6
        + [{"bot": "Virtus", "actual_s": None, "actual_unknown_reason": "pending_close"}] * 4,
    )
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    por_bot = rel["orca_rl_ledger"]["por_bot"]
    assert por_bot["Ars"] == {"n": 6, "valid": 6, "null_rate": 0.0}
    assert por_bot["Virtus"] == {"n": 4, "valid": 0, "null_rate": 1.0}
    assert not rel["passed"]  # 6 validos < minimo 10


def test_janela_curta_exige_o_minimo_de_validos(tmp_path: Path) -> None:
    _ledger(tmp_path, [{"actual_s": 12.0}] * (ciclo.ORCA_RL_MIN_VALID_N - 1))
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert not rel["passed"]
    assert any("orca_rl_incomplete" in r for r in rel["reasons"]), rel["reasons"]


def test_memoria_acima_do_teto_bloqueia(tmp_path: Path) -> None:
    memoria = tmp_path / ".claude" / "agent-memory" / "x" / "MEMORY.md"
    memoria.parent.mkdir(parents=True)
    memoria.write_text("a" * (ciclo.AGENT_MEMORY_MAX_CHARS + 1), encoding="utf-8")
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert "agent_memory_cap_exceeded(1)" in rel["reasons"], rel["reasons"]
    assert rel["oversized_memories"][0]["cap"] == ciclo.AGENT_MEMORY_MAX_CHARS


def test_teste_vermelho_bloqueia(tmp_path: Path) -> None:
    _ledger(tmp_path, [{"actual_s": 12.0}] * ciclo.ORCA_RL_JANELA_RECENTE)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=False)
    assert "homeostasis_tests_failed" in rel["reasons"]


def test_legado_pre_b2_sem_motivo_sai_da_janela_mas_fica_visivel(tmp_path: Path) -> None:
    """Antes da era B2 nao existia motivo a declarar: legado nulo nao trava o sinal atual.

    O legado continua contado no relatorio (`legado_sem_motivo`); o despacho
    pos-B2 sem medicao (`pending_close`) segue no denominador.
    """
    eventos: list[Mapping[str, object]] = [{"sequence": i, "actual_s": None} for i in range(15)]
    eventos.append({"sequence": 15, "actual_s": None, "actual_unknown_reason": "stamp_unavailable"})
    eventos += [{"sequence": 16 + i, "actual_s": 10.0} for i in range(10)]
    eventos.append({"sequence": 26, "actual_s": None, "actual_unknown_reason": "pending_close"})
    _ledger(tmp_path, eventos)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert rel["passed"], rel["reasons"]
    stats = rel["orca_rl_ledger"]
    assert stats["legado_sem_motivo"] == 15
    assert stats["pre_b2_ate_seq"] == 15
    assert stats["medidos"] == 11
    assert stats["valid"] == 10
    assert stats["null_rate"] == pytest.approx(0.0909)


def test_nulo_sem_motivo_pos_b2_continua_bloqueando(tmp_path: Path) -> None:
    """Pos-B2, linha sem actual_s nem motivo e falha conservada no denominador."""
    eventos: list[Mapping[str, object]] = [
        {"sequence": 0, "actual_s": None, "actual_unknown_reason": "stamp_unavailable"}
    ]
    eventos += [{"sequence": 1 + i, "actual_s": 10.0} for i in range(5)]
    eventos += [{"sequence": 6 + i, "actual_s": None} for i in range(10)]
    _ledger(tmp_path, eventos)
    rel = ciclo.evaluate_admissibility_gates(tmp_path, tests_ok=True)
    assert not rel["passed"]
    assert any(r.startswith("orca_rl_incomplete") for r in rel["reasons"]), rel["reasons"]
    assert rel["orca_rl_ledger"]["legado_sem_motivo"] == 0
