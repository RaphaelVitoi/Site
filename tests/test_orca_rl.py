"""Testes do motor RL persistente, devolutorio aninhado e consulta ao Arcabouco Orca."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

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
                eta_source="executor_declared",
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
                eta_source="aeris_cell",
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


def _handoff_payload_base() -> dict[str, object]:
    return {
        "schema_version": "1.0",
        "request_id": "req_abcdef012345",
        "tier": "L2",
        "bot": "Ars",
        "verdict": "pass",
        "changed": [],
        "evidence": ["pytest ok"],
        "not_verified": ["deploy remoto"],
        "residuals": [],
    }


def test_schema_handoff_declara_eta_s_com_limites_e_mantem_fechado() -> None:
    schema = json.loads((SITE_ROOT / "schemas" / "orca_handoff_contract.schema.json").read_text(encoding="utf-8"))
    handoff = schema["$defs"]["handoffResponse"]
    assert handoff["additionalProperties"] is False
    assert handoff["properties"]["eta_s"] == {"type": "number", "minimum": 0, "maximum": 86400}


@pytest.mark.parametrize("eta_s", [0, 0.0, 120.5, 86400, 86400.0])
def test_validate_handoff_response_aceita_eta_s_valido(eta_s: float) -> None:
    payload = _handoff_payload_base()
    payload["eta_s"] = eta_s
    ok, errs, parsed = orca_bridge.validate_handoff_response(payload)
    assert ok is True, errs
    assert parsed is not None
    assert parsed["eta_s"] == eta_s


@pytest.mark.parametrize(
    "eta_s",
    [True, False, -1, 86400.1, float("nan"), float("inf"), float("-inf"), "120", None],
)
def test_validate_handoff_response_rejeita_eta_s_invalido(eta_s: object) -> None:
    payload = _handoff_payload_base()
    payload["eta_s"] = eta_s
    ok, errs, _ = orca_bridge.validate_handoff_response(payload)
    assert ok is False
    assert any("eta_s" in err for err in errs), errs


def test_validate_handoff_response_rejeita_campo_fora_do_contrato() -> None:
    payload = _handoff_payload_base()
    payload["eta_s"] = 10.0
    payload["campo_extra"] = 1
    ok, errs, _ = orca_bridge.validate_handoff_response(payload)
    assert ok is False
    assert any("Campos fora do contrato" in err for err in errs), errs


def test_eta_s_none_e_ratio_neutro_sem_actual() -> None:
    """B1: eta_s=None (sem default 120s) => _score_eta_calibration neutro (0.0, None)."""
    assert orca_rl._score_eta_calibration(None, None) == (0.0, None)
    assert orca_rl._score_eta_calibration(None, 100.0) == (0.0, None)
    sig = orca_rl.RLSignalInput(bot="Fio", request_id="req_eta", tier="L1", verdict="pass")  # eta_s default None
    assert sig.eta_s is None
    assert sig.eta_source is None
    res = orca_rl.compute_rl_reward(sig)
    assert res["eta_ratio"] is None


def test_record_rl_event_exige_actual_s_ou_motivo(tmp_path: Path) -> None:
    """B2: record_rl_event exige actual_s OU actual_unknown_reason; sem ambos ValueError antes de escrever."""
    ledger = tmp_path / "rl.jsonl"
    sig_sem = orca_rl.RLSignalInput(bot="Fio", request_id="req_sem", tier="L1", verdict="pass")
    try:
        orca_rl.record_rl_event(sig_sem, ledger_path=ledger)
    except ValueError:
        pass
    else:
        raise AssertionError("deveria levantar ValueError sem actual_s nem motivo")
    assert not ledger.exists()  # nada gravado antes da validacao

    # Aceita actual_unknown_reason sem actual_s medido.
    sig_motivo = orca_rl.RLSignalInput(
        bot="Fio", request_id="req_motivo", tier="L1", verdict="pass", actual_unknown_reason="stamp_unavailable"
    )
    orca_rl.record_rl_event(sig_motivo, ledger_path=ledger)
    assert ledger.exists()
    gravado = json.loads(ledger.read_text(encoding="utf-8").splitlines()[-1])
    assert gravado["actual_unknown_reason"] == "stamp_unavailable"

    # Motivo invalido tambem falha antes de escrever.
    sig_bad = orca_rl.RLSignalInput(
        bot="Fio", request_id="req_bad", tier="L1", verdict="pass", actual_unknown_reason="qualquer_coisa"
    )
    try:
        orca_rl.record_rl_event(sig_bad, ledger_path=ledger)
    except ValueError:
        pass
    else:
        raise AssertionError("deveria levantar ValueError para actual_unknown_reason invalido")

    # R2: eta_s presente sem eta_source falha em record_rl_event ANTES de escrever.
    antes = ledger.read_text(encoding="utf-8")
    sig_eta = orca_rl.RLSignalInput(
        bot="Fio",
        request_id="req_eta_sem_fonte",
        tier="L1",
        verdict="pass",
        eta_s=120.0,
        actual_unknown_reason="pending_close",
    )
    try:
        orca_rl.record_rl_event(sig_eta, ledger_path=ledger)
    except ValueError:
        pass
    else:
        raise AssertionError("deveria levantar ValueError para eta_s sem eta_source")
    assert ledger.read_text(encoding="utf-8") == antes


def test_cli_rl_record_subprocess_rejeita_sem_actual_e_aceita_com_eta_source(tmp_path: Path) -> None:
    """R4: CLI rl-record real (subprocess) rejeita sem actual/motivo e sem eta_source; aceita completo."""
    ledger = tmp_path / "cli_rl.jsonl"
    script = SITE_ROOT / "scripts" / "ops" / "orca_bridge.py"
    base = [
        sys.executable,
        str(script),
        "rl-record",
        "--bot",
        "Fio",
        "--request-id",
        "req_cli_rl",
        "--tier",
        "L1",
        "--verdict",
        "pass",
        "--ledger",
        str(ledger),
        "--json",
    ]

    def _run(extra: list[str]) -> subprocess.CompletedProcess[str]:
        return subprocess.run([*base, *extra], cwd=str(SITE_ROOT), capture_output=True, text=True, timeout=120)

    sem_actual = _run([])
    assert sem_actual.returncode != 0, sem_actual.stdout
    assert not ledger.exists()

    eta_sem_fonte = _run(["--eta-s", "120", "--actual-s", "100"])
    assert eta_sem_fonte.returncode != 0, eta_sem_fonte.stdout
    assert not ledger.exists()

    entradas_invalidas = [
        ["--actual-s", "-1"],
        ["--actual-s", "nan"],
        ["--actual-s", "inf"],
        ["--eta-s", "-1", "--eta-source", "executor_declared"],
        ["--eta-s", "nan", "--eta-source", "executor_declared"],
        ["--eta-s", "inf", "--eta-source", "executor_declared"],
        ["--actual-s", "1", "--actual-unknown-reason", "stamp_unavailable"],
        ["--started-at", "2026-12-21T00:00:00Z", "--actual-unknown-reason", "pending_close"],
        ["--evidence-count", "-1"],
    ]
    for entrada in entradas_invalidas:
        precisa_motivo = "--actual-s" not in entrada and "--actual-unknown-reason" not in entrada
        rejeitada = _run([*entrada, "--actual-unknown-reason", "pending_close"] if precisa_motivo else entrada)
        assert rejeitada.returncode != 0, (entrada, rejeitada.stdout)
        assert not ledger.exists()

    aceito = _run(["--eta-s", "120", "--eta-source", "executor_declared", "--actual-s", "100"])
    assert aceito.returncode == 0, aceito.stdout + aceito.stderr
    gravado = json.loads(ledger.read_text(encoding="utf-8").splitlines()[-1])
    assert gravado["eta_source"] == "executor_declared"
    assert gravado["actual_s"] == 100.0


def test_selo_de_despacho_deriva_actual_s_em_vez_de_stamp_unavailable(tmp_path: Path) -> None:
    selos = tmp_path / "selos.jsonl"
    orca_rl.register_dispatch_stamp("req_selo01", path=selos, now=1000.0)
    orca_rl.register_dispatch_stamp("req_selo01", path=selos, now=2000.0)  # primeiro selo vence
    assert orca_rl.elapsed_since_dispatch("req_selo01", path=selos, now=1042.5) == 42.5
    assert orca_rl.elapsed_since_dispatch("req_inexistente", path=selos, now=1042.5) is None
    assert orca_rl.elapsed_since_dispatch("req_selo01", path=tmp_path / "nao_existe.jsonl", now=1.0) is None


def test_selo_guarda_o_eta_declarado_e_o_primeiro_vence(tmp_path: Path) -> None:
    """O estimate e do despachante: fica no selo e o rl-record o herda."""
    selos = tmp_path / "selos.jsonl"
    orca_rl.register_dispatch_stamp("req_eta01", path=selos, now=1000.0, eta_s=90.0)
    orca_rl.register_dispatch_stamp("req_eta01", path=selos, now=2000.0, eta_s=30.0)
    orca_rl.register_dispatch_stamp("req_sem_eta", path=selos, now=3000.0)
    assert orca_rl.eta_at_dispatch("req_eta01", path=selos) == 90.0
    assert orca_rl.eta_at_dispatch("req_sem_eta", path=selos) is None
    assert orca_rl.eta_at_dispatch("req_inexistente", path=selos) is None
    assert orca_rl.eta_at_dispatch("req_eta01", path=tmp_path / "nao_existe.jsonl") is None


@pytest.mark.parametrize(
    ("eta", "invalido"), [(None, False), (0.0, False), (120.5, False), (-1.0, True), (float("nan"), True)]
)
def test_eta_invalido_e_a_mesma_regra_no_despacho_e_no_fechamento(eta: float | None, invalido: bool) -> None:
    assert (orca_bridge._eta_invalido(eta) is not None) is invalido


def test_despacho_recusa_eta_invalido_antes_de_qualquer_efeito() -> None:
    """Sem a validacao antecipada, o selo guardaria o valor e so o rl-record quebraria."""
    with pytest.raises(ValueError, match="eta-s"):
        orca_bridge.dispatch_to_bot("bot:Fio", "L1", "assunto", "tarefa", orca_bridge.DispatchRequest(eta_s=-1.0))


def test_mailbox_recusa_eta_invalido_antes_de_trava_e_lease(monkeypatch: pytest.MonkeyPatch) -> None:
    """O mailbox adquire lease antes de delegar: a recusa tem de vir antes de qualquer efeito."""

    def _proibido(*_args: object, **_kwargs: object) -> None:
        raise AssertionError("efeito colateral executado antes da validacao de eta_s")

    monkeypatch.setattr(orca_bridge, "check_worktree_write_lock", _proibido)
    monkeypatch.setattr(orca_bridge, "acquire_worktree_lease", _proibido)
    with pytest.raises(ValueError, match="eta-s"):
        orca_bridge.dispatch_via_fio_mailbox(
            "bot:Fio", "L2", "assunto", "tarefa", orca_bridge.DispatchRequest(eta_s=float("nan"))
        )


def test_despacho_lavra_rl_do_hop_com_eta_e_sem_duplicar(tmp_path: Path) -> None:
    """O hop real vira evento com actual_s medido e eta herdado; request repetido nao duplica."""
    ledger = tmp_path / "rl.jsonl"
    resposta = {"verdict": "pass", "evidence": ["a", "b"], "devolutorio": {"aprendizado": "x"}}

    def _lavrar(destino: Path) -> dict[str, object] | None:
        return orca_bridge._lavrar_rl_do_despacho(
            recipient="bot:Virtus",
            request_id="req_hop1234567",
            tier="L2",
            origin_conductor="opencode",
            eta_s=90.0,
            actual_s=61.5,
            parsed_response=resposta,
            validation_errors=[],
            ledger_path=destino,
        )

    gravado = _lavrar(ledger)
    assert gravado is not None
    assert (gravado["eta_s"], gravado["eta_source"], gravado["actual_s"]) == (90.0, "executor_declared", 61.5)
    dimensoes = gravado["dimensions"]
    assert isinstance(dimensoes, dict)
    assert dimensoes["eta_calibration"] > 0
    assert _lavrar(ledger) is None
    assert len(orca_rl.load_rl_events(ledger)) == 1


def test_rl_record_herda_eta_do_selo_sem_sobrescrever_o_explicito(monkeypatch: pytest.MonkeyPatch) -> None:
    """Heranca so quando o fechamento nao declara; o estimate herdado e do executor."""
    import argparse  # noqa: PLC0415

    monkeypatch.setattr(orca_rl, "eta_at_dispatch", lambda rid: 90.0 if rid == "req_herda" else None)
    herdado = argparse.Namespace(eta_s=None, eta_source=None, request_id="req_herda")
    orca_bridge._resolve_eta_s(herdado)
    assert herdado.eta_s == 90.0
    assert herdado.eta_source == "executor_declared"

    explicito = argparse.Namespace(eta_s=45.0, eta_source="aeris_cell", request_id="req_herda")
    orca_bridge._resolve_eta_s(explicito)
    assert (explicito.eta_s, explicito.eta_source) == (45.0, "aeris_cell")

    sem_selo = argparse.Namespace(eta_s=None, eta_source=None, request_id="req_sem_selo")
    orca_bridge._resolve_eta_s(sem_selo)
    assert sem_selo.eta_s is None


def test_selo_clampa_salto_negativo_de_relogio(tmp_path: Path) -> None:
    selos = tmp_path / "selos.jsonl"
    orca_rl.register_dispatch_stamp("req_relogio", path=selos, now=1000.0)
    assert orca_rl.elapsed_since_dispatch("req_relogio", path=selos, now=900.0) == 0.0


def test_selo_rotaciona_mantendo_os_recentes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    selos = tmp_path / "selos.jsonl"
    monkeypatch.setattr(orca_rl, "DISPATCH_STAMPS_MAX_LINES", 3)
    monkeypatch.setattr(orca_rl, "DISPATCH_STAMPS_MAX_BYTES", 1)
    for indice in range(5):
        orca_rl.register_dispatch_stamp(f"req_{indice}", path=selos, now=float(indice))
    linhas = selos.read_text(encoding="utf-8").splitlines()
    assert len(linhas) <= orca_rl.DISPATCH_STAMPS_MAX_LINES + 1
    assert "req_4" in linhas[-1]
    assert "req_0" not in "\n".join(linhas)


def test_load_tolera_linha_corrompida_e_quarentena_sem_reescrever(tmp_path: Path) -> None:
    """Linha rasgada nao derruba os leitores; strict denuncia e a quarentena extrai o bruto."""
    ledger = tmp_path / "rl.jsonl"
    row = {"bot": "Argus", "request_id": "req_ok", "sequence": 0, "reward": 0.5}
    ledger.write_text(
        json.dumps(row)
        + "\n"
        + '{"quebrado": '
        + "\n"
        + json.dumps({**row, "request_id": "req_ok2", "sequence": 1})
        + "\n",
        encoding="utf-8",
    )
    events = orca_rl.load_rl_events(ledger)
    assert [ev["request_id"] for ev in events] == ["req_ok", "req_ok2"]
    with pytest.raises(ValueError, match="corrompida"):
        orca_rl.load_rl_events(ledger, strict=True)

    antes = ledger.read_text(encoding="utf-8")
    quarentena = orca_rl.quarantine_corrupt_lines(ledger)
    assert quarentena["corrupt_count"] == 1
    assert quarentena["lines"] == [2]
    bruto = Path(quarentena["quarantine_path"]).read_text(encoding="utf-8")
    assert json.loads(bruto.splitlines()[0])["raw"] == '{"quebrado": '
    assert ledger.read_text(encoding="utf-8") == antes  # append-only: ledger nunca reescrito

    summary = orca_rl.summarize_rl_profiles(ledger)
    assert summary["total_events"] == 2
    assert summary["corrupt_lines"] == 1


def test_record_idempotente_por_bot_e_request_com_recorded_at(tmp_path: Path) -> None:
    """Repetir o fechamento nao duplica; mesmo request em outro bot e hop legitimo."""
    ledger = tmp_path / "rl.jsonl"

    def _sig(bot: str) -> orca_rl.RLSignalInput:
        return orca_rl.RLSignalInput(
            bot=bot,
            request_id="req_dup0000001",
            tier="L1",
            verdict="pass",
            actual_s=10.0,
            timestamp="2026-12-27T00:00:00+00:00",
        )

    first = orca_rl.record_rl_event(_sig("Argus"), ledger_path=ledger)
    assert first["sequence"] == 0
    assert first["recorded_at"]  # instante do append, nao o timestamp do chamador

    again = orca_rl.record_rl_event(_sig("Argus"), ledger_path=ledger)
    assert again["duplicate"] is True
    assert again["sequence"] == 0

    other_bot = orca_rl.record_rl_event(_sig("Virtus"), ledger_path=ledger)
    assert "duplicate" not in other_bot
    assert other_bot["sequence"] == 1

    persisted = orca_rl.load_rl_events(ledger)
    assert len(persisted) == 2
    assert all("duplicate" not in row for row in persisted)


def test_record_concorrente_atribui_sequences_unicas(tmp_path: Path) -> None:
    """Sequence dentro do lock: N fechamentos concorrentes, N sequences distintas."""
    from concurrent.futures import ThreadPoolExecutor  # noqa: PLC0415

    ledger = tmp_path / "rl.jsonl"

    def _record(indice: int) -> dict[str, object]:
        return orca_rl.record_rl_event(
            orca_rl.RLSignalInput(
                bot="Argus",
                request_id=f"req_conc{indice:08x}",
                tier="L1",
                verdict="pass",
                actual_s=1.0,
            ),
            ledger_path=ledger,
        )

    with ThreadPoolExecutor(max_workers=8) as pool:
        recorded = list(pool.map(_record, range(16)))
    assert sorted(row["sequence"] for row in recorded) == list(range(16))
    assert len(orca_rl.load_rl_events(ledger)) == 16


def test_cli_origin_default_opencode_e_flag_not_verified_bipolar() -> None:
    parser = orca_bridge._build_parser()
    base = ["rl-record", "--bot", "Fio", "--request-id", "req_cli0000001", "--tier", "L1", "--verdict", "pass"]
    assert parser.parse_args(base).origin == "opencode"
    assert parser.parse_args(base).not_verified_declared is True
    assert parser.parse_args([*base, "--no-not-verified-declared"]).not_verified_declared is False
    dispatch = parser.parse_args(
        ["dispatch", "--to", "bot:Fio", "--tier", "L1", "--subject", "s", "--task", "tarefa de teste"]
    )
    assert dispatch.origin == "opencode"


def test_cli_rl_record_sem_declarar_not_verified_nao_ganha_bonus(tmp_path: Path) -> None:
    """`--no-not-verified-declared` rebaixa evidence_rigor: o bonus deixa de ser incondicional."""
    ledger = tmp_path / "cli_rl.jsonl"
    script = SITE_ROOT / "scripts" / "ops" / "orca_bridge.py"

    def _run(extra: list[str]) -> dict[str, object]:
        proc = subprocess.run(
            [
                sys.executable,
                str(script),
                "rl-record",
                "--bot",
                "Fio",
                "--request-id",
                "req_cli0000002",
                "--tier",
                "L1",
                "--verdict",
                "pass",
                "--evidence-count",
                "2",
                "--actual-s",
                "10",
                "--ledger",
                str(ledger),
                "--json",
                *extra,
            ],
            cwd=str(SITE_ROOT),
            capture_output=True,
            text=True,
            timeout=120,
        )
        assert proc.returncode == 0, proc.stdout + proc.stderr
        return json.loads(ledger.read_text(encoding="utf-8").splitlines()[-1])

    sem_bonus = _run(["--no-not-verified-declared"])
    assert sem_bonus["not_verified_declared"] is False
    assert sem_bonus["dimensions"]["evidence_rigor"] == pytest.approx(0.4)  # 0.7 base - 0.3 sem declaracao


def test_lavra_respeita_request_repetido_apenas_no_mesmo_bot(tmp_path: Path) -> None:
    """Guarda da lavra por (bot, request_id): outro bot com o mesmo id nao e suprimido."""
    ledger = tmp_path / "rl.jsonl"
    parsed = {"verdict": "pass", "evidence": ["a"], "devolutorio": {"aprendizado": "x"}}

    def _lavrar(recipient: str) -> dict[str, object] | None:
        return orca_bridge._lavrar_rl_do_despacho(
            recipient=recipient,
            request_id="req_hop0000001",
            tier="L1",
            origin_conductor="opencode",
            eta_s=None,
            actual_s=5.0,
            parsed_response=parsed,
            validation_errors=[],
            ledger_path=ledger,
        )

    assert _lavrar("bot:Virtus") is not None
    assert _lavrar("bot:Argus") is not None  # mesmo request_id, hop de outro bot
    assert _lavrar("bot:Virtus") is None  # repeticao no mesmo bot: idempotente
    assert len(orca_rl.load_rl_events(ledger)) == 2


def test_chat_send_sela_e_lavra_o_hop_com_actual_medido(monkeypatch: pytest.MonkeyPatch) -> None:
    """O caminho de chat era o celeiro de `stamp_unavailable`: agora sela e lavra como o dispatch."""
    selos: list[tuple[object, ...]] = []
    lavras: list[dict[str, object]] = []
    monkeypatch.setattr(orca_bridge, "check_worktree_write_lock", lambda *_a, **_k: {"allowed": True, "reason": ""})
    monkeypatch.setattr(orca_rl, "register_dispatch_stamp", lambda *a, **k: selos.append((*a, *k.items())))
    monkeypatch.setattr(orca_bridge, "_run_orca", lambda *_a, **_k: {"result": {"requestId": "send_1"}})
    monkeypatch.setattr(
        orca_bridge,
        "_wait_and_read_chat",
        lambda *_a, **_k: ({}, "reply", {"verdict": "pass", "evidence": ["a", "b"]}, []),
    )

    def _lavrar(**kwargs: object) -> dict[str, object]:
        lavras.append(kwargs)
        return {}

    monkeypatch.setattr(orca_bridge, "_lavrar_rl_do_despacho", _lavrar)

    result = orca_bridge.chat_send_to_bot(
        "bot:Fio",
        "L1",
        "assunto de teste",
        "tarefa de teste do despacho",
        orca_bridge.DispatchRequest(
            origin_conductor="opencode",
            eta_s=60.0,
            wait_seconds=5,
            session_id="orca_session_id:test",
        ),
    )
    assert result["ok"] is True
    assert len(selos) == 1
    assert lavras
    assert lavras[0]["eta_s"] == 60.0
    assert lavras[0]["origin_conductor"] == "opencode"
    assert isinstance(lavras[0]["actual_s"], float)
    assert lavras[0]["actual_s"] >= 0.0


def test_chat_send_recusa_eta_invalido_antes_da_trava(monkeypatch: pytest.MonkeyPatch) -> None:
    def _proibido(*_args: object, **_kwargs: object) -> None:
        raise AssertionError("trava executada antes da validacao de eta_s")

    monkeypatch.setattr(orca_bridge, "check_worktree_write_lock", _proibido)
    with pytest.raises(ValueError, match="eta-s"):
        orca_bridge.chat_send_to_bot(
            "bot:Fio",
            "L1",
            "assunto de teste",
            "tarefa de teste do despacho",
            orca_bridge.DispatchRequest(eta_s=float("nan")),
        )


def _mock_chat_send(monkeypatch: pytest.MonkeyPatch) -> dict[str, list[object]]:
    captured: dict[str, list[object]] = {"release": [], "acquire": []}
    monkeypatch.setattr(orca_bridge, "check_worktree_write_lock", lambda *_a, **_k: {"allowed": True, "reason": ""})
    monkeypatch.setattr(orca_rl, "register_dispatch_stamp", lambda *a, **k: None)
    monkeypatch.setattr(orca_bridge, "_run_orca", lambda *_a, **_k: {"result": {"requestId": "send_1"}})
    monkeypatch.setattr(
        orca_bridge,
        "_wait_and_read_chat",
        lambda *_a, **_k: ({}, "reply", {"verdict": "pass", "evidence": ["a"]}, []),
    )
    monkeypatch.setattr(orca_bridge, "_lavrar_rl_do_despacho", lambda **_k: {})
    monkeypatch.setattr(
        orca_bridge,
        "acquire_worktree_lease",
        lambda *a, **k: captured["acquire"].append((a, k)),
    )
    monkeypatch.setattr(
        orca_bridge,
        "_release_dispatch_lease",
        lambda *a, **k: captured["release"].append((a, k)),
    )
    return captured


def test_chat_send_devolve_lease_no_fecho_sincrono(monkeypatch: pytest.MonkeyPatch) -> None:
    """Hop de escrita com wait devolve o lease adquirido pelo proprio request_id."""
    captured = _mock_chat_send(monkeypatch)
    result = orca_bridge.chat_send_to_bot(
        "bot:Fio",
        "L2",
        "assunto de teste",
        "tarefa de teste do despacho",
        orca_bridge.DispatchRequest(
            origin_conductor="opencode",
            wait_seconds=5,
            session_id="orca_session_id:test",
        ),
    )
    assert result["ok"] is True
    assert len(captured["acquire"]) == 1
    assert len(captured["release"]) == 1
    release_args, _release_kwargs = captured["release"][0]  # type: ignore[misc]
    assert result["request_id"] in release_args


def test_chat_send_wait_zero_mantem_lease_para_o_fanout(monkeypatch: pytest.MonkeyPatch) -> None:
    """Fire-and-forget nao devolve: quem fecha (fanout) e o dono do lease."""
    captured = _mock_chat_send(monkeypatch)
    result = orca_bridge.chat_send_to_bot(
        "bot:Fio",
        "L2",
        "assunto de teste",
        "tarefa de teste do despacho",
        orca_bridge.DispatchRequest(
            origin_conductor="opencode",
            wait_seconds=0,
            session_id="orca_session_id:test",
        ),
    )
    assert len(captured["acquire"]) == 1
    assert captured["release"] == []
    assert result["request_id"]


def test_chat_fanout_devolve_o_lease_no_fecho(monkeypatch: pytest.MonkeyPatch) -> None:
    """O fanout fecha o hop iniciado pelo chat_send wait=0 e devolve o lease."""
    releases: list[tuple[object, ...]] = []
    monkeypatch.setattr(
        orca_bridge,
        "chat_send_to_bot",
        lambda *_a, **_k: {
            "session_id": "orca_session_id:test",
            "send_request_id": "send_1",
            "request_id": "req_fanout000001",
        },
    )
    monkeypatch.setattr(
        orca_bridge,
        "_wait_and_read_chat",
        lambda *_a, **_k: ({}, "reply", {"verdict": "pass", "evidence": ["a"]}, []),
    )
    monkeypatch.setattr(orca_bridge, "_lavrar_rl_do_despacho", lambda **_k: {})
    monkeypatch.setattr(orca_bridge, "_release_dispatch_lease", lambda *a, **_k: releases.append(a))

    results = orca_bridge.chat_fanout(
        [
            {
                "recipient": "bot:Fio",
                "tier": "L2",
                "subject": "assunto de teste",
                "task": "tarefa de teste do despacho",
                "origin_conductor": "opencode",
            }
        ],
        wait_seconds=5,
    )
    assert results[0]["ok"] is True
    assert len(releases) == 1
    assert "req_fanout000001" in releases[0]


def test_validate_devolutorio_contract_and_strict_emission(tmp_path: Path) -> None:
    ok_valid, dev_valid, errs_valid = orca_rl.validate_devolutorio_contract(
        {
            "verdict": "pass",
            "devolutorio": {"summary": "ok", "next": "none"},
            "evidence": ["pytest: 10 passed"],
        }
    )
    assert ok_valid is True
    assert dev_valid is True
    assert errs_valid == []

    ok_info, dev_info, errs_info = orca_rl.validate_devolutorio_contract(
        {"verdict": "info", "devolutorio": "", "evidence": []}
    )
    assert ok_info is False
    assert dev_info is False
    assert "invalid_verdict:info" in errs_info
    assert "missing_devolutorio" in errs_info
    assert "empty_evidence" in errs_info

    # Reject malformed actual_s, event_kind, and timestamp before writing.
    ledger = tmp_path / "strict_rl.jsonl"
    with pytest.raises(ValueError, match="actual_s"):
        orca_rl.record_task_dispatch_event(
            bot="Argus",
            request_id="req_bad_zero",
            tier="L1",
            actual_s=0.0,
            response={"verdict": "pass", "devolutorio": "ok", "evidence": ["e1"]},
            ledger_path=ledger,
        )
    with pytest.raises(ValueError, match="actual_s"):
        orca_rl.record_rl_event(
            orca_rl.RLSignalInput(bot="Argus", request_id="req_nan", tier="L1", verdict="pass", actual_s=float("nan")),
            ledger_path=ledger,
        )
    with pytest.raises(ValueError, match="event_kind"):
        orca_rl.record_rl_event(
            orca_rl.RLSignalInput(
                bot="Argus", request_id="req_kind", tier="L1", verdict="pass", actual_s=1.0, event_kind="unknown"
            ),
            ledger_path=ledger,
        )
    with pytest.raises(ValueError, match="timestamp"):
        orca_rl.record_rl_event(
            orca_rl.RLSignalInput(
                bot="Argus",
                request_id="req_ts",
                tier="L1",
                verdict="pass",
                actual_s=1.0,
                timestamp="not-a-timestamp",
            ),
            ledger_path=ledger,
        )
    assert not ledger.exists()


def test_ten_task_dispatches_pass_temporal_14d_gate_and_isolate_diagnostics(tmp_path: Path) -> None:
    from datetime import UTC, datetime

    from scripts.ops.autopoietic_daily_cycle import evaluate_admissibility_gates

    data_dir = tmp_path / "data"
    data_dir.mkdir()
    ledger = data_dir / "orca_rl_ledger.jsonl"
    now = datetime(2027, 1, 1, 12, 0, tzinfo=UTC)

    for idx in range(10):
        rec = orca_rl.record_task_dispatch_event(
            bot="Argus" if idx % 2 == 0 else "Fio",
            request_id=f"req_p13_{idx:03d}",
            tier="L1",
            actual_s=12.5 + idx,
            eta_s=15.0,
            eta_source="executor_declared",
            response={
                "verdict": "pass",
                "devolutorio": f"Entregue item {idx}.",
                "evidence": [f"ev_{idx}_a", f"ev_{idx}_b"],
            },
            timestamp="2027-01-01T11:00:00+00:00",
            ledger_path=ledger,
        )
        assert rec["contract_valid"] is True
        assert rec["devolutorio_present"] is True
        assert rec["event_kind"] == "task_dispatch"

    # Diagnostic event must be counted separately without polluting EMA reward.
    orca_rl.record_rl_event(
        orca_rl.RLSignalInput(
            bot="Argus",
            request_id="req_diag_001",
            tier="L1",
            verdict="info",
            actual_s=1.0,
            contract_valid=False,
            devolutorio_present=False,
            task_kind="diagnostic",
            event_kind="diagnostic",
            timestamp="2027-01-01T11:05:00+00:00",
        ),
        ledger_path=ledger,
    )
    summary = orca_rl.summarize_rl_profiles(ledger)
    assert summary["bots"]["Argus"]["diagnostic_events_count"] == 1
    assert summary["bots"]["Argus"]["pass_count"] == 5

    # Ensure diagnostic rows are also ignored or kept within null_rate=0 in HAC temporal_14d.
    gate = evaluate_admissibility_gates(base_dir=tmp_path, tests_ok=True, now=now)
    assert gate["orca_rl_ledger"]["freshness_mode"] == "temporal_14d"
    assert gate["orca_rl_ledger"]["valid"] >= 10
    assert gate["passed"] is True


def test_devolutorio_contract_rejects_blank_evidence_and_fabricated_declaration(tmp_path: Path) -> None:
    ok_blank, _, errs = orca_rl.validate_devolutorio_contract(
        {"verdict": "pass", "devolutorio": "ok", "evidence": ["  ", ""]}
    )
    assert ok_blank is False
    assert "empty_evidence" in errs

    ledger = tmp_path / "blank_rl.jsonl"
    rec = orca_rl.record_task_dispatch_event(
        bot="Argus",
        request_id="req_blank_evidence",
        tier="L1",
        actual_s=10.0,
        response={"verdict": "pass", "devolutorio": "resumo", "evidence": ["  ", ""]},
        ledger_path=ledger,
    )
    assert rec["contract_valid"] is False
    assert rec["evidence_count"] == 0
    # Devolutorio presente nao declara nao-verificado: o campo que declara e `not_verified`.
    assert rec["not_verified_declared"] is False

    rec_no_dev = orca_rl.record_task_dispatch_event(
        bot="Argus",
        request_id="req_no_devolutorio",
        tier="L1",
        actual_s=10.0,
        response={"verdict": "pass", "evidence": ["evidencia real"]},
        ledger_path=ledger,
    )
    assert rec_no_dev["contract_valid"] is False
    assert rec_no_dev["not_verified_declared"] is False
    assert rec_no_dev["dimensions"]["evidence_rigor"] < 0.7


def test_not_verified_declared_deriva_da_lista_nao_do_devolutorio(tmp_path: Path) -> None:
    """Devolutorio e obrigatorio no contrato; o bonus so existe se `not_verified` declara algo."""
    ledger = tmp_path / "ledger.jsonl"
    base = {
        "verdict": "pass",
        "evidence": ["pytest ok"],
        "devolutorio": {"aprendizado": "x", "ajuste_sugerido": "y", "propagacao_memoria": "z"},
    }
    com_lista = orca_rl.record_task_dispatch_event(
        bot="Ars",
        request_id="req_nao_verif_a",
        tier="L1",
        actual_s=10.0,
        eta_s=20.0,
        eta_source="executor_declared",
        response={**base, "not_verified": ["deploy remoto"]},
        ledger_path=ledger,
    )
    sem_lista = orca_rl.record_task_dispatch_event(
        bot="Ars",
        request_id="req_nao_verif_b",
        tier="L1",
        actual_s=10.0,
        eta_s=20.0,
        eta_source="executor_declared",
        response={**base, "not_verified": []},
        ledger_path=ledger,
    )
    assert com_lista["not_verified_declared"] is True
    assert sem_lista["not_verified_declared"] is False
    assert com_lista["reward"] > sem_lista["reward"]
