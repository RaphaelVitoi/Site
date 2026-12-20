"""Paridade dos backends opcionais do solver_portfolio (highspy/clarabel/cvc5).

Cada teste usa importorskip do pacote respectivo: sem o pacote, o teste e
pulado (nunca fabrica disponibilidade). Os problemas sao os mesmos dos
benchmarks de selecao: LP clairvoyance (n=40) e CVaR Rockafellar-Uryasev.
"""

from __future__ import annotations

import importlib.util
from typing import Any

import numpy as np
import pytest

from engine.solver_portfolio import (
    _resolve_lp_bounds,
    probe_solver_portfolio,
    solve_cvar_clarabel,
    solve_lp_highs,
    solve_lp_highspy,
    verify_akq_conditions_smt,
)


def _clairvoyance_lp(pot: float, bet: float, n: int = 40):
    xs = (np.arange(n) + 0.5) / n
    ys = (np.arange(n) + 0.5) / n
    c = np.concatenate([np.zeros(n), np.full(n * n, 1.0 / (n * n))])
    A = np.zeros((n * n, n + n * n))
    b = np.zeros(n * n)
    bounds: list[tuple[float | None, float | None]] = [(0.0, 1.0)] * n
    for i in range(n):
        for j in range(n):
            idx = i * n + j
            x, y = xs[i], ys[j]
            pay_chk = pot / 2 if x > y else -pot / 2
            pay_call = (pot / 2 + bet) if x > y else -(pot / 2 + bet)
            bounds.append((pay_chk, None))
            A[idx, n + idx] = -1.0
            A[idx, j] = pay_call - pot / 2
            b[idx] = -pot / 2
    return c, A, b, bounds


def test_lp_highspy_matches_scipy_on_clairvoyance_lp() -> None:
    pytest.importorskip("highspy")
    c, A, b, bounds = _clairvoyance_lp(100.0, 25.0)
    via_scipy = solve_lp_highs(c, a_ub=A, b_ub=b, bounds=bounds)
    via_highspy = solve_lp_highspy(c, a_ub=A, b_ub=b, bounds=bounds)
    assert via_scipy.success
    assert via_highspy.success
    assert via_scipy.objective_value is not None
    assert via_highspy.objective_value is not None
    assert via_highspy.objective_value == pytest.approx(via_scipy.objective_value, abs=1e-6)


def test_cvar_clarabel_matches_scipy_lp() -> None:
    pytest.importorskip("clarabel")
    from scipy.optimize import linprog

    rng = np.random.default_rng(7)
    rets = rng.normal(0.02, 0.35, 4000)
    alpha = 0.95
    m = len(rets)
    c_vec = np.concatenate([[1.0], np.full(m, 1.0 / (m * (1 - alpha)))])
    A_l = np.hstack([-np.ones((m, 1)), -np.eye(m)])
    ref = linprog(c_vec, A_ub=A_l, b_ub=rets, bounds=[(None, None)] + [(0, None)] * m, method="highs")
    assert ref.success
    got = solve_cvar_clarabel(rets, alpha)
    assert got["cvar"] == pytest.approx(float(ref.fun), abs=1e-4)


@pytest.mark.parametrize(("pot", "bet", "alpha", "c"), [(100.0, 25.0, 0.2, 0.6), (2.0, 1.0, 1 / 3, 1 / 3)])
def test_akq_smt_cvc5_matches_z3(pot: float, bet: float, alpha: float, c: float) -> None:
    pytest.importorskip("cvc5")
    pytest.importorskip("z3")
    via_cvc5 = verify_akq_conditions_smt(pot, bet, engine="cvc5")
    via_z3 = verify_akq_conditions_smt(pot, bet, engine="z3")
    assert via_cvc5["sat"] is True
    assert via_z3["sat"] is True
    assert via_cvc5["alpha"] == pytest.approx(alpha, abs=1e-9)
    assert via_cvc5["c"] == pytest.approx(c, abs=1e-9)
    assert via_z3["alpha"] == pytest.approx(alpha, abs=1e-9)
    assert via_z3["c"] == pytest.approx(c, abs=1e-9)


def test_lp_highspy_free_bounds_unbounded_matches_scipy_flag() -> None:
    pytest.importorskip("highspy")
    via_scipy = solve_lp_highs([1.0], bounds=(None, None))
    via_highspy = solve_lp_highspy([1.0], bounds=(None, None))
    assert via_scipy.success is False
    assert via_highspy.success is False


def test_cvar_clarabel_rejects_invalid_alpha() -> None:
    pytest.importorskip("clarabel")
    with pytest.raises(ValueError, match="alpha"):
        solve_cvar_clarabel([0.1, -0.2, 0.05], 1.0)


def test_probe_matches_importlib_reality() -> None:
    probe = probe_solver_portfolio()
    # Equivalencia com a realidade de imports (robusto entre plataformas/versoes:
    # ex. cvc5 sem wheel manylinux cp315 deve aparecer indisponivel, nao quebrar).
    modules = {
        "z3": "z3",
        "cvc5": "cvc5",
        "bitwuzla": "bitwuzla",
        "highspy": "highspy",
        "clarabel": "clarabel",
        "ortools": "ortools",
        "scipy-highs": "scipy.optimize",
    }
    for solver_id, module in modules.items():
        installed = importlib.util.find_spec(module) is not None
        assert probe[solver_id].available == installed, solver_id
        if installed:
            assert probe[solver_id].version


def test_resolve_lp_bounds_fail_closed_and_accepts_list_pairs() -> None:
    list_bounds: Any = [[0.0, 1.0], [None, 2.0]]
    lo, hi = _resolve_lp_bounds(list_bounds, n_var=2, k_inf=1e30)
    assert np.allclose(lo, [0.0, -1e30])
    assert np.allclose(hi, [1.0, 2.0])

    bad_entry: Any = [(0.0, 1.0, 2.0)]
    with pytest.raises(ValueError, match="invalid LP bound entry"):
        _resolve_lp_bounds(bad_entry, n_var=1, k_inf=1e30)

    with pytest.raises(ValueError, match="expected 2 LP bounds, got 1"):
        _resolve_lp_bounds([(0.0, 1.0)], n_var=2, k_inf=1e30)
