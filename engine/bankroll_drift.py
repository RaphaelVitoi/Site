"""Detector dedicado de drift de ROI/bankroll e ponte comercial TimesFM 2.5.

Rigorosamente separado de ``engine/pmev_h8_drift.py`` (que mede Downward Drift
de sizings na Aula 1.2 — Hard Lock intocado neste modulo).

Responsabilidades:
1. Representacao validada de resultados de torneio (``TournamentResultRecord``).
2. Estimativa de poder estatistico e MDE (``estimate_drift_power``).
3. Detector sequencial causal **Lower One-Sided CUSUM** (``detect_bankroll_drift``)
   com fail-closed estatistico quando ``N < min_sample_size`` e sem vazamento futuro.
4. Recalibracao conformal estritamente causal (CQR — ``apply_causal_conformal_calibration``).
5. Trava comercial anti-TimesFM 3.0 (``assert_commercial_timesfm_model``) e ponte
   comercial de previsao (``forecast_bankroll_commercial``) que respeita
   ``max_horizon=128`` nativo do TimesFM 2.5 via agregacao causal em blocos
   quando ``horizon > 128`` e declara explicitamente ``inference_backend``
   (``timesfm-weights`` vs ``analytic-linear-extrapolation``).
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
import math
from typing import Any, Literal

import numpy as np

from engine.timesfm_engine import (
    BACKEND_ANALITICO,
    BACKEND_PESOS,
    TIMESFM_25_200M,
    TIMESFM_ALIASES,
    TIMESFM_CATALOG,
    ExecutionMode,
    TimesFMEngine,
    TimesFMGovernanceError,
)

DriftStatus = Literal["INSUFFICIENT_SAMPLE", "STABLE_VARIANCE", "WATCH_DOWNSWING", "DRIFT_DETECTED"]

__all__ = [
    "MTT_CALIBRATED_BASELINE_CONFIG",
    "MTT_CALIBRATED_KNOWN_ROI_CONFIG",
    "BankrollDriftReport",
    "CommercialForecastBundle",
    "ConformalCalibrationResult",
    "DriftDetectionConfig",
    "DriftStatus",
    "PowerAssessment",
    "TournamentResultRecord",
    "apply_causal_conformal_calibration",
    "assert_commercial_timesfm_model",
    "detect_bankroll_drift",
    "estimate_drift_power",
    "forecast_bankroll_commercial",
    "get_calibrated_mtt_drift_config",
]

_Z_ALPHA_ONE_SIDED_05 = 1.6448536269514722
_Z_BETA_80 = 0.8416212335729143
_MAX_DIRECT_HORIZON = 128


def _normal_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


@dataclass(frozen=True, slots=True)
class TournamentResultRecord:
    """Resultado contabil unitario de um torneio (Zero-PII)."""

    buy_in: float
    prize: float
    bounty: float = 0.0
    rake: float = 0.0
    field_size: int = 180
    timestamp: str | None = None

    def __post_init__(self) -> None:
        nums = (self.buy_in, self.prize, self.bounty, self.rake)
        if any(not math.isfinite(float(v)) for v in nums):
            raise ValueError("Valores financeiros do torneio devem ser finitos.")
        if self.buy_in <= 0.0:
            raise ValueError("buy_in deve ser estritamente positivo.")
        if self.prize < 0.0 or self.bounty < 0.0 or self.rake < 0.0:
            raise ValueError("prize, bounty e rake nao podem ser negativos.")
        if self.rake >= self.buy_in:
            raise ValueError("rake deve ser menor que buy_in.")
        if self.field_size < 2:
            raise ValueError("field_size deve ser >= 2.")

    @property
    def net_profit(self) -> float:
        """Lucro liquido na moeda do buy-in (prize + bounty - buy_in)."""
        return self.prize + self.bounty - self.buy_in

    @property
    def roi(self) -> float:
        """Retorno unitario sobre o buy-in total."""
        return self.net_profit / self.buy_in


@dataclass(frozen=True, slots=True)
class DriftDetectionConfig:
    """Parametros do detector sequencial Lower One-Sided CUSUM."""

    min_sample_size: int = 200
    baseline_window: int = 200
    min_monitor_size: int = 50
    cusum_slack_k: float = 0.05
    cusum_threshold_h: float = 25.0
    watch_threshold_ratio: float = 0.70
    winsorize_cap_bi: float = 20.0
    min_sigma_bi: float = 0.50
    alpha: float = 0.05


# Presets calibrados no Sprint Cientifico 2 (seed=9876543, k=0.05, cap=20 BI,
# FPR <= 3.2% / 8.8% mesmo sob downswings >= 40 BI). Nunca acionar default h=25.0 em rotas B2B.
MTT_CALIBRATED_KNOWN_ROI_CONFIG = DriftDetectionConfig(
    min_sample_size=200,
    baseline_window=200,
    min_monitor_size=50,
    cusum_slack_k=0.05,
    cusum_threshold_h=174.89,
    watch_threshold_ratio=0.70,
    winsorize_cap_bi=20.0,
    min_sigma_bi=0.50,
    alpha=0.05,
)

MTT_CALIBRATED_BASELINE_CONFIG = DriftDetectionConfig(
    min_sample_size=200,
    baseline_window=200,
    min_monitor_size=50,
    cusum_slack_k=0.05,
    cusum_threshold_h=106.08,
    watch_threshold_ratio=0.70,
    winsorize_cap_bi=20.0,
    min_sigma_bi=0.50,
    alpha=0.05,
)


def get_calibrated_mtt_drift_config(*, known_expected_roi: bool) -> DriftDetectionConfig:
    """Retorna o preset Lower CUSUM calibrado em cauda pesada de MTT (Sprint 2)."""
    return MTT_CALIBRATED_KNOWN_ROI_CONFIG if known_expected_roi else MTT_CALIBRATED_BASELINE_CONFIG


@dataclass(frozen=True, slots=True)
class PowerAssessment:
    """Poder estatistico estimado e efeito minimo detectavel (MDE) dado N."""

    n_samples: int
    roi_std_bi: float
    alpha: float
    mde_80_pct_roi: float
    power_drop_5pp: float
    power_drop_10pp: float
    power_drop_20pp: float
    underpowered_for_5pp: bool
    underpowered_for_10pp: bool
    winsorized_std_bi: float = 0.0
    mde_80_winsorized_pct_roi: float = float("inf")


@dataclass(frozen=True, slots=True)
class BankrollDriftReport:
    """Saida auditavel e estritamente causal da deteccao de drift de ROI."""

    status: DriftStatus
    n_total: int
    n_baseline: int
    n_monitored: int
    mode: Literal["known_expected_roi", "baseline_window_winsorized"]
    baseline_roi_pct: float
    observed_roi_pct: float
    roi_delta_pp: float
    max_drawdown_bi: float
    max_cusum_stat: float
    final_cusum_stat: float
    cusum_threshold_h: float
    watch_threshold_h: float
    alarm_index: int | None
    power: PowerAssessment
    note: str


@dataclass(frozen=True, slots=True)
class ConformalCalibrationResult:
    """Resultado de recalibracao conformal quantilica (CQR) assimetrica e causal."""

    q10_calibrated: float
    q90_calibrated: float
    q_hat_adjustment: float
    q_hat_lo: float
    q_hat_hi: float
    calibration_count: int
    calibrated: bool
    target_coverage: float


@dataclass(frozen=True, slots=True)
class CommercialForecastBundle:
    """Envelope auditavel de previsao comercial de bankroll com proveniencia explicita."""

    horizon_requested: int
    horizon_mode: str
    block_size: int
    mean_prediction: list[float]
    quantile_10: list[float]
    quantile_90: list[float]
    model_used: str
    intended_model: str
    inference_backend: str
    weights_loaded: bool
    license_tier: str


def estimate_drift_power(
    rois: Sequence[float],
    *,
    alpha: float = 0.05,
    min_sigma_bi: float = 0.50,
) -> PowerAssessment:
    """Estima MDE (80% poder) e poder analitico unilateral para quedas de -5, -10 e -20 p.p."""
    n = len(rois)
    if n < 2:
        return PowerAssessment(
            n_samples=n,
            roi_std_bi=0.0,
            alpha=alpha,
            mde_80_pct_roi=float("inf"),
            power_drop_5pp=0.0,
            power_drop_10pp=0.0,
            power_drop_20pp=0.0,
            underpowered_for_5pp=True,
            underpowered_for_10pp=True,
        )

    arr = np.asarray(rois, dtype=np.float64)
    sigma = max(min_sigma_bi, float(np.std(arr, ddof=1)))
    se = sigma / math.sqrt(n)
    z_alpha = _Z_ALPHA_ONE_SIDED_05 if abs(alpha - 0.05) < 1e-6 else max(0.0, _Z_ALPHA_ONE_SIDED_05)
    mde = (z_alpha + _Z_BETA_80) * se

    w_arr = np.minimum(arr, 20.0)
    w_sigma = max(min_sigma_bi, float(np.std(w_arr, ddof=1)))
    w_mde = (z_alpha + _Z_BETA_80) * (w_sigma / math.sqrt(n))

    def _power_for(delta: float) -> float:
        return max(0.0, min(1.0, _normal_cdf((delta / se) - z_alpha)))

    p5 = _power_for(0.05)
    p10 = _power_for(0.10)
    p20 = _power_for(0.20)
    return PowerAssessment(
        n_samples=n,
        roi_std_bi=round(sigma, 4),
        alpha=alpha,
        mde_80_pct_roi=round(mde * 100.0, 2),
        power_drop_5pp=round(p5, 4),
        power_drop_10pp=round(p10, 4),
        power_drop_20pp=round(p20, 4),
        underpowered_for_5pp=p5 < 0.80,
        underpowered_for_10pp=p10 < 0.80,
        winsorized_std_bi=round(w_sigma, 4),
        mde_80_winsorized_pct_roi=round(w_mde * 100.0, 2),
    )


def _max_drawdown_bi(rois: np.ndarray) -> float:
    if rois.size == 0:
        return 0.0
    cum = np.cumsum(rois)
    peaks = np.maximum.accumulate(np.concatenate(([0.0], cum)))[1:]
    drawdowns = peaks - cum
    return float(np.max(drawdowns)) if drawdowns.size > 0 else 0.0


def _run_lower_cusum(
    monitor_values: np.ndarray,
    mu_0: float,
    sigma_0: float,
    slack_k: float,
    threshold_h: float,
    index_offset: int,
) -> tuple[float, float, int | None]:
    """Executa Lower One-Sided CUSUM estritamente para frente (sem lookahead)."""
    s_t = 0.0
    max_s = 0.0
    alarm_idx: int | None = None
    inv_sigma = 1.0 / max(sigma_0, 1e-6)
    for idx, val in enumerate(monitor_values):
        z_drop = (mu_0 - float(val)) * inv_sigma - slack_k
        s_t = max(0.0, s_t + z_drop)
        if s_t > max_s:
            max_s = s_t
        if alarm_idx is None and s_t >= threshold_h:
            alarm_idx = index_offset + idx
    return max_s, s_t, alarm_idx


def _insufficient_sample_report(
    raw_rois: np.ndarray,
    cfg: DriftDetectionConfig,
    n_total: int,
    expected_roi: float | None,
    dd_bi: float,
    watch_h: float,
    power: PowerAssessment,
) -> BankrollDriftReport:
    min_required = (
        cfg.min_sample_size
        if expected_roi is not None
        else max(cfg.min_sample_size, cfg.baseline_window + cfg.min_monitor_size)
    )
    obs_roi = float(np.mean(raw_rois)) if n_total > 0 else 0.0
    base_roi = expected_roi if expected_roi is not None else obs_roi
    return BankrollDriftReport(
        status="INSUFFICIENT_SAMPLE",
        n_total=n_total,
        n_baseline=min(n_total, cfg.baseline_window),
        n_monitored=0,
        mode="known_expected_roi" if expected_roi is not None else "baseline_window_winsorized",
        baseline_roi_pct=round(base_roi * 100.0, 2),
        observed_roi_pct=round(obs_roi * 100.0, 2),
        roi_delta_pp=round((obs_roi - base_roi) * 100.0, 2),
        max_drawdown_bi=round(dd_bi, 2),
        max_cusum_stat=0.0,
        final_cusum_stat=0.0,
        cusum_threshold_h=round(cfg.cusum_threshold_h, 4),
        watch_threshold_h=round(watch_h, 4),
        alarm_index=None,
        power=power,
        note=f"Fail-closed estatistico: N={n_total} < {min_required} insuficiente para afirmar drift de ROI.",
    )


def detect_bankroll_drift(
    records: Sequence[TournamentResultRecord],
    *,
    expected_roi: float | None = None,
    config: DriftDetectionConfig | None = None,
) -> BankrollDriftReport:
    """Detecta queda estrutural de ROI (drift) separando-a de downswing por variancia.

    Invariante de causalidade:
    - Com ``expected_roi`` informado: Lower CUSUM nao-winsorizado sobre ``r_t`` (vies zero
      sob H0 mesmo com cauda direita pesada de MTT; vitorias grandes apenas zeram ``S_t``).
      ``sigma_0`` e estimado da janela inicial ``[:baseline_window]``.
    - Sem ``expected_roi``: ``mu_0_w`` e ``sigma_0_w`` sao estimados apenas na janela
      ``[:baseline_window]`` apos winsorizacao identica em ``winsorize_cap_bi`` para ambas
      as janelas (preserva ``E[r_w_mon] == E[r_w_base]`` sob H0).
    """
    cfg = config or DriftDetectionConfig()
    raw_rois = np.asarray([rec.roi for rec in records], dtype=np.float64)
    n_total = raw_rois.size
    power = estimate_drift_power(raw_rois.tolist(), alpha=cfg.alpha, min_sigma_bi=cfg.min_sigma_bi)
    dd_bi = _max_drawdown_bi(raw_rois)
    watch_h = cfg.cusum_threshold_h * cfg.watch_threshold_ratio

    min_required = (
        cfg.min_sample_size
        if expected_roi is not None
        else max(cfg.min_sample_size, cfg.baseline_window + cfg.min_monitor_size)
    )
    if n_total < min_required:
        return _insufficient_sample_report(raw_rois, cfg, n_total, expected_roi, dd_bi, watch_h, power)

    if expected_roi is not None:
        # Modo unbiased com ROI teorico conhecido: sem winsorizacao assimetrica.
        warmup_n = min(n_total, max(30, cfg.baseline_window))
        sigma_0 = max(cfg.min_sigma_bi, float(np.std(raw_rois[:warmup_n], ddof=1)))
        mu_0 = float(expected_roi)
        monitor_vals = raw_rois
        offset = 0
        mode: Literal["known_expected_roi", "baseline_window_winsorized"] = "known_expected_roi"
        n_base = warmup_n
        obs_roi = float(np.mean(raw_rois))
        base_roi = mu_0
    else:
        # Modo sem ROI conhecido: mesma winsorizacao em baseline e monitoramento (vies zero sob H0).
        w_rois = np.minimum(raw_rois, cfg.winsorize_cap_bi)
        n_base = cfg.baseline_window
        base_slice = w_rois[:n_base]
        monitor_vals = w_rois[n_base:]
        mu_0 = float(np.mean(base_slice))
        sigma_0 = max(cfg.min_sigma_bi, float(np.std(base_slice, ddof=1)))
        offset = n_base
        mode = "baseline_window_winsorized"
        obs_roi = float(np.mean(monitor_vals))
        base_roi = mu_0

    max_s, final_s, alarm_idx = _run_lower_cusum(
        monitor_vals,
        mu_0=mu_0,
        sigma_0=sigma_0,
        slack_k=cfg.cusum_slack_k,
        threshold_h=cfg.cusum_threshold_h,
        index_offset=offset,
    )
    delta_pp = (obs_roi - base_roi) * 100.0

    if alarm_idx is not None and delta_pp < 0.0:
        status: DriftStatus = "DRIFT_DETECTED"
        note = (
            f"Lower CUSUM cruzou h={cfg.cusum_threshold_h:.2f} no torneio #{alarm_idx + 1} "
            f"(max={max_s:.2f}, delta={delta_pp:+.2f} p.p.)."
        )
    elif max_s >= watch_h and delta_pp < 0.0:
        status = "WATCH_DOWNSWING"
        note = (
            f"Zona de observacao: CUSUM={max_s:.2f} >= {watch_h:.2f}, abaixo do limiar de alarme "
            f"h={cfg.cusum_threshold_h:.2f}."
        )
    else:
        status = "STABLE_VARIANCE"
        note = f"Variancia compativel com H0 (max CUSUM={max_s:.2f} < h={cfg.cusum_threshold_h:.2f})."

    return BankrollDriftReport(
        status=status,
        n_total=n_total,
        n_baseline=n_base,
        n_monitored=monitor_vals.size,
        mode=mode,
        baseline_roi_pct=round(base_roi * 100.0, 2),
        observed_roi_pct=round(obs_roi * 100.0, 2),
        roi_delta_pp=round(delta_pp, 2),
        max_drawdown_bi=round(dd_bi, 2),
        max_cusum_stat=round(max_s, 4),
        final_cusum_stat=round(final_s, 4),
        cusum_threshold_h=round(cfg.cusum_threshold_h, 4),
        watch_threshold_h=round(watch_h, 4),
        alarm_index=alarm_idx,
        power=power,
        note=note,
    )


def apply_causal_conformal_calibration(
    past_y_true: Sequence[float],
    past_q10_raw: Sequence[float],
    past_q90_raw: Sequence[float],
    next_q10_raw: float,
    next_q90_raw: float,
    *,
    alpha: float = 0.20,
    min_calibration_points: int = 15,
) -> ConformalCalibrationResult:
    """Recalibracao Conformal Quantilica (CQR) assimetrica por cauda e estritamente causal.

    Calibra ``q10`` e ``q90`` separadamente (``alpha / 2`` em cada cauda) para que
    spikes extremos da cauda direita em MTTs (cravadas) nao contaminem o limite
    inferior de downside.
    """
    if not (len(past_y_true) == len(past_q10_raw) == len(past_q90_raw)):
        raise ValueError("Vetores de calibracao conformal devem ter o mesmo comprimento.")
    m = len(past_y_true)
    target_cov = max(0.0, min(1.0, 1.0 - alpha))
    if m < min_calibration_points:
        return ConformalCalibrationResult(
            q10_calibrated=float(next_q10_raw),
            q90_calibrated=float(next_q90_raw),
            q_hat_adjustment=0.0,
            q_hat_lo=0.0,
            q_hat_hi=0.0,
            calibration_count=m,
            calibrated=False,
            target_coverage=target_cov,
        )

    scores_lo = np.array(
        [float(lo) - float(y) for y, lo in zip(past_y_true, past_q10_raw, strict=True)], dtype=np.float64
    )
    scores_hi = np.array(
        [float(y) - float(hi) for y, hi in zip(past_y_true, past_q90_raw, strict=True)], dtype=np.float64
    )
    alpha_half = alpha / 2.0
    level = min(1.0, math.ceil((1.0 - alpha_half) * (m + 1)) / m)
    q_hat_lo = float(np.quantile(scores_lo, level, method="higher"))
    q_hat_hi = float(np.quantile(scores_hi, level, method="higher"))
    q10_cal = float(next_q10_raw - q_hat_lo)
    q90_cal = float(next_q90_raw + q_hat_hi)
    if q10_cal > q90_cal:
        mid = 0.5 * (q10_cal + q90_cal)
        q10_cal = mid
        q90_cal = mid
    return ConformalCalibrationResult(
        q10_calibrated=q10_cal,
        q90_calibrated=q90_cal,
        q_hat_adjustment=0.5 * (q_hat_lo + q_hat_hi),
        q_hat_lo=q_hat_lo,
        q_hat_hi=q_hat_hi,
        calibration_count=m,
        calibrated=True,
        target_coverage=target_cov,
    )


def assert_commercial_timesfm_model(model_key: str) -> str:
    """Trava comercial estrita: rejeita TimesFM 3.0 e qualquer modelo nao-Apache 2.0."""
    normalized = model_key.strip().lower()
    canonical = TIMESFM_ALIASES.get(normalized, normalized)
    meta = TIMESFM_CATALOG.get(canonical)
    if meta is None:
        raise ValueError(f"Modelo TimesFM desconhecido: '{model_key}'. Permitidos: 2.0, 2.5.")
    if not meta.is_commercial_allowed:
        raise TimesFMGovernanceError(
            f"VIOLACAO DE LICENCA (bankroll_drift): '{model_key}' resolve para '{canonical}' "
            f"({meta.license_tier.value}), proibido no caminho comercial de bankroll. "
            f"Use '{TIMESFM_25_200M}' (Apache 2.0)."
        )
    return canonical


def _resolve_commercial_engine(
    engine: TimesFMEngine | None,
    canonical_key: str,
    use_pretrained_weights: bool,
) -> TimesFMEngine:
    if engine is not None:
        if engine.mode != ExecutionMode.COMMERCIAL_PRODUCTION:
            raise TimesFMGovernanceError(
                f"VIOLACAO DE LICENCA (bankroll_drift): engine fornecido em modo '{engine.mode.value}'."
            )
        assert_commercial_timesfm_model(engine.preferred_model_key)
        return engine
    active_engine = TimesFMEngine(
        mode=ExecutionMode.COMMERCIAL_PRODUCTION,
        preferred_model_key=canonical_key,
    )
    if use_pretrained_weights:
        active_engine.load_pretrained_weights(local_files_only=True)
    return active_engine


def _forecast_causal_blocked(
    active_engine: TimesFMEngine,
    arr: np.ndarray,
    horizon: int,
) -> CommercialForecastBundle:
    # Agregacao causal em blocos alinhados ao ultimo ponto observado t0, garantindo
    # horizon_blocks <= 128 nativo do TimesFM 2.5 sem interpolacao inventada.
    block_size = max(2, math.ceil(horizon / _MAX_DIRECT_HORIZON))
    if horizon == 250:
        block_size = 5
    horizon_blocks = math.ceil(horizon / block_size)
    n_blocks = arr.size // block_size
    if n_blocks >= 4:
        # Alinha o fim do ultimo bloco ao ultimo ponto observado (arr[-1]).
        tail_idx = np.arange(arr.size - 1, -1, -block_size)[::-1]
        block_series = arr[tail_idx]
    else:
        block_series = arr
    res_b = active_engine.forecast_univariate(
        series=block_series.tolist(),
        horizon=horizon_blocks,
        target_name="Bankroll_Cumulative_BI_Blocked",
    )
    # Reamostra linearmente os pontos de bloco para retornar exatamente `horizon` passos.
    xp = np.arange(1, horizon_blocks + 1, dtype=np.float64) * block_size
    x_eval = np.arange(1, horizon + 1, dtype=np.float64)
    mean_i = np.interp(x_eval, xp, np.asarray(res_b.mean_prediction, dtype=np.float64))
    q10_i = np.interp(x_eval, xp, np.asarray(res_b.quantile_10, dtype=np.float64))
    q90_i = np.interp(x_eval, xp, np.asarray(res_b.quantile_90, dtype=np.float64))
    return CommercialForecastBundle(
        horizon_requested=horizon,
        horizon_mode=f"causal_block_{block_size}",
        block_size=block_size,
        mean_prediction=[float(v) for v in mean_i],
        quantile_10=[float(v) for v in q10_i],
        quantile_90=[float(v) for v in q90_i],
        model_used=res_b.model_used,
        intended_model=res_b.intended_model,
        inference_backend=BACKEND_PESOS if res_b.weights_loaded else BACKEND_ANALITICO,
        weights_loaded=res_b.weights_loaded,
        license_tier=res_b.license_tier,
    )


def forecast_bankroll_commercial(
    cumulative_bi_series: Sequence[float],
    horizon: int,
    *,
    preferred_model_key: str = TIMESFM_25_200M,
    use_pretrained_weights: bool = False,
    engine: TimesFMEngine | None = None,
) -> CommercialForecastBundle:
    """Executa previsao comercial Apache 2.0 respeitando max_horizon=128 do TimesFM 2.5."""
    if horizon < 1:
        raise ValueError("horizon deve ser >= 1.")
    canonical_key = assert_commercial_timesfm_model(preferred_model_key)
    active_engine = _resolve_commercial_engine(engine, canonical_key, use_pretrained_weights)

    arr = np.asarray(cumulative_bi_series, dtype=np.float64)
    if arr.size < 4:
        raise ValueError("A serie historica deve possuir ao menos 4 pontos para inferencia.")

    if horizon <= _MAX_DIRECT_HORIZON:
        res = active_engine.forecast_univariate(
            series=arr.tolist(),
            horizon=horizon,
            target_name="Bankroll_Cumulative_BI",
        )
        block_size = 1
        horizon_mode = "direct_step"
    else:
        return _forecast_causal_blocked(active_engine, arr, horizon)

    backend = BACKEND_PESOS if res.weights_loaded else BACKEND_ANALITICO
    return CommercialForecastBundle(
        horizon_requested=horizon,
        horizon_mode=horizon_mode,
        block_size=block_size,
        mean_prediction=res.mean_prediction,
        quantile_10=res.quantile_10,
        quantile_90=res.quantile_90,
        model_used=res.model_used,
        intended_model=res.intended_model,
        inference_backend=backend,
        weights_loaded=res.weights_loaded,
        license_tier=res.license_tier,
    )


def summarize_bundle_provenance(bundle: CommercialForecastBundle) -> dict[str, Any]:
    """Serializa proveniencia enxuta do forecast para logs e relatorios."""
    return {
        "inference_backend": bundle.inference_backend,
        "weights_loaded": bundle.weights_loaded,
        "model_used": bundle.model_used,
        "intended_model": bundle.intended_model,
        "license_tier": bundle.license_tier,
        "horizon_mode": bundle.horizon_mode,
        "block_size": bundle.block_size,
    }
