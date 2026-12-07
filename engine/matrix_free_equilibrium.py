"""Matrix-Free Last-Iterate Equilibrium Solvers (OGDA & Chambolle-Pock PDHG) + PBS bridge.

Formulates two-player zero-sum saddle points:
    max_{x in Delta_m} min_{y in Delta_n} x^T A y
with exact O(m + n) memory footprint (no historical average-strategy tables)
and exact parity against `wasm-equity/equilibrium.rs` and `matrixFreeEquilibrium.ts`.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
import math
from typing import Literal, Protocol

from engine.game_theory_solvers import PublicBeliefState

ZERO_TOL = 1e-14
SPECTRAL_ITERS = 25


@dataclass(frozen=True, slots=True)
class EquilibriumResult:
    """Resultado deterministico do resolvedor Matrix-Free Last-Iterate."""

    algorithm: Literal["ogda", "pdhg"]
    game_value: float
    duality_gap: float
    converged: bool
    iterations_run: int
    spectral_norm: float
    hero_strategy: tuple[float, ...]
    villain_strategy: tuple[float, ...]


@dataclass(frozen=True, slots=True)
class CsrPayoffMatrix:
    """Matriz esparsa Compressed Sparse Row (CSR) para iteracao O(nnz)."""

    rows: int
    cols: int
    row_ptr: tuple[int, ...]
    col_idx: tuple[int, ...]
    values: tuple[float, ...]

    def __post_init__(self) -> None:
        if self.rows <= 0 or self.cols <= 0:
            raise ValueError("rows and cols must be positive")
        if len(self.row_ptr) != self.rows + 1:
            raise ValueError("row_ptr length must equal rows + 1")
        if len(self.col_idx) != len(self.values):
            raise ValueError("col_idx and values lengths must match")
        if self.row_ptr[0] != 0:
            raise ValueError("row_ptr[0] must be 0")
        for i in range(self.rows):
            if self.row_ptr[i + 1] < self.row_ptr[i]:
                raise ValueError("row_ptr must be non-decreasing")
        if self.row_ptr[self.rows] != len(self.values):
            raise ValueError("row_ptr[rows] must equal values length")
        for c in self.col_idx:
            if c < 0 or c >= self.cols:
                raise ValueError("col_idx out of bounds")
        if any(not math.isfinite(v) for v in self.values):
            raise ValueError("values must contain only finite numbers")

    def matvec(self, y: Sequence[float]) -> list[float]:
        out = [0.0] * self.rows
        for i in range(self.rows):
            acc = 0.0
            for k in range(self.row_ptr[i], self.row_ptr[i + 1]):
                acc += self.values[k] * y[self.col_idx[k]]
            out[i] = acc
        return out

    def rmatvec(self, x: Sequence[float]) -> list[float]:
        out = [0.0] * self.cols
        for i in range(self.rows):
            xi = x[i]
            if math.isclose(xi, 0.0, abs_tol=0.0):
                continue
            for k in range(self.row_ptr[i], self.row_ptr[i + 1]):
                out[self.col_idx[k]] += xi * self.values[k]
        return out

    def frobenius_norm(self) -> float:
        return math.sqrt(sum(v * v for v in self.values))


class _PayoffOperator(Protocol):
    @property
    def rows(self) -> int: ...
    @property
    def cols(self) -> int: ...

    def matvec(self, y: Sequence[float]) -> list[float]: ...
    def rmatvec(self, x: Sequence[float]) -> list[float]: ...
    def frobenius_norm(self) -> float: ...


@dataclass(frozen=True, slots=True)
class _DensePayoffMatrix:
    rows: int
    cols: int
    data: tuple[float, ...]

    def matvec(self, y: Sequence[float]) -> list[float]:
        out = [0.0] * self.rows
        cols = self.cols
        data = self.data
        for i in range(self.rows):
            base = i * cols
            out[i] = sum(data[base + j] * y[j] for j in range(cols))
        return out

    def rmatvec(self, x: Sequence[float]) -> list[float]:
        out = [0.0] * self.cols
        cols = self.cols
        data = self.data
        for i, xi in enumerate(x):
            if math.isclose(xi, 0.0, abs_tol=0.0):
                continue
            base = i * cols
            for j in range(cols):
                out[j] += xi * data[base + j]
        return out

    def frobenius_norm(self) -> float:
        return math.sqrt(sum(v * v for v in self.data))


def project_simplex(values: Sequence[float]) -> list[float]:
    """Exact Euclidean projection onto the probability simplex (Duchi et al., 2008)."""
    n = len(values)
    if n == 0:
        return []
    if n == 1:
        return [1.0]

    sorted_vals = sorted(values, reverse=True)
    cumsum = 0.0
    theta = 0.0
    for idx, val in enumerate(sorted_vals):
        cumsum += val
        candidate = (cumsum - 1.0) / (idx + 1)
        if val - candidate > 0.0:
            theta = candidate

    projected = [max(0.0, v - theta) for v in values]
    total = sum(projected)
    if total > 0.0:
        inv = 1.0 / total
        return [v * inv for v in projected]
    return [1.0 / n] * n


def _l2_norm(v: Sequence[float]) -> float:
    return math.sqrt(sum(x * x for x in v))


def _power_iterate_seed(op: _PayoffOperator, v: list[float]) -> float:
    nv0 = _l2_norm(v)
    if nv0 <= ZERO_TOL:
        return 0.0
    v = [x / nv0 for x in v]

    u = op.matvec(v)
    sigma = _l2_norm(u)
    if sigma <= ZERO_TOL:
        return 0.0

    for _ in range(SPECTRAL_ITERS):
        u = op.matvec(v)
        nu = _l2_norm(u)
        if nu <= ZERO_TOL:
            break
        sigma = nu
        inv_u = 1.0 / nu
        u = [val * inv_u for val in u]
        w = op.rmatvec(u)
        nw = _l2_norm(w)
        if nw <= ZERO_TOL:
            break
        inv_w = 1.0 / nw
        v = [val * inv_w for val in w]
    return sigma


def _estimate_spectral_norm(op: _PayoffOperator) -> float:
    frob = op.frobenius_norm()
    if frob <= ZERO_TOL:
        return 0.0
    n = op.cols
    v1 = [1.0 + 0.31 * (j + 1) for j in range(n)]
    s1 = _power_iterate_seed(op, v1)
    s2 = 0.0
    if n >= 2:
        v2 = [(1.0 if j % 2 == 0 else -1.0) * (1.0 + 0.17 * (j + 1)) for j in range(n)]
        s2 = _power_iterate_seed(op, v2)
    sigma = max(s1, s2)
    if sigma <= ZERO_TOL:
        return frob
    return min(sigma * 1.02, frob)


def _evaluate_saddle_point_from_products(
    x: Sequence[float], ay: Sequence[float], atx: Sequence[float]
) -> tuple[float, float]:
    value = sum(xi * ayi for xi, ayi in zip(x, ay, strict=True))
    gap = max(0.0, max(ay) - min(atx))
    return value, gap


def _evaluate_saddle_point(op: _PayoffOperator, x: Sequence[float], y: Sequence[float]) -> tuple[float, float]:
    ay = op.matvec(y)
    atx = op.rmatvec(x)
    return _evaluate_saddle_point_from_products(x, ay, atx)


def _validate_dense(payoffs: Sequence[float], rows: int, cols: int) -> _DensePayoffMatrix:
    if rows <= 0 or cols <= 0:
        raise ValueError("rows and cols must be positive")
    if len(payoffs) != rows * cols:
        raise ValueError("payoffs length must equal rows * cols")
    if any(not math.isfinite(v) for v in payoffs):
        raise ValueError("payoffs must contain only finite numbers")
    return _DensePayoffMatrix(rows=rows, cols=cols, data=tuple(float(v) for v in payoffs))


def _validate_common(max_iters: int, tol: float) -> None:
    if max_iters <= 0:
        raise ValueError("max_iters must be positive")
    if not math.isfinite(tol) or tol <= 0.0:
        raise ValueError("tol must be finite and positive")


def _run_ogda_op(op: _PayoffOperator, max_iters: int, tol: float, step_scale: float) -> EquilibriumResult:
    _validate_common(max_iters, tol)
    if not math.isfinite(step_scale) or step_scale <= 0.0 or step_scale > 0.49:
        raise ValueError("step_scale must be finite and in (0, 0.49]")

    m, n = op.rows, op.cols
    x = [1.0 / m] * m
    y = [1.0 / n] * n
    spectral_norm = _estimate_spectral_norm(op)
    if spectral_norm <= ZERO_TOL:
        return EquilibriumResult(
            algorithm="ogda",
            game_value=0.0,
            duality_gap=0.0,
            converged=True,
            iterations_run=0,
            spectral_norm=0.0,
            hero_strategy=tuple(x),
            villain_strategy=tuple(y),
        )

    eta = step_scale / spectral_norm
    gx = op.matvec(y)
    gy = op.rmatvec(x)
    prev_gx = list(gx)
    prev_gy = list(gy)

    iterations_run = max_iters
    final_value = 0.0
    final_gap = 0.0

    for it in range(1, max_iters + 1):
        x_next = project_simplex([x[i] + eta * (2.0 * gx[i] - prev_gx[i]) for i in range(m)])
        y_next = project_simplex([y[j] - eta * (2.0 * gy[j] - prev_gy[j]) for j in range(n)])
        prev_gx, gx = gx, op.matvec(y_next)
        prev_gy, gy = gy, op.rmatvec(x_next)
        x, y = x_next, y_next

        if it % 10 == 0 or it == max_iters:
            final_value, final_gap = _evaluate_saddle_point_from_products(x, gx, gy)
            if final_gap <= tol:
                iterations_run = it
                break

    return EquilibriumResult(
        algorithm="ogda",
        game_value=final_value,
        duality_gap=final_gap,
        converged=final_gap <= tol,
        iterations_run=iterations_run,
        spectral_norm=spectral_norm,
        hero_strategy=tuple(x),
        villain_strategy=tuple(y),
    )


def _run_pdhg_op(op: _PayoffOperator, max_iters: int, tol: float, theta: float) -> EquilibriumResult:
    _validate_common(max_iters, tol)
    if not math.isfinite(theta) or theta < 0.0 or theta > 1.0:
        raise ValueError("theta must be finite and in [0, 1]")

    m, n = op.rows, op.cols
    x = [1.0 / m] * m
    y = [1.0 / n] * n
    spectral_norm = _estimate_spectral_norm(op)
    if spectral_norm <= ZERO_TOL:
        return EquilibriumResult(
            algorithm="pdhg",
            game_value=0.0,
            duality_gap=0.0,
            converged=True,
            iterations_run=0,
            spectral_norm=0.0,
            hero_strategy=tuple(x),
            villain_strategy=tuple(y),
        )

    step = 0.9 / spectral_norm
    iterations_run = max_iters
    final_value = 0.0
    final_gap = 0.0

    for it in range(1, max_iters + 1):
        ay = op.matvec(y)
        x_next = project_simplex([x[i] + step * ay[i] for i in range(m)])
        x_bar = [x_next[i] + theta * (x_next[i] - x[i]) for i in range(m)]
        x = x_next

        atx_bar = op.rmatvec(x_bar)
        y = project_simplex([y[j] - step * atx_bar[j] for j in range(n)])

        if it % 10 == 0 or it == max_iters:
            final_value, final_gap = _evaluate_saddle_point(op, x, y)
            if final_gap <= tol:
                iterations_run = it
                break

    return EquilibriumResult(
        algorithm="pdhg",
        game_value=final_value,
        duality_gap=final_gap,
        converged=final_gap <= tol,
        iterations_run=iterations_run,
        spectral_norm=spectral_norm,
        hero_strategy=tuple(x),
        villain_strategy=tuple(y),
    )


def solve_matrix_game_ogda(
    payoffs: Sequence[float],
    rows: int,
    cols: int,
    *,
    max_iters: int = 2000,
    tol: float = 1e-6,
    step_scale: float = 0.45,
) -> EquilibriumResult:
    """Resolve jogo soma-zero matricial por Last-Iterate OGDA."""
    op = _validate_dense(payoffs, rows, cols)
    return _run_ogda_op(op, max_iters, tol, step_scale)


def solve_matrix_game_pdhg(
    payoffs: Sequence[float],
    rows: int,
    cols: int,
    *,
    max_iters: int = 2000,
    tol: float = 1e-6,
    theta: float = 1.0,
) -> EquilibriumResult:
    """Resolve jogo soma-zero matricial por Chambolle-Pock PDHG Last-Iterate."""
    op = _validate_dense(payoffs, rows, cols)
    return _run_pdhg_op(op, max_iters, tol, theta)


def solve_sparse_game_pdhg(
    matrix: CsrPayoffMatrix,
    *,
    max_iters: int = 2000,
    tol: float = 1e-6,
    theta: float = 1.0,
) -> EquilibriumResult:
    """Resolve jogo soma-zero esparso em formato CSR por Chambolle-Pock PDHG O(nnz)."""
    return _run_pdhg_op(matrix, max_iters, tol, theta)


def solve_pbs_subgame(
    pbs: PublicBeliefState,
    hero_actions: Sequence[str],
    villain_actions: Sequence[str],
    payoff_matrix: Sequence[float],
    *,
    algorithm: Literal["ogda", "pdhg"] = "pdhg",
    max_iters: int = 2000,
    tol: float = 1e-6,
) -> dict[str, object]:
    """Ponte entre um PublicBeliefState e equilibrio last-iterate para subgames rasos."""
    if pbs.is_terminal:
        raise ValueError("Cannot solve depth-limited subgame on a terminal PBS")
    if not hero_actions or not villain_actions:
        raise ValueError("hero_actions and villain_actions must be non-empty")
    if len(set(hero_actions)) != len(hero_actions):
        raise ValueError("hero_actions must contain unique labels")
    if len(set(villain_actions)) != len(villain_actions):
        raise ValueError("villain_actions must contain unique labels")

    rows = len(hero_actions)
    cols = len(villain_actions)
    sol = (
        solve_matrix_game_ogda(payoff_matrix, rows, cols, max_iters=max_iters, tol=tol)
        if algorithm == "ogda"
        else solve_matrix_game_pdhg(payoff_matrix, rows, cols, max_iters=max_iters, tol=tol)
    )
    return {
        "engine_id": "rebel-pbs-adapter",
        "solver_engine_id": "matrix-free-equilibrium-solver",
        "algorithm": sol.algorithm,
        "board": list(pbs.board),
        "pot": pbs.pot,
        "hero_range_entropy": pbs.hero_range_entropy,
        "villain_range_entropy": pbs.villain_range_entropy,
        "game_value": sol.game_value,
        "duality_gap": sol.duality_gap,
        "converged": sol.converged,
        "iterations_run": sol.iterations_run,
        "hero_policy": dict(zip(hero_actions, sol.hero_strategy, strict=True)),
        "villain_policy": dict(zip(villain_actions, sol.villain_strategy, strict=True)),
    }
