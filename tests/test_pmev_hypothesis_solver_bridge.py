"""Testes hermiticos da ponte Solvers PMev <-> Hipoteses H1-H12."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from engine.pmev_empirical_feeder import FeederConfig, extract_empirical_panels
from engine.pmev_hypothesis_solver_bridge import evaluate_all_hypotheses
from tests.test_pmev_empirical_feeder import _write_synthetic_hm2_parquets


@pytest.mark.unit
def test_evaluate_all_hypotheses_integra_solvers_e_respeita_sem_evidencia(tmp_path: Path) -> None:
    pq_dir = tmp_path / "parquet"
    _write_synthetic_hm2_parquets(pq_dir)

    bench_path = tmp_path / "bench.json"
    bench_payload = {
        "schema": "pmev-benchmark-icm-chipev/v1",
        "digest_amostra": "deadbeef",
        "estados_total": 2,
        "estruturas": [
            {
                "id": "ps-stt-9p",
                "rotulo": "STT 9p",
                "field": 9,
                "vencedor_leva_tudo": False,
                "estados": 1,
                "torneios": 1,
                "metricas": {"brier_lugar": {"diferenca": -0.04}, "logloss_lugar": {"diferenca": -0.09}},
                "amostras": [
                    {
                        "stacks": [3000, 2500, 1500],
                        "icm_ev": [35.0, 30.0, 20.0],
                    }
                ],
            },
            {
                "id": "ps-spin-3p",
                "rotulo": "Spin 3p",
                "field": 3,
                "vencedor_leva_tudo": True,
                "estados": 1,
                "torneios": 1,
                "metricas": {"brier_lugar": {"diferenca": 0.0}, "logloss_lugar": {"diferenca": 0.0}},
                "amostras": [],
            },
        ],
    }
    bench_path.write_text(json.dumps(bench_payload), encoding="utf-8")

    panels = extract_empirical_panels(FeederConfig(parquet_dir=pq_dir, benchmark_v1_path=bench_path))
    bundle = evaluate_all_hypotheses(panels)

    assert bundle["schema"] == "pmev-evidence-bundle/v1"
    assert len(bundle["hypotheses"]) == 12
    by_id = {h["id"]: h for h in bundle["hypotheses"]}

    # H2 e H11 sao evidencia_computacional (painel sintetico + confronto OOS), nunca evidencia_reproduzivel
    assert by_id["H2"]["estado_evidencia"] == "evidencia_computacional"
    assert by_id["H2"]["data_regime"] == "synthetic_structural_icm_panel_with_null_control"
    assert by_id["H2"]["null_control_rejected"] is True
    assert by_id["H11"]["estado_evidencia"] == "evidencia_computacional"
    assert by_id["H11"]["wta_negative_control"]["control_passed"] is True

    # H9 combina prova formal Z3 + LateRegistration
    assert by_id["H9"]["estado_evidencia"] == "evidencia_reproduzivel"
    assert by_id["H9"]["z3_non_conservation_unsat_proven"] is True
    assert by_id["H9"]["chip_sum_conserved"] is True

    # H1 executa FGS 1-3 decisional, controle negativo WTA e MFG 1D por velocidade
    assert "pmev_fgs" in by_id["H1"]["solvers"]
    assert "fgs_decisional_benchmark" in by_id["H1"]
    fgs_bench = by_id["H1"]["fgs_decisional_benchmark"]
    assert fgs_bench["wta_negative_control"]["wta_control_passed"] is True
    assert set(fgs_bench["by_model"]) == {"chip_ev", "icm_ev", "fgs_1", "fgs_2", "fgs_3", "pmev_mfg"}
    assert by_id["H1"]["negative_control_spin_wta"]["control_passed"] is True
    assert all(bundle["mfg_1d_by_speed_bucket"][sb]["converged"] for sb in ("vanilla_regular", "turbo", "hyper_turbo"))

    # H6 verifica paridade PDHG vs HiGHS LP + EFE bayesiano
    assert by_id["H6"]["pdhg_vs_highs_parity"]["abs_diff"] < 1e-4
    assert by_id["H6"]["bayesian_epistemic_efe"]["epistemic_gain_bits"] >= 0.0


@pytest.mark.unit
def test_registro_hipoteses_espelha_estado_e_regime_do_bundle() -> None:
    """O registro H1-H12 e o bundle exibido no frontend nao podem divergir em estado/regime."""
    root = Path(__file__).resolve().parent.parent
    registro = json.loads((root / "data" / "pmev_hypotheses.json").read_text(encoding="utf-8"))["hipoteses"]
    bundle = json.loads((root / "data" / "pmev_evidence_bundle.v1.json").read_text(encoding="utf-8"))["hypotheses"]
    by_reg = {h["id"]: h for h in registro}
    by_bun = {h["id"]: h for h in bundle}
    assert set(by_reg) == set(by_bun)
    assert len(by_reg) == 12
    for hid in by_reg:
        assert by_reg[hid]["estado_evidencia"] == by_bun[hid]["estado_evidencia"], hid
    # H2/H11: regime computacional executado + ressalva explicita da evidencia externa pendente.
    assert "sintético" in by_reg["H2"]["onde_testar"]
    assert "pendentes" in by_reg["H2"]["onde_testar"]
    assert "computacional OOS" in by_reg["H11"]["onde_testar"]
    assert "pendente" in by_reg["H11"]["onde_testar"]
    assert by_bun["H2"]["verdict"] == "corroborada"
    assert by_bun["H11"]["verdict"] == "corroborada"
    assert "Kim (2025)" in by_reg["H2"]["nota"]
    assert "ausentes" in by_reg["H2"]["nota"]
    assert "Sem estudo com humanos externos" in by_reg["H11"]["nota"]
