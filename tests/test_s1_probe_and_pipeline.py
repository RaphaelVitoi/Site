"""Testes hermeticos para /api/v1/s1/probe, DreamTimesFMForecaster S1, pseudolabel e packs."""

from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

from aiohttp import web
from aiohttp.test_utils import make_mocked_request
import pytest

from api.v1.handlers import (
    _S1_TEACHER_MODEL_DEFAULT,
    _resolve_s1_teacher_target,
    _s1_probe_parse_answers,
    _s1_probe_schema_desc,
    handle_s1_probe,
)
from core.discovery_tree_schemas import DiscoveryNode, DiscoveryTree
from engine.dream_timesfm_forecaster import _DREAM_S1_QUESTIONS, DreamTimesFMForecaster
from llm.gemini_decisions import DecisionResult
from llm.laya_bridge import LayaPrediction, Provenia
from scripts import vegaml_pseudolabel as vp


def _probe_request(payload: object) -> web.Request:
    async def _json():
        if isinstance(payload, Exception):
            raise payload
        return payload

    req = make_mocked_request("POST", "/api/v1/s1/probe", app=web.Application())
    req.json = _json  # type: ignore[method-assign]
    return req


def _sample_questions() -> dict[str, dict]:
    return {
        "urgent": {
            "type": "noul",
            "instructions": "O cliente demonstra urgencia?",
            "criteria": {"true": "Prazo apertado ou churn", "false": "Rotineiro"},
        },
        "intent": {
            "type": "choice",
            "instructions": "Classifique a intencao.",
            "criteria": {"billing": "Fatura", "tech": "Bug tecnico"},
        },
    }


def test_s1_probe_schema_desc_preserva_descricoes_de_criteria() -> None:
    desc = _s1_probe_schema_desc(_sample_questions())
    assert desc["urgent"]["options"] == {"true": "Prazo apertado ou churn", "false": "Rotineiro"}
    assert desc["intent"]["options"] == {"billing": "Fatura", "tech": "Bug tecnico"}


@pytest.mark.asyncio
async def test_handle_s1_probe_validacao_400() -> None:
    resp_empty = await handle_s1_probe(_probe_request({"state": "", "questions": _sample_questions()}))
    assert resp_empty.status == 400

    resp_bad_eng = await handle_s1_probe(
        _probe_request({"state": "ola", "questions": _sample_questions(), "engines": ["invalida"]})
    )
    assert resp_bad_eng.status == 400

    resp_bad_mc = await handle_s1_probe(
        _probe_request({"state": "ola", "questions": _sample_questions(), "min_confidence": 2.5})
    )
    assert resp_bad_mc.status == 400


@pytest.mark.asyncio
async def test_handle_s1_probe_isola_erro_e_retorna_engines_mockadas() -> None:
    fake_dec = DecisionResult(
        answers={"urgent": {"type": "noul", "noul": 0.9, "confidence": 0.9}},
        engine="vegaml-0.8b",
        model_used="vegaml-0.8b",
        latency_ms=22.0,
        n_tokens=15,
        provenia=Provenia(
            engine_id="vegaml-0.8b",
            implementation_level="trained-model",
            runtime_used="vegaml local",
            model_used="vegaml-0.8b",
            intended_model="vegaml-0.8b",
            weights_loaded=True,
            fallback_used=False,
            assumptions=[],
            limitations=[],
            units=[],
        ),
    )
    with (
        patch("llm.gemini_decisions.decide_s1", return_value=fake_dec),
        patch("api.v1.handlers._s1_probe_teacher", side_effect=RuntimeError("teacher offline")),
        patch(
            "api.v1.handlers._s1_probe_flash_lite",
            new=AsyncMock(
                return_value={
                    "ok": True,
                    "engine": "flash-lite",
                    "model": "gemini-3.5-flash-lite",
                    "latency_ms": 110.0,
                    "answers": {"urgent": True, "intent": "billing"},
                }
            ),
        ),
    ):
        resp = await handle_s1_probe(
            _probe_request(
                {
                    "state": "Cobranca dupla urgente",
                    "questions": _sample_questions(),
                    "engines": ["cascade", "teacher", "flash-lite"],
                }
            )
        )

    assert resp.status == 200
    assert resp.text is not None
    body = json.loads(resp.text)
    assert body["status"] == "SUCCESS"
    assert body["results"]["cascade"]["ok"] is True
    assert body["results"]["cascade"]["engine"] == "vegaml-0.8b"
    assert body["results"]["teacher"]["ok"] is False
    assert "teacher offline" in body["results"]["teacher"]["error"]
    assert body["results"]["flash-lite"]["ok"] is True


