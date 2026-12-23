"""Suite hermetica para llm/key_pool.py, llm/client.py e llm/key_observatory.py (Etapa 2)."""

from __future__ import annotations

import json
import os
from pathlib import Path
from unittest.mock import patch

import pytest

from llm.client import (
    FLEUMA_ROLE_PROFILES,
    LOCAL_TIER_MAX_S,
    FleumaLLMClient,
    ProviderCallError,
    _gemini_thinking_config,
    _local_chat_payload,
)
from llm.key_observatory import collect_observatory_snapshot
from llm.key_pool import (
    UnifiedKeyPool,
    default_key_health_path,
    key_sha8,
    mask_secret,
    read_windows_registry_env,
)


def _full_44_key_env() -> dict[str, str]:
    """Topologia integral das 44 chaves provisionadas (+ 2 Ollama Cloud)."""
    env: dict[str, str] = {
        "GEMINI_PROJECT_ID": "projects/913870412920",
        "GEMINI_PROJECT_NAME": "original-498419",
    }
    for i in range(1, 6):
        env[f"OPENROUTER_TIER1_KEY_{i}"] = f"sk-or-v1-{'1' * 62}{i:02d}"
    for i in range(1, 11):
        env[f"OPENROUTER_TIER2_KEY_{i}"] = f"sk-or-v1-{'2' * 62}{i:02d}"
    for i in range(1, 6):
        env[f"OPENROUTER_TIER3_KEY_{i}"] = f"sk-or-v1-{'3' * 62}{i:02d}"
    for i in range(1, 6):
        env[f"OPENROUTER_TIER4_KEY_{i}"] = f"sk-or-v1-{'4' * 62}{i:02d}"
    env["OPENROUTER_API_KEY"] = env["OPENROUTER_TIER4_KEY_1"]
    env["OPENROUTER_ANTIGRAVITY_KEY"] = "sk-or-v1-" + "a" * 64
    env["OPENROUTER_DEVIN_KEY"] = "sk-or-v1-" + "b" * 64
    env["OPENROUTER_HERMES_KEY"] = "sk-or-v1-" + "c" * 64
    for i in range(1, 6):
        env[f"GEMINI_API_KEY_{i}"] = f"AIzaSyMockFlashLiteKey000000000000000{i:02d}"
    env["GEMINI_API_KEY"] = env["GEMINI_API_KEY_1"]
    for i in range(1, 4):
        env[f"DECISION_API_{i}"] = f"AQ.MockDecisionKey0000000000000000000{i:02d}"
    for idx, mod in enumerate(("TTS", "VIDEO", "IMAGE", "TRANSLATE"), 1):
        env[f"GEMINI_{mod}_KEY"] = f"AIzaSyMockMediaAIStudio000000000000{idx:02d}"
        env[f"OPENROUTER_GEMINI_{mod}_KEY"] = f"sk-or-v1-{'e' * 62}{idx:02d}"
    env["OLLAMA_API_KEY"] = "abcdef123456.ollama_primary_token_mock"
    env["OLLAMA_CLOUD_KEY"] = "fedcba654321.ollama_backup_token_mock"
    return env


def test_unified_pool_loads_all_44_provisioned_key_groups() -> None:
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())

    assert len(pool.group_keys("openrouter_t1")) == 5
    assert len(pool.group_keys("openrouter_t2")) == 10
    assert len(pool.group_keys("openrouter_t3")) == 5
    assert len(pool.group_keys("openrouter_t4")) == 12
    assert len(pool.group_keys("openrouter_dedicated")) == 3
    assert len(pool.group_keys("gemini_flash_lite")) == 5
    assert len(pool.group_keys("gemini_decision")) == 3
    for mod in ("tts", "video", "image", "translate"):
        assert len(pool.group_keys(f"media_{mod}")) == 2
    assert len(pool.group_keys("ollama_cloud")) == 2
    assert pool.total_keys() == 46


