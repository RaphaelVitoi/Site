# pylint: disable=wrong-import-position
"""Auditoria Estrita do Servidor de Inferencia SOTA (gemma_server.py)."""

from unittest.mock import AsyncMock, patch

import pytest

_TEST_API_SECRET_TOKEN = "test-token-sota-gold"  # noqa: S105  # Record-Id: registro-2026-11-24-ci-verde-e-otimizacao-suites

try:
    from fastapi import HTTPException
    from fastapi.testclient import TestClient

    from engine.gemma_server import (
        RATE_LIMIT_STORE,
        InferenceRequest,
        PhysicsSnapshot,
        _build_messages,
        app,
        normalize_model,
        verify_sota_auth,
    )

    client = TestClient(app)
except MemoryError:
    pytest.skip(
        "MemoryError ao importar gemma_server (pydantic v1 compat em worker xdist)",
        allow_module_level=True,
    )


@pytest.fixture(autouse=True)
def _configure_gemma_test_token(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("engine.gemma_server.API_SECRET_TOKEN", _TEST_API_SECRET_TOKEN)


@pytest.mark.unit
def test_root_health_check():
    """Valida o endpoint raiz e as metricas vitais do motor."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert "Motor SOTA Operacional" in data["status"]
    assert "backend" in data


@pytest.mark.unit
def test_generate_auth_failure():
    """Valida a blindagem SOTA contra requisicoes sem criptografia (X-Vitoi-Auth)."""
    RATE_LIMIT_STORE.clear()
    response = client.post("/generate", json={"prompt": "teste SOTA"}, headers={"X-Vitoi-Auth": "wrong-token"})
    assert response.status_code == 403
    assert "Acesso Negado" in response.json()["detail"]


@pytest.mark.unit
def test_generate_auth_fails_closed_when_server_token_is_missing(monkeypatch: pytest.MonkeyPatch):
    """A proxy must never replace a missing credential with a predictable literal."""
    monkeypatch.setattr("engine.gemma_server.API_SECRET_TOKEN", None)

    with pytest.raises(HTTPException) as exc_info:
        verify_sota_auth(None, "any-value", None)  # type: ignore[arg-type]

    assert exc_info.value.status_code == 503


@pytest.mark.unit
@patch("engine.gemma_server._get_rag_context_async", new_callable=AsyncMock)
@patch("engine.gemma_server._orchestrate_streams")
def test_generate_success_stream(mock_orchestrate, mock_rag):
    """Valida a orquestracao e o streaming hibrido (Friccao Zero)."""
    mock_rag.return_value = ""

    async def mock_stream(*_args, **_kwargs):
        yield "SOTA "
        yield "STREAM "
        yield "OK"

    mock_orchestrate.side_effect = mock_stream

    headers = {"X-Vitoi-Auth": _TEST_API_SECRET_TOKEN}
    payload = {"prompt": "Inicie o motor quantico.", "model": "31b", "max_tokens": 100}
    RATE_LIMIT_STORE.clear()

    response = client.post("/generate", json=payload, headers=headers)

    assert response.status_code == 200
    assert response.text == "SOTA STREAM OK"
    assert "text/plain" in response.headers.get("content-type", "")


@pytest.mark.unit
def test_normalize_model_logic():
    """Valida a ontologia de normalizacao de modelos da Mente Coletiva."""
    assert normalize_model("gemma-4-31b-it") == "31b_cloud"
    # Com gemma4:26b desativado e removido do disco/manifesto em 2026-09-03,
    # qualquer mencao a 26b desvia formalmente para o cavalo-de-batalha local 12b.
    assert normalize_model("gemma4:26b") == "12b"
    assert normalize_model("Qwen-coder") == "qwen"
    assert normalize_model("llama-3-8b") == "llama3_8b"
    assert normalize_model("gemma-4-4b") == "e4b"
    assert normalize_model("gemma-4-e2b") == "e2b"
    assert normalize_model("poolside-laguna") == "laguna"
    assert normalize_model("") == "e4b"  # SOTA default local model is e4b


@pytest.mark.unit
def test_normalize_model_nao_colapsa_qwen_instalado():
    """Guarda de regressao: os 6 qwen instalados resolviam todos errado.

    Medido em 2026-09-03, antes da correcao:
      qwen2.5-coder:0.5b / 1.5b / 7b / 7b-instruct-q5_K_M  -> alias "qwen",
        que o manifesto mapeia para qwen2.5-coder:3b -- o unico qwen NAO
        instalado nesta maquina.
      qwen-pmev-math / qwen-code-surgical / qwen-poetics    -> alias "e4b",
        porque a cascata testava "latest" antes de "qwen" e aqueles perfis usam
        a tag :latest. Tres modelos `required: true` eram servidos como
        gemma4:e4b, outro motor, silenciosamente.

    A cascata de substring continua valendo para pedidos VAGOS -- e o que
    `test_normalize_model_logic` exercita com "Qwen-coder" e "llama-3-8b".
    """
    exatos = {
        "qwen2.5-coder:0.5b": "qwen_coder_0_5b",
        "qwen2.5-coder:1.5b": "qwen_coder_1_5b",
        "qwen2.5-coder:7b": "qwen_coder_7b",
        "qwen2.5-coder:7b-instruct-q5_K_M": "qwen_coder_7b_q5",
        "qwen-pmev-math:latest": "qwen_pmev_math",
        "qwen-code-surgical:latest": "qwen_code_surgical",
        "qwen-poetics:latest": "qwen_poetics",
    }
    for tag, alias_esperado in exatos.items():
        assert normalize_model(tag) == alias_esperado, (
            f"{tag} resolveu para {normalize_model(tag)}, nao {alias_esperado}"
        )

    # E o alias tambem resolve para si mesmo, sem passar pela heuristica.
    for alias_esperado in exatos.values():
        assert normalize_model(alias_esperado) == alias_esperado


@pytest.mark.unit
def test_build_messages_with_snapshot():
    """Audita a injecao de PhysicsSnapshot no framing agentico."""
    snapshot = PhysicsSnapshot(heroStack=100.0, pot=10.0, heroInvested=2.0, position="BTN", referenceStatus="baseline")
    req = InferenceRequest(prompt="Acao?", physics_snapshot=snapshot)
    msgs = _build_messages(req, "")

    user_content = msgs[1]["content"]
    assert "[SOTA_SNAPSHOT_ACTIVE]" in user_content
    assert "Hero Stack: 100.0bb" in user_content
    assert "Position: BTN" in user_content


@pytest.mark.unit
def test_multimodal_vision_inference_request():
    """Valida o payload multimodal com imagens em base64 e audio para Gemma 4."""
    req = InferenceRequest(
        prompt="Analise este screenshot da mesa e diga as odds.",
        images=[
            "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
        ],
        audios=["data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA="],
        model="12b",
    )
    assert req.images is not None
    assert len(req.images) == 1
    assert req.audios is not None
    assert len(req.audios) == 1
    assert normalize_model(req.model) == "12b"


@pytest.mark.unit
def test_health_endpoint_returns_503_when_ollama_offline_and_200_when_online():
    """Garante que /health reflete a disponibilidade real do Ollama com cache TTL."""
    from engine.gemma_server import OLLAMA_HEALTH_PROBE
    from engine.inference.ollama_client import ProbeResult

    OLLAMA_HEALTH_PROBE.invalidate_probe()
    with patch.object(
        OLLAMA_HEALTH_PROBE,
        "check",
        new=AsyncMock(return_value=ProbeResult(online=False, latency_ms=12.4, error="connection refused")),
    ):
        resp_down = client.get("/health")
    assert resp_down.status_code == 503
    assert resp_down.json()["health"] == "degraded"
    assert resp_down.json()["ollama_online"] is False

    with patch.object(
        OLLAMA_HEALTH_PROBE,
        "check",
        new=AsyncMock(return_value=ProbeResult(online=True, latency_ms=4.2, error=None)),
    ):
        resp_up = client.get("/health")
    assert resp_up.status_code == 200
    assert resp_up.json()["health"] == "ok"
    assert resp_up.json()["ollama_online"] is True


@pytest.mark.unit
def test_multimodal_images_and_audios_route_transversally_to_e4b():
    """Payloads com imagem ou audio em alias textual/default roteiam transversalmente para e4b."""
    from engine.inference.routing import resolve_route_plan

    plan_img = resolve_route_plan("qwen3_5_4b", has_multimodal=True)
    assert plan_img.primary_alias == "e4b"
    assert plan_img.multimodal_transversal is True
    assert plan_img.local_only is False

    # Motor explicitamente pinado (notacao familia:tag) nunca e substituido silenciosamente.
    plan_pinned = resolve_route_plan("qwen3.5:4b", has_multimodal=True)
    assert plan_pinned.primary_alias == "qwen3_5_4b"
    assert plan_pinned.local_only is True
    assert plan_pinned.multimodal_transversal is False


@pytest.mark.unit
def test_local_failover_to_e4b_before_cloud():
    """Quando o local primario falha antes do 1o token, faz failover local para e4b sem chamar cloud."""
    from engine.inference.ollama_client import ProviderStreamError

    calls: list[str] = []

    async def fake_local(_req, _request, _msgs, alias, **_kwargs):
        calls.append(alias)
        if alias == "qwen3_5_4b":
            raise ProviderStreamError("ollama", 503, "model not loaded")
        yield "RESPOSTA_E4B_LOCAL"

    with (
        patch("engine.gemma_server._get_rag_context_async", new_callable=AsyncMock, return_value=""),
        patch("engine.gemma_server.stream_local_ollama", side_effect=fake_local),
        patch("engine.gemma_server.stream_gemini_with_pool") as mock_gemini,
    ):
        resp = client.post(
            "/generate",
            json={"prompt": "Teste failover local", "model": "qwen3_5_4b"},
            headers={"X-Vitoi-Auth": _TEST_API_SECRET_TOKEN},
        )
    assert resp.status_code == 200
    assert resp.text == "RESPOSTA_E4B_LOCAL"
    assert calls == ["qwen3_5_4b", "e4b"]
    mock_gemini.assert_not_called()


@pytest.mark.unit
def test_named_local_engine_failure_returns_503_without_substitution():
    """Motor pinado por tag (qwen3.5:4b) falha com HTTP 503 sem cair em e4b ou nuvem."""
    from engine.inference.ollama_client import ProviderStreamError

    calls: list[str] = []

    async def fake_local_fail(_req, _request, _msgs, alias, **_kwargs):
        calls.append(alias)
        raise ProviderStreamError("ollama", 503, "daemon offline")
        yield ""  # pragma: no cover

    with (
        patch("engine.gemma_server._get_rag_context_async", new_callable=AsyncMock, return_value=""),
        patch("engine.gemma_server.stream_local_ollama", side_effect=fake_local_fail),
        patch("engine.gemma_server.stream_gemini_with_pool") as mock_gemini,
    ):
        resp = client.post(
            "/generate",
            json={"prompt": "Teste pinado", "model": "qwen3.5:4b"},
            headers={"X-Vitoi-Auth": _TEST_API_SECRET_TOKEN},
        )
    assert resp.status_code == 503
    assert calls == ["qwen3_5_4b"]
    mock_gemini.assert_not_called()


@pytest.mark.unit
def test_gemini_error_before_first_token_fails_over_to_openrouter():
    """Fix Bug #1: falha no Gemini antes do 1o token aciona OpenRouter em vez de emitir string de erro."""
    from engine.inference.ollama_client import ProviderStreamError

    async def fail_gemini(*_args, **_kwargs):
        raise ProviderStreamError("GEMINI", 503, "upstream overloaded")
        yield ""  # pragma: no cover

    async def ok_openrouter(*_args, **_kwargs):
        yield "OPENROUTER_OK"

    with (
        patch("engine.gemma_server._get_rag_context_async", new_callable=AsyncMock, return_value=""),
        patch("engine.gemma_server.stream_gemini_with_pool", side_effect=fail_gemini),
        patch("engine.gemma_server.stream_openrouter_with_pool", side_effect=ok_openrouter),
    ):
        resp = client.post(
            "/generate",
            json={"prompt": "Teste cloud failover", "model": "31b"},
            headers={"X-Vitoi-Auth": _TEST_API_SECRET_TOKEN},
        )
    assert resp.status_code == 200
    assert resp.text == "OPENROUTER_OK"


@pytest.mark.unit
def test_total_cascade_exhaustion_returns_http_503_not_200():
    """Exaustao total retorna HTTP 503 estruturado em /generate e /v1/chat/completions."""
    from engine.inference.ollama_client import ProviderStreamError

    async def fail_all(*_args, **_kwargs):
        raise ProviderStreamError("provider", 503, "down")
        yield ""  # pragma: no cover

    with (
        patch("engine.gemma_server._get_rag_context_async", new_callable=AsyncMock, return_value=""),
        patch("engine.gemma_server.stream_local_ollama", side_effect=fail_all),
        patch("engine.gemma_server.stream_gemini_with_pool", side_effect=fail_all),
        patch("engine.gemma_server.stream_openrouter_with_pool", side_effect=fail_all),
    ):
        resp_gen = client.post(
            "/generate",
            json={"prompt": "Falha total", "model": "e4b"},
            headers={"X-Vitoi-Auth": _TEST_API_SECRET_TOKEN},
        )
        resp_oai = client.post(
            "/v1/chat/completions",
            json={"model": "e4b", "messages": [{"role": "user", "content": "Falha total"}], "stream": False},
            headers={"X-Vitoi-Auth": _TEST_API_SECRET_TOKEN},
        )
    assert resp_gen.status_code == 503
    assert resp_oai.status_code == 503


@pytest.mark.unit
def test_build_ollama_options_fixes_keyerror_stop_token_and_repeat_penalty():
    """Fix Bugs #2, #3, #4: sem KeyError '31b', sem stop '(-' e preservando repeat_penalty."""
    from engine.inference.ollama_client import build_ollama_options

    req = InferenceRequest(prompt="Calcule (-3) * (-4).", model="modelo_desconhecido")
    opts_unknown = build_ollama_options(req, "modelo_desconhecido", [{"role": "user", "content": req.prompt}])
    assert "(-" not in opts_unknown["stop"]
    assert opts_unknown["repeat_penalty"] == pytest.approx(1.05)

    opts_qwen35 = build_ollama_options(req, "qwen3_5_4b", [{"role": "user", "content": req.prompt}])
    assert opts_qwen35["num_ctx"] == 16384
    assert opts_qwen35["repeat_penalty"] == pytest.approx(1.05)


@pytest.mark.unit
def test_openrouter_model_id_preserves_non_google_namespace():
    """Nao prefixar google/ em modelos que ja contem namespace (meta-llama/, qwen/, poolside/)."""
    from engine.inference.cloud_failover import resolve_openrouter_model_id

    assert resolve_openrouter_model_id("gemma-4-31b-it") == "google/gemma-4-31b-it"
    assert resolve_openrouter_model_id("meta-llama/llama-3.3-70b-instruct") == "meta-llama/llama-3.3-70b-instruct"
    assert resolve_openrouter_model_id("qwen/qwen-2.5-coder-32b-instruct") == "qwen/qwen-2.5-coder-32b-instruct"


@pytest.mark.unit
def test_openai_chat_completions_forwards_tools_response_format_think_and_images():
    """Endpoint /v1/chat/completions propaga tools, response_format, think e imagens."""
    captured: dict[str, object] = {}

    async def capture_stream(req, _request, _msgs, target, *_args, **_kwargs):
        captured["target"] = target
        captured["tools"] = req.tools
        captured["response_format"] = req.response_format
        captured["think"] = req.think
        captured["images"] = req.images
        yield "OK_JSON"

    with (
        patch("engine.gemma_server._get_rag_context_async", new_callable=AsyncMock, return_value=""),
        patch("engine.gemma_server._orchestrate_streams", side_effect=capture_stream),
    ):
        resp = client.post(
            "/v1/chat/completions",
            json={
                "model": "qwen3_5_4b",
                "think": False,
                "response_format": {"type": "json_object"},
                "tools": [{"type": "function", "function": {"name": "ping", "parameters": {"type": "object"}}}],
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": "Descreva a imagem"},
                            {"type": "image_url", "image_url": {"url": "data:image/png;base64,AAAA"}},
                        ],
                    }
                ],
                "stream": False,
            },
            headers={"X-Vitoi-Auth": _TEST_API_SECRET_TOKEN},
        )
    assert resp.status_code == 200
    body = resp.json()
    assert body["choices"][0]["message"]["content"] == "OK_JSON"
    assert body["usage"]["total_tokens"] > 0
    assert captured["target"] == "e4b"
    assert captured["think"] is False
    assert captured["response_format"] == {"type": "json_object"}
    assert captured["images"] == ["data:image/png;base64,AAAA"]
    assert captured["tools"] is not None


