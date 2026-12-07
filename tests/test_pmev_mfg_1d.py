"""Testes matematicos e contratuais do motor Mean-Field Games 1D (HJB + Fokker-Planck)."""

from __future__ import annotations

import math

from pydantic import ValidationError
import pytest

from core.game_theory_schemas import Mfg1DRequest
from engine.pmev_mfg_1d import (
    Mfg1DConfig,
    compare_mfg_vs_icm_bubble_curve,
    evaluate_mfg_bubble_factor,
    solve_pmev_mfg_1d,
)


def test_mfg_1d_mass_conservation_monotonicity_and_boundary() -> None:
    cfg = Mfg1DConfig(grid_size=64, time_steps=40, bust_payout=2.5)
    res = solve_pmev_mfg_1d(cfg)

    assert res.converged is True
    assert res.fixed_point_residual <= cfg.tol
    assert res.max_mass_conservation_error < 1e-10

    for row_mu in res.density_surface:
        assert row_mu[0] == 0.0
        assert all(val >= 0.0 for val in row_mu)

    for row_u in res.value_surface:
        assert math.isclose(row_u[0], cfg.bust_payout, abs_tol=1e-12)

    u0 = res.value_surface[0]
    for i in range(len(u0) - 1):
        assert u0[i + 1] >= u0[i] - 1e-10


def test_mfg_1d_chipev_linear_limit() -> None:
    cfg = Mfg1DConfig(
        grid_size=80,
        time_steps=30,
        s_max=100.0,
        sigma=1.0,
        edge_drift=0.0,
        blind_drift=0.0,
        concavity_beta=1.0,
        survival_reward=0.0,
    )
    res = solve_pmev_mfg_1d(cfg)
    assert res.converged is True
    assert res.max_mass_conservation_error < 1e-10

    bf = evaluate_mfg_bubble_factor(res, stack=50.0, pot_delta=10.0)
    assert abs(bf.bubble_factor - 1.0) < 0.02
    assert abs(bf.risk_premium) < 0.02


def test_mfg_1d_concave_bubble_regime_and_icm_comparison() -> None:
    cfg = Mfg1DConfig(
        grid_size=80,
        time_steps=40,
        concavity_beta=0.6,
        survival_reward=10.0,
    )
    res = solve_pmev_mfg_1d(cfg)
    assert res.converged is True
    assert res.max_mass_conservation_error < 1e-10

    bf_short = evaluate_mfg_bubble_factor(res, stack=20.0, pot_delta=10.0)
    bf_deep = evaluate_mfg_bubble_factor(res, stack=60.0, pot_delta=10.0)
    assert bf_short.bubble_factor > 1.05
    assert bf_short.risk_premium > 0.02
    assert bf_short.risk_premium > bf_deep.risk_premium

    comparison = compare_mfg_vs_icm_bubble_curve(
        [15.0, 25.0, 40.0, 60.0],
        [50.0, 30.0, 20.0],
    )
    rho = comparison["spearman_rank_correlation"]
    assert isinstance(rho, float)
    assert rho >= 0.99
    assert comparison["mfg_converged"] is True
    assert float(comparison["mfg_mass_error"]) < 1e-10  # type: ignore[arg-type]


def test_mfg_1d_rejects_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="grid_size"):
        Mfg1DConfig(grid_size=4)
    with pytest.raises(ValueError, match="concavity_beta"):
        Mfg1DConfig(concavity_beta=1.5)

    cfg = Mfg1DConfig(grid_size=32, time_steps=10)
    with pytest.raises(ValueError, match="positive surviving probability mass"):
        solve_pmev_mfg_1d(cfg, initial_density=[0.0] * 32)

    with pytest.raises(ValidationError):
        Mfg1DRequest.model_validate({"alpha_min": 2.0, "alpha_max": 1.0})

    with pytest.raises(ValueError, match="non-empty"):
        compare_mfg_vs_icm_bubble_curve([], [100.0])
