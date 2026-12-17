"""Testes hermeticos da semantica Gemini Decision 2 em ``llm.gemini_decisions``."""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Any, cast

import pytest

from llm import gemini_decisions as gd
from llm.gemini_decisions import (
    DEFAULT_DECISION_NOUL_THRESHOLD,
    GEMINI_DECISION_ENGINE_ID,
    GEMINI_DECISION_MODEL,
    DecisionResult,
    decide,
    decide_control_plane,
    decision_noul_threshold,
)
from llm.laya_bridge import Provenia


class _FakeResponse:
    def __init__(self, answers: dict, usage: dict | None = None) -> None:
        self.answers = answers
        self.usage = usage or {"total_tokens": 42}


class _FakeClient:
    model = GEMINI_DECISION_MODEL
    api_keys = ["fake-key"]

    def __init__(self, answers: dict) -> None:
        self._answers = answers
        self.calls = 0

    def create(self, state, questions, key=None):  # noqa: ANN001, ANN201
        gd._to_api_input(state)
        self.calls += 1
        return _FakeResponse(self._answers)


def _provenia(engine: str) -> Provenia:
    return Provenia(
        engine_id=engine,
        implementation_level="trained-model",
        runtime_used="test",
        model_used=engine,
        intended_model=engine,
        weights_loaded=True,
        fallback_used=False,
        assumptions=[],
        limitations=[],
        units=["probability"],
    )


def test_constantes_apontam_para_decision_2() -> None:
    assert GEMINI_DECISION_MODEL == "gemini-decision-2"
    assert GEMINI_DECISION_ENGINE_ID == "gemini-decision-2"
    assert gd.DECISIONS_API_VERSION == "v1beta"
    for name in (
        "GEMINI_DECISION_MODEL",
        "GEMINI_DECISION_ENGINE_ID",
        "DEFAULT_DECISION_NOUL_THRESHOLD",
        "decision_noul_threshold",
    ):
        assert name in gd.__all__


# --------------------------------------------------------------------------- noul [0, 1] e confidence


def test_noul_aceita_extremos_zero_e_um_sem_clamp() -> None:
    assert gd._answer_from_gemini({"type": "noul", "noul": 0.0}) == {
        "type": "noul",
        "confidence": 1.0,
        "noul": 0.0,
    }
    assert gd._answer_from_gemini({"type": "noul", "noul": 1.0})["noul"] == 1.0
    assert gd._answer_from_gemini({"type": "noul", "noul": 0.004})["noul"] == 0.004


def test_noul_confidence_fallback_e_max_noul_um_menos_noul() -> None:
    assert gd._answer_from_gemini({"type": "noul", "noul": 0.004})["confidence"] == pytest.approx(0.996)
    assert gd._answer_from_gemini({"type": "noul", "noul": 0.5})["confidence"] == pytest.approx(0.5)
    assert gd._answer_from_gemini({"type": "noul", "noul": 0.8})["confidence"] == pytest.approx(0.8)
    assert gd._answer_from_gemini({"type": "noul", "noul": 0.2})["confidence"] == pytest.approx(0.8)


def test_noul_preserva_confidence_vinda_do_sdk() -> None:
    out = gd._answer_from_gemini({"type": "noul", "noul": 0.8, "confidence": 0.9})
    assert out["confidence"] == pytest.approx(0.9)


# --------------------------------------------------------------------------- score/choice


def test_score_confidence_e_agrupamento_e_top_probability_expoe_maximo() -> None:
    raw = {
        "type": "score",
        "score": 2,
        "confidence": 0.42,
        "probabilities": {"0": 0.1, "1": 0.15, "2": 0.6, "3": 0.15},
        "legend": {"0": "trivial", "1": "baixo", "2": "medio", "3": "alto"},
    }
    out = gd._answer_from_gemini(raw)
    assert out["score"] == pytest.approx(2.0)
    assert out["confidence"] == pytest.approx(0.42)
    assert out["top_probability"] == pytest.approx(0.6)
    assert out["probabilities"]["2"] == pytest.approx(0.6)
    assert out["legend"]["2"] == "medio"


