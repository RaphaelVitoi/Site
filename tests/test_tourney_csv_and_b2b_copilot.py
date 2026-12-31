"""Testes do Copiloto B2B (CSV Zero-PII, presets calibrados MTT, H9) e Semente Socratica Z3."""

from __future__ import annotations

from dataclasses import asdict
import json
from pathlib import Path
import sqlite3

import numpy as np
import pytest

from control_plane.z3_gate import Z3_AVAILABLE
from engine.bankroll_drift import (
    MTT_CALIBRATED_BASELINE_CONFIG,
    MTT_CALIBRATED_KNOWN_ROI_CONFIG,
    assert_commercial_timesfm_model,
    get_calibrated_mtt_drift_config,
)
from engine.pmev_late_registration import LateRegistrationScenario, evaluate_late_registration
from engine.pmev_spec import TournamentState
from engine.socratic_verifier import SocraticSpotFacts, evaluate_socratic_spot
from engine.timesfm_engine import TimesFMGovernanceError
from engine.tourney_csv_ingestor import analyze_b2b_tournament_csv, ingest_tournament_csv


def _build_valid_csv(n_healthy: int = 240, n_drift: int = 260) -> str:
    rng = np.random.default_rng(20261213)
    lines = ["Date,Screen Name,Buy-In,Fee,Winnings,Bounty,Entrants,Entries,Currency"]
    for i in range(n_healthy):
        prize = float(round(22 * (1.8 + rng.random() * 5.0), 2)) if rng.random() > 0.82 else 0.0
        lines.append(f"2026-10-0{(i % 9) + 1},CanaryHeroAlpha,$10+$1,1,{prize},0,300,1,USD")
    for i in range(n_drift):
        healthy_phase = i < 120
        prize = float(round(22 * (2.5 + rng.random() * 4.0), 2)) if (healthy_phase and rng.random() > 0.80) else 0.0
        lines.append(f"2026-11-0{(i % 9) + 1},CanaryHorseBeta,22,2,{prize},0,240,2,USD")
    return "\ufeff" + "\n".join(lines)


def _valid_socratic_facts() -> SocraticSpotFacts:
    return SocraticSpotFacts(
        hand_index=12,
        regime_seal="EXACT_ICM_STATE",
        hero_position="SB",
        hero_stack_bb=14.0,
        hero_action="CALL",
        optimal_action="FOLD",
        primary_axis="risk_advantage",
        icm_equities=(420.5, 319.5, 260.0),
        total_prize_pool=1000.0,
        hero_ev_taken=317.1,
        optimal_ev=319.5,
        ev_loss_t_dollars=2.4,
        bubble_factor=2.15,
        hero_rp_pct=24.2,
        villain_rp_pct=11.0,
        risk_advantage_pp=-13.2,
    )


def test_calibrated_mtt_presets_and_anti_timesfm_30_lock() -> None:
    known_cfg = get_calibrated_mtt_drift_config(known_expected_roi=True)
    base_cfg = get_calibrated_mtt_drift_config(known_expected_roi=False)

    assert known_cfg == MTT_CALIBRATED_KNOWN_ROI_CONFIG
    assert base_cfg == MTT_CALIBRATED_BASELINE_CONFIG
    assert known_cfg.cusum_threshold_h == pytest.approx(174.89)
    assert base_cfg.cusum_threshold_h == pytest.approx(106.08)
    assert known_cfg.cusum_slack_k == pytest.approx(0.05)
    assert known_cfg.winsorize_cap_bi == pytest.approx(20.0)
    assert known_cfg.cusum_threshold_h != pytest.approx(25.0)
    assert base_cfg.cusum_threshold_h != pytest.approx(25.0)

    with pytest.raises(TimesFMGovernanceError, match=r"TimesFM 3\.0|non-commercial|comercial|pesquisa"):
        assert_commercial_timesfm_model("timesfm-3.0-330m")

    csv_payload = _build_valid_csv(10, 10)
    with pytest.raises(TimesFMGovernanceError, match=r"TimesFM 3\.0|non-commercial|comercial|pesquisa"):
        analyze_b2b_tournament_csv(csv_payload, preferred_timesfm_model="timesfm-3.0-330m")


def test_csv_ingestor_zero_pii_compound_buyin_and_power() -> None:
    raw = _build_valid_csv(240, 260)
    ingest = ingest_tournament_csv(raw)
    assert ingest.zero_pii_verified is True
    assert ingest.rows_read == 500
    assert ingest.rows_valid == 500
    assert ingest.malformed_rows == 0
    assert ingest.mixed_currency_detected is False
    assert ingest.currencies_found == ("USD",)
    assert ingest.player_labels == ("Player_1", "Player_2")
    assert ingest.pii_tokens_redacted == 2
    assert ingest.rows[0].record.buy_in == pytest.approx(11.0)
    assert ingest.rows[0].record.rake == pytest.approx(1.0)
    assert ingest.rows[240].record.buy_in == pytest.approx(44.0)  # entries=2 * 22

    report = analyze_b2b_tournament_csv(raw, bankroll_bi=100.0)
    serialized = json.dumps(asdict(report))
    assert "CanaryHeroAlpha" not in serialized
    assert "CanaryHorseBeta" not in serialized
    assert report.cusum_threshold_h == pytest.approx(106.08)
    assert report.timesfm_30_blocked is True
    assert report.forecast_backend == "stationary_bootstrap"
    assert report.nominal_coverage_pct == 80
    assert report.aggregate_power.mde_80_pct_roi > 0
    assert 0.0 <= report.aggregate_power.power_drop_5pp <= 1.0
    assert len(report.aggregate_bands) == 3
    assert all(b.q10_bi <= b.q50_bi <= b.q90_bi for b in report.aggregate_bands)

    report_known = analyze_b2b_tournament_csv(raw, expected_roi=0.05)
    assert report_known.cusum_threshold_h == pytest.approx(174.89)


