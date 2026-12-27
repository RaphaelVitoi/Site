"""Testes hermeticos do bridge Chrysalis (sem rede, sem filesystem AGPL)."""

from __future__ import annotations

import hashlib
import io
import json
import logging
from unittest.mock import MagicMock, patch
import urllib.error

import pytest

from engine.chrysalis_bridge import (
    AgentMode,
    ChrysalisClient,
    ChrysalisHealth,
    EditPlan,
    build_compaction_summary,
    compute_revision,
    validate_workspace_path,
)

CONTENT = "hello"
OTHER = "world"


def test_revision_is_sha256_and_differs_from_other_content() -> None:
    expected = hashlib.sha256(CONTENT.encode("utf-8")).hexdigest()
    assert compute_revision(CONTENT) == expected
    assert compute_revision(CONTENT) != compute_revision(OTHER)
    assert len(compute_revision(CONTENT)) == 64


def test_workspace_path_normalizes_backslash_to_posix() -> None:
    assert validate_workspace_path("apps\\pmev\\notes.md") == "apps/pmev/notes.md"
    assert validate_workspace_path("notes.plan.md") == "notes.plan.md"
    assert validate_workspace_path("apps/solver.ipynb") == "apps/solver.ipynb"


def test_workspace_path_rejects_windows_device_and_separator_injection() -> None:
    for bad in ("CON", "apps/COM1.txt", "C:/x/y.md", "/abs/path.md", "a/../b.md", "a:b.md", "foo.", "foo "):
        try:
            validate_workspace_path(bad)
            rejected = False
        except ValueError:
            rejected = True
        assert rejected is True, f"deveria rejeitar {bad!r}"


def test_plan_mode_blocks_mutation_accept_requires_approval() -> None:
    plan = EditPlan(
        path="apps/x.md", new_content="novo", expected_revision=compute_revision(CONTENT), mode=AgentMode.PLAN
    )
    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    try:
        client.validate_edit(plan, current_revision=compute_revision(CONTENT), mutation=True)
        blocked = False
    except PermissionError:
        blocked = True
    assert blocked is True

    plan_acc = EditPlan(
        path="apps/x.md",
        new_content="novo",
        expected_revision=compute_revision(CONTENT),
        mode=AgentMode.ACCEPT,
        approved=False,
    )
    try:
        client.validate_edit(plan_acc, current_revision=compute_revision(CONTENT), mutation=True)
        blocked = False
    except PermissionError:
        blocked = True
    assert blocked is True


def test_stale_revision_is_rejected_never_silently_normalized() -> None:
    plan = EditPlan(
        path="apps/x.md", new_content="novo", expected_revision="deadbeef", mode=AgentMode.FULL, approved=True
    )
    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    try:
        client.validate_edit(plan, current_revision=compute_revision(CONTENT), mutation=True)
        rejected = False
    except RuntimeError as e:
        rejected = "revisao defasada" in str(e)
    assert rejected is True


def test_validate_edit_returns_revision_and_undo_id_bound_to_plan() -> None:
    current = compute_revision(CONTENT)
    plan = EditPlan(path="apps/x.md", new_content="novo", expected_revision=current, mode=AgentMode.FULL, approved=True)
    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    result = client.validate_edit(plan, current_revision=current, mutation=True)
    assert result.path == "apps/x.md"
    assert result.revision == compute_revision("novo")
    assert result.undo_id == compute_revision(f"apps/x.md\x00novo\x00{current}")


def test_compaction_summary_shape() -> None:
    summary = build_compaction_summary("goal", "progress", ["dec"], ["next"], ["a.md"], ["b.md"])
    assert summary["goal"] == "goal"
    assert summary["decisions"] == ["dec"]
    assert summary["files_changed"] == ["b.md"]


def test_base_url_boundaries_reject_file_and_external_http() -> None:
    for bad in ("file:///etc/passwd", "http://192.168.1.1:8788", "ftp://x/"):
        try:
            ChrysalisClient(base_url=bad)
            rejected = False
        except ValueError:
            rejected = True
        assert rejected is True, f"deveria rejeitar {bad!r}"
    assert ChrysalisClient(base_url="http://127.0.0.1:8788").is_configured is True
    assert ChrysalisClient(base_url="https://chrysalis.example.com").is_configured is True


