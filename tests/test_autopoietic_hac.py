"""Guarda do HAC (autopoietic_daily_cycle): janela recente do ledger RL e tetos.

O ledger RL e append-only e carrega legado sem medicao. Sem janela, cada registro
novo herdava os 70 antigos nulos e o `--promote` nunca destravava. Estes testes
fixam a semantica: a janela recente mede o sinal atual, e o legado continua
visivel no relatorio (`ledger_total`/`ledger_valid`) sem decidir o veredito.
"""

from __future__ import annotations

import json
from pathlib import Path

from scripts.ops import autopoietic_daily_cycle as ciclo


def _ledger(base: Path, eventos: list[dict[str, object] | str]) -> None:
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
