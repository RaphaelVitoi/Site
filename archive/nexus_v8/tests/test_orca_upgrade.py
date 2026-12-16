"""Testes unitarios e de integracao local para os 5 upgrades da Equipe Orca."""

from __future__ import annotations

from dataclasses import replace
import json
from pathlib import Path
import sqlite3
import subprocess

import pytest

from scripts.ops import orca_bridge, orca_worktree_bootstrap

SITE_ROOT = Path(__file__).resolve().parents[1]


def test_handoff_schema_contract_valido() -> None:
    schema_file = SITE_ROOT / "schemas" / "orca_handoff_contract.schema.json"
    schema = json.loads(schema_file.read_text(encoding="utf-8"))
    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    defs = schema["$defs"]
    assert defs["tier"]["enum"] == ["L1", "L2", "L3"]
    assert set(defs["handoffResponse"]["required"]) == {
        "schema_version",
        "request_id",
        "tier",
        "bot",
        "verdict",
        "evidence",
        "not_verified",
    }
    assert defs["handoffResponse"]["properties"]["verdict"]["enum"] == ["pass", "fail", "blocked", "info"]


def test_build_dispatch_envelope_l1_read_only() -> None:
    env = orca_bridge.build_dispatch_envelope(
        "bot:Argus",
        "L1",
        "Medir portas canonicamente",
        "Checar :17042 e :3000",
        orca_bridge.DispatchRequest(request_id="req_abcdef012345"),
    )
    assert env["read_only"] is True
    assert env["tier"] == "L1"
    assert env["request_id"] == "req_abcdef012345"
    assert any("L1 fast-path" in c for c in env["constraints"])

    env_l2 = orca_bridge.build_dispatch_envelope("bot:Virtus", "L2", "Correcao pontual", "Aplicar patch")
    assert env_l2["read_only"] is False
    assert env_l2["request_id"].startswith("req_")


def test_extract_e_validate_handoff_response() -> None:
    reply_md = (
        "Concluido conforme medido.\n"
        "```json\n"
        "{\n"
        '  "schema_version": "1.0",\n'
        '  "request_id": "req_0123456789ab",\n'
        '  "tier": "L1",\n'
        '  "bot": "Argus",\n'
        '  "verdict": "pass",\n'
        '  "changed": [],\n'
        '  "evidence": [":8933 HTTP 200"],\n'
        '  "not_verified": ["login real"],\n'
        '  "residuals": []\n'
        "}\n"
        "```\n"
    )
    ok, errors, parsed = orca_bridge.validate_handoff_response(reply_md, expected_request_id="req_0123456789ab")
    assert ok is True, errors
    assert parsed is not None
    assert parsed["verdict"] == "pass"

    bad = {"schema_version": "1.0", "request_id": "req_0123456789ab", "tier": "L9", "bot": "Argus", "verdict": "maybe"}
    ok_bad, errs_bad, _ = orca_bridge.validate_handoff_response(bad)
    assert ok_bad is False
    assert any("tier invalido" in e for e in errs_bad)
    assert any("verdict invalido" in e for e in errs_bad)


