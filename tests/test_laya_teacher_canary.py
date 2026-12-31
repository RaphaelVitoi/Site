"""Hermetic unit tests for scripts/laya_teacher_canary.py (Onda 4C)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from unittest.mock import MagicMock, patch

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import laya_teacher_canary as canary  # noqa: E402


def test_schema_desc_includes_type_and_score_valid_indices() -> None:
    questions = {
        "route_tier": {
            "type": "choice",
            "instructions": "pick tier",
            "criteria": {"fast_worker": "daily", "apex_carbon": "arch"},
        },
        "urgent": {
            "type": "noul",
            "instructions": "is urgent?",
            "criteria": {"true": "yes", "false": "no"},
        },
        "severity": {
            "type": "score",
            "instructions": "rate severity",
            "criteria": ["0: none", "1: low", "2: high"],
        },
    }
    desc = canary._schema_desc(questions)
    assert desc["route_tier"]["type"] == "choice"
    assert desc["urgent"]["type"] == "noul"
    assert desc["severity"]["type"] == "score"
    assert desc["severity"]["valid_indices"] == [0, 1, 2]
    assert "valid_indices" not in desc["route_tier"]


def test_noul_coercion_is_fail_closed() -> None:
    assert canary._expected_match("noul", True, True) is True
    assert canary._expected_match("noul", False, False) is True
    assert canary._expected_match("noul", True, "true") is True
    assert canary._expected_match("noul", False, "false") is True
    assert canary._expected_match("noul", True, "false") is False
    assert canary._expected_match("noul", False, "0") is True
    assert canary._expected_match("noul", True, "1") is True
    assert canary._expected_match("noul", False, "n\u00e3o") is True
    # Zero phantom hit when key is omitted (None) against expected=False
    assert canary._expected_match("noul", False, None) is False
    assert canary._expected_match("noul", True, None) is False
    assert canary._expected_match("noul", False, "maybe") is False
    assert canary._expected_match("noul", True, "maybe") is False


def test_score_coercion_rejects_bool_and_handles_prefixes_and_labels() -> None:
    spec = {
        "type": "score",
        "criteria": ["no risk", "low hygiene issue", "high severity"],
    }
    assert canary._expected_match("score", 0, 0, spec=spec) is True
    assert canary._expected_match("score", 2, 2, spec=spec) is True
    assert canary._expected_match("score", 0, "0: no risk", spec=spec) is True
    assert canary._expected_match("score", 2, "2 - alto", spec=spec) is True
    assert canary._expected_match("score", 1, "low hygiene issue", spec=spec) is True
    assert canary._expected_match("score", 1, True, spec=spec) is False
    assert canary._expected_match("score", 0, False, spec=spec) is False
    assert canary._expected_match("score", 0, None, spec=spec) is False
    assert canary._expected_match("score", 2, "not-a-score", spec=spec) is False


def test_choice_coercion_handles_whitespace_case_and_prefix() -> None:
    spec = {
        "type": "choice",
        "criteria": {"fast_worker": "Edicao cotidiana", "block": "Recusar"},
    }
    assert canary._expected_match("choice", "fast_worker", "fast_worker", spec=spec) is True
    assert canary._expected_match("choice", "fast_worker", "  fast_worker  ", spec=spec) is True
    assert canary._expected_match("choice", "fast_worker", "FAST_WORKER", spec=spec) is True
    assert canary._expected_match("choice", "fast_worker", "fast_worker: Edicao cotidiana", spec=spec) is True
    assert canary._expected_match("choice", "fast_worker", None, spec=spec) is False
    assert canary._expected_match("choice", "fast_worker", True, spec=spec) is False


def test_unwrap_dict_wrapped_answers() -> None:
    assert canary._expected_match("choice", "block", {"choice": "block", "score": 3}) is True
    assert canary._expected_match("score", 3, {"score": 3}) is True
    assert canary._expected_match("noul", False, {"noul": "false"}) is True
    assert canary._expected_match("noul", True, {"value": True}) is True
    assert canary._expected_match("choice", "ok", {"only_key": "ok"}) is True
    assert canary._expected_match("choice", "block", {"foo": "bar", "baz": "qux"}) is False


def test_call_teacher_strips_markdown_json_fences() -> None:
    mock_body = {
        "choices": [
            {
                "message": {
                    "content": '```json\n{"gate_verdict": "block", "urgent": false}\n```',
                }
            }
        ]
    }
    mock_resp = MagicMock()
    mock_resp.read.return_value = json.dumps(mock_body).encode("utf-8")
    mock_resp.__enter__.return_value = mock_resp

    with patch("urllib.request.urlopen", return_value=mock_resp):
        out = canary.call_teacher(
            base_url="http://127.0.0.1:11434/v1",
            model="qwen2.5-coder:7b",
            state="test state",
            questions={"gate_verdict": {"type": "choice", "instructions": "v", "criteria": {"block": "b"}}},
            timeout=5.0,
        )
    assert out["answers"] == {"gate_verdict": "block", "urgent": False}
    assert out["latency_ms"] >= 0.0


def test_run_canary_counts_timeout_errors_in_denominator(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    data_file = tmp_path / "mini_canary.jsonl"
    rows = [
        {
            "id": "row-ok",
            "state": "ok",
            "questions": {"urgent": {"type": "noul", "instructions": "u", "criteria": {"true": "t", "false": "f"}}},
            "expected": {"urgent": True},
        },
        {
            "id": "row-timeout",
            "state": "slow",
            "questions": {"urgent": {"type": "noul", "instructions": "u", "criteria": {"true": "t", "false": "f"}}},
            "expected": {"urgent": False},
        },
    ]
    data_file.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")

    def fake_call_teacher(_url: str, _model: str, state: str, _q: dict, _timeout: float) -> dict:
        if state == "slow":
            raise TimeoutError("timed out")
        return {"answers": {"urgent": True}, "latency_ms": 12.0}

    monkeypatch.setattr(canary, "call_teacher", fake_call_teacher)

    args = argparse.Namespace(
        base_url="http://127.0.0.1:11434/v1",
        model="fake",
        data=str(data_file),
        timeout=1.0,
        min_agreement=0.80,
    )
    rc = canary.run_canary(args)
    stdout = capsys.readouterr().out
    assert rc == 1
    assert "1/2 concordancias (50.0%)" in stdout
    assert "erros=1" in stdout
    assert "row-timeout:urgent" in stdout


def test_call_teacher_system_prompt_has_anti_echo_and_scalar_example() -> None:
    captured: dict[str, object] = {}

    def fake_urlopen(req: object, timeout: float = 0.0) -> MagicMock:
        raw_data = getattr(req, "data", b"")
        captured["payload"] = json.loads(raw_data.decode("utf-8"))
        captured["timeout"] = timeout
        mock_body = {"choices": [{"message": {"content": '{"elimination_risk": true}'}}]}
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps(mock_body).encode("utf-8")
        mock_resp.__enter__.return_value = mock_resp
        return mock_resp

    with patch("urllib.request.urlopen", side_effect=fake_urlopen):
        canary.call_teacher(
            base_url="http://127.0.0.1:11434/v1",
            model="qwen2.5-coder:7b",
            state="spot",
            questions={"elimination_risk": {"type": "noul", "instructions": "r", "criteria": {"true": "t"}}},
            timeout=10.0,
        )

    payload = captured["payload"]
    assert isinstance(payload, dict)
    sys_content = payload["messages"][0]["content"]
    assert isinstance(sys_content, str)
    for forbidden in ("type", "instructions", "options", "valid_indices"):
        assert forbidden in sys_content
    assert "NUNCA" in sys_content

    marker = "Exemplo de saida valida: "
    assert marker in sys_content
    example_str = sys_content.split(marker, 1)[1].rstrip(".")
    example = json.loads(example_str)
    assert isinstance(example, dict)
    assert len(example) >= 3
    for val in example.values():
        assert isinstance(val, (bool, str, int))


@pytest.mark.parametrize(
    "raw",
    [
        '```json\n{"a": 1}\n```\n',
        '```json\n{"a": 1}\n```\n\n',
        '```json\r\n{"a": 1}\r\n```\r\n',
        '```JSON\n{"a": 1}\n```\n  ',
        '```json\n{"note": "`backtick`"}\n```',
        '```\n{"a": 1}\n```',
    ],
)
def test_strip_markdown_fences_handles_crlf_extra_newlines_and_inner_backticks(raw: str) -> None:
    parsed = json.loads(canary._strip_markdown_fences(raw))
    assert isinstance(parsed, dict)
