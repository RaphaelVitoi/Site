# tests/test_api_game_theory_handlers.py
# pylint: disable=protected-access
"""Testes de integracao e contrato REST para os endpoints de Teoria dos Jogos SOTA:

- POST /api/v1/game-theory/pluribus/solve
- POST /api/v1/game-theory/deepstack/resolve
- POST /api/v1/game-theory/rebel/pbs/evaluate
- POST /api/v1/game-theory/claudico/translate-action
"""

from __future__ import annotations

import json
import math

from aiohttp import web
from aiohttp.test_utils import make_mocked_request
import pytest

from api.v1.handlers import (
    handle_canonical_akq,
    handle_canonical_bluff_ratios,
    handle_canonical_clairvoyance,
    handle_canonical_geometric_sizing,
    handle_canonical_janda_mdf,
    handle_claudico_translate_action,
    handle_deepstack_resolve,
    handle_pluribus_solve,
    handle_rebel_pbs_evaluate,
)


@pytest.mark.asyncio
async def test_handle_pluribus_solve_success():
    """Valida a resolucao multiway com penalidade PMev via endpoint HTTP."""
    app = web.Application()
    payload = {
        "state": {
            "pot": 100.0,
            "num_players": 4,
            "street": "flop",
            "active_stacks": [100.0, 100.0, 100.0, 100.0],
            "lambda_factor": 2.25,
        },
        "equity": 0.75,
        "hero_position": "BTN",
        "depth_streets": 1,
        "iterations": 50,
    }

    req = make_mocked_request(
        "POST",
        "/api/v1/game-theory/pluribus/solve",
        headers={"Content-Type": "application/json"},
        app=app,
    )
    req._read_bytes = json.dumps(payload).encode("utf-8")

    resp = await handle_pluribus_solve(req)
    assert resp.status == 200
    assert resp.text is not None
    data = json.loads(resp.text)
    assert data["status"] == "SUCCESS"
    assert "optimal_action" in data
    assert math.isclose(data["structural_liability"], 90.0)
    assert data["iterations_run"] == 50
    assert data["effective_stack"] == 100.0
    assert data["stack_to_pot_ratio"] == 1.0
    assert data["call_cost"] == 50.0
    assert data["raise_cost"] == 100.0
    assert data["future_streets"] == 0
    assert data["horizon_liability"] == 0.0
    assert set(data["action_evs"]) == {"FOLD", "CALL", "RAISE_POT"}
    assert data["execution_time_ms"] > 0
    assert data["execution_provenance"]["engine_id"] == "pluribus-multiway-adapter"
    assert data["execution_provenance"]["implementation_level"] == "heuristic"
    assert data["execution_provenance"]["runtime_used"] == "python"
    total_prob = sum(data["strategy"].values())
    assert math.isclose(total_prob, 1.0, abs_tol=1e-3)


@pytest.mark.asyncio
async def test_handle_pluribus_solve_with_laya_s1_prompt_adaptation(monkeypatch: pytest.MonkeyPatch):
    """Valida que o prompt opcional ativa a adaptacao S1 (Laya) no Pluribus."""
    from llm.gemini_decisions import DecisionResult  # noqa: PLC0415
    from llm.laya_bridge import Provenia  # noqa: PLC0415

    def _fake_decide_s1(state, questions, **kwargs):
        return DecisionResult(
            answers={
                "board_texture": {
                    "type": "choice",
                    "choice": "monotone",
                    "confidence": 0.85,
                    "probabilities": {"dry": 0.05, "wet": 0.10, "monotone": 0.85},
                },
                "bubble_danger": {"type": "noul", "noul": 0.72, "confidence": 0.72},
            },
            engine="gemini-decision-1",
            model_used="gemini-decision-1",
            latency_ms=12.0,
            n_tokens=64,
            provenia=Provenia(
                engine_id="gemini-decision-1",
                implementation_level="trained-model",
                runtime_used="mocked-test-unit",
                model_used="gemini-decision-1",
                intended_model="gemini-decision-1",
                weights_loaded=True,
                fallback_used=False,
                assumptions=[],
                limitations=[],
                units=["probability"],
            ),
        )

    monkeypatch.setattr("llm.gemini_decisions.decide_s1", _fake_decide_s1)

    app = web.Application()
    payload = {
        "state": {
            "pot": 100.0,
            "num_players": 3,
            "street": "turn",
            "active_stacks": [100.0, 100.0, 100.0],
            "lambda_factor": 2.0,
        },
        "equity": 0.65,
        "hero_position": "CO",
        "depth_streets": 1,
        "iterations": 40,
        "prompt": "Analise complexa multiway em turn com bordo mon\u00f3tono.",
    }

    req = make_mocked_request(
        "POST",
        "/api/v1/game-theory/pluribus/solve",
        headers={"Content-Type": "application/json"},
        app=app,
    )
    req._read_bytes = json.dumps(payload).encode("utf-8")

    resp = await handle_pluribus_solve(req)
    assert resp.status == 200
    assert resp.text is not None
    data = json.loads(resp.text)
    assert data["status"] == "SUCCESS"
    assert "laya_s1_adaptation" in data
    assert data["laya_s1_adaptation"]["laya_adapted"] is True
    assert "ruin_priority" in data["laya_s1_adaptation"]
    assert data["execution_provenance"]["engine_id"] == "pluribus-multiway-adapter"


