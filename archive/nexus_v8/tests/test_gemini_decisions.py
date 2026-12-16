"""Testes hermeticos para llm/gemini_decisions.py (Gemini Decisions + cascata Laya)."""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any
from unittest.mock import MagicMock, patch

import pytest

from llm.gemini_decisions import (
    DecisionResult,
    GeminiDecisionsClient,
    decide,
    decide_s1,
    is_multimodal_input,
    normalize_questions,
)
from llm.laya_bridge import (
    LayaPrediction,
    Provenia,
    get_laya_multilingual_revision,
    has_abstained_or_low_confidence,
    laya_multilingual_failover,
)


def _pergunta_basica() -> dict[str, dict[str, Any]]:
    return {
        "eh_design_system": {
            "type": "noul",
            "instructions": "O pedido e uma operacao de design system?",
        },
        "acao": {
            "type": "choice",
            "instructions": "Qual acao no Stitch?",
            "criteria": {"gerar": "nova tela", "editar": "editar existente", "handoff": "exportar"},
        },
    }


def _resposta_fake_gemini(questions: dict[str, Any]) -> MagicMock:
    """Monta resposta no shape do SDK (answers/usage pydantic-like)."""
    resp = MagicMock()
    answers: dict[str, Any] = {}
    for qid, spec in questions.items():
        qtype = spec["type"]
        if qtype == "noul":
            answers[qid] = {"type": "noul", "noul": 0.82, "confidence": 0.9}
        elif qtype == "choice":
            answers[qid] = {
                "type": "choice",
                "choice": "gerar",
                "probabilities": {"gerar": 0.7, "editar": 0.2, "handoff": 0.1},
                "confidence": 0.85,
            }
        else:
            answers[qid] = {
                "type": "score",
                "score": 3.0,
                "legend": {"0": "baixo", "4": "alto"},
                "probabilities": {"3": 0.8},
                "confidence": 0.7,
            }
    resp.answers = answers
    resp.usage = {"total_tokens": 123}
    return resp


# ---------------------------------------------------------------------------
# normalize_questions
# ---------------------------------------------------------------------------


def test_normalize_questions_formato_laya() -> None:
    norm = normalize_questions(_pergunta_basica())
    assert norm["eh_design_system"]["type"] == "noul"
    assert set(norm["acao"]["criteria"]) == {"gerar", "editar", "handoff"}


def test_normalize_questions_rejeita_tipo_desconhecido() -> None:
    with pytest.raises(ValueError, match="type invalido"):
        normalize_questions({"x": {"type": "ranking", "instructions": "..."}})


def test_normalize_questions_choice_exige_2_a_255_opcoes() -> None:
    with pytest.raises(ValueError, match="choice"):
        normalize_questions({"x": {"type": "choice", "instructions": "...", "criteria": {"so": "uma"}}})


def test_normalize_questions_score_exige_lista() -> None:
    with pytest.raises(ValueError, match="score"):
        normalize_questions({"x": {"type": "score", "instructions": "...", "criteria": "rubrica"}})


def test_normalize_questions_vazio_rejeitado() -> None:
    with pytest.raises(ValueError, match="nao vazio"):
        normalize_questions({})


# ---------------------------------------------------------------------------
# is_multimodal_input
# ---------------------------------------------------------------------------


def test_is_multimodal_input_string_pura() -> None:
    assert is_multimodal_input("texto simples") is False


def test_is_multimodal_input_bloco_imagem() -> None:
    state = [{"type": "text", "text": "analise"}, {"type": "image", "uri": "gs://x.png"}]
    assert is_multimodal_input(state) is True


def test_is_multimodal_input_dict_textual_nao_e_nuvem() -> None:
    """Dicts de estado estruturados (sem marcador de midia) ficam no caminho Laya."""
    assert is_multimodal_input({"pot": 1200, "street": "flop", "hero": "BTN"}) is False
    assert is_multimodal_input({"text": "crie uma tela de login"}) is False
    assert is_multimodal_input({"parts": [{"text": "somente texto"}]}) is False


