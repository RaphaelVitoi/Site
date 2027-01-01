"""Testes unitarios hermeticos da Onda 4B: ACL granular MCP e CLI mcp-acl-check."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import pytest
from typer.testing import CliRunner

from llm.mcp_tool_interceptor import (
    avaliar_acl_ferramenta,
    carregar_politica_acl_mcp,
    interceptar_e_podar_ferramentas_s1,
    obter_telemetria_sessao,
)
import scripts.cli.nexus as _nx  # noqa: F401 - evita ciclo pre-existente em commands.__init__

runner = CliRunner()

from scripts.cli.commands.ops import ops_app  # noqa: E402


def test_acl_precedence_block_gt_needs_approval_gt_allow_gt_default() -> None:
    policy: dict[str, Any] = {
        "schema_version": "1.0",
        "default_policy": "allow",
        "rules": [
            {"pattern": "safe_tool", "scope": "exact", "decision": "allow", "reason": "exact allow"},
            {"pattern": "safe_", "scope": "prefix", "decision": "block", "reason": "prefix block"},
            {"pattern": "x_", "scope": "prefix", "decision": "allow", "reason": "prefix allow"},
            {"pattern": "x_danger", "scope": "exact", "decision": "block", "reason": "exact block"},
            {"pattern": "mod_", "scope": "prefix", "decision": "allow", "reason": "prefix allow"},
            {"pattern": "mod_write", "scope": "exact", "decision": "needs_approval", "reason": "write approval"},
        ],
    }

    dec1, reason1 = avaliar_acl_ferramenta("safe_tool", policy=policy)
    assert dec1 == "block"
    assert reason1 == "prefix block"

    dec2, reason2 = avaliar_acl_ferramenta("x_danger", policy=policy)
    assert dec2 == "block"
    assert reason2 == "exact block"

    dec3, reason3 = avaliar_acl_ferramenta("mod_write", policy=policy)
    assert dec3 == "needs_approval"
    assert reason3 == "write approval"

    dec4, reason4 = avaliar_acl_ferramenta("unknown_read_only", policy=policy)
    assert dec4 == "allow"
    assert reason4 == "default_policy"


def test_fail_closed_block_never_resurrected_by_s1_fallback() -> None:
    tools_only_blocked = [{"name": "delegate_pmev_to_jules"}]
    filtradas, telem = interceptar_e_podar_ferramentas_s1(
        tools=tools_only_blocked,
        prompt="delegar tarefa para jules agora",
        registrar_telemetria=False,
    )
    assert filtradas == []
    assert telem.tools_original_count == 1
    assert telem.tools_retained_count == 0
    assert telem.pruned_count == 1
    assert telem.acl_blocked == ("delegate_pmev_to_jules",)

    # Mesmo quando todas as demais ferramentas sao podadas pela S1, a bloqueada nao volta.
    tools_mixed = [{"name": "jules_create_session"}, {"name": "run_sql"}]
    filtradas2, telem2 = interceptar_e_podar_ferramentas_s1(
        tools=tools_mixed,
        prompt="pesquise documentacao na web",
        registrar_telemetria=False,
    )
    nomes2 = [t["name"] for t in filtradas2]
    assert "jules_create_session" not in nomes2
    assert "jules_create_session" in telem2.acl_blocked


def test_needs_approval_retained_vs_allowed_and_logged_in_telemetry(tmp_path: Path) -> None:
    telemetry_file = tmp_path / "acl_telemetry.jsonl"
    tools = [
        {"name": "list_sota_tasks"},
        {"name": "execute_sota_task"},
        {"name": "delegate_pmev_to_jules"},
    ]

    filtradas_default, telem_default = interceptar_e_podar_ferramentas_s1(
        tools=tools,
        prompt="crie e atualize arquivos do projeto",
        registrar_telemetria=True,
        telemetry_path=telemetry_file,
        allow_needs_approval=False,
    )
    nomes_default = [t["name"] for t in filtradas_default]
    assert "list_sota_tasks" in nomes_default
    assert "execute_sota_task" not in nomes_default
    assert "delegate_pmev_to_jules" not in nomes_default
    assert telem_default.acl_blocked == ("delegate_pmev_to_jules",)
    assert telem_default.acl_needs_approval == ("execute_sota_task",)

    filtradas_approved, telem_approved = interceptar_e_podar_ferramentas_s1(
        tools=tools,
        prompt="crie e atualize arquivos do projeto",
        registrar_telemetria=True,
        telemetry_path=telemetry_file,
        allow_needs_approval=True,
    )
    nomes_approved = [t["name"] for t in filtradas_approved]
    assert "list_sota_tasks" in nomes_approved
    assert "execute_sota_task" in nomes_approved
    assert "delegate_pmev_to_jules" not in nomes_approved
    assert telem_approved.acl_blocked == ("delegate_pmev_to_jules",)
    assert telem_approved.acl_needs_approval == ("execute_sota_task",)

    registros = obter_telemetria_sessao(horas=1.0, telemetry_path=telemetry_file)
    assert len(registros) == 2
    assert registros[0]["acl_blocked"] == ["delegate_pmev_to_jules"]
    assert registros[0]["acl_needs_approval"] == ["execute_sota_task"]
    assert registros[1]["acl_needs_approval"] == ["execute_sota_task"]


def test_acl_loader_fails_closed_on_invalid_or_missing_policy(tmp_path: Path) -> None:
    missing = tmp_path / "missing_acl.json"
    with pytest.raises(ValueError, match="ausente"):
        carregar_politica_acl_mcp(acl_path=missing)

    bad_json = tmp_path / "bad.json"
    bad_json.write_text("{not valid json", encoding="utf-8")
    with pytest.raises(ValueError, match="JSON invalido"):
        carregar_politica_acl_mcp(acl_path=bad_json)

    bad_decision = tmp_path / "bad_decision.json"
    bad_decision.write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "default_policy": "allow",
                "rules": [
                    {"pattern": "foo", "scope": "exact", "decision": "maybe", "reason": "bad"},
                ],
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="decision"):
        carregar_politica_acl_mcp(acl_path=bad_decision)

    bad_scope = tmp_path / "bad_scope.json"
    bad_scope.write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "default_policy": "allow",
                "rules": [
                    {"pattern": "foo", "scope": "regex", "decision": "block", "reason": "bad"},
                ],
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="scope"):
        carregar_politica_acl_mcp(acl_path=bad_scope)

    conflict = tmp_path / "conflict.json"
    conflict.write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "default_policy": "allow",
                "rules": [
                    {"pattern": "foo", "scope": "exact", "decision": "allow", "reason": "r1"},
                    {"pattern": "FOO", "scope": "exact", "decision": "block", "reason": "r2"},
                ],
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="Conflito ACL"):
        carregar_politica_acl_mcp(acl_path=conflict)


def test_acl_cache_invalidates_on_mtime_change(tmp_path: Path) -> None:
    acl_file = tmp_path / "dynamic_acl.json"
    acl_file.write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "default_policy": "allow",
                "rules": [
                    {"pattern": "tool_a", "scope": "exact", "decision": "allow", "reason": "initial"},
                ],
            }
        ),
        encoding="utf-8",
    )
    dec_before, _ = avaliar_acl_ferramenta("tool_a", acl_path=acl_file)
    assert dec_before == "allow"

    stat_before = acl_file.stat()
    acl_file.write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "default_policy": "allow",
                "rules": [
                    {"pattern": "tool_a", "scope": "exact", "decision": "block", "reason": "updated"},
                ],
            }
        ),
        encoding="utf-8",
    )
    os.utime(acl_file, ns=(stat_before.st_atime_ns, stat_before.st_mtime_ns + 2_000_000))

    dec_after, reason_after = avaliar_acl_ferramenta("tool_a", acl_path=acl_file)
    assert dec_after == "block"
    assert reason_after == "updated"


def test_cli_mcp_acl_check_validates_real_policy_and_flags(tmp_path: Path) -> None:
    res = runner.invoke(ops_app, ["mcp-acl-check", "--strict", "--json"])
    assert res.exit_code == 0, res.output
    payload = json.loads(res.stdout)
    assert payload["total_discovered"] == 20
    assert payload["unclassified"] == []
    assert "delegate_pmev_to_jules" in payload["block"]
    assert "execute_sota_task" in payload["needs_approval"]
    assert "cm_run_code" in payload["needs_approval"]
    assert "list_sota_tasks" in payload["allow"]
    assert "cm_search_tools" in payload["allow"]

    res_single = runner.invoke(ops_app, ["mcp-acl-check", "--tool", "delegate_pmev_to_jules", "--json"])
    assert res_single.exit_code == 0, res_single.output
    single = json.loads(res_single.stdout)
    assert single["decision"] == "block"
    assert single["explicit"] is True

    corrupted = tmp_path / "corrupted_acl.json"
    corrupted.write_text("{invalid", encoding="utf-8")
    res_bad = runner.invoke(ops_app, ["mcp-acl-check", "--acl", str(corrupted)])
    assert res_bad.exit_code == 1


def test_live_acl_policy_is_fail_closed(monkeypatch: pytest.MonkeyPatch) -> None:
    policy = carregar_politica_acl_mcp()
    assert policy["default_policy"] in {"needs_approval", "block"}
    assert policy["default_policy"] == "needs_approval"

    for read_tool in ("read_url_content", "get_file_contents", "search_web", "fetch"):
        dec_read, _ = avaliar_acl_ferramenta(read_tool)
        assert dec_read == "allow", f"read-only tool {read_tool!r} should stay allowed"

    monkeypatch.delenv("MCP_ACL_STRICT_AUTONOMY", raising=False)
    dec_unknown, reason_unknown = avaliar_acl_ferramenta("unregistered_tool_probe")
    assert dec_unknown == "block"
    assert reason_unknown == "default_policy_strict_autonomy"

    dec_relaxed, reason_relaxed = avaliar_acl_ferramenta("unregistered_tool_probe", fail_closed_unlisted=False)
    assert dec_relaxed == "needs_approval"
    assert reason_relaxed == "default_policy"

    filtradas, telem = interceptar_e_podar_ferramentas_s1(
        tools=[{"name": "unregistered_tool_probe"}],
        prompt="executar probe desconhecida",
        registrar_telemetria=False,
    )
    assert filtradas == []
    assert telem.acl_blocked == ("unregistered_tool_probe",)

    monkeypatch.setenv("MCP_ACL_STRICT_AUTONOMY", "0")
    dec_optout, reason_optout = avaliar_acl_ferramenta("unregistered_tool_probe")
    assert dec_optout == "needs_approval"
    assert reason_optout == "default_policy"

    monkeypatch.setenv("MCP_ACL_STRICT_AUTONOMY", "1")
    dec_env, reason_env = avaliar_acl_ferramenta("unregistered_tool_probe")
    assert dec_env == "block"
    assert reason_env == "default_policy_strict_autonomy"