def test_csv_ingestor_mixed_currency_and_malformed_fail_closed() -> None:
    mixed = "\n".join(
        [
            "date,player,buy_in,rake,prize,currency",
            "2026-10-01,SecretNameOne,10,1,0,USD",
            "2026-10-02,SecretNameTwo,20,2,50,EUR",
            "2026-10-03,BadRowPii,NOT_A_NUMBER,1,0,USD",
            "2026-10-04,SecretNameThree,-5,0,0,USD",
        ]
    )
    ingest = ingest_tournament_csv(mixed)
    assert ingest.rows_read == 4
    assert ingest.rows_valid == 2
    assert ingest.malformed_rows == 2
    assert ingest.mixed_currency_detected is True
    assert ingest.currencies_found == ("EUR", "USD")
    assert "BadRowPii" not in json.dumps(ingest.malformed_reasons)

    report = analyze_b2b_tournament_csv(mixed)
    assert report.mixed_currency_blocked is True
    assert report.aggregate_traffic_light == "INSUFFICIENT_SAMPLE"
    assert report.players == ()
    serialized = json.dumps(asdict(report))
    assert "SecretNameOne" not in serialized
    assert "SecretNameTwo" not in serialized


def test_h9_late_registration_exact_conservation() -> None:
    state = TournamentState(
        stacks=(5000.0, 3000.0, 2000.0),
        payouts=(500.0, 300.0, 200.0),
    )
    scale = (1000.0 + 100.0) / 1000.0
    scenario = LateRegistrationScenario(
        before=state,
        entrant_stack=1500.0,
        net_contribution=100.0,
        payouts_after=tuple(p * scale for p in state.payouts),
    )
    result = evaluate_late_registration(scenario)
    assert result.conserved is True
    assert abs(result.conservation_residual) <= 1e-9


def test_socratic_verifier_z3_sat_and_unsat_baits(tmp_path: Path) -> None:
    assert Z3_AVAILABLE is True

    valid = evaluate_socratic_spot(_valid_socratic_facts(), student_action="FOLD", student_rationale="ICM")
    assert valid.z3_status == "SAT"
    assert valid.z3_engine == "z3"
    assert valid.abstained is False
    assert valid.student_matched_optimal is True
    assert valid.mediation_mode == "VERIFIED_SOCRATIC"
    assert valid.unsat_core == ()

    # Isca 1: ev_loss negativo
    neg_loss = SocraticSpotFacts(**{**asdict(_valid_socratic_facts()), "ev_loss_t_dollars": -3.5})
    res_neg = evaluate_socratic_spot(
        neg_loss,
        student_action="FOLD",
        candidate_mediation="Texto livre inventado pelo LLM",
        candidate_confidence=0.99,
    )
    assert res_neg.z3_status == "UNSAT"
    assert "inv_ev_loss_non_negative" in res_neg.unsat_core
    assert res_neg.abstained is True
    assert res_neg.free_text_blocked is True
    assert res_neg.mediation_mode == "DETERMINISTIC_FALLBACK"
    assert "Texto livre inventado" not in res_neg.headline

    # Isca 2: conservacao ICM violada em $50
    bad_icm = SocraticSpotFacts(**{**asdict(_valid_socratic_facts()), "icm_equities": (450.5, 339.5, 260.0)})
    res_icm = evaluate_socratic_spot(bad_icm, student_action="CALL")
    assert res_icm.z3_status == "UNSAT"
    assert "inv_icm_conservation" in res_icm.unsat_core
    assert res_icm.abstained is True
    assert res_icm.mediation_mode == "DETERMINISTIC_FALLBACK"

    # Isca 3: Risk Advantage contraditorio
    bad_rp = SocraticSpotFacts(**{**asdict(_valid_socratic_facts()), "risk_advantage_pp": 15.0})
    res_rp = evaluate_socratic_spot(bad_rp, student_action="CALL")
    assert res_rp.z3_status == "UNSAT"
    assert "inv_risk_premium_coherence" in res_rp.unsat_core
    assert res_rp.abstained is True

    # Isca 4: texto livre de baixa confianca sobre spot SAT e bloqueado (fail-closed)
    low_conf = evaluate_socratic_spot(
        _valid_socratic_facts(),
        student_action="CALL",
        candidate_mediation="Sugestao sem confianca suficiente",
        candidate_confidence=0.40,
    )
    assert low_conf.z3_status == "SAT"
    assert low_conf.abstained is True
    assert low_conf.free_text_blocked is True
    assert low_conf.mediation_mode == "DETERMINISTIC_FALLBACK"

    # Confirma isolamento stateless: nenhum arquivo SQLite criado no diretorio temporario
    assert list(tmp_path.glob("*.db")) == []
    with pytest.raises(sqlite3.OperationalError):
        sqlite3.connect(f"file:{tmp_path / 'control_plane.db'}?mode=ro", uri=True)
