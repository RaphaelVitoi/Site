"""PMev v2 -- Mean-Field Games 1D (HJB + Fokker-Planck) para Dinamica de Stacks em Torneios.

Sistema acoplado em grade unidimensional de stacks s in [0, s_max] sobre o horizonte [0, T]:
  - Backward Hamilton-Jacobi-Bellman (HJB) implícito upwind (M-matriz tridiagonal):
      du/dt + max_{alpha in [alpha_min, alpha_max]} { (edge_drift * alpha - blind_drift) du/ds
        + 0.5 * sigma^2 * d^2 u / ds^2 + r_surv(mu, t) - 0.5 * c * alpha^2 } = 0
  - Forward Fokker-Planck (FPK) conservativo upwind (fluxo absorvente em s = 0):
      dmu/dt + d((edge_drift * alpha* - blind_drift) * mu)/ds - 0.5 * sigma^2 * d^2 mu / ds^2 = 0

Formalismo exploratorio PMev v2: substitui permutacoes O(N!) por densidade continua de stacks,
declarando premissas, unidades e conservacao exata de massa (sobreviventes + eliminados = 1).
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from math import isfinite

import numpy as np
from numpy.typing import NDArray
from scipy.linalg import solve_banded  # type: ignore[import-untyped]
from scipy.stats import spearmanr  # type: ignore[import-untyped]

from engine.icm_matrix import calculate_malmuth_harville_icm
from engine.pmev_spec import Provenance

MFG_ENGINE_VERSION = "0.2.0-pmev-v2"
MFG_SOLVER_ID = "pmev-mfg-1d-hjb-fpk"

MFG_ASSUMPTIONS: tuple[str, ...] = (
    "mean-field-symmetric-stack-density-limit",
    "absorbing-elimination-boundary-at-zero-stack",
    "quadratic-aggression-control-cost",
    "concave-terminal-equity-over-surviving-density",
)

MFG_LIMITATIONS: tuple[str, ...] = (
    "one-dimensional-continuous-stack-approximation",
    "no-discrete-table-rebalance-or-bounty-jumps",
    "macro-field-model-not-a-spot-action-tree-solver",
)


@dataclass(frozen=True, slots=True)
class Mfg1DConfig:
    """Parametros numericos e economicos para o sistema acoplado HJB + FPK 1D.

    prior_kappa (opcional): dominio (0, 1]; fonte unica do dominio e o clamp
    [0.05, 1] do feeder (engine/pmev_empirical_feeder.py _recompute_kappa).
    prior_theta (opcional): global 2d apenas proveniencia, sem efeito numerico.
    """

    grid_size: int = 64
    time_steps: int = 40
    s_max: float = 100.0
    horizon: float = 1.0
    sigma: float = 12.0
    edge_drift: float = 4.0
    blind_drift: float = 2.0
    control_cost: float = 1.0
    alpha_min: float = 0.0
    alpha_max: float = 2.0
    concavity_beta: float = 0.75
    prize_pool: float = 100.0
    bust_payout: float = 0.0
    survival_reward: float = 5.0
    max_mfg_iters: int = 80
    tol: float = 1e-6
    damping: float = 0.5
    prior_kappa: float | None = None
    prior_theta: tuple[float, float] | None = None

    def __post_init__(self) -> None:
        if self.grid_size < 16 or self.grid_size > 512:
            raise ValueError("grid_size must be in [16, 512]")
        if self.time_steps < 5 or self.time_steps > 500:
            raise ValueError("time_steps must be in [5, 500]")
        self._validate_numeric_fields()
        self._validate_bounds()

    def _validate_numeric_fields(self) -> None:
        numeric_fields = (
            self.s_max,
            self.horizon,
            self.sigma,
            self.edge_drift,
            self.blind_drift,
            self.control_cost,
            self.alpha_min,
            self.alpha_max,
            self.concavity_beta,
            self.prize_pool,
            self.bust_payout,
            self.survival_reward,
            self.tol,
            self.damping,
        )
        if not all(isfinite(v) for v in numeric_fields):
            raise ValueError("Mfg1DConfig parameters must contain only finite numbers")
        if self.prior_kappa is not None and (
            isinstance(self.prior_kappa, bool)
            or not isinstance(self.prior_kappa, (int, float))
            or not isfinite(float(self.prior_kappa))
        ):
            raise ValueError("prior_kappa must be a finite number when provided")
        if self.prior_theta is not None and (
            len(self.prior_theta) != 2 or not all(isfinite(v) for v in self.prior_theta)
        ):
            raise ValueError("prior_theta must be a finite 2-tuple when provided")

    def _validate_bounds(self) -> None:
        if self.s_max <= 0.0 or self.horizon <= 0.0 or self.sigma <= 0.0:
            raise ValueError("s_max, horizon, and sigma must be positive")
        if self.edge_drift < 0.0 or self.blind_drift < 0.0:
            raise ValueError("edge_drift and blind_drift must be non-negative")
        if self.control_cost <= 0.0:
            raise ValueError("control_cost must be positive")
        if self.alpha_max < self.alpha_min:
            raise ValueError("alpha_max must be >= alpha_min")
        if not (0.0 < self.concavity_beta <= 1.0):
            raise ValueError("concavity_beta must be in (0, 1]")
        if self.prize_pool <= 0.0 or self.bust_payout < 0.0 or self.survival_reward < 0.0:
            raise ValueError("prize_pool must be positive and bust_payout/survival_reward non-negative")
        if self.max_mfg_iters < 1:
            raise ValueError("max_mfg_iters must be >= 1")
        if self.tol <= 0.0:
            raise ValueError("tol must be positive")
        if not (0.0 < self.damping <= 1.0):
            raise ValueError("damping must be in (0, 1]")
        if self.prior_kappa is not None and not (0.0 < float(self.prior_kappa) <= 1.0):
            raise ValueError(
                "prior_kappa must be in (0, 1] when provided "
                "(single source: feeder kappa domain clamp [0.05, 1], "
                "engine/pmev_empirical_feeder.py _recompute_kappa)"
            )


@dataclass(frozen=True, slots=True)
class Mfg1DResult:
    """Superficie de equilibrio (valor HJB + densidade FPK + controle otimo) em 1D."""

    stack_grid: tuple[float, ...]
    time_grid: tuple[float, ...]
    value_surface: tuple[tuple[float, ...], ...]
    density_surface: tuple[tuple[float, ...], ...]
    bust_mass_curve: tuple[float, ...]
    optimal_control_t0: tuple[float, ...]
    marginal_value_t0: tuple[float, ...]
    converged: bool
    iterations_run: int
    fixed_point_residual: float
    max_mass_conservation_error: float
    provenance: Provenance
    assumptions: tuple[str, ...]
    limitations: tuple[str, ...]
    prior_applied: bool = False
    prior_kappa: float | None = None
    prior_theta_source: str | None = None
    prior_theta_effect: str | None = None


@dataclass(frozen=True, slots=True)
class MfgBubbleEstimate:
    """Fator de bolha e premio de risco implicitos da superficie HJB u(0, s)."""

    stack: float
    pot_delta: float
    value_base: float
    value_win: float
    value_lose: float
    bubble_factor: float
    risk_premium: float


def build_initial_stack_density(
    cfg: Mfg1DConfig,
    mean_stack: float | None = None,
    std_stack: float | None = None,
) -> NDArray[np.float64]:
    """Gera densidade inicial normalizada em s[1:] (soma * ds == 1.0) com mu[0] == 0."""
    s = np.linspace(0.0, cfg.s_max, cfg.grid_size, dtype=np.float64)
    ds = float(s[1] - s[0])
    center = 0.35 * cfg.s_max if mean_stack is None else float(mean_stack)
    spread = 0.12 * cfg.s_max if std_stack is None else float(std_stack)
    if not isfinite(center) or not isfinite(spread) or spread <= 0.0:
        raise ValueError("mean_stack must be finite and std_stack must be positive and finite")

    mu = np.zeros(cfg.grid_size, dtype=np.float64)
    raw = np.exp(-0.5 * ((s[1:] - center) / spread) ** 2)
    mass = float(np.sum(raw) * ds)
    if mass <= 1e-14:
        mu[1:] = 1.0 / ((cfg.grid_size - 1) * ds)
    else:
        mu[1:] = raw / mass
    return mu


def _validate_initial_density(
    initial_density: Sequence[float] | NDArray[np.float64],
    cfg: Mfg1DConfig,
) -> NDArray[np.float64]:
    arr = np.asarray(initial_density, dtype=np.float64)
    if arr.shape != (cfg.grid_size,):
        raise ValueError(f"initial_density length must equal grid_size ({cfg.grid_size})")
    if not bool(np.all(np.isfinite(arr))) or bool(np.any(arr < 0.0)):
        raise ValueError("initial_density must contain only finite non-negative numbers")
    s = np.linspace(0.0, cfg.s_max, cfg.grid_size, dtype=np.float64)
    ds = float(s[1] - s[0])
    mu = arr.copy()
    mu[0] = 0.0
    mass = float(np.sum(mu[1:]) * ds)
    if mass <= 1e-12:
        raise ValueError("initial_density must have positive surviving probability mass")
    mu[1:] /= mass
    return mu


def terminal_payoff(s: NDArray[np.float64], mu_terminal: NDArray[np.float64], cfg: Mfg1DConfig) -> NDArray[np.float64]:
    """Payoff terminal concavo acoplado a densidade sobrevivente mu_terminal."""
    ds = float(s[1] - s[0])
    beta_eff = cfg.concavity_beta if cfg.prior_kappa is None else min(max(cfg.prior_kappa, 1e-9), 1.0)
    interior_utility = np.power(s[1:], beta_eff)
    denom = max(1e-12, float(np.sum(interior_utility * mu_terminal[1:]) * ds))
    g = np.empty_like(s)
    g[0] = cfg.bust_payout
    g[1:] = cfg.bust_payout + cfg.prize_pool * (interior_utility / denom)
    return g


def _solve_hjb_backward(
    mu_surface: NDArray[np.float64],
    bust_curve: NDArray[np.float64],
    cfg: Mfg1DConfig,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Resolve HJB regressivamente usando discretizacao upwind implicita (M-matriz)."""
    m = cfg.grid_size
    n_t = cfg.time_steps
    k_len = m - 1
    s = np.linspace(0.0, cfg.s_max, m, dtype=np.float64)
    ds = float(s[1] - s[0])
    dt = cfg.horizon / float(n_t)
    diff = 0.5 * cfg.sigma * cfg.sigma
    inv_ds = 1.0 / ds
    diff_inv_ds2 = diff / (ds * ds)

    u_surface = np.zeros((n_t + 1, m), dtype=np.float64)
    alpha_surface = np.zeros((n_t + 1, m), dtype=np.float64)
    u_surface[n_t] = terminal_payoff(s, mu_surface[n_t], cfg)

    ab = np.zeros((3, k_len), dtype=np.float64)

    for n in range(n_t - 1, -1, -1):
        u_next = u_surface[n + 1]
        du_ds = np.zeros(m, dtype=np.float64)
        du_ds[1 : m - 1] = (u_next[2:m] - u_next[1 : m - 1]) * inv_ds
        du_ds[m - 1] = 0.0

        drift_eff = cfg.edge_drift if cfg.prior_kappa is None else cfg.edge_drift * cfg.prior_kappa
        alpha = np.clip((drift_eff / cfg.control_cost) * du_ds, cfg.alpha_min, cfg.alpha_max)
        alpha_surface[n] = alpha

        v = drift_eff * alpha - cfg.blind_drift
        v_pos = np.maximum(v, 0.0)
        v_neg = np.minimum(v, 0.0)

        sub = dt * (-v_neg[1:m] * inv_ds + diff_inv_ds2)
        sup = dt * (v_pos[1:m] * inv_ds + diff_inv_ds2)
        sup_diag = sup.copy()
        sup_diag[-1] = 0.0

        ab.fill(0.0)
        ab[1, :] = 1.0 + sub + sup_diag
        if k_len > 1:
            ab[0, 1:] = -sup[:-1]
            ab[2, :-1] = -sub[1:]

        survival_eff = cfg.survival_reward if cfg.prior_kappa is None else cfg.survival_reward * cfg.prior_kappa
        r_surv = survival_eff * float(bust_curve[n])
        running = r_surv - 0.5 * cfg.control_cost * (alpha[1:m] * alpha[1:m])
        rhs = u_next[1:m] + dt * running
        rhs[0] += sub[0] * cfg.bust_payout

        sol = solve_banded((1, 1), ab, rhs, overwrite_ab=False, overwrite_b=False)
        u_surface[n, 0] = cfg.bust_payout
        u_surface[n, 1:m] = sol

    alpha_surface[n_t] = alpha_surface[n_t - 1]
    return u_surface, alpha_surface