def test_is_multimodal_input_dict_com_marcador_de_midia() -> None:
    assert is_multimodal_input({"type": "image", "uri": "gs://x.png"}) is True
    assert is_multimodal_input({"parts": [{"inline_data": {"mime_type": "image/png"}}]}) is True
    assert is_multimodal_input({"mime_type": "application/pdf", "data": "..."}) is True


# ---------------------------------------------------------------------------
# GeminiDecisionsClient
# ---------------------------------------------------------------------------


def test_client_nao_configurado_levanta() -> None:
    with patch.dict("os.environ", {}, clear=True):
        cli = GeminiDecisionsClient(api_key="")
        assert not cli.is_configured
        pergunta = _pergunta_basica()
        with pytest.raises(ValueError, match="nao configurado"):
            cli.create("estado", pergunta)


def test_client_decide_normaliza_resposta() -> None:
    cli = GeminiDecisionsClient(api_key="fake")
    fake_resp = _resposta_fake_gemini(_pergunta_basica())
    with patch.object(cli, "create", return_value=fake_resp):
        result = decide("pedido de tela de dashboard", _pergunta_basica(), client=cli)

    assert isinstance(result, DecisionResult)
    assert result.engine == "gemini-decision-1"
    assert result.n_tokens == 123
    resp_design = result.answer("eh_design_system")
    resp_acao = result.answer("acao")
    assert resp_design is not None
    assert resp_acao is not None
    assert resp_design["noul"] == pytest.approx(0.82)
    assert resp_acao["choice"] == "gerar"
    assert result.provenia.engine_id == "gemini-decision-1"
    assert result.provenia.fallback_used is False


def test_client_create_usa_api_v1beta() -> None:
    cli = GeminiDecisionsClient(api_key="fake")
    fake_genai_client = MagicMock()
    fake_decisions = MagicMock()
    fake_decisions.create.return_value = MagicMock()
    fake_genai_client.decisions = fake_decisions

    with patch("google.genai.Client", return_value=fake_genai_client) as mock_ctor:
        cli.create("estado", _pergunta_basica())

    _, ctor_kwargs = mock_ctor.call_args
    assert ctor_kwargs["http_options"] == {"api_version": "v1beta"}
    _, kwargs = fake_decisions.create.call_args
    assert kwargs["model"] == "gemini-decision-1"
    assert "input" in kwargs
    assert "questions" in kwargs


# ---------------------------------------------------------------------------
# decide_s1 -- cascata Laya -> Gemini
# ---------------------------------------------------------------------------


def _predicao_laya_treinada() -> LayaPrediction:
    return LayaPrediction(
        answers={"acao": {"choice": "gerar", "confidence": 0.7}},
        model_used="convaiinnovations/laya-multilingual",
        device="cpu",
        n_tokens=0,
        latency_ms=12.0,
        noul=0.8,
        choice="gerar",
        score=None,
        confidence=0.7,
        provenia=Provenia(
            engine_id="laya-s1-trained",
            implementation_level="trained-model",
            runtime_used="onnx",
            model_used="convaiinnovations/laya-multilingual",
            intended_model="convaiinnovations/laya-multilingual",
            weights_loaded=True,
            fallback_used=False,
            assumptions=["cpu-ok"],
            limitations=[],
            units=["ms"],
        ),
    )


def _predicao_laya_fallback() -> LayaPrediction:
    pred = _predicao_laya_treinada()
    pred.provenia = Provenia(
        engine_id="laya-s1-heuristic",
        implementation_level="heuristic",
        runtime_used="regex",
        model_used="",
        intended_model="convaiinnovations/laya-multilingual",
        weights_loaded=False,
        fallback_used=True,
        assumptions=["cpu-gated"],
        limitations=["no-checkpoint"],
        units=[],
    )
    return pred


