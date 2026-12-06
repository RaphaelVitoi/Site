"""Testes hermeticos da evolucao do Cascade1: packs, escalonamento parcial, cache, batch, telemetria e handlers."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from unittest.mock import MagicMock, patch

from aiohttp import web
from aiohttp.test_utils import make_mocked_request
import pytest

from api.v1 import handlers_s1
from llm import gemini_decisions as gd
from llm.gemini_decisions import (
    GeminiDecisionsClient,
    clear_s1_cache,
    decide_s1,
    decide_s1_batch,
    normalize_questions,
    reset_s1_telemetry,
    s1_cache_stats,
    s1_telemetry_snapshot,
)
from llm.laya_bridge import LayaPrediction, Provenia, low_confidence_or_abstained_qids
from llm.s1_packs import get_s1_pack_questions, list_s1_packs, merge_s1_packs

EXPECTED_PACKS = {
    "control-plane",
    "poker",
    "support",
    "pmev-icm",
    "security-governance",
    "roi-curation",
    "memory-rag",
    "design-ui",
}


@pytest.fixture(autouse=True)
def _isolate_s1_state(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CHICO_VEGAML_LOCAL", "0")
    monkeypatch.setenv("CHICO_S1_CACHE_TTL_S", "60")
    monkeypatch.delenv("CHICO_S1_PARTIAL_ESCALATION", raising=False)
    clear_s1_cache()
    reset_s1_telemetry()


# --------------------------------------------------------------------------- packs


def test_packs_cobrem_oito_dominios_e_validam_no_normalize_questions() -> None:
    packs = {p["id"]: p for p in list_s1_packs()}
    assert set(packs) == EXPECTED_PACKS
    for pack_id, pack in packs.items():
        assert pack["question_count"] >= 3, pack_id
        normalize_questions(pack["questions"])


def test_pack_roi_curation_alinhado_ao_engine_roi() -> None:
    from core.decision_roi_engine import ROI_S1_QUESTIONS

    assert set(get_s1_pack_questions("roi-curation")) == set(ROI_S1_QUESTIONS)


def test_get_pack_desconhecido_levanta_keyerror() -> None:
    with pytest.raises(KeyError):
        get_s1_pack_questions("nao-existe")


def test_merge_packs_prefixa_colisao_de_qid() -> None:
    merged = merge_s1_packs(["roi-curation", "roi-curation"])
    assert "disposition" in merged
    assert "roi-curation__disposition" in merged
    assert all(len(qid) <= 64 for qid in merged)


# --------------------------------------------------------------------------- laya helper


def _prov(fallback: bool = False) -> Provenia:
    return Provenia(
        engine_id="laya-s1-trained",
        implementation_level="trained-model",
        runtime_used="onnx",
        model_used="laya",
        intended_model="laya",
        weights_loaded=True,
        fallback_used=fallback,
        assumptions=[],
        limitations=[],
        units=[],
    )


def _pred_parcial() -> LayaPrediction:
    """acao confiante (0.95); eh_design_system incerto (0.3)."""
    return LayaPrediction(
        answers={
            "acao": {"choice": "gerar", "confidence": 0.95},
            "eh_design_system": {"noul": 0.9, "confidence": 0.3},
        },
        model_used="laya",
        device="cpu",
        n_tokens=0,
        latency_ms=10.0,
        noul=0.9,
        choice="gerar",
        score=None,
        confidence=0.95,
        provenia=_prov(),
    )


def _perguntas() -> dict[str, dict[str, Any]]:
    return {
        "eh_design_system": {"type": "noul", "instructions": "Operacao de design system?"},
        "acao": {
            "type": "choice",
            "instructions": "Qual acao?",
            "criteria": {"gerar": "nova", "editar": "editar"},
        },
    }


def test_low_confidence_qids_granular() -> None:
    assert low_confidence_or_abstained_qids(_pred_parcial(), 0.55) == ["eh_design_system"]
    assert low_confidence_or_abstained_qids(_pred_parcial(), 0.1) == []
    assert low_confidence_or_abstained_qids(None, 0.5) == []


# --------------------------------------------------------------------------- escalonamento parcial


def _resposta_gemini(qids: list[str]) -> MagicMock:
    resp = MagicMock()
    resp.answers = {qid: {"type": "noul", "noul": 0.8, "confidence": 0.9} for qid in qids}
    resp.usage = {"total_tokens": 50}
    return resp


def test_escalonamento_parcial_envia_so_pergunta_incerta_e_mescla() -> None:
    cli = GeminiDecisionsClient(api_key="fake")
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_pred_parcial()),
        patch.object(cli, "create", return_value=_resposta_gemini(["eh_design_system"])) as mock_create,
    ):
        res = decide_s1("texto", _perguntas(), client=cli, min_confidence=0.55, escalation_mode="unsettled_only")
    sent = mock_create.call_args.args[1]
    assert set(sent) == {"eh_design_system"}
    assert res.engine == "gemini-decision-1"
    assert res.question_engines == {"acao": "laya-s1-trained", "eh_design_system": "gemini-decision-1"}
    assert set(res.answers) == {"acao", "eh_design_system"}
    assert any(a.startswith("partial-escalation=1/2") for a in res.provenia.assumptions)
    assert res.to_dict()["question_engines"]["acao"] == "laya-s1-trained"


def test_modo_all_default_nao_usa_escalonamento_parcial() -> None:
    cli = GeminiDecisionsClient(api_key="fake")
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_pred_parcial()),
        patch.object(cli, "create", return_value=_resposta_gemini(["eh_design_system", "acao"])) as mock_create,
    ):
        res = decide_s1("texto", _perguntas(), client=cli, min_confidence=0.55)
    assert set(mock_create.call_args.args[1]) == {"eh_design_system", "acao"}
    assert res.question_engines == {}


def test_escalation_mode_invalido_levanta() -> None:
    perguntas = _perguntas()
    cli = GeminiDecisionsClient(api_key="")
    with pytest.raises(ValueError, match="escalation_mode"):
        decide_s1("x", perguntas, client=cli, escalation_mode="tudo")


# --------------------------------------------------------------------------- cache + telemetria


def test_cache_hit_evita_nova_inferencia_e_marca_cache_hit() -> None:
    cli = GeminiDecisionsClient(api_key="")
    perguntas = {"acao": _perguntas()["acao"]}
    with patch("llm.gemini_decisions.laya_predict", return_value=_pred_parcial()) as mock_laya:
        first = decide_s1("estado", perguntas, client=cli, use_cache=True)
        second = decide_s1("estado", perguntas, client=cli, use_cache=True)
    assert mock_laya.call_count == 1
    assert first.cache_hit is False
    assert second.cache_hit is True
    assert second.to_dict()["cache_hit"] is True
    stats = s1_cache_stats()
    assert stats["hits"] == 1
    assert stats["size"] == 1
    clear_s1_cache()
    assert s1_cache_stats()["size"] == 0


def test_cache_desligado_por_default_e_para_multimodal() -> None:
    cli = GeminiDecisionsClient(api_key="")
    perguntas = {"acao": _perguntas()["acao"]}
    with patch("llm.gemini_decisions.laya_predict", return_value=_pred_parcial()) as mock_laya:
        decide_s1("estado", perguntas, client=cli)
        decide_s1("estado", perguntas, client=cli)
    assert mock_laya.call_count == 2
    assert s1_cache_stats()["size"] == 0


def test_cache_ttl_zero_desativa(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CHICO_S1_CACHE_TTL_S", "0")
    cli = GeminiDecisionsClient(api_key="")
    perguntas = {"acao": _perguntas()["acao"]}
    with patch("llm.gemini_decisions.laya_predict", return_value=_pred_parcial()) as mock_laya:
        decide_s1("estado", perguntas, client=cli, use_cache=True)
        decide_s1("estado", perguntas, client=cli, use_cache=True)
    assert mock_laya.call_count == 2


def test_telemetria_conta_local_e_nuvem() -> None:
    cli = GeminiDecisionsClient(api_key="fake")
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_pred_parcial()),
        patch.object(cli, "create", return_value=_resposta_gemini(["eh_design_system"])),
    ):
        decide_s1("texto", _perguntas(), client=cli, min_confidence=0.55, escalation_mode="unsettled_only")
    snap = s1_telemetry_snapshot()
    assert snap["total_calls"] == 1
    assert snap["questions_resolved_local"] == 1
    assert snap["questions_escalated_cloud"] == 1
    assert snap["partial_escalations"] == 1
    assert snap["local_ratio"] == 0.5
    assert snap["estimated_usd_saved"] > 0


# --------------------------------------------------------------------------- batch


def test_batch_isola_falha_por_item() -> None:
    fake = MagicMock()
    fake.to_dict.return_value = {"engine": "laya-s1-trained", "latency_ms": 5.0}

    def _fake_decide(state: Any, questions: Any, **_: Any) -> Any:
        if state == "boom":
            raise RuntimeError("falhou")
        return fake

    items = [{"id": "a", "state": "ok"}, {"id": "b", "state": "boom"}, {"id": "c", "state": "ok", "questions": None}]
    with patch("llm.gemini_decisions.decide_s1", side_effect=_fake_decide):
        out = decide_s1_batch(items, default_questions=_perguntas(), max_concurrency=2)
    assert [r["ok"] for r in out] == [True, False, True]
    assert out[1]["error"] == "falhou"
    assert [r["id"] for r in out] == ["a", "b", "c"]


def test_batch_sem_questions_falha_item_sem_derrubar_lote() -> None:
    out = decide_s1_batch([{"state": "x"}])
    assert out[0]["ok"] is False
    assert "questions" in out[0]["error"]


# --------------------------------------------------------------------------- handlers


def _req(method: str, path: str, payload: object) -> web.Request:
    async def _json() -> object:
        return payload

    req = make_mocked_request(method, path, app=web.Application())
    req.json = _json  # type: ignore[method-assign]
    return req


def _body(resp: web.Response) -> dict[str, Any]:
    return json.loads(resp.text or "{}")


@pytest.mark.asyncio
async def test_handle_s1_packs_devolve_catalogo_e_telemetria() -> None:
    resp = await handlers_s1.handle_s1_packs(_req("GET", "/api/v1/s1/packs", {}))
    body = _body(resp)
    assert resp.status == 200
    assert body["status"] == "SUCCESS"
    assert {p["id"] for p in body["packs"]} == EXPECTED_PACKS
    assert "telemetry" in body
    assert "cache" in body
    assert "review_bands" in body


@pytest.mark.asyncio
async def test_handle_s1_batch_valida_e_resume() -> None:
    bad = await handlers_s1.handle_s1_batch(_req("POST", "/api/v1/s1/batch", {"items": []}))
    assert bad.status == 400
    bad_pack = await handlers_s1.handle_s1_batch(
        _req("POST", "/api/v1/s1/batch", {"items": [{"state": "x"}], "pack_ids": ["nope"]})
    )
    assert bad_pack.status == 400

    def _fake_batch(items: list[dict[str, Any]], **_: Any) -> list[dict[str, Any]]:
        return [
            {"index": 0, "id": 0, "ok": True, "result": {"engine": "laya-s1-trained", "latency_ms": 10.0}},
            {"index": 1, "id": 1, "ok": True, "result": {"engine": "gemini-decision-1", "latency_ms": 200.0}},
            {"index": 2, "id": 2, "ok": False, "error": "x"},
        ]

    with patch("llm.gemini_decisions.decide_s1_batch", side_effect=_fake_batch):
        resp = await handlers_s1.handle_s1_batch(
            _req(
                "POST",
                "/api/v1/s1/batch",
                {"items": [{"state": "a"}, {"state": "b"}, {"state": "c"}], "pack_ids": ["support"]},
            )
        )
    summary = _body(resp)["summary"]
    assert resp.status == 200
    assert summary["total"] == 3
    assert summary["ok"] == 2
    assert summary["failed"] == 1
    assert summary["p50_ms"] == 10.0
    assert summary["p95_ms"] == 200.0
    assert summary["by_engine"] == {"laya-s1-trained": 1, "gemini-decision-1": 1}


@pytest.mark.asyncio
async def test_handle_s1_gold_grava_jsonl_e_rejeita_path_traversal(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(handlers_s1, "DATA_DIR", tmp_path)
    questions = get_s1_pack_questions("support")
    payload = {
        "pack_id": "support",
        "state": "Fui cobrado duas vezes.",
        "questions": questions,
        "expected": {"intent": "billing", "urgent": True},
        "notes": "ok",
    }
    ok = await handlers_s1.handle_s1_gold(_req("POST", "/api/v1/s1/gold", payload))
    assert ok.status == 200
    lines = (tmp_path / "vegaml_gold_support.jsonl").read_text(encoding="utf-8").splitlines()
    record = json.loads(lines[0])
    assert record["expected"]["intent"] == "billing"
    assert record["source"] == "s1-cascade-workbench"

    for bad_id in ("../evil", "A/B", "", "x" * 41):
        resp = await handlers_s1.handle_s1_gold(_req("POST", "/api/v1/s1/gold", {**payload, "pack_id": bad_id}))
        assert resp.status == 400, bad_id
    unknown_qid = await handlers_s1.handle_s1_gold(
        _req("POST", "/api/v1/s1/gold", {**payload, "expected": {"fantasma": True}})
    )
    assert unknown_qid.status == 400
    assert not (tmp_path.parent / "evil").exists()


def test_probe_engines_inclui_tiers_isolados() -> None:
    from api.v1.handlers import _S1_PROBE_ENGINES

    assert set(_S1_PROBE_ENGINES) == {"cascade", "laya", "vegaml", "gemini-decision-1", "teacher", "flash-lite"}


def test_gd_exports_novos_simbolos() -> None:
    for name in ("decide_s1_batch", "clear_s1_cache", "s1_cache_stats", "s1_telemetry_snapshot"):
        assert name in gd.__all__
