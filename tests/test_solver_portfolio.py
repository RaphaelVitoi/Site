"""Testes do roteador de portfolio de solvers e crosscheck LP HiGHS."""

from __future__ import annotations

import importlib.util
import math

import pytest

from engine.matrix_free_equilibrium import solve_matrix_game_pdhg
from engine.solver_portfolio import (
    ProblemClass,
    probe_solver_portfolio,
    select_solver_for_problem,
    solve_lp_highs,
    solve_zero_sum_game_lp_highs,
)


def test_probe_solver_portfolio_reports_real_runtime_state() -> None:
    probed = probe_solver_portfolio()
    for installed_id in (
        "z3",
        "scipy-highs",
        "matrix-free-pdhg",
        "pmev-mfg-1d",
        "pmev-kkt-implicit",
        "lancedb",
        "pyarrow",
    ):
        assert installed_id in probed
        assert probed[installed_id].available is True
        assert probed[installed_id].version is not None

    for optional_id in ("duckdb", "polars", "cvc5", "bitwuzla", "highspy", "clarabel", "ortools"):
        assert optional_id in probed
        entry = probed[optional_id]
        expected_available = importlib.util.find_spec(entry.package) is not None
        assert entry.available is expected_available
        assert (entry.version is not None) is entry.available

    problem_classes: tuple[ProblemClass, ...] = (
        "smt_verification",
        "zero_sum_equilibrium",
        "lp_mip_optimization",
        "mfg_macro_tournament",
        "kkt_offline_calibration",
        "vector_columnar_analytics",
    )
    for cls in problem_classes:
        sel = select_solver_for_problem(cls)
        assert probed[sel.selected_solver].available is True


def test_highs_lp_crosscheck_matches_pdhg_clairvoyance_nash() -> None:
    lp_basic = solve_lp_highs([1.0, 2.0], a_ub=[[-1.0, -1.0]], b_ub=[-3.0])
    assert lp_basic.success is True
    assert lp_basic.objective_value is not None
    assert math.isclose(lp_basic.objective_value, 3.0, abs_tol=1e-9)

    payoff = [[1.5, 0.5], [0.5, 1.0]]
    lp_game = solve_zero_sum_game_lp_highs(payoff)
    pdhg = solve_matrix_game_pdhg([1.5, 0.5, 0.5, 1.0], 2, 2, max_iters=4000, tol=1e-7)

    assert math.isclose(float(lp_game["game_value"]), 5.0 / 6.0, abs_tol=1e-9)  # type: ignore[arg-type]
    assert math.isclose(float(lp_game["game_value"]), pdhg.game_value, abs_tol=1e-4)  # type: ignore[arg-type]

    hero_lp = lp_game["hero_strategy"]
    vill_lp = lp_game["villain_strategy"]
    assert isinstance(hero_lp, list)
    assert isinstance(vill_lp, list)
    assert math.isclose(hero_lp[0], 1.0 / 3.0, abs_tol=1e-9)
    assert math.isclose(hero_lp[1], 2.0 / 3.0, abs_tol=1e-9)
    assert math.isclose(vill_lp[0], 1.0 / 3.0, abs_tol=1e-9)
    assert math.isclose(vill_lp[1], 2.0 / 3.0, abs_tol=1e-9)


def test_portfolio_rejects_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="Unsupported problem_class"):
        select_solver_for_problem("invalid_class")  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="finite"):
        solve_lp_highs([float("nan")])