@pytest.mark.asyncio
async def test_handle_pluribus_solve_validation_error():
    """Valida rejeicao 400 em caso de payload invalido."""
    app = web.Application()
    req = make_mocked_request(
        "POST",
        "/api/v1/game-theory/pluribus/solve",
        headers={"Content-Type": "application/json"},
        app=app,
    )
    req._read_bytes = json.dumps({"invalid_field": True}).encode("utf-8")

    resp = await handle_pluribus_solve(req)
    assert resp.status == 400


@pytest.mark.asyncio
async def test_handle_pluribus_rejects_stack_mismatch_before_execution():
    app = web.Application()
    payload = {
        "state": {
            "pot": 100.0,
            "num_players": 3,
            "street": "flop",
            "active_stacks": [100.0, 100.0],
            "lambda_factor": 2.25,
        },
        "equity": 0.75,
        "hero_position": "BTN",
        "depth_streets": 1,
        "iterations": 50,
    }
    req = make_mocked_request(
        "POST",
        "/api/v1/game-theory/pluribus/solve",
        headers={"Content-Type": "application/json"},
        app=app,
    )
    req._read_bytes = json.dumps(payload).encode("utf-8")

    resp = await handle_pluribus_solve(req)

    assert resp.status == 400
    assert resp.text is not None
    assert "active_stacks" in json.loads(resp.text)["error"]


@pytest.mark.asyncio
async def test_handle_deepstack_resolve_success():
    """Valida Continual Resolving com limites de Gadget Game via HTTP."""
    app = web.Application()
    payload = {
        "street": "flop",
        "pot": 20.0,
        "ranges_ip": {"AA": 0.5, "KK": 0.5},
        "ranges_oop": {"QQ": 0.4, "JJ": 0.6},
        "opponent_cfvs": {"QQ": 8.0, "JJ": 5.0},
        "iterations": 50,
    }

    req = make_mocked_request(
        "POST",
        "/api/v1/game-theory/deepstack/resolve",
        headers={"Content-Type": "application/json"},
        app=app,
    )
    req._read_bytes = json.dumps(payload).encode("utf-8")

    resp = await handle_deepstack_resolve(req)
    assert resp.status == 200
    assert resp.text is not None
    data = json.loads(resp.text)
    assert data["status"] == "SUCCESS"
    assert "gadget_game_bounds" in data
    assert "strategy" in data
    assert "aggregated_action_frequencies" in data
    assert "AA" in data["strategy"]
    assert "KK" in data["strategy"]


@pytest.mark.asyncio
async def test_handle_rebel_pbs_evaluate_success():
    """Valida calculo de Public Belief State e entropia de range via HTTP."""
    app = web.Application()
    payload = {
        "board": ["Ah", "Kd", "2c"],
        "pot": 30.0,
        "hero_range": {"AA": 0.25, "KK": 0.25, "AKs": 0.50},
        "villain_range": {"QQ": 0.50, "JJ": 0.50},
    }

    req = make_mocked_request(
        "POST",
        "/api/v1/game-theory/rebel/pbs/evaluate",
        headers={"Content-Type": "application/json"},
        app=app,
    )
    req._read_bytes = json.dumps(payload).encode("utf-8")

    resp = await handle_rebel_pbs_evaluate(req)
    assert resp.status == 200
    assert resp.text is not None
    data = json.loads(resp.text)
    assert data["status"] == "SUCCESS"
    assert data["board"] == ["Ah", "Kd", "2c"]
    assert data["hero_range_entropy"] > 0
    assert data["villain_range_entropy"] > 0
    assert data["board_card_count"] == 3


@pytest.mark.asyncio
async def test_handle_claudico_translate_action_success():
    """Valida mapeamento pseudo-harmonico de aposta off-tree via HTTP."""
    app = web.Application()
    payload = {
        "actual_bet": 15.0,
        "allowed_bets": [10.0, 20.0, 50.0],
        "pot_size": 20.0,
    }

    req = make_mocked_request(
        "POST",
        "/api/v1/game-theory/claudico/translate-action",
        headers={"Content-Type": "application/json"},
        app=app,
    )
    req._read_bytes = json.dumps(payload).encode("utf-8")

    resp = await handle_claudico_translate_action(req)
    assert resp.status == 200
    assert resp.text is not None
    data = json.loads(resp.text)
    assert data["status"] == "SUCCESS"
    assert data["target_bet"] == 15.0
    dist = data["mapped_distribution"]
    assert "10.0" in dist or 10.0 in dist
    assert "20.0" in dist or 20.0 in dist
    total_weight = sum(dist.values())
    assert math.isclose(total_weight, 1.0)


