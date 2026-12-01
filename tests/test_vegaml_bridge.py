"""Testes hermeticos para llm/vegaml_bridge.py (funcoes puras; sem torch/reader)."""

from __future__ import annotations

import pytest

from llm.vegaml_bridge import (
    band_review_qids,
    get_calibration,
    load_review_bands,
    to_vegaml_questions,
    vegaml_answers_normalized,
    vegaml_engine_name,
    vegaml_eval_rows_from,
    vegaml_examples_from_rows,
)


def _questions() -> dict[str, dict]:
    return {
        "risco": {"type": "noul", "instructions": "Ha risco?", "criteria": {"true": "sim", "false": "nao"}},
        "acao": {
            "type": "choice",
            "instructions": "Qual acao?",
            "criteria": {"gerar": "nova", "editar": "editar"},
        },
        "nota": {"type": "score", "instructions": "Nota?", "criteria": ["baixo", "alto"]},
    }


def test_to_vegaml_questions_mapeia_noul_para_boolean() -> None:
    out = to_vegaml_questions(_questions())
    assert out["risco"]["type"] == "boolean"
    assert out["acao"]["type"] == "choice"
    assert out["nota"]["type"] == "score"
    assert out["acao"]["criteria"] == {"gerar": "nova", "editar": "editar"}


def test_to_vegaml_questions_ignora_tipo_desconhecido() -> None:
    out = to_vegaml_questions({"x": {"type": "ranking"}, "ok": {"type": "noul"}})
    assert "x" not in out
    assert out["ok"]["type"] == "boolean"


def test_vegaml_answers_normalized_shape_estavel() -> None:
    raw = {
        "answers": {
            "risco": {
                "type": "boolean",
                "probs": {"False": 0.2, "True": 0.8},
                "confidence": 0.8,
                "boolean": 0.8,
                "abstain": False,
                "route": "auto",
            },
            "acao": {
                "type": "choice",
                "probs": {"gerar": 0.7, "editar": 0.3},
                "confidence": 0.7,
                "choice": "gerar",
                "route": "auto",
            },
            "nota": {"type": "score", "probs": {"0": 0.4, "1": 0.6}, "confidence": 0.6, "score": 1, "route": "auto"},
        }
    }
    ans = vegaml_answers_normalized(raw, _questions())
    assert ans["risco"]["noul"] == 0.8
    assert ans["risco"]["route"] == "auto"
    assert ans["acao"]["choice"] == "gerar"
    assert ans["nota"]["score"] == 1
    assert set(ans) == {"risco", "acao", "nota"}


def test_vegaml_answers_normalized_omite_qid_ausente() -> None:
    raw = {"answers": {"acao": {"type": "choice", "choice": "gerar", "confidence": 0.9}}}
    ans = vegaml_answers_normalized(raw, _questions())
    assert set(ans) == {"acao"}


def test_band_review_qids_sem_banda_retorna_vazio() -> None:
    answers = {"q": {"confidence": 0.01}}
    assert band_review_qids(answers, {"default": None, "questions": {}}) == []


def test_band_review_qids_default_e_por_pergunta() -> None:
    bands = {"default": 0.6, "questions": {"estrita": 0.9}}
    answers = {
        "a": {"confidence": 0.5},  # abaixo do default
        "b": {"confidence": 0.7},  # acima do default
        "estrita": {"confidence": 0.8},  # abaixo da linha propria
    }
    assert band_review_qids(answers, bands) == ["a", "estrita"]


def test_band_review_qids_ignora_answer_sem_confianca() -> None:
    bands = {"default": 0.9, "questions": {}}
    assert band_review_qids({"q": {"choice": "x"}}, bands) == []


