"""Testes unitarios do motor Matrix-Free Last-Iterate (OGDA/PDHG) + ponte PBS."""

from __future__ import annotations

import math

from pydantic import ValidationError
import pytest

from core.game_theory_schemas import (
    MatrixFreeEquilibriumRequest,
    PbsSubgamePayoffRequest,
    RebelPbsEvaluateRequest,
)
from engine.game_theory_solvers import PublicBeliefState
from engine.matrix_free_equilibrium import (
    CsrPayoffMatrix,
    project_simplex,
    solve_matrix_game_ogda,
    solve_matrix_game_pdhg,
    solve_pbs_subgame,
    solve_sparse_game_pdhg,
)


def test_simplex_projection_exactness() -> None:
    proj = project_simplex([0.2, 0.9, -0.5, 0.4])
    assert math.isclose(sum(proj), 1.0, abs_tol=1e-12)
    assert all(p >= 0.0 for p in proj)
    assert proj[2] == 0.0


def test_matching_pennies_and_rps_last_iterate_convergence() -> None:
    mp_ogda = solve_matrix_game_ogda([1.0, -1.0, -1.0, 1.0], 2, 2, max_iters=2000, tol=1e-7)
    mp_pdhg = solve_matrix_game_pdhg([1.0, -1.0, -1.0, 1.0], 2, 2, max_iters=2000, tol=1e-7)
    for sol in (mp_ogda, mp_pdhg):
        assert sol.duality_gap < 1e-5
        assert abs(sol.game_value) < 1e-5
        assert math.isclose(sol.hero_strategy[0], 0.5, abs_tol=1e-4)
        assert math.isclose(sol.villain_strategy[0], 0.5, abs_tol=1e-4)

    rps = [0.0, -1.0, 1.0, 1.0, 0.0, -1.0, -1.0, 1.0, 0.0]
    rps_sol = solve_matrix_game_pdhg(rps, 3, 3, max_iters=2000, tol=1e-7)
    assert rps_sol.duality_gap < 1e-5
    for prob in (*rps_sol.hero_strategy, *rps_sol.villain_strategy):
        assert math.isclose(prob, 1.0 / 3.0, abs_tol=1e-4)


def test_clairvoyance_asymmetric_river_hits_exact_nash() -> None:
    sol = solve_matrix_game_pdhg([1.5, 0.5, 0.5, 1.0], 2, 2, max_iters=4000, tol=1e-7)
    assert sol.duality_gap < 1e-5
    assert math.isclose(sol.game_value, 5.0 / 6.0, abs_tol=1e-4)
    assert math.isclose(sol.hero_strategy[0], 1.0 / 3.0, abs_tol=1e-4)
    assert math.isclose(sol.hero_strategy[1], 2.0 / 3.0, abs_tol=1e-4)
    assert math.isclose(sol.villain_strategy[0], 1.0 / 3.0, abs_tol=1e-4)
    assert math.isclose(sol.villain_strategy[1], 2.0 / 3.0, abs_tol=1e-4)


def test_sparse_csr_pdhg_matches_dense_pdhg() -> None:
    dense = [0.0, 2.0, 0.0, -1.0, 0.0, 1.5, 0.5, -2.0, 0.0]
    csr = CsrPayoffMatrix(
        rows=3,
        cols=3,
        row_ptr=(0, 1, 3, 5),
        col_idx=(1, 0, 2, 0, 1),
        values=(2.0, -1.0, 1.5, 0.5, -2.0),
    )
    dense_sol = solve_matrix_game_pdhg(dense, 3, 3, max_iters=1500, tol=1e-7)
    sparse_sol = solve_sparse_game_pdhg(csr, max_iters=1500, tol=1e-7)

    assert dense_sol.iterations_run == sparse_sol.iterations_run
    assert math.isclose(dense_sol.game_value, sparse_sol.game_value, abs_tol=1e-12)
    for a, b in zip(dense_sol.hero_strategy, sparse_sol.hero_strategy, strict=True):
        assert math.isclose(a, b, abs_tol=1e-12)


def test_pbs_subgame_and_schemas() -> None:
    pbs = PublicBeliefState.from_ranges(
        ["Ah", "Kd", "2c"],
        1.0,
        {"AsAc": 0.5, "7d2s": 0.5},
        {"KhQs": 0.5, "JsTs": 0.5},
    )
    out = solve_pbs_subgame(
        pbs,
        ["CheckBluff", "BetBluff"],
        ["Call", "Fold"],
        [1.5, 0.5, 0.5, 1.0],
        max_iters=4000,
        tol=1e-7,
    )
    assert out["converged"] is True
    hero_policy = out["hero_policy"]
    assert isinstance(hero_policy, dict)
    assert math.isclose(float(hero_policy["BetBluff"]), 2.0 / 3.0, abs_tol=1e-4)

    req = MatrixFreeEquilibriumRequest(payoffs=[1.0, -1.0, -1.0, 1.0], rows=2, cols=2)
    assert req.algorithm == "pdhg"

    with pytest.raises(ValidationError):
        MatrixFreeEquilibriumRequest(payoffs=[1.0, 2.0], rows=2, cols=2)

    with pytest.raises(ValidationError):
        PbsSubgamePayoffRequest(
            pbs=RebelPbsEvaluateRequest(board=["Ah"], pot=1.0, hero_range={"AA": 1.0}, villain_range={"KK": 1.0}),
            hero_actions=["Bet", "Check"],
            villain_actions=["Call"],
            payoff_matrix=[1.0],
        )


def test_rejects_invalid_matrix_inputs() -> None:
    with pytest.raises(ValueError, match="finite"):
        solve_matrix_game_ogda([math.nan, 0.0, 0.0, 1.0], 2, 2)
    with pytest.raises(ValueError, match="out of bounds"):
        CsrPayoffMatrix(rows=2, cols=2, row_ptr=(0, 1, 1), col_idx=(4,), values=(1.0,))


def test_rejects_duplicate_action_labels_and_handles_seed1_orthogonal_matrix() -> None:
    pbs = PublicBeliefState.from_ranges(["Ah"], 1.0, {"AA": 1.0}, {"KK": 1.0})
    with pytest.raises(ValueError, match="hero_actions must contain unique labels"):
        solve_pbs_subgame(pbs, ["Bet", "Bet"], ["Call", "Fold"], [1.0, 0.0, 0.0, 1.0])
    with pytest.raises(ValueError, match="villain_actions must contain unique labels"):
        solve_pbs_subgame(pbs, ["Check", "Bet"], ["Fold", "Fold"], [1.0, 0.0, 0.0, 1.0])

    with pytest.raises(ValidationError):
        PbsSubgamePayoffRequest(
            pbs=RebelPbsEvaluateRequest(board=["Ah"], pot=1.0, hero_range={"AA": 1.0}, villain_range={"KK": 1.0}),
            hero_actions=["Bet", "Bet"],
            villain_actions=["Call"],
            payoff_matrix=[1.0, 0.0],
        )

    # Rank-1 matrix orthogonal to seed 1 [1.31, 1.62]
    v_orth = (1.62, -1.31)
    rank1 = [
        v_orth[0] * v_orth[0],
        v_orth[0] * v_orth[1],
        v_orth[1] * v_orth[0],
        v_orth[1] * v_orth[1],
    ]
    sol = solve_matrix_game_pdhg(rank1, 2, 2, max_iters=3000, tol=1e-6)
    assert sol.spectral_norm > 0.0
    assert sol.duality_gap < 1e-5
