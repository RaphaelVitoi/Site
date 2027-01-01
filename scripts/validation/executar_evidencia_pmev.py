"""Executor reproduzivel da integracao Solvers PMev <-> Hipoteses H1-H12 sobre 100% do HM2.

Uso (da raiz do Site):
    .venv/Scripts/python.exe scripts/validation/executar_evidencia_pmev.py

Produz ``data/pmev_evidence_bundle.v1.json`` e sincroniza ``data/pmev_hypotheses.json`` +
``docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md`` para todas as 12 hipoteses
(incluindo ``H2`` via painel estrutural com controle nulo e ``H11`` via confronto computacional OOS).
"""

from __future__ import annotations

import argparse
from datetime import UTC, datetime
import json
from pathlib import Path
import re
import sys
import time
from typing import Any

RAIZ = Path(__file__).resolve().parents[2]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

# pylint: disable=wrong-import-position
from engine.pmev_empirical_feeder import FeederConfig, extract_empirical_panels  # noqa: E402
from engine.pmev_hypotheses import (  # noqa: E402
    DOC_PATH,
    REGISTRY_PATH,
    TABLE_BEGIN,
    TABLE_END,
    load_registry,
    render_markdown_table,
)
from engine.pmev_hypothesis_solver_bridge import evaluate_all_hypotheses  # noqa: E402

# pylint: enable=wrong-import-position

DEFAULT_BUNDLE_OUT = RAIZ / "data" / "pmev_evidence_bundle.v1.json"

_BRIDGE_IMPLS: dict[str, list[str]] = {
    "H1": [
        "engine/pmev_pipeline.py",
        "engine/pmev_empirical_feeder.py",
        "engine/pmev_hypothesis_solver_bridge.py",
        "engine/pmev_mfg_1d.py",
        "engine/pmev_fgs.py",
    ],
    "H2": [
        "engine/pmev_kim_mediation.py",
        "engine/icm_matrix.py",
        "engine/pmev_hypothesis_solver_bridge.py",
    ],
    "H3": ["engine/pmev_spec.py", "engine/pmev_empirical_feeder.py", "engine/pmev_mfg_1d.py"],
    "H4": [
        "engine/pmev_falsification.py",
        "engine/pmev_empirical_feeder.py",
        "engine/pmev_hypothesis_solver_bridge.py",
    ],
    "H5": ["engine/pmev_empirical_feeder.py", "engine/pmev_mfg_1d.py", "engine/pmev_egraph.py"],
    "H6": [
        "engine/pmev_kkt_implicit.py",
        "engine/matrix_free_equilibrium.py",
        "engine/solver_portfolio.py",
        "engine/bayesian_range.py",
    ],
    "H7": ["engine/pmev_falsification.py", "engine/pmev_mfg_1d.py", "engine/pmev_egraph.py"],
    "H8": [
        "engine/pmev_h8_drift.py",
        "engine/pmev_postflop_matrix.py",
        "engine/pmev_empirical_feeder.py",
        "scripts/validation/testar_h8_downward_drift.py",
        "frontend/src/tests/simulator/contrasteIcmevChipev.test.ts",
    ],
    "H9": [
        "engine/pmev_falsification.py",
        "engine/pmev_late_registration.py",
        "engine/pmev_hypothesis_solver_bridge.py",
    ],
    "H10": ["engine/pmev_empirical_feeder.py", "engine/pmev_hypothesis_solver_bridge.py"],
    "H11": [
        "engine/pmev_pot_odds_insolvency.py",
        "engine/pmev_fgs.py",
        "engine/icm_matrix.py",
        "engine/pmev_hypothesis_solver_bridge.py",
    ],
    "H12": ["engine/pmev_falsification.py", "engine/pmev_pipeline.py", "engine/pmev_hypothesis_solver_bridge.py"],
}


