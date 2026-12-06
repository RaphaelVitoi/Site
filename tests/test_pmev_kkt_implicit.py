"""Testes matematicos e contratuais de diferenciacao implicita KKT offline (PMev v2)."""

from __future__ import annotations

import math

import numpy as np
from pydantic import ValidationError
import pytest

from core.game_theory_schemas import KktImplicitCalibrationRequest, KktObservationSchema
from engine.pmev_kkt_implicit import (
    OfflineEquilibriumObservation,
    calibrate_pmev_theta_offline,
    differentiate_equilibrium_kkt,
    evaluate_offline_loss_and_grad,
    solve_regularized_equilibrium,
)
from engine.pmev_spec import InsufficientDataCalibrationError


def _sample_basis() -> tuple[np.ndarray, np.ndarray]:
    base = np.array(
        [
            [1.2, -0.4, 0.3],
            [-0.7, 0.9, -0.2],
            [0.4, -0.6, 1.1],
        ],
        dtype=np.float64,
    )
    basis = np.array(
        [
            [[0.5, 0.0, -0.2], [0.1, 0.4, 0.0], [-0.3, 0.2, 0.5]],
            [[-0.2, 0.6, 0.1], [0.3, -0.4, 0.2], [0.0, 0.5, -0.1]],
            [[0.1, -0.3, 0.4], [-0.2, 0.2, 0.3], [0.5, -0.1, 0.2]],
        ],
        dtype=np.float64,
    )
    return base, basis


def test_regularized_equilibrium_kkt_conditions() -> None:
    base, _ = _sample_basis()
    sol = solve_regularized_equilibrium(base, tau=0.15)
    assert sol.converged is True
    assert sol.kkt_residual < 1e-11
    assert math.isclose(sum(sol.hero_strategy), 1.0, abs_tol=1e-12)
    assert math.isclose(sum(sol.villain_strategy), 1.0, abs_tol=1e-12)
    assert all(p > 0.0 for p in (*sol.hero_strategy, *sol.villain_strategy))


def test_implicit_jacobian_matches_central_finite_differences() -> None:
    base, basis = _sample_basis()
    tau = 0.2
    jac = differentiate_equilibrium_kkt(base, basis, tau=tau)
    dx_an = np.asarray(jac.d_hero_d_theta, dtype=np.float64)
    dy_an = np.asarray(jac.d_villain_d_theta, dtype=np.float64)

    # Mass conservation along tangent directions: sum_i dx_i/dtheta_k == 0
    for k in range(basis.shape[0]):
        assert abs(float(np.sum(dx_an[:, k]))) < 1e-10
        assert abs(float(np.sum(dy_an[:, k]))) < 1e-10

    eps = 1e-6
    dx_fd = np.zeros_like(dx_an)
    dy_fd = np.zeros_like(dy_an)
    for k in range(basis.shape[0]):
        sp = solve_regularized_equilibrium(base + eps * basis[k], tau=tau)
        sm = solve_regularized_equilibrium(base - eps * basis[k], tau=tau)
        dx_fd[:, k] = (np.asarray(sp.hero_strategy) - np.asarray(sm.hero_strategy)) / (2.0 * eps)
        dy_fd[:, k] = (np.asarray(sp.villain_strategy) - np.asarray(sm.villain_strategy)) / (2.0 * eps)

    assert float(np.max(np.abs(dx_an - dx_fd))) < 1e-6
    assert float(np.max(np.abs(dy_an - dy_fd))) < 1e-6


