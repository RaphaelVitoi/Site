"""Testes de regressao do Sprint 4: ledger JSONL de revisoes_de_ancora, lock/started-at HAC e dry-run."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
import json
from pathlib import Path
from unittest.mock import MagicMock

import pytest

from scripts.ops import autopoietic_daily_cycle as ciclo
from scripts.ops import orca_bridge, orca_rl, record_gate


def test_revisoes_ledger_jsonl_valid_and_malformed(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    rel = record_gate.REVISOES_LEDGER_REL
    candidatas: list[tuple[str, dict]] = []
    erros: list[str] = []

    monkeypatch.setattr(
        record_gate,
        "linhas_adicionadas_numeradas",
        lambda _rel: [
            (
                1,
                json.dumps(
                    {
                        "ts": "2026-12-21",
                        "registros": ["reg-a", "reg-b"],
                        "caminhos": ["engine/x.py"],
                        "parecer": "Revisao valida em ledger JSONL.",
                    }
                ),
            ),
            (2, "{json-quebrado"),
        ],
    )
    record_gate._revisoes_no_ledger_em_stage([rel], candidatas, erros)
    assert len(candidatas) == 1
    assert candidatas[0][1] == ["reg-a", "reg-b"]
    assert any("JSONL invalida" in e for e in erros)


def test_orca_rl_locked_append_and_elapsed_stamp(tmp_path: Path) -> None:
    stamps = tmp_path / "orca_dispatch_stamps.jsonl"
    ledger = tmp_path / "orca_rl_ledger.jsonl"

    orca_rl.register_dispatch_stamp("req-s4", path=stamps, now=1000.0)
    elapsed = orca_rl.elapsed_since_dispatch("req-s4", path=stamps, now=1012.5)
    assert elapsed == 12.5

    recorded = orca_rl.record_rl_event(
        orca_rl.RLSignalInput(
            bot="Ars",
            request_id="req-s4",
            tier="L1",
            verdict="pass",
            origin_conductor="antigravity",
            actual_s=elapsed,
        ),
        ledger_path=ledger,
    )
    assert recorded["actual_s"] == 12.5
    assert len(orca_rl.load_rl_events(ledger)) == 1


def test_orca_bridge_started_at_unlocks_actual_s(tmp_path: Path) -> None:
    ledger = tmp_path / "orca_rl_ledger.jsonl"
    started = (datetime.now(UTC) - timedelta(seconds=15)).isoformat(timespec="seconds")
    rc = orca_bridge.main(
        [
            "rl-record",
            "--bot",
            "Ars",
            "--request-id",
            "req-started",
            "--tier",
            "L1",
            "--verdict",
            "pass",
            "--origin",
            "antigravity",
            "--started-at",
            started,
            "--ledger",
            str(ledger),
        ]
    )
    assert rc == 0
    events = orca_rl.load_rl_events(ledger)
    assert len(events) == 1
    assert events[0]["actual_s"] is not None
    assert events[0]["actual_s"] >= 14.0


def test_autopoietic_dry_run_skips_external_write_syncs(monkeypatch: pytest.MonkeyPatch) -> None:
    sync_mock = MagicMock(return_value=True)
    monkeypatch.setattr(ciclo, "_run_logged_sync", sync_mock)
    monkeypatch.setattr(ciclo, "_run_homeostasis_tests", lambda: (True, ["t.py"]))
    monkeypatch.setattr(
        ciclo,
        "evaluate_admissibility_gates",
        lambda **_kw: {"passed": False, "reasons": ["orca_rl_incomplete"]},
    )
    monkeypatch.setattr(ciclo, "_run_control_plane_dry_run", lambda dry_run=True: {"status": "OK", "dry_run": dry_run})

    summary = ciclo.execute_autopoietic_cycle(promote=False)
    assert summary["dry_run"] is True
    assert summary["external_writes"] == []
    assert summary["jules"]["status"] == "skipped_dry_run"
    assert summary["stitch"]["status"] == "skipped_dry_run"
    sync_mock.assert_not_called()
