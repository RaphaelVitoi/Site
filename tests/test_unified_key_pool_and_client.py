"""Suite hermetica para llm/key_pool.py, llm/client.py e llm/key_observatory.py (Etapa 2)."""

from __future__ import annotations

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
from llm.key_pool import UnifiedKeyPool, key_sha8, mask_secret, read_windows_registry_env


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


def test_gemini_thinking_level_pinned_to_low_for_measured_models() -> None:
    """3.8-flash rejeita 'minimal' (HTTP 400); 'low' e aceito pelos dois modelos 3.x."""
    assert _gemini_thinking_config("gemini-3.5-flash-lite") == {"thinkingLevel": "low"}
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
async def test_client_3_tier_cascade_local_to_gemini_to_openrouter() -> None:
    pool = UnifiedKeyPool(read_registry=False)
    pool.reload(read_registry=False, env_override=_full_44_key_env())
    calls: list[str] = []

    async def fake_local(**_kwargs):
        calls.append("local")
        raise ProviderCallError("local", 503, "ollama offline")

    async def fake_gemini(**_kwargs):
        calls.append("gemini")
        raise ProviderCallError("gemini", 429, "RESOURCE_EXHAUSTED", retry_after_s=30.0, project_exhausted=True)

    async def fake_openrouter(**kwargs):
        calls.append(f"openrouter:{key_sha8(kwargs['key'])}")
        return "veredito-tier3", {"total_tokens": 77}

    client = FleumaLLMClient(
        pool=pool,
        transports={"local": fake_local, "gemini": fake_gemini, "openrouter": fake_openrouter},
    )
    resp = await client.pulse("scintilla", "diagnosticar regressao")

    assert resp.text == "veredito-tier3"
    assert resp.tier == "openrouter"
    assert calls[:2] == ["local", "gemini"]
    assert len(calls) == 3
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
    assert r_scintilla.tier == "local"
    assert r_acies.tier == "gemini"
    assert r_crux.tier == "gemini"
    assert r_cauter.tier == "local"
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