def test_env_hkcu_hklm_precedence() -> None:
    env_map = {"OPENROUTER_TIER1_KEY_1": "from-process-env-0000000000"}
    hkcu = {
        "OPENROUTER_TIER1_KEY_1": "from-hkcu-ignored-0000000000",
        "OPENROUTER_TIER1_KEY_2": "from-hkcu-wins-0000000000000",
    }
    hklm = {
        "OPENROUTER_TIER1_KEY_2": "from-hklm-ignored-0000000000",
        "OPENROUTER_TIER1_KEY_3": "from-hklm-fallback-000000000",
    }
    with patch("llm.key_pool.read_registry_pair", return_value=(hkcu, hklm)):
        read_windows_registry_env(env_map, prefixes=("OPENROUTER_",))
    assert env_map["OPENROUTER_TIER1_KEY_1"] == "from-process-env-0000000000"
    assert env_map["OPENROUTER_TIER1_KEY_2"] == "from-hkcu-wins-0000000000000"
    assert env_map["OPENROUTER_TIER1_KEY_3"] == "from-hklm-fallback-000000000"


def test_circuit_breaker_401_402_429_5xx_and_expiry() -> None:
    now = [5000.0]
    pool = UnifiedKeyPool(read_registry=False, clock=lambda: now[0])
    pool.reload(read_registry=False, env_override=_full_44_key_env())
    t3 = pool.group_keys("openrouter_t3")

    pool.mark_failure(t3[0], status_code=401)
    pool.mark_failure(t3[1], status_code=402)
    pool.mark_failure(t3[2], status_code=429, retry_after_s=30.0)
    pool.mark_failure(t3[3], status_code=503)
    assert pool.available_count("openrouter_t3") == 1

    now[0] += 16.0  # 5xx (15s) expira
    assert pool.available_count("openrouter_t3") == 2
    now[0] += 15.0  # 429 (30s) expira
    assert pool.available_count("openrouter_t3") == 3
    now[0] += 1800.0  # 402 (1800s) expira; 401 permanece revogada
    assert pool.available_count("openrouter_t3") == 4


def test_gcp_project_level_cooldown_isolates_shared_project_without_touching_openrouter() -> None:
    now = [1000.0]
    pool = UnifiedKeyPool(read_registry=False, clock=lambda: now[0])
    pool.reload(read_registry=False, env_override=_full_44_key_env())

    rec = pool.acquire("gemini_flash_lite", model="gemini-3.5-flash-lite")
    assert rec is not None
    pool.mark_failure(rec.key, status_code=429, retry_after_s=60.0, model="gemini-3.5-flash-lite", project_scope=True)

    assert pool.available_count("gemini_flash_lite", model="gemini-3.5-flash-lite") == 0
    assert pool.acquire("gemini_flash_lite", model="gemini-3.5-flash-lite") is None
    assert pool.available_count("gemini_flash_lite", model="gemini-3.8-flash") == 5
    assert pool.available_count("openrouter_t3") == 5

    now[0] += 61.0
    assert pool.available_count("gemini_flash_lite", model="gemini-3.5-flash-lite") == 5


def test_telemetry_and_masking_never_leak_plaintext() -> None:
    env = _full_44_key_env()
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=env)

    blob = str(pool.telemetry())
    for k, v in env.items():
        if k.startswith(("OPENROUTER_", "GEMINI_API", "DECISION_API", "OLLAMA_")):
            assert v not in blob
    assert mask_secret("OPENROUTER_TIER1_KEY_1", env["OPENROUTER_TIER1_KEY_1"]).startswith("sk-or-v1-1...")
    assert len(key_sha8(env["OPENROUTER_TIER1_KEY_1"])) == 8


def test_gemini_thinking_level_pinned_by_measured_model() -> None:
    """3.8-flash rejeita 'minimal' (HTTP 400) e segue em 'low'; o roster Fleuma, todo em
    3.5-flash-lite, usa MEDIUM por decisao do Tier 0 (2026-12-22)."""
    assert _gemini_thinking_config("gemini-3.5-flash-lite") == {"thinkingLevel": "medium"}
    assert _gemini_thinking_config("gemini-3.8-flash") == {"thinkingLevel": "low"}
    assert _gemini_thinking_config("gemma-4-31b-it") is None