def test_decide_s1_laya_treinada_vence() -> None:
    cli = GeminiDecisionsClient(api_key="")  # sem nuvem
    with patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_treinada()):
        result = decide_s1("crie uma tela de login", _pergunta_basica(), client=cli)
    assert result.engine == "laya-s1-trained"
    acao = result.answer("acao")
    assert acao is not None
    assert acao["choice"] == "gerar"
    assert result.provenia.fallback_used is False


def _duas_perguntas_noul() -> dict[str, dict[str, Any]]:
    return {
        "q1": {"type": "noul", "instructions": "Primeira afirmacao e verdadeira?"},
        "q2": {"type": "noul", "instructions": "Segunda afirmacao e verdadeira?"},
    }


def test_decide_s1_laya_ambiguo_escalona_para_nuvem() -> None:
    """Duas perguntas noul: o agregado da Laya e ambiguo -> escala p/ Decisions API."""
    cli = GeminiDecisionsClient(api_key="fake")
    fake_resp = _resposta_fake_gemini(_duas_perguntas_noul())
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_treinada()),
        patch.object(cli, "create", return_value=fake_resp) as mock_create,
    ):
        result = decide_s1("texto", _duas_perguntas_noul(), client=cli)
    mock_create.assert_called_once()
    assert result.engine == "gemini-decision-1"
    assert result.answer("q1") is not None
    assert result.answer("q2") is not None


def test_decide_s1_laya_ambiguo_sem_nuvem_levanta() -> None:
    """Sem nuvem e sem answers completas, decide_s1 falha em vez de inventar."""
    cli = GeminiDecisionsClient(api_key="")
    perguntas = _duas_perguntas_noul()
    with patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_treinada()):
        with pytest.raises(RuntimeError, match="sem respostas"):
            decide_s1("texto", perguntas, client=cli)


def test_decide_s1_laya_fallback_escalona_para_nuvem() -> None:
    cli = GeminiDecisionsClient(api_key="fake")
    fake_resp = _resposta_fake_gemini(_pergunta_basica())
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_fallback()),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None),
        patch.object(cli, "create", return_value=fake_resp),
    ):
        result = decide_s1("crie uma tela de login", _pergunta_basica(), client=cli)
    assert result.engine == "gemini-decision-1"
    acao = result.answer("acao")
    assert acao is not None
    assert acao["choice"] == "gerar"


def test_decide_s1_sem_nuvem_devolve_fallback_honesto() -> None:
    cli = GeminiDecisionsClient(api_key="")
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_fallback()),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None),
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli)
    assert result.engine == "laya-s1-fallback"
    assert result.provenia.fallback_used is True


def test_decide_s1_fallback_incompleto_sem_nuvem_levanta() -> None:
    """Fallback heuristico sem nuvem e com answers ambiguas nao vira decisao."""
    cli = GeminiDecisionsClient(api_key="")
    perguntas = _duas_perguntas_noul()
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_fallback()),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None),
    ):
        with pytest.raises(RuntimeError, match="sem respostas"):
            decide_s1("texto", perguntas, client=cli)


def test_resolve_api_keys_nao_recarrega_quando_tudo_bloqueado() -> None:
    """Todas as chaves em cooldown/revogacao: _resolve_api_keys devolve []
    sem reload -- reload reconstruiria os estados e apagaria os bloqueios."""
    from llm.decision_pool import DecisionPoolManager
    from llm.gemini_decisions import _resolve_api_keys

    env = {
        "DECISION_API_1": "k" * 30 + "-aaa",
        "GEMINI_API_KEY": "g" * 30 + "-ggg",
    }
    with patch.dict("os.environ", env, clear=True):
        pool = DecisionPoolManager(read_registry=False)
    for key in (env["DECISION_API_1"], env["GEMINI_API_KEY"]):
        pool.mark_failure(key, status_code=401)
    with (
        patch("llm.gemini_decisions._load_env_once"),
        patch("llm.gemini_decisions.decision_pool_manager", pool),
        patch.object(pool, "reload", wraps=pool.reload) as reload_spy,
    ):
        keys = _resolve_api_keys()
    assert keys == []
    reload_spy.assert_not_called()
    assert pool.iter_candidate_keys() == []  # bloqueios preservados