def _format_hypothesis_note(h_out: dict[str, Any], prev_note: str) -> str:
    hid = h_out["id"]
    verdict = h_out.get("verdict", "sem_dados_externos")
    if h_out["estado_evidencia"] not in {"evidencia_reproduzivel", "evidencia_computacional"}:
        return prev_note
    if hid == "H1":
        nc = h_out["negative_control_spin_wta"]
        cb = h_out["canonical_benchmark"]
        fgs_b = h_out.get("fgs_decisional_benchmark", {})
        bm = fgs_b.get("by_model", {})
        cells = h_out.get("hm2_cells_summary", {})
        n_tot = len(cells)
        n_corr = sum(1 for c in cells.values() if c.get("verdict") == "corroborada")
        n_fals = sum(1 for c in cells.values() if c.get("verdict") == "falsificada")
        n_inc = sum(1 for c in cells.values() if c.get("verdict") == "inconclusiva")
        fgs_summary = (
            f"FGS 1-3 + piSCO-lite ({fgs_b.get('n_decisions', 0)} decisoes 3-4p, ref FGS3): "
            f"regret T$ ChipEV={bm.get('chip_ev', {}).get('mean_regret_t_dollars')}, "
            f"ICM={bm.get('icm_ev', {}).get('mean_regret_t_dollars')}, "
            f"FGS1={bm.get('fgs_1', {}).get('mean_regret_t_dollars')}, "
            f"FGS2={bm.get('fgs_2', {}).get('mean_regret_t_dollars')}, "
            f"FGS3={bm.get('fgs_3', {}).get('mean_regret_t_dollars')}, "
            f"PMev-MFG={bm.get('pmev_mfg', {}).get('mean_regret_t_dollars')} "
            f"(Brier eq_share: ChipEV={bm.get('chip_ev', {}).get('brier_equity_share')}, "
            f"ICM={bm.get('icm_ev', {}).get('brier_equity_share')}, "
            f"PMev-MFG={bm.get('pmev_mfg', {}).get('brier_equity_share')})."
            if bm
            else "FGS decisional indisponivel."
        )
        return (
            f"Confronto OOS em dois niveis (`verdict={verdict}`): canonical non-WTA delta Brier={cb.get('non_wta_brier_diff_mean')}, "
            f"Spearman MFG-ICM={cb.get('mfg_icm_spearman_mean')}; HM2 MLE: {n_corr} corroborada, {n_fals} falsificada, "
            f"{n_inc} inconclusivas em {n_tot} celulas; {fgs_summary} "
            f"Controle negativo spin_wta passed={nc['control_passed']} "
            f"(canonical prize_ev_diff={nc['canonical_prize_ev_diff']}, brier_lugar_diff={nc['canonical_brier_diff']}, "
            f"fgs_wta_max_diff={nc.get('fgs_wta_max_equity_diff')}, hm2_spin_control_mode={nc.get('hm2_spin_control_mode')}). "
            "Veredito emerge mecanicamente dos dois niveis (Brier + EV decisional em T$) e do controle negativo spin_wta."
        )
    if hid == "H2":
        mp = h_out["mediated_panel"]
        np_ = h_out["null_control_panel"]
        return (
            f"Regressao OLS local com controle nulo (`verdict={verdict}`, data_regime={h_out['data_regime']}, "
            f"n={h_out['n_samples']}): beta_raw={mp['beta_stack_raw']} -> beta_ctrl={mp['beta_stack_controlled']} "
            f"(atenuacao={mp['attenuation_ratio']}, p_med={mp['p_value_mediation']}, R2 {mp['r2_raw']}->{mp['r2_controlled']}); "
            f"controle nulo WTA/ChipEV rejeitado={h_out['null_control_rejected']} "
            f"(atenuacao={np_['attenuation_ratio']}, p_med={np_['p_value_mediation']}). "
            "Microdados externos de Kim (2025) ausentes do repo."
        )
    if hid == "H3":
        spd = h_out["by_speed_bucket"]
        parts = [f"{k}:{v['verdict']}(n={v['n_tourneys']})" for k, v in sorted(spd.items())]
        return (
            f"Canal HM2+MFG 1D reproduzivel (`verdict={verdict}`) em speed_buckets [{', '.join(parts)}]. "
            "Sem HRC static-tree externo. A revisao sistematica de 2026-12-15 alega inversao em hyper_turbo "
            "nao reproduzida neste bundle — divergencia registrada na sintese convergente; veredicto prevalece "
            "para o estimando declarado."
        )
    if hid == "H4":
        return (
            f"Confronto HM2 river SPR<=1.5 reproduzivel (`verdict={verdict}`, {h_out['regimes_evaluated']} regimes) vs MDF_PMev & MDF_linear "
            "(ver pmev_evidence_bundle.v1.json)."
        )
    if hid == "H5":
        return (
            f"Curvas 10bb vs 40-100bb + E-Graph f4 ({h_out['egraph_f4_cost_before']}->{h_out['egraph_f4_cost_after']} custo AST) "
            f"reproduziveis (`verdict={verdict}`, {h_out['regimes_confirming']}/{h_out['regimes_evaluated']} regimes)."
        )
    if hid == "H6":
        par = h_out["pdhg_vs_highs_parity"]
        kkt = h_out["offline_kkt_oos"]
        return (
            f"Equilibrio PDHG vs HiGHS LP (|diff|={par['abs_diff']}) + KKT OOS AQRE vs Nash (`verdict={verdict}`, "
            f"KL_AQRE={kkt.get('mean_kl_aqre_oos')} vs KL_Nash={kkt.get('mean_kl_nash_oos')}) + EFE={h_out['bayesian_epistemic_efe']['epistemic_gain_bits']} bits."
        )
    if hid == "H7":
        return (
            f"Curvatura Omega(s) (20-25bb collapse vs >=40bb deep) confrontada com taxa empirica de shove por regime (`verdict={verdict}`, "
            f"{h_out['regimes_confirming']}/{h_out['regimes_evaluated']} regimes)."
        )
    if hid == "H8":
        return (
            f"Duplo canal: Aula 1.2 segue 0/7 pares externos reproduziveis (verdict_strict={h_out['aula12_transcribed_channel'].get('verdict_strict')}); "
            f"canal novo HM2 free-bet stage drift (`early` vs `late_ft`, bets>=50% pote) obteve `verdict={verdict}`."
        )
    if hid == "H9":
        return (
            f"Prova formal Z3 (`unsat={h_out['z3_non_conservation_unsat_proven']}`) + ICM conservacao fichas ({h_out['chip_sum_conserved']}) "
            f"e nao-conservacao em T$ (erro={h_out['conservation_error_t_dollars']}, `verdict={verdict}`)."
        )
    if hid == "H10":
        return f"Taxa 3-bet FT/short-table (CL+Vice vs outros) por regime HM2 reproduzivel (`verdict={verdict}`, {len(h_out['by_regime'])} regimes)."
    if hid == "H11":
        nc = h_out["wta_negative_control"]
        return (
            f"Confronto computacional OOS cego 3-4p vs FGS(d=1) ({len(h_out['seeds'])} sementes, "
            f"n={h_out['n_spots_total']} spots, MDE={h_out['mde_t_dollars']} T$, `verdict={verdict}`): "
            f"regret medio={h_out['mean_regret_t_dollars']} T$ [{h_out['ci95_low_t_dollars']}, {h_out['ci95_high_t_dollars']}], "
            f"discordancia={h_out['disagreement_rate']}; controle negativo WTA passed={nc['control_passed']} "
            f"(max_diff={nc['max_ev_diff_t_dollars']}). Sem estudo com humanos externos."
        )
    if hid == "H12":
        return (
            f"Parcimonia BIC OOS em {h_out['n_test_tournaments']} torneios de teste HM2 (`verdict={verdict}`, "
            f"delta_BIC={h_out['delta_bic']}, expansion_admissible={h_out['expansion_admissible']}). "
            "Convencao delta_bic=bic_f-bic_d (pmev_falsification.evaluate_bic_parsimony); veredito falsificada "
            "mantido apos re-auditoria da revisao 2026-12-15, que lia o sinal invertido."
        )
    return prev_note


