"""End-to-end integration tests for the 5 PMev frontier HTTP endpoints over TestServer."""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

from aiohttp.test_utils import TestClient, TestServer
import pytest

from api.v1.server import create_app
from database.queue_manager import QueueManager


def _make_auth_headers(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}


@pytest.mark.asyncio
async def test_pmev_frontier_e2e_server_pipeline(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    token = "test-frontier-e2e-token-12345"
    monkeypatch.setenv("API_SECRET_TOKEN", token)
    headers = _make_auth_headers(token)

    app = create_app(QueueManager(queue_path=str(tmp_path / "frontier_e2e.db")))
    server = TestServer(app)
    client: TestClient[Any, Any] = TestClient(server)
    await client.start_server()
    try:
        # 1. Capabilities manifest endpoint
        cap_resp = await client.get("/api/v1/engine-capabilities", headers=headers)
        assert cap_resp.status == 200
        cap_json = await cap_resp.json()
        assert cap_json["manifest"]["updated_at"] >= "2026-12-06"
        server_routes = {route.resource.canonical for route in app.router.routes() if route.resource}
        frontier_ids = {
            "matrix-free-equilibrium-solver",
            "pmev-mfg-1d-solver",
            "pmev-kkt-implicit-calibrator",
            "pmev-egraph-optimizer",
            "solver-portfolio-router",
        }
        matched = [c for c in cap_json["manifest"]["capabilities"] if c["engine_id"] in frontier_ids]
        assert len(matched) == 5
        for item in matched:
            for r in item["api_routes"]:
                if r.startswith("/api/v1/"):
                    assert r in server_routes

        # 2. Matrix-Free PDHG + OGDA + 400 shape error
        pdhg_resp = await client.post(
            "/api/v1/game-theory/matrix-free/solve",
            headers=headers,
            json={"payoffs": [1.5, 0.5, 0.5, 1.0], "rows": 2, "cols": 2, "algorithm": "pdhg"},
        )
        assert pdhg_resp.status == 200
        pdhg_json = await pdhg_resp.json()
        assert pdhg_json["status"] == "SUCCESS"
        assert pdhg_json["execution_provenance"]["engine_id"] == "matrix-free-equilibrium-solver"
        assert math.isclose(pdhg_json["game_value"], 5.0 / 6.0, abs_tol=1e-4)

        ogda_resp = await client.post(
            "/api/v1/game-theory/matrix-free/solve",
            headers=headers,
            json={"payoffs": [1.5, 0.5, 0.5, 1.0], "rows": 2, "cols": 2, "algorithm": "ogda"},
        )
        assert ogda_resp.status == 200
        ogda_json = await ogda_resp.json()
        assert math.isclose(ogda_json["game_value"], 5.0 / 6.0, abs_tol=1e-3)

        bad_matrix_resp = await client.post(
            "/api/v1/game-theory/matrix-free/solve",
            headers=headers,
            json={"payoffs": [1.0, 2.0], "rows": 2, "cols": 2, "algorithm": "pdhg"},
        )
        assert bad_matrix_resp.status == 400

        # 3. MFG 1D HJB+FPK
        mfg_resp = await client.post(
            "/api/v1/pmev/mfg-1d/solve",
            headers=headers,
            json={"grid_size": 24, "time_steps": 15, "max_mfg_iters": 30},
        )
        assert mfg_resp.status == 200
        mfg_json = await mfg_resp.json()
        assert mfg_json["status"] == "SUCCESS"
        assert mfg_json["execution_provenance"]["engine_id"] == "pmev-mfg-1d-solver"
        assert mfg_json["max_mass_conservation_error"] < 1e-6
        assert len(mfg_json["stack_grid"]) == 24

        # 4. KKT Implicit calibration + insufficient samples 400
        obs_payload = [
            {
                "base_payoff": [[1.0, 0.0], [0.0, 1.0]],
                "payoff_basis": [[[0.4, -0.1], [0.0, -0.2]]],
                "target_hero": [0.58, 0.42],
                "target_villain": [0.49, 0.51],
            },
            {
                "base_payoff": [[1.2, 0.2], [0.1, 0.9]],
                "payoff_basis": [[[0.3, -0.2], [0.1, -0.1]]],
                "target_hero": [0.64, 0.36],
                "target_villain": [0.53, 0.47],
            },
            {
                "base_payoff": [[0.8, 0.1], [0.3, 1.1]],
                "payoff_basis": [[[0.5, 0.0], [-0.2, 0.2]]],
                "target_hero": [0.52, 0.48],
                "target_villain": [0.56, 0.44],
            },
        ]
        kkt_resp = await client.post(
            "/api/v1/pmev/kkt-implicit/calibrate",
            headers=headers,
            json={"observations": obs_payload, "theta_init": [0.0], "tau": 0.25, "min_samples": 3},
        )
        assert kkt_resp.status == 200
        kkt_json = await kkt_resp.json()
        assert kkt_json["status"] == "SUCCESS"
        assert kkt_json["execution_provenance"]["engine_id"] == "pmev-kkt-implicit-calibrator"
        assert kkt_json["final_loss"] <= kkt_json["initial_loss"] + 1e-9

        bad_kkt_resp = await client.post(
            "/api/v1/pmev/kkt-implicit/calibrate",
            headers=headers,
            json={"observations": obs_payload[:1], "theta_init": [0.0], "min_samples": 3},
        )
        assert bad_kkt_resp.status == 400

        # 5. E-Graph optimization + numeric invariance check
        eg_f4_resp = await client.post(
            "/api/v1/pmev/egraph/optimize",
            headers=headers,
            json={
                "preset": "f4_absorption",
                "eval_env": {"p_ruin": 0.25, "u_terminal": 10.0, "v_continue": 40.0},
            },
        )
        assert eg_f4_resp.status == 200
        eg_f4 = await eg_f4_resp.json()
        assert eg_f4["execution_provenance"]["engine_id"] == "pmev-egraph-optimizer"
        assert math.isclose(eg_f4["evaluated_original"], eg_f4["evaluated_optimized"], abs_tol=1e-9)

        eg_id_resp = await client.post(
            "/api/v1/pmev/egraph/optimize",
            headers=headers,
            json={"preset": "redundant_identity", "eval_env": {"p_ruin": 0.7}},
        )
        assert eg_id_resp.status == 200
        eg_id = await eg_id_resp.json()
        assert eg_id["cost_reduction"] > 0
        assert math.isclose(eg_id["evaluated_original"], eg_id["evaluated_optimized"], abs_tol=1e-9)

        # 6. Solver portfolio GET & POST + crosscheck LP HiGHS vs PDHG
        pf_get = await client.get("/api/v1/pmev/solver-portfolio/probe?problem_class=smt_verification", headers=headers)
        assert pf_get.status == 200
        pf_get_json = await pf_get.json()
        assert pf_get_json["selected_solver"] == "z3"

        pf_post = await client.post(
            "/api/v1/pmev/solver-portfolio/probe",
            headers=headers,
            json={
                "problem_class": "zero_sum_equilibrium",
                "crosscheck_payoff": [[1.5, 0.5], [0.5, 1.0]],
            },
        )
        assert pf_post.status == 200
        pf_json = await pf_post.json()
        assert pf_json["execution_provenance"]["engine_id"] == "solver-portfolio-router"
        assert pf_json["selected_solver"] == "matrix-free-pdhg"
        assert math.isclose(pf_json["highs_crosscheck"]["game_value"], pdhg_json["game_value"], abs_tol=1e-4)
    finally:
        await client.close()