def test_choice_expoe_top_probability_e_usa_como_fallback_de_confidence() -> None:
    probs = {"billing": 0.7, "tech": 0.2, "other": 0.1}
    sem_conf = gd._answer_from_gemini({"type": "choice", "choice": "billing", "probabilities": probs})
    assert sem_conf["confidence"] == pytest.approx(0.7)
    assert sem_conf["top_probability"] == pytest.approx(0.7)
    com_conf = gd._answer_from_gemini(
        {"type": "choice", "choice": "billing", "confidence": 0.65, "probabilities": probs}
    )
    assert com_conf["confidence"] == pytest.approx(0.65)
    assert com_conf["top_probability"] == pytest.approx(0.7)


# --------------------------------------------------------------------------- resolution de midia


def test_resolution_ultra_high_permitida_em_imagem() -> None:
    state = {"type": "image", "inline_data": {"mime_type": "image/png"}, "resolution": "ultra_high"}
    assert gd._to_api_input(state) is state
    lista = [{"type": "text", "text": "descreva"}, {"type": "image", "resolution": "high"}]
    assert gd._to_api_input(lista) == lista


@pytest.mark.parametrize(
    "state",
    [
        {"type": "video", "inline_data": {"mime_type": "video/mp4"}, "resolution": "ultra_high"},
        {"type": "pdf", "inline_data": {"mime_type": "application/pdf"}, "resolution": "ultra_high"},
        {"type": "document", "resolution": "ultra_high"},
        {"inline_data": {"mime_type": "video/mp4"}, "resolution": "ultra_high"},
    ],
)
def test_resolution_ultra_high_rejeitada_em_video_e_pdf(state: dict) -> None:
    with pytest.raises(ValueError, match="ultra_high"):
        gd._to_api_input(state)


def test_audio_nao_aceita_resolution() -> None:
    with pytest.raises(ValueError, match="audio"):
        gd._to_api_input({"type": "audio", "inline_data": {"mime_type": "audio/wav"}, "resolution": "high"})
    sem_resolution = {"type": "audio", "inline_data": {"mime_type": "audio/wav"}}
    assert gd._to_api_input(sem_resolution) is sem_resolution


def test_resolution_invalida_em_imagem_rejeitada() -> None:
    with pytest.raises(ValueError, match="invalida"):
        gd._to_api_input({"type": "image", "resolution": "4k"})


def test_dict_de_estado_com_chave_resolution_nao_e_confundido_com_midia() -> None:
    state = {"resolution": "high", "pot": 100.0, "street": "flop"}
    assert gd._to_api_input(state) is state


# --------------------------------------------------------------------------- decide / proveniencia


def test_decide_usa_modelo_engine_e_proveniencia_decision_2() -> None:
    client = _FakeClient(
        {
            "flag": {"type": "noul", "noul": 0.0},
            "classe": {"type": "choice", "choice": "a", "probabilities": {"a": 0.8, "b": 0.2}},
            "nivel": {
                "type": "score",
                "score": 1,
                "confidence": 0.35,
                "probabilities": {"0": 0.2, "1": 0.55, "2": 0.25},
            },
        }
    )
    questions = {
        "flag": {"type": "noul", "instructions": "flag?"},
        "classe": {"type": "choice", "instructions": "classe?", "criteria": {"a": "A", "b": "B"}},
        "nivel": {"type": "score", "instructions": "nivel?", "criteria": ["0", "1", "2"]},
    }
    res = decide("texto", questions, client=cast("Any", client))
    assert res.engine == "gemini-decision-2"
    assert res.model_used == "gemini-decision-2"
    assert res.provenia.engine_id == "gemini-decision-2"
    assert res.answers["flag"]["noul"] == 0.0
    assert res.answers["flag"]["confidence"] == pytest.approx(1.0)
    assert res.answers["nivel"]["confidence"] == pytest.approx(0.35)
    assert res.answers["nivel"]["top_probability"] == pytest.approx(0.55)
    assert "noul-range=0..1" in res.provenia.assumptions
    assert "score-confidence=clustering" in res.provenia.assumptions
    assert "thresholds-pending-recalibration-from-decision-1" in res.provenia.limitations
    assert "ultra-high-resolution-image-only" in res.provenia.limitations


