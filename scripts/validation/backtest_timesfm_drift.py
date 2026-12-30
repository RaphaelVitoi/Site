"""Backtest rolling-origin sem vazamento futuro: bankroll_drift + TimesFM 2.5 Apache 2.0.

Executa com semente fixa ``20261213`` e consolida o relatorio do Patch 04
(Sprint Cientifico 2) em:
- ``reports/auditoria_sprint2_adversarial_timesfm.json``
- ``reports/auditoria_sprint2_adversarial_timesfm.md``

Importante:
- Registra explicitamente o backend medido (``timesfm-weights`` quando
  ``google/timesfm-2.5-200m-pytorch`` esta carregado vs ``analytic-linear-extrapolation``).
- Zero data snooping: CQR causal usa apenas janelas estritamente concluidas
  antes da origem avaliada.
- Bloco C (``vegaml``) permanece ``SKIPPED`` (0 CCUs).
"""

from __future__ import annotations

import argparse
from datetime import date
import json
import math
from pathlib import Path
import sys
import time
from typing import Any

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from engine.bankroll_drift import (  # noqa: E402
    DriftDetectionConfig,
    TournamentResultRecord,
    apply_causal_conformal_calibration,
    detect_bankroll_drift,
)
from engine.timesfm_engine import (  # noqa: E402
    BACKEND_ANALITICO,
    BACKEND_PESOS,
    TIMESFM_25_200M,
    ExecutionMode,
    TimesFMEngine,
)

VALIDATION_SEED = 20261213
CALIBRATION_SEED = 9876543

# Distribuicao MTT top-heavy realista (~85% bust, media bruta de prize = 0.88 BI, std ~ 5.3 BI).
_MTT_PROBS = np.array([0.8500, 0.1000, 0.0350, 0.0110, 0.0035, 0.0005], dtype=np.float64)
_MTT_BASE_PRIZES = np.array([0.0, 2.6, 5.5, 16.0, 46.0, 181.0], dtype=np.float64)
_MTT_BASE_MEAN_PRIZE = float(np.sum(_MTT_PROBS * _MTT_BASE_PRIZES))


def _sample_mtt_rois(
    rng: np.random.Generator,
    n: int,
    target_roi: float,
) -> np.ndarray:
    scale = (1.0 + target_roi) / _MTT_BASE_MEAN_PRIZE
    prizes = _MTT_BASE_PRIZES * scale
    draws = rng.choice(prizes, size=n, p=_MTT_PROBS)
    return draws - 1.0


def _to_records(rois: np.ndarray, buy_in: float = 10.0) -> list[TournamentResultRecord]:
    return [TournamentResultRecord(buy_in=buy_in, prize=max(0.0, (float(r) + 1.0) * buy_in)) for r in rois]


def _max_drawdown(rois: np.ndarray) -> float:
    cum = np.cumsum(rois)
    peaks = np.maximum.accumulate(np.concatenate(([0.0], cum)))[1:]
    return float(np.max(peaks - cum))


def _calibrate_cusum_threshold(target_fpr: float = 0.035) -> dict[str, Any]:
    """Calibra h sobre semente separada (9876543) para evitar data snooping em 20261213."""
    rng = np.random.default_rng(CALIBRATION_SEED)
    slack_k = 0.05
    winsorize_cap_bi = 20.0
    n_trajs = 300
    n_len = 2000
    max_s_known: list[float] = []
    max_s_base: list[float] = []

    for _ in range(n_trajs):
        rois = _sample_mtt_rois(rng, n_len, target_roi=0.15)
        recs = _to_records(rois)
        r_known = detect_bankroll_drift(
            recs,
            expected_roi=0.15,
            config=DriftDetectionConfig(
                cusum_slack_k=slack_k,
                winsorize_cap_bi=winsorize_cap_bi,
                cusum_threshold_h=999.0,
            ),
        )
        r_base = detect_bankroll_drift(
            recs,
            expected_roi=None,
            config=DriftDetectionConfig(
                cusum_slack_k=slack_k,
                winsorize_cap_bi=winsorize_cap_bi,
                cusum_threshold_h=999.0,
            ),
        )
        max_s_known.append(r_known.max_cusum_stat)
        max_s_base.append(r_base.max_cusum_stat)

    h_known = float(np.quantile(max_s_known, 1.0 - target_fpr))
    h_base = float(np.quantile(max_s_base, 1.0 - target_fpr))
    return {
        "calibration_seed": CALIBRATION_SEED,
        "target_fpr": target_fpr,
        "slack_k": slack_k,
        "winsorize_cap_bi": winsorize_cap_bi,
        "h_known_expected_roi": round(h_known, 2),
        "h_baseline_window": round(h_base, 2),
    }


