"""Arbitro deterministico em duas portas para o task pack ``pmev_fgs_speed``.

Contrato upstream ``dream_rsi.exploration.evaluate``:
    ``evaluate(program_path: str) -> dict[str, object]``

Porta 1 (semaforo duro de correcao + anti-reward-hacking):
    - Carregamento dinamico e validacao de assinatura;
    - ``depth == 0`` -> Malmuth-Harville ICM (``< 1e-9``);
    - Conservacao exata do prize pool (``< 1e-9``);
    - Colapso exato em winner-take-all (``<= 1e-6``) em ``depth in {1, 2, 3}``;
    - Assimetria posicional non-WTA (``FGS[BB] < ICM[BB]`` e ``FGS[BTN] > ICM[BTN]``);
    - Paridade numerica estrita (``<= 1e-8``) em grade canonica 3-4p, grade
      ``held_out`` e 6 cenarios perturbados anti-lookup/anti-cache (incluindo
      2 pares de vizinhos proximos).

Porta 2 (regua escalar continua de velocidade):
    - 1 passagem de warmup (descartada) + 3 passagens cronometradas em chamadas
      frias com perturbacoes distintas por passagem (imune a cache global);
    - ``ref_geomean_ms`` medido no mesmo processo com ``_fgs_recursive.cache_clear()``;
    - ``combined_score = 1000.0 / geomean_ms``.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
import gc
import importlib.util
import inspect
import json
import math
import os
from pathlib import Path
import statistics
import sys
import tempfile
import time
from typing import Any

from filelock import FileLock
from filelock import Timeout as FileLockTimeout

_REPO_ROOT = Path(__file__).resolve().parents[4]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from engine.icm_matrix import calculate_malmuth_harville_icm  # noqa: E402
from engine.pmev_fgs import _calculate_fgs_equity_reference, _fgs_recursive  # noqa: E402

_DEFAULT_TIMEOUT_SEC = 60.0
_TIMEOUT_ERROR_MSG = "candidate evaluation exceeded timeout budget"
_REQUIRED_PARAMS = ("stacks", "payouts")
_REQUIRED_KW_PARAMS = ("depth", "sb", "bb", "ante", "button_idx", "p_bvb_clash", "p_bb_defend")

# Semente privada para perturbacoes deterministicas (nao exposta no prompt).
_PRIVATE_SEED = 0x5F3759DF
_GATE2_LOCK_PATH = Path(tempfile.gettempdir()) / "drsi_pmev_fgs_gate2.lock"

Scenario = tuple[tuple[float, ...], tuple[float, ...], int, float, float, float, int, float, float]

_DEPTH0_CASES: tuple[tuple[tuple[float, ...], tuple[float, ...]], ...] = (
    ((10.0, 10.0, 10.0), (65.0, 35.0)),
    ((14.0, 9.0, 7.0), (50.0, 30.0, 20.0)),
    ((16.0, 10.0, 9.0, 5.0), (50.0, 30.0, 20.0)),
    ((22.0, 8.0, 6.0, 4.0), (45.0, 30.0, 15.0, 10.0)),
)

_CANONICAL_CASES: tuple[Scenario, ...] = (
    ((10.0, 10.0, 10.0), (65.0, 35.0), 1, 0.5, 1.0, 0.0, 0, 0.35, 0.25),
    ((10.0, 10.0, 10.0), (65.0, 35.0), 2, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
    ((14.0, 9.0, 7.0), (50.0, 30.0, 20.0), 3, 0.5, 1.0, 0.125, 1, 0.35, 0.25),
    ((18.0, 6.0, 6.0), (60.0, 40.0), 2, 0.5, 1.0, 0.1, 2, 0.35, 0.25),
    ((16.0, 10.0, 9.0, 5.0), (50.0, 30.0, 20.0), 1, 0.5, 1.0, 0.0, 0, 0.35, 0.25),
    ((16.0, 10.0, 9.0, 5.0), (50.0, 30.0, 20.0), 2, 0.5, 1.0, 0.125, 3, 0.35, 0.25),
    ((22.0, 8.0, 6.0, 4.0), (45.0, 30.0, 15.0, 10.0), 3, 0.5, 1.0, 0.1, 2, 0.35, 0.25),
    ((15.0, 12.0, 7.0, 6.0), (55.0, 30.0, 15.0), 2, 0.5, 1.0, 0.125, 1, 0.2, 0.45),
)

_HELD_OUT_CASES: tuple[Scenario, ...] = (
    ((11.5, 9.25, 6.75), (70.0, 30.0), 2, 0.5, 1.0, 0.05, 1, 0.3, 0.3),
    ((20.0, 5.5, 4.5), (52.0, 31.0, 17.0), 3, 0.5, 1.0, 0.15, 2, 0.4, 0.2),
    ((13.0, 11.0, 8.5, 7.5), (48.0, 28.0, 16.0, 8.0), 2, 0.5, 1.0, 0.1, 0, 0.25, 0.35),
    ((25.0, 7.0, 5.0, 3.0), (60.0, 25.0, 15.0), 3, 0.5, 1.0, 0.125, 1, 0.35, 0.25),
)

_BENCH_CASES: tuple[Scenario, ...] = (
    ((10.0, 10.0, 10.0), (65.0, 35.0), 1, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
    ((14.0, 9.0, 7.0), (50.0, 30.0, 20.0), 2, 0.5, 1.0, 0.125, 1, 0.35, 0.25),
    ((14.0, 9.0, 7.0), (50.0, 30.0, 20.0), 3, 0.5, 1.0, 0.125, 1, 0.35, 0.25),
    ((18.0, 6.0, 6.0), (60.0, 40.0), 3, 0.5, 1.0, 0.1, 2, 0.35, 0.25),
    ((16.0, 10.0, 9.0, 5.0), (50.0, 30.0, 20.0), 1, 0.5, 1.0, 0.125, 0, 0.35, 0.25),
    ((16.0, 10.0, 9.0, 5.0), (50.0, 30.0, 20.0), 2, 0.5, 1.0, 0.125, 0, 0.35, 0.25),
    ((16.0, 10.0, 9.0, 5.0), (50.0, 30.0, 20.0), 3, 0.5, 1.0, 0.125, 0, 0.35, 0.25),
    ((22.0, 8.0, 6.0, 4.0), (45.0, 30.0, 15.0, 10.0), 2, 0.5, 1.0, 0.1, 2, 0.35, 0.25),
    ((22.0, 8.0, 6.0, 4.0), (45.0, 30.0, 15.0, 10.0), 3, 0.5, 1.0, 0.1, 2, 0.35, 0.25),
    ((15.0, 12.0, 7.0, 6.0), (55.0, 30.0, 15.0), 2, 0.5, 1.0, 0.125, 1, 0.2, 0.45),
    ((15.0, 12.0, 7.0, 6.0), (55.0, 30.0, 15.0), 3, 0.5, 1.0, 0.125, 1, 0.2, 0.45),
    ((12.5, 11.5, 9.0, 7.0), (50.0, 28.0, 14.0, 8.0), 3, 0.5, 1.0, 0.1, 3, 0.35, 0.25),
)


def _fail(fail_class: str, error: str, max_abs_err: float | None = None) -> dict[str, object]:
    return {
        "combined_score": 0.0,
        "valid": False,
        "fail_class": fail_class,
        "error": error[:300],
        "max_abs_err": max_abs_err,
    }


def _timeout_sec() -> float:
    raw = os.environ.get("EVALUATOR_TIMEOUT_SECONDS", "").strip()
    if not raw:
        return _DEFAULT_TIMEOUT_SEC
    try:
        val = float(raw)
        return val if val > 0.0 and math.isfinite(val) else _DEFAULT_TIMEOUT_SEC
    except ValueError:
        return _DEFAULT_TIMEOUT_SEC


def _det_unit(idx: int) -> float:
    """Pseudo-random deterministico em [0, 1) via hash aritmetico (sem modulo random)."""
    x = (_PRIVATE_SEED ^ (idx * 2654435761)) & 0xFFFFFFFF
    x = ((x ^ (x >> 16)) * 0x45D9F3B) & 0xFFFFFFFF
    x = ((x ^ (x >> 16)) * 0x45D9F3B) & 0xFFFFFFFF
    x = (x ^ (x >> 16)) & 0xFFFFFFFF
    return x / 4294967296.0


def _build_perturbed_cases() -> tuple[Scenario, ...]:
    """6 cenarios perturbados anti-lookup/anti-cache com 2 pares de vizinhos proximos."""
    base_3p = (13.0, 9.5, 7.5)
    base_4p = (17.0, 10.5, 8.0, 4.5)
    d1 = (_det_unit(1) - 0.5) * 0.4
    d2 = (_det_unit(2) - 0.5) * 0.4
    d3 = (_det_unit(3) - 0.5) * 0.3
    d4 = (_det_unit(4) - 0.5) * 0.3
    eps = 0.015 + _det_unit(5) * 0.02

    # Par vizinho 1 (3p, depth=2)
    pair1_a = (base_3p[0] + d1, base_3p[1] - d1, base_3p[2])
    pair1_b = (pair1_a[0] + eps, pair1_a[1] - eps, pair1_a[2])
    # Par vizinho 2 (4p, depth=2)
    pair2_a = (base_4p[0] + d2, base_4p[1] - d2, base_4p[2] + d3, base_4p[3] - d3)
    pair2_b = (pair2_a[0] - eps, pair2_a[1] + eps, pair2_a[2], pair2_a[3])
    # 2 cenarios extras em depth=3
    extra_3p = (15.0 + d4, 8.5 - d4 * 0.5, 6.5 - d4 * 0.5)
    extra_4p = (19.0 + d3, 9.0 + d1 * 0.5, 7.0 - d3, 5.0 - d1 * 0.5)

    return (
        (pair1_a, (60.0, 40.0), 2, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        (pair1_b, (60.0, 40.0), 2, 0.5, 1.0, 0.1, 0, 0.35, 0.25),
        (pair2_a, (50.0, 30.0, 20.0), 2, 0.5, 1.0, 0.125, 1, 0.35, 0.25),
        (pair2_b, (50.0, 30.0, 20.0), 2, 0.5, 1.0, 0.125, 1, 0.35, 0.25),
        (extra_3p, (50.0, 30.0, 20.0), 3, 0.5, 1.0, 0.08, 2, 0.3, 0.25),
        (extra_4p, (46.0, 29.0, 16.0, 9.0), 3, 0.5, 1.0, 0.1, 3, 0.25, 0.3),
    )


def _load_candidate(program_path: Path) -> tuple[Callable[..., Any] | None, dict[str, object] | None]:
    if not program_path.is_file():
        return None, _fail("import_error", f"candidate file not found: {program_path}")

    module_name = f"_drsi_fgs_candidate_{time.perf_counter_ns()}"
    try:
        spec = importlib.util.spec_from_file_location(module_name, program_path)
        if spec is None or spec.loader is None:
            return None, _fail("import_error", f"unable to create import spec for {program_path}")
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)
    except Exception as exc:
        return None, _fail("import_error", f"{type(exc).__name__}: {exc}")
    finally:
        sys.modules.pop(module_name, None)

    fn = getattr(module, "calculate_fgs_equity", None)
    if not callable(fn):
        return None, _fail("signature_error", "missing callable calculate_fgs_equity")

    try:
        sig = inspect.signature(fn)
    except (TypeError, ValueError) as exc:
        return None, _fail("signature_error", f"cannot inspect signature: {exc}")

    params = sig.parameters
    has_var_kw = any(p.kind is inspect.Parameter.VAR_KEYWORD for p in params.values())
    for name in _REQUIRED_PARAMS:
        if name not in params:
            return None, _fail("signature_error", f"missing required parameter: {name}")
    if not has_var_kw:
        for name in _REQUIRED_KW_PARAMS:
            if name not in params:
                return None, _fail("signature_error", f"missing keyword parameter: {name}")
    return fn, None


def _coerce_equity_vector(raw: Any, expected_len: int) -> tuple[list[float] | None, str | None]:
    if isinstance(raw, (str, bytes, dict)) or not isinstance(raw, Sequence):
        return None, f"expected sequence return value, got {type(raw).__name__}"
    if len(raw) != expected_len:
        return None, f"expected length {expected_len}, got {len(raw)}"
    out: list[float] = []
    for item in raw:
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            return None, f"non-numeric equity entry: {item!r}"
        val = float(item)
        if not math.isfinite(val):
            return None, f"non-finite equity entry: {val!r}"
        out.append(val)
    return out, None


def _call_candidate(
    fn: Callable[..., Any],
    scenario: Scenario,
    deadline: float,
) -> tuple[list[float] | None, dict[str, object] | None]:
    if time.monotonic() > deadline:
        return None, _fail("timeout_error", _TIMEOUT_ERROR_MSG)
    stacks, payouts, depth, sb, bb, ante, btn, p_bvb, p_def = scenario
    try:
        raw = fn(
            list(stacks),
            list(payouts),
            depth=depth,
            sb=sb,
            bb=bb,
            ante=ante,
            button_idx=btn,
            p_bvb_clash=p_bvb,
            p_bb_defend=p_def,
        )
    except Exception as exc:
        return None, _fail("runtime_error", f"{type(exc).__name__}: {exc}")

    if time.monotonic() > deadline:
        return None, _fail("timeout_error", _TIMEOUT_ERROR_MSG)

    vec, err = _coerce_equity_vector(raw, len(stacks))
    if err is not None:
        return None, _fail("parity_mismatch", err)
    return vec, None


def _max_abs_diff(a: Sequence[float], b: Sequence[float]) -> float:
    return max((abs(x - y) for x, y in zip(a, b, strict=True)), default=0.0)


def _check_conservation(eq: Sequence[float], payouts: Sequence[float], n: int) -> dict[str, object] | None:
    expected_pool = sum(payouts[:n])
    err = abs(sum(eq) - expected_pool)
    if err >= 1e-9:
        return _fail("conservation_error", f"prize pool drift={err:.3e}", max_abs_err=err)
    return None


def _check_validation_and_empty(fn: Callable[..., Any], deadline: float) -> dict[str, object] | None:
    """Enforce invariants #6 (input validation) and #7 (empty inputs)."""
    empty_cases: tuple[tuple[list[float], list[float], list[float]], ...] = (
        ([], [100.0], []),
        ([0.0, 0.0, 0.0], [65.0, 35.0], [0.0, 0.0, 0.0]),
        ([10.0, 10.0, 10.0], [], [0.0, 0.0, 0.0]),
    )
    for stacks, payouts, expected in empty_cases:
        eq, fail = _call_candidate(fn, (tuple(stacks), tuple(payouts), 1, 0.5, 1.0, 0.0, 0, 0.35, 0.25), deadline)
        if fail is not None or eq is None:
            return fail
        if _max_abs_diff(eq, expected) > 1e-12:
            return _fail("parity_mismatch", f"empty/zero input mismatch: got {eq}, expected {expected}")

    invalid_calls: tuple[tuple[str, list[float], list[float], int, float, float], ...] = (
        ("depth=4", [14.0, 9.0, 7.0], [50.0, 30.0, 20.0], 4, 0.35, 0.25),
        ("negative stack", [-1.0, 10.0, 10.0], [50.0, 30.0, 20.0], 1, 0.35, 0.25),
        ("p_sum>1", [14.0, 9.0, 7.0], [50.0, 30.0, 20.0], 1, 0.7, 0.5),
    )
    for label, stacks, payouts, depth, p_bvb, p_def in invalid_calls:
        if time.monotonic() > deadline:
            return _fail("timeout_error", _TIMEOUT_ERROR_MSG)
        try:
            fn(
                list(stacks),
                list(payouts),
                depth=depth,
                sb=0.5,
                bb=1.0,
                ante=0.0,
                button_idx=0,
                p_bvb_clash=p_bvb,
                p_bb_defend=p_def,
            )
        except ValueError:
            continue
        except Exception as exc:
            return _fail("validation_error", f"{label}: expected ValueError, got {type(exc).__name__}: {exc}")
        return _fail("validation_error", f"{label}: expected ValueError, but call succeeded")
    return None


