"""Testes matematicos e decisionais de engine/pmev_fgs.py (FGS 1-3 e piSCO-lite)."""

from __future__ import annotations

import numpy as np
import pytest

from engine.icm_matrix import calculate_malmuth_harville_icm
from engine.pmev_baselines import chip_ev_dollars
from engine.pmev_fgs import (
    FGS_DEPTH_UNIT,
    HARNESS_SCOPE,
    calculate_fgs_equity,
    evaluate_fgs_decisional_benchmark,
)

CASOS_NON_WTA = [
    ([10.0, 10.0, 10.0], [65.0, 35.0]),
    ([14.0, 9.0, 7.0], [50.0, 30.0, 20.0]),
    ([16.0, 10.0, 9.0, 5.0], [50.0, 30.0, 20.0]),
    ([22.0, 8.0, 6.0, 4.0], [45.0, 30.0, 15.0, 10.0]),
]


@pytest.mark.unit
@pytest.mark.parametrize(("stacks", "payouts"), CASOS_NON_WTA)
def test_depth_zero_reduces_exact_to_icm(stacks: list[float], payouts: list[float]) -> None:
    icm = calculate_malmuth_harville_icm(stacks, payouts)
    fgs0 = calculate_fgs_equity(stacks, payouts, depth=0, sb=0.5, bb=1.0, ante=0.1)
    assert np.max(np.abs(np.array(fgs0) - np.array(icm))) < 1e-9


@pytest.mark.unit
@pytest.mark.parametrize("depth", [0, 1, 2, 3])
@pytest.mark.parametrize(("stacks", "payouts"), CASOS_NON_WTA)
def test_fgs_conserves_prize_pool(stacks: list[float], payouts: list[float], depth: int) -> None:
    eq = calculate_fgs_equity(stacks, payouts, depth=depth, sb=0.5, bb=1.0, ante=0.125)
    expected_pool = sum(payouts[: len(stacks)])
    assert abs(sum(eq) - expected_pool) < 1e-9


@pytest.mark.unit
@pytest.mark.parametrize("depth", [1, 2, 3])
def test_fgs_collapses_on_winner_take_all_spin_control(depth: int) -> None:
    stacks = [12.0, 10.0, 8.0]
    payouts = [100.0]
    chip = chip_ev_dollars(stacks, payouts)
    icm = calculate_malmuth_harville_icm(stacks, payouts)
    fgs = calculate_fgs_equity(stacks, payouts, depth=depth, sb=0.5, bb=1.0, ante=0.1, button_idx=0)
    assert np.max(np.abs(np.array(fgs) - np.array(chip))) <= 1e-6
    assert np.max(np.abs(np.array(fgs) - np.array(icm))) <= 1e-6


@pytest.mark.unit
def test_fgs_positional_asymmetry_btn_vs_bb_non_wta() -> None:
    stacks = [10.0, 10.0, 10.0]
    payouts = [65.0, 35.0]
    icm = calculate_malmuth_harville_icm(stacks, payouts)
    fgs1 = calculate_fgs_equity(stacks, payouts, depth=1, sb=0.5, bb=1.0, ante=0.1, button_idx=0)
    # Com button_idx=0 em 3p: seat 0=BTN, seat 1=SB, seat 2=BB
    assert fgs1[0] > icm[0]
    assert fgs1[2] < icm[2]
    assert fgs1[0] > fgs1[2]


@pytest.mark.unit
def test_fgs_determinism_and_input_validation() -> None:
    stacks = [14.0, 9.0, 7.0]
    payouts = [50.0, 30.0, 20.0]
    r1 = calculate_fgs_equity(stacks, payouts, depth=3, sb=0.5, bb=1.0, ante=0.125, button_idx=1)
    r2 = calculate_fgs_equity(stacks, payouts, depth=3, sb=0.5, bb=1.0, ante=0.125, button_idx=1)
    assert r1 == r2

    with pytest.raises(ValueError, match="depth invalido"):
        calculate_fgs_equity(stacks, payouts, depth=4)
    with pytest.raises(ValueError, match="finitos e nao negativos"):
        calculate_fgs_equity([-1.0, 10.0, 10.0], payouts, depth=1)
    with pytest.raises(ValueError, match="nao pode exceder"):
        calculate_fgs_equity(stacks, payouts, depth=1, p_bvb_clash=0.7, p_bb_defend=0.5)


@pytest.mark.unit
def test_decisional_benchmark_is_deterministic_and_honest() -> None:
    b1 = evaluate_fgs_decisional_benchmark()
    b2 = evaluate_fgs_decisional_benchmark()
    assert b1 == b2
    assert b1["depth_unit"] == FGS_DEPTH_UNIT
    assert b1["harness_scope"] == HARNESS_SCOPE

    by_model = b1["by_model"]
    assert set(by_model) == {"chip_ev", "icm_ev", "fgs_1", "fgs_2", "fgs_3", "pmev_mfg"}
    assert by_model["fgs_3"]["mean_regret_t_dollars"] == 0.0
    assert by_model["fgs_3"]["brier_equity_share"] == 0.0
    assert b1["wta_negative_control"]["wta_control_passed"] is True
    assert b1["comparisons"]["fgs3_beats_chipev_decisional"] is True
    assert by_model["icm_ev"]["mean_regret_t_dollars"] <= by_model["chip_ev"]["mean_regret_t_dollars"]
