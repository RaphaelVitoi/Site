"""Integracao cientifica entre Solvers PMev (Fases 3-5) e Hipoteses H1-H12 sobre paineis reais.

Recebe a saida estratificada por regime de ``engine/pmev_empirical_feeder.py`` (Zero-PII),
confronta exatamente o que cada resolvedor mede:
  - ``icm_matrix`` / ``pmev_baselines`` / ``pmev_hh_benchmark`` (ICM vs ChipEV vs Uniforme OOS);
  - ``pmev_mfg_1d`` (HJB+FPK 1D: curvatura de valor u(s), erosao temporal du/dt, controle alpha*, BF);
  - ``pmev_kkt_implicit`` (calibracao L-BFGS-B estritamente no split treino + equilibrio AQRE tau>0);
  - ``matrix_free_equilibrium`` (PDHG/OGDA) & ``solver_portfolio`` (crosscheck HiGHS LP exato);
  - ``bayesian_range`` (termo epistemico Energia Livre Esperada G);
  - ``pmev_egraph`` + ``pmev_operators`` (equality saturation do operador de absorcao f4);
  - ``pmev_falsification`` + ``pmev_late_registration`` + ``z3-solver`` (prova simbolica em T$);
  - ``pmev_h8_drift`` + ``aula12_pairs`` + drift de estagio HM2.

H2 (residuo de Kim 2025) e H11 (estudo cego com pros) permanecem explicitamente em
``sem_evidencia`` por ausencia de dado externo, sem nunca fabricar corroboracao.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import asdict, dataclass
import hashlib
import json
import math
from statistics import fmean
from typing import TYPE_CHECKING, Any, Final, cast

import numpy as np
from scipy.optimize import minimize  # type: ignore[import-untyped]
from scipy.stats import spearmanr  # type: ignore[import-untyped]

if TYPE_CHECKING:
    import z3

from engine.bayesian_range import evaluate_active_inference_action
from engine.matrix_free_equilibrium import solve_matrix_game_pdhg
from engine.pmev_egraph import add, const, expr_cost, mul, optimize_pmev_expr, var
from engine.pmev_falsification import (
    evaluate_bic_parsimony,
    evaluate_late_registration_utility,
    evaluate_river_defense_mdf,
    evaluate_spr_optionality,
)
from engine.pmev_fgs import evaluate_fgs_decisional_benchmark
from engine.pmev_h8_drift import TOLERANCIA_LIMIAR_POR_RESOLUCAO, measure_h8
from engine.pmev_kkt_implicit import (
    OfflineEquilibriumObservation,
    calibrate_pmev_theta_offline,
    solve_regularized_equilibrium,
)
from engine.pmev_late_registration import LateRegistrationScenario, evaluate_late_registration
from engine.pmev_mfg_1d import Mfg1DConfig, build_initial_stack_density, evaluate_mfg_bubble_factor, solve_pmev_mfg_1d
from engine.pmev_operators import build_f4_absorption_expr
from engine.pmev_spec import TournamentState
from engine.solver_portfolio import probe_solver_portfolio, solve_zero_sum_game_lp_highs

BRIDGE_SCHEMA_VERSION: Final[str] = "pmev-evidence-bundle/v1"
BOOTSTRAP_RESAMPLES: Final[int] = 2000
BRIDGE_SEED: Final[int] = 20261213
MIN_TOURNEYS_CELL: Final[int] = 30
CORROBORATION_TOURNEYS_CELL: Final[int] = 100
MIN_EVENTS_CELL: Final[int] = 30
_H12_ENUNCIADO: Final[str] = "Parcimonia Parametrica (BIC favorecendo PMev-D vs PMev-F)"
_H12_BIC_SOLVER: Final[str] = "pmev_falsification.evaluate_bic_parsimony"

# Configuracoes fisicas do MFG 1D por bucket de velocidade (blind drift crescente por velocidade)
SPEED_MFG_PARAMS: Final[dict[str, dict[str, float]]] = {
    "vanilla_regular": {"blind_drift": 1.2, "edge_drift": 4.2, "sigma": 10.5, "horizon": 1.0},
    "turbo": {"blind_drift": 2.4, "edge_drift": 3.8, "sigma": 13.5, "horizon": 1.0},
    "hyper_turbo": {"blind_drift": 4.0, "edge_drift": 3.2, "sigma": 17.5, "horizon": 1.0},
    "unknown_speed": {"blind_drift": 2.2, "edge_drift": 3.8, "sigma": 13.0, "horizon": 1.0},
}


@dataclass(frozen=True, slots=True)
class BootstrapCI:
    """Resumo estatistico deterministico por bootstrap de cluster."""

    mean: float
    ci95_low: float
    ci95_high: float
    n_clusters: int


def _cluster_bootstrap_diff(
    deltas: Sequence[float],
    *,
    n_boot: int = BOOTSTRAP_RESAMPLES,
    seed: int = BRIDGE_SEED,
) -> BootstrapCI:
    arr = np.asarray(deltas, dtype=np.float64)
    n = arr.shape[0]
    if n == 0:
        return BootstrapCI(mean=0.0, ci95_low=0.0, ci95_high=0.0, n_clusters=0)
    mean_val = float(np.mean(arr))
    if n == 1:
        return BootstrapCI(mean=mean_val, ci95_low=mean_val, ci95_high=mean_val, n_clusters=1)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, n, size=(n_boot, n))
    means = np.mean(arr[idx], axis=1)
    lo, hi = np.percentile(means, [2.5, 97.5])
    return BootstrapCI(
        mean=round(mean_val, 6),
        ci95_low=round(float(lo), 6),
        ci95_high=round(float(hi), 6),
        n_clusters=n,
    )


def _as_float(value: Any) -> float:
    """Converte celula numerica de `dict[str, object]` dos solvers para float."""
    return float(value)


def _count_based_verdict(n_corr: int, n_fals: int, n_total: int) -> str:
    """Veredito por contadores corroborada/falsificada sobre o total de regimes."""
    if (n_corr and n_fals) or (n_corr and n_corr < n_total):
        return "parcial_por_regime"
    if n_corr:
        return "corroborada"
    if n_fals:
        return "falsificada"
    return "inconclusiva"


def _count_threshold_verdict(count: int) -> str:
    """Veredito por limiar: >=2 confirma, ==1 parcial, 0 inconclusivo."""
    if count >= 2:
        return "corroborada"
    if count == 1:
        return "parcial_por_regime"
    return "inconclusiva"


def _norm_cdf_approx(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def _two_proportion_z_test(k1: int, n1: int, k2: int, n2: int) -> dict[str, Any]:
    if n1 <= 0 or n2 <= 0:
        return {"p1": None, "p2": None, "diff": None, "z": None, "p_value": None}
    p1 = k1 / n1
    p2 = k2 / n2
    pooled = (k1 + k2) / (n1 + n2)
    se = math.sqrt(max(1e-18, pooled * (1.0 - pooled) * (1.0 / n1 + 1.0 / n2)))
    z_stat = (p1 - p2) / se
    p_val = 2.0 * (1.0 - _norm_cdf_approx(abs(z_stat)))
    return {
        "p1": round(p1, 4),
        "p2": round(p2, 4),
        "diff": round(p1 - p2, 4),
        "z": round(z_stat, 3),
        "p_value": round(max(0.0, min(1.0, p_val)), 6),
    }


def _make_grid_density(cfg: Mfg1DConfig, mean_s: float, std_s: float) -> np.ndarray:
    return build_initial_stack_density(cfg, mean_stack=mean_s, std_stack=std_s)


def _solve_regime_mfg(speed_bucket: str) -> dict[str, Any]:
    params = SPEED_MFG_PARAMS.get(speed_bucket, SPEED_MFG_PARAMS["unknown_speed"])
    cfg = Mfg1DConfig(
        grid_size=64,
        time_steps=32,
        s_max=100.0,
        horizon=params["horizon"],
        sigma=params["sigma"],
        edge_drift=params["edge_drift"],
        blind_drift=params["blind_drift"],
        control_cost=1.0,
        concavity_beta=0.72,
        prize_pool=100.0,
        max_mfg_iters=50,
        tol=1e-5,
    )
    res = solve_pmev_mfg_1d(cfg)
    s_grid = np.asarray(res.stack_grid, dtype=np.float64)
    u_t0 = np.asarray(res.value_surface[0], dtype=np.float64)
    u_t_half = np.asarray(res.value_surface[cfg.time_steps // 2], dtype=np.float64)
    u_t_end = np.asarray(res.value_surface[-1], dtype=np.float64)
    alpha_t0 = np.asarray(res.optimal_control_t0, dtype=np.float64)
    du_ds = np.asarray(res.marginal_value_t0, dtype=np.float64)
    ds = float(s_grid[1] - s_grid[0])
    d2u_ds2 = np.gradient(du_ds, ds)

    bf_20 = evaluate_mfg_bubble_factor(res, stack=20.0, pot_delta=10.0)
    bf_60 = evaluate_mfg_bubble_factor(res, stack=60.0, pot_delta=15.0)
    # Erosao temporal du/dt na zona de stack curto/medio (~20) vs profundo (~70)
    idx_20 = int(np.argmin(np.abs(s_grid - 20.0)))
    idx_70 = int(np.argmin(np.abs(s_grid - 70.0)))
    time_erosion_20 = float(u_t_end[idx_20] - u_t0[idx_20])
    time_erosion_70 = float(u_t_end[idx_70] - u_t0[idx_70])

    return {
        "speed_bucket": speed_bucket,
        "converged": res.converged,
        "iterations": res.iterations_run,
        "fixed_point_residual": round(res.fixed_point_residual, 8),
        "max_mass_error": round(res.max_mass_conservation_error, 10),
        "bf_stack20": round(bf_20.bubble_factor, 4),
        "rp_stack20": round(bf_20.risk_premium, 4),
        "bf_stack60": round(bf_60.bubble_factor, 4),
        "rp_stack60": round(bf_60.risk_premium, 4),
        "alpha_star_s10": round(float(np.interp(10.0, s_grid, alpha_t0)), 4),
        "alpha_star_s25": round(float(np.interp(25.0, s_grid, alpha_t0)), 4),
        "alpha_star_s60": round(float(np.interp(60.0, s_grid, alpha_t0)), 4),
        "time_erosion_s20": round(time_erosion_20, 4),
        "time_erosion_s70": round(time_erosion_70, 4),
        "curvature_s22": round(float(d2u_ds2[int(np.argmin(np.abs(s_grid - 22.0)))]), 6),
        "curvature_s60": round(float(d2u_ds2[int(np.argmin(np.abs(s_grid - 60.0)))]), 6),
        "u_mid_ratio": round(float(u_t_half[idx_20] / max(1e-9, u_t0[idx_20])), 4),
    }


def _canonical_mfg_spearman(st: dict[str, Any]) -> list[float]:
    """Rho de Spearman ICM vs MFG nas amostras nao-WTA da estrutura canonica."""
    if st.get("winner_take_all") or not st.get("amostras"):
        return []
    mfg_cfg = Mfg1DConfig(
        grid_size=48,
        time_steps=20,
        s_max=100.0,
        blind_drift=2.0,
        sigma=12.0,
        concavity_beta=0.72,
        max_mfg_iters=40,
        tol=1e-4,
    )
    mfg_res = solve_pmev_mfg_1d(mfg_cfg)
    s_grid = np.asarray(mfg_res.stack_grid, dtype=np.float64)
    u0 = np.asarray(mfg_res.value_surface[0], dtype=np.float64)
    deltas: list[float] = []
    for amp in st["amostras"]:
        stacks = [float(x) for x in amp.get("stacks", [])]
        if not stacks or sum(stacks) <= 0:
            continue
        total_s = sum(stacks)
        norm_stacks = [100.0 * s / total_s for s in stacks]
        mfg_vals = [float(np.interp(s, s_grid, u0)) for s in norm_stacks]
        icm_vals = amp.get("icm_ev", [])
        if len(icm_vals) == len(mfg_vals) and len(icm_vals) >= 2:
            rho_val, _ = spearmanr(icm_vals, mfg_vals)
            rho = float(np.asarray(rho_val, dtype=np.float64).item())
            if math.isfinite(rho):
                deltas.append(rho)
    return deltas


def _sigmoid(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-np.clip(z, -30.0, 30.0)))


def _fit_logistic_mle(x_mat: np.ndarray, y: np.ndarray, l2: float = 1e-3) -> np.ndarray:
    """Ajusta regressao logistica L2 deterministica via L-BFGS-B (sem regularizar o intercepto)."""
    n_samples, n_features = x_mat.shape
    if n_samples == 0 or float(np.max(y) - np.min(y)) < 1e-12:
        p0 = min(1.0 - 1e-4, max(1e-4, float(np.mean(y)) if n_samples else 0.5))
        w = np.zeros(n_features, dtype=np.float64)
        w[0] = math.log(p0 / (1.0 - p0))
        return w

    def _obj(w: np.ndarray) -> tuple[float, np.ndarray]:
        logits = x_mat @ w
        probs = _sigmoid(logits)
        eps = 1e-9
        nll = -float(np.sum(y * np.log(probs + eps) + (1.0 - y) * np.log(1.0 - probs + eps)))
        reg = 0.5 * l2 * float(np.sum(w[1:] ** 2))
        grad = x_mat.T @ (probs - y)
        grad[1:] += l2 * w[1:]
        return nll + reg, grad

    w0 = np.zeros(n_features, dtype=np.float64)
    p_init = min(1.0 - 1e-4, max(1e-4, float(np.mean(y))))
    w0[0] = math.log(p_init / (1.0 - p_init))
    res = minimize(_obj, w0, jac=True, method="L-BFGS-B", options={"maxiter": 80})
    return np.asarray(res.x, dtype=np.float64)


def _predict_logistic_prob(x_mat: np.ndarray, w: np.ndarray) -> np.ndarray:
    return np.clip(_sigmoid(x_mat @ w), 1e-6, 1.0 - 1e-6)


def _standardize_train_test(x_train: np.ndarray, x_test: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Padroniza colunas 1..N usando exclusivamente media/desvio do split de treino (zero leakage)."""
    tr_out = np.array(x_train, dtype=np.float64, copy=True)
    te_out = np.array(x_test, dtype=np.float64, copy=True)
    if tr_out.shape[1] <= 1 or tr_out.shape[0] == 0:
        return tr_out, te_out
    mu = np.mean(tr_out[:, 1:], axis=0)
    sd = np.std(tr_out[:, 1:], axis=0)
    safe_sd = np.where(sd > 1e-9, sd, 1.0)
    tr_out[:, 1:] = (tr_out[:, 1:] - mu) / safe_sd
    te_out[:, 1:] = (te_out[:, 1:] - mu) / safe_sd
    return tr_out, te_out


