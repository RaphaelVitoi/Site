"""Testes da Fase 4: laya.predict() (full System-1 forward pass).

Cubrem:
  - Contrato LayaPrediction (campos obrigatorios, provenia Secao 4).
  - Fallback heuristico quando laya.Router.predict() falha (CPU host).
  - Presets LAYA_DEFAULT_QUESTIONS (3 tipos: noul, choice, score).
  - Paridade de ruin_priority: metadados_s1() -> ruin_priority_from_intencao().
  - Lazy import: torch NO carrega em import-level (Fase 0 invariant).
"""

import pytest

from llm.laya_bridge import (
    LAYA_DEFAULT_QUESTIONS,
    LayaIntent,
    LayaPrediction,
    LayaRouter,
    laya_predict,
    ruin_priority_from_intencao,
)


class TestLayaPredictionContract:
    """Valida o dataclass LayaPrediction e sua provenia Secao 4."""

    def test_prediction_tem_campos_obrigatorios(self):
        """LayaPrediction deve ter todos os campos do contrato do Teorema 1."""
        fields = {f.name for f in LayaPrediction.__dataclass_fields__.values()}  # pylint: disable=no-member
        obrigatorios = {
            "answers",
            "model_used",
            "device",
            "n_tokens",
            "latency_ms",
            "noul",
            "choice",
            "score",
            "provenia",
        }
        assert obrigatorios.issubset(fields), f"Campos faltando: {obrigatorios - fields}"

    def test_provenia_nivel_trained_model(self, monkeypatch: pytest.MonkeyPatch):
        """Valida contrato do pipeline trained-model com router injetado.

        Exercita laya_predict() -> _invoke_router_predict() -> _construir_trained_prediction()
        sem download de pesos; a homologacao com pesos reais em GPU pertence ao
        sidecar / homologar_laya_gpu.py.
        """
        monkeypatch.setenv("CHICO_LAYA_SERVICE_DISABLE", "1")
        monkeypatch.setenv("CHICO_LAYA_PREDICT_ALLOW_CPU", "1")
        monkeypatch.setenv("CHICO_FORCE_CPU_LAYA", "1")
        monkeypatch.delenv("CHICO_LAYA_SERVICE_URL", raising=False)
        monkeypatch.delenv("LAYA_SERVICE_URL", raising=False)

        class _FakePredictRouter:
            def predict(self, state, questions, *, model=None, max_len=None, **kwargs):
                del state, questions, max_len, kwargs
                return {
                    "answers": {
                        "guard": {"noul": 0.91, "confidence": 0.91},
                        "triage": {"choice": "simple", "confidence": 0.87},
                        "router": {"score": 0.25, "confidence": 0.84},
                    },
                    "routing": {"model": model or "laya-multilingual"},
                    "usage": {"total_tokens": 12},
                }

        monkeypatch.setattr("llm.laya_bridge._obter_predict_router", lambda: _FakePredictRouter())

        pred = laya_predict("Teste de prova simples em portugu\u00eas.")
        assert pred.provenia.engine_id == "laya-s1-trained"
        assert pred.provenia.implementation_level == "trained-model"
        assert pred.provenia.runtime_used.startswith("transformers+torch")
        assert pred.provenia.weights_loaded is True
        assert pred.provenia.fallback_used is False
        assert pred.noul == pytest.approx(0.91)
        assert pred.choice == "simple"
        assert pred.score == pytest.approx(0.25)
        assert pred.n_tokens == 12

    def test_provenia_fallback_primitive(self):
        """Fallback deve usar implementation_level='primitive' e fallback_used=True."""
        pred = laya_predict("Teste fallback portugues.")
        if pred.provenia.fallback_used:
            assert pred.provenia.implementation_level == "primitive"
            assert pred.provenia.engine_id == "laya-s1-predict-fallback"


class TestLayaPredictFallback:
    """No host CPU, laya.predict() caminha para HeuristicRouter."""

    @pytest.fixture(autouse=True)
    def force_cpu_fallback(self, monkeypatch):
        monkeypatch.setenv("CHICO_LAYA_PREDICT_ALLOW_CPU", "0")

    def test_retorna_laya_prediction_valida(self):
        """laya_predict() sempre retorna LayaPrediction, nunca levanta."""
        pred = laya_predict("Input de teste em portugues para fallback.")
        assert isinstance(pred, LayaPrediction)

    def test_fallback_noul_no_intervalo_valido(self):
        """noul do fallback deve estar em [0, 1] (escala probabilistica)."""
        pred = laya_predict("Texto em portugues, latim, fallback esperado.")
        assert pred.noul is not None
        assert 0.0 <= pred.noul <= 1.0

    def test_fallback_choice_identifica_algoritmo(self):
        """Fallback choice deve conter 'fallback-heuristic'."""
        pred = laya_predict("Fallback test portugues")
        assert pred.choice is not None
        assert "fallback" in pred.choice.lower()

    def test_fallback_has_provenia(self):
        """Todo resultado (inclusive fallback) carrega provenia Secao 4."""
        pred = laya_predict("Fallback provenia test")
        assert pred.provenia is not None
        assert pred.provenia.engine_id is not None
        assert pred.provenia.implementation_level is not None


