"""H2: Local OLS mediation test for the Kim (2025) stack residual.

Evaluates whether the raw relationship between stack share and ICM survival
threshold distortion attenuates significantly (p < 0.05) when PMev/ICM
curvature covariates Z_PMev = [bubble_factor, risk_premium] are added to the
regression, paired with a mandatory linear WTA/ChipEV null falsification
control where Z_PMev must NOT spuriously attenuate beta_stack.

Data regime is declared explicitly: this module runs on a deterministic
structural ICM panel with an analytical null control, never claiming external
empirical HM2/Kim dataset access that does not exist in the repository.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray
from scipy.stats import t as student_t  # type: ignore[import-untyped]

from engine.icm_matrix import calculate_malmuth_harville_icm

__all__ = [
    "OlsMediationMetrics",
    "evaluate_h2_kim_mediation",
    "fit_ols_mediation",
]


@dataclass(frozen=True, slots=True)
class OlsMediationMetrics:
    """Summary metrics from raw vs PMev-controlled OLS mediation regressions."""

    beta_stack_raw: float
    beta_stack_controlled: float
    attenuation_ratio: float
    p_value_controlled: float
    p_value_mediation: float
    r2_raw: float
    r2_controlled: float
    n_obs: int


def _ols_fit(x: NDArray[np.float64], y: NDArray[np.float64]) -> tuple[NDArray[np.float64], NDArray[np.float64], float]:
    """Fit ordinary least squares via lstsq and return (coef, se, r2)."""
    n, k = x.shape
    if n <= k:
        raise ValueError(f"OLS requires n_obs ({n}) > n_params ({k}).")
    coef, _, _, _ = np.linalg.lstsq(x, y, rcond=None)
    resid = y - x @ coef
    sse = float(np.dot(resid, resid))
    y_centered = y - float(np.mean(y))
    sst = float(np.dot(y_centered, y_centered))
    r2 = 1.0 - (sse / sst) if sst > 1e-15 else 1.0
    sigma2 = sse / float(n - k)
    xtx_inv = np.linalg.pinv(x.T @ x)
    var_coef = np.maximum(np.diag(xtx_inv) * sigma2, 0.0)
    se = np.sqrt(var_coef)
    return coef, se, float(r2)


def _two_sided_t_pvalue(stat: float, df: int) -> float:
    if df <= 0:
        return 1.0
    return float(2.0 * student_t.sf(abs(stat), df=df))


def _bootstrap_mediation_pvalue(
    y: NDArray[np.float64],
    x_raw: NDArray[np.float64],
    x_ctrl: NDArray[np.float64],
    *,
    seed: int = 20261213,
    n_boot: int = 500,
) -> float:
    """Two-sided paired bootstrap p-value for H0: beta_stack_raw - beta_stack_ctrl == 0."""
    n = y.shape[0]
    rng = np.random.default_rng(seed)
    diffs = np.empty(n_boot, dtype=np.float64)
    for b in range(n_boot):
        idx = rng.integers(0, n, size=n)
        coef_raw_b, _, _, _ = np.linalg.lstsq(x_raw[idx], y[idx], rcond=None)
        coef_ctrl_b, _, _, _ = np.linalg.lstsq(x_ctrl[idx], y[idx], rcond=None)
        diffs[b] = float(coef_raw_b[1] - coef_ctrl_b[1])
    mean_diff = float(np.mean(diffs))
    se_diff = float(np.std(diffs, ddof=1))
    if se_diff <= 1e-12:
        return 1.0
    z_stat = mean_diff / se_diff
    return _two_sided_t_pvalue(z_stat, n - x_ctrl.shape[1])


def fit_ols_mediation(
    y: NDArray[np.float64],
    stack_x: NDArray[np.float64],
    z_pmev: NDArray[np.float64],
    *,
    seed: int = 20261213,
) -> OlsMediationMetrics:
    """Compare y ~ 1 + stack_x against y ~ 1 + stack_x + Z_PMev.

    Computes attenuation ratio (1 - |beta_ctrl| / |beta_raw|) and a paired
    bootstrap two-sided significance test for the change (beta_raw - beta_ctrl).
    """
    y_arr = np.asarray(y, dtype=np.float64).reshape(-1)
    s_arr = np.asarray(stack_x, dtype=np.float64).reshape(-1)
    z_arr = np.asarray(z_pmev, dtype=np.float64)
    if z_arr.ndim == 1:
        z_arr = z_arr.reshape(-1, 1)

    n = y_arr.shape[0]
    if s_arr.shape[0] != n or z_arr.shape[0] != n:
        raise ValueError("y, stack_x, and z_pmev must share the same number of rows.")
    if n < z_arr.shape[1] + 5:
        raise ValueError("Insufficient observations for OLS mediation regression.")

    ones = np.ones((n, 1), dtype=np.float64)
    x_raw = np.hstack([ones, s_arr.reshape(-1, 1)])
    x_ctrl = np.hstack([ones, s_arr.reshape(-1, 1), z_arr])

    coef_raw, _, r2_raw = _ols_fit(x_raw, y_arr)
    coef_ctrl, se_ctrl, r2_ctrl = _ols_fit(x_ctrl, y_arr)

    beta_raw = float(coef_raw[1])
    beta_ctrl = float(coef_ctrl[1])
    attenuation = 0.0 if abs(beta_raw) <= 1e-12 else 1.0 - abs(beta_ctrl) / abs(beta_raw)

    df_ctrl = n - x_ctrl.shape[1]
    t_ctrl = beta_ctrl / se_ctrl[1] if se_ctrl[1] > 1e-15 else 0.0
    p_ctrl = _two_sided_t_pvalue(t_ctrl, df_ctrl)
    p_med = _bootstrap_mediation_pvalue(y_arr, x_raw, x_ctrl, seed=seed)

    return OlsMediationMetrics(
        beta_stack_raw=round(beta_raw, 6),
        beta_stack_controlled=round(beta_ctrl, 6),
        attenuation_ratio=round(float(attenuation), 6),
        p_value_controlled=round(float(p_ctrl), 8),
        p_value_mediation=round(float(p_med), 8),
        r2_raw=round(r2_raw, 6),
        r2_controlled=round(r2_ctrl, 6),
        n_obs=n,
    )


def _compute_hero_icm_covariates(stacks: list[float], payouts: list[float]) -> tuple[float, float, float]:
    """Return (bubble_factor, risk_premium, icm_eq_premium) for hero (seat 0 vs seat 1)."""
    base = calculate_malmuth_harville_icm(stacks, payouts)
    eff = min(stacks[0], stacks[1])
    win_stacks = list(stacks)
    win_stacks[0] += eff
    win_stacks[1] -= eff
    lose_stacks = list(stacks)
    lose_stacks[0] -= eff
    lose_stacks[1] += eff

    delta_win = max(1e-6, calculate_malmuth_harville_icm(win_stacks, payouts)[0] - base[0])
    delta_lose = max(1e-6, base[0] - calculate_malmuth_harville_icm(lose_stacks, payouts)[0])
    bf = delta_lose / delta_win
    rp = (bf - 1.0) / (bf + 1.0)
    # Non-linear all-in required equity distortion above 50% ChipEV baseline.
    eq_premium = (bf / (bf + 1.0)) - 0.50
    return float(bf), float(rp), float(eq_premium)


def _build_structural_panel(
    seed: int, n_samples: int
) -> tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.float64]]:
    """Build deterministic 4-player non-WTA bubble/FT panel with exact ICM covariates."""
    rng = np.random.default_rng(seed)
    payouts = [50.0, 30.0, 20.0]
    stack_vals = np.empty(n_samples, dtype=np.float64)
    z_vals = np.empty((n_samples, 2), dtype=np.float64)
    y_vals = np.empty(n_samples, dtype=np.float64)

    for idx in range(n_samples):
        hero = float(rng.uniform(4.0, 36.0))
        villain = float(rng.uniform(8.0, 32.0))
        opp2 = float(rng.uniform(6.0, 28.0))
        opp3 = float(rng.uniform(4.0, 24.0))
        stacks = [hero, villain, opp2, opp3]
        bf, rp, eq_premium = _compute_hero_icm_covariates(stacks, payouts)
        stack_share = hero / sum(stacks)

        # Response: noisy observed risk-aversion distortion around true ICM threshold premium.
        noise = float(rng.normal(0.0, 0.015))
        y_vals[idx] = eq_premium + noise
        stack_vals[idx] = stack_share
        z_vals[idx, 0] = bf
        z_vals[idx, 1] = rp

    return y_vals, stack_vals, z_vals


def _build_null_control_panel(
    seed: int, n_samples: int
) -> tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.float64]]:
    """Build WTA/ChipEV null control where response depends strictly on linear stack share."""
    rng = np.random.default_rng(seed + 1009)
    payouts = [50.0, 30.0, 20.0]
    stack_vals = np.empty(n_samples, dtype=np.float64)
    z_vals = np.empty((n_samples, 2), dtype=np.float64)
    y_vals = np.empty(n_samples, dtype=np.float64)

    for idx in range(n_samples):
        hero = float(rng.uniform(4.0, 36.0))
        villain = float(rng.uniform(8.0, 32.0))
        opp2 = float(rng.uniform(6.0, 28.0))
        opp3 = float(rng.uniform(4.0, 24.0))
        stacks = [hero, villain, opp2, opp3]
        bf, rp, _ = _compute_hero_icm_covariates(stacks, payouts)
        stack_share = hero / sum(stacks)

        # Pure linear ChipEV/WTA process plus independent noise.
        noise = float(rng.normal(0.0, 0.015))
        y_vals[idx] = 1.25 * stack_share + noise
        stack_vals[idx] = stack_share
        z_vals[idx, 0] = bf
        z_vals[idx, 1] = rp

    return y_vals, stack_vals, z_vals


def evaluate_h2_kim_mediation(seed: int = 20261213, n_samples: int = 400) -> dict[str, Any]:
    """Evaluate H2 (Kim 2025 stack-residual mediation) with a mandatory null control."""
    if n_samples < 40:
        raise ValueError("n_samples must be >= 40 for stable OLS mediation inference.")

    y_med, s_med, z_med = _build_structural_panel(seed, n_samples)
    med_metrics = fit_ols_mediation(y_med, s_med, z_med, seed=seed)

    y_null, s_null, z_null = _build_null_control_panel(seed, n_samples)
    null_metrics = fit_ols_mediation(y_null, s_null, z_null, seed=seed + 1)

    mediated_passed = med_metrics.attenuation_ratio >= 0.50 and med_metrics.p_value_mediation < 0.05
    null_control_rejected = abs(null_metrics.attenuation_ratio) < 0.15 and null_metrics.p_value_mediation > 0.05
    verdict = "corroborada" if (mediated_passed and null_control_rejected) else "falsificada"

    return {
        "id": "H2",
        "enunciado": "Mediacao do Residuo de Kim (2025)",
        "estado_evidencia": "evidencia_computacional",
        "verdict": verdict,
        "solvers": ["pmev_kim_mediation", "icm_matrix"],
        "data_regime": "synthetic_structural_icm_panel_with_null_control",
        "seed": seed,
        "n_samples": n_samples,
        "mediated_panel": asdict(med_metrics),
        "null_control_panel": asdict(null_metrics),
        "mediated_passed": mediated_passed,
        "null_control_rejected": null_control_rejected,
        "limitations": (
            "Avaliado sobre painel estrutural deterministico com covariaveis ICM exatas e "
            "controle nulo sintetico; microdados externos do artigo Kim (2025) nao constam no repo."
        ),
    }