@pytest.mark.asyncio
async def test_handle_canonical_clairvoyance_success():
    """Valida endpoint analitico de Clairvoyance Game (Chen & Ankenman Cap. 11)."""
    app = web.Application()
    payload = {"pot": 100.0, "bet": 50.0}
    req = make_mocked_request(
        "POST",
        "/api/v1/canonical/clairvoyance/solve",
        headers={"Content-Type": "application/json"},
        app=app,
    )
    req._read_bytes = json.dumps(payload).encode("utf-8")

    resp = await handle_canonical_clairvoyance(req)
    assert resp.status == 200
    assert resp.text is not None
    data = json.loads(resp.text)
    assert data["status"] == "SUCCESS"
    assert math.isclose(data["alpha"], 1.0 / 3.0, abs_tol=1e-4)
    assert math.isclose(data["defense_frequency"], 2.0 / 3.0, abs_tol=1e-4)
    assert math.isclose(data["game_value_player_x"], 2500.0 / 300.0, abs_tol=1e-4)


@pytest.mark.asyncio
async def test_handle_canonical_akq_success():
    """Valida endpoint analitico do Jogo AKQ (Chen & Ankenman Cap. 13)."""
    app = web.Application()
    payload = {"pot": 2.0, "bet": 1.0}
    req = make_mocked_request(
        "POST",
        "/api/v1/canonical/akq/solve",
        headers={"Content-Type": "application/json"},
        app=app,
    )
    req._read_bytes = json.dumps(payload).encode("utf-8")

    resp = await handle_canonical_akq(req)
    assert resp.status == 200
    assert resp.text is not None
    data = json.loads(resp.text)
    assert data["status"] == "SUCCESS"
    assert data["hero_bet_ace_freq"] == 1.0
    assert math.isclose(data["hero_bluff_queen_freq"], 1.0 / 3.0, abs_tol=1e-4)
    assert math.isclose(data["villain_call_king_freq"], 2.0 / 3.0, abs_tol=1e-4)


@pytest.mark.asyncio
async def test_handle_canonical_janda_mdf_success():
    """Valida endpoint analitico de MDF e multiway (Janda Partes 1 & 12)."""
    app = web.Application()
    payload = {"pot": 100.0, "bet": 50.0, "num_defenders": 2}
    req = make_mocked_request(
        "POST",
        "/api/v1/canonical/janda/mdf",
        headers={"Content-Type": "application/json"},
        app=app,
    )
    req._read_bytes = json.dumps(payload).encode("utf-8")

    resp = await handle_canonical_janda_mdf(req)
    assert resp.status == 200
    assert resp.text is not None
    data = json.loads(resp.text)
    assert data["status"] == "SUCCESS"
    assert math.isclose(data["mdf_percentage"], 66.67, abs_tol=0.01)
    assert data["is_multiway"] is True
    assert data["num_defenders"] == 2
    assert data["individual_mdf"] < data["mdf"]


@pytest.mark.asyncio
async def test_handle_canonical_geometric_sizing_success():
    """Valida endpoint analitico de dimensionamento geometrico (Janda Partes 3 & 14)."""
    app = web.Application()
    payload = {"pot": 10.0, "effective_stack": 100.0, "num_streets": 3}
    req = make_mocked_request(
        "POST",
        "/api/v1/canonical/janda/geometric-sizing",
        headers={"Content-Type": "application/json"},
        app=app,
    )
    req._read_bytes = json.dumps(payload).encode("utf-8")

    resp = await handle_canonical_geometric_sizing(req)
    assert resp.status == 200
    assert resp.text is not None
    data = json.loads(resp.text)
    assert data["status"] == "SUCCESS"
    assert math.isclose(data["pot_fraction_percentage"], 87.95, abs_tol=0.1)
    assert len(data["steps"]) == 3
    # No river o stack restante deve ser zero (All-in)
    assert math.isclose(data["steps"][2]["remaining_stack_after_bet"], 0.0, abs_tol=0.1)


@pytest.mark.asyncio
async def test_handle_canonical_bluff_ratios_success():
    """Valida endpoint analitico de razoes de blefe por rua (Janda Parte 5)."""
    app = web.Application()
    payload = {"bet_fraction_of_pot": 1.0}
    req = make_mocked_request(
        "POST",
        "/api/v1/canonical/janda/bluff-ratios",
        headers={"Content-Type": "application/json"},
        app=app,
    )
    req._read_bytes = json.dumps(payload).encode("utf-8")

    resp = await handle_canonical_bluff_ratios(req)
    assert resp.status == 200
    assert resp.text is not None
    data = json.loads(resp.text)
    assert data["status"] == "SUCCESS"
    assert math.isclose(data["river_bluff_to_value_ratio"], 0.5)
    assert math.isclose(data["turn_bluff_to_value_ratio"], 1.25)
    assert math.isclose(data["flop_bluff_to_value_ratio"], 2.375)