def test_decide_rejeita_resolution_invalida_antes_de_chamar_api() -> None:
    client = _FakeClient({"flag": {"type": "noul", "noul": 0.5}})
    questions = {"flag": {"type": "noul", "instructions": "flag?"}}
    with pytest.raises(ValueError, match="ultra_high"):
        decide(
            {"type": "video", "inline_data": {"mime_type": "video/mp4"}, "resolution": "ultra_high"},
            questions,
            client=cast("Any", client),
        )
    assert client.calls == 0


# --------------------------------------------------------------------------- thresholds editaveis


def test_decision_noul_threshold_default_e_override_por_ambiente(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CHICO_DECISION_NOUL_THRESHOLD", raising=False)
    assert decision_noul_threshold() == DEFAULT_DECISION_NOUL_THRESHOLD == 0.55
    monkeypatch.setenv("CHICO_DECISION_NOUL_THRESHOLD", "0.7")
    assert decision_noul_threshold() == pytest.approx(0.7)
    monkeypatch.setenv("CHICO_DECISION_NOUL_THRESHOLD", "2.5")
    assert decision_noul_threshold() == pytest.approx(1.0)
    monkeypatch.setenv("CHICO_DECISION_NOUL_THRESHOLD", "-1")
    assert decision_noul_threshold() == pytest.approx(0.0)
    monkeypatch.setenv("CHICO_DECISION_NOUL_THRESHOLD", "invalido")
    assert decision_noul_threshold() == DEFAULT_DECISION_NOUL_THRESHOLD


def _fake_control_result(noul: float) -> DecisionResult:
    return DecisionResult(
        answers={
            "route_tier": {"type": "choice", "choice": "fast_worker", "confidence": 0.9},
            "thinking_effort": {"type": "choice", "choice": "high", "confidence": 0.9},
            "needs_long_decode": {"type": "noul", "noul": noul, "confidence": max(noul, 1.0 - noul)},
            "complexity_score": {"type": "score", "score": 1.0, "confidence": 0.4},
        },
        engine="gemini-decision-2",
        model_used="gemini-decision-2",
        latency_ms=120.0,
        n_tokens=30,
        provenia=_provenia("gemini-decision-2"),
    )


def test_roi_min_confidence_e_editavel_por_ambiente(monkeypatch: pytest.MonkeyPatch) -> None:
    from core import decision_roi_engine as dre  # noqa: PLC0415

    monkeypatch.delenv("CHICO_ROI_S1_MIN_CONFIDENCE", raising=False)
    assert dre._roi_s1_min_confidence() == dre.DEFAULT_ROI_S1_MIN_CONFIDENCE == 0.55
    monkeypatch.setenv("CHICO_ROI_S1_MIN_CONFIDENCE", "0.7")
    assert dre._roi_s1_min_confidence() == pytest.approx(0.7)
    assert dre._extract_noul_yes({"type": "noul", "noul": 0.6, "confidence": 0.6}) is False
    assert dre._extract_noul_yes({"type": "noul", "noul": 0.75, "confidence": 0.75}) is True
    monkeypatch.setenv("CHICO_ROI_S1_MIN_CONFIDENCE", "invalido")
    assert dre._roi_s1_min_confidence() == dre.DEFAULT_ROI_S1_MIN_CONFIDENCE


def test_control_plane_respeita_limiar_noul_configuravel(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(gd, "decide_s1", lambda *args, **kwargs: _fake_control_result(0.6))
    monkeypatch.delenv("CHICO_DECISION_NOUL_THRESHOLD", raising=False)
    assert decide_control_plane("estado")["needs_long_decode"] is True
    monkeypatch.setenv("CHICO_DECISION_NOUL_THRESHOLD", "0.7")
    assert decide_control_plane("estado")["needs_long_decode"] is False
    monkeypatch.setenv("CHICO_DECISION_NOUL_THRESHOLD", "0.5")
    assert decide_control_plane("estado")["needs_long_decode"] is True


# --------------------------------------------------------------------------- complexidade cognitiva (S3776)

_LIMITE_COMPLEXIDADE_COGNITIVA = 15


def _complexidade_cognitiva(node: ast.AST) -> int:
    """Aproxima a metrica Sonar (S3776) para funcoes Python."""

    def _if(n: ast.If, nesting: int, is_elif: bool) -> int:
        total = 1 + (0 if is_elif else nesting)
        total += walk(n.test, nesting)
        for stmt in n.body:
            total += walk(stmt, nesting + 1)
        if n.orelse:
            if len(n.orelse) == 1 and isinstance(n.orelse[0], ast.If):
                total += _if(n.orelse[0], nesting, is_elif=True)
            else:
                total += 1 + nesting
                for stmt in n.orelse:
                    total += walk(stmt, nesting + 1)
        return total

    def walk(n: ast.AST, nesting: int) -> int:
        if isinstance(n, ast.If):
            return _if(n, nesting, is_elif=False)
        if isinstance(n, (ast.For, ast.AsyncFor, ast.While)):
            total = 1 + nesting
            total += walk(n.iter if isinstance(n, (ast.For, ast.AsyncFor)) else n.test, nesting)
            for stmt in n.body:
                total += walk(stmt, nesting + 1)
            if n.orelse:
                total += 1 + nesting
                for stmt in n.orelse:
                    total += walk(stmt, nesting + 1)
            return total
        if isinstance(n, ast.Try):
            total = sum(walk(stmt, nesting) for stmt in n.body)
            for handler in n.handlers:
                total += 1 + nesting
                total += sum(walk(stmt, nesting + 1) for stmt in handler.body)
            total += sum(walk(stmt, nesting) for stmt in n.orelse)
            total += sum(walk(stmt, nesting) for stmt in n.finalbody)
            return total
        if isinstance(n, ast.BoolOp):
            return 1 + sum(walk(v, nesting) for v in n.values)
        if isinstance(n, ast.IfExp):
            return 1 + nesting + walk(n.test, nesting + 1) + walk(n.body, nesting) + walk(n.orelse, nesting)
        if isinstance(n, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
            total = 0
            for gen in n.generators:
                total += walk(gen.iter, nesting)
                total += walk(gen.target, nesting)
            if isinstance(n, ast.DictComp):
                total += walk(n.key, nesting) + walk(n.value, nesting)
            else:
                total += walk(n.elt, nesting)
            return total
        if isinstance(n, ast.Lambda):
            return walk(n.body, nesting)
        if isinstance(n, ast.Call):
            total = walk(n.func, nesting)
            total += sum(walk(a, nesting) for a in n.args)
            total += sum(walk(k.value, nesting) for k in n.keywords)
            return total
        return sum(walk(child, nesting) for child in ast.iter_child_nodes(n))

    return walk(node, 0)


@pytest.mark.parametrize(
    "nome",
    ["_media_kind_for_resolution", "_validar_resolutions_de_midia", "_answer_from_gemini"],
)
def test_funcoes_de_midia_e_resposta_abaixo_do_limite_de_complexidade(nome: str) -> None:
    arvore = ast.parse(Path(gd.__file__).read_text(encoding="utf-8"))
    funcao = next(node for node in ast.walk(arvore) if isinstance(node, ast.FunctionDef) and node.name == nome)
    assert _complexidade_cognitiva(funcao) <= _LIMITE_COMPLEXIDADE_COGNITIVA
