"""PMev Fase 7 -- injecao regime-aware de prior (kappa) no solver MFG-1D.

Hermetico: fixture sintetica de bundle (hash interno canonico recomputado
aqui pela mesma regra da spec), sem rede/DB/arquivo real obrigatorio.
Cobre aceite (a)-(f) da especificacao-aceite-virtus e os controles
negativos PM-1..PM-5 do pre-mortem KW.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from api.v1.handlers_pmev_frontier import (
    MIN_REGIME_ACTIONS_PRIOR,
    _load_bundle_for_prior,
    _resolve_prior_provenance,
)
from engine.pmev_falsification import evaluate_river_defense_mdf
from engine.pmev_hypothesis_solver_bridge import MIN_TOURNEYS_CELL
from engine.pmev_mfg_1d import Mfg1DConfig, evaluate_mfg_bubble_factor, solve_pmev_mfg_1d

_PROV_KEYS = {
    "prior_applied",
    "prior_reason",
    "regime",
    "cell",
    "mass_tourneys",
    "regime_actions",
    "bundle_sha256",
    "bundle_fingerprint_raw",
    "theta_source",
}


def _canonical(bundle: dict) -> str:
    payload = {k: v for k, v in bundle.items() if k not in ("bundle_sha256", "generated_at", "runtime_seconds")}
    return hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def _fixture_bundle(kappa_turbo_pko: float = 0.85, generated_at: str = "2026-01-01T00:00:00-03:00") -> dict:
    bundle: dict = {
        "schema": "pmev-evidence-fixture-v1",
        "generated_at": generated_at,
        "runtime_seconds": 0.01,
        "buckets_summary": {
            "cells": {
                "turbo|pko_bounty|mtt_181p": {"train_tourneys": 900, "test_tourneys": 100, "total_tourneys": 1000},
                "turbo|pko_bounty|sng_11_45p": {"train_tourneys": 2, "test_tourneys": 1, "total_tourneys": 3},
                "hyper_turbo|don_fifty50|mtt_181p": {
                    "train_tourneys": 400,
                    "test_tourneys": 100,
                    "total_tourneys": 500,
                },
                "hyper_turbo|don_fifty50|sng_11_45p": {"train_tourneys": 1, "test_tourneys": 0, "total_tourneys": 1},
            }
        },
        "kappa_by_regime": {
            "turbo|pko_bounty": {"kappa": kappa_turbo_pko, "raises": 40000, "calls": 60000, "folds": 200000},
            "hyper_turbo|don_fifty50": {"kappa": 0.7412, "raises": 38, "calls": 30, "folds": 228},
        },
    }
    bundle["bundle_sha256"] = _canonical(bundle)
    return bundle


def _resolve(bundle: dict, **kw):
    defaults = {
        "speed": None,
        "format": None,
        "field": None,
        "theta_explicit": False,
        "effective_spr": 2.0,  # R4: default fora da zona travada; casos SPR sobrescrevem
        "bundle_sha256": _canonical(bundle),
        "bundle_fingerprint_raw": "raw-fixture",
    }
    defaults.update(kw)
    return _resolve_prior_provenance(bundle, **defaults)


def _cfg(**kw) -> Mfg1DConfig:
    return Mfg1DConfig(grid_size=32, time_steps=12, **kw)


def _assert_complete(prov: dict) -> None:
    assert _PROV_KEYS.issubset(prov.keys()), f"proveniencia incompleta: {sorted(prov.keys())}"


def test_constantes_reais_dos_gates() -> None:
    assert MIN_TOURNEYS_CELL == 30
    assert MIN_REGIME_ACTIONS_PRIOR == 1000


def test_a_regime_forte_aplica_kappa_e_proveniencia() -> None:
    bundle = _fixture_bundle()
    prov, kappa = _resolve(bundle, speed="turbo", format="pko_bounty", field="mtt_181p")
    _assert_complete(prov)
    assert prov["prior_applied"] is True
    assert prov["prior_reason"] == "applied"
    assert prov["regime"] == "turbo|pko_bounty"
    assert prov["cell"] == "turbo|pko_bounty|mtt_181p"
    assert prov["mass_tourneys"] == 1000
    assert prov["regime_actions"] == 300000
    assert prov["bundle_sha256"] == _canonical(bundle)
    assert kappa == 0.85
    res_on = solve_pmev_mfg_1d(_cfg(prior_kappa=kappa))
    res_off = solve_pmev_mfg_1d(_cfg())
    assert res_on.prior_applied is True
    assert res_on.value_surface != res_off.value_surface


def test_b_celula_insuficiente_fallback_declarado() -> None:
    bundle = _fixture_bundle()
    prov, kappa = _resolve(bundle, speed="turbo", format="pko_bounty", field="sng_11_45p")
    _assert_complete(prov)
    assert prov["prior_applied"] is False
    assert prov["prior_reason"] == "insufficient_cell_mass"
    assert prov["mass_tourneys"] == 3
    assert prov["regime_actions"] == 300000
    assert kappa is None


def test_c_regime_fraco_fallback_declarado() -> None:
    bundle = _fixture_bundle()
    prov, kappa = _resolve(bundle, speed="hyper_turbo", format="don_fifty50", field="mtt_181p")
    _assert_complete(prov)
    assert prov["prior_applied"] is False
    assert prov["prior_reason"] == "insufficient_regime_actions"
    assert prov["mass_tourneys"] == 500
    assert prov["regime_actions"] == 296
    assert kappa is None


def test_d_river_spr_locked_h4_on_off_bit_identico() -> None:
    bundle = _fixture_bundle()
    for spr in (0.0, 0.5, 1.0, 1.5):
        prov, kappa = _resolve(bundle, speed="turbo", format="pko_bounty", field="mtt_181p", effective_spr=spr)
        _assert_complete(prov)
        assert prov["prior_reason"] == "river_spr_locked_h4", spr
        assert prov["prior_applied"] is False
        assert kappa is None
    prov_ok, kappa_ok = _resolve(bundle, speed="turbo", format="pko_bounty", field="mtt_181p", effective_spr=1.51)
    assert prov_ok["prior_reason"] == "applied"
    assert kappa_ok == 0.85
    res_locked = solve_pmev_mfg_1d(_cfg(prior_kappa=None))
    res_off = solve_pmev_mfg_1d(_cfg())
    assert res_locked.value_surface == res_off.value_surface
    assert res_locked.density_surface == res_off.density_surface
    assert res_locked.optimal_control_t0 == res_off.optimal_control_t0
    rp_locked = evaluate_mfg_bubble_factor(res_locked, stack=20.0, pot_delta=10.0).risk_premium
    rp_off = evaluate_mfg_bubble_factor(res_off, stack=20.0, pot_delta=10.0).risk_premium
    assert rp_locked == rp_off
    delta_locked = min(0.28, max(0.04, rp_locked))
    delta_off = min(0.28, max(0.04, rp_off))
    mdf_locked = evaluate_river_defense_mdf(pot=100.0, bet=52.0, delta_rp_def=delta_locked, s_eff=100.0)
    mdf_off = evaluate_river_defense_mdf(pot=100.0, bet=52.0, delta_rp_def=delta_off, s_eff=100.0)
    assert mdf_locked.mdf_pmev == mdf_off.mdf_pmev


def test_e_prior_none_bit_identico_ao_baseline() -> None:
    res_default = solve_pmev_mfg_1d(_cfg())
    res_none = solve_pmev_mfg_1d(_cfg(prior_kappa=None, prior_theta=None))
    assert res_none.value_surface == res_default.value_surface
    assert res_none.density_surface == res_default.density_surface
    assert res_none.optimal_control_t0 == res_default.optimal_control_t0
    assert res_none.prior_applied is False
    prov, kappa = _resolve(_fixture_bundle())
    _assert_complete(prov)
    assert prov["prior_reason"] == "not_requested"
    assert prov["prior_applied"] is False
    assert prov["regime"] is None
    assert prov["cell"] is None
    assert kappa is None


def test_f_theta_global_so_explicito() -> None:
    bundle = _fixture_bundle()
    prov_explicit, _ = _resolve(bundle, speed="turbo", format="pko_bounty", field="mtt_181p", theta_explicit=True)
    assert prov_explicit["theta_source"] == "global_h6_offline_kkt_oos"
    assert prov_explicit["theta_effect"] == "none_provenance_only"
    prov_implicit, _ = _resolve(bundle, speed="turbo", format="pko_bounty", field="mtt_181p")
    assert prov_implicit["theta_source"] is None
    assert prov_implicit["theta_effect"] is None
    res_theta = solve_pmev_mfg_1d(_cfg(prior_theta=(-2.2907, -0.2177)))
    res_off = solve_pmev_mfg_1d(_cfg())
    assert res_theta.prior_theta_source == "global_h6_offline_kkt_oos"
    assert res_theta.prior_theta_effect == "none_provenance_only"
    assert res_theta.prior_applied is False
    assert res_theta.value_surface == res_off.value_surface
    assert res_off.prior_theta_effect is None


def test_pm1_bundle_por_request_sem_cache() -> None:
    import tempfile

    bundle_v1 = _fixture_bundle(kappa_turbo_pko=0.85)
    bundle_v2 = _fixture_bundle(kappa_turbo_pko=0.5)
    bundle_v2_newgen = _fixture_bundle(kappa_turbo_pko=0.5, generated_at="2026-02-02T00:00:00-03:00")
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "bundle.json"
        path.write_text(json.dumps(bundle_v1), encoding="utf-8")
        loaded1, raw1, internal1 = _load_bundle_for_prior(path)
        assert loaded1 is not None
        assert loaded1["kappa_by_regime"]["turbo|pko_bounty"]["kappa"] == 0.85
        assert internal1 == _canonical(loaded1)
        path.write_text(json.dumps(bundle_v2), encoding="utf-8")
        loaded2, raw2, internal2 = _load_bundle_for_prior(path)
        assert loaded2 is not None
        assert loaded2["kappa_by_regime"]["turbo|pko_bounty"]["kappa"] == 0.5
        assert internal2 != internal1
        assert raw2 != raw1
        path.write_text(json.dumps(bundle_v2_newgen), encoding="utf-8")
        loaded3, raw3, internal3 = _load_bundle_for_prior(path)
        assert loaded3 is not None
        assert raw3 != raw2
        assert internal3 == internal2


def test_pm4_proveniencia_completa_em_todos_os_caminhos() -> None:
    bundle = _fixture_bundle()
    cases = [
        _resolve(bundle)[0],
        _resolve(bundle, speed="turbo", format="pko_bounty", field="sng_11_45p")[0],
        _resolve(bundle, speed="hyper_turbo", format="don_fifty50", field="mtt_181p")[0],
        _resolve(bundle, speed="turbo", format="pko_bounty", field="mtt_181p", effective_spr=1.0)[0],
        _resolve(bundle, speed="turbo", format="pko_bounty", field="mtt_181p")[0],
        _resolve(bundle, speed="turbo", format="pko_bounty", field="inexistente")[0],
    ]
    reasons = set()
    for prov in cases:
        _assert_complete(prov)
        reasons.add(prov["prior_reason"])
    assert reasons == {
        "not_requested",
        "insufficient_cell_mass",
        "insufficient_regime_actions",
        "river_spr_locked_h4",
        "applied",
    }
    prov_missing, kappa_missing = _resolve(bundle, speed="turbo", format="pko_bounty", field="inexistente")
    assert prov_missing["cell"] is None
    assert prov_missing["mass_tourneys"] is None
    assert prov_missing["prior_reason"] == "insufficient_cell_mass"
    assert kappa_missing is None


def test_pm3_h8_sizing_late_ft_invariante_na_fixture() -> None:
    res_off = solve_pmev_mfg_1d(_cfg(edge_drift=40.0))
    res_on = solve_pmev_mfg_1d(_cfg(edge_drift=40.0, prior_kappa=0.85))

    def _share_ge_half(res) -> float:
        # Regiao de decisao da fixture: alpha saturado no teto alpha_max (sizing >=50%
        # da escala = alpha >= 1.0) nas duas condicoes — sondado em [0.3, 0.8]*s_max
        # com edge_drift=40 (share 1.0 OFF e ON). Fora dessa regiao o prior move o
        # controle, que e o efeito sob teste em (a); aqui se asserta a invariancia
        # de sizing declarada na spec para esta fixture.
        s_max = res.stack_grid[-1]
        late = [
            a for s, a in zip(res.stack_grid, res.optimal_control_t0, strict=True) if 0.3 * s_max <= s <= 0.8 * s_max
        ]
        return sum(1 for a in late if a >= 1.0) / len(late)

    share_off = _share_ge_half(res_off)
    share_on = _share_ge_half(res_on)
    assert share_off > 0.9
    assert share_on == share_off


def test_rotulo_bundle_unavailable_quando_pedido_sem_bundle() -> None:
    prov, kappa = _resolve_prior_provenance(
        None,
        speed="turbo",
        format="pko_bounty",
        field="mtt_181p",
        theta_explicit=False,
        effective_spr=None,
        bundle_sha256=None,
        bundle_fingerprint_raw=None,
    )
    _assert_complete(prov)
    assert prov["prior_reason"] == "bundle_unavailable"
    assert prov["prior_applied"] is False
    assert prov["regime"] is None
    assert prov["cell"] is None
    assert kappa is None
    prov_sem_pedido, kappa_sem_pedido = _resolve_prior_provenance(
        None,
        speed=None,
        format=None,
        field=None,
        theta_explicit=False,
        effective_spr=None,
        bundle_sha256=None,
        bundle_fingerprint_raw=None,
    )
    _assert_complete(prov_sem_pedido)
    assert prov_sem_pedido["prior_reason"] == "not_requested"
    assert kappa_sem_pedido is None


def test_rotulo_kappa_unavailable_apos_gates() -> None:
    for bad in (-1, 0, 0.0, 1.5, True, "0.85", float("inf"), float("-inf"), float("nan"), None):
        bundle = _fixture_bundle()
        entry = bundle["kappa_by_regime"]["turbo|pko_bounty"]
        if bad is None:
            entry.pop("kappa", None)
        else:
            entry["kappa"] = bad
        bundle["bundle_sha256"] = _canonical(bundle)
        prov, kappa = _resolve(bundle, speed="turbo", format="pko_bounty", field="mtt_181p")
        _assert_complete(prov)
        assert prov["prior_reason"] == "regime_kappa_unavailable", bad
        assert prov["prior_applied"] is False
        assert prov["mass_tourneys"] == 1000
        assert prov["regime_actions"] == 300000
        assert kappa is None


def test_engine_dominio_kappa_fail_loud() -> None:
    for bad in (0.0, -0.5, 1.5, float("inf"), float("nan"), True, "0.85"):
        try:
            Mfg1DConfig(prior_kappa=bad)  # type: ignore[arg-type]
        except ValueError:
            pass
        else:
            raise AssertionError(f"prior_kappa={bad!r} deveria levantar ValueError de dominio (0,1]")
    assert Mfg1DConfig(prior_kappa=1.0).prior_kappa == 1.0
    assert Mfg1DConfig(prior_kappa=1).prior_kappa == 1


def test_r4_spr_fail_closed_precedencia() -> None:
    bundle = _fixture_bundle()
    prov, kappa = _resolve(bundle, speed="turbo", format="pko_bounty", field="mtt_181p", effective_spr=None)
    _assert_complete(prov)
    assert prov["prior_reason"] == "river_spr_unknown"
    assert prov["prior_applied"] is False
    assert kappa is None
    assert prov["mass_tourneys"] == 1000
    res_unknown = solve_pmev_mfg_1d(_cfg(prior_kappa=kappa))
    res_off = solve_pmev_mfg_1d(_cfg())
    assert res_unknown.value_surface == res_off.value_surface
    prov_sem_pedido, kappa_sem = _resolve(bundle, effective_spr=None)
    assert prov_sem_pedido["prior_reason"] == "not_requested"
    assert kappa_sem is None
    from typing import get_args

    from core.game_theory_schemas import Mfg1DResponse

    reasons = set(get_args(Mfg1DResponse.model_fields["prior_reason"].annotation))
    assert reasons == {
        "applied",
        "not_requested",
        "insufficient_cell_mass",
        "insufficient_regime_actions",
        "river_spr_locked_h4",
        "bundle_unavailable",
        "regime_kappa_unavailable",
        "river_spr_unknown",
    }


def test_r4b_spr_nao_finito_nao_injeta_prior() -> None:
    """SPR nao-finito (NaN/inf/-inf) com prior pedido => river_spr_unknown,
    prior_applied=false, kappa None (defesa em profundidade do resolver; HTTP
    ja barre via schema allow_inf_nan=False)."""
    bundle = _fixture_bundle()
    for spr in (float("nan"), float("inf"), float("-inf")):
        prov, kappa = _resolve(bundle, speed="turbo", format="pko_bounty", field="mtt_181p", effective_spr=spr)
        _assert_complete(prov)
        assert prov["prior_reason"] == "river_spr_unknown", spr
        assert prov["prior_applied"] is False, spr
        assert kappa is None, spr
        assert prov["mass_tourneys"] == 1000
        assert prov["regime_actions"] == 300000
    # sem pedido anterior + SPR nao-finito continua not_requested (nao invalida o prov base)
    prov_sem, kappa_sem = _resolve(bundle, effective_spr=float("nan"))
    assert prov_sem["prior_reason"] == "not_requested"
    assert kappa_sem is None
    # superficie bit-identica ao baseline quando SPR nao-finito com pedido
    res_unknown = solve_pmev_mfg_1d(_cfg(prior_kappa=None))
    res_off = solve_pmev_mfg_1d(_cfg())
    assert res_unknown.value_surface == res_off.value_surface
    assert res_unknown.density_surface == res_off.density_surface


def test_pm3_h8_nao_saturado_probe_pinned() -> None:
    """Probe TEMP l9-probe.py (grid32/time_steps12, kappa=0.85 ON vs OFF):
    edge0.45 share_mid OFF=0.2000 ON=0.0667 max_d_alpha=0.327593;
    edge0.5 OFF=0.6000 ON=0.6667 max_d_alpha=0.366988; edge0.55 OFF=0.9333 ON=1.0.
    share = fracao alpha>=1.0 em [0.3,0.8]*s_max (15 pontos da grade).
    Margem de share declarada 0.15 = teto sobre o max |delta| do probe (0.1333)."""

    def _share(res) -> float:
        s_max = res.stack_grid[-1]
        vals = [
            a for s, a in zip(res.stack_grid, res.optimal_control_t0, strict=True) if 0.3 * s_max <= s <= 0.8 * s_max
        ]
        return sum(1 for a in vals if a >= 1.0) / len(vals)

    for edge, exp_off, exp_on in ((0.45, 3 / 15, 1 / 15), (0.5, 9 / 15, 10 / 15)):
        off = solve_pmev_mfg_1d(_cfg(edge_drift=edge))
        on = solve_pmev_mfg_1d(_cfg(edge_drift=edge, prior_kappa=0.85))
        share_off, share_on = _share(off), _share(on)
        assert 0.05 < share_off < 0.95, edge
        assert abs(share_off - exp_off) < 1e-9, (edge, share_off)
        assert abs(share_on - exp_on) < 1e-9, (edge, share_on)
        assert abs(share_on - share_off) <= 0.15, edge
        max_d_alpha = max(abs(a - b) for a, b in zip(off.optimal_control_t0, on.optimal_control_t0, strict=True))
        assert max_d_alpha > 0.1, edge
    for good in (0.05, 1.0, 1):
        bundle = _fixture_bundle()
        bundle["kappa_by_regime"]["turbo|pko_bounty"]["kappa"] = good
        bundle["bundle_sha256"] = _canonical(bundle)
        prov, kappa = _resolve(bundle, speed="turbo", format="pko_bounty", field="mtt_181p")
        assert prov["prior_reason"] == "applied", good
        assert prov["prior_applied"] is True
        assert kappa == float(good)
