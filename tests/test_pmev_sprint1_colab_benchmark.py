"""Testes de integridade e retencao dos artefatos do Modo 3B (Colab L4)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
RESULTS_PATH = ROOT / "data" / "pmev_sprint1_benchmark_a100.json"
SUMMARY_PATH = ROOT / "reports" / "RESUMO_SPRINT1_BENCHMARK_A100.md"

EXPECTED_RESULTS_SHA256 = "6a072cb4c301cdf5a2cb8a1416f98573e6d6901faad13fa7ba4662e77a27c1cc"
EXPECTED_SUMMARY_SHA256 = "f6287f7e6972cc145539edafd10984c6e6520a612f3d5a63c31fa7c6277b09a7"


@pytest.mark.pmev
@pytest.mark.unit
def test_colab_3b_artifacts_sha256_and_schema() -> None:
    assert RESULTS_PATH.is_file(), f"Ausente: {RESULTS_PATH}"
    assert SUMMARY_PATH.is_file(), f"Ausente: {SUMMARY_PATH}"

    results_sha = hashlib.sha256(RESULTS_PATH.read_bytes()).hexdigest()
    summary_sha = hashlib.sha256(SUMMARY_PATH.read_bytes()).hexdigest()
    assert results_sha == EXPECTED_RESULTS_SHA256
    assert summary_sha == EXPECTED_SUMMARY_SHA256

    payload = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    assert payload["schema"] == "pmev-sprint1-colab-benchmark/v1"
    assert payload["repo_head"] == "f8b16ab"
    assert payload["gpu"] == "NVIDIA L4"
    assert payload["seed"] == 20261213
    assert payload["bootstrap_resamples"] == 2000
    assert len(payload["arm1_results"]) == 6
    assert len(payload["arm2_results"]) == 2
    assert {entry["model"] for entry in payload["arm2_results"]} == {"qwen25_14b_awq", "qwen25_7b_awq"}


@pytest.mark.pmev
@pytest.mark.unit
def test_no_raw_colab_artifacts_leaked_into_site_repo() -> None:
    forbidden_patterns = (
        "raw_preds_*.json",
        "arm*_cases_oracle.json",
        "sprint1_benchmark_pmev_artefatos.tar.gz",
    )
    for folder in (ROOT / "data", ROOT / "reports"):
        for pattern in forbidden_patterns:
            matches = list(folder.rglob(pattern))
            assert matches == [], f"Artefato bruto proibido encontrado em {folder}: {matches}"
