"""Property-based algebraic invariant tests for ICM, OperatorF1, and FGS (Hypothesis)."""

from __future__ import annotations

import math

from hypothesis import given, settings
from hypothesis import strategies as st
import numpy as np

from engine.icm_matrix import calculate_malmuth_harville_icm
from engine.pmev_fgs import calculate_fgs_equity
from engine.pmev_operators import OperatorF1Baseline


@st.composite
def _stacks_and_payouts(draw: st.DrawFn, min_n: int = 2, max_n: int = 6) -> tuple[list[float], list[float]]:
    n = draw(st.integers(min_value=min_n, max_value=max_n))
    stacks = draw(
        st.lists(
            st.floats(min_value=0.1, max_value=100.0, allow_nan=False, allow_infinity=False),
            min_size=n,
            max_size=n,
        )
    )
    n_paid = draw(st.integers(min_value=1, max_value=n))
    payouts = sorted(
        draw(
            st.lists(
                st.floats(min_value=1.0, max_value=200.0, allow_nan=False, allow_infinity=False),
                min_size=n_paid,
                max_size=n_paid,
            )
        ),
        reverse=True,
    )
    return stacks, payouts


@settings(max_examples=100, derandomize=True, deadline=None)
@given(data=_stacks_and_payouts(min_n=2, max_n=6))
def test_icm_conservation_nonnegativity_and_zero_stack(data: tuple[list[float], list[float]]) -> None:
    stacks, payouts = data
    eq = calculate_malmuth_harville_icm(stacks, payouts)
    assert len(eq) == len(stacks)
    assert all(math.isfinite(v) and v >= -1e-12 for v in eq)
    assert abs(sum(eq) - sum(payouts[: len(stacks)])) <= 1e-8

    # Zero-stack player occupies last position and receives only overflow prize share (0 when n_paid < n).
    if len(payouts) < len(stacks):
        zero_stacks = [0.0, *stacks[:-1]]
        zero_eq = calculate_malmuth_harville_icm(zero_stacks, payouts)
        assert abs(zero_eq[0]) <= 1e-12


@settings(max_examples=100, derandomize=True, deadline=None)
@given(data=_stacks_and_payouts(min_n=2, max_n=6))
def test_icm_stack_monotonicity(data: tuple[list[float], list[float]]) -> None:
    stacks, payouts = data
    eq = calculate_malmuth_harville_icm(stacks, payouts)
    for i in range(len(stacks)):
        for j in range(len(stacks)):
            if stacks[i] > stacks[j] + 1e-9:
                assert eq[i] >= eq[j] - 1e-9


@settings(max_examples=100, derandomize=True, deadline=None)
@given(data=_stacks_and_payouts(min_n=2, max_n=6), seed=st.integers(min_value=0, max_value=10_000))
def test_icm_seat_permutation_invariance(data: tuple[list[float], list[float]], seed: int) -> None:
    stacks, payouts = data
    rng = np.random.default_rng(seed)
    perm = [int(i) for i in rng.permutation(len(stacks))]
    eq_orig = calculate_malmuth_harville_icm(stacks, payouts)
    eq_perm = calculate_malmuth_harville_icm([stacks[i] for i in perm], payouts)
    for pos, orig_idx in enumerate(perm):
        assert abs(eq_perm[pos] - eq_orig[orig_idx]) <= 1e-8


@settings(max_examples=100, derandomize=True, deadline=None)
@given(data=_stacks_and_payouts(min_n=2, max_n=5))
def test_operator_f1_parity_and_wta_collapse(data: tuple[list[float], list[float]]) -> None:
    stacks, payouts = data
    op = OperatorF1Baseline(tuple(payouts))
    arr = np.asarray(stacks, dtype=np.float64)
    out = op.forward(arr)
    icm = calculate_malmuth_harville_icm(stacks, payouts)
    assert np.allclose(out, icm, atol=1e-8)

    wta_prize = payouts[0]
    wta_op = OperatorF1Baseline((wta_prize,))
    wta_out = wta_op.forward(arr)
    chipev = arr / np.sum(arr) * wta_prize
    assert np.allclose(wta_out, chipev, atol=1e-8)


@settings(max_examples=100, derandomize=True, deadline=None)
@given(
    data=_stacks_and_payouts(min_n=3, max_n=4),
    btn=st.integers(min_value=0, max_value=3),
)
def test_fgs_depth1_conservation_and_wta_collapse(data: tuple[list[float], list[float]], btn: int) -> None:
    stacks, payouts = data
    n = len(stacks)
    button_idx = btn % n
    fgs = calculate_fgs_equity(stacks, payouts, depth=1, sb=0.5, bb=1.0, ante=0.1, button_idx=button_idx)
    assert len(fgs) == n
    assert all(math.isfinite(v) and v >= -1e-12 for v in fgs)
    assert abs(sum(fgs) - sum(payouts[:n])) <= 1e-8

    wta_prize = payouts[0]
    fgs_wta = calculate_fgs_equity(stacks, [wta_prize], depth=1, sb=0.5, bb=1.0, ante=0.1, button_idx=button_idx)
    total_chips = sum(stacks)
    chipev = [s / total_chips * wta_prize for s in stacks]
    for a, b in zip(fgs_wta, chipev, strict=True):
        assert abs(a - b) <= 1e-8