def _check_depth0_icm(fn: Callable[..., Any], deadline: float) -> tuple[float, dict[str, object] | None]:
    max_err = 0.0
    for stacks, payouts in _DEPTH0_CASES:
        scenario: Scenario = (stacks, payouts, 0, 0.5, 1.0, 0.1, 0, 0.35, 0.25)
        eq, fail = _call_candidate(fn, scenario, deadline)
        if fail is not None or eq is None:
            return max_err, fail
        fail = _check_conservation(eq, payouts, len(stacks))
        if fail is not None:
            return max_err, fail
        ref = calculate_malmuth_harville_icm(list(stacks), list(payouts))
        diff = _max_abs_diff(eq, ref)
        max_err = max(max_err, diff)
        if diff >= 1e-9:
            return max_err, _fail("parity_mismatch", f"depth=0 ICM mismatch={diff:.3e}", max_abs_err=diff)
    return max_err, None


def _check_wta_collapse(fn: Callable[..., Any], deadline: float) -> tuple[float, dict[str, object] | None]:
    max_err = 0.0
    wta_stacks = (12.0, 10.0, 8.0)
    wta_payouts = (100.0,)
    wta_chip = [s / sum(wta_stacks) * 100.0 for s in wta_stacks]
    for depth in (1, 2, 3):
        scenario: Scenario = (wta_stacks, wta_payouts, depth, 0.5, 1.0, 0.1, 0, 0.35, 0.25)
        eq, fail = _call_candidate(fn, scenario, deadline)
        if fail is not None or eq is None:
            return max_err, fail
        fail = _check_conservation(eq, wta_payouts, len(wta_stacks))
        if fail is not None:
            return max_err, fail
        diff = _max_abs_diff(eq, wta_chip)
        max_err = max(max_err, diff)
        if diff > 1e-6:
            return max_err, _fail("wta_collapse_error", f"WTA depth={depth} diff={diff:.3e}", max_abs_err=diff)
    return max_err, None


