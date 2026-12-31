"""Testes unitarios hermeticos da Onda 1 de Acoplamento (vegaml/laya/hrc-evidence na CLI Nexus)."""

from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import MagicMock

import pytest
from typer.testing import CliRunner

import engine.solver_importers as solver_importers
from engine.solver_importers import construir_par_de_evidencia
import scripts.cli.nexus as _nx

runner = CliRunner()

# Boot order: nexus precisa inicializar antes de commands.__init__ (evita ciclo pre-existente).
from scripts.cli.commands.ops import ops_app  # noqa: E402

_EXPORT_CHIPEV = """HoldemResources Calculator Pro Export v2.4.1
Game: No Limit Hold'em MTT Final Table (8 Players)
Blinds: 25k/50k Ante: 5k
CI: 0.31%
"""

_EXPORT_ICMEV = """HoldemResources Calculator Pro Export v2.4.1
Game: No Limit Hold'em MTT Final Table (8 Players)
Blinds: 25k/50k Ante: 5k
CI: 0.44%
"""


def test_vegaml_status_json_reads_real_artifacts() -> None:
    res = runner.invoke(ops_app, ["vegaml-status", "--json"])
    assert res.exit_code == 0, res.output
    payload = json.loads(res.stdout)
    assert payload["total_questions"] == 33
    assert payload["band_questions_count"] == 33
    assert payload["review_bands_file_count"] == 33
    assert payload["certified_count"] == len(payload["certified_qids"]) == 4
    assert str(payload["checksum"]).startswith("3996fb8e5cac")
    assert payload["canary_valid_lines"] >= 1


def test_vegaml_status_fails_closed_on_missing_artifact(tmp_path: Path) -> None:
    missing = tmp_path / "nao_existe.json"
    res = runner.invoke(ops_app, ["vegaml-status", "--calibration", str(missing)])
    assert res.exit_code == 1


