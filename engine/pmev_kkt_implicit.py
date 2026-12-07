"""PMev v2 -- Diferenciacao Implicita Offline sobre Condicoes KKT (Quantal/Entropy-Regularized Nash).

Formula o equilibrio soma-zero regularizado por entropia de Shannon (tau > 0):
    max_{x in Delta_m} min_{y in Delta_n}  x^T A(theta) y + tau H(x) - tau H(y)

Condicoes KKT exatas F(x, y, lambda_x, lambda_y; theta) = 0:
    A(theta) y - tau (ln x + 1) - lambda_x 1_m = 0
    A(theta)^T x + tau (ln y + 1) - lambda_y 1_n = 0
    sum(x) - 1 = 0
    sum(y) - 1 = 0

A aplicacao do Teorema da Funcao Implicita (J_z * dz/dtheta = -J_theta) e modo adjunto
permitem calibrar parametros estruturais PMev offline via L-BFGS-B sem diferenciação
atraves de loops iterativos ou dependencias pesadas de grafo (JAX/Enzyme).
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from math import isfinite
from typing import Literal

import numpy as np
from numpy.typing import NDArray
from scipy.linalg import solve as dense_solve  # type: ignore[import-untyped]
from scipy.optimize import minimize  # type: ignore[import-untyped]

from engine.pmev_spec import InsufficientDataCalibrationError, Provenance

KKT_ENGINE_VERSION = "0.2.0-pmev-v2"
KKT_SOLVER_ID = "pmev-kkt-implicit-offline"

KKT_ASSUMPTIONS: tuple[str, ...] = (
    "entropy-regularized-bilinear-saddle-point",
    "interior-simplex-strict-positivity",
    "linear-payoff-parameterization-a0-plus-sum-theta-bk",
    "offline-batch-calibration-only",
)

KKT_LIMITATIONS: tuple[str, ...] = (
    "requires-positive-temperature-tau-for-smooth-kkt-invertibility",
    "dense-jacobian-factorization-o-m-plus-n-cubed-for-offline-spots",
    "no-online-per-request-gradient-updates",
)


@dataclass(frozen=True, slots=True)
class RegularizedEquilibrium:
    """Equilibrio KKT interior regularizado por entropia."""

    hero_strategy: tuple[float, ...]
    villain_strategy: tuple[float, ...]
    lambda_hero: float
    lambda_villain: float
    game_value: float
    tau: float
    kkt_residual: float
    iterations_run: int
    converged: bool


@dataclass(frozen=True, slots=True)
class KktJacobianResult:
    """Sensibilidade exata d(x*, y*)/d(theta) obtida via Teorema da Funcao Implicita."""

    equilibrium: RegularizedEquilibrium
    d_hero_d_theta: tuple[tuple[float, ...], ...]
    d_villain_d_theta: tuple[tuple[float, ...], ...]
    condition_number: float


@dataclass(frozen=True, slots=True)
class OfflineEquilibriumObservation:
    """Observacao empirica para calibracao offline de parametros theta."""

    base_payoff: NDArray[np.float64]
    payoff_basis: NDArray[np.float64]
    target_hero: NDArray[np.float64]
    target_villain: NDArray[np.float64]
    weight: float = 1.0

    def __post_init__(self) -> None:
        base = np.asarray(self.base_payoff, dtype=np.float64)
        basis = np.asarray(self.payoff_basis, dtype=np.float64)
        t_hero = np.asarray(self.target_hero, dtype=np.float64)
        t_vill = np.asarray(self.target_villain, dtype=np.float64)

        if base.ndim != 2 or base.shape[0] < 1 or base.shape[1] < 1:
            raise ValueError("base_payoff must be a non-empty 2D array")
        m, n = base.shape
        if basis.ndim != 3 or basis.shape[0] < 1 or basis.shape[1:] != (m, n):
            raise ValueError("payoff_basis must have shape (p, m, n) with p >= 1")
        if t_hero.shape != (m,) or t_vill.shape != (n,):
            raise ValueError("target_hero and target_villain must match (m,) and (n,)")
        if not all(bool(np.all(np.isfinite(arr))) for arr in (base, basis, t_hero, t_vill)):
            raise ValueError("Observation arrays must contain only finite numbers")
        if bool(np.any(t_hero < 0.0)) or bool(np.any(t_vill < 0.0)):
            raise ValueError("target distributions must be non-negative")
        sum_h = float(np.sum(t_hero))
        sum_v = float(np.sum(t_vill))
        if abs(sum_h - 1.0) > 1e-6 or abs(sum_v - 1.0) > 1e-6:
            raise ValueError("target distributions must sum to 1.0 within 1e-6")
        if not isfinite(self.weight) or self.weight <= 0.0:
            raise ValueError("weight must be finite and positive")

        object.__setattr__(self, "base_payoff", base)
        object.__setattr__(self, "payoff_basis", basis)
        object.__setattr__(self, "target_hero", t_hero / sum_h)
        object.__setattr__(self, "target_villain", t_vill / sum_v)
        object.__setattr__(self, "weight", float(self.weight))


@dataclass(frozen=True, slots=True)
class KktCalibrationResult:
    """Resultado completo da calibracao batch offline via KKT implicito."""

    theta_opt: tuple[float, ...]
    theta_init: tuple[float, ...]
    initial_loss: float
    final_loss: float
    grad_norm: float
    iterations: int
    converged: bool
    max_kkt_residual: float
    n_observations: int
    loss_type: Literal["kl", "mse"]
    provenance: Provenance
    assumptions: tuple[str, ...]
    limitations: tuple[str, ...]


def _stable_softmax(logits: NDArray[np.float64]) -> NDArray[np.float64]:
    shifted = logits - float(np.max(logits))
    exp_v = np.exp(shifted)
    return exp_v / float(np.sum(exp_v))


def _kkt_residual_vector(
    payoff: NDArray[np.float64],
    x: NDArray[np.float64],
    y: NDArray[np.float64],
    lam_x: float,
    lam_y: float,
    tau: float,
) -> NDArray[np.float64]:
    fx = payoff @ y - tau * (np.log(x) + 1.0) - lam_x
    fy = payoff.T @ x + tau * (np.log(y) + 1.0) - lam_y
    flx = np.array([float(np.sum(x)) - 1.0], dtype=np.float64)
    fly = np.array([float(np.sum(y)) - 1.0], dtype=np.float64)
    return np.concatenate([fx, fy, flx, fly])


def _build_kkt_jacobian(
    payoff: NDArray[np.float64],
    x: NDArray[np.float64],
    y: NDArray[np.float64],
    tau: float,
) -> NDArray[np.float64]:
    m, n = payoff.shape
    dim = m + n + 2
    jac = np.zeros((dim, dim), dtype=np.float64)

    jac[:m, :m] = -np.diag(tau / np.maximum(x, 1e-15))
    jac[:m, m : m + n] = payoff
    jac[:m, m + n] = -1.0

    jac[m : m + n, :m] = payoff.T
    jac[m : m + n, m : m + n] = np.diag(tau / np.maximum(y, 1e-15))
    jac[m : m + n, m + n + 1] = -1.0

    jac[m + n, :m] = 1.0
    jac[m + n + 1, m : m + n] = 1.0
    return jac


def _max_positive_step(vec: NDArray[np.float64], delta: NDArray[np.float64]) -> float:
    step = 1.0
    neg_mask = delta < 0.0
    if bool(np.any(neg_mask)):
        ratios = (vec[neg_mask] - 1e-15) / (-delta[neg_mask])
        min_ratio = float(np.min(ratios))
        if min_ratio < step:
            step = max(1e-8, 0.99 * min_ratio)
    return step


def _validate_kkt_inputs(
    payoff: NDArray[np.float64],
    tau: float,
    tol: float,
    max_iters: int,
) -> None:
    if payoff.ndim != 2 or payoff.shape[0] < 1 or payoff.shape[1] < 1:
        raise ValueError("payoff_matrix must be a non-empty 2D array")
    if not bool(np.all(np.isfinite(payoff))):
        raise ValueError("payoff_matrix must contain only finite numbers")
    if not isfinite(tau) or tau <= 0.0:
        raise ValueError("tau must be finite and positive")
    if not isfinite(tol) or tol <= 0.0:
        raise ValueError("tol must be finite and positive")
    if max_iters < 1:
        raise ValueError("max_iters must be >= 1")


def _warm_start_quantal(
    payoff: NDArray[np.float64],
    tau: float,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    m, n = payoff.shape
    x = np.full(m, 1.0 / m, dtype=np.float64)
    y = np.full(n, 1.0 / n, dtype=np.float64)
    for _ in range(30):
        x_br = _stable_softmax((payoff @ y) / tau)
        y_br = _stable_softmax(-(payoff.T @ x) / tau)
        x = np.maximum(1e-14, 0.5 * x + 0.5 * x_br)
        y = np.maximum(1e-14, 0.5 * y + 0.5 * y_br)
        x /= float(np.sum(x))
        y /= float(np.sum(y))
    return x, y


def _line_search_kkt_step(
    payoff: NDArray[np.float64],
    x: NDArray[np.float64],
    y: NDArray[np.float64],
    lam_x: float,
    lam_y: float,
    step_dir: NDArray[np.float64],
    res_norm: float,
    res_vec: NDArray[np.float64],
    tau: float,
    tol: float,
) -> tuple[bool, NDArray[np.float64], NDArray[np.float64], float, float, NDArray[np.float64], float]:
    m, n = payoff.shape
    dx = step_dir[:m]
    dy = step_dir[m : m + n]
    dlx = float(step_dir[m + n])
    dly = float(step_dir[m + n + 1])

    alpha = min(_max_positive_step(x, dx), _max_positive_step(y, dy))
    for _ in range(25):
        x_cand = x + alpha * dx
        y_cand = y + alpha * dy
        if bool(np.all(x_cand > 1e-15)) and bool(np.all(y_cand > 1e-15)):
            lx_cand = lam_x + alpha * dlx
            ly_cand = lam_y + alpha * dly
            cand_res = _kkt_residual_vector(payoff, x_cand, y_cand, lx_cand, ly_cand, tau)
            cand_norm = float(np.max(np.abs(cand_res)))
            if cand_norm < res_norm or cand_norm <= tol:
                return True, x_cand, y_cand, lx_cand, ly_cand, cand_res, cand_norm
        alpha *= 0.5
    return False, x, y, lam_x, lam_y, res_vec, res_norm


def solve_regularized_equilibrium(
    payoff_matrix: NDArray[np.float64],
    *,
    tau: float = 0.1,
    tol: float = 1e-12,
    max_iters: int = 80,
) -> RegularizedEquilibrium:
    """Resolve equilibrio KKT regularizado via warm-start logit + Newton-Raphson com line search."""
    payoff = np.asarray(payoff_matrix, dtype=np.float64)
    _validate_kkt_inputs(payoff, tau, tol, max_iters)

    x, y = _warm_start_quantal(payoff, tau)
    lam_x = float(np.mean(payoff @ y - tau * (np.log(x) + 1.0)))
    lam_y = float(np.mean(payoff.T @ x + tau * (np.log(y) + 1.0)))

    res_vec = _kkt_residual_vector(payoff, x, y, lam_x, lam_y, tau)
    res_norm = float(np.max(np.abs(res_vec)))
    iters_run = 0
    converged = res_norm <= tol

    for it in range(1, max_iters + 1):
        if converged:
            break
        iters_run = it
        jac = _build_kkt_jacobian(payoff, x, y, tau)
        step_dir = dense_solve(jac, -res_vec)
        accepted, x, y, lam_x, lam_y, res_vec, res_norm = _line_search_kkt_step(
            payoff, x, y, lam_x, lam_y, step_dir, res_norm, res_vec, tau, tol
        )
        if not accepted:
            break
        if res_norm <= tol:
            converged = True
            break

    game_value = float(x @ (payoff @ y))
    return RegularizedEquilibrium(
        hero_strategy=tuple(float(v) for v in x),
        villain_strategy=tuple(float(v) for v in y),
        lambda_hero=lam_x,
        lambda_villain=lam_y,
        game_value=game_value,
        tau=float(tau),
        kkt_residual=res_norm,
        iterations_run=iters_run,
        converged=converged,
    )


def differentiate_equilibrium_kkt(
    payoff_matrix: NDArray[np.float64],
    payoff_derivatives: NDArray[np.float64],
    *,
    tau: float = 0.1,
    solution: RegularizedEquilibrium | None = None,
) -> KktJacobianResult:
    """Calcula Jacobianos exatos dx*/dtheta e dy*/dtheta por derivacao implicita KKT."""
    payoff = np.asarray(payoff_matrix, dtype=np.float64)
    basis = np.asarray(payoff_derivatives, dtype=np.float64)
    if payoff.ndim != 2:
        raise ValueError("payoff_matrix must be 2D")
    m, n = payoff.shape
    if basis.ndim != 3 or basis.shape[0] < 1 or basis.shape[1:] != (m, n):
        raise ValueError("payoff_derivatives must have shape (p, m, n) with p >= 1")
    if not bool(np.all(np.isfinite(basis))):
        raise ValueError("payoff_derivatives must contain only finite numbers")

    if solution is not None:
        if len(solution.hero_strategy) != m or len(solution.villain_strategy) != n:
            raise ValueError("solution strategy lengths must match payoff_matrix dimensions")
        if abs(solution.tau - tau) > 1e-12:
            raise ValueError("solution.tau must match tau parameter")
        sol = solution
    else:
        sol = solve_regularized_equilibrium(payoff, tau=tau)
    x = np.asarray(sol.hero_strategy, dtype=np.float64)
    y = np.asarray(sol.villain_strategy, dtype=np.float64)
    p = basis.shape[0]

    jac_z = _build_kkt_jacobian(payoff, x, y, tau)
    jac_theta = np.zeros((m + n + 2, p), dtype=np.float64)
    for k in range(p):
        bk = basis[k]
        jac_theta[:m, k] = bk @ y
        jac_theta[m : m + n, k] = bk.T @ x

    dz_dtheta = dense_solve(jac_z, -jac_theta)
    dx_dtheta = dz_dtheta[:m, :]
    dy_dtheta = dz_dtheta[m : m + n, :]
    cond = float(np.linalg.cond(jac_z))

    return KktJacobianResult(
        equilibrium=sol,
        d_hero_d_theta=tuple(tuple(float(v) for v in row) for row in dx_dtheta),
        d_villain_d_theta=tuple(tuple(float(v) for v in row) for row in dy_dtheta),
        condition_number=cond,
    )


def _observation_loss_and_strategy_grad(
    pred: NDArray[np.float64],
    target: NDArray[np.float64],
    loss_type: Literal["kl", "mse"],
) -> tuple[float, NDArray[np.float64]]:
    eps = 1e-15
    safe_pred = np.maximum(pred, eps)
    if loss_type == "kl":
        safe_target = np.maximum(target, eps)
        kl = float(np.sum(np.where(target > 0.0, target * np.log(safe_target / safe_pred), 0.0)))
        grad = -target / safe_pred
        return kl, grad
    diff = pred - target
    mse = 0.5 * float(np.sum(diff * diff))
    return mse, diff


def evaluate_offline_loss_and_grad(
    theta: Sequence[float] | NDArray[np.float64],
    observations: Sequence[OfflineEquilibriumObservation],
    *,
    tau: float = 0.1,
    l2_reg: float = 1e-4,
    theta_prior: Sequence[float] | NDArray[np.float64] | None = None,
    loss_type: Literal["kl", "mse"] = "kl",
) -> tuple[float, NDArray[np.float64], float]:
    """Calcula perda empirica + gradiente exato wrt theta usando o sistema adjunto J_z^T nu = -dL/dz."""
    if not observations:
        raise ValueError("observations must be non-empty")
    if loss_type not in ("kl", "mse"):
        raise ValueError("loss_type must be 'kl' or 'mse'")
    if not isfinite(l2_reg) or l2_reg < 0.0:
        raise ValueError("l2_reg must be finite and non-negative")

    theta_arr = np.asarray(theta, dtype=np.float64)
    p = theta_arr.shape[0]
    if theta_arr.ndim != 1 or p < 1 or not bool(np.all(np.isfinite(theta_arr))):
        raise ValueError("theta must be a non-empty finite 1D vector")

    prior = np.zeros(p, dtype=np.float64) if theta_prior is None else np.asarray(theta_prior, dtype=np.float64)
    if prior.shape != (p,) or not bool(np.all(np.isfinite(prior))):
        raise ValueError("theta_prior must match theta shape and be finite")

    total_weight = sum(obs.weight for obs in observations)
    total_loss = 0.0
    grad_theta = np.zeros(p, dtype=np.float64)
    max_kkt_res = 0.0

    for obs in observations:
        if obs.payoff_basis.shape[0] != p:
            raise ValueError("Every observation payoff_basis first dimension must equal len(theta)")
        payoff = obs.base_payoff + np.tensordot(theta_arr, obs.payoff_basis, axes=(0, 0))
        sol = solve_regularized_equilibrium(payoff, tau=tau)
        max_kkt_res = max(max_kkt_res, sol.kkt_residual)

        x = np.asarray(sol.hero_strategy, dtype=np.float64)
        y = np.asarray(sol.villain_strategy, dtype=np.float64)
        m, n = payoff.shape

        loss_h, grad_x = _observation_loss_and_strategy_grad(x, obs.target_hero, loss_type)
        loss_v, grad_y = _observation_loss_and_strategy_grad(y, obs.target_villain, loss_type)
        w = obs.weight / total_weight
        total_loss += w * (loss_h + loss_v)

        jac_z = _build_kkt_jacobian(payoff, x, y, tau)
        grad_z = np.concatenate([w * grad_x, w * grad_y, np.zeros(2, dtype=np.float64)])
        nu = dense_solve(jac_z.T, -grad_z)
        nu_x = nu[:m]
        nu_y = nu[m : m + n]

        for k in range(p):
            bk = obs.payoff_basis[k]
            grad_theta[k] += float(nu_x @ (bk @ y) + nu_y @ (bk.T @ x))

    diff_prior = theta_arr - prior
    total_loss += 0.5 * l2_reg * float(np.dot(diff_prior, diff_prior))
    grad_theta += l2_reg * diff_prior
    return float(total_loss), grad_theta, float(max_kkt_res)


def calibrate_pmev_theta_offline(
    observations: Sequence[OfflineEquilibriumObservation],
    theta_init: Sequence[float] | NDArray[np.float64],
    *,
    tau: float = 0.1,
    l2_reg: float = 1e-4,
    loss_type: Literal["kl", "mse"] = "kl",
    bounds: Sequence[tuple[float | None, float | None]] | None = None,
    min_samples: int = 3,
    max_opt_iters: int = 200,
) -> KktCalibrationResult:
    """Calibra theta offline por L-BFGS-B sobre gradientes exatos de equilibrio KKT."""
    if min_samples < 1:
        raise ValueError("min_samples must be >= 1")
    if len(observations) < min_samples:
        raise InsufficientDataCalibrationError(
            f"DADOS INSUFICIENTES ({len(observations)} < {min_samples}) -- NENHUMA CALIBRACAO PLANEJADA"
        )
    if max_opt_iters < 1:
        raise ValueError("max_opt_iters must be >= 1")

    theta0 = np.asarray(theta_init, dtype=np.float64).copy()
    init_loss, _, _ = evaluate_offline_loss_and_grad(
        theta0,
        observations,
        tau=tau,
        l2_reg=l2_reg,
        theta_prior=theta0,
        loss_type=loss_type,
    )

    last_max_kkt = 0.0

    def _objective(vec: NDArray[np.float64]) -> tuple[float, NDArray[np.float64]]:
        nonlocal last_max_kkt
        loss, grad, max_res = evaluate_offline_loss_and_grad(
            vec,
            observations,
            tau=tau,
            l2_reg=l2_reg,
            theta_prior=theta0,
            loss_type=loss_type,
        )
        last_max_kkt = max_res
        return loss, grad

    opt = minimize(
        _objective,
        theta0,
        method="L-BFGS-B",
        jac=True,
        bounds=bounds,
        options={"maxiter": max_opt_iters, "ftol": 1e-12, "gtol": 1e-8},
    )

    theta_opt = np.asarray(opt.x, dtype=np.float64)
    final_loss, final_grad, max_res = evaluate_offline_loss_and_grad(
        theta_opt,
        observations,
        tau=tau,
        l2_reg=l2_reg,
        theta_prior=theta0,
        loss_type=loss_type,
    )
    last_max_kkt = max(last_max_kkt, max_res)
    grad_norm = float(np.linalg.norm(final_grad))
    nit = int(getattr(opt, "nit", 0))

    return KktCalibrationResult(
        theta_opt=tuple(float(v) for v in theta_opt),
        theta_init=tuple(float(v) for v in theta0),
        initial_loss=init_loss,
        final_loss=final_loss,
        grad_norm=grad_norm,
        iterations=nit,
        converged=bool(opt.success),
        max_kkt_residual=last_max_kkt,
        n_observations=len(observations),
        loss_type=loss_type,
        provenance=Provenance(
            engine_version=KKT_ENGINE_VERSION,
            solver_id=KKT_SOLVER_ID,
            iterations=nit,
            nash_distance_epsilon=last_max_kkt,
        ),
        assumptions=KKT_ASSUMPTIONS,
        limitations=KKT_LIMITATIONS,
    )
