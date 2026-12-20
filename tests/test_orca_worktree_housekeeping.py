"""Testes unitarios para scripts/ops/orca_worktree_housekeeping.py."""

from __future__ import annotations

import sys
from types import SimpleNamespace

import pytest

from scripts.ops import orca_worktree_housekeeping as hk


def test_main_skips_when_orca_runtime_unavailable(monkeypatch, capsys) -> None:
    payload = '{"ok": false, "error": {"code": "runtime_unavailable", "message": "Orca is not running."}}'

    monkeypatch.setattr(hk, "orca_exe", lambda: "orca")
    monkeypatch.setattr(
        hk.subprocess,
        "run",
        lambda *args, **kwargs: SimpleNamespace(returncode=1, stdout=payload, stderr=""),
    )
    monkeypatch.setattr(sys, "argv", ["orca_worktree_housekeeping.py"])

    assert hk.main() == 0
    out = capsys.readouterr().out
    assert "[SKIP]" in out


def test_orca_json_raises_system_exit_on_real_error(monkeypatch) -> None:
    monkeypatch.setattr(hk, "orca_exe", lambda: "orca")
    monkeypatch.setattr(
        hk.subprocess,
        "run",
        lambda *args, **kwargs: SimpleNamespace(returncode=2, stdout="", stderr="boom: invalid flag"),
    )

    with pytest.raises(SystemExit):
        hk.orca_json(["worktree", "list", "--json"])


def test_evaluate_retains_protected_and_removes_eligible(monkeypatch) -> None:
    now_ms = 20 * 86_400_000
    old_ms = 10 * 86_400_000

    assert (
        hk.evaluate({"isMainWorktree": True, "path": r"C:\repo", "branch": "refs/heads/main"}, {}, 7, now_ms)[0]
        == "keep"
    )
    assert (
        hk.evaluate({"path": r"C:\Users\u\.orca\bots\phlegma", "branch": "refs/heads/feat"}, {}, 7, now_ms)[0] == "keep"
    )

    # Branch nao mergeada -> keep
    monkeypatch.setattr(hk, "base_ref", lambda _path: "origin/main")
    monkeypatch.setattr(hk, "git_out", lambda _path, *args: "")
    monkeypatch.setattr(hk.subprocess, "run", lambda *args, **kwargs: SimpleNamespace(returncode=1))
    action, reasons = hk.evaluate(
        {"path": r"C:\wt1", "branch": "refs/heads/wip", "lastActivityAt": old_ms}, {}, 7, now_ms
    )
    assert action == "keep"
    assert any("nao contida" in r for r in reasons)

    # Branch mergeada, limpa, inativa >= 7d, sem agentes -> remove
    monkeypatch.setattr(hk.subprocess, "run", lambda *args, **kwargs: SimpleNamespace(returncode=0))
    action, reasons = hk.evaluate(
        {"path": r"C:\wt2", "branch": "refs/heads/done", "lastActivityAt": old_ms}, {}, 7, now_ms
    )
    assert action == "remove"
    assert reasons == []
