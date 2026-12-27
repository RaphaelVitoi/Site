"""Testes do adaptador System-1 da Laya (llm/laya_bridge.py).

Cobrem: (1) a classificacao zero-download real de laya vs. o contrato README
(en -> english/latin; devanagari/han -> multilingual/non-latin), (2) provenia
sempre presente, (3) fallback HeuristicRouter quando laya e indisponivel,
(4) entradas negativas (None/""), (5) determinismo, (6) serializacao.
"""

from __future__ import annotations

import json

import pytest

from llm.laya_bridge import (
    FAMILIA_MODELO_POR_LAYA,
    LayaIntent,
    LayaPrediction,
    LayaRouter,
    classificar_intencao,
    compor_advisory_s1,
)

LAYA_DISP = LayaRouter.disponivel()


@pytest.mark.skipif(not LAYA_DISP, reason="laya nao disponivel neste ambiente")
class TestLayaReal:
    def test_route_ingles_verificado(self):
        # Saida verificada via REPL: model=english, script=latin, non_latin=0.0
        i = classificar_intencao("This is a deployment error with the server")
        assert i.idioma == "english"
        assert i.script == "latin"
        assert i.is_english is True
        assert i.nao_latin_fraction_pct == 0.0
        assert i.modelo_sugerido == "small-english"
        assert i.provenia.fallback_used is False
        assert i.provenia.weights_loaded is False
        assert i.provenia.engine_id == "laya-s1"

    def test_route_multilingual_devanagari(self):
        # Saida verificada: model=multilingual, script=devanagari, non_latin=1.0
        i = classificar_intencao(
            "\u0928\u092e\u0938\u094d\u0924\u0947 \u092e\u093e\u0930\u094d\u0915\u0947\u091f \u0938\u0947\u0935\u093e \u0905\u0938\u094d\u0924\u093f"
        )
        assert i.idioma == "multilingual"
        assert i.script == "devanagari"
        assert i.is_english is False
        assert i.nao_latin_fraction_pct == pytest.approx(100.0)
        assert i.modelo_sugerido == "multilingual"

    def test_route_multilingual_han(self):
        i = classificar_intencao("\u4e0b\u4e00\u6b65\u5b9e\u65bd\u8ba1\u5212\u5b9e\u65bd")
        assert i.idioma == "multilingual"
        assert i.script == "han"
        assert i.is_english is False
        assert i.nao_latin_fraction_pct == pytest.approx(100.0)


class TestProvenia:
    def test_provenia_sempre_presente(self):
        i = classificar_intencao("Hello world deployment error")
        for attr in (
            "engine_id",
            "implementation_level",
            "runtime_used",
            "model_used",
            "intended_model",
            "weights_loaded",
            "fallback_used",
            "assumptions",
            "limitations",
            "units",
        ):
            assert getattr(i.provenia, attr) is not None
        assert i.provenia.engine_id in ("laya-s1", "heuristic-script-detector")


class TestFallback:
    def test_fallback_heuristico_quando_laya_indisponivel(self, monkeypatch):
        # Forca o caminho fallback (sem tocar torch).
        monkeypatch.setattr(LayaRouter, "_router", None)
        monkeypatch.setattr(LayaRouter, "_tentado", True)
        i = classificar_intencao("Hello world deployment error")
        assert i.provenia.fallback_used is True
        assert i.provenia.engine_id == "heuristic-script-detector"
        assert i.idioma == "english"
        assert i.script == "latin"
        assert i.is_english is True

    def test_fallback_detecta_non_latin(self, monkeypatch):
        monkeypatch.setattr(LayaRouter, "_router", None)
        monkeypatch.setattr(LayaRouter, "_tentado", True)
        i = classificar_intencao("\u0928\u092e\u0938\u094d\u0924\u0947")
        assert i.idioma == "multilingual"
        assert i.is_english is False
        assert i.nao_latin_fraction_pct == pytest.approx(100.0)


class TestNegativo:
    def test_entrada_none_nao_quebra(self):
        i = classificar_intencao(None)  # type: ignore[arg-type]
        assert isinstance(i, LayaIntent)
        assert i.provenia.fallback_used is True

    def test_entrada_vazia_nao_quebra(self):
        i = classificar_intencao("")
        assert isinstance(i, LayaIntent)
        # HeuristicRouter sem texto: nao_latin 0.0, is_english False -> multilingual
        assert i.nao_latin_fraction_pct == 0.0


