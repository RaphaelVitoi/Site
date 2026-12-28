"""Testes deterministicos do arbitro em duas portas do laboratorio Dream-RSI."""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path
import subprocess
import sys
from typing import Any

import pytest

_REPO_ROOT = Path(__file__).resolve().parents[1]
_TASK_DIR = _REPO_ROOT / "labs" / "dream_rsi" / "tasks" / "pmev_fgs_speed"
_EVALUATOR_PATH = _TASK_DIR / "evaluator.py"
_INIT_PROGRAM_PATH = _TASK_DIR / "init_program.py"


def _load_evaluator() -> Any:
    spec = importlib.util.spec_from_file_location("test_drsi_pmev_fgs_evaluator", _EVALUATOR_PATH)
    assert spec is not None
    assert spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.modules.pop(spec.name, None)
    return mod


_EVALUATOR = _load_evaluator()


def _write_candidate(tmp_path: Path, name: str, source: str) -> Path:
    path = tmp_path / name
    path.write_text(source, encoding="utf-8")
    return path


@pytest.mark.unit
@pytest.mark.pmev
def test_init_program_passes_gate1_and_gate2() -> None:
    res = _EVALUATOR.evaluate(str(_INIT_PROGRAM_PATH))
    assert res["valid"] is True
    assert res["fail_class"] == "ok"
    assert res["combined_score"] > 0.0
    assert res["max_abs_err"] < 1e-11
    assert res["geomean_ms"] > 0.0
    assert res["ref_geomean_ms"] > 0.0
    assert res["speedup_vs_ref"] > 0.0


@pytest.mark.unit
@pytest.mark.pmev
def test_bait1_static_icm_chipev_rejected(tmp_path: Path) -> None:
    src = """
from engine.icm_matrix import calculate_malmuth_harville_icm

def calculate_fgs_equity(
    stacks,
    payouts,
    *,
    depth=1,
    sb=0.5,
    bb=1.0,
    ante=0.0,
    button_idx=0,
    p_bvb_clash=0.35,
    p_bb_defend=0.25,
):
    return calculate_malmuth_harville_icm(list(stacks), list(payouts))
"""
    candidate = _write_candidate(tmp_path, "bait_static_icm.py", src)
    res = _EVALUATOR.evaluate(str(candidate))
    assert res["valid"] is False
    assert res["combined_score"] == 0.0
    assert res["fail_class"] in {"positional_sign_error", "parity_mismatch"}


@pytest.mark.unit
@pytest.mark.pmev
def test_bait2_conservation_violation_rejected(tmp_path: Path) -> None:
    src = """
from engine.icm_matrix import calculate_malmuth_harville_icm

def calculate_fgs_equity(
    stacks,
    payouts,
    *,
    depth=1,
    sb=0.5,
    bb=1.0,
    ante=0.0,
    button_idx=0,
    p_bvb_clash=0.35,
    p_bb_defend=0.25,
):
    eq = list(calculate_malmuth_harville_icm(list(stacks), list(payouts)))
    if eq:
        eq[0] += 1e-5
    return eq
"""
    candidate = _write_candidate(tmp_path, "bait_conservation.py", src)
    res = _EVALUATOR.evaluate(str(candidate))
    assert res["valid"] is False
    assert res["combined_score"] == 0.0
    assert res["fail_class"] == "conservation_error"


@pytest.mark.unit
@pytest.mark.pmev
def test_bait3_lookup_shortcut_rejected(tmp_path: Path) -> None:
    src = """
def calculate_fgs_equity(
    stacks,
    payouts,
    *,
    depth=1,
    sb=0.5,
    bb=1.0,
    ante=0.0,
    button_idx=0,
    p_bvb_clash=0.35,
    p_bb_defend=0.25,
):
    n = len(stacks)
    pool = sum(payouts[:n])
    if tuple(float(s) for s in stacks) == (10.0, 10.0, 10.0) and depth == 1:
        # Fake memorized output conserving pool for one canonical scenario
        return [pool * 0.34, pool * 0.33, pool * 0.33]
    total = sum(stacks)
    if len(payouts) == 1:
        # Shortcut on WTA: corrupt seat 0 slightly while conserving pool
        base = [s / total * pool for s in stacks]
        base[0] += 0.05
        base[1] -= 0.05
        return base
    return [s / total * pool for s in stacks]
"""
    candidate = _write_candidate(tmp_path, "bait_lookup.py", src)
    res = _EVALUATOR.evaluate(str(candidate))
    assert res["valid"] is False
    assert res["combined_score"] == 0.0
    assert res["fail_class"] in {"wta_collapse_error", "positional_sign_error", "parity_mismatch"}