def test_decide_s1_multimodal_vai_direto_a_nuvem() -> None:
    cli = GeminiDecisionsClient(api_key="fake")
    state = [{"type": "text", "text": "avaliar"}, {"type": "image", "uri": "gs://x.png"}]
    fake_resp = _resposta_fake_gemini(_pergunta_basica())
    with (
        patch("llm.gemini_decisions.laya_predict") as mock_laya,
        patch.object(cli, "create", return_value=fake_resp),
    ):
        result = decide_s1(state, _pergunta_basica(), client=cli)
    mock_laya.assert_not_called()
    assert result.engine == "gemini-decision-1"


def test_decide_s1_laya_explode_e_nuvem_configurada() -> None:
    cli = GeminiDecisionsClient(api_key="fake")
    fake_resp = _resposta_fake_gemini(_pergunta_basica())
    with (
        patch("llm.gemini_decisions.laya_predict", side_effect=RuntimeError("torch off")),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None),
        patch.object(cli, "create", return_value=fake_resp),
    ):
        result = decide_s1("texto", _pergunta_basica(), client=cli)
    assert result.engine == "gemini-decision-1"


def test_decide_s1_sem_motor_nenhum_levanta() -> None:
    cli = GeminiDecisionsClient(api_key="")
    pergunta = _pergunta_basica()
    with (
        patch("llm.gemini_decisions.laya_predict", side_effect=RuntimeError("off")),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None),
    ):
        with pytest.raises(RuntimeError, match="Nenhum motor"):
            decide_s1("texto", pergunta, client=cli)


def test_decide_s1_normaliza_questions_no_topo() -> None:
    """Formato invalido falha antes de qualquer motor ser acionado."""
    cli = GeminiDecisionsClient(api_key="")
    with (
        patch("llm.gemini_decisions.laya_predict") as mock_laya,
        patch("llm.gemini_decisions.laya_predict_remote") as mock_remote,
    ):
        with pytest.raises(ValueError, match="type invalido"):
            decide_s1("texto", {"x": {"type": "ranking", "instructions": "..."}}, client=cli)
    mock_laya.assert_not_called()
    mock_remote.assert_not_called()


def test_decide_s1_microservico_assume_quando_in_process_fallback() -> None:
    """In-process em fallback -> microservico :8192 com pesos quentes decide."""
    cli = GeminiDecisionsClient(api_key="")
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_fallback()),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=_predicao_laya_treinada()),
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli)
    assert result.engine == "laya-s1-trained"
    assert result.provenia.fallback_used is False


def test_decide_s1_microservico_fallback_tambem_escalona() -> None:
    """Microservico tambem em fallback -> mesma semantica de antes (nuvem/fallback)."""
    cli = GeminiDecisionsClient(api_key="")
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_fallback()),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=_predicao_laya_fallback()),
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli)
    assert result.engine == "laya-s1-fallback"
    assert result.provenia.fallback_used is True


def test_decide_s1_in_process_treinado_nao_consulta_microservico() -> None:
    """Fast path local preservado: predicao treinada in-process nao paga HTTP."""
    cli = GeminiDecisionsClient(api_key="")
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_treinada()),
        patch("llm.gemini_decisions.laya_predict_remote") as mock_remote,
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli)
    mock_remote.assert_not_called()
    assert result.engine == "laya-s1-trained"


def test_decide_s1_prefer_service_nao_duplica_sonda_quando_offline(monkeypatch: pytest.MonkeyPatch) -> None:
    """Com CHICO_LAYA_PREFER_SERVICE=1 e :8192 offline, nao sonda HTTP duas vezes."""
    monkeypatch.setenv("CHICO_LAYA_PREFER_SERVICE", "1")
    cli = GeminiDecisionsClient(api_key="")
    with (
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None) as mock_remote,
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_fallback()),
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli)
    assert mock_remote.call_count == 1
    assert result.engine == "laya-s1-fallback"