class TestDeterminismo:
    def test_mesma_entrada_mesma_saida(self):
        a = classificar_intencao("Hello world deployment error")
        b = classificar_intencao("Hello world deployment error")
        assert a.idioma == b.idioma
        assert a.script == b.script
        assert a.modelo_sugerido == b.modelo_sugerido
        assert a.provenia.fallback_used == b.provenia.fallback_used


class TestSerializacao:
    def test_metadados_s1_json_serializavel(self):
        i = classificar_intencao("Hello world deployment error")
        meta = i.metadados_s1()
        assert set(meta) >= {
            "idioma",
            "script",
            "is_english",
            "modelo_sugerido",
            "nao_latin_fraction_pct",
            "reason",
            "provenia",
        }
        # json.dumps nao pode serializar dataclasses aninhados -> verifica a pista:
        assert isinstance(meta["provenia"], dict)
        json.dumps(meta)  # nao deve levantar

    def test_compoe_sinal_system1_sem_repetir_ou_ecoar_entrada(self):
        prompt = "segredo que nao deve ser repetido"
        composed, metadata = compor_advisory_s1("Use evidence.", prompt)
        assert metadata is not None
        assert "System-1 advisory" in composed
        assert "weights_loaded=False" in composed or "weights_loaded=True" in composed
        assert prompt not in composed

        repeated, repeated_metadata = compor_advisory_s1(composed, prompt)
        assert repeated == composed
        assert repeated_metadata is None

    def test_advisory_vazio_nao_altera_prompt(self):
        prompt, metadata = compor_advisory_s1("Use evidence.", "")
        assert prompt == "Use evidence."
        assert metadata is None


class TestFamiliaModelo:
    def test_mapeamento_verificado(self):
        assert FAMILIA_MODELO_POR_LAYA["english"] == "small-english"
        assert FAMILIA_MODELO_POR_LAYA["multilingual"] == "multilingual"
        assert FAMILIA_MODELO_POR_LAYA["typed-decisions"] == "multilingual"


