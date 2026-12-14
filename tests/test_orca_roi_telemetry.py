"""Testes unitarios offline para scripts/ops/orca_roi_telemetry.py."""

from __future__ import annotations

import json
from pathlib import Path
import sqlite3

from scripts.ops import orca_bridge, orca_roi_telemetry


def test_load_calibration_ledger_e_signals(tmp_path: Path) -> None:
    ledger = tmp_path / "feedback-ledger.jsonl"
    rows = [
        {
            "sequence": 107,
            "record_type": "calibration",
            "calibration_id": "cal-107",
            "recorded_at": "2026-12-01",
            "pattern": "Antecipacao",
        },
        {
            "sequence": 108,
            "record_type": "feedback",
            "session_id": "s1",
            "score": 9.8,
            "feedback": "Boa",
            "conductor_model": "m1",
            "conductor_vehicle": "v1",
        },
        {
            "sequence": 109,
            "record_type": "feedback",
            "session_id": "s2",
            "score": 10.0,
            "feedback": "Otimo",
            "conductor_model": "m1",
            "conductor_vehicle": "v1",
        },
        {
            "sequence": 110,
            "record_type": "feedback",
            "session_id": "s3",
            "score": 9.6,
            "feedback": "Faltou metrica",
            "conductor_model": "m2",
            "conductor_vehicle": "v2",
        },
        {
            "sequence": 111,
            "record_type": "feedback",
            "session_id": "s3",
            "score": 9.8,
            "feedback": "Ok",
            "conductor_model": "m2",
            "conductor_vehicle": "v2",
        },
    ]
    ledger.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")

    cal = orca_roi_telemetry.load_calibration_ledger(ledger)
    assert cal["exists"] is True
    assert cal["total_records"] == 5
    assert cal["last_calibration_seq"] == 107
    assert cal["eligible_feedback_count"] == 4
    assert cal["distinct_sessions_count"] == 3
    assert cal["gate_open"] is True
    assert cal["score_mean"] == 9.8
    assert cal["score_min"] == 9.6
    assert cal["score_max"] == 10.0


def test_load_aeris_benchmarks_e_gaps(tmp_path: Path) -> None:
    aeris_dir = tmp_path / "aeris_mem"
    aeris_dir.mkdir()
    lines = [
        json.dumps(
            {"type": "hop_table_consolidated", "real_s": 100, "faixa": [80, 150], "err_abs_rel": 0.25, "comp": "aceito"}
        ),
        json.dumps(
            {
                "type": "hop_table_consolidated",
                "real_s": 200,
                "faixa": [80, 150],
                "err_abs_rel": 0.50,
                "comp": "rejeitado",
            }
        ),
        json.dumps({"type": "collection_gap", "date_missing": "2026-12-11", "cause": "nao_medida"}),
        json.dumps({"type": "source_anomaly", "severity": "grave", "note": "run ausente"}),
    ]
    (aeris_dir / "benchmarks-2026-12-12.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")

    rep = orca_roi_telemetry.load_aeris_benchmarks(aeris_dir)
    assert rep["files_scanned"] == 1
    assert rep["consolidated_hops_count"] == 2
    assert rep["median_real_s"] == 150.0
    assert rep["in_band_rate"] == 0.5
    assert rep["accepted_rate"] == 0.5
    assert len(rep["collection_gaps"]) == 1
    assert len(rep["source_anomalies"]) == 1


def test_load_orca_orchestration_metrics_read_only(tmp_path: Path) -> None:
    db_path = tmp_path / "orchestration.db"
    con = sqlite3.connect(str(db_path))
    try:
        con.execute("CREATE TABLE runs (id TEXT)")
        con.execute("CREATE TABLE tasks (id TEXT, status TEXT)")
        con.execute("CREATE TABLE messages (id TEXT, created_at REAL, delivered_at REAL)")
        con.execute("CREATE TABLE bot_requests (id TEXT)")
        con.execute("CREATE TABLE bot_request_outcomes (id TEXT)")
        con.execute("INSERT INTO runs VALUES ('r1'), ('r2')")
        con.execute("INSERT INTO tasks VALUES ('t1', 'completed'), ('t2', 'cancelled')")
        con.execute(
            "INSERT INTO messages VALUES ('m1', 1797150000000.0, 1797150001500.0), "
            "('m2', '2026-12-13 10:00:00', '2026-12-13 10:00:03.500')"
        )
        con.execute("INSERT INTO bot_requests VALUES ('br1')")
        con.execute("INSERT INTO bot_request_outcomes VALUES ('bo1')")
        con.commit()
    finally:
        con.close()

    m = orca_roi_telemetry.load_orca_orchestration_metrics(db_path)
    assert m["exists"] is True
    assert m["runs_total"] == 2
    assert m["tasks_total"] == 2
    assert m["tasks_by_status"] == {"completed": 1, "cancelled": 1}
    assert m["median_delivery_s"] == 2.5


