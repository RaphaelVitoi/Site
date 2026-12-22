"""Testes offline do watch-child: polling read-only de chat e wake unico/idempotente ao pai."""

from __future__ import annotations

import json

import pytest

from scripts.ops import orca_bridge

REQUEST_ID = "req_abcdef012345"
OTHER_REQUEST_ID = "req_999999999999"


def _handoff(request_id: str = REQUEST_ID) -> dict[str, object]:
    return {
        "schema_version": "1.0",
        "request_id": request_id,
        "tier": "L2",
        "bot": "Artifex",
        "verdict": "pass",
        "changed": ["scripts/ops/orca_bridge.py"],
        "evidence": ["pytest verde"],
        "not_verified": ["push"],
        "residuals": ["revisao Tier 0"],
    }


def _fenced(payload: dict[str, object]) -> str:
    return f"Resumo do filho.\n```json\n{json.dumps(payload, ensure_ascii=False)}\n```\n"


def _read_payload(*texts: str, state: str = "idle") -> dict[str, object]:
    return {
        "ok": True,
        "result": {
            "state": state,
            "messages": [{"kind": "message", "role": "assistant", "text": text} for text in texts],
        },
    }


def test_watch_child_dry_run_nao_envia_wake(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(orca_bridge, "resolve_bot_session_id", lambda _name: "orca_session_id:child")
    monkeypatch.setattr(
        orca_bridge,
        "_read_chat_reply",
        lambda _sid, _rid, _limit: ({"ok": True}, _fenced(_handoff()), "idle"),
    )
    with pytest.MonkeyPatch.context() as mp:
        sends: list[tuple[object, ...]] = []
        mp.setattr(
            orca_bridge,
            "chat_send_to_bot",
            lambda *args, **kwargs: sends.append((args, kwargs)) or {"ok": True},
        )
        res = orca_bridge.watch_child("Artifex", REQUEST_ID, dry_run=True, max_wait=0)
    assert sends == []
    assert res["ok"] is True
    assert res["timed_out"] is False
    assert res["wake_sent"] is False
    wake = res["wake"]
    assert wake["dry_run"] is True
    assert wake["skipped"] is True
    assert wake["recipient"] == "bot:Virtus"
    assert REQUEST_ID in wake["task"]
    wake_payload = orca_bridge.extract_json_block(wake["task"])
    assert wake_payload == {
        "request_id": REQUEST_ID,
        "verdict": "pass",
        "changed": ["scripts/ops/orca_bridge.py"],
        "residuals": ["revisao Tier 0"],
    }


def test_watch_child_dispara_wake_unico_e_idempotente(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(orca_bridge, "resolve_bot_session_id", lambda _name: "orca_session_id:child")
    monkeypatch.setattr(
        orca_bridge,
        "_read_chat_reply",
        lambda _sid, _rid, _limit: ({"ok": True}, _fenced(_handoff()), "idle"),
    )
    calls: list[dict[str, object]] = []

    def fake_send(recipient: str, tier: str, subject: str, task: str, request: object = None) -> dict[str, object]:
        calls.append({"recipient": recipient, "tier": tier, "subject": subject, "task": task, "request": request})
        return {"ok": True, "request_id": getattr(request, "request_id", None)}

    monkeypatch.setattr(orca_bridge, "chat_send_to_bot", fake_send)
    res1 = orca_bridge.watch_child("Artifex", REQUEST_ID, max_wait=0)
    assert len(calls) == 1
    res2 = orca_bridge.watch_child("bot:Artifex", REQUEST_ID, wake_parent="bot:Virtus", max_wait=0)
    assert len(calls) == 2
    for res in (res1, res2):
        assert res["ok"] is True
        assert res["wake_sent"] is True
        assert res["timed_out"] is False
    req1 = calls[0]["request"]
    req2 = calls[1]["request"]
    assert isinstance(req1, orca_bridge.DispatchRequest)
    assert isinstance(req2, orca_bridge.DispatchRequest)
    assert req1.wait_seconds == 0
    assert req1.request_id == req2.request_id
    assert req1.request_id == res1["wake_request_id"]
    assert orca_bridge._REQUEST_ID_RE.match(str(req1.request_id))
    assert calls[0]["recipient"] == "bot:Virtus"
    assert calls[0]["tier"] == "L1"
    assert REQUEST_ID in str(calls[0]["subject"])
    wake_payload = orca_bridge.extract_json_block(str(calls[0]["task"]))
    assert wake_payload == {
        "request_id": REQUEST_ID,
        "verdict": "pass",
        "changed": ["scripts/ops/orca_bridge.py"],
        "residuals": ["revisao Tier 0"],
    }


def test_watch_child_timeout_sem_wake_falso(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(orca_bridge, "resolve_bot_session_id", lambda _name: "orca_session_id:child")
    monkeypatch.setattr(orca_bridge, "_read_chat_reply", lambda _sid, _rid, _limit: ({"ok": True}, None, "working"))
    sends: list[tuple[object, ...]] = []
    monkeypatch.setattr(
        orca_bridge,
        "chat_send_to_bot",
        lambda *args, **kwargs: sends.append((args, kwargs)) or {"ok": True},
    )
    rc = orca_bridge.main(
        [
            "watch-child",
            "--child",
            "Artifex",
            "--request-id",
            REQUEST_ID,
            "--max-wait",
            "0",
            "--poll-interval",
            "15",
            "--json",
        ]
    )
    assert rc == 1
    assert sends == []
    out = json.loads(capsys.readouterr().out)
    assert out["ok"] is False
    assert out["timed_out"] is True
    assert out["wake_sent"] is False


def test_watch_child_ignora_envelope_com_request_id_alheio_e_aceita_o_esperado(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(orca_bridge, "resolve_bot_session_id", lambda _name: "orca_session_id:child")
    reads = [
        _read_payload(_fenced(_handoff(OTHER_REQUEST_ID))),
        _read_payload(_fenced(_handoff(REQUEST_ID))),
    ]

    def fake_run_orca(args: list[str], **_kwargs: object) -> dict[str, object]:
        assert args[:2] == ["agent", "read"]
        return reads.pop(0)

    monkeypatch.setattr(orca_bridge, "_run_orca", fake_run_orca)
    monkeypatch.setattr(orca_bridge.time, "sleep", lambda _seconds: None)
    calls: list[tuple[object, ...]] = []
    monkeypatch.setattr(
        orca_bridge,
        "chat_send_to_bot",
        lambda *args, **kwargs: calls.append((args, kwargs)) or {"ok": True},
    )
    res = orca_bridge.watch_child("Artifex", REQUEST_ID, max_wait=10, poll_interval=0.01)
    assert res["ok"] is True
    assert res["response"]["request_id"] == REQUEST_ID
    assert len(calls) == 1
    assert reads == []


def test_watch_child_so_com_envelope_alheio_termina_em_timeout_sem_wake(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(orca_bridge, "resolve_bot_session_id", lambda _name: "orca_session_id:child")
    reads = [_read_payload(_fenced(_handoff(OTHER_REQUEST_ID)))]

    def fake_run_orca(args: list[str], **_kwargs: object) -> dict[str, object]:
        assert args[:2] == ["agent", "read"]
        assert reads
        return reads.pop(0)

    monkeypatch.setattr(orca_bridge, "_run_orca", fake_run_orca)
    sends: list[tuple[object, ...]] = []
    monkeypatch.setattr(
        orca_bridge,
        "chat_send_to_bot",
        lambda *args, **kwargs: sends.append((args, kwargs)) or {"ok": True},
    )
    res = orca_bridge.watch_child("Artifex", REQUEST_ID, max_wait=0)
    assert res["ok"] is False
    assert res["timed_out"] is True
    assert res["wake_sent"] is False
    assert sends == []