# ---------------------------------------------------------------------------
# Failover bidirecional Gemini Decision 1 <-> laya-multilingual (0.4.32)
# ---------------------------------------------------------------------------


def test_decide_s1_prefer_cloud_falha_faz_failover_para_laya_multilingual() -> None:
    """prefer_cloud=True: se Gemini Decision 1 falha (503), degrada para laya-multilingual."""
    cli = GeminiDecisionsClient(api_key="fake")
    with (
        patch.object(cli, "create", side_effect=RuntimeError("503 Unavailable")),
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_treinada()),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None),
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli, prefer_cloud=True)
    assert result.engine == "laya-s1-trained"
    assert result.provenia.fallback_used is True
    assert "failover-from-gemini-decision-1" in result.provenia.assumptions
    acao = result.answer("acao")
    assert acao is not None
    assert acao["choice"] == "gerar"


def test_decide_s1_escalonamento_nuvem_falha_degrada_para_laya_fallback() -> None:
    """Laya em fallback escalona para Gemini; se 429 Quota falha, devolve laya-s1-fallback."""
    cli = GeminiDecisionsClient(api_key="fake")
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_fallback()),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None),
        patch.object(cli, "create", side_effect=RuntimeError("429 Quota")),
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli)
    assert result.engine == "laya-s1-fallback"
    assert result.provenia.fallback_used is True
    assert "failover-from-gemini-decision-1" in result.provenia.assumptions


def test_decide_s1_min_confidence_abaixo_escalona_para_nuvem() -> None:
    """Predicao Laya treinada com confidence=0.55 < min_confidence=0.80 escalona para nuvem."""
    cli = GeminiDecisionsClient(api_key="fake")
    pred = _predicao_laya_treinada()
    pred.confidence = 0.55
    pred.answers = {"acao": {"choice": "gerar", "confidence": 0.55}}
    fake_resp = _resposta_fake_gemini(_pergunta_basica())
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=pred),
        patch.object(cli, "create", return_value=fake_resp) as mock_create,
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli, min_confidence=0.80)
    mock_create.assert_called_once()
    assert result.engine == "gemini-decision-1"


def test_decide_s1_min_confidence_abaixo_e_nuvem_falha_mantem_laya() -> None:
    """Se gate min_confidence escalona e a nuvem falha, faz failover de volta a laya-s1-trained."""
    cli = GeminiDecisionsClient(api_key="fake")
    pred = _predicao_laya_treinada()
    pred.confidence = 0.55
    pred.answers = {"acao": {"choice": "gerar", "confidence": 0.55}}
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=pred),
        patch.object(cli, "create", side_effect=RuntimeError("503 Unavailable")),
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli, min_confidence=0.80)
    assert result.engine == "laya-s1-trained"
    assert result.provenia.fallback_used is True
    assert "failover-from-gemini-decision-1" in result.provenia.assumptions


def test_laya_0_4_32_revision_e_failover_helper() -> None:
    """Valida revisao pinned 0.4.32, deteccao de abstencao e laya_multilingual_failover."""
    assert get_laya_multilingual_revision() == "e4e9ddf21a7b1903b7acffd8814ad4307bf63a67"

    pred_abstained = _predicao_laya_treinada()
    pred_abstained.answers = {"acao": {"choice": None, "gate": "abstained", "confidence": 0.4}}
    assert has_abstained_or_low_confidence(pred_abstained) is True

    pred_ok = _predicao_laya_treinada()
    pred_ok.confidence = 0.9
    pred_ok.answers = {"acao": {"choice": "gerar", "gate": "passed", "confidence": 0.9}}
    assert has_abstained_or_low_confidence(pred_ok, min_confidence=0.80) is False
    assert has_abstained_or_low_confidence(pred_ok, min_confidence=0.95) is True

    with (
        patch("llm.laya_bridge.laya_predict_remote", return_value=None),
        patch("llm.laya_bridge.laya_predict", return_value=pred_ok) as mock_laya,
    ):
        res = laya_multilingual_failover("estado", _pergunta_basica(), allow_cpu_weights=True)
    mock_laya.assert_called_once()
    assert "laya-multilingual-failover-active" in res.provenia.assumptions
    assert res.choice == "gerar"