def test_dream_timesfm_s1_signal_for_node_usa_noul_e_respect_circuit(monkeypatch: pytest.MonkeyPatch) -> None:
    assert "trajectory_uncertainty" in _DREAM_S1_QUESTIONS
    assert _DREAM_S1_QUESTIONS["trajectory_uncertainty"]["type"] == "noul"

    monkeypatch.setenv("CHICO_DREAM_S1_PRUNE", "1")
    forecaster = DreamTimesFMForecaster()
    root = DiscoveryNode(
        node_id="root",
        parent_id=None,
        domain="code_engineering",
        action_type="seed",
        status="success",
        metric_score=0.80,
        depth=0,
    )
    child = DiscoveryNode(
        node_id="c1",
        parent_id="root",
        domain="code_engineering",
        action_type="edit",
        status="success",
        metric_score=0.40,
        depth=1,
    )
    tree = DiscoveryTree(tree_id="t1", domain="code_engineering", nodes={"root": root, "c1": child}, root_id="root")

    fake_pred = LayaPrediction(
        answers={},
        model_used="multilingual",
        device="cpu",
        n_tokens=20,
        latency_ms=40.0,
        noul=0.72,
        choice="complex",
        score=None,
        confidence=0.85,
        provenia=Provenia(
            engine_id="laya-s1-trained",
            implementation_level="trained-model",
            runtime_used="laya-http-service",
            model_used="multilingual",
            intended_model="multilingual",
            weights_loaded=True,
            fallback_used=False,
            assumptions=[],
            limitations=[],
            units=[],
        ),
    )
    with patch("llm.laya_bridge.laya_predict_remote", return_value=fake_pred) as mock_remote:
        sig = forecaster.s1_signal_for_node(child, tree)

    assert sig == (0.72, "complex", 0.85)
    assert mock_remote.call_args.kwargs.get("respect_circuit") is True
    assert mock_remote.call_args.kwargs.get("timeout_s") == 2.0

    monkeypatch.setenv("CHICO_DREAM_S1_PRUNE", "0")
    assert forecaster.s1_signal_for_node(child, tree) is None


@pytest.mark.asyncio
async def test_vegaml_pseudolabel_schema_hash_e_batch_parse() -> None:
    desc = vp._schema_desc(_sample_questions())  # pylint: disable=protected-access
    assert desc["intent"]["options"] == {"billing": "Fatura", "tech": "Bug tecnico"}
    assert desc["urgent"]["options"] == {"true": "Prazo apertado ou churn", "false": "Rotineiro"}

    h1 = vp._state_hash("  Ola   Mundo  ")  # pylint: disable=protected-access
    h2 = vp._state_hash("ola mundo")  # pylint: disable=protected-access
    assert h1 == h2
    assert len(h1) == 16

    qs = _sample_questions()
    chunk = [(0, "fatura errada", qs), (1, "app crashou", qs)]
    batch_json = json.dumps(
        [
            {"i": 1, "urgent": False, "intent": "tech"},
            {"i": 0, "urgent": True, "intent": "billing"},
        ]
    )
    with patch("scripts.vegaml_pseudolabel._flash_call", new=AsyncMock(return_value=batch_json)):
        res = await vp._label_chunk(MagicMock(), chunk, timeout_s=5.0)  # pylint: disable=protected-access
    assert res == [
        {"urgent": True, "intent": "billing"},
        {"urgent": False, "intent": "tech"},
    ]


