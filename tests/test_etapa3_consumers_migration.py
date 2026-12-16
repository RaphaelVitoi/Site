"""Suite hermetica da Etapa 3 — Migracao dos 4 consumidores ativos para llm/client + llm/key_pool."""

from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from engine.pmev_pipeline import PMevTripartitePipeline
from llm.client import FleumaLLMClient, LLMResponse
from llm.key_pool import UnifiedKeyPool


@pytest.mark.asyncio
async def test_pmev_pipeline_defaults_to_fleuma_client_and_synthesizes() -> None:
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override={"GEMINI_API_KEY_1": "AIzaSyMockPMevStage3Key00000000000001"})

    async def fake_gemini(**kwargs):
        return f"PMev sintetizado via {kwargs['model']}", {"totalTokenCount": 64}

    client = FleumaLLMClient(pool=pool, transports={"gemini": fake_gemini})
    pipeline = PMevTripartitePipeline(free_router=client)
    state = pipeline.normalize_state([5000.0, 3000.0, 2000.0], [500.0, 300.0, 200.0])
    local = pipeline.compute_local_deterministic_layer(state)
    report = await pipeline.synthesize_theoretical_perspective(local, hero_index=0, complexity_score=4)

    assert "PMev sintetizado via gemini-3.8-flash" in report.synthesis_markdown
    assert report.provider == "gemini"
    assert report.model == "gemini-3.8-flash"

    # Default sem argumento usa FleumaLLMClient (zero dependencia em google-genai / free_router)
    default_pipeline = PMevTripartitePipeline()
    assert isinstance(default_pipeline.router, FleumaLLMClient)


@pytest.mark.asyncio
async def test_memory_rag_uses_fleuma_client_with_key_rotation() -> None:
    import memory_rag

    rag = object.__new__(memory_rag.MemoryRAG)
    fake_resp = LLMResponse(
        text='["icm bolha", "bubble factor"]',
        provider="gemini",
        model="gemini-3.5-flash-lite",
        tier="gemini",
        latency_ms=42.0,
        key_sha8="abcd1234",
    )
    with patch.object(memory_rag.fleuma_client, "complete", new=AsyncMock(return_value=fake_resp)) as mock_complete:
        expanded = await rag._fetch_expanded_query(None, "sys", "pergunta ICM")
        graph = await rag._extract_causal_graph(None, "sys", "contexto causal")

    assert expanded == '["icm bolha", "bubble factor"]'
    assert graph == '["icm bolha", "bubble factor"]'
    assert mock_complete.await_count == 2
    # Garante cascata Gemini -> OpenRouter Tier 3
    first_kw = mock_complete.await_args_list[0].kwargs
    assert first_kw["tier_order"] == ("gemini", "openrouter")
    assert first_kw["openrouter_tier"] == 3


def test_benchmark_ab_uses_unified_key_pool_and_records_real_key_not_sha8() -> None:
    import control_plane.benchmark_ab as bab

    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(
        read_registry=False,
        env_override={
            "GEMINI_API_KEY_1": "AIzaSyMockBenchKeyOne0000000000000001",
            "GEMINI_API_KEY_2": "AIzaSyMockBenchKeyTwo0000000000000002",
        },
    )

    fake_resp = SimpleNamespace(
        text="OK",
        usage_metadata=SimpleNamespace(prompt_token_count=10, candidates_token_count=5, cached_content_token_count=0),
    )
    fake_sdk = MagicMock()
    fake_sdk.models.generate_content.return_value = fake_resp

    with (
        patch.object(bab, "get_key_pool", return_value=pool),
        patch.object(bab, "_get_client", return_value=fake_sdk),
    ):
        assert bab._probe_single_model("gemini-3.5-flash-lite") is True

    # Bug legado corrigido: mark_success recebeu a chave real (nao sha8!), entao successes == 1!
    tel = pool.telemetry("gemini_flash_lite")
    assert sum(t["successes"] for t in tel) == 1
    assert sum(t["attempts"] for t in tel) == 1


def test_benchmark_ab_short_circuits_on_gcp_project_resource_exhausted() -> None:
    import control_plane.benchmark_ab as bab

    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(
        read_registry=False,
        env_override={
            "GEMINI_API_KEY_1": "AIzaSyMockBenchProjOne000000000000001",
            "GEMINI_API_KEY_2": "AIzaSyMockBenchProjTwo000000000000002",
        },
    )

    fake_sdk = MagicMock()
    fake_sdk.models.generate_content.side_effect = RuntimeError("429 RESOURCE_EXHAUSTED quota exceeded")

    with (
        patch.object(bab, "get_key_pool", return_value=pool),
        patch.object(bab, "_get_client", return_value=fake_sdk),
    ):
        res, err = bab._try_model_with_pool("prompt", "gemini-3.5-flash-lite", sticky_key=None)

    assert res is None
    assert "429" in err
    # Abortou na 1a tentativa por exaustao de projeto GCP sem queimar a 2a chave!
    assert fake_sdk.models.generate_content.call_count == 1
    assert pool.available_count("gemini_flash_lite", model="gemini-3.5-flash-lite") == 0


@pytest.mark.asyncio
async def test_handlers_s1_probe_flash_lite_uses_fleuma_client() -> None:
    import api.v1.handlers as handlers

    fake_resp = LLMResponse(
        text='{"q1": "sim"}',
        provider="gemini",
        model=handlers._S1_FLASH_MODEL,
        tier="gemini",
        latency_ms=33.0,
        key_sha8="deadbeef",
        usage={"totalTokenCount": 21},
    )
    with patch("llm.client.FleumaLLMClient.complete", new=AsyncMock(return_value=fake_resp)) as mock_complete:
        out = await handlers._s1_probe_flash_lite(
            session=MagicMock(),
            state={"spot": "bolha"},
            questions={"q1": {"type": "choice", "options": ["sim", "nao"]}},
        )

    assert out["ok"] is True
    assert out["engine"] == "flash-lite"
    assert out["answers"] == {"q1": "sim"}
    assert out["usage"] == {"totalTokenCount": 21}
    assert mock_complete.await_count == 1