def sync_hypotheses_and_doc(
    bundle: dict[str, Any], registry_path: Path = REGISTRY_PATH, doc_path: Path = DOC_PATH
) -> None:
    """Atualiza `data/pmev_hypotheses.json` e regenera tabela canonica no tratado."""
    reg_raw = json.loads(registry_path.read_text(encoding="utf-8"))
    by_id = {h["id"]: h for h in bundle["hypotheses"]}
    for item in reg_raw["hipoteses"]:
        hid = item["id"]
        h_out = by_id[hid]
        item["estado_evidencia"] = h_out["estado_evidencia"]
        if hid in _BRIDGE_IMPLS and h_out["estado_evidencia"] in {
            "evidencia_reproduzivel",
            "evidencia_computacional",
        }:
            existing = list(item.get("implementacoes", []))
            for impl in _BRIDGE_IMPLS[hid]:
                if impl not in existing and (RAIZ / impl).is_file():
                    existing.append(impl)
            item["implementacoes"] = existing
        item["nota"] = _format_hypothesis_note(h_out, item["nota"])

    registry_path.write_text(json.dumps(reg_raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Regenera a tabela entre TABLE_BEGIN e TABLE_END usando a fonte canonica validada
    hypotheses = load_registry(registry_path, RAIZ)
    table_md = render_markdown_table(hypotheses)
    doc_text = doc_path.read_text(encoding="utf-8")
    b_idx = doc_text.find(TABLE_BEGIN)
    e_idx = doc_text.find(TABLE_END)
    if b_idx < 0 or e_idx < b_idx:
        raise ValueError(f"Marcadores TABLE_BEGIN/TABLE_END ausentes em {doc_path}")
    updated_doc = doc_text[: b_idx + len(TABLE_BEGIN)] + "\n\n" + table_md + "\n\n" + doc_text[e_idx:]
    today_iso = datetime.now(UTC).date().isoformat()
    updated_doc = re.sub(
        r"(?m)^updated_at:\s*\d{4}-\d{2}-\d{2}\s*$",
        f"updated_at: {today_iso}",
        updated_doc,
        count=1,
    )
    doc_path.write_text(updated_doc, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Executa integracao empirica Solvers PMev <-> H1-H12")
    parser.add_argument(
        "--panels-json", type=Path, help="Opcional: reutiliza paineis pre-extraidos de pmev_empirical_feeder"
    )
    parser.add_argument(
        "--max-hands", type=int, default=None, help="Limite opcional (padrao None = 100%% torneios elegiveis)"
    )
    parser.add_argument("--out", type=Path, default=DEFAULT_BUNDLE_OUT)
    parser.add_argument("--no-sync-registry", action="store_true")
    args = parser.parse_args(argv)

    t0 = time.monotonic()
    if args.panels_json and args.panels_json.is_file():
        panels = json.loads(args.panels_json.read_text(encoding="utf-8-sig"))
    else:
        panels = extract_empirical_panels(FeederConfig(max_hands=args.max_hands))

    bundle = evaluate_all_hypotheses(panels)
    bundle["generated_at"] = datetime.now(UTC).replace(microsecond=0).isoformat()
    bundle["runtime_seconds"] = round(time.monotonic() - t0, 2)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(bundle, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if not args.no_sync_registry:
        sync_hypotheses_and_doc(bundle)

    summary = {
        "out": str(args.out),
        "runtime_seconds": bundle["runtime_seconds"],
        "digest_amostra": bundle["digest_amostra"],
        "bundle_sha256": bundle["bundle_sha256"],
        "funnel": bundle["funnel"],
        "verdicts": {h["id"]: (h["estado_evidencia"], h["verdict"]) for h in bundle["hypotheses"]},
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