def test_s1_question_packs_json_higienizado() -> None:
    packs_path = Path(__file__).resolve().parent.parent / "frontend" / "src" / "constants" / "s1-question-packs.json"
    data = json.loads(packs_path.read_text(encoding="utf-8"))
    poker_qs = data["poker"]["questions"]
    assert "hero_action" in poker_qs
    assert "compliance_risk" not in poker_qs
    support_raw = json.dumps(data["support"], ensure_ascii=False)
    assert "language de ameaca" not in support_raw
    assert "linguagem de ameaca" in support_raw


def test_s1_probe_parse_answers_remove_bloco_think() -> None:
    raw = '<think>Raciocinio preliminar {"rascunho": 1}</think>\n```json\n{"elimination_risk": true, "hero_action": "call"}\n```'
    parsed = _s1_probe_parse_answers(raw)
    assert parsed == {"elimination_risk": True, "hero_action": "call"}


@pytest.mark.asyncio
async def test_resolve_s1_teacher_target_env_override_sem_probe(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CHICO_S1_TEACHER_URL", "http://127.0.0.1:9999/v1/chat/completions")
    monkeypatch.setenv("CHICO_S1_TEACHER_MODEL", "custom-teacher")
    session = MagicMock()
    url, model = await _resolve_s1_teacher_target(session, None)
    assert url == "http://127.0.0.1:9999/v1/chat/completions"
    assert model == "custom-teacher"
    session.get.assert_not_called()

    url2, model2 = await _resolve_s1_teacher_target(session, "override-req")
    assert url2 == "http://127.0.0.1:9999/v1/chat/completions"
    assert model2 == "override-req"


@pytest.mark.asyncio
async def test_resolve_s1_teacher_target_autodescoberta_e_roteamento(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CHICO_S1_TEACHER_URL", raising=False)
    monkeypatch.delenv("CHICO_S1_TEACHER_MODEL", raising=False)
    monkeypatch.setenv("OLLAMA_API_BASE", "http://127.0.0.1:11434")
    monkeypatch.setenv("CHICO_LLAMA_API_BASE", "http://127.0.0.1:9931")

    catalog = {
        "http://127.0.0.1:11434": ["nomic-embed-text:latest", "qwen2.5-coder:7b", "gemma4:e4b"],
        "http://127.0.0.1:9931": ["qwen2.5-coder-1.5b-q8_0"],
    }

    async def _fake_fetch(_session, base: str):
        return catalog.get(base)

    with patch("api.v1.handlers._fetch_openai_model_ids", side_effect=_fake_fetch):
        url_auto, model_auto = await _resolve_s1_teacher_target(MagicMock(), None)
        assert url_auto == "http://127.0.0.1:11434/v1/chat/completions"
        assert model_auto == "qwen2.5-coder:7b"

        url_req, model_req = await _resolve_s1_teacher_target(MagicMock(), "qwen2.5-coder-1.5b-q8_0")
        assert url_req == "http://127.0.0.1:9931/v1/chat/completions"
        assert model_req == "qwen2.5-coder-1.5b-q8_0"

    # Quando Ollama esta offline, cai automaticamente no router :9931
    catalog_only_llama = {"http://127.0.0.1:9931": ["qwen2.5-coder-1.5b-q8_0"]}
    with patch("api.v1.handlers._fetch_openai_model_ids", side_effect=lambda _s, b: catalog_only_llama.get(b)):
        url_fb, model_fb = await _resolve_s1_teacher_target(MagicMock(), None)
        assert url_fb == "http://127.0.0.1:9931/v1/chat/completions"
        assert model_fb == "qwen2.5-coder-1.5b-q8_0"


@pytest.mark.asyncio
async def test_resolve_s1_teacher_target_todos_offline_erro_claro(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CHICO_S1_TEACHER_URL", raising=False)
    with patch("api.v1.handlers._fetch_openai_model_ids", new=AsyncMock(return_value=None)):
        with pytest.raises(RuntimeError, match="Nenhum servidor OpenAI-compatible"):
            await _resolve_s1_teacher_target(MagicMock(), None)
    assert _S1_TEACHER_MODEL_DEFAULT == "qwen2.5-coder:7b"