def test_api_request_path_boundaries() -> None:
    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    for bad in ("/v2/apps", "/v1/../v2/apps", "/v1/apps?x=1", "https://evil.com/v1/apps"):
        try:
            client._url_for_path(bad)
            rejected = False
        except ValueError:
            rejected = True
        assert rejected is True, f"deveria rejeitar {bad!r}"
    assert client._url_for_path("/v1/apps") == "http://127.0.0.1:8788/v1/apps"


def test_list_apps_parses_documented_shape() -> None:
    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    payload = {"apps": [{"id": "a1", "name": "Solver", "updated": True}]}
    body = json.dumps(payload).encode("utf-8")
    response = MagicMock()
    response.read.return_value = body
    response.__enter__.return_value = response
    response.__exit__.return_value = False
    with patch("engine.chrysalis_bridge.urllib.request.urlopen", return_value=response) as mocked:
        apps = client.list_apps()
    assert mocked.called is True
    assert len(apps) == 1
    assert apps[0].id == "a1"
    assert apps[0]["name"] == "Solver"


def test_get_health_offline_on_connection_error(monkeypatch) -> None:
    # Hermético: ensure mockado para o teste nunca spawnar o binário real.
    monkeypatch.setattr(
        "engine.chrysalis_lifecycle.ensure_chrysalis_service",
        lambda base_url: {"status": "OFFLINE", "started": False, "reason": "binary-not-found"},
    )
    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    with patch("engine.chrysalis_bridge.urllib.request.urlopen", side_effect=urllib.error.URLError("refused")):
        health = client.get_health()
    assert isinstance(health, ChrysalisHealth)
    assert health.status == "OFFLINE"
    assert health.fallback_used is True
    assert "provenia" in health.to_dict()


def _resp(body: bytes):
    response = MagicMock()
    response.read.return_value = body
    response.__enter__.return_value = response
    response.__exit__.return_value = False
    return response


def test_get_health_online_via_v1_health_quando_apps_exige_auth(monkeypatch) -> None:
    """Binário 1.0.6: /v1/health público 200, /v1/apps 401 sem conta.

    O bridge sondava só o endpoint autenticado e declarava OFFLINE um
    serviço perfeitamente vivo (medido ao vivo em 2026-12-09)."""
    monkeypatch.setattr(
        "engine.chrysalis_lifecycle.ensure_chrysalis_service",
        lambda base_url: {"status": "ONLINE", "started": False, "reason": "already-serving"},
    )

    def fake_urlopen(req, timeout=None):
        url = req.full_url
        if url.endswith("/v1/apps"):
            import io

            raise urllib.error.HTTPError(url, 401, "Unauthorized", {}, io.BytesIO(b'{"error":"unauthorized"}'))
        if url.endswith("/v1/health"):
            return _resp(json.dumps({"ok": True, "version": "1.0.6"}).encode())
        raise AssertionError(url)

    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    with patch("engine.chrysalis_bridge.urllib.request.urlopen", side_effect=fake_urlopen):
        health = client.get_health()
    assert health.status == "ONLINE"
    assert health.apps_count == 0
    assert health.fallback_used is True
    assert "requer autenticacao" in health.reason


def test_api_token_do_ambiente_vira_header_bearer(monkeypatch) -> None:
    monkeypatch.setenv("CHRYSALIS_API_TOKEN", "segredo-de-teste")
    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    captured = {}

    def fake_urlopen(req, timeout=None):
        captured.update(dict(req.headers))
        return _resp(b'{"apps": []}')

    with patch("engine.chrysalis_bridge.urllib.request.urlopen", side_effect=fake_urlopen):
        client.list_apps()
    assert captured.get("Authorization") == "Bearer segredo-de-teste"


