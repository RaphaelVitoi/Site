"""Testes matematicos e decisionais de engine/pmev_fgs.py (FGS 1-3 e piSCO-lite)."""

from __future__ import annotations

from collections.abc import Sequence
from typing import cast

import numpy as np
import pytest

from engine.icm_matrix import calculate_malmuth_harville_icm
from engine.pmev_baselines import chip_ev_dollars
from engine.pmev_fgs import (
    FGS_DEPTH_UNIT,
    HARNESS_SCOPE,
    _calculate_fgs_equity_reference,
    _fgs_recursive,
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


@pytest.mark.unit
@pytest.mark.parametrize(
    ("name", "stacks", "payouts", "depth", "sb", "bb", "ante", "button_idx", "p_bvb", "p_bbd"),
    [
        ("n2_bal_d1", [10.0, 10.0], [65.0, 35.0], 1, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        ("n2_asym_d3_btn1", [18.0, 2.0], [70.0, 30.0], 3, 0.5, 1.0, 0.2, 1, 0.35, 0.25),
        ("n2_ante_gt_stack", [0.4, 10.0], [65.0, 35.0], 3, 0.5, 1.0, 0.8, 0, 0.35, 0.25),
        ("n1_single", [10.0], [100.0], 2, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        ("n3_one_zero", [0.0, 10.0, 10.0], [65.0, 35.0], 3, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        ("n4_two_zeros", [12.0, 0.0, 8.0, 0.0], [60.0, 40.0], 3, 0.5, 1.0, 0.1, 2, 0.35, 0.25),
        ("n5_d1", [20.0, 15.0, 10.0, 8.0, 5.0], [50.0, 30.0, 20.0], 1, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        ("n5_d2_btn3", [20.0, 15.0, 10.0, 8.0, 5.0], [45.0, 25.0, 15.0, 10.0, 5.0], 2, 0.5, 1.0, 0.125, 3, 0.35, 0.25),
        ("n5_d3_short", [30.0, 12.0, 4.0, 1.2, 0.3], [50.0, 30.0, 20.0], 3, 0.5, 1.0, 0.5, 4, 0.35, 0.25),
        (
            "n6_d2",
            [25.0, 18.0, 14.0, 9.0, 6.0, 3.0],
            [40.0, 25.0, 15.0, 10.0, 6.0, 4.0],
            2,
            0.5,
            1.0,
            0.2,
            2,
            0.35,
            0.25,
        ),
        ("n3_ante_gt_all", [0.2, 0.3, 0.4], [65.0, 35.0], 3, 0.5, 1.0, 1.5, 0, 0.35, 0.25),
        ("n4_bb_gt_stack", [15.0, 0.4, 0.7, 10.0], [50.0, 30.0, 20.0], 3, 0.5, 2.0, 0.2, 0, 0.35, 0.25),
        ("n3_micro_stacks", [1e-6, 1e-6, 10.0], [65.0, 35.0], 3, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        ("n4_ties_d3", [8.0, 8.0, 8.0, 8.0], [50.0, 30.0, 20.0], 3, 0.5, 1.0, 0.25, 3, 0.35, 0.25),
        ("n3_flat_pay_d3", [12.0, 10.0, 8.0], [50.0, 50.0, 50.0], 3, 0.5, 1.0, 0.2, 0, 0.35, 0.25),
        ("n4_nonmono_pay_d3", [12.0, 10.0, 8.0, 6.0], [20.0, 50.0, 30.0], 3, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        ("n4_probs_0_0", [14.0, 9.0, 7.0, 5.0], [50.0, 30.0, 20.0], 3, 0.5, 1.0, 0.1, 2, 0.0, 0.0),
        ("n4_probs_4_6", [14.0, 9.0, 7.0, 5.0], [50.0, 30.0, 20.0], 3, 0.5, 1.0, 0.1, 2, 0.4, 0.6),
        ("n3_btn_neg", [14.0, 9.0, 7.0], [50.0, 30.0, 20.0], 2, 0.5, 1.0, 0.1, -1, 0.35, 0.25),
        ("n3_btn_big", [14.0, 9.0, 7.0], [50.0, 30.0, 20.0], 2, 0.5, 1.0, 0.1, 7, 0.35, 0.25),
    ],
)
def test_fast_fgs_matches_reference_oracle_out_of_grid(
    name: str,
    stacks: list[float],
    payouts: list[float],
    depth: int,
    sb: float,
    bb: float,
    ante: float,
    button_idx: int,
    p_bvb: float,
    p_bbd: float,
) -> None:
    _fgs_recursive.cache_clear()
    oracle = _fgs_recursive(
        tuple(float(s) for s in stacks),
        tuple(float(p) for p in payouts),
        depth,
        button_idx % len(stacks),
        float(sb),
        float(bb),
        float(ante),
        float(p_bvb),
        float(p_bbd),
    )
    fast = calculate_fgs_equity(
        stacks,
        payouts,
        depth=depth,
        sb=sb,
        bb=bb,
        ante=ante,
        button_idx=button_idx,
        p_bvb_clash=p_bvb,
        p_bb_defend=p_bbd,
    )
    max_err = float(np.max(np.abs(np.array(oracle) - np.array(fast))))
    assert max_err <= 1e-11, f"{name}: max_err={max_err:.3e}"


@pytest.mark.unit
def test_fast_fgs_empty_and_zero_guards() -> None:
    assert calculate_fgs_equity([], [100.0], depth=1) == []
    assert calculate_fgs_equity([10.0, 10.0], [], depth=2) == [0.0, 0.0]
    assert calculate_fgs_equity([0.0, 0.0, 0.0], [60.0, 40.0], depth=2) == [0.0, 0.0, 0.0]


@pytest.mark.unit
@pytest.mark.parametrize(
    ("name", "stacks", "payouts", "depth", "sb", "bb", "ante", "button_idx", "p_bvb", "p_bbd"),
    [
        # Extreme stack ratios (cancellation / ZeroDivisionError / NaN-inf regressions)
        ("ext_4p_1e17_d0", [1.0, 1e-17, 1e-17, 1e-17], [50.0, 30.0, 15.0, 5.0], 0, 0.5, 1.0, 0.0, 0, 0.35, 0.25),
        ("ext_4p_1e17_d3", [1.0, 1e-17, 1e-17, 1e-17], [50.0, 30.0, 15.0, 5.0], 3, 1e-20, 1e-20, 0.0, 0, 0.35, 0.25),
        ("ext_4p_two_1e17_d0", [1.0, 1.0, 1e-17, 1e-17], [50.0, 30.0, 15.0, 5.0], 0, 0.5, 1.0, 0.0, 0, 0.35, 0.25),
        ("ext_3p_1e17_d3", [1.0, 1e-17, 1e-17], [65.0, 35.0, 0.0], 3, 1e-20, 1e-20, 0.0, 0, 0.35, 0.25),
        ("ext_3p_1e12_vs_1e4_d3", [1e12, 1e-4, 1e-4], [65.0, 35.0, 0.0], 3, 1e-6, 1e-6, 0.0, 0, 0.35, 0.25),
        ("ext_4p_1e12_d0", [1.0, 1e-12, 1e-12, 1e-12], [50.0, 30.0, 15.0, 5.0], 0, 0.5, 1.0, 0.0, 0, 0.35, 0.25),
        # Subnormal d1p overflow in fused alpha = d2p / d1p
        ("subnormal_d1p_4p_d3", [10.0, 10.0, 10.0, 10.0], [100.0, 1e-308, 50.0, 0.0], 3, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        # Exact _is_deep_3p / _is_deep_4p threshold boundaries
        ("deep_3p_eq", [8.5, 8.5, 8.5], [65.0, 35.0], 3, 0.5, 1.0, 0.0, 0, 0.35, 0.25),
        (
            "deep_3p_eps",
            [8.5 + 1e-15, 8.5 + 1e-15, 8.5 + 1e-15],
            [65.0, 35.0],
            3,
            0.5,
            1.0,
            0.0,
            0,
            0.35,
            0.25,
        ),
        ("deep_4p_3pay_eq", [6.1, 5.6, 8.5, 5.6], [50.0, 30.0, 20.0], 3, 0.5, 1.0, 0.2, 0, 0.35, 0.25),
        (
            "deep_4p_3pay_eps",
            [6.1 + 1e-15, 5.6 + 1e-15, 8.5 + 1e-15, 5.6 + 1e-15],
            [50.0, 30.0, 20.0],
            3,
            0.5,
            1.0,
            0.2,
            0,
            0.35,
            0.25,
        ),
        ("deep_4p_4pay_eq", [6.1, 5.6, 8.5, 5.6], [45.0, 30.0, 15.0, 10.0], 3, 0.5, 1.0, 0.2, 0, 0.35, 0.25),
        (
            "deep_4p_4pay_eps",
            [6.1 + 1e-15, 5.6 + 1e-15, 8.5 + 1e-15, 5.6 + 1e-15],
            [45.0, 30.0, 15.0, 10.0],
            3,
            0.5,
            1.0,
            0.2,
            0,
            0.35,
            0.25,
        ),
        # ante > 0 with sb == bb == 0.0
        ("ante_only_3p_deep", [10.0, 10.0, 10.0], [65.0, 35.0], 3, 0.0, 0.0, 0.5, 0, 0.35, 0.25),
        ("ante_only_3p_short", [0.4, 5.0, 5.0], [65.0, 35.0], 3, 0.0, 0.0, 0.5, 0, 0.35, 0.25),
        ("ante_only_4p_deep", [10.0, 10.0, 10.0, 10.0], [50.0, 30.0, 20.0], 3, 0.0, 0.0, 0.5, 1, 0.35, 0.25),
        ("ante_only_4p_short", [0.3, 0.6, 5.0, 5.0], [50.0, 30.0, 20.0], 3, 0.0, 0.0, 0.5, 1, 0.35, 0.25),
        # sb > 0 with bb == 0.0
        ("sb_only_2p_deep", [10.0, 10.0], [65.0, 35.0], 3, 0.5, 0.0, 0.0, 0, 0.35, 0.25),
        ("sb_only_2p_short", [0.4, 10.0], [65.0, 35.0], 3, 0.5, 0.0, 0.0, 0, 0.35, 0.25),
        ("sb_only_3p_deep", [10.0, 10.0, 10.0], [65.0, 35.0], 3, 0.5, 0.0, 0.0, 0, 0.35, 0.25),
        ("sb_only_3p_short", [0.4, 0.8, 10.0], [65.0, 35.0], 3, 0.5, 0.0, 0.0, 1, 0.35, 0.25),
        ("sb_only_4p_deep", [10.0, 10.0, 10.0, 10.0], [50.0, 30.0, 20.0], 3, 0.5, 0.0, 0.0, 2, 0.35, 0.25),
        ("sb_only_4p_short", [0.4, 0.8, 10.0, 10.0], [50.0, 30.0, 20.0], 3, 0.5, 0.0, 0.0, 2, 0.35, 0.25),
        # 4p button_idx pointing to a busted (0.0) seat
        ("btn_dead_3in4", [12.0, 0.0, 8.0, 6.0], [50.0, 30.0, 20.0], 3, 0.5, 1.0, 0.1, 1, 0.35, 0.25),
        ("btn_dead_2in4_btn0", [0.0, 12.0, 0.0, 8.0], [60.0, 40.0], 3, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        ("btn_dead_2in4_btn2", [0.0, 12.0, 0.0, 8.0], [60.0, 40.0], 3, 0.5, 1.0, 0.1, 2, 0.35, 0.25),
        # n >= 5, depth = 3 with multi-bustouts and pre-busted seats
        ("n5_d3_multibust", [20.0, 0.5, 0.4, 0.3, 15.0], [50.0, 30.0, 20.0], 3, 0.5, 1.0, 0.5, 0, 0.35, 0.25),
        ("n5_d3_prebusted", [20.0, 0.0, 10.0, 0.0, 5.0], [50.0, 30.0, 20.0], 3, 0.5, 1.0, 0.1, 1, 0.35, 0.25),
        # payouts trailing zeros, all zeros, len(payouts) > n
        ("pay_trailing_zeros", [12.0, 10.0, 8.0], [65.0, 35.0, 0.0, 0.0], 3, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        ("pay_all_zeros", [12.0, 10.0, 8.0], [0.0, 0.0, 0.0], 3, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        ("pay_gt_n_3p", [12.0, 10.0, 8.0], [50.0, 30.0, 15.0, 5.0], 3, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        ("pay_gt_n_4p", [12.0, 10.0, 8.0, 6.0], [40.0, 25.0, 15.0, 12.0, 8.0], 3, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
    ],
)
def test_fast_fgs_audit_regression_and_boundaries(
    name: str,
    stacks: list[float],
    payouts: list[float],
    depth: int,
    sb: float,
    bb: float,
    ante: float,
    button_idx: int,
    p_bvb: float,
    p_bbd: float,
) -> None:
    _fgs_recursive.cache_clear()
    oracle = _calculate_fgs_equity_reference(
        stacks,
        payouts,
        depth=depth,
        sb=sb,
        bb=bb,
        ante=ante,
        button_idx=button_idx,
        p_bvb_clash=p_bvb,
        p_bb_defend=p_bbd,
    )
    fast = calculate_fgs_equity(
        stacks,
        payouts,
        depth=depth,
        sb=sb,
        bb=bb,
        ante=ante,
        button_idx=button_idx,
        p_bvb_clash=p_bvb,
        p_bb_defend=p_bbd,
    )
    assert all(isinstance(x, float) and np.isfinite(x) for x in fast), f"{name}: non-finite output {fast}"
    max_err = float(np.max(np.abs(np.array(oracle) - np.array(fast))))
    assert max_err <= 1e-11, f"{name}: max_err={max_err:.3e} oracle={oracle} fast={fast}"


@pytest.mark.unit
def test_fast_fgs_container_types_return_types_and_immutability() -> None:
    stacks_list = [14.0, 9.0, 7.0]
    payouts_list = [50.0, 30.0, 20.0]
    stacks_snap = list(stacks_list)
    payouts_snap = list(payouts_list)

    res_list = calculate_fgs_equity(stacks_list, payouts_list, depth=3, sb=0.5, bb=1.0, ante=0.1)
    assert stacks_list == stacks_snap
    assert payouts_list == payouts_snap
    assert isinstance(res_list, list)
    assert all(type(x) is float for x in res_list)

    # np.ndarray inputs (including len >= 2 payouts, previously crashed on `not payouts`)
    stacks_arr = np.array([14.0, 9.0, 7.0], dtype=np.float64)
    payouts_arr = np.array([50.0, 30.0, 20.0], dtype=np.float64)
    res_arr = calculate_fgs_equity(
        cast("Sequence[float]", stacks_arr),
        cast("Sequence[float]", payouts_arr),
        depth=3,
        sb=0.5,
        bb=1.0,
        ante=0.1,
    )
    assert np.array_equal(stacks_arr, np.array(stacks_snap))
    assert np.array_equal(payouts_arr, np.array(payouts_snap))
    assert all(type(x) is float for x in res_arr)
    assert res_arr == res_list

    # tuple / int inputs
    res_tuple_int = calculate_fgs_equity((14, 9, 7), (50, 30, 20), depth=3, sb=0.5, bb=1.0, ante=0.1)
    assert all(type(x) is float for x in res_tuple_int)
    assert res_tuple_int == res_list
