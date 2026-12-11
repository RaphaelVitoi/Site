"""Sidecar GPU do Laya: o predict so usa o servico com opt-in explicito.

Contrato sob guarda (medido 2026-12-11):
- env CHICO_LAYA_SERVICE_URL/LAYA_SERVICE_URL declarada -> tentativa remota
  primeiro (circuito do servico limita retries); sucesso devolve o remoto.
- sem a env -> caminho in-process byte-identico ao historico (o remoto nem
  e sondado, mesmo com o :8192 default alcancavel).
- remoto indisponivel (None) -> cai para o in-process, sem mudar saida.
- midia (image/audio/video) nunca vai ao servico: protocolo /predict e
  texto-only, entao esses casos seguem in-process.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from llm.laya_bridge import LayaPrediction, Provenia, laya_predict, laya_predict_remote

RAIZ = Path(__file__).resolve().parent.parent
SIDECAR = RAIZ / "scripts" / "ops" / "homologar_laya_gpu.py"
SERVICE_KEYS = ("CHICO_LAYA_SERVICE_URL", "LAYA_SERVICE_URL")


def _sentinel_pred() -> LayaPrediction:
    return LayaPrediction(
        answers={"model": "multilingual"},
        model_used="multilingual",
        device="cuda",
        n_tokens=42,
        latency_ms=12.5,
        noul=0.25,
        choice="simple",
        score=0.5,
        confidence=0.75,
        provenia=Provenia(
            engine_id="laya-s1-trained",
            implementation_level="trained-model",
            runtime_used="laya-serve http (http://127.0.0.1:8192)",
            model_used="multilingual",
            intended_model="multilingual",
            weights_loaded=True,
            fallback_used=False,
            assumptions=["laya-predict-single-forward-pass"],
            limitations=["noul-scale-0-to-1"],
            units=["ms", "probability"],
        ),
    )


def _fake_router_with_predict() -> MagicMock:
    def _fake_predict(state, questions, model=None, max_len=None):
        return {
            "answers": {"guard": {"type": "noul", "noul": 0.12, "confidence": 0.9}},
            "usage": {"input_tokens": 37, "output_tokens": 5, "state_tokens": 9},
            "routing": {"model": model or "multilingual"},
        }

    router = MagicMock()
    router.predict = _fake_predict
    return router


def _sem_env_servico(monkeypatch: pytest.MonkeyPatch) -> None:
    for key in SERVICE_KEYS:
        monkeypatch.delenv(key, raising=False)


def test_predict_usa_remoto_quando_env_explicita(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CHICO_LAYA_SERVICE_URL", "http://127.0.0.1:8192")
    sentinel = _sentinel_pred()
    captured: dict[str, object] = {}

    def _fake_remote(state, **kwargs):
        captured.update(kwargs)
        return sentinel

    def _explode_router():
        raise AssertionError("in-process nao deveria ser tocado com o servico opt-in ativo")

    with (
        patch("llm.laya_bridge.laya_predict_remote", side_effect=_fake_remote),
        patch("llm.laya_bridge._obter_predict_router", side_effect=_explode_router),
    ):
        pred = laya_predict("Hero BTN AKo", model_override="multilingual")

    assert pred is sentinel
    assert captured["model_override"] == "multilingual"


def test_predict_sem_env_nao_toca_remoto(monkeypatch: pytest.MonkeyPatch) -> None:
    _sem_env_servico(monkeypatch)
    monkeypatch.setenv("CHICO_LAYA_PREDICT_ALLOW_CPU", "1")

    def _explode_remote(*_args, **_kwargs):
        raise AssertionError("remoto nao pode ser sondado sem opt-in explicito")

    with (
        patch("llm.laya_bridge.laya_predict_remote", side_effect=_explode_remote),
        patch("llm.laya_bridge._obter_predict_router", return_value=_fake_router_with_predict()),
    ):
        pred = laya_predict("Hero BTN AKo")

    assert pred.provenia.weights_loaded is True
    assert pred.provenia.fallback_used is False


def test_predict_cai_para_inprocess_quando_remoto_none(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CHICO_LAYA_SERVICE_URL", "http://127.0.0.1:8192")
    monkeypatch.setenv("CHICO_LAYA_PREDICT_ALLOW_CPU", "1")
    with (
        patch("llm.laya_bridge.laya_predict_remote", return_value=None),
        patch("llm.laya_bridge._obter_predict_router", return_value=_fake_router_with_predict()),
    ):
        pred = laya_predict("Hero BTN AKo")

    assert pred.provenia.weights_loaded is True
    assert pred.provenia.fallback_used is False


def test_predict_midia_nunca_usa_remoto(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CHICO_LAYA_SERVICE_URL", "http://127.0.0.1:8192")
    monkeypatch.setenv("CHICO_LAYA_PREDICT_ALLOW_CPU", "1")

    def _explode_remote(*_args, **_kwargs):
        raise AssertionError("midia nao pode ir ao servico texto-only")

    with (
        patch("llm.laya_bridge.laya_predict_remote", side_effect=_explode_remote),
        patch("llm.laya_bridge._obter_predict_router", return_value=_fake_router_with_predict()),
    ):
        pred = laya_predict("Hero BTN AKo", image=object())

    assert pred.provenia.weights_loaded is True


def test_remote_encaminha_model_override(monkeypatch: pytest.MonkeyPatch) -> None:
    from llm.laya_bridge import reset_laya_service_circuit

    reset_laya_service_circuit()
    fake_resp = MagicMock()
    fake_resp.read.return_value = json.dumps(
        {
            "status": "SUCCESS",
            "prediction": {
                "answers": {},
                "model_used": "multilingual",
                "device": "cuda",
                "n_tokens": 55,
                "latency_ms": 90.0,
                "noul": 0.2,
                "choice": "simple",
                "provenia": {"engine_id": "laya-s1-trained", "weights_loaded": True, "fallback_used": False},
            },
        }
    ).encode()
    fake_resp.__enter__.return_value = fake_resp
    with patch("urllib.request.urlopen", return_value=fake_resp) as mock_open:
        pred = laya_predict_remote("Hero BTN AKo", model_override="multilingual")
    assert pred is not None
    body = json.loads(mock_open.call_args.args[0].data.decode("utf-8"))
    assert body["model"] == "multilingual"
    reset_laya_service_circuit()


def test_homologar_insere_raiz_do_site_no_syspath() -> None:
    """O servico :8192 roda no venv dedicado de GPU sem editable install:
    o topo do homologar insere a raiz para os imports lazy de llm.*."""
    import sys

    spec = importlib.util.spec_from_file_location("homologar_laya_gpu", SIDECAR)
    assert spec is not None
    assert spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    # dataclasses resolvem anotacoes via sys.modules[cls.__module__].__dict__;
    # sem o registro, o exec_module quebra no CPython 3.13 do CI.
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)

    assert str(RAIZ) in sys.path
