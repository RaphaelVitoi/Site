"""Testes unitarios do otimizador simbolico E-Graph e integracao com pmev_operators."""

from __future__ import annotations

import math

import numpy as np
import pytest

from engine.pmev_egraph import (
    add,
    const,
    div,
    evaluate_expr,
    mix,
    mul,
    neg,
    optimize_pmev_expr,
    power,
    sub,
    var,
)
from engine.pmev_operators import build_f4_absorption_expr, optimize_operator_expression


def test_egraph_phase_ordering_factoring_and_equivalence() -> None:
    expr = add(mul(var("a"), var("b")), mul(var("a"), var("c")))
    res = optimize_pmev_expr(expr)

    assert res.optimized_cost < res.original_cost
    assert res.cost_reduction >= 4
    assert res.optimized_expr.op == "mul"

    rng = np.random.default_rng(7)
    for _ in range(10):
        env = {
            "a": float(rng.uniform(-10.0, 10.0)),
            "b": float(rng.uniform(-10.0, 10.0)),
            "c": float(rng.uniform(-10.0, 10.0)),
        }
        v_orig = evaluate_expr(expr, env)
        v_opt = evaluate_expr(res.optimized_expr, env)
        assert math.isclose(v_orig, v_opt, abs_tol=1e-12, rel_tol=1e-12)


def test_egraph_constant_folding_and_identities() -> None:
    zero_diff = sub(var("y"), var("y"))
    expr = add(mul(add(var("x"), const(0.0)), const(1.0)), zero_diff)
    res = optimize_pmev_expr(expr)
    assert res.optimized_expr == var("x")
    assert res.optimized_cost == 1

    sq = power(var("z"), const(2.0))
    sq_res = optimize_pmev_expr(sq)
    assert sq_res.optimized_cost < sq_res.original_cost
    assert math.isclose(
        evaluate_expr(sq, {"z": -3.5}),
        evaluate_expr(sq_res.optimized_expr, {"z": -3.5}),
        abs_tol=1e-12,
    )

    folded = div(mul(add(const(2.0), const(4.0)), const(3.0)), const(2.0))
    folded_res = optimize_pmev_expr(folded)
    assert folded_res.optimized_expr == const(9.0)


def test_egraph_f4_bellman_absorption_compression() -> None:
    f4_expr = build_f4_absorption_expr("p_ruin", "u_terminal", "v_continue")
    res = optimize_operator_expression(f4_expr)
    assert res.optimized_cost < res.original_cost
    assert res.optimized_expr.op == "mix"

    for p_r in (0.0, 0.25, 0.7, 1.0):
        env = {"p_ruin": p_r, "u_terminal": 12.5, "v_continue": 47.0}
        assert math.isclose(
            evaluate_expr(f4_expr, env),
            evaluate_expr(res.optimized_expr, env),
            abs_tol=1e-12,
        )

    assert optimize_pmev_expr(mix(const(0.0), var("u"), var("v"))).optimized_expr == var("v")
    assert optimize_pmev_expr(mix(const(1.0), var("u"), var("v"))).optimized_expr == var("u")
    assert optimize_pmev_expr(mix(var("p"), var("x"), var("x"))).optimized_expr == var("x")
    assert optimize_pmev_expr(neg(neg(var("k")))).optimized_expr == var("k")


def test_egraph_rejects_division_by_zero_and_non_finite() -> None:
    with pytest.raises(ValueError, match="finite"):
        const(float("nan"))
    with pytest.raises(ZeroDivisionError):
        evaluate_expr(div(var("a"), const(0.0)), {"a": 5.0})