def test_vegaml_calibrate_passthrough_and_mutual_exclusion(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[list[str]] = []

    def fake_run(cmd: list[str], **_kwargs: object) -> MagicMock:
        calls.append(cmd)
        return MagicMock(returncode=0)

    monkeypatch.setattr(_nx.subprocess, "run", fake_run)

    # Exclusao mutua entre --target-precision e --review-rate bloqueia antes do subprocesso
    bad = runner.invoke(ops_app, ["vegaml-calibrate", "--target-precision", "0.95", "--review-rate", "0.2"])
    assert bad.exit_code == 1
    assert calls == []

    ok = runner.invoke(
        ops_app,
        [
            "vegaml-calibrate",
            "--data",
            "data/laya_teacher_canary.jsonl",
            "--include-gold",
            "--target-precision",
            "0.95",
            "--min-examples",
            "12",
            "--alpha",
            "0.1",
        ],
    )
    assert ok.exit_code == 0
    assert len(calls) == 1
    cmd = calls[0]
    assert cmd[1].endswith("scripts\\vegaml_calibrate.py") or cmd[1].endswith("scripts/vegaml_calibrate.py")
    assert "--include-gold" in cmd
    assert "--target-precision" in cmd
    assert "0.95" in cmd
    assert "--min-examples" in cmd
    assert "12" in cmd
    assert "--alpha" in cmd
    assert "0.1" in cmd


def test_vegaml_finetune_never_passes_install_by_default(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[list[str]] = []

    def fake_run(cmd: list[str], **_kwargs: object) -> MagicMock:
        calls.append(cmd)
        return MagicMock(returncode=0)

    monkeypatch.setattr(_nx.subprocess, "run", fake_run)

    bad_stage = runner.invoke(ops_app, ["vegaml-finetune", "deploy", "--data", "d.jsonl", "--qid", "route_tier"])
    assert bad_stage.exit_code == 1
    assert calls == []

    default_res = runner.invoke(ops_app, ["vegaml-finetune", "eval", "--data", "d.jsonl", "--qid", "route_tier"])
    assert default_res.exit_code == 0
    assert "--install" not in calls[0]

    install_res = runner.invoke(
        ops_app, ["vegaml-finetune", "eval", "--data", "d.jsonl", "--qid", "route_tier", "--install"]
    )
    assert install_res.exit_code == 0
    assert "--install" in calls[1]

    reg_res = runner.invoke(
        ops_app,
        [
            "vegaml-finetune",
            "train",
            "--data",
            "d.jsonl",
            "--qid",
            "domain_bucket",
            "--weight-decay",
            "0.05",
            "--label-smoothing",
            "0.1",
            "--patience",
            "2",
            "--seed",
            "7",
        ],
    )
    assert reg_res.exit_code == 0
    reg_cmd = calls[2]
    assert "--weight-decay" in reg_cmd
    assert "0.05" in reg_cmd
    assert "--label-smoothing" in reg_cmd
    assert "0.1" in reg_cmd
    assert "--patience" in reg_cmd
    assert "2" in reg_cmd
    assert "--seed" in reg_cmd
    assert "7" in reg_cmd


def test_laya_canary_passthrough_and_exit_code(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[list[str]] = []
    codes = iter([0, 1])

    def fake_run(cmd: list[str], **_kwargs: object) -> MagicMock:
        calls.append(cmd)
        return MagicMock(returncode=next(codes))

    monkeypatch.setattr(_nx.subprocess, "run", fake_run)

    res0 = runner.invoke(
        ops_app,
        [
            "laya-canary",
            "--base-url",
            "http://127.0.0.1:8000/v1",
            "--model",
            "gemma4:12b",
            "--data",
            "data/laya_teacher_canary.jsonl",
            "--min-agreement",
            "0.85",
            "--emit-seed",
        ],
    )
    assert res0.exit_code == 0
    assert "--min-agreement" in calls[0]
    assert "0.85" in calls[0]
    assert "--emit-seed" in calls[0]

    res1 = runner.invoke(ops_app, ["laya-canary", "--model", "gemma4:12b"])
    assert res1.exit_code == 1


def test_solver_importers_reexport_and_hrc_evidence_cli(tmp_path: Path) -> None:
    assert "construir_par_de_evidencia" in solver_importers.__all__
    assert callable(construir_par_de_evidencia)

    chip_path = tmp_path / "chip.txt"
    icm_path = tmp_path / "icm.txt"
    ctx_path = tmp_path / "ctx.json"
    src_path = tmp_path / "src.json"
    out_path = tmp_path / "pair.json"

    chip_path.write_text(_EXPORT_CHIPEV, encoding="utf-8")
    icm_path.write_text(_EXPORT_ICMEV, encoding="utf-8")
    ctx_path.write_text(
        json.dumps(
            {
                "street": "flop",
                "board": "Kd Jc Ts",
                "potBb": 5.63,
                "players": [
                    {"id": "BB", "position": "OOP", "stackBb": 53.0},
                    {"id": "BTN", "position": "IP", "stackBb": 38.0},
                ],
            }
        ),
        encoding="utf-8",
    )
    src_path.write_text(
        json.dumps(
            {
                "documentSha256": "b3fc15ba0b22ae2e15e38b5ea1aa59e1356b168d866bba2a1516958a5c23f930",
                "figureIndex": 12,
                "nodeLabel": "BB vs BTN cbet flop",
            }
        ),
        encoding="utf-8",
    )

    res_stdout = runner.invoke(
        ops_app,
        [
            "hrc-evidence",
            "--chip-ev",
            str(chip_path),
            "--icm-ev",
            str(icm_path),
            "--context",
            str(ctx_path),
            "--source",
            str(src_path),
        ],
    )
    assert res_stdout.exit_code == 0, res_stdout.output
    pair = json.loads(res_stdout.stdout)
    assert pair["chipEv"]["provenance"]["build"] == {"kind": "read", "value": "v2.4.1"}
    assert pair["icmEv"]["provenance"]["eNash"] == {"kind": "read", "value": 0.44}

    res_file = runner.invoke(
        ops_app,
        [
            "hrc-evidence",
            "--chip-ev",
            str(chip_path),
            "--icm-ev",
            str(icm_path),
            "--context",
            str(ctx_path),
            "--source",
            str(src_path),
            "--output",
            str(out_path),
            "--check",
        ],
    )
    assert res_file.exit_code == 0
    assert out_path.is_file()
    written = json.loads(out_path.read_text(encoding="utf-8"))
    assert written["chipEv"]["regime"] == "chipEV"
    assert written["icmEv"]["regime"] == "icmEV"

    bad_path = tmp_path / "not_hrc.txt"
    bad_path.write_text("texto aleatorio sem cabecalho de solver", encoding="utf-8")
    res_bad = runner.invoke(
        ops_app,
        [
            "hrc-evidence",
            "--chip-ev",
            str(bad_path),
            "--icm-ev",
            str(icm_path),
            "--context",
            str(ctx_path),
            "--source",
            str(src_path),
        ],
    )
    assert res_bad.exit_code == 1