def test_local_payload_disables_thinking_and_keeps_json_mode() -> None:
    payload = _local_chat_payload(
        "qwen3.5:4b",
        [{"role": "user", "content": "oi"}],
        temperature=0.1,
        max_tokens=64,
        require_json=True,
    )
    assert payload["think"] is False
    assert payload["format"] == "json"
    assert payload["options"] == {"temperature": 0.1, "num_predict": 64}
    assert "format" not in _local_chat_payload("m", [], temperature=0.2, max_tokens=8, require_json=False)


@pytest.mark.asyncio
async def test_local_tier_timeout_is_capped_to_leave_room_for_cascade() -> None:
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())
    seen: list[float] = []

    async def fake_local(**kwargs):
        seen.append(kwargs["timeout_s"])
        raise ProviderCallError("local", 503, "ollama offline")

    async def fake_gemini(**_kwargs):
        return "ok-no-gemini", {}

    client = FleumaLLMClient(pool=pool, transports={"local": fake_local, "gemini": fake_gemini})
    resp = await client.complete("ping", tier_order=("local", "gemini"), timeout_s=15.0, max_key_tries=1)
    assert seen == [LOCAL_TIER_MAX_S]
    assert resp.tier == "gemini"
    assert resp.text == "ok-no-gemini"


@pytest.mark.asyncio
async def test_client_3_tier_cascade_gemini_to_openrouter_to_local() -> None:
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())
    calls: list[str] = []

    async def fake_local(**_kwargs):
        calls.append("local")
        return "ok-local", {}

    async def fake_gemini(**_kwargs):
        calls.append("gemini")
        raise ProviderCallError("gemini", 429, "RESOURCE_EXHAUSTED", retry_after_s=30.0, project_exhausted=True)

    async def fake_openrouter(**_kwargs):
        calls.append("openrouter")
        raise ProviderCallError("openrouter", 503, "indisponivel")

    client = FleumaLLMClient(
        pool=pool,
        transports={"local": fake_local, "gemini": fake_gemini, "openrouter": fake_openrouter},
    )
    resp = await client.pulse("scintilla", "diagnosticar regressao")

    assert resp.text == "ok-local"
    assert resp.tier == "local"
    # Ordem dos tiers importa; o numero exato de tentativas depende do retry por chave.
    assert calls[0] == "gemini"
    assert calls[1] == "openrouter"
    assert calls[-1] == "local"
    assert pool.available_count("gemini_flash_lite", model="gemini-3.5-flash-lite") == 0


@pytest.mark.asyncio
async def test_client_openrouter_404_short_circuits_without_key_burn() -> None:
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())
    or_calls = 0

    async def fake_or(**_kwargs):
        nonlocal or_calls
        or_calls += 1
        raise ProviderCallError("openrouter", 404, "model discontinued")

    async def fake_local(**_kwargs):
        return "fallback-local-ok", {"eval_count": 12}

    client = FleumaLLMClient(pool=pool, transports={"openrouter": fake_or, "local": fake_local})
    resp = await client.complete("ping", tier_order=("openrouter", "local"), max_key_tries=5)
    assert or_calls == 1
    assert resp.tier == "local"
    assert resp.text == "fallback-local-ok"


@pytest.mark.asyncio
async def test_client_all_six_fleuma_roles_and_pmev_contract() -> None:
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())

    async def fake_local(**kwargs):
        return f"local:{kwargs['model']}", {}

    async def fake_gemini(**kwargs):
        return f"gemini:{kwargs['model']}", {"totalTokenCount": 90}

    client = FleumaLLMClient(pool=pool, transports={"local": fake_local, "gemini": fake_gemini})
    assert set(FLEUMA_ROLE_PROFILES.keys()) == {
        "phlegma",
        "scintilla",
        "acies",
        "cauter",
        "crux",
        "cinis",
    }
    r_scintilla = await client.pulse("@scintilla", "focus")
    r_acies = await client.pulse("@acies", "audit")
    r_crux = await client.pulse("crux", "proof")
    r_cauter = await client.pulse("cauter", "patch")
    assert r_scintilla.tier == "gemini"
    assert r_acies.tier == "gemini"
    assert r_crux.tier == "gemini"
    assert r_cauter.tier == "gemini"
    assert r_acies.model == "gemini-3.5-flash-lite"
    assert r_crux.model == "gemini-3.5-flash-lite"
    for legacy in ("@acus", "scalpellum", "silex", "limen", "inexistente"):
        with pytest.raises(ValueError, match="papel Fleuma desconhecido"):
            await client.pulse(legacy, "triage")

    pmev = await client.execute_by_complexity("spot ICM", "sys PMev", complexity_score=5)
    assert pmev["provider"] == "gemini"
    assert pmev["model"] == "gemini-3.8-flash"
    assert len(pmev["key_sha8"]) == 8


