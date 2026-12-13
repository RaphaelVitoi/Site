"""Testes unitarios e de integracao local para os 5 upgrades da Equipe Orca."""

from __future__ import annotations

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
        request_id="req_abcdef012345",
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

    dry = orca_bridge.apply_fleet_models("fallback-no-promo", dry_run=True)
    assert dry["ok"] is True
    assert dry["dry_run"] is True
    assert len(dry["changes"]) == 8
    by_bot = {c["bot"]: c for c in dry["changes"]}
    assert "muse-ember" not in by_bot["Virtus"]["model"]