def test_sem_token_nao_envia_authorization(monkeypatch) -> None:
    monkeypatch.delenv("CHRYSALIS_API_TOKEN", raising=False)
    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    captured = {}

    def fake_urlopen(req, timeout=None):
        captured.update(dict(req.headers))
        return _resp(b'{"apps": []}')

    with patch("engine.chrysalis_bridge.urllib.request.urlopen", side_effect=fake_urlopen):
        client.list_apps()
    assert "Authorization" not in captured


def test_get_health_sem_token_nao_chama_apps_e_vai_direto_ao_health(monkeypatch, caplog) -> None:
    """Sem token, /v1/apps e 401 certo: o poll nao paga chamadas condenadas nem tracebacks."""
    monkeypatch.delenv("CHRYSALIS_API_TOKEN", raising=False)
    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    client._api_token = ""
    urls: list[str] = []

    def fake_urlopen(req, timeout=None):
        urls.append(req.full_url)
        if req.full_url.endswith("/v1/apps"):
            raise urllib.error.HTTPError(req.full_url, 401, "Unauthorized", {}, io.BytesIO(b'{"error":"unauthorized"}'))
        return _resp(json.dumps({"ok": True}).encode())

    with (
        patch("engine.chrysalis_bridge.urllib.request.urlopen", side_effect=fake_urlopen),
        caplog.at_level(logging.WARNING, logger="engine.chrysalis_bridge"),
    ):
        health = client.get_health()
    assert urls == ["http://127.0.0.1:8788/v1/health"]
    assert health.status == "ONLINE"
    assert health.apps_count == 0
    assert health.fallback_used is True
    assert "requer autenticacao" in health.reason
    assert [r for r in caplog.records if r.levelno >= logging.ERROR] == []


def test_get_health_sem_token_fora_do_ar_tenta_ensure_uma_vez(monkeypatch) -> None:
    """Servico fora do ar sem token: sonda publica, um ensure, nova sonda -- sem /v1/apps."""
    monkeypatch.delenv("CHRYSALIS_API_TOKEN", raising=False)
    ensure_calls: list[str] = []
    monkeypatch.setattr(
        "engine.chrysalis_lifecycle.ensure_chrysalis_service",
        lambda base_url: ensure_calls.append(base_url) or {"status": "ONLINE", "reason": "started"},
    )
    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    client._api_token = ""
    urls: list[str] = []

    def fake_urlopen(req, timeout=None):
        urls.append(req.full_url)
        if len(urls) == 1:
            raise urllib.error.URLError("refused")
        return _resp(json.dumps({"ok": True}).encode())

    with patch("engine.chrysalis_bridge.urllib.request.urlopen", side_effect=fake_urlopen):
        health = client.get_health()
    assert health.status == "ONLINE"
    assert ensure_calls == ["http://127.0.0.1:8788"]
    assert urls == ["http://127.0.0.1:8788/v1/health"] * 2


def test_401_com_token_loga_warning_sem_traceback(monkeypatch, caplog) -> None:
    """401 segue levantando RuntimeError, mas como warning -- nao exception com traceback."""
    monkeypatch.setenv("CHRYSALIS_API_TOKEN", "segredo-de-teste")
    client = ChrysalisClient(base_url="http://127.0.0.1:8788")

    def fake_urlopen(req, timeout=None):
        raise urllib.error.HTTPError(req.full_url, 401, "Unauthorized", {}, io.BytesIO(b'{"error":"unauthorized"}'))

    with (
        patch("engine.chrysalis_bridge.urllib.request.urlopen", side_effect=fake_urlopen),
        caplog.at_level(logging.WARNING, logger="engine.chrysalis_bridge"),
        pytest.raises(RuntimeError, match="401"),
    ):
        client.list_apps()
    erros_401 = [r for r in caplog.records if "401" in r.getMessage()]
    assert len(erros_401) == 1
    assert erros_401[0].levelno == logging.WARNING
    assert erros_401[0].exc_info is None


def test_delegate_readonly_returns_plan_enforced() -> None:
    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    result = client.delegate_readonly("ler apps")
    assert result["task"] == "ler apps"
    assert result["status"] == "PLAN_ENFORCED"
    assert result["mode"] == AgentMode.PLAN