class TestLayaMultilingualSOTA:
    """Valida as capacidades avancadas da Laya Multilingual."""

    def test_canonical_model_eh_multilingual(self):
        from llm.laya_bridge import CANONICAL_LAYA_MODEL, CANONICAL_LAYA_REPO

        assert CANONICAL_LAYA_MODEL == "multilingual"
        assert CANONICAL_LAYA_REPO == "convaiinnovations/laya-multilingual"

    def test_poker_presets_estruturados(self):
        from llm.laya_bridge import LAYA_POKER_PRESETS

        assert "street_triage" in LAYA_POKER_PRESETS
        assert "icm_pressure" in LAYA_POKER_PRESETS
        st = LAYA_POKER_PRESETS["street_triage"]
        assert st["board_texture"]["type"] == "choice"
        assert st["bubble_danger"]["type"] == "noul"

    def test_predict_batch_executa_sem_falhar(self):
        from llm.laya_bridge import predict_batch

        requests = [
            {"state": "Hero bet 20BB on dry board"},
            {"state": "Villain all-in shove on bubble"},
        ]
        res = predict_batch(requests, batch_size=2)
        assert len(res) == 2
        for pred in res:
            assert pred.provenia is not None
            assert pred.model_used == "multilingual"

    def test_ruin_priority_from_laya_prediction_calibrado(self):
        from llm.laya_bridge import (
            LayaPrediction,
            Provenia,
            ruin_priority_from_laya_prediction,
        )

        p = Provenia(
            engine_id="test",
            implementation_level="primitive",
            runtime_used="test",
            model_used="multilingual",
            intended_model="multilingual",
            weights_loaded=False,
            fallback_used=True,
            assumptions=[],
            limitations=[],
            units=[],
        )
        # Noul alto = certeza alta de sobrevivencia (baixo risco) -> ruin_priority ~ 1.0
        pred_certa = LayaPrediction(
            answers={},
            model_used="multilingual",
            device="cpu",
            n_tokens=10,
            latency_ms=1.0,
            noul=1.0,
            choice="simple",
            score=1.0,
            confidence=1.0,
            provenia=p,
        )
        assert ruin_priority_from_laya_prediction(pred_certa) == 1.0

        # Noul baixo = risco elevado de ruina -> ruin_priority infla ate 1.30
        pred_incerta = LayaPrediction(
            answers={},
            model_used="multilingual",
            device="cpu",
            n_tokens=10,
            latency_ms=1.0,
            noul=0.0,
            choice="complex",
            score=0.0,
            confidence=0.1,
            provenia=p,
        )
        assert ruin_priority_from_laya_prediction(pred_incerta) == 1.30

    def test_compor_advisory_respeita_kill_switch(self, monkeypatch):
        monkeypatch.setenv("CHICO_S1_LAYA", "0")
        prompt, meta = compor_advisory_s1("Base.", "Hero BTN AKo")
        assert prompt == "Base."
        assert meta is None

    def test_laya_predict_extrai_usage_real_e_encaminha_max_len(self, monkeypatch):
        from unittest.mock import MagicMock, patch

        from llm.laya_bridge import laya_predict

        monkeypatch.setenv("CHICO_LAYA_PREDICT_ALLOW_CPU", "1")
        captured: dict[str, object] = {}

        def _fake_predict(state, questions, model=None, max_len=None):
            captured["max_len"] = max_len
            return {
                "answers": {"guard": {"type": "noul", "noul": 0.12, "confidence": 0.9}},
                "usage": {"input_tokens": 37, "output_tokens": 5, "state_tokens": 9},
                "routing": {"model": model or "multilingual"},
            }

        fake_router = MagicMock()
        fake_router.predict = _fake_predict
        long_state = " ".join(["BTN"] * 420)
        with patch("llm.laya_bridge._obter_predict_router", return_value=fake_router):
            pred = laya_predict(long_state, model_override="multilingual")

        assert captured["max_len"] == 8192
        assert pred.n_tokens == 42
        assert pred.provenia.fallback_used is False

    def test_laya_predict_remote_cooldown_e_max_len(self, monkeypatch):
        from unittest.mock import MagicMock, patch

        from llm.laya_bridge import laya_predict_remote, reset_laya_service_circuit

        reset_laya_service_circuit()
        monkeypatch.setenv("CHICO_LAYA_SERVICE_COOLDOWN_S", "30")
        with patch("urllib.request.urlopen", side_effect=OSError("refused")) as mock_open:
            assert laya_predict_remote("Hero BTN AKo") is None
            # Segunda chamada dentro do cooldown pula socket
            assert laya_predict_remote("Hero BTN AKo") is None
            assert mock_open.call_count == 1

        reset_laya_service_circuit()
        fake_resp = MagicMock()
        fake_resp.read.return_value = json.dumps(
            {
                "status": "SUCCESS",
                "prediction": {
                    "answers": {},
                    "model_used": "multilingual",
                    "device": "cpu",
                    "n_tokens": 55,
                    "latency_ms": 90.0,
                    "noul": 0.2,
                    "choice": "simple",
                    "provenia": {"engine_id": "laya-s1-trained", "weights_loaded": True, "fallback_used": False},
                },
            }
        ).encode()
        fake_resp.__enter__.return_value = fake_resp
        long_state = " ".join(["fold"] * 420)
        with patch("urllib.request.urlopen", return_value=fake_resp) as mock_ok:
            pred = laya_predict_remote(long_state)
        assert pred is not None
        assert pred.n_tokens == 55
        req_sent = mock_ok.call_args.args[0]
        body = json.loads(req_sent.data.decode("utf-8"))
        assert body["max_len"] == 8192
        reset_laya_service_circuit()

    def test_laya_060_version_jev_confidence_and_shortlist(self):
        from packaging.version import Version

        from llm.laya_bridge import compute_jev_confidence, get_laya_version, laya_shortlist_choice

        ver = get_laya_version()
        assert Version(ver) >= Version("0.6.0")
        assert compute_jev_confidence([1.0, 0.0, 0.0]) >= 0.99
        assert compute_jev_confidence([0.33, 0.33, 0.34]) < 0.2

        res = laya_shortlist_choice(
            "check nash icm bubble equity",
            {
                "icm_solver": "Compute nash icm bubble equity pressure",
                "css_fix": "Adjust padding in footer component",
            },
            top_k=1,
        )
        assert res["selected"] == "icm_solver"
        assert res["provenia"] is not None

    def test_jev_confidence_usa_formula_laya_060(self):
        from llm.laya_bridge import compute_jev_confidence

        # Jev choice (laya 0.6.0): (max(p) - 1/n) / (1 - 1/n).
        # [0.6, 0.4] -> 0.2 exato; o fallback Shannon daria ~0.029049,
        # entao assertar 0.2 prova que o caminho laya 0.6.0 executa.
        assert compute_jev_confidence([0.6, 0.4]) == pytest.approx(0.2)
        assert compute_jev_confidence([0.9, 0.1]) == pytest.approx(0.8)

    def test_shortlist_usa_embedding_laya_060_quando_snapshot_e_cpu_autorizado(self, monkeypatch):
        from unittest.mock import MagicMock, patch

        import numpy as np

        from llm.laya_bridge import laya_shortlist_choice

        def _fake_embed_fn(texts):
            rows = []
            for text in texts:
                lowered = str(text).lower()
                if "nash" in lowered or "icm" in lowered or "bubble" in lowered or "equity" in lowered:
                    rows.append([1.0, 0.0])
                else:
                    rows.append([0.0, 1.0])
            return np.array(rows, dtype=np.float32)

        fake_router = MagicMock()
        fake_router.load.return_value = object()
        monkeypatch.setattr("laya.embed_fn_from_agent", lambda agent: _fake_embed_fn)

        with (
            patch("llm.laya_bridge._has_cached_laya_snapshot", return_value=True),
            patch("llm.laya_bridge._obter_predict_router", return_value=fake_router),
        ):
            res = laya_shortlist_choice(
                "check nash icm bubble equity",
                {
                    "css_fix": "Adjust padding in footer component",
                    "icm_solver": "Compute nash icm bubble equity pressure",
                },
                top_k=1,
                allow_cpu_failover=True,
            )

        assert res["selected"] == "icm_solver"
        assert res["shortlist"] == [
            {
                "key": "icm_solver",
                "description": "Compute nash icm bubble equity pressure",
                "score": pytest.approx(1.0),
            }
        ]
        assert res["provenia"].engine_id == "laya-s1-shortlist"
        assert res["provenia"].fallback_used is False
        assert res["provenia"].weights_loaded is True