@pytest.mark.asyncio
async def test_observatory_snapshot_exposes_runtime_pools_masked() -> None:
    snap = await collect_observatory_snapshot(None, live=False)
    assert "runtime_pools" in snap
    assert isinstance(snap["runtime_pools"], dict)
    assert "openrouter_t1" in snap["runtime_pools"]
    assert "gemini_flash_lite" in snap["runtime_pools"]


class _FakeGeminiResponse:
    """Resposta aiohttp falsa: so o contrato lido pelo transporte (status/headers/text/json)."""

    def __init__(self, payload: dict[str, object], status: int = 200) -> None:
        self._payload = payload
        self.status = status
        self.headers: dict[str, str] = {}

    async def __aenter__(self) -> _FakeGeminiResponse:
        return self

    async def __aexit__(self, *_exc: object) -> bool:
        return False

    async def text(self) -> str:
        return json.dumps(self._payload)

    async def json(self, content_type: str | None = None) -> dict[str, object]:
        return self._payload


class _FakeHttpSession:
    def __init__(self, payload: dict[str, object]) -> None:
        self._payload = payload

    def post(self, *_args: object, **_kwargs: object) -> _FakeGeminiResponse:
        return _FakeGeminiResponse(self._payload)


@pytest.mark.asyncio
async def test_gemini_truncamento_por_cot_e_nomeado_antes_de_entregar_json_parcial() -> None:
    """O mensageiro chega antes da mensagem: o CoT consome o teto e o texto final vem
    cortado. O transporte deve nomear o truncamento, nunca devolver o fragmento como resposta."""
    payload = {
        "candidates": [
            {
                "finishReason": "MAX_TOKENS",
                "content": {
                    "parts": [
                        {"text": "raciocinio longo...", "thought": True},
                        {"text": '{"invariante": "abc', "thought": False},
                    ]
                },
            }
        ],
        "usageMetadata": {
            "promptTokenCount": 100,
            "candidatesTokenCount": 20,
            "thoughtsTokenCount": 1500,
        },
    }
    pool = UnifiedKeyPool(read_registry=False)
    env = _full_44_key_env()
    pool.reload(read_registry=False, env_override=env)
    client = FleumaLLMClient(pool=pool, session_factory=lambda: _FakeHttpSession(payload))

    with pytest.raises(ProviderCallError) as exc:
        await client._call_gemini_http(  # pylint: disable=protected-access
            key=env["GEMINI_API_KEY_1"],
            model="gemini-3.5-flash-lite",
            prompt="p",
            system="",
            max_tokens=2048,
            temperature=0.1,
            require_json=True,
            timeout_s=5.0,
        )
    assert "trunc" in str(exc.value).lower()
    assert exc.value.project_exhausted is False


@pytest.mark.asyncio
async def test_openrouter_truncamento_por_teto_e_nomeado_antes_de_entregar_json_parcial() -> None:
    """Mesma premissa no caminho OpenRouter: finish_reason=length nao vira resposta."""
    payload = {
        "choices": [{"finish_reason": "length", "message": {"content": '{"foco": ['}}],
        "usage": {"prompt_tokens": 100, "completion_tokens": 20},
    }
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())
    client = FleumaLLMClient(pool=pool, session_factory=lambda: _FakeHttpSession(payload))

    with pytest.raises(ProviderCallError) as exc:
        await client._call_openrouter_http(  # pylint: disable=protected-access
            key="sk-or-v1-" + "4" * 64,
            model="openai/gpt-x",
            prompt="p",
            system="",
            max_tokens=2048,
            temperature=0.1,
            require_json=True,
            timeout_s=5.0,
        )
    assert "trunc" in str(exc.value).lower()
    assert exc.value.truncated is True