@pytest.mark.unit
def test_unified_key_pool_rotates_on_429_and_succeeds_on_second_key():
    """UnifiedKeyPool marca falha 429 na 1a chave e rotaciona automaticamente para a 2a chave."""
    import asyncio

    from engine.inference.cloud_failover import stream_gemini_with_pool
    from engine.inference.ollama_client import ProviderStreamError
    from llm.key_pool import UnifiedKeyPool

    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(
        read_registry=False,
        env_override={
            "GEMINI_API_KEY_1": "AIzaSyTestKeyOneForRotationCheck111111",
            "GEMINI_API_KEY_2": "AIzaSyTestKeyTwoForRotationCheck222222",
            "GEMINI_PROJECT_MAP": '{"GEMINI_API_KEY_1":"proj-a","GEMINI_API_KEY_2":"proj-b"}',
        },
    )

    seen_auth: list[str] = []

    async def fake_compat(_req, _sess, _url, headers, _payload, _label):
        seen_auth.append(headers["Authorization"])
        if len(seen_auth) == 1:
            raise ProviderStreamError("GEMINI", 429, "rate limited")
        yield "ROTATED_OK"

    async def _run() -> list[str]:
        req = InferenceRequest(prompt="teste rotacao", model="31b")
        with patch("engine.inference.cloud_failover.stream_openai_compat", side_effect=fake_compat):
            return [
                chunk
                async for chunk in stream_gemini_with_pool(
                    req,
                    None,  # type: ignore[arg-type]
                    None,  # type: ignore[arg-type]
                    [{"role": "user", "content": "oi"}],
                    "gemma-4-31b-it",
                    pool=pool,
                )
            ]

    out = asyncio.run(_run())
    assert out == ["ROTATED_OK"]
    assert len(seen_auth) == 2
    assert seen_auth[0] != seen_auth[1]