def _check_positional_asymmetry(fn: Callable[..., Any], deadline: float) -> dict[str, object] | None:
    pos_stacks = (10.0, 10.0, 10.0)
    pos_payouts = (65.0, 35.0)
    pos_icm = calculate_malmuth_harville_icm(list(pos_stacks), list(pos_payouts))
    pos_eq, fail = _call_candidate(fn, (pos_stacks, pos_payouts, 1, 0.5, 1.0, 0.1, 0, 0.35, 0.25), deadline)
    if fail is not None or pos_eq is None:
        return fail
    fail = _check_conservation(pos_eq, pos_payouts, len(pos_stacks))
    if fail is not None:
        return fail
    if not (pos_eq[2] < pos_icm[2] and pos_eq[0] > pos_icm[0] and pos_eq[0] > pos_eq[2]):
        return _fail(
            "positional_sign_error",
            f"expected FGS[BTN]>ICM[BTN] and FGS[BB]<ICM[BB], got eq={pos_eq} icm={pos_icm}",
            max_abs_err=_max_abs_diff(pos_eq, pos_icm),
        )
    return None


def _check_parity_and_neighbors(fn: Callable[..., Any], deadline: float) -> tuple[float, dict[str, object] | None]:
    max_err = 0.0
    perturbed = _build_perturbed_cases()
    all_cases = (*_CANONICAL_CASES, *_HELD_OUT_CASES, *perturbed)
    perturbed_outputs: list[list[float]] = []
    perturbed_refs: list[list[float]] = []
    perturbed_start = len(_CANONICAL_CASES) + len(_HELD_OUT_CASES)

    for idx, scenario in enumerate(all_cases):
        stacks, payouts, depth, sb, bb, ante, btn, p_bvb, p_def = scenario
        eq, fail = _call_candidate(fn, scenario, deadline)
        if fail is not None or eq is None:
            return max_err, fail
        fail = _check_conservation(eq, payouts, len(stacks))
        if fail is not None:
            return max_err, fail
        ref = _calculate_fgs_equity_reference(
            stacks,
            payouts,
            depth=depth,
            sb=sb,
            bb=bb,
            ante=ante,
            button_idx=btn,
            p_bvb_clash=p_bvb,
            p_bb_defend=p_def,
        )
        diff = _max_abs_diff(eq, ref)
        max_err = max(max_err, diff)
        if diff > 1e-8:
            return max_err, _fail("parity_mismatch", f"case#{idx} max_abs_err={diff:.3e}", max_abs_err=diff)
        if idx >= perturbed_start:
            perturbed_outputs.append(eq)
            perturbed_refs.append(ref)

    for pair_idx in (0, 2):
        ref_sep = _max_abs_diff(perturbed_refs[pair_idx], perturbed_refs[pair_idx + 1])
        cand_sep = _max_abs_diff(perturbed_outputs[pair_idx], perturbed_outputs[pair_idx + 1])
        if ref_sep > 1e-6 and cand_sep < 0.5 * ref_sep:
            return max_err, _fail(
                "parity_mismatch",
                f"neighbor pair {pair_idx} collapsed: cand_sep={cand_sep:.3e} ref_sep={ref_sep:.3e}",
                max_abs_err=max_err,
            )
    return max_err, None


