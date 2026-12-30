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
    ORACLE_RIVER_TOL,
    ORACLE_TURN_BIAS_TOL,
    ORACLE_TURN_MAX_ERR_TOL,
    POOL_CONSERVATION_TOL,
    REPORT_JSON_PATH,
    SAMPLES_TOL,
    SEED,
    SIMPLEX_TOL,
    WASM_PY_TOL,
    _eval_7card_rank,
    audit_bundle_samples_and_bootstrap,
    audit_fgs_parity,
    audit_formal_frontiers,
    audit_wasm_and_icm_parity,
    audit_wasm_multiway_oracle,
    combo_to_index,
    parse_card,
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
def test_combo_lut_bijection_and_hand_rank_ordering() -> None:
    indices = [combo_to_index(c1, c2) for c1 in range(1, 52) for c2 in range(c1)]
    assert indices == list(range(1326))
    assert combo_to_index(0, 1) == combo_to_index(1, 0) == 0
    assert parse_card("2s") == 0
    assert parse_card("Ac") == 51

    hands = [
        ("As", "Kd", "Qh", "9c", "7d", "3s", "2c"),  # high card
        ("As", "Ad", "Qh", "9c", "7d", "3s", "2c"),  # pair
        ("As", "Ad", "Kh", "Kc", "7d", "3s", "2c"),  # two pair
        ("As", "Ad", "Ah", "Kc", "7d", "3s", "2c"),  # trips
        ("As", "2d", "3h", "4c", "5d", "9s", "Kc"),  # wheel straight
        ("6s", "2d", "3h", "4c", "5d", "9s", "Kc"),  # 6-high straight
        ("As", "Ks", "Js", "8s", "4s", "3d", "2c"),  # flush
        ("As", "Ad", "Ah", "Kc", "Kd", "3s", "2c"),  # full house
        ("As", "Ad", "Ah", "Ac", "Kd", "3s", "2c"),  # quads
        ("As", "2s", "3s", "4s", "5s", "Kd", "Qh"),  # wheel straight flush
        ("6s", "2s", "3s", "4s", "5s", "Kd", "Qh"),  # 6-high straight flush
        ("As", "Ks", "Qs", "Js", "Ts", "3d", "2c"),  # royal flush
    ]
    ranks = [_eval_7card_rank(tuple(parse_card(c) for c in h)) for h in hands]
    assert ranks == sorted(ranks)
    assert len(set(ranks)) == len(hands)


@pytest.mark.unit
def test_wasm_multiway_exact_river_and_turn_oracle() -> None:
    res = audit_wasm_multiway_oracle()
    assert res["passed"] is True
    assert res["aborted"] == 0

    river = res["river_exact"]
    assert river["passed"] is True
    assert river["scenarios"] >= 30
    assert river["max_abs_err"] <= ORACLE_RIVER_TOL
    assert river["max_simplex_err"] <= SIMPLEX_TOL
    assert river["aborted"] == 0

    turn = res["turn_exact"]
    assert turn["passed"] is True
    assert turn["scenarios"] >= 20
    assert turn["max_abs_err"] <= ORACLE_TURN_MAX_ERR_TOL
    assert abs(turn["hero_mean_bias"]) <= ORACLE_TURN_BIAS_TOL
    assert turn["max_simplex_err"] <= SIMPLEX_TOL
    assert turn["aborted"] == 0


@pytest.mark.unit
def test_auditoria_sprint1_json_artifact_is_valid_and_deterministic() -> None:
    assert REPORT_JSON_PATH.is_file(), "Execute scripts/validation/auditar_sprint1_pmev.py"
    data = json.loads(REPORT_JSON_PATH.read_text(encoding="utf-8"))
    assert data["valid"] is True
    assert data["verdict"] == "GO"
    assert data["seed"] == SEED
    assert data["wasm_multiway_oracle"]["passed"] is True
    assert data["wasm_multiway_oracle"]["river_exact"]["max_abs_err"] <= ORACLE_RIVER_TOL
    assert data["wasm_multiway_oracle"]["turn_exact"]["max_abs_err"] <= ORACLE_TURN_MAX_ERR_TOL