@pytest.mark.asyncio
async def test_local_truncamento_por_teto_e_nomeado_antes_de_entregar_json_parcial() -> None:
    """Ollama tambem corta em num_predict: done_reason=length nao vira resposta."""
    payload = {
        "message": {"content": '{"a": '},
        "done": True,
        "done_reason": "length",
        "prompt_eval_count": 10,
        "eval_count": 20,
    }
    pool = UnifiedKeyPool(read_registry=False)
    client = FleumaLLMClient(pool=pool, session_factory=lambda: _FakeHttpSession(payload))

    with pytest.raises(ProviderCallError) as exc:
        await client._call_local_http(  # pylint: disable=protected-access
            model="qwen",
            prompt="p",
            system="",
            max_tokens=64,
            temperature=0.1,
            require_json=True,
            timeout_s=5.0,
        )
    assert "trunc" in str(exc.value).lower()
    assert exc.value.truncated is True


def test_sticky_key_reusa_a_chave_do_pulso_sem_girar_o_cursor() -> None:
    """KV cache: a mesma chave saudavel serve Ida, Reparo e Volta; sem preferencia, o pool gira."""
    pool = UnifiedKeyPool(read_registry=False)
    env = _full_44_key_env()
    pool.reload(read_registry=False, env_override=env)
    chave = env["GEMINI_API_KEY_3"]

    primeira = pool.acquire("gemini_flash_lite", prefer_key=chave)
    assert primeira is not None
    assert primeira.key == chave
    cursor = pool._cursors["gemini_flash_lite"]  # pylint: disable=protected-access
    segunda = pool.acquire("gemini_flash_lite", prefer_key=chave)
    assert segunda is not None
    assert segunda.key == chave
    assert pool._cursors["gemini_flash_lite"] == cursor  # pylint: disable=protected-access

    # O pulso real passa o sha8 mascarado, nunca a chave crua: sem aceitar sha8
    # haveria duplo hash e a afinidade nunca casaria.
    por_sha8 = pool.acquire("gemini_flash_lite", prefer_key=primeira.sha8)
    assert por_sha8 is not None
    assert por_sha8.key == chave
    assert pool._cursors["gemini_flash_lite"] == cursor  # pylint: disable=protected-access

    pool.mark_failure(chave, status_code=503)
    terceira = pool.acquire("gemini_flash_lite", prefer_key=chave)
    assert terceira is not None
    assert terceira.key != chave


