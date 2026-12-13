"""Testes do motor RL persistente, devolutorio aninhado e consulta ao Arcabouco Orca."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts.ops import orca_bridge, orca_rl

SITE_ROOT = Path(__file__).resolve().parents[1]


def test_role_weights_somam_um_e_mapeamento_inclui_fio_e_tinsel() -> None:
    assert set(orca_rl.ROLE_RL_WEIGHTS) == set(orca_rl.BOT_DIR_MAP)
    for bot, weights in orca_rl.ROLE_RL_WEIGHTS.items():
        assert pytest.approx(sum(weights.values()), abs=1e-9) == 1.0, bot
    assert orca_rl.normalize_bot_name("bot:tinsel") == "Fio"
    assert orca_rl.normalize_bot_name("FIO") == "Fio"
    assert orca_rl.BOT_DIR_MAP["Fio"] == "tinsel"


def test_compute_rl_reward_personalizado_por_papel() -> None:
    sig_ars = orca_rl.RLSignalInput(
        bot="Ars",
        request_id="req_111122223333",
        tier="L1",
        verdict="pass",
        eta_s=120.0,
        actual_s=100.0,
        evidence_count=3,
        not_verified_declared=True,
        contract_valid=True,
        devolutorio_present=True,
    )
    res_perfect = orca_rl.compute_rl_reward(sig_ars)
    assert res_perfect["total"] == 1.0
    assert res_perfect["eta_ratio"] == pytest.approx(100.0 / 120.0, rel=1e-4)

    sig_weak_evidence = orca_rl.RLSignalInput(
        bot="Ars",
        request_id="req_111122223334",
        tier="L1",
        verdict="pass",
        eta_s=100.0,
        actual_s=100.0,
        evidence_count=0,
        not_verified_declared=False,
        contract_valid=True,
        devolutorio_present=True,
    )
    sig_aeris_slow = orca_rl.RLSignalInput(
        bot="Aeris",
        request_id="req_111122223335",
        tier="L1",
        verdict="pass",
        eta_s=50.0,
        actual_s=200.0,
        evidence_count=2,
        not_verified_declared=True,
        contract_valid=True,
        devolutorio_present=True,
    )
    assert orca_rl.compute_rl_reward(sig_weak_evidence)["total"] < 0.5
    assert orca_rl.compute_rl_reward(sig_aeris_slow)["total"] < 0.7


def test_record_ema_escalonamento_3x_6x_e_sync_homes(tmp_path: Path) -> None:
    ledger = tmp_path / "orca_rl_ledger.jsonl"
    bots_root = tmp_path / "bots"
    conductors = ("antigravity", "claude-code", "codex", "devin", "opencode", "hermes")

    for idx, cond in enumerate(conductors):
        orca_rl.record_rl_event(
            orca_rl.RLSignalInput(
                bot="tinsel",
                request_id=f"req_{idx:012x}",
                tier="L1",
                verdict="pass",
                origin_conductor=cond,
                eta_s=100.0,
                actual_s=95.0,
                evidence_count=2,
                not_verified_declared=True,
                contract_valid=True,
                devolutorio_present=True,
                deviation_class="chat_timeout",
                positive_pattern="Relay limpo",
                correction_note="Usar wait >= 120s",
                timestamp=f"2026-12-13T10:0{idx}:00-03:00",
            ),
            ledger_path=ledger,
        )

    for idx in range(3):
        orca_rl.record_rl_event(
            orca_rl.RLSignalInput(
                bot="Argus",
                request_id=f"req_a{idx:011x}",
                tier="L1",
                verdict="pass",
                origin_conductor="claude-code",
                eta_s=60.0,
                actual_s=60.0,
                evidence_count=3,
                not_verified_declared=True,
                contract_valid=True,
                devolutorio_present=True,
                deviation_class="exec_policy_flag",
                correction_note="Invocar via & <caminho.ps1>",
            ),
            ledger_path=ledger,
        )

    summary = orca_rl.summarize_rl_profiles(ledger)
    assert summary["total_events"] == 9
    fio = summary["bots"]["Fio"]
    assert fio["escalation"] == "tier1_2330"
    assert fio["conductors_observed"] == sorted(conductors)
    assert summary["bots"]["Argus"]["escalation"] == "virtus"

    synced = orca_rl.sync_bot_rl_profiles(bots_root=bots_root, ledger_path=ledger)
    assert synced["status"] == "ok"
    fio_profile = (bots_root / "tinsel" / "memory" / "rl-profile.md").read_text(encoding="utf-8")
    assert "tier1_2330" in fio_profile
    assert "Usar wait >= 120s" in fio_profile


def test_validate_handoff_response_suporta_devolutorio_aninhado() -> None:
    payload_dict = {
        "schema_version": "1.0",
        "request_id": "req_abcdef012345",
        "tier": "L2",
        "bot": "Ars",
        "verdict": "pass",
        "changed": [],
        "evidence": ["pytest ok"],
        "not_verified": ["deploy remoto"],
        "residuals": [],
        "conductor": "orca-bot",
        "hop_count": 1,
        "devolutorio": {
            "aprendizado": "Controle negativo estrutural evitou regressao.",
            "ajuste_sugerido": "Manter exigencia de fontes primarias.",
            "propagacao_memoria": "memory/rl-profile.md atualizado",
            "gatilhos_arcabouco": ["devolutorio", "rl"],
        },
    }
    fenced = f"Relatorio curto.\n```json\n{json.dumps(payload_dict, ensure_ascii=False, indent=2)}\n```\nFim."
    ok, errs, parsed = orca_bridge.validate_handoff_response(
        fenced,
        expected_request_id="req_abcdef012345",
        require_devolutorio=True,
    )
    assert ok is True, errs
    assert parsed is not None
    assert parsed["devolutorio"]["gatilhos_arcabouco"] == ["devolutorio", "rl"]

    sem_dev = dict(payload_dict)
    del sem_dev["devolutorio"]
    ok_missing, errs_missing, _ = orca_bridge.validate_handoff_response(sem_dev, require_devolutorio=True)
    assert ok_missing is False
    assert any("devolutorio" in e for e in errs_missing)


def test_query_orca_registry_filtra_por_palavra_chave_e_categoria() -> None:
    res_kw = orca_bridge.query_orca_registry(keyword="suite_amarela")
    assert res_kw["ok"] is True
    assert res_kw["matched"] == 1
    assert res_kw["matches"][0]["source"] == "Site/scripts/ops/suite_verde.py"

    res_cat = orca_bridge.query_orca_registry(category="aprendizagem")
    assert res_cat["ok"] is True
    assert res_cat["matched"] == 2
    assert {m["source"] for m in res_cat["matches"]} == {
        "Site/scripts/ops/orca_rl.py",
        "Site/data/orca_rl_ledger.jsonl",
    }

    schema = json.loads((SITE_ROOT / "schemas" / "orca_handoff_contract.schema.json").read_text(encoding="utf-8"))
    assert "devolutorio" in schema["$defs"]
    assert "devolutorio" in schema["$defs"]["handoffResponse"]["properties"]