class TestLayaDefaultQuestions:
    """Valida os presets LAYA_DEFAULT_QUESTIONS (3 tipos)."""

    def test_tem_tres_tipos(self):
        """Presets devem mapear noul, choice e score."""
        assert "guard" in LAYA_DEFAULT_QUESTIONS
        assert "triage" in LAYA_DEFAULT_QUESTIONS
        assert "router" in LAYA_DEFAULT_QUESTIONS

    def test_guard_eh_noul(self):
        assert LAYA_DEFAULT_QUESTIONS["guard"]["type"] == "noul"
        assert "instructions" in LAYA_DEFAULT_QUESTIONS["guard"]

    def test_triage_eh_choice_com_criteria(self):
        assert LAYA_DEFAULT_QUESTIONS["triage"]["type"] == "choice"
        criteria = LAYA_DEFAULT_QUESTIONS["triage"]["criteria"]
        assert "simple" in criteria
        assert "moderate" in criteria
        assert "complex" in criteria

    def test_router_eh_score_com_criteria_list(self):
        assert LAYA_DEFAULT_QUESTIONS["router"]["type"] == "score"
        criteria = LAYA_DEFAULT_QUESTIONS["router"]["criteria"]
        assert isinstance(criteria, list)
        assert "low" in criteria
        assert "medium" in criteria
        assert "high" in criteria


class TestParidadeRuimPriority:
    """Paridade: LayaIntent.metadados_s1() -> ruin_priority_from_intencao()."""

    def test_metodos_s1_compativel_com_ruin_priority(self):
        """metadados_s1() deve retornar dict compativel com ruin_priority_from_intencao()."""
        intent = LayaRouter.classificar_intencao("Teste em portugues.")
        assert isinstance(intent, LayaIntent)
        md = intent.metadados_s1()
        assert isinstance(md, dict)
        rp = ruin_priority_from_intencao(md)
        assert 1.0 <= rp <= 1.30

    def test_ruin_priority_latim_eh_um(self):
        """Latim/ingles -> ruin_priority = 1.0 (backward-compat, desativado)."""
        md = {"nao_latin_fraction_pct": 0.0}
        rp = ruin_priority_from_intencao(md)
        assert rp == 1.0

    def test_ruin_priority_nao_latin_infla(self):
        """Nao-latim/incerto -> ruin_priority > 1.0."""
        md = {"nao_latin_fraction_pct": 50.0}
        rp = ruin_priority_from_intencao(md)
        assert rp > 1.0
        assert rp == pytest.approx(1.15, abs=1e-6)

    def test_ruin_priority_cap_1_30(self):
        """Cap maximo em 1.30 (SOTA GOLD)."""
        md = {"nao_latin_fraction_pct": 100.0}
        rp = ruin_priority_from_intencao(md)
        assert rp == 1.30

    def test_ruin_priority_none_default(self):
        """Sem intencao_s1 -> ruin_priority = 1.0 (safe default)."""
        assert ruin_priority_from_intencao(None) == 1.0
        assert ruin_priority_from_intencao({}) == 1.0


class TestLazyImportInvariant:
    """Invariante da Fase 0: torch NO carrega no import-level."""

    def test_laya_bridge_importavel_sem_torch(self):
        """Importar llm.laya_bridge nao deve carregar torch no namespace de modulo."""
        # NAO fazer importlib.reload -- quebra isinstance de LayaIntent em testes
        # subsequentes (redefine o objeto classe). Verificacao estatica de source.
        import llm.laya_bridge as mod  # pylint: disable=import-outside-toplevel

        # torch nao deve aparecer como atributo top-level
        assert not hasattr(mod, "torch")
        # Nenhuma chamada a import(torch) no nivel de modulo (apenas dentro de funcoes/metodos)
        with open(mod.__file__, encoding="utf-8") as f:
            source = f.read()
        # 'import torch' deve estar apenas dentro de funcoes/metodos, nunca no nivel modulo
        import_lines = [
            line.strip() for line in source.split("\n") if "import torch" in line and not line.startswith((" ", "\t"))
        ]
        assert len(import_lines) == 0, f"import torch no n\u00edvel m\u00f3dulo detectado: {import_lines}"