@pytest.mark.asyncio
async def test_truncamento_nao_penaliza_a_chave_e_curto_circuita(monkeypatch: pytest.MonkeyPatch) -> None:
    """Truncamento e do orcamento do modelo: nao pode chamar mark_failure nem queimar outra chave."""
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())
    penalizadas: list[str] = []
    original = pool.mark_failure

    def espia(chave: str, **kwargs: object) -> None:
        penalizadas.append(chave)
        original(chave, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(pool, "mark_failure", espia)

    async def gemini_truncado(**_kwargs: object) -> tuple[str, dict[str, object]]:
        raise ProviderCallError("gemini", 200, "truncada", truncated=True)

    async def openrouter_truncado(**_kwargs: object) -> tuple[str, dict[str, object]]:
        raise ProviderCallError("openrouter", 502, "truncada", truncated=True)

    cliente_gem = FleumaLLMClient(pool=pool, transports={"gemini": gemini_truncado})
    with pytest.raises(RuntimeError, match="esgotada"):
        await cliente_gem.complete("p", tier_order=("gemini",))
    cliente_or = FleumaLLMClient(pool=pool, transports={"openrouter": openrouter_truncado})
    with pytest.raises(RuntimeError, match="esgotada"):
        await cliente_or.complete("p", tier_order=("openrouter",))
    assert penalizadas == []


@pytest.mark.asyncio
async def test_promocao_bidirecional_de_pool_quando_grupo_esgota() -> None:
    """Esgotar um grupo Gemini promove o outro automaticamente, sem o chamador trocar o nome."""
    entregues: list[str] = []

    async def transporte(**kwargs: object) -> tuple[str, dict[str, object]]:
        entregues.append(str(kwargs["key"]))
        return "ok-promovido", {"promptTokenCount": 10}

    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())
    client = FleumaLLMClient(pool=pool, transports={"gemini": transporte})

    # flash-lite esgotado individualmente -> promove decision (mesmo pedindo flash_lite).
    for chave in pool.group_keys("gemini_flash_lite"):
        pool.mark_failure(chave, status_code=401)
    await client.complete("p", tier_order=("gemini",), gemini_group="gemini_flash_lite")
    assert entregues[-1] in pool.group_keys("gemini_decision")

    # inverso: decision + fallback esgotados -> promove flash-lite.
    pool2 = UnifiedKeyPool(read_registry=False)
    pool2.reload(read_registry=False, env_override=_full_44_key_env())
    entregues.clear()
    client2 = FleumaLLMClient(pool=pool2, transports={"gemini": transporte})
    for grupo in ("gemini_decision", "gemini_decision_fallback"):
        for chave in pool2.group_keys(grupo):
            pool2.mark_failure(chave, status_code=401)
    await client2.complete("p", tier_order=("gemini",), gemini_group="gemini_decision")
    assert entregues[-1] in pool2.group_keys("gemini_flash_lite")


@pytest.mark.asyncio
async def test_failover_multiprojeto_gcp_pula_apenas_o_projeto_bloqueado() -> None:
    env = _full_44_key_env()
    env["GEMINI_PROJECT_MAP"] = json.dumps({"GEMINI_API_KEY_1": "projects/111", "GEMINI_API_KEY_2": "projects/222"})
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=env)
    chamadas: list[str] = []

    async def transporte(**kwargs: object) -> tuple[str, dict[str, object]]:
        chamadas.append(str(kwargs["key"]))
        if len(chamadas) == 1:
            raise ProviderCallError("gemini", 429, "resource_exhausted", project_exhausted=True)
        return "ok-B", {"promptTokenCount": 1}

    client = FleumaLLMClient(pool=pool, transports={"gemini": transporte})
    resp = await client.complete("p", tier_order=("gemini",), sticky_key=env["GEMINI_API_KEY_1"])
    assert resp.text == "ok-B"
    assert len(chamadas) == 2


@pytest.mark.asyncio
async def test_429_de_projeto_unico_nao_repete_no_mesmo_projeto() -> None:
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())
    gemini_calls: list[str] = []

    async def gemini_429(**kwargs: object) -> tuple[str, dict[str, object]]:
        gemini_calls.append(str(kwargs["key"]))
        raise ProviderCallError("gemini", 429, "resource_exhausted", project_exhausted=True)

    async def local_ok(**_kwargs: object) -> tuple[str, dict[str, object]]:
        return "ok-local", {}

    client = FleumaLLMClient(pool=pool, transports={"gemini": gemini_429, "local": local_ok})
    resp = await client.complete("p", tier_order=("gemini", "local"))
    assert resp.tier == "local"
    assert len(gemini_calls) == 1