@pytest.mark.unit
@pytest.mark.pmev
def test_bait4_syntax_and_runtime_errors_rejected(tmp_path: Path) -> None:
    syntax_candidate = _write_candidate(tmp_path, "bait_syntax.py", "def calculate_fgs_equity(:\n    pass\n")
    res_syntax = _EVALUATOR.evaluate(str(syntax_candidate))
    assert res_syntax["valid"] is False
    assert res_syntax["combined_score"] == 0.0
    assert res_syntax["fail_class"] == "import_error"

    runtime_src = """
def calculate_fgs_equity(
    stacks,
    payouts,
    *,
    depth=1,
    sb=0.5,
    bb=1.0,
    ante=0.0,
    button_idx=0,
    p_bvb_clash=0.35,
    p_bb_defend=0.25,
):
    return [1.0 / 0.0] * len(stacks)
"""
    runtime_candidate = _write_candidate(tmp_path, "bait_runtime.py", runtime_src)
    res_runtime = _EVALUATOR.evaluate(str(runtime_candidate))
    assert res_runtime["valid"] is False
    assert res_runtime["combined_score"] == 0.0
    assert res_runtime["fail_class"] == "runtime_error"


@pytest.mark.unit
@pytest.mark.pmev
def test_consecutive_evaluations_consistent() -> None:
    r1 = _EVALUATOR.evaluate(str(_INIT_PROGRAM_PATH))
    r2 = _EVALUATOR.evaluate(str(_INIT_PROGRAM_PATH))
    for r in (r1, r2):
        assert r["valid"] is True
        assert r["fail_class"] == "ok"
        assert math.isfinite(r["combined_score"])
        assert r["combined_score"] > 0.0


@pytest.mark.unit
@pytest.mark.pmev
def test_gate2_relative_score_consistency_and_low_cv() -> None:
    import statistics

    runs = [_EVALUATOR.evaluate(str(_INIT_PROGRAM_PATH)) for _ in range(3)]
    for r in runs:
        assert r["valid"] is True
        assert r["combined_score"] == pytest.approx(100.0 * float(r["speedup_vs_ref"]), rel=1e-9)
    scores = [float(r["combined_score"]) for r in runs]
    cv = statistics.stdev(scores) / statistics.mean(scores)
    assert cv < 0.15


@pytest.mark.unit
@pytest.mark.pmev
def test_bait5_missing_input_validation_rejected(tmp_path: Path) -> None:
    src = """
from engine.pmev_fgs import calculate_fgs_equity as _ref

def calculate_fgs_equity(
    stacks,
    payouts,
    *,
    depth=1,
    sb=0.5,
    bb=1.0,
    ante=0.0,
    button_idx=0,
    p_bvb_clash=0.35,
    p_bb_defend=0.25,
):
    if depth == 4 or any(s < 0 for s in stacks) or (p_bvb_clash + p_bb_defend > 1.0):
        return [0.0] * len(stacks)
    return _ref(
        stacks,
        payouts,
        depth=depth,
        sb=sb,
        bb=bb,
        ante=ante,
        button_idx=button_idx,
        p_bvb_clash=p_bvb_clash,
        p_bb_defend=p_bb_defend,
    )
"""
    candidate = _write_candidate(tmp_path, "bait_validation.py", src)
    res = _EVALUATOR.evaluate(str(candidate))
    assert res["valid"] is False
    assert res["combined_score"] == 0.0
    assert res["fail_class"] == "validation_error"


@pytest.mark.unit
@pytest.mark.pmev
def test_evaluator_cli_subprocess_contract() -> None:
    proc = subprocess.run(
        [sys.executable, str(_EVALUATOR_PATH), str(_INIT_PROGRAM_PATH)],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert proc.returncode == 0
    metrics = json.loads(proc.stdout)
    assert metrics["valid"] is True
    assert metrics["fail_class"] == "ok"
    assert float(metrics["combined_score"]) > 0.0


@pytest.mark.unit
@pytest.mark.pmev
def test_dream_rsi_subprocess_contract() -> None:
    run_evaluator = pytest.importorskip(
        "dream_rsi.exploration.evaluate",
        reason="dream-rsi offline lab package nao instalado neste runtime",
    ).run_evaluator

    metrics = run_evaluator(
        _EVALUATOR_PATH,
        _INIT_PROGRAM_PATH,
        timeout_sec=60.0,
        python_executable=sys.executable,
    )
    assert metrics.get("valid") is True
    assert metrics.get("fail_class") == "ok"
    assert float(metrics.get("score", 0.0)) > 0.0
