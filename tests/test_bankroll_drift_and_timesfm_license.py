"""Testes unitarios do detector de drift de bankroll e trava comercial TimesFM 3.0.

Rigorosamente separado de ``tests/test_pmev_h8_drift.py`` (Downward Drift da Aula 1.2).
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pytest

from engine.bankroll_drift import (
    DriftDetectionConfig,
    TournamentResultRecord,
    apply_causal_conformal_calibration,
    assert_commercial_timesfm_model,
    detect_bankroll_drift,
    estimate_drift_power,
    forecast_bankroll_commercial,
    summarize_bundle_provenance,
)
from engine.timesfm_engine import (
    BACKEND_ANALITICO,
    TIMESFM_25_200M,
    ExecutionMode,
    TimesFMEngine,
    TimesFMGovernanceError,
)

ROOT = Path(__file__).resolve().parents[1]
AUDIT_JSON = ROOT / "reports" / "auditoria_sprint2_adversarial_timesfm.json"


def _make_records(rois: list[float], buy_in: float = 10.0) -> list[TournamentResultRecord]:
    return [TournamentResultRecord(buy_in=buy_in, prize=max(0.0, (r + 1.0) * buy_in)) for r in rois]


@pytest.mark.unit
@pytest.mark.pmev
def test_tournament_record_validation() -> None:
    rec = TournamentResultRecord(buy_in=10.0, prize=25.0, bounty=5.0, rake=1.0, field_size=100)
    assert rec.net_profit == pytest.approx(20.0)
    assert rec.roi == pytest.approx(2.0)

    with pytest.raises(ValueError, match="buy_in"):
        TournamentResultRecord(buy_in=0.0, prize=10.0)
    with pytest.raises(ValueError, match="rake"):
        TournamentResultRecord(buy_in=10.0, prize=10.0, rake=10.0)
    with pytest.raises(ValueError, match="field_size"):
        TournamentResultRecord(buy_in=10.0, prize=10.0, field_size=1)


@pytest.mark.unit
@pytest.mark.pmev
def test_power_monotonicity_and_fail_closed_small_sample() -> None:
    rng = np.random.default_rng(1234)
    rois_small = rng.normal(0.10, 4.0, size=100).tolist()
    rois_large = rng.normal(0.10, 4.0, size=2000).tolist()

    p_small = estimate_drift_power(rois_small)
    p_large = estimate_drift_power(rois_large)
    assert p_large.mde_80_pct_roi < p_small.mde_80_pct_roi
    assert p_large.power_drop_20pp >= p_small.power_drop_20pp

    rep_insuf = detect_bankroll_drift(_make_records(rois_small))
    assert rep_insuf.status == "INSUFFICIENT_SAMPLE"
    assert rep_insuf.alarm_index is None
    assert "Fail-closed" in rep_insuf.note


@pytest.mark.unit
@pytest.mark.pmev
def test_cusum_drift_detection_and_strict_causality() -> None:
    rng = np.random.default_rng(2026)
    stable = rng.normal(0.15, 2.0, size=600).tolist()
    rep_stable = detect_bankroll_drift(
        _make_records(stable),
        expected_roi=0.15,
        config=DriftDetectionConfig(cusum_slack_k=0.02, cusum_threshold_h=12.0),
    )
    assert rep_stable.status == "STABLE_VARIANCE"

    # Usa mistura realista respeitando o piso de -1.0 BI (evita censura esquerda artificial).
    # Pre-drift: +0.15 BI medio; pos-drift: -0.70 BI medio (85% bust -1.0, 15% +1.0 -> E = -0.70).
    pre_rois = rng.choice([-1.0, 2.0], p=[0.6167, 0.3833], size=250).tolist()
    post_rois = rng.choice([-1.0, 1.0], p=[0.85, 0.15], size=600).tolist()
    dropped = pre_rois + post_rois
    rep_dropped = detect_bankroll_drift(
        _make_records(dropped),
        expected_roi=0.15,
        config=DriftDetectionConfig(cusum_slack_k=0.05, cusum_threshold_h=25.0),
    )
    assert rep_dropped.status == "DRIFT_DETECTED"
    assert rep_dropped.alarm_index is not None
    assert rep_dropped.alarm_index >= 250

    # Causalidade estrita: mutar futuro apos prefixo 400 nao muda o relatorio do prefixo.
    prefix_a = _make_records(dropped[:400])
    prefix_b = _make_records(dropped[:400] + [100.0] * 300)
    ra = detect_bankroll_drift(prefix_a, expected_roi=0.15)
    rb = detect_bankroll_drift(prefix_b[:400], expected_roi=0.15)
    assert ra == rb


@pytest.mark.unit
@pytest.mark.pmev
def test_causal_conformal_calibration_invariants() -> None:
    # Menos que min_calibration_points -> retorna banda bruta sem ajuste.
    raw = apply_causal_conformal_calibration([1.0] * 5, [0.0] * 5, [2.0] * 5, 10.0, 20.0)
    assert raw.calibrated is False
    assert raw.q10_calibrated == pytest.approx(10.0)
    assert raw.q90_calibrated == pytest.approx(20.0)

    # Erros sistematicos de +3.0 acima de q90 -> CQR assimetrico expande cauda superior
    # sem contaminar a cauda inferior com o spike extremo.
    past_y = [13.0] * 19 + [200.0]
    past_lo = [0.0] * 20
    past_hi = [10.0] * 20
    cal = apply_causal_conformal_calibration(past_y, past_lo, past_hi, 20.0, 30.0)
    assert cal.calibrated is True
    assert cal.q_hat_hi >= 3.0
    assert cal.q90_calibrated >= 33.0
    assert cal.q_hat_lo < 0.0
    assert cal.q10_calibrated > 20.0
    assert cal.q10_calibrated <= cal.q90_calibrated


@pytest.mark.unit
@pytest.mark.pmev
@pytest.mark.parametrize("bad_key", ["3.0", "330m", "timesfm-3.0", "timesfm-3.0-330m", "TIMESFM-3.0-330M"])
def test_bankroll_commercial_blocks_timesfm_3(bad_key: str) -> None:
    with pytest.raises(TimesFMGovernanceError, match="VIOLACAO DE LICENCA"):
        assert_commercial_timesfm_model(bad_key)

    with pytest.raises(TimesFMGovernanceError, match="VIOLACAO DE LICENCA"):
        forecast_bankroll_commercial([1.0, 2.0, 3.0, 4.0, 5.0], horizon=50, preferred_model_key=bad_key)

    # Engine em modo RESEARCH_BENCHMARK tambem e recusado no caminho comercial.
    research_engine = TimesFMEngine(
        mode=ExecutionMode.RESEARCH_BENCHMARK,
        preferred_model_key="timesfm-3.0-330m",
    )
    with pytest.raises(TimesFMGovernanceError, match="VIOLACAO DE LICENCA"):
        forecast_bankroll_commercial(
            [1.0, 2.0, 3.0, 4.0, 5.0],
            horizon=50,
            preferred_model_key=TIMESFM_25_200M,
            engine=research_engine,
        )


@pytest.mark.unit
@pytest.mark.pmev
def test_forecast_bankroll_commercial_horizons_and_provenance() -> None:
    series = np.cumsum(np.linspace(-0.5, 0.8, 120)).tolist()

    b50 = forecast_bankroll_commercial(series, horizon=50, use_pretrained_weights=False)
    assert b50.horizon_mode == "direct_step"
    assert b50.block_size == 1
    assert len(b50.mean_prediction) == 50
    assert b50.inference_backend == BACKEND_ANALITICO
    assert b50.weights_loaded is False

    b250 = forecast_bankroll_commercial(series, horizon=250, use_pretrained_weights=False)
    assert b250.horizon_mode == "causal_block_5"
    assert b250.block_size == 5
    assert len(b250.mean_prediction) == 250
    assert len(b250.quantile_10) == 250
    assert len(b250.quantile_90) == 250
    prov = summarize_bundle_provenance(b250)
    assert prov["inference_backend"] == BACKEND_ANALITICO
    assert prov["weights_loaded"] is False


@pytest.mark.unit
@pytest.mark.pmev
def test_sprint2_consolidated_audit_report_contract() -> None:
    assert AUDIT_JSON.is_file(), f"Relatorio Sprint 2 ausente: {AUDIT_JSON}"
    data = json.loads(AUDIT_JSON.read_text(encoding="utf-8"))
    assert data["schema"] == "pmev-sprint2-audit/v1"
    assert data["bloco_c_vegaml"] == "SKIPPED"
    assert data["pmev_h8_drift_lines_changed"] == 0
    assert data["seed"] == 20261213
    for row in data["bloco_a_sla"]["synthetic_batches"]:
        if row["n_hands"] <= 500:
            assert row["sla_60s_pass"] is True
    for row in data["bloco_b_drift"]["h0_stationary"]:
        assert row["fpr_known_roi"] <= 0.10
        assert row["fpr_baseline_window"] <= 0.10