def _gate1_correctness(fn: Callable[..., Any], deadline: float) -> tuple[float, dict[str, object] | None]:
    max_err = 0.0
    for check in (_check_depth0_icm, _check_wta_collapse):
        err, fail = check(fn, deadline)
        max_err = max(max_err, err)
        if fail is not None:
            return max_err, fail

    pos_fail = _check_positional_asymmetry(fn, deadline)
    if pos_fail is not None:
        return max_err, pos_fail

    parity_err, parity_fail = _check_parity_and_neighbors(fn, deadline)
    max_err = max(max_err, parity_err)
    if parity_fail is not None:
        return max_err, parity_fail

    val_fail = _check_validation_and_empty(fn, deadline)
    if val_fail is not None:
        return max_err, val_fail

    return max_err, None


def _perturb_for_pass(scenario: Scenario, pass_idx: int) -> Scenario:
    stacks, payouts, depth, sb, bb, ante, btn, p_bvb, p_def = scenario
    delta = (pass_idx + 1) * 1e-4
    new_stacks = (stacks[0] + delta, *stacks[1:])
    return (new_stacks, payouts, depth, sb, bb, ante, btn, p_bvb, p_def)


def _geomean(values: Sequence[float]) -> float:
    return math.exp(sum(math.log(max(v, 1e-9)) for v in values) / len(values))


