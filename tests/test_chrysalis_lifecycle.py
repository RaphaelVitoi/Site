"""Lifecycle do servico externo Chrysalis (:8788): ensure idempotente.

O binario AGPL segue processo externo (fronteira HTTP-only do bridge);
estes testes provam a orquestracao sem nunca spawnar processo real:
todas as costuras (spawn/probe/resolucao de binario/relogio) sao injetadas.
"""

from __future__ import annotations

import pytest

from engine.chrysalis_lifecycle import ensure_chrysalis_service


class FakeClock:
    def __init__(self) -> None:
        self.t = 1000.0

    def __call__(self) -> float:
        return self.t


def test_servindo_nao_spawna(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("CHRYSALIS_AUTOSTART", "true")
    spawns: list[list[str]] = []
    result = ensure_chrysalis_service(
        "http://127.0.0.1:8788",
        spawn=spawns.append,
        is_serving=lambda: True,
        resolve_binary=lambda: "C:/fake/chrysalis.cmd",
        autostart_enabled=lambda: True,
    )
    assert result["status"] == "ONLINE"
    assert result["started"] is False
    assert spawns == []


def test_fora_do_ar_sobe_e_confirma(monkeypatch: pytest.MonkeyPatch):
    probes = iter([False, False, True])
    spawns: list[list[str]] = []
    result = ensure_chrysalis_service(
        "http://127.0.0.1:8788",
        spawn=spawns.append,
        is_serving=lambda: next(probes),
        resolve_binary=lambda: "C:/fake/chrysalis.cmd",
        autostart_enabled=lambda: True,
    )
    assert result["status"] == "ONLINE"
    assert result["started"] is True
    assert len(spawns) == 1
    cmd = spawns[0]
    assert any("chrysalis" in part for part in cmd)
    assert any("--lan" in part or "false" in part for part in cmd)


def test_binario_ausente_nao_spawna(monkeypatch: pytest.MonkeyPatch):
    spawns: list[list[str]] = []
    result = ensure_chrysalis_service(
        "http://127.0.0.1:8788",
        spawn=spawns.append,
        is_serving=lambda: False,
        resolve_binary=lambda: None,
        autostart_enabled=lambda: True,
    )
    assert result["status"] == "OFFLINE"
    assert result["reason"] == "binary-not-found"
    assert spawns == []


def test_autostart_desligado_nao_spawna():
    spawns: list[list[str]] = []
    result = ensure_chrysalis_service(
        "http://127.0.0.1:8788",
        spawn=spawns.append,
        is_serving=lambda: False,
        resolve_binary=lambda: "C:/fake/chrysalis.cmd",
        autostart_enabled=lambda: False,
    )
    assert result["status"] == "OFFLINE"
    assert result["reason"] == "autostart-disabled"
    assert spawns == []


def test_cooldown_evita_respawn_em_loop():
    clock = FakeClock()
    spawns: list[list[str]] = []

    def fake_spawn(cmd: list[str]) -> None:
        spawns.append(cmd)

    kwargs = {
        "spawn": fake_spawn,
        "is_serving": lambda: False,
        "resolve_binary": lambda: "C:/fake/chrysalis.cmd",
        "autostart_enabled": lambda: True,
        "monotonic": clock,
        "poll_interval_s": 0.0,
        "ready_timeout_s": 0.0,
    }
    # Porta exclusiva: o cache de cooldown é por base_url e persiste no processo.
    first = ensure_chrysalis_service("http://127.0.0.1:18789", **kwargs)
    segundo = ensure_chrysalis_service("http://127.0.0.1:18789", **kwargs)
    assert first["reason"] == "spawn-timeout"
    assert segundo["reason"] == "spawn-cooldown"
    assert len(spawns) == 1

    clock.t += 61.0
    ensure_chrysalis_service("http://127.0.0.1:18789", **kwargs)
    assert len(spawns) == 2


def test_get_health_tenta_autostart_e_retenta(monkeypatch: pytest.MonkeyPatch):
    """OFFLINE na 1ª sonda → ensure sobe o serviço → 2ª sonda ONLINE.

    Fluxo com token: sem token o get_health sonda so /v1/health (ver
    test_chrysalis_bridge); com token, /v1/apps e o caminho de contagem real.
    """
    from engine.chrysalis_bridge import ChrysalisApp, ChrysalisClient

    monkeypatch.setenv("CHRYSALIS_API_TOKEN", "token-de-teste")
    calls = {"ensure": 0}

    def fake_ensure(base_url: str) -> dict:
        calls["ensure"] += 1
        return {"status": "ONLINE", "started": True, "reason": "spawned"}

    monkeypatch.setattr("engine.chrysalis_lifecycle.ensure_chrysalis_service", fake_ensure)

    client = ChrysalisClient(base_url="http://127.0.0.1:8788")
    attempts = {"n": 0}

    def flaky_list_apps() -> list[ChrysalisApp]:
        attempts["n"] += 1
        if attempts["n"] == 1:
            raise RuntimeError("connection refused")
        return [ChrysalisApp(id="a1", name="App")]

    monkeypatch.setattr(client, "list_apps", flaky_list_apps)
    health = client.get_health()
    assert health.status == "ONLINE"
    assert health.apps_count == 1
    assert calls["ensure"] == 1
    assert attempts["n"] == 2
