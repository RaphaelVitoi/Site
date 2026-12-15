"""Roteador de Portfolio de Solvers por Classe de Problema + Crosscheck HiGHS LP.

Sonda pacotes realmente instalados via ``importlib.util.find_spec`` (sem fabricar
disponibilidade de ``cvc5``, ``bitwuzla``, ``clarabel``, ``ortools`` ou ``highspy``)
e seleciona o resolvedor disponivel de maior +ROI para cada classe matematica.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
import importlib.metadata
import importlib.util
from math import isfinite
from typing import Literal

import numpy as np
from numpy.typing import NDArray
from scipy.optimize import linprog  # type: ignore[import-untyped]  # pyrefly: ignore[untyped-import]

ProblemClass = Literal[
    "smt_verification",
    "zero_sum_equilibrium",
    "lp_mip_optimization",
    "mfg_macro_tournament",
    "kkt_offline_calibration",
    "vector_columnar_analytics",
]

PORTFOLIO_ASSUMPTIONS: tuple[str, ...] = (
    "runtime-package-availability-probed-without-fabrication",
    "scipy-highs-exact-simplex-ipm-for-small-to-medium-lp",
)

PORTFOLIO_LIMITATIONS: tuple[str, ...] = (
    "optional-external-solvers-require-explicit-environment-installation",
    "zero-sum-lp-scales-quadratically-in-memory-compared-to-matrix-free-pdhg",
)


@dataclass(frozen=True, slots=True)
class SolverProbeEntry:
    """Metadados de disponibilidade real de um resolvedor no ambiente Python atual."""

    solver_id: str
    package: str
    problem_classes: tuple[ProblemClass, ...]
    available: bool
    version: str | None
    notes: str


@dataclass(frozen=True, slots=True)
class PortfolioSelection:
    """Decisao deterministica de roteamento para uma classe de problema."""

    problem_class: ProblemClass
    selected_solver: str
    version: str | None
    fallback_chain: tuple[str, ...]
    unavailable_candidates: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class HighsLpResult:
    """Resultado estruturado do resolvedor LP HiGHS via SciPy."""

    success: bool
    status: int
    message: str
    objective_value: float | None
    solution: tuple[float, ...]
    solver_id: str = "scipy-highs"


_SOLVER_CATALOG: tuple[tuple[str, str, str, tuple[ProblemClass, ...], str], ...] = (
    (
        "z3",
        "z3",
        "z3-solver",
        ("smt_verification",),
        "Solver SMT/SAT principal disponivel para verificacao simbolica.",
    ),
    (
        "cvc5",
        "cvc5",
        "cvc5",
        ("smt_verification",),
        "Complemento SMT opcional (quantificadores / NRA).",
    ),
    (
        "bitwuzla",
        "bitwuzla",
        "bitwuzla",
        ("smt_verification",),
        "Solver SMT opcional especializado em bitvectors e ponto flutuante.",
    ),
    (
        "matrix-free-pdhg",
        "engine.matrix_free_equilibrium",
        "internal",
        ("zero_sum_equilibrium",),
        "Solver Matrix-Free Last-Iterate OGDA/PDHG/CSR O(nnz).",
    ),
    (
        "scipy-highs",
        "scipy.optimize",
        "scipy",
        ("lp_mip_optimization", "zero_sum_equilibrium"),
        "Motor HiGHS embutido no SciPy para LP/MILP exato e crosscheck Nash.",
    ),
    (
        "highspy",
        "highspy",
        "highspy",
        ("lp_mip_optimization",),
        "Bindings nativos standalone HiGHS (opcional).",
    ),
    (
        "clarabel",
        "clarabel",
        "clarabel",
        ("lp_mip_optimization",),
        "Solver conico Rust opcional (QP/SOCP/SDP).",
    ),
    (
        "ortools",
        "ortools",
        "ortools",
        ("lp_mip_optimization",),
        "OR-Tools CP-SAT opcional para otimizacao combinatoria discreta.",
    ),
    (
        "pmev-mfg-1d",
        "engine.pmev_mfg_1d",
        "internal",
        ("mfg_macro_tournament",),
        "Solucionador acoplado HJB + Fokker-Planck 1D PMev v2.",
    ),
    (
        "pmev-kkt-implicit",
        "engine.pmev_kkt_implicit",
        "internal",
        ("kkt_offline_calibration",),
        "Calibrador offline via Teorema da Funcao Implicita KKT + L-BFGS-B.",
    ),
    (
        "lancedb",
        "lancedb",
        "lancedb",
        ("vector_columnar_analytics",),
        "Engine vetorial em disco baseada em Arrow/Lance.",
    ),
    (
        "duckdb",
        "duckdb",
        "duckdb",
        ("vector_columnar_analytics",),
        "Motor analitico OLAP in-process com zero-copy Arrow.",
    ),
    (
        "polars",
        "polars",
        "polars",
        ("vector_columnar_analytics",),
        "Pipeline colunar Arrow/Rust de alta vazao.",
    ),
    (
        "pyarrow",
        "pyarrow",
        "pyarrow",
        ("vector_columnar_analytics",),
        "Camada de memoria Arrow compartilhada.",
    ),
)

_PRIORITY_ORDER: dict[ProblemClass, tuple[str, ...]] = {
    "smt_verification": ("z3", "cvc5", "bitwuzla"),
    "zero_sum_equilibrium": ("matrix-free-pdhg", "scipy-highs"),
    "lp_mip_optimization": ("scipy-highs", "highspy", "clarabel", "ortools"),
    "mfg_macro_tournament": ("pmev-mfg-1d",),
    "kkt_offline_calibration": ("pmev-kkt-implicit",),
    "vector_columnar_analytics": ("lancedb", "duckdb", "polars", "pyarrow"),
}


def _safe_package_version(dist_name: str, module_path: str) -> tuple[bool, str | None]:
    spec = importlib.util.find_spec(module_path)
    if spec is None:
        return False, None
    if dist_name == "internal":
        return True, "0.2.0-internal"
    try:
        return True, importlib.metadata.version(dist_name)
    except importlib.metadata.PackageNotFoundError:
        return True, "installed"


def probe_solver_portfolio() -> dict[str, SolverProbeEntry]:
    """Sonda disponibilidade e versao real de todos os solvers no runtime atual."""
    entries: dict[str, SolverProbeEntry] = {}
    for solver_id, import_name, dist_name, classes, notes in _SOLVER_CATALOG:
        avail, ver = _safe_package_version(dist_name, import_name)
        entries[solver_id] = SolverProbeEntry(
            solver_id=solver_id,
            package=dist_name,
            problem_classes=classes,
            available=avail,
            version=ver,
            notes=notes,
        )
    return entries


def select_solver_for_problem(problem_class: ProblemClass) -> PortfolioSelection:
    """Seleciona deterministicamente o melhor resolvedor disponivel para a classe."""
    if problem_class not in _PRIORITY_ORDER:
        raise ValueError(f"Unsupported problem_class: {problem_class!r}")

    probe = probe_solver_portfolio()
    ordered = _PRIORITY_ORDER[problem_class]
    available_ids = [sid for sid in ordered if probe[sid].available]
    unavailable_ids = [sid for sid in ordered if not probe[sid].available]

    if not available_ids:
        raise RuntimeError(f"No solver available for problem class {problem_class!r}")

    chosen = available_ids[0]
    return PortfolioSelection(
        problem_class=problem_class,
        selected_solver=chosen,
        version=probe[chosen].version,
        fallback_chain=tuple(available_ids[1:]),
        unavailable_candidates=tuple(unavailable_ids),
    )


def solve_lp_highs(
    c: Sequence[float] | NDArray[np.float64],
    *,
    a_ub: Sequence[Sequence[float]] | NDArray[np.float64] | None = None,
    b_ub: Sequence[float] | NDArray[np.float64] | None = None,
    a_eq: Sequence[Sequence[float]] | NDArray[np.float64] | None = None,
    b_eq: Sequence[float] | NDArray[np.float64] | None = None,
    bounds: tuple[float | None, float | None] | Sequence[tuple[float | None, float | None]] = (0.0, None),
) -> HighsLpResult:
    """Resolve Programacao Linear ``min c^T x`` via motor HiGHS embutido no SciPy."""
    c_arr = np.asarray(c, dtype=np.float64)
    if c_arr.ndim != 1 or c_arr.shape[0] < 1 or not bool(np.all(np.isfinite(c_arr))):
        raise ValueError("c must be a non-empty finite 1D objective vector")

    aub_arr = None if a_ub is None else np.asarray(a_ub, dtype=np.float64)
    bub_arr = None if b_ub is None else np.asarray(b_ub, dtype=np.float64)
    aeq_arr = None if a_eq is None else np.asarray(a_eq, dtype=np.float64)
    beq_arr = None if b_eq is None else np.asarray(b_eq, dtype=np.float64)

    for arr_name, arr in (
        ("a_ub", aub_arr),
        ("b_ub", bub_arr),
        ("a_eq", aeq_arr),
        ("b_eq", beq_arr),
    ):
        if arr is not None and not bool(np.all(np.isfinite(arr))):
            raise ValueError(f"{arr_name} must contain only finite numbers")

    res = linprog(
        c_arr,
        A_ub=aub_arr,
        b_ub=bub_arr,
        A_eq=aeq_arr,
        b_eq=beq_arr,
        bounds=bounds,
        method="highs",
    )
    sol = tuple(float(v) for v in res.x) if res.x is not None else ()
    obj = float(res.fun) if res.fun is not None and isfinite(float(res.fun)) else None
    return HighsLpResult(
        success=bool(res.success),
        status=int(res.status),
        message=str(res.message),
        objective_value=obj,
        solution=sol,
    )


def solve_zero_sum_game_lp_highs(payoff_matrix: Sequence[Sequence[float]]) -> dict[str, object]:
    """Resolve equilibrio minimax exato de matriz soma-zero via HiGHS LP (crosscheck)."""
    mat = np.asarray(payoff_matrix, dtype=np.float64)
    if mat.ndim != 2 or mat.shape[0] < 1 or mat.shape[1] < 1 or not bool(np.all(np.isfinite(mat))):
        raise ValueError("payoff_matrix must be a non-empty finite 2D matrix")

    m, n = mat.shape
    # Variaveis: [x_0..x_{m-1}, v] -> min -v s.t. -A^T x + v <= 0, sum(x) = 1, x >= 0
    c_hero = np.zeros(m + 1, dtype=np.float64)
    c_hero[-1] = -1.0

    a_ub_hero = np.hstack([-mat.T, np.ones((n, 1), dtype=np.float64)])
    b_ub_hero = np.zeros(n, dtype=np.float64)

    a_eq_hero = np.ones((1, m + 1), dtype=np.float64)
    a_eq_hero[0, -1] = 0.0
    b_eq_hero = np.array([1.0], dtype=np.float64)

    bounds_hero: Sequence[tuple[float | None, float | None]] = [(0.0, None)] * m + [(None, None)]
    hero_res = solve_lp_highs(
        c_hero,
        a_ub=a_ub_hero,
        b_ub=b_ub_hero,
        a_eq=a_eq_hero,
        b_eq=b_eq_hero,
        bounds=bounds_hero,
    )
    if not hero_res.success or hero_res.objective_value is None:
        raise RuntimeError(f"HiGHS LP failed on Hero maximin game: {hero_res.message}")

    # Dual LP for Villain: min w s.t. A y - w <= 0, sum(y) = 1, y >= 0
    c_vill = np.zeros(n + 1, dtype=np.float64)
    c_vill[-1] = 1.0
    a_ub_vill = np.hstack([mat, -np.ones((m, 1), dtype=np.float64)])
    b_ub_vill = np.zeros(m, dtype=np.float64)
    a_eq_vill = np.ones((1, n + 1), dtype=np.float64)
    a_eq_vill[0, -1] = 0.0
    b_eq_vill = np.array([1.0], dtype=np.float64)
    bounds_vill: Sequence[tuple[float | None, float | None]] = [(0.0, None)] * n + [(None, None)]
    vill_res = solve_lp_highs(
        c_vill,
        a_ub=a_ub_vill,
        b_ub=b_ub_vill,
        a_eq=a_eq_vill,
        b_eq=b_eq_vill,
        bounds=bounds_vill,
    )
    if not vill_res.success or vill_res.objective_value is None:
        raise RuntimeError(f"HiGHS LP failed on Villain minimax game: {vill_res.message}")

    return {
        "solver_id": "scipy-highs",
        "game_value": float(-hero_res.objective_value),
        "villain_minimax_value": float(vill_res.objective_value),
        "hero_strategy": list(hero_res.solution[:m]),
        "villain_strategy": list(vill_res.solution[:n]),
        "assumptions": list(PORTFOLIO_ASSUMPTIONS),
        "limitations": list(PORTFOLIO_LIMITATIONS),
    }


def solve_lp_highspy(
    c: Sequence[float] | NDArray[np.float64],
    *,
    a_ub: Sequence[Sequence[float]] | NDArray[np.float64] | None = None,
    b_ub: Sequence[float] | NDArray[np.float64] | None = None,
    a_eq: Sequence[Sequence[float]] | NDArray[np.float64] | None = None,
    b_eq: Sequence[float] | NDArray[np.float64] | None = None,
    bounds: tuple[float | None, float | None] | Sequence[tuple[float | None, float | None]] = (0.0, None),
) -> HighsLpResult:
    """Resolve ``min c^T x`` via bindings nativos HiGHS (highspy), paridade com SciPy.

    Backend opcional do portfolio (extra ``pmev``): import lazy — sem o pacote,
    levanta RuntimeError orientando a instalacao, nunca fabrica disponibilidade.
    """
    try:
        import highspy  # noqa: PLC0415  # pylint: disable=import-outside-toplevel
    except ImportError as exc:
        raise RuntimeError("highspy nao instalado; instale via extra pmev (uv sync --extra pmev)") from exc

    c_arr = np.asarray(c, dtype=np.float64)
    if c_arr.ndim != 1 or c_arr.shape[0] < 1 or not bool(np.all(np.isfinite(c_arr))):
        raise ValueError("c must be a non-empty finite 1D objective vector")
    blocks: list[np.ndarray] = []
    row_lo: list[np.ndarray] = []
    row_hi: list[np.ndarray] = []
    if a_ub is not None and b_ub is not None:
        aub = np.asarray(a_ub, dtype=np.float64)
        bub = np.asarray(b_ub, dtype=np.float64)
        if not bool(np.all(np.isfinite(aub))) or not bool(np.all(np.isfinite(bub))):
            raise ValueError("a_ub/b_ub must contain only finite numbers")
        blocks.append(aub)
        row_lo.append(np.full(bub.shape[0], -highspy.kHighsInf))
        row_hi.append(bub)
    if a_eq is not None and b_eq is not None:
        aeq = np.asarray(a_eq, dtype=np.float64)
        beq = np.asarray(b_eq, dtype=np.float64)
        if not bool(np.all(np.isfinite(aeq))) or not bool(np.all(np.isfinite(beq))):
            raise ValueError("a_eq/b_eq must contain only finite numbers")
        blocks.append(aeq)
        row_lo.append(beq.copy())
        row_hi.append(beq.copy())

    n_var = c_arr.shape[0]
    if isinstance(bounds, tuple) and len(bounds) == 2 and not isinstance(bounds[0], (list, tuple)):
        col_lo = np.full(n_var, -highspy.kHighsInf if bounds[0] is None else float(bounds[0]))
        col_hi = np.full(n_var, highspy.kHighsInf if bounds[1] is None else float(bounds[1]))
    else:
        seq = list(bounds)  # type: ignore[arg-type]
        col_lo = np.array([-highspy.kHighsInf if lo is None else float(lo) for lo, _ in seq], dtype=np.float64)
        col_hi = np.array([highspy.kHighsInf if hi is None else float(hi) for _, hi in seq], dtype=np.float64)

    from scipy.sparse import csc_matrix  # noqa: PLC0415

    lp = highspy.HighsLp()
    lp.num_col_ = int(n_var)
    lp.col_cost_ = c_arr.tolist()
    lp.col_lower_ = col_lo
    lp.col_upper_ = col_hi
    if blocks:
        asp = csc_matrix(np.vstack(blocks))
        lp.num_row_ = int(asp.shape[0])
        lp.row_lower_ = np.concatenate(row_lo)
        lp.row_upper_ = np.concatenate(row_hi)
        lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
        lp.a_matrix_.start_ = asp.indptr.astype(np.int32)
        lp.a_matrix_.index_ = asp.indices.astype(np.int32)
        lp.a_matrix_.value_ = asp.data.astype(np.float64)
    else:
        lp.num_row_ = 0
    lp.sense_ = highspy.ObjSense.kMinimize

    h = highspy.Highs()
    h.setOptionValue("output_flag", False)
    h.passModel(lp)
    h.run()
    optimal = h.getModelStatus() == highspy.HighsModelStatus.kOptimal
    _sol = h.getSolution()
    _vals = getattr(_sol, "col_value", None)
    if _vals is None:
        _vals = getattr(_sol, "colvalue", [])
    sol = tuple(float(v) for v in _vals) if optimal else ()
    obj = float(h.getObjectiveValue()) if optimal and isfinite(float(h.getObjectiveValue())) else None
    return HighsLpResult(
        success=bool(optimal),
        status=0 if optimal else 1,
        message=str(h.getModelStatus()),
        objective_value=obj,
        solution=sol,
        solver_id="highspy",
    )


def solve_cvar_clarabel(returns: Sequence[float], alpha: float = 0.95) -> dict[str, object]:
    """CVaR (Rockafellar-Uryasev) via Clarabel conico; paridade com o LP do SciPy no benchmark.

    Consumidor coerente: prototipo do operador de risco CVaR do portfolio
    (classe lp_mip_optimization). Levanta RuntimeError sem o pacote clarabel.
    """
    try:
        import clarabel  # noqa: PLC0415  # pylint: disable=import-outside-toplevel
    except ImportError as exc:
        raise RuntimeError("clarabel nao instalado; instale via extra pmev (uv sync --extra pmev)") from exc
    from scipy.sparse import csc_matrix  # noqa: PLC0415
    from scipy.sparse import eye as sp_eye  # noqa: PLC0415
    from scipy.sparse import hstack as sp_hstack  # noqa: PLC0415
    from scipy.sparse import vstack as sp_vstack  # noqa: PLC0415

    r = np.asarray(returns, dtype=np.float64)
    if r.ndim != 1 or r.shape[0] < 1 or not bool(np.all(np.isfinite(r))):
        raise ValueError("returns must be a non-empty finite 1D vector")
    if not (0.0 < float(alpha) < 1.0):
        raise ValueError("alpha must be in (0, 1)")
    m = r.shape[0]
    c_vec = np.concatenate([[1.0], np.full(m, 1.0 / (m * (1.0 - float(alpha))))])
    a_cl = sp_vstack(
        [
            sp_hstack([-np.ones((m, 1)), -sp_eye(m, format="csc")]),
            sp_hstack([np.zeros((m, 1)), -sp_eye(m, format="csc")]),
        ]
    ).tocsc()
    b_cl = np.concatenate([r, np.zeros(m)])
    cones = [clarabel.NonnegativeConeT(m), clarabel.NonnegativeConeT(m)]
    settings = clarabel.DefaultSettings()
    settings.verbose = False
    p_zero = csc_matrix((m + 1, m + 1))
    solver = clarabel.DefaultSolver(p_zero, c_vec, a_cl, b_cl, cones, settings)
    sol = solver.solve()
    x = np.asarray(sol.x, dtype=np.float64)
    obj = float(c_vec @ x)
    return {
        "solver_id": "clarabel",
        "status": str(sol.status),
        "cvar": obj,
        "var_threshold": float(x[0]),
        "alpha": float(alpha),
        "n_samples": int(m),
        "assumptions": list(PORTFOLIO_ASSUMPTIONS),
        "limitations": list(PORTFOLIO_LIMITATIONS),
    }


def verify_akq_conditions_smt(pot: float, bet: float, *, engine: str = "cvc5") -> dict[str, object]:
    """Verifica as condicoes de indiferenca do AKQ via SMT-LRA (z3 ou cvc5).

    Consumidor: cross-check simbolico das derivacoes canonicas de
    ChenAKQGameSolver (alpha e c satisfazem as duas indiferencas no regime P>B).
    """
    from fractions import Fraction  # noqa: PLC0415

    p_f, b_f = float(pot), float(bet)
    if not (isfinite(p_f) and isfinite(b_f)) or p_f <= 0 or b_f <= 0:
        raise ValueError("pot e bet devem ser positivos e finitos")

    def frac_to_float(v: object) -> float:
        s = str(v)
        return float(Fraction(s)) if "/" in s else float(s)

    if engine == "cvc5":
        try:
            from cvc5.pythonic import Real, Solver, sat  # noqa: PLC0415
        except ImportError as exc:
            raise RuntimeError("cvc5 nao instalado; instale via extra control-plane") from exc
        a = Real("alpha")
        c_ = Real("c")
        s = Solver()
        s.add(a >= 0, a <= 1, c_ >= 0, c_ <= 1)
        s.add(a * (p_f + b_f) == b_f)
        s.add(c_ * (p_f + b_f) == p_f - b_f)
        r = s.check()
        if r != sat:
            return {"engine": "cvc5", "sat": False, "alpha": None, "c": None}
        model = s.model()
        return {"engine": "cvc5", "sat": True, "alpha": frac_to_float(model[a]), "c": frac_to_float(model[c_])}
    if engine == "z3":
        try:
            import z3  # noqa: PLC0415
        except ImportError as exc:
            raise RuntimeError("z3 nao instalado; instale via extra control-plane") from exc
        a = z3.Real("alpha")
        c_ = z3.Real("c")
        s = z3.Solver()
        s.add(a >= 0, a <= 1, c_ >= 0, c_ <= 1)
        s.add(a * (p_f + b_f) == b_f)
        s.add(c_ * (p_f + b_f) == p_f - b_f)
        r = s.check()
        if r != z3.sat:
            return {"engine": "z3", "sat": False, "alpha": None, "c": None}
        model = s.model()
        return {
            "engine": "z3",
            "sat": True,
            "alpha": float(model[a].as_fraction()),
            "c": float(model[c_].as_fraction()),
        }
    raise ValueError(f"engine desconhecida: {engine!r} (use 'cvc5' ou 'z3')")
