"""Integration tests for skills_mcp_server cm_* endpoints and 3-arm Code Mode benchmark."""

from __future__ import annotations

import json

from code_mode.benchmark import run_code_mode_benchmark
from engine.skills_mcp_server import code_mode_tools, control_plane_tools


def test_skills_mcp_server_registers_all_4_code_mode_tools() -> None:
    expected_cm = {"cm_search_tools", "cm_describe_tools", "cm_run_code", "cm_slice_document"}
    assert set(code_mode_tools.keys()) == expected_cm
    assert len(control_plane_tools) == 7

    search_out = json.loads(code_mode_tools["cm_search_tools"]("icm"))
    assert search_out["status"] == "OK"
    assert search_out["match_count"] >= 1

    desc_out = json.loads(code_mode_tools["cm_describe_tools"]('["icm_list_domains", "nonexistent_tool"]'))
    assert "icm_list_domains" in desc_out["found"]
    assert desc_out["missing"] == ["nonexistent_tool"]

    run_out = json.loads(
        code_mode_tools["cm_run_code"](
            python_code="import json\nd = icm_list_domains()\nprint(json.dumps({'domains': len(d['domains'])}))"
        )
    )
    assert run_out["status"] == "OK"
    assert json.loads(run_out["stdout"])["domains"] == 6


def test_three_arm_benchmark_proves_over_85_pct_token_reduction_and_exact_determinism() -> None:
    report = run_code_mode_benchmark(iterations=2)
    assert report["status"] == "OK"
    assert report["exact_determinism_match"] is True
    assert report["expected_counts"] == report["observed_counts"]
    assert report["sandbox_tool_calls"] >= 20
    assert report["token_reduction_vs_conventional_pct"] >= 85.0
    assert report["token_reduction_vs_retrieval_only_pct"] >= 80.0