def test_dispatch_to_bot_fecha_terminal_no_finally(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[list[str]] = []

    def fake_run(cmd: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        calls.append(cmd)
        sub = cmd[1:3]
        if sub == ["terminal", "create"]:
            out = json.dumps({"ok": True, "result": {"terminal": {"handle": "term_test_123"}}})
            return subprocess.CompletedProcess(cmd, 0, stdout=out, stderr="")
        if sub == ["orchestration", "send"]:
            return subprocess.CompletedProcess(cmd, 1, stdout='{"ok": false, "error": "falha simulada"}', stderr="")
        if sub == ["terminal", "close"]:
            return subprocess.CompletedProcess(cmd, 0, stdout='{"ok": true}', stderr="")
        return subprocess.CompletedProcess(cmd, 0, stdout='{"ok": true}', stderr="")

    monkeypatch.setattr(orca_bridge, "orca_exe", lambda: "orca")
    monkeypatch.setattr(orca_bridge.subprocess, "run", fake_run)

    with pytest.raises(RuntimeError, match="falha simulada"):
        orca_bridge.dispatch_to_bot("bot:Argus", "L1", "Teste", "Medir algo")

    assert any(c[1:3] == ["terminal", "close"] and "term_test_123" in c for c in calls)


def test_dispatch_to_bot_mantem_terminal_aberto_com_reply_pendente(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Reply nao recebido na janela de espera nao pode fechar o canal (terminal_not_found tardio)."""
    calls: list[list[str]] = []

    def fake_run(cmd: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        calls.append(cmd)
        sub = cmd[1:3]
        if sub == ["terminal", "create"]:
            out = json.dumps({"ok": True, "result": {"terminal": {"handle": "term_test_456"}}})
            return subprocess.CompletedProcess(cmd, 0, stdout=out, stderr="")
        if sub == ["orchestration", "send"]:
            out = json.dumps({"ok": True, "result": {"messageId": "msg_test_1"}})
            return subprocess.CompletedProcess(cmd, 0, stdout=out, stderr="")
        if sub == ["orchestration", "inbox"]:
            out = json.dumps({"ok": True, "result": {"messages": []}})
            return subprocess.CompletedProcess(cmd, 0, stdout=out, stderr="")
        return subprocess.CompletedProcess(cmd, 0, stdout='{"ok": true}', stderr="")

    monkeypatch.setattr(orca_bridge, "orca_exe", lambda: "orca")
    monkeypatch.setattr(orca_bridge.subprocess, "run", fake_run)

    result = orca_bridge.dispatch_to_bot(
        "bot:Virtus",
        "L1",
        "Teste",
        "Medir algo",
        orca_bridge.DispatchRequest(wait_seconds=1),
    )

    assert result["reply_pending"] is True
    assert result["terminal_closed"] is False
    assert result["message_id"] == "msg_test_1"
    assert not any(c[1:3] == ["terminal", "close"] for c in calls)


def test_audit_bot_memories_detecta_duplicata_e_estouro(tmp_path: Path) -> None:
    bot = tmp_path / "virtus"
    bot.mkdir()
    (bot / "bot.json").write_text('{"name": "Virtus"}', encoding="utf-8")
    (bot / "SOUL.md").write_text("# Virtus\n", encoding="utf-8")
    (bot / ".ruff_cache").mkdir()
    long_line = "- 2026-12-13 " + ("x" * 250)
    (bot / "MEMORY.md").write_text(
        "# Memory\n\n"
        "- 2026-12-12 Antigo. · from: another agent\n"
        "- 2026-12-12 Antigo. · from: another agent\n"
        f"{long_line}\n",
        encoding="utf-8",
    )

    rep = orca_bridge.audit_bot_memories(tmp_path, max_line_chars=240)
    assert rep["status"] == "warn"
    b = rep["bots"]["virtus"]
    assert b["exact_duplicates"] == 1
    assert b["oversized_untracked_lines"] == [5]
    assert b["caches"] == [".ruff_cache"]


def test_worktree_bootstrap_sanitiza_git_env_e_clona_sqlite_wal(tmp_path: Path) -> None:
    wt = tmp_path / "wt"
    wt.mkdir()
    dirty_env = {
        "PATH": "/bin",
        "GIT_DIR": "C:/bad/.git",
        "GIT_WORK_TREE": "C:/bad",
        "GIT_INDEX_FILE": "C:/bad/.git/index",
    }
    clean = orca_worktree_bootstrap.sanitized_env(wt, dirty_env)
    for var in orca_worktree_bootstrap.GIT_HOOK_VARS:
        assert var not in clean
    assert clean["UV_PROJECT_ENVIRONMENT"] == str((wt / ".venv").resolve())

    main_repo = tmp_path / "main"
    src_db = main_repo / "frontend" / "prisma" / "dev.db"
    src_db.parent.mkdir(parents=True)
    conn = sqlite3.connect(str(src_db))
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("CREATE TABLE Content (id INTEGER PRIMARY KEY, slug TEXT)")
    conn.execute("INSERT INTO Content (id, slug) VALUES (1, 'falacia')")
    conn.commit()
    try:
        res = orca_worktree_bootstrap.ensure_dev_db(wt, main_root=main_repo)
    finally:
        conn.close()

    assert res["action"] == "cloned"
    assert res["has_content_table"] is True
    dst_conn = sqlite3.connect(str(wt / "frontend" / "prisma" / "dev.db"))
    try:
        rows = dst_conn.execute("SELECT slug FROM Content").fetchall()
    finally:
        dst_conn.close()
    assert rows == [("falacia",)]


def test_orca_yaml_usa_bootstrap_script() -> None:
    orca_yaml = (SITE_ROOT / "orca.yaml").read_text(encoding="utf-8")
    assert "orca_worktree_bootstrap.py --install --json" in orca_yaml


def test_audit_harness_offline_limpo_e_anomalias(tmp_path: Path) -> None:
    bots_root = tmp_path / "bots"
    virtus = bots_root / "virtus"
    virtus.mkdir(parents=True)

    clean_cfg = tmp_path / "opencode_clean.json"
    clean_cfg.write_text(
        json.dumps(
            {
                "tool_output": {"max_lines": 600, "max_bytes": 24576},
                "compaction": {"auto": True, "keep": {"tokens": 12000}},
                "experimental": {"subagent_depth": 1, "location_idle_timeout": "15 minutes"},
                "agents": {
                    "explore": {"model": "opencode/hy4-flash-free", "steps": 12},
                    "general": {"model": "opencode/deepseek-v4.1-flash-free", "steps": 20},
                },
            }
        ),
        encoding="utf-8",
    )
    ok_res = orca_bridge.audit_harness(clean_cfg, bots_root, include_live=False)
    assert ok_res["status"] == "ok", ok_res["warnings"]
    assert ok_res["warnings"] == []
    assert ok_res["residual_hermes_md"] == []

    (virtus / ".hermes.md").write_text("stale", encoding="utf-8")
    bad_cfg = tmp_path / "opencode_bad.json"
    bad_cfg.write_text(
        json.dumps(
            {
                "instructions": ["C:/Users/rapha/.gemini/TINSEL.md"],
                "tool_output": {"max_lines": 2000, "max_bytes": 51200},
                "experimental": {"subagent_depth": 2},
                "agents": {},
            }
        ),
        encoding="utf-8",
    )
    bad_res = orca_bridge.audit_harness(bad_cfg, bots_root, include_live=False)
    assert bad_res["status"] == "warn"
    joined = " | ".join(bad_res["warnings"])
    assert "TINSEL.md" in joined
    assert "max_bytes" in joined
    assert "subagent_depth" in joined
    assert ".hermes.md" in joined
    assert "explore" in joined


def test_apply_fleet_models_perfis_e_dry_run() -> None:
    assert set(orca_bridge.FLEET_MODEL_PROFILES) == {"optimized", "fallback-no-promo"}
    for name, mapping in orca_bridge.FLEET_MODEL_PROFILES.items():
        assert set(mapping.keys()) == set(orca_bridge.TEAM_BOTS), name

    opt = orca_bridge.FLEET_MODEL_PROFILES["optimized"]
    assert opt["Virtus"][1] == "max"
    assert opt["Aeris"][1] == "max"
    assert opt["Sentinela"][1] == "xhigh"
    assert opt["Argus"][1] == "high"

    dry = orca_bridge.apply_fleet_models("fallback-no-promo", dry_run=True)
    assert dry["ok"] is True
    assert dry["dry_run"] is True
    assert len(dry["changes"]) == 8
    by_bot = {c["bot"]: c for c in dry["changes"]}
    assert "muse-ember" not in by_bot["Virtus"]["model"]


def test_anti_loop_rejeita_hop_excedido_e_valida_conductor() -> None:
    with pytest.raises(ValueError, match="anti-loop"):
        orca_bridge.build_dispatch_envelope(
            "bot:Argus",
            "L1",
            "Checar loop",
            "Nao deve passar",
            orca_bridge.DispatchRequest(origin_conductor="devin", hop_count=3, max_hops=3),
        )

    ok_resp, errs, data = orca_bridge.validate_handoff_response(
        {
            "schema_version": "1.0",
            "request_id": "req_0123456789ab",
            "tier": "L1",
            "bot": "Fio",
            "verdict": "pass",
            "evidence": ["gh pr checks 0 fails"],
            "not_verified": [],
            "conductor": "claude-code",
            "hop_count": 1,
        }
    )
    assert ok_resp is True, errs
    assert data is not None
    assert data["conductor"] == "claude-code"

    bad_resp, bad_errs, _ = orca_bridge.validate_handoff_response(
        {
            "schema_version": "1.0",
            "request_id": "req_0123456789ab",
            "tier": "L1",
            "bot": "Fio",
            "verdict": "pass",
            "evidence": ["x"],
            "not_verified": [],
            "conductor": "desconhecido",
            "hop_count": 9,
        }
    )
    assert bad_resp is False
    assert any("conductor" in e for e in bad_errs)
    assert any("hop_count" in e for e in bad_errs)


def test_worktree_lease_trava_escrita_concorrente_e_libera_apos_ttl(tmp_path: Path) -> None:
    leases = tmp_path / "worktree-leases.json"
    wt = tmp_path / "wt-alpha"
    wt.mkdir()

    acq = orca_bridge.acquire_worktree_lease(
        wt, "devin:bot:Artifex", ttl_seconds=60, request_id="req_111111111111", leases_path=leases, now=1000.0
    )
    assert acq["ok"] is True

    # Leitores em paralelo nao bloqueiam (Lei Zero-Interferencia).
    ro_check = orca_bridge.check_worktree_write_lock(
        wt, "claude-code:bot:Argus", read_only=True, leases_path=leases, now=1010.0
    )
    assert ro_check["allowed"] is True

    # Segundo escritor diferente no mesmo worktree e bloqueado antes do TTL.
    wr_check = orca_bridge.check_worktree_write_lock(
        wt, "codex:bot:Fio", read_only=False, leases_path=leases, now=1010.0
    )
    assert wr_check["allowed"] is False
    assert "orca worktree create" in wr_check["reason"]

    # Mesmo dono segue liberado; apos TTL expirar, outro escritor passa.
    same_owner = orca_bridge.check_worktree_write_lock(
        wt, "devin:bot:Artifex", read_only=False, leases_path=leases, now=1010.0
    )
    assert same_owner["allowed"] is True
    expired = orca_bridge.check_worktree_write_lock(
        wt, "codex:bot:Fio", read_only=False, leases_path=leases, now=1070.0
    )
    assert expired["allowed"] is True

    rel = orca_bridge.release_worktree_lease(wt, owner="devin:bot:Artifex", leases_path=leases, now=1010.0)
    assert rel["released"] is True


def test_dispatch_via_fio_mailbox_dry_run_e_bloqueio_escrita(tmp_path: Path) -> None:
    leases = tmp_path / "worktree-leases.json"
    wt = tmp_path / "wt-beta"
    wt.mkdir()

    dry = orca_bridge.dispatch_via_fio_mailbox(
        "bot:Sentinela",
        "L1",
        "Auditar build",
        "Rodar lint e smoke",
        orca_bridge.DispatchRequest(
            origin_conductor="copilot", hop_count=1, worktree_path=wt, dry_run=True, leases_path=leases
        ),
    )
    assert dry["ok"] is True
    assert dry["via_mailbox"] == "bot:Fio"
    assert dry["envelope"]["origin_conductor"] == "copilot"
    assert dry["envelope"]["hop_count"] == 1
    assert dry["envelope"]["max_hops"] == 3
    assert "Mailbox=bot:Fio -> Alvo=bot:Sentinela" in dry["body"]

    orca_bridge.acquire_worktree_lease(wt, "antigravity:tier1", leases_path=leases)
    with pytest.raises(RuntimeError, match="bloqueado para escrita"):
        orca_bridge.dispatch_via_fio_mailbox(
            "bot:Artifex",
            "L2",
            "Editar rota",
            "Aplicar patch",
            orca_bridge.DispatchRequest(
                origin_conductor="devin",
                worktree_path=wt,
                write_owner="devin:bot:Artifex",
                dry_run=True,
                leases_path=leases,
            ),
        )


def test_run_orca_remove_utf8_bom(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(orca_bridge, "orca_exe", lambda: "orca")
    monkeypatch.setattr(
        orca_bridge.subprocess,
        "run",
        lambda *a, **kw: subprocess.CompletedProcess(
            a[0], 0, stdout='\ufeff{"ok": true, "result": {"n": 1}}', stderr=""
        ),
    )
    res = orca_bridge._run_orca(["status", "--json"])
    assert res["ok"] is True
    assert res["result"]["n"] == 1


def test_chat_send_zero_pty_dry_run_e_fluxo_completo(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    leases = tmp_path / "leases.json"
    wt = tmp_path / "wt-chat"
    wt.mkdir()

    dry = orca_bridge.chat_send_to_bot(
        "bot:Argus",
        "L1",
        "Checar gateway",
        "Medir 8933",
        orca_bridge.DispatchRequest(
            session_id="orca_session_id:sess-argus-1", worktree_path=wt, dry_run=True, leases_path=leases
        ),
    )
    assert dry["ok"] is True
    assert dry["transport"] == "agent-chat"
    assert dry["session_id"] == "orca_session_id:sess-argus-1"
    rid = dry["envelope"]["request_id"]

    calls: list[list[str]] = []

    def fake_run(cmd: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        calls.append(cmd)
        sub = cmd[1:3]
        if sub == ["agent", "list"]:
            out = json.dumps(
                {
                    "ok": True,
                    "result": {
                        "agents": [
                            {"kind": "chat", "workspace": "Argus", "orcaSessionId": "sess-argus-live"},
                        ]
                    },
                }
            )
            return subprocess.CompletedProcess(cmd, 0, stdout="\ufeff" + out, stderr="")
        if sub == ["agent", "send"]:
            return subprocess.CompletedProcess(
                cmd, 0, stdout=json.dumps({"ok": True, "result": {"requestId": "req-wait-99"}}), stderr=""
            )
        if sub == ["agent", "wait"]:
            return subprocess.CompletedProcess(
                cmd, 0, stdout=json.dumps({"ok": True, "result": {"status": "done"}}), stderr=""
            )
        if sub == ["agent", "read"]:
            sent_body = next((c[4] for c in calls if c[1:3] == ["agent", "send"]), "")
            sent_rid = rid
            for line in sent_body.splitlines():
                if "request_id=" in line:
                    sent_rid = line.split("request_id=")[1].split()[0]
                    break
            reply_json = json.dumps(
                {
                    "schema_version": "1.0",
                    "request_id": sent_rid,
                    "tier": "L1",
                    "bot": "Argus",
                    "verdict": "pass",
                    "evidence": [":8933 OK"],
                    "not_verified": [],
                }
            )
            out = json.dumps(
                {"ok": True, "result": {"messages": [{"role": "assistant", "text": f"```json\n{reply_json}\n```"}]}}
            )
            return subprocess.CompletedProcess(cmd, 0, stdout=out, stderr="")
        return subprocess.CompletedProcess(cmd, 0, stdout='{"ok": true}', stderr="")

    monkeypatch.setattr(orca_bridge, "orca_exe", lambda: "orca")
    monkeypatch.setattr(orca_bridge.subprocess, "run", fake_run)

    live = orca_bridge.chat_send_to_bot(
        "bot:Argus",
        "L1",
        "Checar gateway",
        "Medir 8933",
        orca_bridge.DispatchRequest(worktree_path=wt, wait_seconds=30, steer_now=True, leases_path=leases),
    )
    assert live["ok"] is True, live["validation_errors"]
    assert live["session_id"] == "orca_session_id:sess-argus-live"
    assert live["parsed_response"] is not None
    assert live["parsed_response"]["verdict"] == "pass"
    assert any(c[1:3] == ["agent", "send"] and "--now" in c for c in calls)
    assert any(c[1:3] == ["agent", "wait"] and "req-wait-99" in c for c in calls)


def test_watch_github_pr_valida_ref_e_dry_run() -> None:
    short = orca_bridge.watch_github_pr("RaphaelVitoi/Site#145", dry_run=True)
    assert short["ok"] is True
    assert short["bot"] == "Fio"
    assert "watch-pr" in short["command"]

    full = orca_bridge.watch_github_pr("https://github.com/RaphaelVitoi/Site/pull/145", bot="Virtus", dry_run=True)
    assert full["ok"] is True
    assert full["bot"] == "Virtus"

    with pytest.raises(ValueError, match="pr_ref invalido"):
        orca_bridge.watch_github_pr("not-a-valid-pr", dry_run=True)


def test_chat_send_body_sem_orchestration_reply_e_ignora_tool_entry() -> None:
    dry = orca_bridge.chat_send_to_bot(
        "bot:Ars",
        "L1",
        "Auditar contrato",
        "Conferir numeros",
        orca_bridge.DispatchRequest(session_id="orca_session_id:sess-ars", dry_run=True),
    )
    assert "NAO use `orca orchestration reply`" in dry["body"]

    extracted = orca_bridge._extract_agent_read_text(
        {
            "result": {
                "entries": [
                    {"kind": "message", "role": "assistant", "text": '{"partial": true}'},
                    {"kind": "tool", "name": "shell", "text": "nao deve ser lido"},
                    {"kind": "message", "role": "assistant", "text": 'Resumo final\n```json\n{"ok": 1}\n```'},
                ]
            }
        }
    )
    assert extracted is not None
    assert "Resumo final" in extracted


def test_chat_fanout_respeita_teto_e_executa_lote(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="teto §6.3"):
        orca_bridge.chat_fanout([], max_parallel=3)

    leases = tmp_path / "leases.json"
    wt = tmp_path / "wt-fan"
    wt.mkdir()

    def fake_run(cmd: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        sub = cmd[1:3]
        if sub == ["agent", "send"]:
            sid = cmd[3]
            return subprocess.CompletedProcess(
                cmd, 0, stdout=json.dumps({"ok": True, "result": {"requestId": f"wait-{sid}"}}), stderr=""
            )
        if sub == ["agent", "wait"]:
            return subprocess.CompletedProcess(
                cmd, 0, stdout=json.dumps({"ok": True, "result": {"status": "done"}}), stderr=""
            )
        if sub == ["agent", "read"]:
            # Deve devolver JSON valido
            body_text = json.dumps(
                {
                    "schema_version": "1.0",
                    "request_id": "req_0123456789ab",
                    "tier": "L1",
                    "bot": "Argus",
                    "verdict": "pass",
                    "evidence": ["ok"],
                    "not_verified": [],
                }
            )
            return subprocess.CompletedProcess(
                cmd,
                0,
                stdout=json.dumps(
                    {"ok": True, "result": {"entries": [{"kind": "message", "role": "assistant", "text": body_text}]}}
                ),
                stderr="",
            )
        return subprocess.CompletedProcess(cmd, 0, stdout='{"ok": true}', stderr="")

    monkeypatch.setattr(orca_bridge, "orca_exe", lambda: "orca")
    monkeypatch.setattr(orca_bridge.subprocess, "run", fake_run)
    # Fixa build_dispatch_envelope request_id deterministico para bater no read
    orig_build = orca_bridge.build_dispatch_envelope

    def _build_fixed_id(recipient, tier, subject, task, request=None):  # noqa: ANN001, ANN202
        req = request or orca_bridge.DispatchRequest()
        return orig_build(recipient, tier, subject, task, replace(req, request_id="req_0123456789ab"))

    monkeypatch.setattr(orca_bridge, "build_dispatch_envelope", _build_fixed_id)

    out = orca_bridge.chat_fanout(
        [
            {
                "recipient": "bot:Argus",
                "tier": "L1",
                "subject": "S1",
                "task": "T1",
                "session_id": "orca_session_id:s1",
                "worktree_path": wt,
            },
            {
                "recipient": "bot:Kunstwollen",
                "tier": "L1",
                "subject": "S2",
                "task": "T2",
                "session_id": "orca_session_id:s2",
                "worktree_path": wt,
            },
        ],
        max_parallel=2,
        wait_seconds=10,
        leases_path=leases,
    )
    assert len(out) == 2
    assert all(r["ok"] for r in out)
    assert all(r["elapsed_s"] >= 0 for r in out)


def test_wait_and_read_chat_fallback_quando_wait_retorna_unproven(monkeypatch: pytest.MonkeyPatch) -> None:
    read_calls = 0

    def fake_run(cmd: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        nonlocal read_calls
        sub = cmd[1:3]
        if sub == ["agent", "wait"]:
            return subprocess.CompletedProcess(
                cmd,
                1,
                stdout="",
                stderr="Run status is unproven after timeout",
            )
        if sub == ["agent", "read"]:
            read_calls += 1
            if read_calls == 1:
                return subprocess.CompletedProcess(
                    cmd,
                    0,
                    stdout=json.dumps({"ok": True, "result": {"state": "working", "entries": []}}),
                    stderr="",
                )
            body_text = json.dumps(
                {
                    "schema_version": "1.0",
                    "request_id": "req_deadbeef1234",
                    "tier": "L1",
                    "bot": "Sentinela",
                    "verdict": "pass",
                    "evidence": ["ok"],
                    "not_verified": [],
                }
            )
            return subprocess.CompletedProcess(
                cmd,
                0,
                stdout=json.dumps(
                    {
                        "ok": True,
                        "result": {
                            "state": "idle",
                            "entries": [{"kind": "message", "role": "assistant", "text": body_text}],
                        },
                    }
                ),
                stderr="",
            )
        return subprocess.CompletedProcess(cmd, 0, stdout='{"ok": true}', stderr="")

    monkeypatch.setattr(orca_bridge, "orca_exe", lambda: "orca")
    monkeypatch.setattr(orca_bridge.subprocess, "run", fake_run)
    monkeypatch.setattr(orca_bridge.time, "sleep", lambda _: None)

    wait_result, reply_text, parsed, errors = orca_bridge._wait_and_read_chat(
        "orca_session_id:s1",
        "req_wait_1",
        "req_deadbeef1234",
        30,
    )
    assert wait_result["status"] == "wait_fallback"
    assert "unproven" in wait_result["detail"]
    assert read_calls == 2
    assert reply_text is not None
    assert parsed is not None
    assert parsed["bot"] == "Sentinela"
    assert errors == []


def test_clean_bot_ephemeral_caches_e_waits_calibrados(tmp_path: Path) -> None:
    bot_dir = tmp_path / "ars"
    (bot_dir / ".ruff_cache").mkdir(parents=True)
    (bot_dir / ".umlando").mkdir()
    (bot_dir / "__pycache__").mkdir()
    (bot_dir / "bot.json").write_text('{"name": "Ars"}', encoding="utf-8")
    (bot_dir / "SOUL.md").write_text("# Ars\n", encoding="utf-8")
    (bot_dir / "MEMORY.md").write_text("- ok\n", encoding="utf-8")

    audit = orca_bridge.audit_bot_memories(tmp_path, clean_caches=True)
    assert audit["status"] == "ok"
    assert audit["totals"]["warnings"] == 0
    assert set(audit["cleaned_caches"]["ars"]) == {".ruff_cache", ".umlando", "__pycache__"}
    assert (bot_dir / "SOUL.md").is_file()
    assert (bot_dir / "MEMORY.md").is_file()
    assert orca_bridge.recommended_wait_for_bot("bot:Sentinela") == 60
    assert orca_bridge.recommended_wait_for_bot("bot:Ars") == 240
    assert orca_bridge.recommended_wait_for_bot("bot:Virtus") == 120

    env = orca_bridge.build_dispatch_envelope("bot:Argus", "L1", "Check", "Verify")
    rendered = orca_bridge.render_dispatch_body(env, reply_mode="chat")
    assert "& <caminho.ps1>" in rendered


def _envelope_text(request_id: str, bot: str = "Argus") -> str:
    return json.dumps(
        {
            "schema_version": "1.0",
            "request_id": request_id,
            "tier": "L1",
            "bot": bot,
            "verdict": "pass",
            "evidence": [],
            "not_verified": [],
        }
    )


def _read_stdout(text: str) -> str:
    return json.dumps({"ok": True, "result": {"messages": [{"role": "assistant", "text": text}]}})


def _sent_envelope_request_id(calls: list[list[str]]) -> str:
    body = next((c[4] for c in reversed(calls) if c[1:3] == ["agent", "send"]), "")
    for line in body.splitlines():
        if "request_id=" in line:
            return line.split("request_id=")[1].split()[0]
    raise AssertionError("envelope sem request_id no body enviado")


def test_wait_and_read_chat_chunca_wait_ate_300s(monkeypatch: pytest.MonkeyPatch) -> None:
    """A1: wait nunca excede 300s por chamada mesmo com wait_seconds > 300 (deadline preservado)."""
    calls: list[list[str]] = []

    def fake_run(cmd: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        calls.append(cmd)
        sub = cmd[1:3]
        if sub == ["agent", "wait"]:
            timeout_arg = cmd[cmd.index("--timeout") + 1]
            assert int(timeout_arg) <= 300, f"wait chunk estourou 300s: {timeout_arg}"
            return subprocess.CompletedProcess(
                cmd, 0, stdout=json.dumps({"ok": True, "result": {"status": "done"}}), stderr=""
            )
        if sub == ["agent", "read"]:
            return subprocess.CompletedProcess(cmd, 0, stdout=_read_stdout(_envelope_text("req_chunk")), stderr="")
        return subprocess.CompletedProcess(cmd, 0, stdout='{"ok": true}', stderr="")

    monkeypatch.setattr(orca_bridge, "orca_exe", lambda: "orca")
    monkeypatch.setattr(orca_bridge.subprocess, "run", fake_run)
    monkeypatch.setattr(orca_bridge.time, "sleep", lambda _: None)

    orca_bridge._wait_and_read_chat("sess", "send_1", "req_chunk", 900, read_limit=5)
    assert any(c[1:3] == ["agent", "wait"] for c in calls)


def test_wait_and_read_chat_segunda_fatia_apos_unproven(monkeypatch: pytest.MonkeyPatch) -> None:
    """R4: 1a fatia unproven (polling tolerado, sem declarar fim); envelope chega na 2a fatia."""
    wait_timeouts: list[int] = []
    read_calls = 0

    def fake_run(cmd: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        nonlocal read_calls
        sub = cmd[1:3]
        if sub == ["agent", "wait"]:
            wait_timeouts.append(int(cmd[cmd.index("--timeout") + 1]))
            status = "unproven" if len(wait_timeouts) == 1 else "done"
            return subprocess.CompletedProcess(
                cmd, 0, stdout=json.dumps({"ok": True, "result": {"status": status}}), stderr=""
            )
        if sub == ["agent", "read"]:
            read_calls += 1
            if read_calls == 1:
                return subprocess.CompletedProcess(
                    cmd, 0, stdout=json.dumps({"ok": True, "result": {"state": "working", "messages": []}}), stderr=""
                )
            return subprocess.CompletedProcess(
                cmd, 0, stdout=_read_stdout(_envelope_text("req_fa7e2a123456")), stderr=""
            )
        return subprocess.CompletedProcess(cmd, 0, stdout='{"ok": true}', stderr="")

    monkeypatch.setattr(orca_bridge, "orca_exe", lambda: "orca")
    monkeypatch.setattr(orca_bridge.subprocess, "run", fake_run)
    monkeypatch.setattr(orca_bridge.time, "sleep", lambda _: None)

    _wait, _reply, parsed, errors = orca_bridge._wait_and_read_chat(
        "sess", "send_1", "req_fa7e2a123456", 900, read_limit=5
    )
    assert wait_timeouts == [300, 300]
    assert read_calls == 2
    assert errors == []
    assert parsed is not None
    assert parsed["bot"] == "Argus"


def test_wait_and_read_chat_escalona_read_limit_ate_100(monkeypatch: pytest.MonkeyPatch) -> None:
    """A2/R5: read comeca em 5, escala 5->20->100 apos misses ate achar o envelope."""
    read_limits: list[int] = []

    def fake_run(cmd: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        sub = cmd[1:3]
        if sub == ["agent", "wait"]:
            return subprocess.CompletedProcess(
                cmd, 0, stdout=json.dumps({"ok": True, "result": {"status": "done"}}), stderr=""
            )
        if sub == ["agent", "read"]:
            read_limits.append(int(cmd[cmd.index("--limit") + 1]))
            if len(read_limits) <= 2:
                return subprocess.CompletedProcess(
                    cmd, 0, stdout=json.dumps({"ok": True, "result": {"state": "working", "messages": []}}), stderr=""
                )
            body_text = json.dumps(
                {
                    "schema_version": "1.0",
                    "request_id": "req_esc",
                    "tier": "L1",
                    "bot": "Argus",
                    "verdict": "pass",
                    "evidence": [],
                    "not_verified": [],
                }
            )
            return subprocess.CompletedProcess(
                cmd,
                0,
                stdout=json.dumps({"ok": True, "result": {"messages": [{"role": "assistant", "text": body_text}]}}),
                stderr="",
            )
        return subprocess.CompletedProcess(cmd, 0, stdout='{"ok": true}', stderr="")

    monkeypatch.setattr(orca_bridge, "orca_exe", lambda: "orca")
    monkeypatch.setattr(orca_bridge.subprocess, "run", fake_run)
    monkeypatch.setattr(orca_bridge.time, "sleep", lambda _: None)

    orca_bridge._wait_and_read_chat("sess", "send_1", "req_esc", 30, read_limit=5)
    assert read_limits == [5, 20, 100]


def test_chat_send_resend_reusa_send_request_id_original(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A3: resend de chat-send reusa --retry-request com o send_request_id ORIGINAL do mesmo hop."""
    leases = tmp_path / "leases.json"
    wt = tmp_path / "wt-resend"
    wt.mkdir()
    calls: list[list[str]] = []

    def fake_run(cmd: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        calls.append(cmd)
        sub = cmd[1:3]
        if sub == ["agent", "list"]:
            return subprocess.CompletedProcess(
                cmd,
                0,
                stdout=json.dumps(
                    {
                        "ok": True,
                        "result": {
                            "agents": [{"kind": "chat", "workspace": "Argus", "orcaSessionId": "sess-argus-live"}]
                        },
                    }
                ),
                stderr="",
            )
        if sub == ["agent", "send"]:
            if "--retry-request" in cmd:
                idx = cmd.index("--retry-request")
                assert cmd[idx + 1] == "req-send-orig", "resend deve reusar o send_request_id original"
            return subprocess.CompletedProcess(
                cmd, 0, stdout=json.dumps({"ok": True, "result": {"requestId": "req-send-orig"}}), stderr=""
            )
        if sub == ["agent", "wait"]:
            return subprocess.CompletedProcess(
                cmd, 0, stdout=json.dumps({"ok": True, "result": {"status": "done"}}), stderr=""
            )
        if sub == ["agent", "read"]:
            # Casa o envelope REAL do body enviado (sem spin esperando id inexistente).
            return subprocess.CompletedProcess(
                cmd, 0, stdout=_read_stdout(_envelope_text(_sent_envelope_request_id(calls))), stderr=""
            )
        return subprocess.CompletedProcess(cmd, 0, stdout='{"ok": true}', stderr="")

    monkeypatch.setattr(orca_bridge, "orca_exe", lambda: "orca")
    monkeypatch.setattr(orca_bridge.subprocess, "run", fake_run)
    monkeypatch.setattr(orca_bridge.time, "sleep", lambda _: None)

    base = orca_bridge.DispatchRequest(session_id="s1", worktree_path=wt, wait_seconds=5, leases_path=leases)
    first = orca_bridge.chat_send_to_bot("bot:Argus", "L1", "S", "T", base)
    assert first["send_request_id"] == "req-send-orig"
    assert first["ok"] is True, first["validation_errors"]
    assert first["parsed_response"] is not None
    assert first["parsed_response"]["verdict"] == "pass"

    # Resend do mesmo hop: --retry-request com send id original E request_id original do envelope.
    second = orca_bridge.chat_send_to_bot(
        "bot:Argus",
        "L1",
        "S",
        "T",
        orca_bridge.DispatchRequest(
            session_id="s1",
            worktree_path=wt,
            wait_seconds=5,
            leases_path=leases,
            request_id=first["request_id"],
            retry_request_id="req-send-orig",
        ),
    )
    assert second["request_id"] == first["request_id"]
    assert second["ok"] is True, second["validation_errors"]
    assert any("--retry-request" in c and "req-send-orig" in c for c in calls if c[1:3] == ["agent", "send"])


def test_prompts_global_instructions_count_um_tecnico_nao_tecnico_fallback(monkeypatch: pytest.MonkeyPatch) -> None:
    """C1/R4: GLOBAL entra 1x (dedupe por path) p/ tecnico e nao-tecnico; manifesto vazio = fallback sem duplicar."""
    import agents.prompts as prompts_mod

    marker = "GLOBAL-MARKER-UNICO-XYZ"
    global_path = ".claude/GOVERNANCA/GLOBAL_INSTRUCTIONS.md"
    # Manifesto lista o GLOBAL 2x de proposito: dedupe por path deve colapsar para 1.
    manifest = {"documents": [{"name": "INSTRUCOES GLOBAIS", "path": global_path}] * 2, "philosophical_docs": []}
    monkeypatch.setattr(prompts_mod, "_load_document_manifest", lambda base: manifest)
    monkeypatch.setattr(prompts_mod, "_resolve_safe_doc_path", lambda base, p: Path(p))
    monkeypatch.setattr(
        prompts_mod, "_read_file_with_cache", lambda p: marker if "GLOBAL_INSTRUCTIONS" in str(p) else ""
    )
    for is_tech in (True, False):
        parts: list[str] = []
        files = prompts_mod._build_global_instructions(parts, is_tech)
        assert "".join(parts).count(marker) == 1, is_tech
        assert files.count(str(Path(global_path))) == 1, is_tech
    # Fallback: manifesto vazio nao quebra nem duplica (0 ocorrencias, lista vazia).
    monkeypatch.setattr(prompts_mod, "_load_document_manifest", lambda base: {})
    parts_fb: list[str] = []
    files_fb = prompts_mod._build_global_instructions(parts_fb, False)
    assert parts_fb == []
    assert files_fb == []