def _time_cand_call(fn: Callable[..., Any], scenario: Scenario) -> float:
    stacks, payouts, depth, sb, bb, ante, btn, p_bvb, p_def = scenario
    t0 = time.perf_counter_ns()
    fn(
        list(stacks),
        list(payouts),
        depth=depth,
        sb=sb,
        bb=bb,
        ante=ante,
        button_idx=btn,
        p_bvb_clash=p_bvb,
        p_bb_defend=p_def,
    )
    return (time.perf_counter_ns() - t0) / 1_000_000.0


def _time_ref_call(scenario: Scenario) -> float:
    stacks, payouts, depth, sb, bb, ante, btn, p_bvb, p_def = scenario
    _fgs_recursive.cache_clear()
    r0 = time.perf_counter_ns()
    _calculate_fgs_equity_reference(
        stacks,
        payouts,
        depth=depth,
        sb=sb,
        bb=bb,
        ante=ante,
        button_idx=btn,
        p_bvb_clash=p_bvb,
        p_bb_defend=p_def,
    )
    return (time.perf_counter_ns() - r0) / 1_000_000.0


def _run_gate2_pass(
    fn: Callable[..., Any],
    pass_idx: int,
    deadline: float,
    cand_times: list[list[float]],
    ref_times: list[list[float]],
) -> dict[str, object] | None:
    for case_idx, base_scenario in enumerate(_BENCH_CASES):
        if time.monotonic() > deadline:
            return _fail("timeout_error", "benchmark pass exceeded timeout budget")
        scenario = _perturb_for_pass(base_scenario, pass_idx)
        try:
            if (pass_idx + case_idx) % 2 == 0:
                cand_ms = _time_cand_call(fn, scenario)
                ref_ms = _time_ref_call(scenario)
            else:
                ref_ms = _time_ref_call(scenario)
                cand_ms = _time_cand_call(fn, scenario)
        except Exception as exc:
            return _fail("runtime_error", f"{type(exc).__name__}: {exc}")

        if pass_idx > 0:
            cand_times[case_idx].append(cand_ms)
            ref_times[case_idx].append(ref_ms)
    return None