@pytest.mark.parametrize("loss_type", ["kl", "mse"])
def test_adjoint_gradient_matches_central_finite_differences(loss_type: str) -> None:
    base, basis = _sample_basis()
    b2 = basis[:2]
    obs = [
        OfflineEquilibriumObservation(
            base_payoff=base,
            payoff_basis=b2,
            target_hero=np.array([0.5, 0.3, 0.2]),
            target_villain=np.array([0.2, 0.4, 0.4]),
            weight=1.0,
        ),
        OfflineEquilibriumObservation(
            base_payoff=base * 0.6 + 0.2,
            payoff_basis=b2 * 1.1,
            target_hero=np.array([0.25, 0.5, 0.25]),
            target_villain=np.array([0.4, 0.3, 0.3]),
            weight=1.5,
        ),
    ]
    theta = np.array([0.15, -0.25], dtype=np.float64)
    prior = np.array([0.05, 0.05], dtype=np.float64)
    _, grad_adj, max_res = evaluate_offline_loss_and_grad(
        theta,
        obs,
        tau=0.2,
        l2_reg=1e-3,
        theta_prior=prior,
        loss_type=loss_type,  # type: ignore[arg-type]
    )
    assert max_res < 1e-11

    eps = 1e-6
    grad_fd = np.zeros_like(grad_adj)
    for k in range(2):
        tp = theta.copy()
        tm = theta.copy()
        tp[k] += eps
        tm[k] -= eps
        lp, _, _ = evaluate_offline_loss_and_grad(
            tp,
            obs,
            tau=0.2,
            l2_reg=1e-3,
            theta_prior=prior,
            loss_type=loss_type,  # type: ignore[arg-type]
        )
        lm, _, _ = evaluate_offline_loss_and_grad(
            tm,
            obs,
            tau=0.2,
            l2_reg=1e-3,
            theta_prior=prior,
            loss_type=loss_type,  # type: ignore[arg-type]
        )
        grad_fd[k] = (lp - lm) / (2.0 * eps)

    assert float(np.max(np.abs(grad_adj - grad_fd))) < 1e-6


def test_offline_calibration_recovers_ground_truth_theta() -> None:
    rng = np.random.default_rng(42)
    theta_true = np.array([0.35, -0.20], dtype=np.float64)
    tau = 0.2
    observations: list[OfflineEquilibriumObservation] = []

    for _ in range(4):
        base = rng.normal(0.0, 0.5, size=(3, 3))
        basis = rng.normal(0.0, 0.7, size=(2, 3, 3))
        payoff_true = base + np.tensordot(theta_true, basis, axes=(0, 0))
        sol_true = solve_regularized_equilibrium(payoff_true, tau=tau)
        observations.append(
            OfflineEquilibriumObservation(
                base_payoff=base,
                payoff_basis=basis,
                target_hero=np.asarray(sol_true.hero_strategy, dtype=np.float64),
                target_villain=np.asarray(sol_true.villain_strategy, dtype=np.float64),
            )
        )

    cal = calibrate_pmev_theta_offline(
        observations,
        theta_init=[0.0, 0.0],
        tau=tau,
        l2_reg=1e-8,
        loss_type="kl",
        min_samples=3,
    )
    assert cal.converged is True
    assert cal.max_kkt_residual < 1e-11
    assert cal.final_loss < 0.01 * cal.initial_loss
    assert abs(cal.theta_opt[0] - float(theta_true[0])) < 1e-3
    assert abs(cal.theta_opt[1] - float(theta_true[1])) < 1e-3


def test_offline_calibration_governance_guardrails_and_schemas() -> None:
    base, basis = _sample_basis()
    obs = [
        OfflineEquilibriumObservation(
            base_payoff=base,
            payoff_basis=basis[:2],
            target_hero=np.array([0.4, 0.3, 0.3]),
            target_villain=np.array([0.3, 0.4, 0.3]),
        )
    ]
    with pytest.raises(InsufficientDataCalibrationError, match="DADOS INSUFICIENTES"):
        calibrate_pmev_theta_offline(obs, [0.0, 0.0], min_samples=3)

    schema_obs = KktObservationSchema(
        base_payoff=[[1.0, -1.0], [-1.0, 1.0]],
        payoff_basis=[[[0.5, 0.0], [0.0, -0.5]]],
        target_hero=[0.5, 0.5],
        target_villain=[0.5, 0.5],
    )
    req = KktImplicitCalibrationRequest(
        observations=[schema_obs, schema_obs, schema_obs],
        theta_init=[0.0],
        min_samples=3,
    )
    assert req.loss_type == "kl"

    with pytest.raises(ValidationError, match="Insufficient samples"):
        KktImplicitCalibrationRequest(
            observations=[schema_obs],
            theta_init=[0.0],
            min_samples=3,
        )

    sol = solve_regularized_equilibrium(base, tau=0.2)
    with pytest.raises(ValueError, match="solution.tau must match tau parameter"):
        differentiate_equilibrium_kkt(base, basis, tau=0.1, solution=sol)
