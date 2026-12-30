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

        # 7. Evidence bundle GET (full, single hypothesis, invalid ID 400)
        ev_full = await client.get("/api/v1/pmev/evidence", headers=headers)
        assert ev_full.status == 200
        ev_json = await ev_full.json()
        assert ev_json["status"] == "SUCCESS"
        assert ev_json["schema"] == "pmev-evidence-bundle/v1"
        assert ev_json["seed"] == 20261213
        assert ev_json["bootstrap_resamples"] == 2000
        assert len(ev_json["hypotheses"]) == 12
        assert [c["hypothesis"] for c in ev_json["controlled_experiments"]] == ["H3", "H4", "H8"]
        assert ev_json["execution_provenance"]["model_used"] == "pmev-hypothesis-solver-bridge"

        ev_h4 = await client.get("/api/v1/pmev/evidence?hypothesis_id=H4", headers=headers)
        assert ev_h4.status == 200
        ev_h4_json = await ev_h4.json()
        assert len(ev_h4_json["controlled_experiments"]) == 1
        assert ev_h4_json["controlled_experiments"][0]["hypothesis"] == "H4"

        ev_h9 = await client.get("/api/v1/pmev/evidence?hypothesis_id=H9", headers=headers)
        assert ev_h9.status == 200
        ev_h9_json = await ev_h9.json()
        assert len(ev_h9_json["hypotheses"]) == 1
        assert ev_h9_json["hypotheses"][0]["id"] == "H9"
        assert ev_h9_json["controlled_experiments"] == []

        ev_bad = await client.get("/api/v1/pmev/evidence?hypothesis_id=H99", headers=headers)
        assert ev_bad.status == 400

        # 8. Falsification POST (river_mdf, spr_optionality, late_registration, bic_parsimony + 400)
        fal_mdf = await client.post(
            "/api/v1/pmev/falsify",
            headers=headers,
            json={"mode": "river_mdf", "pot": 100.0, "bet": 50.0, "delta_rp_def": 0.12, "s_eff": 100.0},
        )
        assert fal_mdf.status == 200
        fal_mdf_json = await fal_mdf.json()
        assert fal_mdf_json["hypothesis_id"] == "H4"
        assert fal_mdf_json["result"]["is_decoupled"] is True
        assert fal_mdf_json["execution_provenance"]["model_used"] == "pmev-falsification-engine"

        fal_spr = await client.post(
            "/api/v1/pmev/falsify",
            headers=headers,
            json={"mode": "spr_optionality", "s_eff_bb": 22.5},
        )
        assert fal_spr.status == 200
        assert (await fal_spr.json())["result"]["monotonicity_broken"] is True

        fal_lr = await client.post(
            "/api/v1/pmev/falsify",
            headers=headers,
            json={
                "mode": "late_registration",
                "stacks": [3200.0, 1500.0, 900.0, 600.0],
                "payouts": [50.0, 30.0, 20.0],
                "entrant_stack": 1500.0,
                "buy_in": 10.0,
                "rake_pct": 0.10,
            },
        )
        assert fal_lr.status == 200
        fal_lr_json = await fal_lr.json()
        assert fal_lr_json["hypothesis_id"] == "H9"
        assert fal_lr_json["result"]["conserved_chips"] is True
        assert fal_lr_json["result"]["is_non_conserved_in_utility"] is True

        fal_bic = await client.post(
            "/api/v1/pmev/falsify",
            headers=headers,
            json={
                "mode": "bic_parsimony",
                "log_lik_d": -100.0,
                "log_lik_f": -99.5,
                "k_d": 3,
                "k_f": 6,
                "n_samples": 1000,
            },
        )
        assert fal_bic.status == 200
        assert (await fal_bic.json())["result"]["is_expansion_admissible"] is False

        fal_bad = await client.post(
            "/api/v1/pmev/falsify",
            headers=headers,
            json={"mode": "river_mdf", "pot": 100.0},
        )
        assert fal_bad.status == 400

        h3_ctrl = {
            "stacks": [40, 35, 25],
            "payouts": [70, 30],
            "positions": ["BTN", "SB", "BB"],
            "blinds": [1, 2],
            "ranges": "ranges-v1",
            "betting_tree": "tree-v1",
            "time_to_blind_jump_minutes": 15,
        }
        fal_exp_ok = await client.post(
            "/api/v1/pmev/falsify",
            headers=headers,
            json={
                "mode": "controlled_experiment",
                "hypothesis": "H3",
                "control": h3_ctrl,
                "treatment": {**h3_ctrl, "time_to_blind_jump_minutes": 2},
                "primary_metric": "delta_q_open",
                "falsification_rule": "Abertura nao aumenta ao reduzir tempo ate o salto de blinds.",
            },
        )
        assert fal_exp_ok.status == 200
        fal_exp_json = await fal_exp_ok.json()
        assert fal_exp_json["hypothesis_id"] == "H3"
        assert fal_exp_json["result"]["valid"] is True
        assert fal_exp_json["result"]["intervention_fields"] == ["time_to_blind_jump_minutes"]

        fal_exp_conf = await client.post(
            "/api/v1/pmev/falsify",
            headers=headers,
            json={
                "mode": "controlled_experiment",
                "hypothesis": "H3",
                "control": h3_ctrl,
                "treatment": {**h3_ctrl, "time_to_blind_jump_minutes": 2, "stacks": [45, 30, 25]},
                "primary_metric": "delta_q_open",
                "falsification_rule": "Confounding check.",
            },
        )
        assert fal_exp_conf.status == 400

        h4_ctrl = {
            "stacks": [50, 30, 20],
            "payouts": [70, 30],
            "positions": ["BTN", "SB", "BB"],
            "board": "AsKd7h2c",
            "ranges": "river-ranges-v1",
            "pot": 100,
            "bet": 100,
            "betting_tree": "river-tree-v1",
            "equity_baseline": "ChipEV",
        }
        fal_h4_bad = await client.post(
            "/api/v1/pmev/falsify",
            headers=headers,
            json={
                "mode": "controlled_experiment",
                "hypothesis": "H4",
                "control": h4_ctrl,
                "treatment": {**h4_ctrl, "payouts": [90, 10]},
                "primary_metric": "defense_frequency",
                "falsification_rule": "Baseline errado deve falhar.",
            },
        )
        assert fal_h4_bad.status == 400
    finally:
        await client.close()