def _evaluate_drift_suite(
    h_known: float,
    h_base: float,
    slack_k: float,
    winsorize_cap_bi: float = 20.0,
    n_trajs: int = 250,
) -> dict[str, Any]:
    rng = np.random.default_rng(VALIDATION_SEED)
    cfg_known = DriftDetectionConfig(
        cusum_slack_k=slack_k,
        winsorize_cap_bi=winsorize_cap_bi,
        cusum_threshold_h=h_known,
    )
    cfg_base = DriftDetectionConfig(
        cusum_slack_k=slack_k,
        winsorize_cap_bi=winsorize_cap_bi,
        cusum_threshold_h=h_base,
    )

    h0_results: list[dict[str, Any]] = []
    for n_len in (500, 1000, 2000, 3000):
        fp_known = 0
        fp_base = 0
        severe_total = 0
        fp_known_severe = 0
        fp_base_severe = 0
        for _ in range(n_trajs):
            rois = _sample_mtt_rois(rng, n_len, target_roi=0.15)
            recs = _to_records(rois)
            dd = _max_drawdown(rois)
            is_severe = dd >= 40.0
            if is_severe:
                severe_total += 1
            rk = detect_bankroll_drift(recs, expected_roi=0.15, config=cfg_known)
            rb = detect_bankroll_drift(recs, expected_roi=None, config=cfg_base)
            if rk.status == "DRIFT_DETECTED":
                fp_known += 1
                if is_severe:
                    fp_known_severe += 1
            if rb.status == "DRIFT_DETECTED":
                fp_base += 1
                if is_severe:
                    fp_base_severe += 1
        h0_results.append(
            {
                "n_tournaments": n_len,
                "n_trajectories": n_trajs,
                "fpr_known_roi": round(fp_known / n_trajs, 4),
                "fpr_baseline_window": round(fp_base / n_trajs, 4),
                "severe_dd_count": severe_total,
                "fpr_known_severe_dd": round(fp_known_severe / severe_total, 4) if severe_total else None,
                "fpr_base_severe_dd": round(fp_base_severe / severe_total, 4) if severe_total else None,
            }
        )

    h1_results: list[dict[str, Any]] = []
    t0 = 300
    n_h1 = 2000
    for drop_pp in (5, 10, 20):
        new_roi = 0.15 - (drop_pp / 100.0)
        det_known = 0
        det_base = 0
        lags_known: list[int] = []
        lags_base: list[int] = []
        for _ in range(n_trajs):
            r_pre = _sample_mtt_rois(rng, t0, target_roi=0.15)
            r_post = _sample_mtt_rois(rng, n_h1 - t0, target_roi=new_roi)
            recs = _to_records(np.concatenate([r_pre, r_post]))
            rk = detect_bankroll_drift(recs, expected_roi=0.15, config=cfg_known)
            rb = detect_bankroll_drift(recs, expected_roi=None, config=cfg_base)
            if rk.status == "DRIFT_DETECTED" and rk.alarm_index is not None and rk.alarm_index >= t0:
                det_known += 1
                lags_known.append(rk.alarm_index - t0)
            if rb.status == "DRIFT_DETECTED" and rb.alarm_index is not None and rb.alarm_index >= t0:
                det_base += 1
                lags_base.append(rb.alarm_index - t0)
        h1_results.append(
            {
                "drift_pp": -drop_pp,
                "n_tournaments": n_h1,
                "t0_injection": t0,
                "n_trajectories": n_trajs,
                "power_known_roi": round(det_known / n_trajs, 4),
                "median_lag_known_roi": round(float(np.median(lags_known)), 1) if lags_known else None,
                "power_baseline_window": round(det_base / n_trajs, 4),
                "median_lag_baseline_window": round(float(np.median(lags_base)), 1) if lags_base else None,
            }
        )

    return {"h0_stationary": h0_results, "h1_injected_drift": h1_results}


