"""Testes deterministicos de paridade e invariantes do Sprint Cientifico 1."""

from __future__ import annotations

import json
from pathlib import Path
import sys

import pytest

RAIZ = Path(__file__).resolve().parents[1]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from scripts.validation.auditar_sprint1_pmev import (  # noqa: E402
    FGS_PARITY_TOL,
    POOL_CONSERVATION_TOL,
    REPORT_JSON_PATH,
    SAMPLES_TOL,
    SEED,
    SIMPLEX_TOL,
    WASM_PY_TOL,
    audit_bundle_samples_and_bootstrap,
    audit_fgs_parity,
    audit_formal_frontiers,
    audit_wasm_and_icm_parity,
)


@pytest.mark.unit
def test_fgs_fast_vs_exact_240_scenarios_parity() -> None:
    res = audit_fgs_parity()
    assert res["passed"] is True
    assert res["n_scenarios"] >= 200
    assert res["max_abs_err"] <= FGS_PARITY_TOL
    assert res["max_pool_conservation_err"] <= POOL_CONSERVATION_TOL
    assert res["wta_max_err"] <= POOL_CONSERVATION_TOL


@pytest.mark.unit
def test_wasm_and_icm_parity_and_simplex_invariants() -> None:
    res = audit_wasm_and_icm_parity()
    assert res["passed"] is True
    assert res["wasm_matrix_scenarios"] >= 100
    assert res["icm_ts_scenarios"] >= 100
    assert res["wasm_multiway_scenarios"] >= 20
    assert res["wasm_matrix_max_abs_err"] <= WASM_PY_TOL
    assert res["icm_ts_max_abs_err"] <= WASM_PY_TOL
    assert res["max_simplex_err"] <= SIMPLEX_TOL
    assert res["wasm_multiway_aborted"] == 0
    assert res["wasm_multiway_bounds_ok"] is True


@pytest.mark.unit
def test_formal_frontiers_h4_h7_h9_h12_with_negative_controls() -> None:
    res = audit_formal_frontiers()
    assert res["passed"] is True
    assert res["H4"]["passed"] is True
    assert res["H7"]["passed"] is True
    assert res["H9"]["passed"] is True
    assert res["H12"]["passed"] is True


@pytest.mark.unit
def test_bundle_sha256_48_samples_tournament_bootstrap_and_h8_honesty() -> None:
    res = audit_bundle_samples_and_bootstrap()
    assert res["passed"] is True
    assert res["bundle_sha256_match"] is True
    assert res["samples_checked"] == 48
    assert res["max_icm_err"] <= SAMPLES_TOL
    assert res["max_chip_err"] <= SAMPLES_TOL
    assert res["bootstrap_unit_is_tournament"] is True
    assert res["h8_reproducible_pairs"] == 0
    assert res["h8_total_pairs"] == 7


@pytest.mark.unit
def test_auditoria_sprint1_json_artifact_is_valid_and_deterministic() -> None:
    assert REPORT_JSON_PATH.is_file(), "Execute scripts/validation/auditar_sprint1_pmev.py"
    data = json.loads(REPORT_JSON_PATH.read_text(encoding="utf-8"))
    assert data["valid"] is True
    assert data["verdict"] == "GO"
    assert data["seed"] == SEED
