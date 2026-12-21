"""Testes de regressao do Sprint 2: Pluribus node_ev ponderado e custo_estimado() com price cliff."""

from __future__ import annotations

from datetime import date

import pytest

from engine.game_theory_solvers import (
    CFRPlusEngine,
    PluribusDepthLimitedSolver,
    PluribusMultiwayState,
    Street,
)
from llm.model_registry import custo_estimado


def test_pluribus_uses_strategy_weighted_node_ev() -> None:
    """Com estrategia ponderada, acao dominante converge em vez de travar na media uniforme."""
    state = PluribusMultiwayState(pot=100.0, num_players=2, street=Street.FLOP, active_stacks=[200.0, 200.0])
    solver = PluribusDepthLimitedSolver(state)
    result = solver.solve_depth_limited(equity=0.85, hero_position="BTN", depth_streets=1, iterations=500)
    assert result["optimal_action"] in {"CALL", "RAISE_POT"}
    assert result["strategy"][result["optimal_action"]] > 0.70

    # Verifica invariancia do CFRPlusEngine sob EV ponderado
    cfr = CFRPlusEngine(["A", "B", "C"])
    evs = {"A": 0.0, "B": 1.0, "C": 5.0}
    for _ in range(200):
        s = cfr.get_current_strategy()
        node_ev = sum(s[a] * evs[a] for a in evs)
        cfr.update_regrets(evs, node_ev)
    avg = cfr.get_average_strategy()
    assert avg["C"] > 0.90


def test_custo_estimado_applies_price_cliff_without_as_of() -> None:
    """Sem as_of, usa date.today() (2026-12-21 >= 2026-12-01) aplicando cliff de Argon ($4/$20)."""
    assert date.today() >= date(2026, 12, 1)
    custo_default = custo_estimado("gemini-4-argon", 1_000_000, 1_000_000)
    custo_pos_cliff = custo_estimado("gemini-4-argon", 1_000_000, 1_000_000, as_of=date(2026, 12, 1))
    custo_pre_cliff = custo_estimado("gemini-4-argon", 1_000_000, 1_000_000, as_of=date(2026, 11, 30))
    assert custo_default == pytest.approx(custo_pos_cliff)
    assert custo_default > custo_pre_cliff