def test_load_review_bands_arquivo_inexistente_desliga_gate(tmp_path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CHICO_REVIEW_BANDS_PATH", str(tmp_path / "nada.json"))
    cfg = load_review_bands()
    assert cfg["default"] is None
    assert cfg["questions"] == {}


def test_load_review_bands_json_valido(tmp_path, monkeypatch: pytest.MonkeyPatch) -> None:
    p = tmp_path / "bands.json"
    p.write_text('{"default": 0.7, "questions": {"q1": 0.9}}', encoding="utf-8")
    monkeypatch.setenv("CHICO_REVIEW_BANDS_PATH", str(p))
    cfg = load_review_bands()
    assert cfg["default"] == 0.7
    assert cfg["questions"] == {"q1": 0.9}


def test_get_calibration_sem_arquivo_retorna_none(tmp_path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CHICO_VEGAML_CALIBRATION_PATH", str(tmp_path / "nada.json"))
    import llm.vegaml_bridge as vb

    vb._CALIBRATION_TENTADO = False  # pylint: disable=protected-access
    vb._CALIBRATION = None  # pylint: disable=protected-access
    assert get_calibration() is None


def _rows() -> list[dict]:
    return [
        {
            "state": "cobranca duplicada, vou cancelar",
            "questions": _questions(),
            "expected": {"risco": True, "acao": "gerar", "nota": 1},
        },
        {
            "state": "sem problemas",
            "questions": _questions(),
            "expected": {"risco": False, "acao": "editar"},
        },
        {"state": "sem expected", "questions": _questions()},
    ]


def test_vegaml_examples_from_rows_converte_labels() -> None:
    examples, vq = vegaml_examples_from_rows(_rows())
    assert len(examples) == 2  # linha sem expected nao vira exemplo
    assert vq["risco"]["type"] == "boolean"
    marks = dict(examples[0][1])
    assert marks["risco"] == "true"
    assert marks["acao"] == "gerar"
    assert marks["nota"] == "1"  # score -> indice do nivel
    assert dict(examples[1][1])["risco"] == "false"


def test_vegaml_eval_rows_from_shape_eval() -> None:
    rows = vegaml_eval_rows_from(_rows())
    assert len(rows) == 2
    assert rows[0]["labels"]["acao"] == "gerar"
    assert rows[0]["labels"]["risco"] == "true"


def test_vegaml_engine_name_desligado_por_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CHICO_VEGAML_CASCADE", raising=False)
    assert vegaml_engine_name() == "vegaml-0.8b"


def test_vegaml_engine_name_cascade_quando_ativada(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CHICO_VEGAML_CASCADE", "1")
    assert vegaml_engine_name() == "vegaml-cascade"
    monkeypatch.setenv("CHICO_VEGAML_CASCADE", "0.8b")
    assert vegaml_engine_name() == "vegaml-cascade"
    monkeypatch.setenv("CHICO_VEGAML_CASCADE", "0")
    assert vegaml_engine_name() == "vegaml-0.8b"


def test_get_cascade_passa_load_fn_com_quantize_e_threads(monkeypatch: pytest.MonkeyPatch) -> None:
    from unittest.mock import MagicMock, patch

    import llm.vegaml_bridge as vb

    monkeypatch.setenv("CHICO_VEGAML_CASCADE", "0.8b,4b")
    monkeypatch.setenv("CHICO_VEGAML_QUANTIZE", "int8")
    monkeypatch.setenv("CHICO_VEGAML_THREADS", "4")
    monkeypatch.delenv("CHICO_VEGAML_REPO", raising=False)
    vb._CASCADE_TENTADO = False  # pylint: disable=protected-access
    vb._CASCADE = None  # pylint: disable=protected-access

    captured: dict[str, object] = {}

    class _FakeCascade:
        def __init__(self, **kwargs):
            captured.update(kwargs)

    fake_router_mod = MagicMock(Cascade=_FakeCascade)
    fake_vegaml_mod = MagicMock()
    with (
        patch.object(vb, "get_vega", return_value="reader-0.8b"),
        patch.dict("sys.modules", {"vegaml.router": fake_router_mod, "vegaml": fake_vegaml_mod}),
    ):
        cascade = vb._get_cascade()  # pylint: disable=protected-access
        assert cascade is not None
        load_fn = captured.get("load_fn")
        assert callable(load_fn)
        load_fn("4b")
        fake_vegaml_mod.load.assert_called_once_with("4b", quantize="int8", threads=4)
    vb._CASCADE_TENTADO = False  # pylint: disable=protected-access
    vb._CASCADE = None  # pylint: disable=protected-access


def test_vegaml_decide_cascade_observa_monitor_uma_unica_vez(monkeypatch: pytest.MonkeyPatch) -> None:
    from unittest.mock import MagicMock, patch

    import llm.vegaml_bridge as vb

    monkeypatch.setenv("CHICO_VEGAML_LOCAL", "1")
    monkeypatch.setenv("CHICO_VEGAML_CASCADE", "1")
    fake_cascade = MagicMock()
    fake_cascade.decide.return_value = {
        "answers": {"acao": {"type": "choice", "choice": "gerar", "confidence": 0.9}},
        "unsettled": [],
        "latency_ms": 15.0,
        "n_tokens": 10,
    }
    with (
        patch.object(vb, "ensure_vegaml_fit"),
        patch.object(vb, "get_vega", return_value=MagicMock()),
        patch.object(vb, "get_calibration", return_value=None),
        patch.object(vb, "_get_cascade", return_value=fake_cascade),
        patch.object(vb, "observe_vegaml_result") as mock_obs,
    ):
        out = vb.vegaml_decide("estado", _questions())

    assert out is not None
    assert mock_obs.call_count == 1


def test_vegaml_provenia_reflete_model_used_no_engine_id() -> None:
    from llm.vegaml_bridge import vegaml_provenia

    prov = vegaml_provenia("vegaml-cascade", 12.5, 40)
    assert prov.engine_id == "vegaml-cascade"
    assert prov.model_used == "vegaml-cascade"
    assert "local-reader=vegaml-cascade" in prov.limitations