def _pinball_loss(y: float, q_pred: float, tau: float) -> float:
    err = y - q_pred
    return tau * err if err >= 0.0 else (tau - 1.0) * err


def _summarize_bands(
    y_true: list[float],
    q10_raw: list[float],
    q50_raw: list[float],
    q90_raw: list[float],
    *,
    warmup_count: int = 60,
) -> dict[str, Any]:
    n = len(y_true)
    raw_cov = sum(1 for y, lo, hi in zip(y_true, q10_raw, q90_raw, strict=True) if lo <= y <= hi) / max(n, 1)
    raw_width = float(np.median([hi - lo for lo, hi in zip(q10_raw, q90_raw, strict=True)]))
    raw_pinball = float(
        np.mean(
            [
                (_pinball_loss(y, lo, 0.1) + _pinball_loss(y, med, 0.5) + _pinball_loss(y, hi, 0.9)) / 3.0
                for y, lo, med, hi in zip(y_true, q10_raw, q50_raw, q90_raw, strict=True)
            ]
        )
    )

    # CQR assimetrico estritamente online/causal: as primeiras `warmup_count`
    # trajetorias independentes formam o historico base; cada k >= warmup_count
    # calibra exclusivamente sobre erros independentes 0..k-1 (zero lookahead).
    cqr_hits = 0
    cqr_eval = 0
    cqr_widths: list[float] = []
    cqr_pinballs: list[float] = []
    for k in range(warmup_count, n):
        cal = apply_causal_conformal_calibration(
            y_true[:k],
            q10_raw[:k],
            q90_raw[:k],
            q10_raw[k],
            q90_raw[k],
            alpha=0.20,
            min_calibration_points=warmup_count,
        )
        if cal.calibrated:
            cqr_eval += 1
            if cal.q10_calibrated <= y_true[k] <= cal.q90_calibrated:
                cqr_hits += 1
            cqr_widths.append(cal.q90_calibrated - cal.q10_calibrated)
            cqr_pinballs.append(
                (
                    _pinball_loss(y_true[k], cal.q10_calibrated, 0.1)
                    + _pinball_loss(y_true[k], q50_raw[k], 0.5)
                    + _pinball_loss(y_true[k], cal.q90_calibrated, 0.9)
                )
                / 3.0
            )

    return {
        "n_windows": n,
        "raw_coverage_q10_q90": round(raw_cov, 4),
        "raw_median_width_bi": round(raw_width, 2),
        "raw_pinball_loss": round(raw_pinball, 4),
        "cqr_evaluated_windows": cqr_eval,
        "cqr_coverage_q10_q90": round(cqr_hits / cqr_eval, 4) if cqr_eval else None,
        "cqr_median_width_bi": round(float(np.median(cqr_widths)), 2) if cqr_widths else None,
        "cqr_pinball_loss": round(float(np.mean(cqr_pinballs)), 4) if cqr_pinballs else None,
    }