def test_laya_answer_preserva_probabilities_e_answer_confidence() -> None:
    """Normalizacao Laya->DecisionResult preserva probabilities e answer_confidence sem descarte."""
    from llm.gemini_decisions import _answer_from_laya  # noqa: PLC0415

    ans = _answer_from_laya(
        {
            "type": "choice",
            "choice": "wet",
            "confidence": 0.34,
            "answer_confidence": 0.68,
            "probabilities": {"dry": 0.22, "wet": 0.68, "monotone": 0.10},
        },
        "choice",
    )
    assert ans["choice"] == "wet"
    assert ans["answer_confidence"] == pytest.approx(0.68)
    assert ans["probabilities"] == {"dry": 0.22, "wet": 0.68, "monotone": 0.10}


def test_decide_control_plane_single_pass_e_circuit_breaker() -> None:
    """Control plane empacota 4 perguntas tipadas e aplica circuit breaker por confianca."""
    from llm.gemini_decisions import CONTROL_PLANE_S1_QUESTIONS, decide_control_plane  # noqa: PLC0415

    assert set(CONTROL_PLANE_S1_QUESTIONS) == {
        "route_tier",
        "thinking_effort",
        "needs_long_decode",
        "complexity_score",
    }
    cli = GeminiDecisionsClient(api_key="fake")
    resp_high = SimpleNamespace(
        prompt_feedback=None,
        usage=SimpleNamespace(total_tokens=200),
        answers={
            "route_tier": {
                "type": "choice",
                "choice": "frontier_neon",
                "confidence": 0.91,
                "probabilities": {"frontier_neon": 0.91},
            },
            "thinking_effort": {
                "type": "choice",
                "choice": "xhigh",
                "confidence": 0.88,
                "probabilities": {"xhigh": 0.88},
            },
            "needs_long_decode": {"type": "noul", "noul": 0.82, "confidence": 0.82},
            "complexity_score": {"type": "score", "score": 2.8, "confidence": 0.90, "legend": {}, "probabilities": {}},
        },
    )
    with patch.object(cli, "create", return_value=resp_high):
        out_high = decide_control_plane("Provar teorema PMev", prefer_cloud=True, client=cli)
    assert out_high["route_tier"] == "frontier_neon"
    assert out_high["thinking_effort"] == "xhigh"
    assert out_high["needs_long_decode"] is True
    assert out_high["circuit_action"] == "execute_direct"

    resp_low = SimpleNamespace(
        prompt_feedback=None,
        usage=SimpleNamespace(total_tokens=200),
        answers={
            "route_tier": {
                "type": "choice",
                "choice": "fast_worker",
                "confidence": 0.62,
                "probabilities": {"fast_worker": 0.62},
            },
            "thinking_effort": {
                "type": "choice",
                "choice": "high",
                "confidence": 0.65,
                "probabilities": {"high": 0.65},
            },
            "needs_long_decode": {"type": "noul", "noul": 0.12, "confidence": 0.88},
            "complexity_score": {"type": "score", "score": 1.1, "confidence": 0.70, "legend": {}, "probabilities": {}},
        },
    )
    with patch.object(cli, "create", return_value=resp_low):
        out_low = decide_control_plane("Tarefa ambigua", prefer_cloud=True, client=cli)
    assert out_low["circuit_action"] == "escalate_planner"


def _pergunta_choice_estourada() -> dict[str, dict[str, Any]]:
    """Choice com 25 opcoes: acima do teto pratico do head Laya (~20)."""
    return {
        "departamento": {
            "type": "choice",
            "instructions": "Qual equipe trata esta solicitacao?",
            "criteria": {f"eq{i}": f"Equipe de dominio {i}" for i in range(25)},
        }
    }