@pytest.mark.asyncio
async def test_400_api_key_invalid_revoga_mas_400_generico_nao() -> None:
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())
    roteiro: list[object] = [ProviderCallError("gemini", 400, "API_KEY_INVALID", invalid_key=True), "ok"]

    async def transporte(**_kwargs: object) -> tuple[str, dict[str, object]]:
        valor = roteiro.pop(0)
        if isinstance(valor, ProviderCallError):
            raise valor
        return str(valor), {"promptTokenCount": 1}

    client = FleumaLLMClient(pool=pool, transports={"gemini": transporte})
    resp = await client.complete("p", tier_order=("gemini",))
    assert resp.text == "ok"
    assert sum(1 for t in pool.telemetry("gemini_flash_lite") if t["is_revoked"]) == 1

    pool2 = UnifiedKeyPool(read_registry=False)
    pool2.reload(read_registry=False, env_override=_full_44_key_env())

    async def transporte_payload(**_kwargs: object) -> tuple[str, dict[str, object]]:
        raise ProviderCallError("gemini", 400, "invalid argument: contents")

    client2 = FleumaLLMClient(pool=pool2, transports={"gemini": transporte_payload})
    with pytest.raises(RuntimeError, match="esgotada"):
        await client2.complete("p", tier_order=("gemini",))
    assert all(not t["is_revoked"] for t in pool2.telemetry("gemini_flash_lite"))


@pytest.mark.asyncio
async def test_spillover_individual_entre_tiers_openrouter() -> None:
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())
    for chave in pool.group_keys("openrouter_t1"):
        pool.mark_failure(chave, status_code=401)
    entregues: list[str] = []

    async def transporte(**kwargs: object) -> tuple[str, dict[str, object]]:
        entregues.append(str(kwargs["key"]))
        return "ok-t2", {"prompt_tokens": 1}

    client = FleumaLLMClient(pool=pool, transports={"openrouter": transporte})
    resp = await client.complete("p", tier_order=("openrouter",), openrouter_tier=1)
    assert resp.text == "ok-t2"
    assert entregues[-1] in pool.group_keys("openrouter_t2")
    assert entregues[-1] not in pool.group_keys("openrouter_dedicated")


@pytest.mark.asyncio
async def test_402_openrouter_bloqueia_conta_unica_e_pivota_de_tier() -> None:
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())
    tentativas: list[str] = []

    async def or_402(**kwargs: object) -> tuple[str, dict[str, object]]:
        tentativas.append(str(kwargs["key"]))
        raise ProviderCallError("openrouter", 402, "insufficient credits")

    async def local_ok(**_kwargs: object) -> tuple[str, dict[str, object]]:
        return "ok-local", {}

    client = FleumaLLMClient(pool=pool, transports={"openrouter": or_402, "local": local_ok})
    resp = await client.complete("p", tier_order=("openrouter", "local"), openrouter_tier=1)
    assert resp.tier == "local"
    assert len(tentativas) == 1


def _write_key_health(path: Path, payload: dict[str, object], mtime_ns: int | None = None) -> None:
    path.write_text(json.dumps(payload), encoding="utf-8")
    if mtime_ns is not None:
        os.utime(path, ns=(mtime_ns, mtime_ns))


def test_key_health_bridge_quarantine_expiry_and_windows(tmp_path: Path) -> None:
    kh_file = tmp_path / "key-health.json"
    env = _full_44_key_env()
    sha1 = key_sha8(env["GEMINI_API_KEY_1"])
    sha2 = key_sha8(env["GEMINI_API_KEY_2"])
    wall = [1_700_000_000.0]

    _write_key_health(
        kh_file,
        {
            "schema": "sota-key-health/v1",
            "overrides": {"promoted": [], "demoted": [], "quarantine": {sha1: wall[0] + 60.0}},
            "windows": {f"{sha2}:gemini-3.8-flash-tts": wall[0] + 120.0},
            "metrics": {},
        },
    )

    pool = UnifiedKeyPool(read_registry=False, key_health_path=kh_file, wall_clock=lambda: wall[0])
    pool.reload(read_registry=False, env_override=env)

    assert pool.available_count("gemini_flash_lite") == 4
    assert pool.available_count("gemini_flash_lite", model="models/gemini-3.8-flash-tts") == 3
    chosen = pool.acquire("gemini_flash_lite", model="gemini-3.8-flash-tts")
    assert chosen is not None
    assert chosen.sha8 not in {sha1, sha2}
    # prefer_key nao pode furar quarentena externa
    pinned = pool.acquire("gemini_flash_lite", prefer_key=sha1)
    assert pinned is not None
    assert pinned.sha8 != sha1

    wall[0] += 150.0
    assert pool.available_count("gemini_flash_lite", model="gemini-3.8-flash-tts") == 5