class TestLaya057Upgrade:
    """Upgrade laya 0.5.7: flags conformais vegaml, teto de choice e workaround noul."""

    @staticmethod
    def _pred_com_answers(answers: dict) -> LayaPrediction:
        from llm.laya_bridge import Provenia

        return LayaPrediction(
            answers={"answers": answers},
            model_used="multilingual",
            device="cpu",
            n_tokens=0,
            latency_ms=1.0,
            noul=None,
            choice=None,
            score=None,
            confidence=None,
            provenia=Provenia(
                engine_id="test",
                implementation_level="trained-model",
                runtime_used="test",
                model_used="multilingual",
                intended_model="multilingual",
                weights_loaded=True,
                fallback_used=False,
                assumptions=[],
                limitations=[],
                units=[],
            ),
        )

    def test_gate_conformal_unbound_e_abstain_disparam(self):
        from llm.laya_bridge import has_abstained_or_low_confidence

        pred_unbound = self._pred_com_answers({"q": {"type": "choice", "choice": "a", "unbound": True}})
        pred_abstain = self._pred_com_answers({"q": {"type": "noul", "noul": 0.5, "abstain": True}})
        pred_ok = self._pred_com_answers({"q": {"type": "noul", "noul": 0.9, "confidence": 0.9}})
        assert has_abstained_or_low_confidence(pred_unbound) is True
        assert has_abstained_or_low_confidence(pred_abstain) is True
        assert has_abstained_or_low_confidence(pred_ok, min_confidence=0.5) is False

    def test_choice_overflow_qids_respeita_teto(self):
        from llm.laya_bridge import LAYA_MAX_CHOICE_OPTIONS, laya_choice_overflow_qids

        qs = {
            "ok": {"type": "choice", "criteria": {"a": "x", "b": "y"}},
            "big": {
                "type": "choice",
                "criteria": {f"op{i}": f"Opcao {i}" for i in range(LAYA_MAX_CHOICE_OPTIONS + 1)},
            },
            "noul_q": {"type": "noul", "instructions": "?"},
        }
        assert laya_choice_overflow_qids(qs) == ["big"]
        assert laya_choice_overflow_qids(None) == []
        assert laya_choice_overflow_qids({"noul_q": {"type": "noul"}}) == []

    def test_noul_as_binary_choice_usa_chaves_neutras(self):
        from llm.laya_bridge import noul_as_binary_choice

        qs = {
            "risco": {
                "type": "noul",
                "instructions": "Ha risco de eliminacao?",
                "criteria": {"true": "Risco real e iminente.", "false": "Stack folgado."},
            }
        }
        out = noul_as_binary_choice(qs, "risco")
        assert out["risco"]["type"] == "choice"
        assert out["risco"]["criteria"] == {"A": "Risco real e iminente.", "B": "Stack folgado."}
        assert out["risco"]["instructions"] == "Ha risco de eliminacao?"
        assert qs["risco"]["type"] == "noul"  # original nao mutado
        # qid inexistente ou tipo errado: copia inalterada
        assert noul_as_binary_choice(qs, "fantasma")["risco"]["type"] == "noul"