def _solve_fpk_forward(
    mu0: NDArray[np.float64],
    alpha_surface: NDArray[np.float64],
    cfg: Mfg1DConfig,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Resolve equacao de Fokker-Planck conservativa para frente com barreira absorvente em s = 0."""
    m = cfg.grid_size
    n_t = cfg.time_steps
    k_len = m - 1
    ds = cfg.s_max / float(m - 1)
    dt = cfg.horizon / float(n_t)
    diff = 0.5 * cfg.sigma * cfg.sigma
    dt_over_ds = dt / ds
    diff_over_ds = diff / ds

    mu_surface = np.zeros((n_t + 1, m), dtype=np.float64)
    bust_curve = np.zeros(n_t + 1, dtype=np.float64)
    mu_surface[0] = mu0
    bust_curve[0] = max(0.0, 1.0 - float(np.sum(mu0[1:]) * ds))

    ab = np.zeros((3, k_len), dtype=np.float64)

    drift_eff = cfg.edge_drift if cfg.prior_kappa is None else cfg.edge_drift * cfg.prior_kappa

    for n in range(n_t):
        alpha = alpha_surface[n]
        v = drift_eff * alpha - cfg.blind_drift
        v_pos = np.maximum(v[1:m], 0.0)
        v_neg = np.minimum(v[1:m], 0.0)

        out_right = dt_over_ds * (v_pos + diff_over_ds)
        out_right[-1] = 0.0
        out_left = dt_over_ds * (-v_neg + diff_over_ds)

        ab.fill(0.0)
        ab[1, :] = 1.0 + out_right + out_left
        if k_len > 1:
            ab[0, 1:] = -out_left[1:]
            ab[2, :-1] = -out_right[:-1]

        mu_next = solve_banded((1, 1), ab, mu_surface[n, 1:m], overwrite_ab=False, overwrite_b=False)
        if float(np.min(mu_next)) < -1e-10:
            raise RuntimeError("FPK solve violated M-matrix non-negativity invariant")
        mu_next = np.maximum(mu_next, 0.0)
        mu_surface[n + 1, 0] = 0.0
        mu_surface[n + 1, 1:m] = mu_next

        bust_flux = dt * float(-v_neg[0] + diff_over_ds) * float(mu_next[0])
        bust_curve[n + 1] = float(bust_curve[n]) + bust_flux

    return mu_surface, bust_curve


def solve_pmev_mfg_1d(
    config: Mfg1DConfig | None = None,
    initial_density: Sequence[float] | NDArray[np.float64] | None = None,
) -> Mfg1DResult:
    """Resolve o ponto fixo MFG 1D (HJB regressivo + FPK progressivo) por iteracao amortecida."""
    cfg = config if config is not None else Mfg1DConfig()
    s = np.linspace(0.0, cfg.s_max, cfg.grid_size, dtype=np.float64)
    t_grid = np.linspace(0.0, cfg.horizon, cfg.time_steps + 1, dtype=np.float64)
    ds = float(s[1] - s[0])

    mu0 = (
        build_initial_stack_density(cfg) if initial_density is None else _validate_initial_density(initial_density, cfg)
    )

    mu_surface = np.repeat(mu0[np.newaxis, :], cfg.time_steps + 1, axis=0)
    bust_curve = np.zeros(cfg.time_steps + 1, dtype=np.float64)
    u_surface = np.zeros((cfg.time_steps + 1, cfg.grid_size), dtype=np.float64)

    residual = float("inf")
    converged = False
    iters_run = 0
    omega = cfg.damping

    for it in range(1, cfg.max_mfg_iters + 1):
        iters_run = it
        u_new, alpha_new = _solve_hjb_backward(mu_surface, bust_curve, cfg)
        mu_new, bust_new = _solve_fpk_forward(mu0, alpha_new, cfg)

        res_mu = float(np.max(np.sum(np.abs(mu_new - mu_surface), axis=1) * ds))
        if it == 1:
            residual = res_mu
        else:
            u_scale = 1.0 + float(np.max(np.abs(u_new)))
            res_u = float(np.max(np.abs(u_new - u_surface)) / u_scale)
            residual = max(res_mu, res_u)

        mu_surface = (1.0 - omega) * mu_surface + omega * mu_new
        bust_curve = (1.0 - omega) * bust_curve + omega * bust_new
        u_surface = u_new

        if it >= 2 and residual <= cfg.tol:
            converged = True
            break

    # Final HJB/FPK consistency evaluation for exact mass accounting at the last iterate
    u_surface, alpha_surface = _solve_hjb_backward(mu_surface, bust_curve, cfg)
    mu_final, bust_final = _solve_fpk_forward(mu0, alpha_surface, cfg)
    if converged:
        mu_surface = mu_final
        bust_curve = bust_final

    total_mass = bust_curve + np.sum(mu_surface[:, 1:], axis=1) * ds
    max_mass_error = float(np.max(np.abs(total_mass - 1.0)))
    marginal_t0 = np.gradient(u_surface[0], ds)

    return Mfg1DResult(
        stack_grid=tuple(float(v) for v in s),
        time_grid=tuple(float(v) for v in t_grid),
        value_surface=tuple(tuple(float(x) for x in row) for row in u_surface),
        density_surface=tuple(tuple(float(x) for x in row) for row in mu_surface),
        bust_mass_curve=tuple(float(v) for v in bust_curve),
        optimal_control_t0=tuple(float(v) for v in alpha_surface[0]),
        marginal_value_t0=tuple(float(v) for v in marginal_t0),
        converged=converged,
        iterations_run=iters_run,
        fixed_point_residual=residual,
        max_mass_conservation_error=max_mass_error,
        provenance=Provenance(
            engine_version=MFG_ENGINE_VERSION,
            solver_id=MFG_SOLVER_ID,
            iterations=iters_run,
            nash_distance_epsilon=residual,
        ),
        assumptions=MFG_ASSUMPTIONS,
        limitations=MFG_LIMITATIONS,
        prior_applied=cfg.prior_kappa is not None,
        prior_kappa=cfg.prior_kappa,
        prior_theta_source="global_h6_offline_kkt_oos" if cfg.prior_theta is not None else None,
        prior_theta_effect="none_provenance_only" if cfg.prior_theta is not None else None,
    )


def evaluate_mfg_bubble_factor(
    result: Mfg1DResult,
    stack: float,
    pot_delta: float,
) -> MfgBubbleEstimate:
    """Calcula Bubble Factor e Risk Premium via interpolacao da superficie u(0, s)."""
    s_grid = np.asarray(result.stack_grid, dtype=np.float64)
    u0 = np.asarray(result.value_surface[0], dtype=np.float64)
    s_max = float(s_grid[-1])
    if not isfinite(stack) or stack < 0.0 or stack > s_max:
        raise ValueError(f"stack must be finite and in [0, {s_max}]")
    if not isfinite(pot_delta) or pot_delta <= 0.0:
        raise ValueError("pot_delta must be finite and positive")

    val_base = float(np.interp(stack, s_grid, u0))
    val_win = float(np.interp(min(s_max, stack + pot_delta), s_grid, u0))
    val_lose = float(np.interp(max(0.0, stack - pot_delta), s_grid, u0))

    delta_win = max(1e-12, val_win - val_base)
    delta_lose = max(0.0, val_base - val_lose)
    bf = delta_lose / delta_win
    rp = (bf - 1.0) / (bf + 1.0)

    return MfgBubbleEstimate(
        stack=float(stack),
        pot_delta=float(pot_delta),
        value_base=val_base,
        value_win=val_win,
        value_lose=val_lose,
        bubble_factor=float(bf),
        risk_premium=float(rp),
    )


def compare_mfg_vs_icm_bubble_curve(
    stacks: Sequence[float],
    payouts: Sequence[float],
    config: Mfg1DConfig | None = None,
) -> dict[str, object]:
    """Compara monotonicidade ordinal de equidade entre Malmuth-Harville ICM e MFG 1D."""
    stack_list = [float(s) for s in stacks]
    payout_list = [float(p) for p in payouts]
    if not stack_list or not payout_list:
        raise ValueError("stacks and payouts must be non-empty")
    icm_values = calculate_malmuth_harville_icm(stack_list, payout_list)

    max_stack = max(stack_list)
    cfg = config if config is not None else Mfg1DConfig(s_max=max(100.0, max_stack * 1.5))
    if max_stack > cfg.s_max:
        raise ValueError("stacks cannot exceed Mfg1DConfig.s_max")

    mean_s = float(np.mean(stack_list))
    std_s = max(float(np.std(stack_list)), 0.1 * cfg.s_max)
    mu0 = build_initial_stack_density(cfg, mean_stack=mean_s, std_stack=std_s)
    mfg_res = solve_pmev_mfg_1d(cfg, initial_density=mu0)

    s_grid = np.asarray(mfg_res.stack_grid, dtype=np.float64)
    u0 = np.asarray(mfg_res.value_surface[0], dtype=np.float64)
    mfg_values = [float(np.interp(s, s_grid, u0)) for s in stack_list]

    corr_stat, _ = spearmanr(icm_values, mfg_values)
    rho = float(np.asarray(corr_stat, dtype=np.float64).item())
    if not isfinite(rho):
        rho = 1.0 if len(set(stack_list)) == 1 else 0.0

    return {
        "stacks": stack_list,
        "icm_equities": icm_values,
        "mfg_values": mfg_values,
        "spearman_rank_correlation": rho,
        "mfg_converged": mfg_res.converged,
        "mfg_mass_error": mfg_res.max_mass_conservation_error,
        "assumptions": list(mfg_res.assumptions),
        "limitations": list(mfg_res.limitations),
    }