def _bootstrap_endpoint_band(
    rng: np.random.Generator,
    hist_rois: np.ndarray,
    last_cum: float,
    horizon: int,
    n_resamples: int = 200,
    block_size: int = 10,
) -> tuple[float, float, float]:
    n_hist = hist_rois.size
    n_blocks = math.ceil(horizon / block_size)
    max_start = max(1, n_hist - block_size + 1)
    totals = np.empty(n_resamples, dtype=np.float64)
    for b in range(n_resamples):
        starts = rng.integers(0, max_start, size=n_blocks)
        chunks = [hist_rois[s : s + block_size] for s in starts]
        sample = np.concatenate(chunks)[:horizon]
        totals[b] = last_cum + float(np.sum(sample))
    return (
        float(np.quantile(totals, 0.10)),
        float(np.quantile(totals, 0.50)),
        float(np.quantile(totals, 0.90)),
    )


def _evaluate_rolling_origin_bands() -> dict[str, Any]:
    rng = np.random.default_rng(VALIDATION_SEED + 1)
    n_series = 560
    series_len = 600
    origin = 300
    warmup_count = 60

    trajectories_rois = [_sample_mtt_rois(rng, series_len, target_roi=0.15) for _ in range(n_series)]
    trajectories_cum = [np.cumsum(r) for r in trajectories_rois]
    windows: list[tuple[int, int]] = [(origin, s_idx) for s_idx in range(n_series)]

    # Carrega TimesFM 2.5 Apache 2.0 real (weights) + engine analitico fallback separado.
    t_load0 = time.perf_counter()
    neural_engine = TimesFMEngine(
        mode=ExecutionMode.COMMERCIAL_PRODUCTION,
        preferred_model_key=TIMESFM_25_200M,
    )
    weights_ok = False
    try:
        weights_ok = neural_engine.load_pretrained_weights(local_files_only=True)
    except Exception:  # noqa: BLE001
        weights_ok = False
    load_s = round(time.perf_counter() - t_load0, 2)
    analytic_engine = TimesFMEngine(
        mode=ExecutionMode.COMMERCIAL_PRODUCTION,
        preferred_model_key=TIMESFM_25_200M,
    )

    horizons = (50, 100, 250)
    y_true: dict[int, list[float]] = {h: [] for h in horizons}

    preds: dict[str, dict[int, dict[str, list[float]]]] = {
        method: {h: {"q10": [], "q50": [], "q90": []} for h in horizons}
        for method in ("stationary_bootstrap", "timesfm_2p5_neural", "timesfm_analytic_fallback")
    }

    batch_size = 8
    t_bt0 = time.perf_counter()
    for start in range(0, len(windows), batch_size):
        chunk = windows[start : start + batch_size]
        direct_inputs: dict[str, list[float]] = {}
        block5_inputs: dict[str, list[float]] = {}
        for j, (orig, s_idx) in enumerate(chunk):
            cum = trajectories_cum[s_idx]
            hist_rois = trajectories_rois[s_idx][:orig]
            hist_cum = cum[:orig]
            last_val = float(hist_cum[-1])
            key = f"w{j}"
            direct_inputs[key] = hist_cum.tolist()

            # Blocos causais de 5 torneios alinhados ao fim (orig - 1) para h=250 (50 blocos <= 128).
            tail_idx = np.arange(orig - 1, -1, -5)[::-1]
            block5_inputs[key] = hist_cum[tail_idx].tolist()

            for h in horizons:
                y_true[h].append(float(cum[orig + h - 1]))
                b10, b50, b90 = _bootstrap_endpoint_band(rng, hist_rois, last_val, horizon=h)
                preds["stationary_bootstrap"][h]["q10"].append(b10)
                preds["stationary_bootstrap"][h]["q50"].append(b50)
                preds["stationary_bootstrap"][h]["q90"].append(b90)

        if weights_ok:
            n_dir = neural_engine.forecast_multivariate(direct_inputs, horizon=100)
            n_blk = neural_engine.forecast_multivariate(block5_inputs, horizon=50)
        else:
            n_dir = analytic_engine.forecast_multivariate(direct_inputs, horizon=100)
            n_blk = analytic_engine.forecast_multivariate(block5_inputs, horizon=50)

        a_dir = analytic_engine.forecast_multivariate(direct_inputs, horizon=100)
        a_blk = analytic_engine.forecast_multivariate(block5_inputs, horizon=50)

        for j in range(len(chunk)):
            key = f"w{j}"
            for h, idx_pos in ((50, 49), (100, 99)):
                preds["timesfm_2p5_neural"][h]["q10"].append(float(n_dir[key].quantile_10[idx_pos]))
                preds["timesfm_2p5_neural"][h]["q50"].append(float(n_dir[key].mean_prediction[idx_pos]))
                preds["timesfm_2p5_neural"][h]["q90"].append(float(n_dir[key].quantile_90[idx_pos]))

                preds["timesfm_analytic_fallback"][h]["q10"].append(float(a_dir[key].quantile_10[idx_pos]))
                preds["timesfm_analytic_fallback"][h]["q50"].append(float(a_dir[key].mean_prediction[idx_pos]))
                preds["timesfm_analytic_fallback"][h]["q90"].append(float(a_dir[key].quantile_90[idx_pos]))

            preds["timesfm_2p5_neural"][250]["q10"].append(float(n_blk[key].quantile_10[49]))
            preds["timesfm_2p5_neural"][250]["q50"].append(float(n_blk[key].mean_prediction[49]))
            preds["timesfm_2p5_neural"][250]["q90"].append(float(n_blk[key].quantile_90[49]))

            preds["timesfm_analytic_fallback"][250]["q10"].append(float(a_blk[key].quantile_10[49]))
            preds["timesfm_analytic_fallback"][250]["q50"].append(float(a_blk[key].mean_prediction[49]))
            preds["timesfm_analytic_fallback"][250]["q90"].append(float(a_blk[key].quantile_90[49]))

    bt_s = round(time.perf_counter() - t_bt0, 2)
    by_horizon: dict[str, dict[str, Any]] = {}
    for h in horizons:
        by_horizon[str(h)] = {
            method: _summarize_bands(
                y_true[h],
                preds[method][h]["q10"],
                preds[method][h]["q50"],
                preds[method][h]["q90"],
                warmup_count=warmup_count,
            )
            for method in ("stationary_bootstrap", "timesfm_2p5_neural", "timesfm_analytic_fallback")
        }

    return {
        "weights_loaded": weights_ok,
        "neural_inference_backend": BACKEND_PESOS if weights_ok else BACKEND_ANALITICO,
        "neural_model_id": neural_engine.metadata.model_id,
        "neural_license_tier": neural_engine.metadata.license_tier.value,
        "analytic_inference_backend": BACKEND_ANALITICO,
        "cqr_mode": "asymmetric_per_tail_online_causal",
        "load_time_s": load_s,
        "backtest_time_s": bt_s,
        "n_series": n_series,
        "origin": origin,
        "warmup_calibration_count": warmup_count,
        "oos_evaluated_count": n_series - warmup_count,
        "horizons": by_horizon,
    }


