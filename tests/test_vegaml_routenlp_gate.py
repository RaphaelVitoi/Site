"""Hermetic tests for P1.4: Apache-2.0 RouteNLP loop and vegaml PSI monitor health."""

from __future__ import annotations

import ast
import json
from pathlib import Path

from llm.vegaml_bridge import vegaml_monitor_health
from scripts.validation import vegaml_routenlp_loop as loop


def test_real_calibration_diagnosis_ranks_choice_and_score_qids() -> None:
    diag = loop.rank_qids_by_promotion_roi(top_k=10)
    assert diag["total_qids"] == 33
    assert diag["reachable_count"] == 4
    assert diag["choice_score_pending_count"] == 20
    top = diag["top_k_candidates"]
    assert len(top) == 10
    assert all(item["type"] in {"choice", "score"} for item in top)
    assert top[0]["roi_score"] >= top[-1]["roi_score"]
    # Clopper-Pearson sanity: 32/33 at 95% confidence is below 0.95 (matches Onda 5 finding).
    assert 0.85 < loop.clopper_pearson_lower_bound(32, 33, confidence=0.95) < 0.90
    assert loop.min_samples_for_lb(0.95, 0.95, 0.97) > 33


def test_split_disjoint_oos_has_zero_leakage() -> None:
    rows = [{"id": f"ex_{i}", "state": f"s_{i}"} for i in range(200)]
    train, cal, test = loop.split_disjoint_oos(rows, train_frac=0.6, cal_frac=0.2, seed="42")
    s_tr = {r["id"] for r in train}
    s_ca = {r["id"] for r in cal}
    s_te = {r["id"] for r in test}
    assert s_tr.isdisjoint(s_ca)
    assert s_tr.isdisjoint(s_te)
    assert s_ca.isdisjoint(s_te)
    assert len(s_tr | s_ca | s_te) == 200


def test_promote_qids_fail_closed_and_protects_boolean_baseline() -> None:
    base_cal = json.loads(Path("data/vegaml_calibration.json").read_text(encoding="utf-8"))
    base_bands = json.loads(Path("data/vegaml_review_bands.json").read_text(encoding="utf-8"))
    candidates = {
        "domain_bucket": {
            "precision_lb": 0.961,
            "confidence": 0.95,
            "ece_before": 0.0893,
            "ece_after": 0.0520,
            "n_samples": 520,
            "threshold": 0.92,
        },
        "board_texture": {
            "precision_lb": 0.89,
            "confidence": 0.95,
            "ece_before": 0.0746,
            "ece_after": 0.0600,
            "n_samples": 520,
        },
        "complexity_score": {
            "precision_lb": 0.97,
            "confidence": 0.95,
            "ece_before": 0.05,
            "ece_after": 0.08,
            "n_samples": 520,
        },
    }
    res = loop.promote_qids_fail_closed(base_cal, base_bands, candidates)
    assert res["gate_passed"] is True
    assert res["promoted_qids"] == ["domain_bucket"]
    rolled_ids = {r["qid"] for r in res["rolled_back_qids"]}
    assert rolled_ids == {"board_texture", "complexity_score"}
    assert res["reachable_count"] == 5
    assert res["calibration"]["band"]["questions"]["domain_bucket"]["route"] == "auto"
    assert res["calibration"]["band"]["questions"]["board_texture"]["route"] == "full_review"
    assert res["bands"]["questions"]["domain_bucket"] == 0.92
    assert isinstance(res["bands"]["questions"]["board_texture"], float)

    # Regression on a certified boolean QID fails the gate without dropping baseline.
    reg = loop.promote_qids_fail_closed(
        base_cal,
        base_bands,
        {
            "secret_leak_risk": {
                "precision_lb": 0.80,
                "confidence": 0.95,
                "ece_before": 0.11,
                "ece_after": 0.10,
                "n_samples": 520,
            }
        },
    )
    assert reg["gate_passed"] is False
    assert reg["protected_boolean_regressions"] == ["secret_leak_risk"]
    assert reg["calibration"]["band"]["questions"]["secret_leak_risk"]["reachable"] is True


def test_promote_qids_rejects_phantom_qid_missing_ece_and_missing_sample_size() -> None:
    base_cal = json.loads(Path("data/vegaml_calibration.json").read_text(encoding="utf-8"))
    base_bands = json.loads(Path("data/vegaml_review_bands.json").read_text(encoding="utf-8"))
    valid = {"precision_lb": 0.961, "confidence": 0.95, "ece_before": 0.09, "ece_after": 0.05, "n_samples": 520}
    res = loop.promote_qids_fail_closed(
        base_cal,
        base_bands,
        {
            "phantom_qid": valid,
            "domain_bucket": {**valid, "ece_before": None, "ece_after": None},
            "board_texture": {k: v for k, v in valid.items() if k != "n_samples"},
        },
    )
    assert res["gate_passed"] is True
    assert res["promoted_qids"] == []
    reasons = {r["qid"]: r["reasons"] for r in res["rolled_back_qids"]}
    assert reasons == {
        "phantom_qid": "qid_absent_from_baseline",
        "domain_bucket": "ece_metrics_missing",
        "board_texture": "sample_size_missing",
    }
    assert res["calibration"]["band"]["questions"]["domain_bucket"]["route"] == "full_review"
    assert "phantom_qid" not in res["calibration"]["band"]["questions"]

    # Protected boolean with missing ECE fails the gate fail-closed.
    reg = loop.promote_qids_fail_closed(
        base_cal, base_bands, {"secret_leak_risk": {k: v for k, v in valid.items() if k != "ece_after"}}
    )
    assert reg["gate_passed"] is False
    assert reg["protected_boolean_regressions"] == ["secret_leak_risk"]


def test_vegaml_monitor_health_detects_psi_drift(tmp_path: Path) -> None:
    missing = tmp_path / "missing_monitor.json"
    res_missing = vegaml_monitor_health(state_path=missing)
    assert res_missing["available"] is False
    assert res_missing["recalibration_required"] is False

    state_file = tmp_path / "monitor_state.json"
    state_file.write_text(
        json.dumps(
            {
                "questions": {
                    "domain_bucket": {"psi": 0.27},
                    "secret_leak_risk": {"psi": 0.04},
                }
            }
        ),
        encoding="utf-8",
    )
    res_drift = vegaml_monitor_health(psi_threshold=0.20, state_path=state_file)
    assert res_drift["available"] is True
    assert res_drift["recalibration_required"] is True
    assert res_drift["max_psi"] == 0.27
    assert res_drift["drifted_qids"] == ["domain_bucket"]


def test_no_commercial_vegaml_imports() -> None:
    for path_str in ("llm/vegaml_bridge.py", "scripts/validation/vegaml_routenlp_loop.py"):
        tree = ast.parse(Path(path_str).read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                imported = {alias.name for alias in node.names}
                assert not (imported & {"Learner", "Escalator"}), f"Forbidden commercial import in {path_str}"