def test_decide_s1_choice_acima_do_teto_laya_vai_direto_a_nuvem() -> None:
    """Overflow de opcoes nao chama laya_predict: vai direto a Decisions API."""
    cli = GeminiDecisionsClient(api_key="fake")
    perguntas = _pergunta_choice_estourada()
    fake_resp = _resposta_fake_gemini(perguntas)
    with (
        patch("llm.gemini_decisions.laya_predict") as mock_laya,
        patch.object(cli, "create", return_value=fake_resp) as mock_create,
    ):
        result = decide_s1("texto", perguntas, client=cli)
    mock_create.assert_called_once()
    mock_laya.assert_not_called()
    assert result.engine == "gemini-decision-1"


def test_decide_s1_choice_overflow_sem_nuvem_segue_local() -> None:
    """Sem nuvem configurada, o caminho local Laya continua respondendo."""
    cli = GeminiDecisionsClient(api_key="")
    perguntas = _pergunta_choice_estourada()
    with patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_treinada()) as mock_laya:
        result = decide_s1("texto", perguntas, client=cli)
    mock_laya.assert_called()
    assert result.engine == "laya-s1-trained"


# ---------------------------------------------------------------------------
# Tier vegaml local (CHICO_VEGAML_LOCAL) na cascata decide_s1
# ---------------------------------------------------------------------------


def _vegaml_raw_respostas() -> dict[str, Any]:
    """Resultado cru de ``vegaml.Vega.decide`` cobrindo _pergunta_basica()."""
    return {
        "answers": {
            "eh_design_system": {
                "type": "boolean",
                "probs": {"False": 0.2, "True": 0.8},
                "confidence": 0.8,
                "boolean": 0.8,
            },
            "acao": {
                "type": "choice",
                "probs": {"gerar": 0.7, "editar": 0.2, "handoff": 0.1},
                "confidence": 0.7,
                "choice": "gerar",
            },
        },
        "latency_ms": 55.0,
        "n_tokens": 12,
    }


def test_decide_s1_laya_fallback_usa_tier_vegaml_antes_da_nuvem() -> None:
    """Laya em fallback + vegaml disponivel: tier conformal local responde sem pagar nuvem."""
    cli = GeminiDecisionsClient(api_key="fake")
    fake_resp = _resposta_fake_gemini(_pergunta_basica())
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_fallback()),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None),
        patch("llm.gemini_decisions.vegaml_decide", return_value=_vegaml_raw_respostas()),
        patch.object(cli, "create", return_value=fake_resp) as mock_create,
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli)
    mock_create.assert_not_called()
    assert result.engine == "vegaml-0.8b"
    acao = result.answer("acao")
    assert acao is not None
    assert acao["choice"] == "gerar"


def test_decide_s1_vegaml_indisponivel_cai_para_nuvem() -> None:
    """vegaml desligado/indisponivel (None): a cascata segue para a Decisions API."""
    cli = GeminiDecisionsClient(api_key="fake")
    fake_resp = _resposta_fake_gemini(_pergunta_basica())
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_fallback()),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None),
        patch("llm.gemini_decisions.vegaml_decide", return_value=None),
        patch.object(cli, "create", return_value=fake_resp),
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli)
    assert result.engine == "gemini-decision-1"


def test_decide_s1_vegaml_band_review_escalona_para_nuvem() -> None:
    """route='review' da banda vegaml + nuvem configurada: revisao humana = nuvem."""
    cli = GeminiDecisionsClient(api_key="fake")
    fake_resp = _resposta_fake_gemini(_pergunta_basica())
    raw = _vegaml_raw_respostas()
    raw["answers"]["acao"]["route"] = "review"
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_fallback()),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None),
        patch("llm.gemini_decisions.vegaml_decide", return_value=raw),
        patch.object(cli, "create", return_value=fake_resp),
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli)
    assert result.engine == "gemini-decision-1"