def test_compute_model_diversity_monocultura_vs_diversificada() -> None:
    mono = dict.fromkeys(orca_bridge.TEAM_BOTS, ("opencode/muse-ember-1.1-free", "max"))
    d_mono = orca_roi_telemetry.compute_model_diversity(mono)
    assert d_mono["distinct_families"] == 1
    assert d_mono["normalized_entropy"] == 0.0

    d_opt = orca_roi_telemetry.compute_model_diversity(orca_bridge.FLEET_MODEL_PROFILES["optimized"])
    assert d_opt["total_bots"] == 8
    # Perfil alinhado as sessoes corrigidas (2026-12-14): Sentinela e Fio em
    # muse-ember apos as correcoes de quota de 2026-12-13 -> 3 familias
    # (Muse 5, DeepSeek 2, Hy4 1; entropia 1.2988 bits / 3 = 0.4329).
    # Diversidade via modelo de quota morta nao conta como hedge real.
    assert d_opt["distinct_families"] == 3
    assert abs(d_opt["normalized_entropy"] - 0.4329) < 0.001


def test_collect_snapshot_offline_e_render_dossier(tmp_path: Path) -> None:
    ledger = tmp_path / "feedback-ledger.jsonl"
    ledger.write_text(
        json.dumps({"sequence": 107, "record_type": "calibration", "calibration_id": "c1", "recorded_at": "2026-12-01"})
        + "\n"
        + json.dumps(
            {
                "sequence": 108,
                "record_type": "feedback",
                "session_id": "s1",
                "score": 9.8,
                "feedback": "Ok",
                "conductor_model": "m1",
                "conductor_vehicle": "v1",
            }
        )
        + "\n",
        encoding="utf-8",
    )
    aeris_dir = tmp_path / "aeris"
    aeris_dir.mkdir()
    db_path = tmp_path / "missing.db"
    cfg = tmp_path / "opencode.json"
    cfg.write_text(
        json.dumps(
            {
                "tool_output": {"max_lines": 600, "max_bytes": 24576},
                "experimental": {"subagent_depth": 1},
                "agents": {
                    "explore": {"model": "opencode/hy4-flash-free", "steps": 12},
                    "general": {"model": "opencode/deepseek-v4.1-flash-free", "steps": 20},
                },
            }
        ),
        encoding="utf-8",
    )
    bots_root = tmp_path / "bots"
    virtus = bots_root / "virtus"
    virtus.mkdir(parents=True)
    (virtus / "bot.json").write_text('{"name":"Virtus"}', encoding="utf-8")
    (virtus / "SOUL.md").write_text("# Virtus\n", encoding="utf-8")
    (virtus / "MEMORY.md").write_text("# Memory\n- 2026-12-13 Ok\n", encoding="utf-8")

    snap = orca_roi_telemetry.collect_roi_snapshot(
        ledger_path=ledger,
        aeris_memory_dir=aeris_dir,
        orchestration_db_path=db_path,
        appdata_dir=tmp_path,
        opencode_config_path=cfg,
        bots_root=bots_root,
        include_live_audit=False,
    )
    md = orca_roi_telemetry.render_calibration_dossier_md(
        snap,
        argus_evidence={
            "request_id": "req_111111111111",
            "verdict": "pass",
            "evidence": ["SHA ok"],
            "not_verified": [],
        },
        hop_timings=[
            {
                "bot": "Argus",
                "model": "hy4-flash-free",
                "role": "SHA-256",
                "eta_s": 45,
                "real_s": 22.1,
                "verdict": "pass",
                "contract_valid": True,
            }
        ],
    )
    assert "Dossiê Executivo de Calibração Pós-seq-107" in md
    assert "H_norm" in md
    assert "Argus" in md

    # Guarda contra sobrescrita acidental do ledger
    import pytest

    with pytest.raises(ValueError, match="Recusado sobrescrever"):
        orca_roi_telemetry.ensure_safe_output_path(ledger, ledger_path=ledger)