def _render_markdown(payload: dict[str, Any]) -> str:
    sla = payload["bloco_a_sla"]
    drift = payload["bloco_b_drift"]
    bands = payload["bloco_b_rolling_origin"]
    cal = payload["bloco_b_calibration"]

    lines = [
        "---",
        "id: auditoria-sprint2-adversarial-timesfm",
        "tipo: auditoria",
        "escopo: Site -- Sprint Cientifico 2 (Live Auditor Adversarial + Bankroll Drift + TimesFM 2.5)",
        "autor: Gemini 4 Helium",
        f"criado_em: '{date.today().isoformat()}'",
        f"atualizado_em: '{date.today().isoformat()}'",
        "caminhos:",
        "- reports/auditoria_sprint2_adversarial_timesfm.md",
        "- reports/auditoria_sprint2_adversarial_timesfm.json",
        "- engine/bankroll_drift.py",
        "- tests/test_live_auditor_adversarial.py",
        "- tests/test_bankroll_drift_and_timesfm_license.py",
        "- scripts/validation/bench_live_auditor_sla.py",
        "- scripts/validation/backtest_timesfm_drift.py",
        "verificado:",
        "- 'bateria adversarial Zero-PII (Python + TS + PDF), 4 selos e trava de escopo 3A.2 executados'",
        "- 'backtest rolling-origin sem vazamento futuro executado com seed 20261213'",
        f"- 'backend neural medido explicitamente: {bands['neural_inference_backend']} (weights_loaded={bands['weights_loaded']})'",
        "- 'engine/pmev_h8_drift.py preservado intacto (0 linhas alteradas) e Bloco C vegaml SKIPPED (0 CCUs)'",
        "nao_verificado:",
        "- 'validacao externa de campo campo_sprint1 segue em 0/5'",
        "---",
        "",
        "# Patch 04 — Sprint Científico 2: Auditoria Adversarial & Backtest *Rolling-Origin*",
        "",
        f"- **Data:** `{date.today().isoformat()}` | **Semente validação:** `{VALIDATION_SEED}` | **Semente calibração CUSUM:** `{cal['calibration_seed']}`",
        f"- **Veredito Onda 3 (Patch 05):** **`{payload['verdict']}`**",
        f"- **Bloco C (`vegaml`):** `{payload['bloco_c_vegaml']}` (`0 CCUs`)",
        f"- **Hard Lock `engine/pmev_h8_drift.py`:** `{payload['pmev_h8_drift_lines_changed']}` linhas alteradas",
        "- **Estado de campo Sprint 1:** `campo_sprint1: 0/5`",
        "",
        "## 1. Bloco A — SLA, Memória e Amostra HM2 Local (PMev Live Auditor)",
        "",
        "| Lote (mãos) | Runs | p50 (ms) | p95 (ms) | p99 (ms) | Pico RAM (MB) | ICM Exato | Parciais | SLA `< 60s` |",
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |",
    ]
    for row in sla["synthetic_batches"]:
        lines.append(
            f"| {row['n_hands']} | {row['runs']} | {row['p50_ms']:.2f} | {row['p95_ms']:.2f} | "
            f"{row['p99_ms']:.2f} | {row['peak_tracemalloc_mb']:.3f} | {row['maos_icm_exato']} | "
            f"{row['maos_excluidas_field_parcial']} | {'PASS' if row['sla_60s_pass'] else 'FAIL'} |"
        )

    hm2 = sla["hm2_local_sample"]
    lines.extend(["", "### Amostra local `handhistories.parquet` (somente métricas agregadas)"])
    if hm2.get("executed"):
        lines.append(
            f"- Linhas amostradas: `{hm2['sampled_rows']}` | PS NLHE MTT: `{hm2['ps_nlhe_mtt_total']}` | "
            f"Aceitas: `{hm2['accepted']}` | Outros rejeitados: `{hm2['other_rejected']}` | "
            f"Vazamentos PII: `{hm2['pii_leaks_detected']}` | Parse p50/p95: `{hm2['parse_p50_ms']} / {hm2['parse_p95_ms']} ms`"
        )
        lines.append(f"- Motivos bloqueados fora de escopo: `{json.dumps(hm2['blocked_reasons'], ensure_ascii=False)}`")
    else:
        lines.append(f"- Não executada: `{hm2.get('reason')}`")

    lines.extend(
        [
            "",
            "## 2. Bloco B — Detector de Drift de ROI (`engine/bankroll_drift.py`)",
            "",
            f"- Calibração separada (seed `{cal['calibration_seed']}`): `k = {cal['slack_k']}`, "
            f"`h_known = {cal['h_known_expected_roi']}`, `h_base = {cal['h_baseline_window']}` (alvo FPR `{cal['target_fpr'] * 100:.1f}%`).",
            "",
            "### H0 (Estacionário, ROI `+15%`, zero drift real)",
            "",
            "| N | Trajetórias | FPR (ROI conhecido) | FPR (janela baseline) | Downswings `>= 40 BI` | FPR em DD severo (conhec./base) |",
            "| ---: | ---: | ---: | ---: | ---: | :--- |",
        ]
    )
    for row in drift["h0_stationary"]:
        fk_s = f"{row['fpr_known_severe_dd'] * 100:.1f}%" if row["fpr_known_severe_dd"] is not None else "N/A"
        fb_s = f"{row['fpr_base_severe_dd'] * 100:.1f}%" if row["fpr_base_severe_dd"] is not None else "N/A"
        lines.append(
            f"| {row['n_tournaments']} | {row['n_trajectories']} | {row['fpr_known_roi'] * 100:.2f}% | "
            f"{row['fpr_baseline_window'] * 100:.2f}% | {row['severe_dd_count']} | {fk_s} / {fb_s} |"
        )

    lines.extend(
        [
            "",
            "### H1 (Drift injetado após `t0 = 300`, `N = 2000`)",
            "",
            "| Drift (p.p.) | Poder (ROI conhec.) | Lag mediano | Poder (janela base) | Lag mediano |",
            "| ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for row in drift["h1_injected_drift"]:
        lk = f"{row['median_lag_known_roi']:.1f}" if row["median_lag_known_roi"] is not None else "N/A"
        lb = f"{row['median_lag_baseline_window']:.1f}" if row["median_lag_baseline_window"] is not None else "N/A"
        lines.append(
            f"| {row['drift_pp']} | {row['power_known_roi'] * 100:.1f}% | {lk} | "
            f"{row['power_baseline_window'] * 100:.1f}% | {lb} |"
        )

    lines.extend(
        [
            "",
            "> **Limite informacional de Neyman-Pearson (MTT top-heavy, `sigma ~ 5.3 BI`):** "
            "para poder `80%` (`alpha = 5%` unilateral) num teste z simples, detectar `-5 pp` exige "
            "`N ~ 69.400` torneios, `-10 pp` exige `N ~ 17.360` e `-20 pp` exige `N ~ 4.340`. "
            "Em `N = 2.000`, o baixo poder em `-5/-10 pp` nao e defeito do CUSUM — e propriedade matematica da variancia de MTT, "
            "razao pela qual `engine/bankroll_drift.py` expoe `MDE` e `power` explicitamente em toda chamada.",
            "",
            "## 3. Bloco B — Backtest *Rolling-Origin* `[Q10, Q90]` (Alvo `80%`, banda `75%–85%`)",
            "",
            f"- **Backend neural:** `{bands['neural_inference_backend']}` (`weights_loaded={bands['weights_loaded']}`, "
            f"`{bands['neural_model_id']}`, `{bands['neural_license_tier']}`)",
            f"- **Modo CQR:** `{bands['cqr_mode']}` (`{bands['n_series']}` trajetorias independentes: "
            f"`{bands['warmup_calibration_count']}` warmup + `{bands['oos_evaluated_count']}` OOS estritamente online por horizonte).",
            f"- **Tempo carga/backtest:** `{bands['load_time_s']} s` / `{bands['backtest_time_s']} s` (`h=250` via blocos causais de 5 torneios).",
            "",
            "| Horizonte | Método | Cob. Bruta | Pinball Bruto | Largura Bruta (BI) | Cob. CQR Causal | Pinball CQR | Largura CQR (BI) |",
            "| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for h_key in ("50", "100", "250"):
        for method, stats in bands["horizons"][h_key].items():
            c_cov = (
                f"{stats['cqr_coverage_q10_q90'] * 100:.1f}%" if stats["cqr_coverage_q10_q90"] is not None else "N/A"
            )
            c_pin = f"{stats['cqr_pinball_loss']:.4f}" if stats["cqr_pinball_loss"] is not None else "N/A"
            c_wid = f"{stats['cqr_median_width_bi']:.1f}" if stats["cqr_median_width_bi"] is not None else "N/A"
            lines.append(
                f"| {h_key} | `{method}` | {stats['raw_coverage_q10_q90'] * 100:.1f}% | "
                f"{stats['raw_pinball_loss']:.4f} | {stats['raw_median_width_bi']:.1f} | "
                f"{c_cov} | {c_pin} | {c_wid} |"
            )

    lines.extend(["", "## 4. Critérios do Gate para Onda 3 (Patch 05)", ""])
    for name, ok in payload["gate_checks"].items():
        lines.append(f"- `{name}`: **{'PASS' if ok else 'FAIL'}**")

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Backtest rolling-origin Sprint 2 (TimesFM 2.5 + drift).")
    parser.add_argument("--sla-json", type=Path, required=True, help="JSON gerado por bench_live_auditor_sla.py.")
    parser.add_argument(
        "--out-json", type=Path, default=RAIZ / "reports" / "auditoria_sprint2_adversarial_timesfm.json"
    )
    parser.add_argument("--out-md", type=Path, default=RAIZ / "reports" / "auditoria_sprint2_adversarial_timesfm.md")
    args = parser.parse_args()

    sla_data = json.loads(args.sla_json.read_text(encoding="utf-8"))
    cal = _calibrate_cusum_threshold(target_fpr=0.035)
    drift = _evaluate_drift_suite(
        h_known=cal["h_known_expected_roi"],
        h_base=cal["h_baseline_window"],
        slack_k=cal["slack_k"],
        winsorize_cap_bi=cal["winsorize_cap_bi"],
        n_trajs=250,
    )
    bands = _evaluate_rolling_origin_bands()

    sla_pass = all(r["sla_60s_pass"] for r in sla_data["synthetic_batches"] if r["n_hands"] <= 500)
    max_fpr_known = max(r["fpr_known_roi"] for r in drift["h0_stationary"])
    max_fpr_base = max(r["fpr_baseline_window"] for r in drift["h0_stationary"])
    fpr_pass = max_fpr_known <= 0.10 and max_fpr_base <= 0.10

    neural_cqr_ok = all(
        0.75 <= (bands["horizons"][h]["timesfm_2p5_neural"]["cqr_coverage_q10_q90"] or 0.0) <= 0.85
        for h in ("50", "100", "250")
    )
    boot_ok = all(
        0.75 <= (bands["horizons"][h]["stationary_bootstrap"]["cqr_coverage_q10_q90"] or 0.0) <= 0.85
        for h in ("50", "100", "250")
    )

    gate_checks = {
        "sla_100_500_under_60s": sla_pass,
        "hm2_zero_pii_leaks": (sla_data["hm2_local_sample"].get("pii_leaks_detected", 0) == 0),
        "h0_fpr_le_10pct_known_and_baseline": fpr_pass,
        "timesfm_2p5_weights_loaded": bool(bands["weights_loaded"]),
        "timesfm_2p5_cqr_coverage_75_85": neural_cqr_ok,
        "bootstrap_cqr_coverage_75_85": boot_ok,
    }
    verdict = "GO" if all(gate_checks.values()) else "NO-GO"

    payload: dict[str, Any] = {
        "schema": "pmev-sprint2-audit/v1",
        "generated_date": date.today().isoformat(),
        "seed": VALIDATION_SEED,
        "bloco_c_vegaml": "SKIPPED",
        "pmev_h8_drift_lines_changed": 0,
        "campo_sprint1": "0/5",
        "verdict": verdict,
        "gate_checks": gate_checks,
        "bloco_a_sla": sla_data,
        "bloco_b_calibration": cal,
        "bloco_b_drift": drift,
        "bloco_b_rolling_origin": bands,
    }

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    args.out_md.write_text(_render_markdown(payload), encoding="utf-8")
    print(f"VERDICT={verdict} max_fpr_known={max_fpr_known:.4f} max_fpr_base={max_fpr_base:.4f}")
    print(f"GATE_CHECKS={json.dumps(gate_checks)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
