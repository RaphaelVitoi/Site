"""Hermetic schema and coverage tests for data/laya_teacher_canary.jsonl (Onda 4A)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from typer.testing import CliRunner

from llm.s1_packs import load_s1_packs
import scripts.cli.nexus as _nx  # noqa: F401 - evita ciclo pre-existente em commands.__init__

runner = CliRunner()

from scripts.cli.commands.ops import ops_app  # noqa: E402

CANARY_PATH = Path(__file__).resolve().parent.parent / "data" / "laya_teacher_canary.jsonl"
ORIGINAL_IDS = frozenset({"cp-route-simple", "cp-effort-low", "poker-bubble-noul", "poker-dry-board"})


def _load_canary_rows() -> list[dict[str, Any]]:
    raw_lines = [line for line in CANARY_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    return [json.loads(line) for line in raw_lines]


def _build_qid_to_pack() -> tuple[dict[str, str], dict[str, dict[str, Any]]]:
    packs = load_s1_packs()
    qid_to_pack: dict[str, str] = {}
    qid_to_spec: dict[str, dict[str, Any]] = {}
    for pack_id, pack_meta in packs.items():
        for qid, spec in (pack_meta.get("questions") or {}).items():
            qid_to_pack[qid] = pack_id
            qid_to_spec[qid] = spec
    return qid_to_pack, qid_to_spec


def _assert_expected_domain(qtype: str, exp_val: Any, criteria: Any) -> None:
    if qtype == "choice":
        assert isinstance(criteria, dict)
        assert isinstance(exp_val, str)
        assert exp_val in criteria
    elif qtype == "noul":
        assert isinstance(exp_val, bool)
    elif qtype == "score":
        assert isinstance(criteria, list)
        assert isinstance(exp_val, int)
        assert not isinstance(exp_val, bool)
        assert 0 <= exp_val < len(criteria)
    else:
        raise AssertionError(f"Unsupported question type: {qtype!r}")


def test_laya_canary_schema_and_pack_coverage() -> None:
    packs = load_s1_packs()
    qid_to_pack, qid_to_spec = _build_qid_to_pack()
    rows = _load_canary_rows()

    assert 24 <= len(rows) <= 32

    seen_ids: set[str] = set()
    pack_counts: dict[str, int] = dict.fromkeys(packs, 0)
    seen_types: set[str] = set()

    for row in rows:
        row_id = row.get("id")
        state = row.get("state")
        questions = row.get("questions")
        expected = row.get("expected")

        assert isinstance(row_id, str)
        assert row_id.strip() != ""
        assert row_id not in seen_ids
        seen_ids.add(row_id)

        assert isinstance(state, str)
        assert state.strip() != ""
        assert isinstance(questions, dict)
        assert len(questions) >= 1
        assert isinstance(expected, dict)
        assert len(expected) >= 1

        row_packs: set[str] = set()
        for qid, exp_val in expected.items():
            assert qid in questions
            assert qid in qid_to_spec
            row_spec = questions[qid]
            canon_spec = qid_to_spec[qid]
            qtype = str(row_spec.get("type"))
            assert qtype == str(canon_spec.get("type"))
            seen_types.add(qtype)
            _assert_expected_domain(qtype, exp_val, canon_spec.get("criteria"))
            row_packs.add(qid_to_pack[qid])

        for pack_id in row_packs:
            pack_counts[pack_id] += 1

    assert ORIGINAL_IDS.issubset(seen_ids)
    assert {"choice", "noul", "score"}.issubset(seen_types)
    for pack_id, count in pack_counts.items():
        assert count >= 2, f"Pack {pack_id} has fewer than 2 canary rows: {count}"


def test_vegaml_status_reports_expanded_canary() -> None:
    res = runner.invoke(ops_app, ["vegaml-status", "--json"])
    assert res.exit_code == 0, res.output
    payload = json.loads(res.stdout)
    assert payload["canary_valid_lines"] >= 24
    assert payload["canary_invalid_lines"] == 0
