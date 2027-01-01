"""Unit and falsification tests for H2 (Kim mediation) and H11 (pot-odds insolvency)."""

from __future__ import annotations

import numpy as np
import pytest

from engine.pmev_kim_mediation import evaluate_h2_kim_mediation, fit_ols_mediation
from engine.pmev_pot_odds_insolvency import (
    PotOddsSpot,
    evaluate_h11_pot_odds_insolvency,
    evaluate_linear_pot_odds_call,
    evaluate_pmev_fgs_call,
)


def test_h2_mediation_corroborated_with_null_control_rejected() -> None:
    res = evaluate_h2_kim_mediation(seed=20261213, n_samples=400)
    assert res["id"] == "H2"
    assert res["estado_evidencia"] == "evidencia_computacional"
    assert res["data_regime"] == "synthetic_structural_icm_panel_with_null_control"
    assert res["mediated_passed"] is True
    assert res["null_control_rejected"] is True
    assert res["verdict"] == "corroborada"
    assert res["mediated_panel"]["attenuation_ratio"] >= 0.50
    assert res["mediated_panel"]["p_value_mediation"] < 0.05
    assert abs(res["null_control_panel"]["attenuation_ratio"]) < 0.15
    assert res["null_control_panel"]["p_value_mediation"] > 0.05


def test_h2_mediation_is_deterministic() -> None:
    assert evaluate_h2_kim_mediation(seed=20261213, n_samples=120) == evaluate_h2_kim_mediation(
        seed=20261213, n_samples=120
    )


def test_h2_fit_ols_mediation_guards_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="same number of rows"):
        fit_ols_mediation(np.zeros(10), np.zeros(9), np.zeros((10, 1)))
    with pytest.raises(ValueError, match="Insufficient observations"):
        fit_ols_mediation(np.zeros(4), np.zeros(4), np.zeros((4, 2)))
    with pytest.raises(ValueError, match="n_samples"):
        evaluate_h2_kim_mediation(n_samples=10)


def test_h2_fit_ols_mediation_detects_zero_attenuation_on_orthogonal_z() -> None:
    rng = np.random.default_rng(7)
    x = rng.normal(size=200)
    z = rng.normal(size=(200, 1))
    y = 2.0 * x + rng.normal(scale=0.1, size=200)
    m = fit_ols_mediation(y, x, z, seed=7)
    assert abs(m.attenuation_ratio) < 0.05
    assert m.p_value_mediation > 0.05


def test_h11_linear_pot_odds_threshold() -> None:
    # dead_pot=2, call=4 => total=10 => req=0.40
    assert evaluate_linear_pot_odds_call(2.0, 4.0, 0.40) is True
    assert evaluate_linear_pot_odds_call(2.0, 4.0, 0.39) is False
    assert evaluate_linear_pot_odds_call(0.0, 0.0, 0.50) is False


def test_h11_pmev_fgs_call_runs_deterministically() -> None:
    spot = PotOddsSpot(
        stacks=(10.0, 12.0, 14.0),
        payouts=(65.0, 35.0),
        hero_idx=0,
        villain_idx=1,
        dead_pot=1.8,
        call_amount=6.0,
        hand_equity=0.48,
        sb=0.5,
        bb=1.0,
        ante=0.1,
        button_idx=0,
    )
    should_call, ev_call, ev_fold = evaluate_pmev_fgs_call(spot)
    assert isinstance(should_call, bool)
    assert np.isfinite(ev_call)
    assert np.isfinite(ev_fold)


def test_h11_blind_oos_confrontation_corroborated_and_wta_control_passes() -> None:
    res = evaluate_h11_pot_odds_insolvency()
    assert res["id"] == "H11"
    assert res["estado_evidencia"] == "evidencia_computacional"
    assert res["data_regime"] == "blind_oos_computational_3_4p_fgs1_confrontation"
    assert res["wta_negative_control"]["control_passed"] is True
    assert res["wta_negative_control"]["max_ev_diff_t_dollars"] <= 1e-8
    assert res["ci95_low_t_dollars"] > res["mde_t_dollars"]
    assert res["verdict"] == "corroborada"
    assert len(res["by_seed"]) == 5


def test_h11_guards_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty seeds"):
        evaluate_h11_pot_odds_insolvency(seeds=())
    with pytest.raises(ValueError, match="spots_per_seed"):
        evaluate_h11_pot_odds_insolvency(spots_per_seed=5)
