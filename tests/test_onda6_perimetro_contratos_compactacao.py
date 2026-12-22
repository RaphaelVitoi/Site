"""Testes de regressao da Onda 6: perimetro local, contratos mortos e compactacao de reports."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from unittest.mock import patch

from fastapi import HTTPException
import pytest

from core import config as core_config
from httpmesh import app as httpmesh_app
from scripts.ops import orca_bridge
from tools.hybrid_router import app as hybrid_app

RAIZ = Path(__file__).resolve().parent.parent


class TestHttpMeshAndHybridRouterAuth:
    def test_httpmesh_auth_fail_closed_in_cloud_run(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("K_SERVICE", "vitoi-httpmesh")
        monkeypatch.delenv("HTTPMESH_API_KEY", raising=False)
        monkeypatch.delenv("API_SECRET_TOKEN", raising=False)
        monkeypatch.delenv("HTTPMESH_REQUIRE_AUTH", raising=False)
        with pytest.raises(HTTPException) as exc:
            httpmesh_app._verify_httpmesh_auth(None)
        assert exc.value.status_code == 503

    def test_httpmesh_auth_401_403_200(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("HTTPMESH_API_KEY", "segredo-httpmesh")
        with pytest.raises(HTTPException) as exc401:
            httpmesh_app._verify_httpmesh_auth(None)
        assert exc401.value.status_code == 401

        with pytest.raises(HTTPException) as exc403:
            httpmesh_app._verify_httpmesh_auth("Bearer errado")
        assert exc403.value.status_code == 403

        httpmesh_app._verify_httpmesh_auth("Bearer segredo-httpmesh")

    def test_hybrid_router_auth_fail_closed_in_cloud_run(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("K_SERVICE", "vitoi-hybrid-router")
        monkeypatch.delenv("HYBRID_ROUTER_API_KEY", raising=False)
        monkeypatch.delenv("API_SECRET_TOKEN", raising=False)
        monkeypatch.delenv("HYBRID_ROUTER_REQUIRE_AUTH", raising=False)
        with pytest.raises(HTTPException) as exc:
            hybrid_app._verify_hybrid_router_auth(None)
        assert exc.value.status_code == 503

    def test_hybrid_router_auth_401_403_200(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("HYBRID_ROUTER_API_KEY", "segredo-hybrid")
        with pytest.raises(HTTPException) as exc401:
            hybrid_app._verify_hybrid_router_auth(None)
        assert exc401.value.status_code == 401

        with pytest.raises(HTTPException) as exc403:
            hybrid_app._verify_hybrid_router_auth("Bearer errado")
        assert exc403.value.status_code == 403

        hybrid_app._verify_hybrid_router_auth("Bearer segredo-hybrid")


def test_resolver_modelos_sem_warning_routing_policy(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING, logger="core.config"):
        resolvido = core_config._resolver_modelos({"alpha": {"primary_model": "gemini-4-neon"}})
    assert resolvido == {"@alpha": "gemini-4-neon"}
    assert not any("routing_policy" in rec.message for rec in caplog.records)


def test_autonomy_json_removido() -> None:
    assert not (RAIZ / "autonomy.json").exists()


def test_orca_vm_scripts_sem_gh_token_em_argv() -> None:
    for rel in (
        "scripts/orca-vm/vercel-base-snapshot.sh",
        "scripts/orca-vm/vercel-create.sh",
        "scripts/orca-vm/vercel-resume.sh",
    ):
        src = (RAIZ / rel).read_text(encoding="utf-8")
        assert '--env "GH_TOKEN=' not in src, rel


def test_release_dispatch_lease_so_devolve_o_proprio_request(tmp_path: Path) -> None:
    """O hop encerrado devolve seu lease; lease alheio (outro request ou dono) fica."""
    leases = tmp_path / "leases.json"
    dono = "antigravity:bot:Virtus"
    orca_bridge.acquire_worktree_lease(tmp_path, dono, request_id="req_a", leases_path=leases)

    assert orca_bridge._release_dispatch_lease(tmp_path, dono, "req_b", leases) is None
    assert orca_bridge._release_dispatch_lease(tmp_path, "outro:bot", "req_a", leases) is None
    dados = json.loads(leases.read_text(encoding="utf-8"))
    assert next(iter(dados.values()))["request_id"] == "req_a"

    liberado = orca_bridge._release_dispatch_lease(tmp_path, dono, "req_a", leases)
    assert liberado
    assert liberado["released"] is True
    assert json.loads(leases.read_text(encoding="utf-8")) == {}


def test_orca_bridge_adquire_lease_em_escrita_e_nao_em_dry_run(tmp_path: Path) -> None:
    leases = tmp_path / "leases.json"
    req_dry = orca_bridge.DispatchRequest(
        origin_conductor="antigravity",
        worktree_path=tmp_path.as_posix(),
        leases_path=leases,
        dry_run=True,
    )
    res_dry = orca_bridge.dispatch_via_fio_mailbox("bot:Virtus", "L2", "teste", "tarefa", req_dry)
    assert res_dry["dry_run"] is True
    assert not leases.exists()

    req_write = orca_bridge.DispatchRequest(
        origin_conductor="antigravity",
        worktree_path=tmp_path.as_posix(),
        leases_path=leases,
        dry_run=False,
    )
    with patch.object(orca_bridge, "dispatch_to_bot", return_value={"ok": True}):
        orca_bridge.dispatch_via_fio_mailbox("bot:Virtus", "L2", "teste", "tarefa", req_write)
    assert leases.is_file()
    dados = json.loads(leases.read_text(encoding="utf-8"))
    assert len(dados) == 1

    # CLI lease-acquire e lease-release (sem tocar ~/.orca/worktree-leases.json)
    with (
        patch.object(orca_bridge, "acquire_worktree_lease", return_value={"ok": True}) as mock_acq,
        patch.object(orca_bridge, "release_worktree_lease", return_value={"ok": True}) as mock_rel,
    ):
        rc_acq = orca_bridge.main(
            ["lease-acquire", "--worktree", str(tmp_path), "--owner", "antigravity:test", "--json"]
        )
        rc_rel = orca_bridge.main(["lease-release", "--worktree", str(tmp_path), "--force", "--json"])
        assert rc_acq == 0
        assert rc_rel == 0
        mock_acq.assert_called_once()
        mock_rel.assert_called_once()


def test_historico_revisoes_jsonl_valido() -> None:
    shards = sorted((RAIZ / "reports").glob("revisoes_ancora_historico_*.jsonl"))
    assert len(shards) >= 1
    total = 0
    for ledger in shards:
        assert ledger.stat().st_size < 5 * 1024 * 1024, ledger.name
        linhas = [ln for ln in ledger.read_text(encoding="utf-8").splitlines() if ln.strip()]
        assert len(linhas) > 0
        total += len(linhas)
        for ln in linhas[:25]:
            obj = json.loads(ln)
            assert isinstance(obj, dict)
            assert "origem" in obj
    assert total > 0