def test_decide_s1_vegaml_band_review_sem_nuvem_mantem_resposta() -> None:
    """route='review' sem nuvem configurada: resposta vegaml permanece com flag honesta."""
    cli = GeminiDecisionsClient(api_key="")
    raw = _vegaml_raw_respostas()
    raw["answers"]["acao"]["route"] = "review"
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_fallback()),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None),
        patch("llm.gemini_decisions.vegaml_decide", return_value=raw),
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli)
    assert result.engine == "vegaml-0.8b"
    assert "band-review-no-cloud" in result.provenia.assumptions


def test_decide_s1_multimodal_vai_direto_a_gemini_sem_vegaml() -> None:
    """Input multimodal vai direto a Decisions API sem passar por Laya nem vegaml."""
    cli = GeminiDecisionsClient(api_key="fake")
    state = [{"type": "text", "text": "avaliar"}, {"type": "image", "uri": "gs://x.png"}]
    fake_resp = _resposta_fake_gemini(_pergunta_basica())
    with (
        patch("llm.gemini_decisions.laya_predict") as mock_laya,
        patch("llm.gemini_decisions.vegaml_decide") as mock_vegaml,
        patch.object(cli, "create", return_value=fake_resp) as mock_create,
    ):
        result = decide_s1(state, _pergunta_basica(), client=cli)
    mock_laya.assert_not_called()
    mock_vegaml.assert_not_called()
    mock_create.assert_called_once()
    assert result.engine == "gemini-decision-1"


def test_decide_s1_laya_baixa_confianca_tenta_vegaml_antes_da_nuvem() -> None:
    """Laya abaixo de min_confidence (ou abstained) tenta vegaml antes da Decisions API."""
    cli = GeminiDecisionsClient(api_key="fake")
    fake_resp = _resposta_fake_gemini(_pergunta_basica())
    pred_low = _predicao_laya_treinada()
    pred_low.confidence = 0.35
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=pred_low),
        patch("llm.gemini_decisions.vegaml_decide", return_value=_vegaml_raw_respostas()) as mock_vegaml,
        patch.object(cli, "create", return_value=fake_resp) as mock_create,
    ):
        result = decide_s1("texto ambiguo", _pergunta_basica(), client=cli, min_confidence=0.80)
    mock_vegaml.assert_called_once()
    mock_create.assert_not_called()
    assert result.engine == "vegaml-0.8b"


def test_decide_s1_band_review_tenta_vegaml_mesmo_sem_nuvem() -> None:
    """band_review_qids tenta vegaml local mesmo sem chave de nuvem configurada."""
    cli = GeminiDecisionsClient(api_key="")
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_treinada()),
        patch("llm.gemini_decisions.band_review_qids", return_value=["acao"]),
        patch("llm.gemini_decisions.vegaml_decide", return_value=_vegaml_raw_respostas()) as mock_vegaml,
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli)
    mock_vegaml.assert_called_once()
    assert result.engine == "vegaml-0.8b"


def test_decide_s1_failover_reutiliza_candidato_vegaml_sem_dupla_inferencia() -> None:
    """Quando vegaml retorna route=review e a nuvem falha, reutiliza sem reinferir."""
    cli = GeminiDecisionsClient(api_key="fake")
    raw = _vegaml_raw_respostas()
    raw["answers"]["acao"]["route"] = "review"
    with (
        patch("llm.gemini_decisions.laya_predict", return_value=_predicao_laya_fallback()),
        patch("llm.gemini_decisions.laya_predict_remote", return_value=None),
        patch("llm.gemini_decisions.vegaml_decide", return_value=raw) as mock_vegaml,
        patch.object(cli, "create", side_effect=RuntimeError("503 Unavailable")),
    ):
        result = decide_s1("crie uma tela", _pergunta_basica(), client=cli)
    assert mock_vegaml.call_count == 1
    assert result.engine == "vegaml-0.8b"
    assert result.provenia.fallback_used is True
    assert "failover-from-gemini-decision-1" in result.provenia.assumptions