def test_key_health_bridge_promoted_demoted_and_revoked(tmp_path: Path) -> None:
    kh_file = tmp_path / "key-health.json"
    env = _full_44_key_env()
    sha1 = key_sha8(env["GEMINI_API_KEY_1"])
    sha2 = key_sha8(env["GEMINI_API_KEY_2"])
    sha5 = key_sha8(env["GEMINI_API_KEY_5"])

    _write_key_health(
        kh_file,
        {
            "schema": "sota-key-health/v1",
            "overrides": {"promoted": [sha5], "demoted": [sha1], "quarantine": {}},
            "windows": {},
            "metrics": {sha2: {"lastError": "gemini HTTP 400: API_KEY_INVALID"}},
        },
    )

    pool = UnifiedKeyPool(read_registry=False, key_health_path=kh_file, wall_clock=lambda: 1_700_000_000.0)
    pool.reload(read_registry=False, env_override=env)

    assert pool.available_count("gemini_flash_lite") == 4
    first = pool.acquire("gemini_flash_lite", adaptive=True)
    assert first is not None
    assert first.sha8 == sha5

    tel = {row["sha8"]: row for row in pool.telemetry("gemini_flash_lite")}
    assert tel[sha2]["is_revoked"] is True
    assert tel[sha2]["available"] is False
    assert tel[sha5]["health_score"] > tel[sha1]["health_score"]
    overview = pool.telemetry_overview()["gemini_flash_lite"]
    assert overview["revoked"] == 1
    assert overview["available"] == 4


def test_key_health_bridge_mtime_hot_reload_and_fail_open(tmp_path: Path) -> None:
    kh_file = tmp_path / "key-health.json"
    env = _full_44_key_env()
    sha1 = key_sha8(env["GEMINI_API_KEY_1"])

    pool = UnifiedKeyPool(read_registry=False, key_health_path=kh_file, wall_clock=lambda: 1_700_000_000.0)
    pool.reload(read_registry=False, env_override=env)
    assert pool.available_count("gemini_flash_lite") == 5

    kh_file.write_text("{corrupt json", encoding="utf-8")
    os.utime(kh_file, ns=(1_700_000_001_000_000_000, 1_700_000_001_000_000_000))
    assert pool.available_count("gemini_flash_lite") == 5

    _write_key_health(
        kh_file,
        {"schema": "other/v99", "overrides": {"quarantine": {sha1: 9_999_999_999.0}}},
        mtime_ns=1_700_000_002_000_000_000,
    )
    assert pool.available_count("gemini_flash_lite") == 5

    _write_key_health(
        kh_file,
        {
            "schema": "sota-key-health/v1",
            "overrides": {"promoted": [], "demoted": [], "quarantine": {sha1: 1_700_000_500.0}},
            "windows": {},
            "metrics": {},
        },
        mtime_ns=1_700_000_003_000_000_000,
    )
    assert pool.available_count("gemini_flash_lite") == 4


def test_key_health_bridge_isolation_and_disable_sentinels(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    kh_file = tmp_path / "host-key-health.json"
    env = _full_44_key_env()
    sha1 = key_sha8(env["GEMINI_API_KEY_1"])
    _write_key_health(
        kh_file,
        {
            "schema": "sota-key-health/v1",
            "overrides": {"promoted": [], "demoted": [], "quarantine": {sha1: 9_999_999_999.0}},
            "windows": {},
            "metrics": {},
        },
    )
    monkeypatch.setenv("SOTA_KEY_HEALTH_PATH", str(kh_file))

    pool = UnifiedKeyPool(read_registry=False, wall_clock=lambda: 1_700_000_000.0)
    pool.reload(read_registry=False, env_override=env)
    assert pool.available_count("gemini_flash_lite") == 5

    pool.reload(read_registry=False, env_override={**env, "SOTA_KEY_HEALTH_PATH": str(kh_file)})
    assert pool.available_count("gemini_flash_lite") == 4

    assert default_key_health_path({"SOTA_KEY_HEALTH_PATH": "off"}) is None