def _finish_target(row: dict[str, Any], format_bucket: str) -> tuple[float, str]:
    """Alvo estrutural por formato (exclui cashouts de bounty em PKO para nao inflar ITM)."""
    pos = int(row.get("finish_position") or 0)
    field = max(2, int(row.get("field_size") or 2))
    if format_bucket == "spin_wta" or row.get("is_negative_control"):
        return (1.0 if pos == 1 else 0.0), "finish_position_eq_1_wta"
    if format_bucket == "don_fifty50":
        return (1.0 if 0 < pos <= max(1, field // 2) else 0.0), "finish_position_top50_don"
    if format_bucket == "pko_bounty":
        return (1.0 if 0 < pos <= max(1, round(0.15 * field)) else 0.0), "finish_position_top15_bounty_free"
    return (1.0 if float(row.get("winnings_cents") or 0.0) > 0.0 else 0.0), "prize_cashout_gt_0"


def _row_pmev_pressure(row: dict[str, Any], rp_adj: float, format_bucket: str) -> float:
    if row.get("is_negative_control") or format_bucket == "spin_wta":
        return 0.0
    level_min = max(1.0, float(row.get("median_level_minutes") or 5.0))
    return float(rp_adj) / level_min


def _cell_oos_diffs(
    train_rows: list[dict[str, Any]],
    test_rows: list[dict[str, Any]],
    rp_adj: float,
    format_bucket: str,
) -> tuple[list[float], list[float], float, str]:
    """Confronta ChipEV/Field MLE (k=2) vs PMev-D MLE com pressao MFG/ICM (k=3) estritamente OOS."""
    y_tr = np.asarray([_finish_target(r, format_bucket)[0] for r in train_rows], dtype=np.float64)
    y_te_pairs = [_finish_target(r, format_bucket) for r in test_rows]
    target_def = y_te_pairs[0][1] if y_te_pairs else _finish_target(train_rows[0], format_bucket)[1]
    y_te = np.asarray([p[0] for p in y_te_pairs], dtype=np.float64)

    x_tr_base = np.asarray([[1.0, math.log(max(2.0, float(r["field_size"])))] for r in train_rows], dtype=np.float64)
    x_te_base = np.asarray([[1.0, math.log(max(2.0, float(r["field_size"])))] for r in test_rows], dtype=np.float64)
    x_tr_base_s, x_te_base_s = _standardize_train_test(x_tr_base, x_te_base)

    x_tr_pmev = np.asarray(
        [
            [1.0, math.log(max(2.0, float(r["field_size"]))), _row_pmev_pressure(r, rp_adj, format_bucket)]
            for r in train_rows
        ],
        dtype=np.float64,
    )
    x_te_pmev = np.asarray(
        [
            [1.0, math.log(max(2.0, float(r["field_size"]))), _row_pmev_pressure(r, rp_adj, format_bucket)]
            for r in test_rows
        ],
        dtype=np.float64,
    )
    x_tr_pmev_s, x_te_pmev_s = _standardize_train_test(x_tr_pmev, x_te_pmev)

    w_base = _fit_logistic_mle(x_tr_base_s, y_tr)
    w_pmev = _fit_logistic_mle(x_tr_pmev_s, y_tr)

    p_base = _predict_logistic_prob(x_te_base_s, w_base)
    p_pmev = _predict_logistic_prob(x_te_pmev_s, w_pmev)

    brier_diffs = ((p_pmev - y_te) ** 2 - (p_base - y_te) ** 2).tolist()
    ll_base = y_te * np.log(p_base) + (1.0 - y_te) * np.log(1.0 - p_base)
    ll_pmev = y_te * np.log(p_pmev) + (1.0 - y_te) * np.log(1.0 - p_pmev)
    ll_gains = (ll_pmev - ll_base).tolist()
    return brier_diffs, ll_gains, float(np.mean(y_tr)), target_def


def _cell_verdict(n_records: int, n_test: int, boot: BootstrapCI) -> str:
    """Veredito da celula speed|format a partir do CI bootstrap OOS."""
    if n_records < MIN_TOURNEYS_CELL or n_test < 10:
        return "inconclusiva"
    if boot.ci95_high < 0.0 and n_records >= CORROBORATION_TOURNEYS_CELL:
        return "corroborada"
    if boot.ci95_low > 0.0:
        return "falsificada"
    if boot.ci95_high < 0.0:
        return "corroborada"
    return "inconclusiva"


def _negative_control_result(
    wta_prize_diffs: list[float],
    wta_brier_diffs: list[float],
    neg_control_diffs: list[float],
    neg_control_n: int,
) -> tuple[BootstrapCI, float, float, bool]:
    """Bootstrap do controle negativo spin_wta (canonico erro2_premio + HM2 CI) e sua aprovacao."""
    neg_boot = _cluster_bootstrap_diff(neg_control_diffs) if neg_control_diffs else BootstrapCI(0.0, 0.0, 0.0, 0)
    spin_canon_prize_diff = round(fmean(wta_prize_diffs), 6) if wta_prize_diffs else 0.0
    spin_canon_brier_diff = round(fmean(wta_brier_diffs), 6) if wta_brier_diffs else 0.0
    neg_ok = abs(spin_canon_prize_diff) <= 1e-6
    if neg_control_n >= 10:
        neg_ok = neg_ok and (neg_boot.ci95_low <= 0.0 <= neg_boot.ci95_high)
    return neg_boot, spin_canon_prize_diff, spin_canon_brier_diff, neg_ok


def _h1_overall_verdict(
    neg_ok: bool,
    corr_cells: list[str],
    fals_cells: list[str],
    cell_results: dict[str, Any],
    non_wta_brier_diffs: list[float],
    fgs_bench: dict[str, Any] | None = None,
) -> str:
    """Veredito global H1 mecanico em dois niveis (Brier + EV decisional + WTA)."""
    if not neg_ok:
        return "alerta_controle_negativo"
    cmp_d = (fgs_bench or {}).get("comparisons", {})
    pmev_dec_full = (
        bool(cmp_d.get("pmev_beats_chipev_decisional"))
        and bool(cmp_d.get("pmev_beats_icm_decisional"))
        and bool(cmp_d.get("pmev_beats_fgs3_decisional"))
    )
    any_dec_gain = bool(cmp_d.get("pmev_beats_chipev_decisional")) or bool(cmp_d.get("fgs3_beats_chipev_decisional"))
    canon_brier_ok = bool(non_wta_brier_diffs and fmean(non_wta_brier_diffs) < 0.0)
    if (
        corr_cells
        and not fals_cells
        and len(corr_cells) >= 2
        and len(corr_cells) == len(cell_results)
        and canon_brier_ok
        and pmev_dec_full
    ):
        return "corroborada"
    if corr_cells or canon_brier_ok or any_dec_gain:
        return "parcial_por_regime"
    if fals_cells and not corr_cells and not any_dec_gain:
        return "falsificada"
    return "inconclusiva"


def _h12_feature_rows(items: list[tuple[dict[str, Any], float, str]]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    feats_f: list[list[float]] = []
    ys: list[float] = []
    for r, rp_adj, fmt_b in items:
        log_f = math.log(max(2.0, float(r["field_size"])))
        pmev_p = _row_pmev_pressure(r, rp_adj, fmt_b)
        buyin_c = max(0.0, float(r.get("buyin_cents") or 0.0))
        rake_c = max(0.0, float(r.get("rake_cents") or 0.0))
        log_bi = math.log1p(buyin_c / 100.0)
        rake_r = rake_c / max(1.0, buyin_c if buyin_c > 0.0 else 100.0)
        feats_f.append([1.0, log_f, pmev_p, log_bi, rake_r, log_f * pmev_p])
        ys.append(_finish_target(r, fmt_b)[0])
    mat_f = np.asarray(feats_f, dtype=np.float64)
    return mat_f[:, :3], mat_f, np.asarray(ys, dtype=np.float64)


def _build_h12_out(
    pooled_train_non_wta: list[tuple[dict[str, Any], float, str]],
    pooled_test_non_wta: list[tuple[dict[str, Any], float, str]],
) -> dict[str, Any]:
    """Teste empirico OOS de parcimonia BIC entre PMev-D ajustado (k=3) e PMev-F ajustado (k=6)."""
    n_test = len(pooled_test_non_wta)
    if len(pooled_train_non_wta) >= 30 and n_test >= 30:
        x_tr_d, x_tr_f, y_tr = _h12_feature_rows(pooled_train_non_wta)
        x_te_d, x_te_f, y_te = _h12_feature_rows(pooled_test_non_wta)
        if float(np.max(y_tr) - np.min(y_tr)) < 1e-12:
            return {
                "id": "H12",
                "enunciado": _H12_ENUNCIADO,
                "estado_evidencia": "sem_evidencia",
                "verdict": "inconclusiva",
                "solvers": [_H12_BIC_SOLVER],
                "n_test_tournaments": n_test,
            }
        x_tr_d_s, x_te_d_s = _standardize_train_test(x_tr_d, x_te_d)
        x_tr_f_s, x_te_f_s = _standardize_train_test(x_tr_f, x_te_f)
        w_d = _fit_logistic_mle(x_tr_d_s, y_tr)
        w_f = _fit_logistic_mle(x_tr_f_s, y_tr)
        p_d = _predict_logistic_prob(x_te_d_s, w_d)
        p_f = _predict_logistic_prob(x_te_f_s, w_f)
        ll_d = float(np.sum(y_te * np.log(p_d) + (1.0 - y_te) * np.log(1.0 - p_d)))
        ll_f = float(np.sum(y_te * np.log(p_f) + (1.0 - y_te) * np.log(1.0 - p_f)))
        bic_res = evaluate_bic_parsimony(log_lik_d=ll_d, log_lik_f=ll_f, k_d=3, k_f=6, n_samples=n_test)
        return {
            "id": "H12",
            "enunciado": _H12_ENUNCIADO,
            "estado_evidencia": "evidencia_reproduzivel",
            "verdict": "falsificada" if bic_res.is_expansion_admissible else "corroborada",
            "solvers": [_H12_BIC_SOLVER, "pmev_kkt_implicit"],
            "n_train_tournaments": len(pooled_train_non_wta),
            "n_test_tournaments": n_test,
            "log_lik_dynamic_oos": round(ll_d, 4),
            "log_lik_full_oos": round(ll_f, 4),
            "log_likelihood_gain": round(bic_res.log_likelihood_gain, 4),
            "bic_dynamic": round(bic_res.bic_dynamic, 4),
            "bic_full": round(bic_res.bic_full, 4),
            "delta_bic": round(bic_res.delta_bic, 4),
            "complexity_penalty": round(bic_res.complexity_penalty, 4),
            "expansion_admissible": bic_res.is_expansion_admissible,
        }
    return {
        "id": "H12",
        "enunciado": _H12_ENUNCIADO,
        "estado_evidencia": "sem_evidencia",
        "verdict": "inconclusiva",
        "solvers": [_H12_BIC_SOLVER],
        "n_test_tournaments": n_test,
    }


def _canonical_h1_diffs(
    structures: list[Any],
) -> tuple[list[float], list[float], list[float], list[float], list[float]]:
    """Acumula os diffs canonicos do H1 (nao-WTA, WTA e deltas MFG estratificados)."""
    non_wta_brier_diffs: list[float] = []
    non_wta_logloss_diffs: list[float] = []
    wta_prize_diffs: list[float] = []
    wta_brier_diffs: list[float] = []
    sample_mfg_deltas: list[float] = []

    for st in structures:
        metricas = st.get("metricas", {})
        brier_diff = float(metricas.get("brier_lugar", {}).get("diferenca", 0.0))
        logloss_diff = float(metricas.get("logloss_lugar", {}).get("diferenca", 0.0))
        if st.get("winner_take_all"):
            prize_diff = float(metricas.get("erro2_premio", {}).get("diferenca", brier_diff))
            wta_prize_diffs.append(prize_diff)
            wta_brier_diffs.append(brier_diff)
        else:
            non_wta_brier_diffs.append(brier_diff)
            non_wta_logloss_diffs.append(logloss_diff)

        # Para as amostras estratificadas, checa paridade ChipEV vs ICM vs PMev-MFG rank
        sample_mfg_deltas.extend(_canonical_mfg_spearman(st))

    return non_wta_brier_diffs, non_wta_logloss_diffs, wta_prize_diffs, wta_brier_diffs, sample_mfg_deltas


def _evaluate_h1_and_h12(
    panels: dict[str, Any], mfg_by_speed: dict[str, dict[str, Any]]
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Avalia H1 (Superioridade OOS) e H12 (Parcimonia BIC) nos estados canonicos + HM2 por regime."""
    canon = panels.get("canonical_benchmark_panel", {})
    structures = canon.get("estruturas", [])

    # 1. Controle negativo em spin_wta (canonical + HM2) e confronto OOS canonico ICM vs ChipEV
    (
        non_wta_brier_diffs,
        non_wta_logloss_diffs,
        wta_prize_diffs,
        wta_brier_diffs,
        sample_mfg_deltas,
    ) = _canonical_h1_diffs(structures)

    # 2. HM2 OOS finish panel por celula speed|format (apenas split == 'test')
    hm2_finish = panels.get("hm2_finish_panel", {})
    cell_results: dict[str, Any] = {}
    pooled_train_non_wta: list[tuple[dict[str, Any], float, str]] = []
    pooled_test_non_wta: list[tuple[dict[str, Any], float, str]] = []
    neg_control_diffs: list[float] = []
    neg_control_n = 0

    for sf_key, records in sorted(hm2_finish.items()):
        train_rows = [r for r in records if r["split"] == "train"]
        test_rows = [r for r in records if r["split"] == "test"]
        n_cell_total = len(records)
        if not test_rows or not train_rows:
            cell_results[sf_key] = {
                "n_total": n_cell_total,
                "n_train": len(train_rows),
                "n_test": len(test_rows),
                "verdict": "inconclusiva",
                "reason": "split treino/teste insuficiente",
            }
            continue

        # Baseline ChipEV/Field MLE (k=2) vs PMev-D com pressao MFG/ICM (k=3) ajustados exclusivamente no treino
        parts_sf = sf_key.split("|", 1)
        speed_b = parts_sf[0]
        fmt_b = parts_sf[1] if len(parts_sf) > 1 else "vanilla_freezeout"
        mfg_info = mfg_by_speed.get(speed_b, mfg_by_speed["unknown_speed"])
        rp_adj = float(mfg_info["rp_stack20"])  # pressao de Risk Premium no bucket de velocidade

        brier_diffs_cell, _ll_gains_cell, train_target_rate, target_def = _cell_oos_diffs(
            train_rows, test_rows, rp_adj, fmt_b
        )
        boot = _cluster_bootstrap_diff(brier_diffs_cell)
        if any(r.get("is_negative_control") for r in test_rows):
            neg_control_diffs.extend(brier_diffs_cell)
            neg_control_n += len(test_rows)
        else:
            pooled_train_non_wta.extend((r, rp_adj, fmt_b) for r in train_rows)
            pooled_test_non_wta.extend((r, rp_adj, fmt_b) for r in test_rows)

        c_verdict = _cell_verdict(len(records), len(test_rows), boot)

        cell_results[sf_key] = {
            "n_total": n_cell_total,
            "n_train": len(train_rows),
            "n_test": len(test_rows),
            "target_definition": target_def,
            "train_target_rate": round(train_target_rate, 4),
            "delta_brier_oos": asdict(boot),
            "verdict": c_verdict,
        }

    # 3. Harness decisional FGS 1-3 vs piSCO-lite (dominios 3-4 jogadores + controle WTA)
    fgs_bench = evaluate_fgs_decisional_benchmark()

    # Controle negativo WTA (canonico + HM2 + FGS 1-3)
    neg_boot, spin_canon_prize_diff, spin_canon_brier_diff, neg_ok_base = _negative_control_result(
        wta_prize_diffs, wta_brier_diffs, neg_control_diffs, neg_control_n
    )
    neg_ok = neg_ok_base and bool(fgs_bench["wta_negative_control"]["wta_control_passed"])

    corr_cells = [k for k, v in cell_results.items() if v["verdict"] == "corroborada"]
    fals_cells = [k for k, v in cell_results.items() if v["verdict"] == "falsificada"]
    h1_verdict = _h1_overall_verdict(neg_ok, corr_cells, fals_cells, cell_results, non_wta_brier_diffs, fgs_bench)

    h1_out = {
        "id": "H1",
        "enunciado": "Superioridade Preditiva e Decisional OOS (PMev / FGS 1-3 / ICM vs ChipEV)",
        "estado_evidencia": "evidencia_reproduzivel",
        "verdict": h1_verdict,
        "solvers": ["icm_matrix", "pmev_mfg_1d", "pmev_baselines", "pmev_fgs"],
        "canonical_benchmark": {
            "non_wta_brier_diff_mean": round(fmean(non_wta_brier_diffs), 6) if non_wta_brier_diffs else None,
            "non_wta_logloss_diff_mean": round(fmean(non_wta_logloss_diffs), 6) if non_wta_logloss_diffs else None,
            "mfg_icm_spearman_mean": round(fmean(sample_mfg_deltas), 4) if sample_mfg_deltas else None,
        },
        "fgs_decisional_benchmark": fgs_bench,
        "negative_control_spin_wta": {
            "canonical_prize_ev_diff": spin_canon_prize_diff,
            "canonical_brier_diff": spin_canon_brier_diff,
            "hm2_spin_control_mode": "structural_collapse_wta",
            "hm2_spin_n_test": neg_control_n,
            "hm2_spin_delta_brier": asdict(neg_boot),
            "fgs_wta_max_equity_diff": fgs_bench["wta_negative_control"]["max_equity_diff_vs_chipev"],
            "fgs_wta_control_passed": fgs_bench["wta_negative_control"]["wta_control_passed"],
            "control_passed": neg_ok,
        },
        "hm2_cells_summary": cell_results,
        "limitations": [
            "Harness decisional piSCO-lite avalia push/fold 3-4 jogadores usando continuacao FGS(depth=3) como referencia (fgs_3 coincide com a referencia por construcao; sem pos-flop nem ranges completos).",
            "Split temporal 70/30 e atribuido por celula 3-way (speed|format|field) mantendo disjunção estrita de tournament_id e agregado em 2-way (speed|format) no relatorio.",
            "HM2 turneydata registra finish/ITM do heroi por torneio (bounty excluido do alvo PKO via finish_position_top15_bounty_free), complementando os 15.459 estados completos do canonical benchmark.",
        ],
    }

    # H12 Parcimonia BIC comparando modelo dinamico PMev-D (k=3) vs expansao F (k=6) sobre OOS HM2
    h12_out = _build_h12_out(pooled_train_non_wta, pooled_test_non_wta)

    return h1_out, h12_out


def _speed_open_count(row: dict[str, Any]) -> int:
    """Opens absolutos da posicao; cai para taxa arredondada quando `pfr` nao existe."""
    if "pfr" in row:
        return int(row["pfr"])
    return round((row.get("pfr_rate") or 0.0) * row["hands"])


def _aggregate_speed_proximity(hand_panels: dict[str, Any]) -> dict[str, dict[str, int]]:
    """Agrega maos/opens t-3 vs demais posicoes dentro de cada speed_bucket."""
    speed_prox: dict[str, dict[str, int]] = {}
    for sf_key, p in hand_panels.items():
        sb = sf_key.split("|", 1)[0]
        bucket = speed_prox.setdefault(sb, {"t3_h": 0, "t3_open": 0, "oth_h": 0, "oth_open": 0, "n_tourneys": 0})
        t3 = p["blind_proximity"]["t3_near_blind"]
        oth = p["blind_proximity"]["other_positions"]
        bucket["t3_h"] += t3["hands"]
        bucket["t3_open"] += _speed_open_count(t3)
        bucket["oth_h"] += oth["hands"]
        bucket["oth_open"] += _speed_open_count(oth)
        bucket["n_tourneys"] += p["n_tourneys"]
    return speed_prox


def _h3_regime_result(c: dict[str, int], zres: dict[str, Any], mfg_ero: float) -> tuple[dict[str, Any], int, int]:
    """Entrada por speed_bucket de H3 + incrementos (corr, fals) dos contadores."""
    if c["t3_h"] < 200 or c["oth_h"] < 200 or c["n_tourneys"] < MIN_TOURNEYS_CELL:
        verdict, corr_inc, fals_inc = "inconclusiva", 0, 0
    elif zres["diff"] is not None and zres["diff"] > 0.0 and zres["p_value"] is not None and zres["p_value"] < 0.05:
        verdict, corr_inc, fals_inc = "corroborada", 1, 0
    elif zres["diff"] is not None and zres["diff"] <= 0.0 and zres["p_value"] is not None and zres["p_value"] < 0.05:
        verdict, corr_inc, fals_inc = "falsificada", 0, 1
    else:
        verdict, corr_inc, fals_inc = "inconclusiva", 0, 0
    entry = {
        "n_tourneys": c["n_tourneys"],
        "t3_hands": c["t3_h"],
        "other_hands": c["oth_h"],
        "open_rate_comparison": zres,
        "mfg_time_erosion_s20": mfg_ero,
        "verdict": verdict,
    }
    return entry, corr_inc, fals_inc


def _evaluate_stack_regime(p: dict[str, Any]) -> tuple[dict[str, Any] | None, int, int]:
    """Entrada H5/H7 do regime (buckets 10/20-25/40-100bb) ou None quando inelegivel."""
    if p["n_tourneys"] < MIN_TOURNEYS_CELL:
        return None, 0, 0
    sb = p["stack_buckets"]
    b_short = sb["lt_10bb"]
    b_trans = sb["20_25bb"]
    b_deep = sb["40_100bb"]
    if b_short["hands"] < 100 or b_deep["hands"] < 100:
        return None, 0, 0
    diff_shove = (b_short["shove_rate"] or 0.0) - (b_deep["shove_rate"] or 0.0)
    diff_vpip = (b_short["vpip_rate"] or 0.0) - (b_deep["vpip_rate"] or 0.0)
    h5_ok = abs(diff_shove) >= 0.02 or abs(diff_vpip) >= 0.02
    trans_shove = b_trans["shove_rate"] or 0.0
    deep_shove = b_deep["shove_rate"] or 0.0
    short_shove = b_short["shove_rate"] or 0.0
    h7_ok = short_shove >= trans_shove >= deep_shove and (short_shove - deep_shove) > 0.01
    entry = {
        "n_tourneys": p["n_tourneys"],
        "lt_10bb": b_short,
        "20_25bb": b_trans,
        "40_100bb": b_deep,
        "delta_shove_10_vs_deep": round(diff_shove, 4),
        "h5_amortized_edge_distinct": h5_ok,
        "h7_monotonicity_across_deep": h7_ok,
    }
    return entry, int(h5_ok), int(h7_ok)


def _evaluate_h3_h5_h7(
    panels: dict[str, Any], mfg_by_speed: dict[str, dict[str, Any]]
) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    """Avalia H3 (Erosao t-3), H5 (Amortizacao de Edge por Stack) e H7 (Opcionalidade SPR Omega)."""
    hand_panels = panels.get("hm2_hand_panels_by_regime", {})

    # H3: agregacao estrita dentro de cada speed_bucket (hyper_turbo vs turbo vs vanilla_regular)
    speed_prox = _aggregate_speed_proximity(hand_panels)

    h3_regimes: dict[str, Any] = {}
    h3_corr = 0
    h3_fals = 0
    for sb, c in sorted(speed_prox.items()):
        zres = _two_proportion_z_test(c["t3_open"], c["t3_h"], c["oth_open"], c["oth_h"])
        mfg_ero = mfg_by_speed.get(sb, mfg_by_speed["unknown_speed"])["time_erosion_s20"]
        entry, corr_inc, fals_inc = _h3_regime_result(c, zres, mfg_ero)
        h3_corr += corr_inc
        h3_fals += fals_inc
        h3_regimes[sb] = entry

    h3_verdict = _count_based_verdict(h3_corr, h3_fals, len(h3_regimes))
    h3_out = {
        "id": "H3",
        "enunciado": "Erosao Temporal (t-3): pressao de open proximo aos blinds vs restante por speed_bucket",
        "estado_evidencia": "evidencia_reproduzivel"
        if any(v["verdict"] != "inconclusiva" for v in h3_regimes.values())
        else "sem_evidencia",
        "verdict": h3_verdict,
        "solvers": ["pmev_mfg_1d"],
        "by_speed_bucket": h3_regimes,
        "limitations": [
            "Confronta taxa empirica de PFR em t-3/-2 vs demais posicoes contra erosao du/dt do MFG 1D (Q_open estatico HRC segue externo)."
        ],
    }

    # H5 & H7: E-Graph reducao do operador f4 + curva Omega(s) vs agressividade/manobrabilidade HM2 por stack bucket e format_bucket
    expr_f4 = build_f4_absorption_expr()
    # Tambem avalia redundancia algebrica explicita para demonstrar saturacao no e-graph
    expr_redundant = add(mul(const(1.0), expr_f4), mul(const(0.0), var("p_ruin")))
    egraph_res = optimize_pmev_expr(expr_redundant, max_iters=6, max_nodes=250)

    omega_lt20 = evaluate_spr_optionality(15.0)
    omega_22 = evaluate_spr_optionality(22.5)
    omega_60 = evaluate_spr_optionality(60.0)

    fmt_stack_summary: dict[str, Any] = {}
    h5_diff_count = 0
    h7_collapse_count = 0
    for sf_key, p in sorted(hand_panels.items()):
        entry, h5_inc, h7_inc = _evaluate_stack_regime(p)
        if entry is None:
            continue
        h5_diff_count += h5_inc
        h7_collapse_count += h7_inc
        fmt_stack_summary[sf_key] = entry

    h5_out = {
        "id": "H5",
        "enunciado": "Amortizacao de Edge por Stack (10bb vs 40-100bb por regime)",
        "estado_evidencia": "evidencia_reproduzivel" if fmt_stack_summary else "sem_evidencia",
        "verdict": _count_threshold_verdict(h5_diff_count),
        "solvers": ["pmev_mfg_1d", "pmev_egraph", "pmev_operators"],
        "egraph_f4_cost_before": expr_cost(expr_redundant),
        "egraph_f4_cost_after": egraph_res.optimized_cost,
        "regimes_evaluated": len(fmt_stack_summary),
        "regimes_confirming": h5_diff_count,
        "by_regime": fmt_stack_summary,
    }

    h7_out = {
        "id": "H7",
        "enunciado": "Opcionalidade do SPR Omega(s) (colapso em 20-25bb vs manobrabilidade >=40bb)",
        "estado_evidencia": "evidencia_reproduzivel" if fmt_stack_summary else "sem_evidencia",
        "verdict": _count_threshold_verdict(h7_collapse_count),
        "solvers": ["pmev_falsification.evaluate_spr_optionality", "pmev_mfg_1d", "pmev_egraph"],
        "theoretical_omega": {
            "s15_short": {"omega": round(omega_lt20.omega_value, 4), "regime": omega_lt20.regime},
            "s22_5_collapse": {
                "omega": round(omega_22.omega_value, 4),
                "regime": omega_22.regime,
                "broken": omega_22.monotonicity_broken,
            },
            "s60_deep": {"omega": round(omega_60.omega_value, 4), "regime": omega_60.regime},
        },
        "regimes_evaluated": len(fmt_stack_summary),
        "regimes_confirming": h7_collapse_count,
    }

    return h3_out, h5_out, h7_out


def _h4_regime_entry(
    sf_key: str, p: dict[str, Any], mfg_by_speed: dict[str, dict[str, Any]]
) -> tuple[dict[str, Any] | None, int, int]:
    """Entrada H4 do regime (river SPR<=1.5, bucket 0.40-0.65) ou None quando inelegivel."""
    if p["n_tourneys"] < MIN_TOURNEYS_CELL:
        return None, 0, 0
    speed_b = sf_key.split("|", 1)[0]
    fmt_b = sf_key.split("|", 1)[1] if "|" in sf_key else "unknown"
    delta_rp = (
        0.0
        if fmt_b == "spin_wta"
        else min(0.28, max(0.04, float(mfg_by_speed.get(speed_b, mfg_by_speed["unknown_speed"])["rp_stack20"])))
    )
    mid_row = p["river_defense"]["0_40_0_65"]["spr_le_1_5"]
    faced = mid_row["faced"]
    obs_def = mid_row["defense_rate"]
    if faced < 30 or obs_def is None:
        return None, 0, 0
    theo = evaluate_river_defense_mdf(pot=100.0, bet=52.0, delta_rp_def=delta_rp, s_eff=100.0)
    err_pmev = abs(obs_def - theo.mdf_pmev)
    err_lin = abs(obs_def - theo.mdf_linear)
    if obs_def < theo.mdf_linear - 0.03 and err_pmev <= err_lin:
        verdict, corr_inc, fals_inc = "corroborada", 1, 0
    elif obs_def >= theo.mdf_linear - 0.01:
        verdict, corr_inc, fals_inc = "falsificada", 0, 1
    else:
        verdict, corr_inc, fals_inc = "inconclusiva", 0, 0
    entry = {
        "faced_river_bets_spr_le_1_5": faced,
        "observed_defense_rate": obs_def,
        "mdf_linear": round(theo.mdf_linear, 4),
        "mdf_pmev": round(theo.mdf_pmev, 4),
        "delta_rp_assumed": round(delta_rp, 4),
        "abs_err_pmev": round(err_pmev, 4),
        "abs_err_linear": round(err_lin, 4),
        "verdict": verdict,
    }
    return entry, corr_inc, fals_inc


def _h6_split_observation(
    sp: dict[str, Any], base_payoff: np.ndarray, basis: np.ndarray
) -> tuple[float, float, OfflineEquilibriumObservation]:
    """Observacao de equilibrio de um split (agressao heroi vs defesa de river)."""
    ag = sp["kappa_calibration"]["aggression_ratio"]
    def_r = sp["river_defense"]["0_40_0_65"]["spr_le_1_5"]["defense_rate"] or (
        1.0 - sp["kappa_calibration"]["vpip_action_share"]
    )
    xh = min(0.95, max(0.05, ag))
    yv = min(0.95, max(0.05, def_r))
    obs = OfflineEquilibriumObservation(
        base_payoff=base_payoff,
        payoff_basis=basis,
        target_hero=np.array([xh, 1.0 - xh], dtype=np.float64),
        target_villain=np.array([yv, 1.0 - yv], dtype=np.float64),
    )
    return xh, yv, obs


def _build_h6_observations(
    hand_panels: dict[str, Any],
    split_panels: dict[str, Any],
    base_payoff: np.ndarray,
    basis: np.ndarray,
) -> tuple[list[OfflineEquilibriumObservation], list[tuple[str, float, float, OfflineEquilibriumObservation]]]:
    """Constroi observacoes de equilibrio no split de TREINO e pares de avaliacao no TESTE."""
    train_obs: list[OfflineEquilibriumObservation] = []
    test_eval_pairs: list[tuple[str, float, float, OfflineEquilibriumObservation]] = []
    for sf_key, p in sorted(hand_panels.items()):
        if p["n_tourneys"] < MIN_TOURNEYS_CELL:
            continue
        tr_p = split_panels.get(f"train|{sf_key}")
        te_p = split_panels.get(f"test|{sf_key}")
        if not tr_p or not te_p or tr_p["n_hands"] < 200 or te_p["n_hands"] < 100:
            continue
        for split_tag, sp in (("train", tr_p), ("test", te_p)):
            xh, yv, obs = _h6_split_observation(sp, base_payoff, basis)
            if split_tag == "train":
                train_obs.append(obs)
            else:
                test_eval_pairs.append((sf_key, xh, yv, obs))
    return train_obs, test_eval_pairs


def _bayesian_efe_eval() -> Any:
    """Termo epistemico bayesiano (EFE) para acao exploratoria vs passiva em matriz 13x13 uniforme leve."""
    uni = [[1.0 / 169.0] * 13 for _ in range(13)]
    lik_strong = [[0.8 if r <= 3 else 0.3 for r in range(13)] for _ in range(13)]
    lik_weak = [[1.0 - lik_strong[r][c] for c in range(13)] for r in range(13)]
    return evaluate_active_inference_action(
        "cbet_probe",
        pragmatic_ev=0.12,
        prior_matrix=uni,
        response_likelihoods={"call_or_raise": lik_strong, "fold": lik_weak},
        epistemic_weight=0.5,
    )


def _h6_oos_verdict(mean_kl_aqre: float, mean_kl_nash: float, mean_exploit: float) -> str:
    """Veredito OOS de H6 a partir de KL media e ganho de exploitacao medios."""
    if mean_kl_aqre < mean_kl_nash and mean_exploit >= 0.0:
        return "corroborada"
    if mean_kl_aqre < mean_kl_nash:
        return "parcial_por_regime"
    return "falsificada"


def _evaluate_h6_oos(
    train_obs: list[OfflineEquilibriumObservation],
    test_eval_pairs: list[tuple[str, float, float, OfflineEquilibriumObservation]],
) -> tuple[dict[str, Any], dict[str, Any], str]:
    """Calibra KKT no treino e mede KL/regret OOS vs Nash; inconclusivo sem celulas suficientes."""
    kkt_oos_summary: dict[str, Any] = {}
    h6_regret_aqre_vs_nash: list[float] = []
    if not (len(train_obs) >= 3 and test_eval_pairs):
        return kkt_oos_summary, {"reason": "menos de 3 celulas treino+teste elegiveis"}, "inconclusiva"

    cal = calibrate_pmev_theta_offline(train_obs, [0.0, 0.0], tau=0.15, min_samples=3, max_opt_iters=80)
    theta_arr = np.asarray(cal.theta_opt, dtype=np.float64)
    for sf_key, xh, _yv, obs in test_eval_pairs:
        payoff_oos = obs.base_payoff + np.tensordot(theta_arr, obs.payoff_basis, axes=(0, 0))
        sol_aqre = solve_regularized_equilibrium(payoff_oos, tau=0.15)
        sol_nash = solve_zero_sum_game_lp_highs(payoff_oos.tolist())
        v_nash = _as_float(sol_nash["game_value"])
        y_target = np.asarray(obs.target_villain, dtype=np.float64)
        x_aqre = np.asarray(sol_aqre.hero_strategy, dtype=np.float64)
        x_nash = np.asarray(sol_nash["hero_strategy"], dtype=np.float64)
        kl_aqre = float(
            np.sum(np.asarray([xh, 1.0 - xh]) * np.log(np.maximum([xh, 1.0 - xh], 1e-9) / np.maximum(x_aqre, 1e-9)))
        )
        kl_nash = float(
            np.sum(np.asarray([xh, 1.0 - xh]) * np.log(np.maximum([xh, 1.0 - xh], 1e-9) / np.maximum(x_nash, 1e-9)))
        )
        regret_aqre = float(x_aqre @ (payoff_oos @ y_target)) - float(x_nash @ (payoff_oos @ y_target))
        h6_regret_aqre_vs_nash.append(regret_aqre)
        kkt_oos_summary[sf_key] = {
            "kl_empirical_vs_aqre": round(kl_aqre, 4),
            "kl_empirical_vs_nash": round(kl_nash, 4),
            "aqre_exploit_gain_vs_nash": round(regret_aqre, 4),
            "nash_value": round(v_nash, 4),
        }
    mean_kl_aqre = fmean(v["kl_empirical_vs_aqre"] for v in kkt_oos_summary.values())
    mean_kl_nash = fmean(v["kl_empirical_vs_nash"] for v in kkt_oos_summary.values())
    mean_exploit = fmean(h6_regret_aqre_vs_nash)
    payload = {
        "converged": cal.converged,
        "initial_loss": round(cal.initial_loss, 6),
        "final_loss": round(cal.final_loss, 6),
        "theta_opt": [round(float(v), 4) for v in cal.theta_opt],
        "mean_kl_aqre_oos": round(mean_kl_aqre, 4),
        "mean_kl_nash_oos": round(mean_kl_nash, 4),
        "mean_aqre_exploit_gain_oos": round(mean_exploit, 4),
    }
    return kkt_oos_summary, payload, _h6_oos_verdict(mean_kl_aqre, mean_kl_nash, mean_exploit)


def _evaluate_h4_and_h6(
    panels: dict[str, Any], mfg_by_speed: dict[str, dict[str, Any]]
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Avalia H4 (Subversao MDF River) e H6 (AQRE KKT vs Nash Matrix-Free/HiGHS + EFE Bayesiano)."""
    split_panels = panels.get("hm2_hand_panels_by_split_regime", {})
    hand_panels = panels.get("hm2_hand_panels_by_regime", {})

    # H4: spots de river enfrentando bet com SPR <= 1.5 no HM2 vs MDF_linear vs MDF_PMev
    mdf_by_regime: dict[str, Any] = {}
    h4_corr = 0
    h4_fals = 0
    for sf_key, p in sorted(hand_panels.items()):
        entry, corr_inc, fals_inc = _h4_regime_entry(sf_key, p, mfg_by_speed)
        if entry is None:
            continue
        h4_corr += corr_inc
        h4_fals += fals_inc
        mdf_by_regime[sf_key] = entry

    h4_verdict = _count_based_verdict(h4_corr, h4_fals, len(mdf_by_regime))
    h4_out = {
        "id": "H4",
        "enunciado": "Subversao do MDF no River sob Assimetria de Risk Premium (SPR <= 1.5)",
        "estado_evidencia": "evidencia_reproduzivel" if mdf_by_regime else "sem_evidencia",
        "verdict": h4_verdict,
        "solvers": ["pmev_falsification.evaluate_river_defense_mdf", "pmev_mfg_1d"],
        "regimes_evaluated": len(mdf_by_regime),
        "by_regime": mdf_by_regime,
    }

    # H6: Matrix-Free PDHG + HiGHS LP (Nash) vs KKT Regularizado (AQRE tau > 0) + Calibracao Offline + EFE Bayesiano
    base_payoff = np.array([[0.35, -0.45], [-0.20, 0.25]], dtype=np.float64)
    basis = np.array([[[0.25, -0.25], [0.0, 0.15]], [[0.0, 0.20], [-0.15, 0.05]]], dtype=np.float64)
    train_obs, test_eval_pairs = _build_h6_observations(hand_panels, split_panels, base_payoff, basis)

    pdhg_res = solve_matrix_game_pdhg([0.35, -0.45, -0.20, 0.25], 2, 2, max_iters=4000, tol=1e-9)
    highs_res = solve_zero_sum_game_lp_highs([[0.35, -0.45], [-0.20, 0.25]])
    aqre_res = solve_regularized_equilibrium(base_payoff, tau=0.18)
    efe_eval = _bayesian_efe_eval()
    kkt_oos_summary, cal_payload, h6_verdict = _evaluate_h6_oos(train_obs, test_eval_pairs)

    h6_out = {
        "id": "H6",
        "enunciado": "Exploitabilidade e Ajuste Populacional via AQRE (KKT Regularizado + EFE) vs Nash",
        "estado_evidencia": "evidencia_reproduzivel" if kkt_oos_summary else "sem_evidencia",
        "verdict": h6_verdict,
        "solvers": ["pmev_kkt_implicit", "matrix_free_equilibrium", "solver_portfolio", "bayesian_range"],
        "pdhg_vs_highs_parity": {
            "pdhg_game_value": round(pdhg_res.game_value, 6),
            "highs_game_value": round(_as_float(highs_res["game_value"]), 6),
            "abs_diff": round(abs(pdhg_res.game_value - _as_float(highs_res["game_value"])), 8),
            "aqre_base_game_value": round(aqre_res.game_value, 6),
        },
        "bayesian_epistemic_efe": {
            "epistemic_gain_bits": round(efe_eval.epistemic_gain_bits, 4),
            "expected_free_energy": round(efe_eval.expected_free_energy, 4),
        },
        "offline_kkt_oos": cal_payload,
        "by_regime_oos": kkt_oos_summary,
    }
    return h4_out, h6_out


def _h8_aula_summary() -> dict[str, Any]:
    """Resumo transcrito Aula 12 (canal estrito + tolerancia por resolucao); erro vira inconclusivo."""
    try:
        h8_strict = measure_h8()
        h8_res = measure_h8(tolerance=TOLERANCIA_LIMIAR_POR_RESOLUCAO)
        return {
            "n_free_bet_nodes": h8_strict.n_nos,
            "reproducible_pairs": 0,
            "verdict_strict": h8_strict.verdict.value,
            "verdict_resolution": h8_res.verdict.value,
            "delta_medio_strict_pp": round(h8_strict.delta_medio_pp, 2),
            "ic95_strict_pp": [round(h8_strict.ic95_pp[0], 2), round(h8_strict.ic95_pp[1], 2)],
            "delta_medio_resolution_pp": round(h8_res.delta_medio_pp, 2),
            "p_sinal_strict": round(h8_strict.p_sinal_bicaudal, 4),
        }
    except Exception as exc:  # noqa: BLE001
        return {"error": str(exc), "verdict_strict": "inconclusiva"}


def _h8_hm2_entry(p: dict[str, Any]) -> tuple[dict[str, Any] | None, int, int]:
    """Entrada H8 do regime (free bets early vs late_ft >=50% pote) ou None quando inelegivel."""
    if p["n_tourneys"] < MIN_TOURNEYS_CELL:
        return None, 0, 0
    early = p["free_bets"]["early"]
    late = p["free_bets"]["late_ft"]
    if early["bets"] < MIN_EVENTS_CELL or late["bets"] < MIN_EVENTS_CELL:
        return None, 0, 0
    z_fb = _two_proportion_z_test(late["ge_50pct"], late["bets"], early["ge_50pct"], early["bets"])
    if z_fb["diff"] is not None and z_fb["diff"] < 0.0 and z_fb["p_value"] is not None and z_fb["p_value"] < 0.05:
        v_cell, corr_inc, fals_inc = "corroborada", 1, 0
    elif z_fb["diff"] is not None and z_fb["diff"] >= 0.0 and z_fb["p_value"] is not None and z_fb["p_value"] < 0.05:
        v_cell, corr_inc, fals_inc = "falsificada", 0, 1
    else:
        v_cell, corr_inc, fals_inc = "inconclusiva", 0, 0
    entry = {
        "early": early,
        "late_ft": late,
        "late_minus_early": z_fb,
        "verdict": v_cell,
    }
    return entry, corr_inc, fals_inc


def _arith_ref(expr: Any) -> z3.ArithRef:
    """Estreita resultado de operacao Z3 para ArithRef (o Pyright infere a uniao de todos os ExprRef)."""
    return cast("z3.ArithRef", expr)


def _z3_nonconservation_proven() -> bool:
    """Prova Z3: conservacao de fichas nao implica conservacao convexa em utilidade concava u(x)=x/(x+k)."""
    try:
        import z3  # noqa: PLC0415  # pylint: disable=import-outside-toplevel
    except ImportError as exc:
        raise RuntimeError(
            "z3-solver nao instalado; instale via extra control-plane (uv sync --extra control-plane)"
        ) from exc
    solver_z3 = z3.Solver()
    s1, s2, b = cast(tuple[z3.ArithRef, z3.ArithRef, z3.ArithRef], z3.Reals("s1 s2 b"))
    k = z3.RealVal(100)
    total = _arith_ref(z3.Sum(s1, s2, b, k))
    u_before = _arith_ref(s1 / _arith_ref(s1 + k)) + _arith_ref(s2 / _arith_ref(s2 + k))
    u_after_with_b = _arith_ref(s1 / total) + _arith_ref(s2 / total) + _arith_ref(b / total)
    solver_z3.add(s1 == 300, s2 == 100, b == 100, u_after_with_b == u_before)
    return solver_z3.check() == z3.unsat


def _build_h9_out() -> dict[str, Any]:
    """Saida H9: prova Z3 de nao-conservacao em T$ + cenario HM de late registration."""
    z3_non_conserved_proven = _z3_nonconservation_proven()
    before_state = TournamentState(stacks=(3200.0, 1500.0, 900.0, 600.0, 450.0, 350.0), payouts=(50.0, 30.0, 20.0))
    buy_in = 10.0
    rake_pct = 0.10
    net_contrib = buy_in * (1.0 - rake_pct)
    pool_before = sum(before_state.payouts)
    scale = (pool_before + net_contrib) / pool_before
    payouts_after = tuple(p * scale for p in before_state.payouts)
    late_scen = LateRegistrationScenario(
        before=before_state,
        entrant_stack=1500.0,
        net_contribution=net_contrib,
        payouts_after=payouts_after,
    )
    lr_res = evaluate_late_registration(late_scen)
    util_res = evaluate_late_registration_utility(
        before_state,
        entrant_stack=1500.0,
        buy_in=buy_in,
        rake_pct=rake_pct,
    )
    return {
        "id": "H9",
        "enunciado": "Nao-Conservacao em Late Registration no Espaco de Utilidade T$ (prova Z3 + HM)",
        "estado_evidencia": "evidencia_reproduzivel",
        "verdict": "corroborada"
        if (z3_non_conserved_proven and util_res.is_non_conserved_in_utility)
        else "falsificada",
        "solvers": ["z3-solver", "pmev_late_registration", "pmev_falsification.evaluate_late_registration_utility"],
        "z3_non_conservation_unsat_proven": z3_non_conserved_proven,
        "chip_sum_conserved": lr_res.conserved,
        "entrant_t_dollars": round(util_res.entrant_icm, 4),
        "sum_delta_incumbents_t_dollars": round(util_res.sum_delta_incumbents, 4),
        "conservation_error_t_dollars": round(util_res.conservation_error_t_dollars, 4),
        "entrant_bonus_t_dollars": round(lr_res.entrant_bonus, 4),
    }


def _h10_ft_entry(p: dict[str, Any]) -> tuple[dict[str, Any] | None, int, int]:
    """Entrada H10 do regime (3-bet FT de CL/Vice vs demais) ou None quando inelegivel."""
    if p["n_tourneys"] < MIN_TOURNEYS_CELL:
        return None, 0, 0
    ft = p["ft_3bet"]
    cl_v_faced = ft["cl"]["faced_open"] + ft["vice"]["faced_open"]
    cl_v_3bet = ft["cl"]["three_bets"] + ft["vice"]["three_bets"]
    oth_faced = ft["other"]["faced_open"]
    oth_3bet = ft["other"]["three_bets"]
    if cl_v_faced < MIN_EVENTS_CELL or oth_faced < MIN_EVENTS_CELL:
        return None, 0, 0
    z_ft = _two_proportion_z_test(cl_v_3bet, cl_v_faced, oth_3bet, oth_faced)
    # Limiar simetrico por sinal (spec S1-2) com disciplina de multiplicidade:
    # familia de ~10 regimes -> Bonferroni p<0.005; reversoes de borda (z~2)
    # dentro do jitter do feeder voltam a inconclusiva, so as robustas expõem.
    if z_ft["diff"] is not None and z_ft["diff"] < 0.0 and z_ft["p_value"] is not None and z_ft["p_value"] < 0.005:
        v_ft, corr_inc, fals_inc = "corroborada", 1, 0
    elif z_ft["diff"] is not None and z_ft["diff"] > 0.0 and z_ft["p_value"] is not None and z_ft["p_value"] < 0.005:
        v_ft, corr_inc, fals_inc = "falsificada", 0, 1
    else:
        v_ft, corr_inc, fals_inc = "inconclusiva", 0, 0
    entry = {
        "cl_vice_3bet": {"faced": cl_v_faced, "three_bets": cl_v_3bet, "rate": z_ft["p1"]},
        "others_3bet": {"faced": oth_faced, "three_bets": oth_3bet, "rate": z_ft["p2"]},
        "z_test": z_ft,
        "verdict": v_ft,
    }
    return entry, corr_inc, fals_inc


def _evaluate_h8_h9_h10(panels: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    """Avalia H8 (Downward Drift), H9 (Late Reg Z3 + T$) e H10 (Pacto Silencioso FT 3-bet)."""
    hand_panels = panels.get("hm2_hand_panels_by_regime", {})

    # H8: Aula 1.2 + canal empirico novo HM2 (early vs late_ft bets >= 50% pote)
    aula_summary = _h8_aula_summary()

    h8_hm2_by_regime: dict[str, Any] = {}
    h8_drift_confirmed = 0
    h8_drift_refuted = 0
    for sf_key, p in sorted(hand_panels.items()):
        entry, corr_inc, fals_inc = _h8_hm2_entry(p)
        if entry is None:
            continue
        h8_drift_confirmed += corr_inc
        h8_drift_refuted += fals_inc
        h8_hm2_by_regime[sf_key] = entry

    h8_verdict = _count_based_verdict(h8_drift_confirmed, h8_drift_refuted, len(h8_hm2_by_regime))
    h8_out = {
        "id": "H8",
        "enunciado": "Downward Drift de Sizings (>=50% pote cai sob pressao tardia / ICM)",
        "estado_evidencia": "evidencia_reproduzivel" if h8_hm2_by_regime else "evidencia_transcrita_nao_reproduzivel",
        "verdict": h8_verdict,
        "solvers": ["pmev_h8_drift", "pmev_empirical_feeder"],
        "aula12_transcribed_channel": aula_summary,
        "hm2_free_bets_by_regime": h8_hm2_by_regime,
    }

    # H9: Late Registration T$ Non-Conservation + Prova Formal Z3
    h9_out = _build_h9_out()

    # H10: Pacto Silencioso em FT (taxa de 3-bet CL vs Vice comparada contra restante por format_bucket)
    ft_by_regime: dict[str, Any] = {}
    h10_corr = 0
    h10_fals = 0
    for sf_key, p in sorted(hand_panels.items()):
        entry, corr_inc, fals_inc = _h10_ft_entry(p)
        if entry is None:
            continue
        h10_corr += corr_inc
        h10_fals += fals_inc
        ft_by_regime[sf_key] = entry

    h10_verdict = _count_based_verdict(h10_corr, h10_fals, len(ft_by_regime))
    h10_out = {
        "id": "H10",
        "enunciado": "Pacto Silencioso em Mesa / Bolha (3-bet CL/Vice vs demais stacks)",
        "estado_evidencia": "evidencia_reproduzivel" if ft_by_regime else "sem_evidencia",
        "verdict": h10_verdict,
        "solvers": ["pmev_empirical_feeder"],
        "by_regime": ft_by_regime,
    }
    return h8_out, h9_out, h10_out


def evaluate_all_hypotheses(panels: dict[str, Any]) -> dict[str, Any]:
    """Executa integracao completa Solvers <-> H1-H12 sobre paineis estratificados por regime."""
    probe = probe_solver_portfolio()
    portfolio_summary = {
        sid: {"available": entry.available, "version": entry.version} for sid, entry in sorted(probe.items())
    }

    mfg_by_speed = {sb: _solve_regime_mfg(sb) for sb in ("vanilla_regular", "turbo", "hyper_turbo", "unknown_speed")}

    h1_out, h12_out = _evaluate_h1_and_h12(panels, mfg_by_speed)
    h3_out, h5_out, h7_out = _evaluate_h3_h5_h7(panels, mfg_by_speed)
    h4_out, h6_out = _evaluate_h4_and_h6(panels, mfg_by_speed)
    h8_out, h9_out, h10_out = _evaluate_h8_h9_h10(panels)

    h2_out = {
        "id": "H2",
        "enunciado": "Mediacao do Residuo de Kim (2025)",
        "estado_evidencia": "sem_evidencia",
        "verdict": "sem_dados_externos",
        "solvers": [],
        "missing_requirement": "Implementacao do Modelo Kim (2025) e covariaveis Z_PMev nao constam no HM2/repo.",
    }
    h11_out = {
        "id": "H11",
        "enunciado": "Insolvencia de Pot Odds em Estudo Cego com Pros",
        "estado_evidencia": "sem_evidencia",
        "verdict": "sem_dados_externos",
        "solvers": [],
        "missing_requirement": "Experimento controlado cego com jogadores profissionais ausente do corpus HM2.",
    }

    ordered = [
        h1_out,
        h2_out,
        h3_out,
        h4_out,
        h5_out,
        h6_out,
        h7_out,
        h8_out,
        h9_out,
        h10_out,
        h11_out,
        h12_out,
    ]

    bundle_core = {
        "schema": BRIDGE_SCHEMA_VERSION,
        "seed": BRIDGE_SEED,
        "bootstrap_resamples": BOOTSTRAP_RESAMPLES,
        "digest_amostra": panels.get("digest_amostra", ""),
        "funnel": panels.get("funnel", {}),
        "buckets_summary": panels.get("buckets_summary", {}),
        "solver_portfolio": portfolio_summary,
        "mfg_1d_by_speed_bucket": mfg_by_speed,
        "kappa_by_regime": {
            k: v["kappa_calibration"] for k, v in sorted(panels.get("hm2_hand_panels_by_regime", {}).items())
        },
        "hypotheses": ordered,
    }
    bundle_hash = hashlib.sha256(json.dumps(bundle_core, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    bundle_core["bundle_sha256"] = bundle_hash
    return bundle_core