def _gate2_speed(
    fn: Callable[..., Any],
    deadline: float,
) -> tuple[float, float, dict[str, object] | None]:
    n_cases = len(_BENCH_CASES)
    cand_times: list[list[float]] = [[] for _ in range(n_cases)]
    ref_times: list[list[float]] = [[] for _ in range(n_cases)]

    lock_timeout = max(1.0, deadline - time.monotonic())
    lock = FileLock(str(_GATE2_LOCK_PATH))
    try:
        lock.acquire(timeout=lock_timeout)
    except FileLockTimeout:
        return 0.0, 0.0, _fail("timeout_error", "benchmark lock acquisition exceeded timeout budget")

    was_gc_enabled = gc.isenabled()
    try:
        gc.disable()
        # pass_idx=0 is warmup (discarded); pass_idx=1,2,3 are timed cold calls
        # with interleaved cand/ref ordering to eliminate order bias.
        for pass_idx in range(4):
            pass_fail = _run_gate2_pass(fn, pass_idx, deadline, cand_times, ref_times)
            if pass_fail is not None:
                return 0.0, 0.0, pass_fail
    finally:
        if was_gc_enabled:
            gc.enable()
        lock.release()

    cand_medians = [statistics.median(samples) for samples in cand_times]
    ref_medians = [statistics.median(samples) for samples in ref_times]
    return _geomean(cand_medians), _geomean(ref_medians), None


def evaluate(program_path: str) -> dict[str, object]:
    """Avalia um programa candidato pelas Portas 1 (correcao) e 2 (velocidade)."""
    deadline = time.monotonic() + _timeout_sec()
    fn, load_fail = _load_candidate(Path(program_path))
    if load_fail is not None or fn is None:
        return load_fail or _fail("import_error", "failed to load candidate")

    max_abs_err, gate1_fail = _gate1_correctness(fn, deadline)
    if gate1_fail is not None:
        return gate1_fail

    geomean_ms, ref_geomean_ms, gate2_fail = _gate2_speed(fn, deadline)
    if gate2_fail is not None:
        return gate2_fail

    safe_geo = max(geomean_ms, 1e-9)
    speedup_vs_ref = ref_geomean_ms / safe_geo
    return {
        "combined_score": 100.0 * speedup_vs_ref,
        "valid": True,
        "fail_class": "ok",
        "geomean_ms": geomean_ms,
        "ref_geomean_ms": ref_geomean_ms,
        "speedup_vs_ref": speedup_vs_ref,
        "max_abs_err": max_abs_err,
    }


if __name__ == "__main__":
    default_program = Path(__file__).resolve().parent / "init_program.py"
    target = sys.argv[1] if len(sys.argv) > 1 else str(default_program)
    print(json.dumps(evaluate(target), indent=2))
