"""Future Game Simulation (FGS 1-3 maos) e harness decisional piSCO-lite para H1.

Unidade de profundidade declarada explicitamente (``FGS_DEPTH_UNIT``):
    ``depth in {0, 1, 2, 3}`` representa o numero de **maos futuras com rotacao
    horaria de button** (nao orbitas completas), mantendo o custo exato e
    deterministico em dominios de 3-4 jogadores.

Propriedades matematicas por construcao (martingala exata sem drift de fichas):
1. ``depth == 0`` reduz exatamente a ``calculate_malmuth_harville_icm``.
2. Conservacao exata do prize pool: ``sum(equities) == sum(payouts[:n])``.
3. Colapso exato em winner-take-all (``spin_wta``, 1 premio): por linearidade da
   esperanca e transicoes de media zero em fichas, ``FGS(1..3) == ChipEV == ICMev``.
4. Assimetria posicional real em non-WTA com blinds/antes > 0: BB absorve maior
   variancia forcada (``FGS[BB] < ICM[BB]``) e BTN protege sua equidade
   (``FGS[BTN] > ICM[BTN]``).

Escopo do harness decisional (``evaluate_fgs_decisional_benchmark``):
    Avaliador ``piSCO-lite`` de push/fold parametrizado sobre grades canonicas de
    3-4 jogadores usando continuacao ``FGS(depth=3)`` como referencia (declarado
    explicitamente: ``fgs_3`` coincide com a referencia por construcao; os demais
    modelos sao medidos de forma independente em Brier/LogLoss e EV/Regret em T$).
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from functools import lru_cache
from math import isfinite, log
from typing import Any, Final

import numpy as np

from engine.icm_matrix import calculate_malmuth_harville_icm
from engine.pmev_fgs_fast import calculate_fgs_equity_fast
from engine.pmev_fgs_fast_core import VALID_FGS_DEPTHS
from engine.pmev_mfg_1d import Mfg1DConfig, solve_pmev_mfg_1d
from engine.pmev_pipeline import PMevCompositionalPipeline
from engine.pmev_spec import TournamentState

FGS_DEPTH_UNIT: Final[str] = "hands_with_button_rotation"
HARNESS_SCOPE: Final[str] = "pisco_lite_3_4p_push_fold_fgs3_continuation"
DEFAULT_EQUITY_GRID: Final[tuple[float, ...]] = (0.28, 0.34, 0.40, 0.46, 0.52, 0.58, 0.64, 0.72)

__all__ = [
    "DEFAULT_EQUITY_GRID",
    "FGS_DEPTH_UNIT",
    "HARNESS_SCOPE",
    "VALID_FGS_DEPTHS",
    "PushFoldSpot",
    "calculate_fgs_equity",
    "evaluate_fgs_decisional_benchmark",
]


@dataclass(frozen=True, slots=True)
class PushFoldSpot:
    """Spot canonico de push/fold em dominio 3-4 jogadores."""

    spot_id: str
    stacks: tuple[float, ...]
    payouts: tuple[float, ...]
    sb: float
    bb: float
    ante: float
    button_idx: int
    hero_idx: int
    villain_idx: int
    call_prob: float = 0.32
    is_wta: bool = False


CANONICAL_SPOTS: Final[tuple[PushFoldSpot, ...]] = (
    PushFoldSpot(
        spot_id="stt3p_balanced_btn_vs_bb",
        stacks=(10.0, 10.0, 10.0),
        payouts=(65.0, 35.0),
        sb=0.5,
        bb=1.0,
        ante=0.1,
        button_idx=0,
        hero_idx=0,
        villain_idx=2,
    ),
    PushFoldSpot(
        spot_id="stt3p_bubble_med_vs_cl",
        stacks=(14.0, 9.0, 7.0),
        payouts=(50.0, 30.0, 20.0),
        sb=0.5,
        bb=1.0,
        ante=0.125,
        button_idx=1,
        hero_idx=1,
        villain_idx=0,
    ),
    PushFoldSpot(
        spot_id="stt3p_short_sb_vs_bb",
        stacks=(18.0, 6.0, 6.0),
        payouts=(60.0, 40.0),
        sb=0.5,
        bb=1.0,
        ante=0.1,
        button_idx=0,
        hero_idx=1,
        villain_idx=2,
    ),
    PushFoldSpot(
        spot_id="stt4p_stone_bubble_btn",
        stacks=(16.0, 10.0, 9.0, 5.0),
        payouts=(50.0, 30.0, 20.0),
        sb=0.5,
        bb=1.0,
        ante=0.125,
        button_idx=0,
        hero_idx=1,
        villain_idx=2,
    ),
    PushFoldSpot(
        spot_id="stt4p_asym_cl_pressure",
        stacks=(22.0, 8.0, 6.0, 4.0),
        payouts=(45.0, 30.0, 15.0, 10.0),
        sb=0.5,
        bb=1.0,
        ante=0.1,
        button_idx=2,
        hero_idx=2,
        villain_idx=0,
    ),
    PushFoldSpot(
        spot_id="stt4p_short_sb_jam",
        stacks=(15.0, 12.0, 7.0, 6.0),
        payouts=(55.0, 30.0, 15.0),
        sb=0.5,
        bb=1.0,
        ante=0.125,
        button_idx=1,
        hero_idx=2,
        villain_idx=3,
    ),
)

WTA_CONTROL_SPOT: Final[PushFoldSpot] = PushFoldSpot(
    spot_id="spin_wta_3p_control",
    stacks=(12.0, 10.0, 8.0),
    payouts=(100.0,),
    sb=0.5,
    bb=1.0,
    ante=0.0,
    button_idx=0,
    hero_idx=0,
    villain_idx=2,
    is_wta=True,
)


def _validate_fgs_inputs(
    stacks: Sequence[float],
    payouts: Sequence[float],
    depth: int,
    sb: float,
    bb: float,
    ante: float,
    p_bvb_clash: float,
    p_bb_defend: float,
) -> None:
    if depth not in VALID_FGS_DEPTHS:
        raise ValueError(f"depth invalido ({depth}); valores suportados: {sorted(VALID_FGS_DEPTHS)}.")
    scalars = [sb, bb, ante, p_bvb_clash, p_bb_defend, *stacks, *payouts]
    if any(not isfinite(float(v)) or float(v) < 0.0 for v in scalars):
        raise ValueError("stacks, payouts, blinds, ante e probabilidades devem ser finitos e nao negativos.")
    if p_bvb_clash + p_bb_defend > 1.0 + 1e-12:
        raise ValueError("p_bvb_clash + p_bb_defend nao pode exceder 1.0.")


def _active_positions(stacks: tuple[float, ...], button_idx: int) -> list[int]:
    n = len(stacks)
    start = button_idx % n
    return [(start + offset) % n for offset in range(n) if stacks[(start + offset) % n] > 0.0]


def _forced_posts(
    stacks: tuple[float, ...],
    sb_seat: int,
    bb_seat: int,
    sb: float,
    bb: float,
    ante: float,
) -> list[float]:
    posts: list[float] = []
    for idx, stack in enumerate(stacks):
        if stack <= 0.0:
            posts.append(0.0)
            continue
        forced = ante
        if idx == sb_seat:
            forced += sb
        elif idx == bb_seat:
            forced += bb
        posts.append(min(stack, forced))
    return posts


def _transition_branches(
    stacks: tuple[float, ...],
    active: list[int],
    sb: float,
    bb: float,
    ante: float,
    p_bvb_clash: float,
    p_bb_defend: float,
) -> list[tuple[float, tuple[float, ...]]]:
    """Gera ramos martingala (E[Delta s_i] = 0, soma dos pesos = 1.0)."""
    if len(active) == 2:
        sb_seat, bb_seat = active[0], active[1]
        opener = sb_seat
    else:
        btn_seat, sb_seat, bb_seat = active[0], active[1], active[2]
        opener = btn_seat

    branches: list[tuple[float, tuple[float, ...]]] = []
    p_pot = max(0.0, 1.0 - p_bvb_clash - p_bb_defend)

    if p_pot > 0.0:
        posts = _forced_posts(stacks, sb_seat, bb_seat, sb, bb, ante)
        pot = sum(posts)
        if pot > 0.0:
            for winner, contrib in enumerate(posts):
                if contrib <= 0.0:
                    continue
                nxt = [s - c for s, c in zip(stacks, posts, strict=True)]
                nxt[winner] += pot
                branches.append((p_pot * (contrib / pot), tuple(nxt)))
        else:
            branches.append((p_pot, stacks))

    if p_bvb_clash > 0.0:
        eff_bvb = min(stacks[sb_seat], stacks[bb_seat], max(sb + bb, 2.5 * bb))
        if eff_bvb > 0.0:
            win_sb = list(stacks)
            win_sb[sb_seat] += eff_bvb
            win_sb[bb_seat] -= eff_bvb
            win_bb = list(stacks)
            win_bb[sb_seat] -= eff_bvb
            win_bb[bb_seat] += eff_bvb
            branches.append((0.5 * p_bvb_clash, tuple(win_sb)))
            branches.append((0.5 * p_bvb_clash, tuple(win_bb)))
        else:
            branches.append((p_bvb_clash, stacks))

    if p_bb_defend > 0.0:
        eff_def = min(stacks[opener], stacks[bb_seat], max(bb, 3.0 * bb))
        if eff_def > 0.0:
            win_op = list(stacks)
            win_op[opener] += eff_def
            win_op[bb_seat] -= eff_def
            win_bb = list(stacks)
            win_bb[opener] -= eff_def
            win_bb[bb_seat] += eff_def
            branches.append((0.5 * p_bb_defend, tuple(win_op)))
            branches.append((0.5 * p_bb_defend, tuple(win_bb)))
        else:
            branches.append((p_bb_defend, stacks))

    return branches


@lru_cache(maxsize=16384)
def _fgs_recursive(
    stacks: tuple[float, ...],
    payouts: tuple[float, ...],
    depth: int,
    button_idx: int,
    sb: float,
    bb: float,
    ante: float,
    p_bvb_clash: float,
    p_bb_defend: float,
) -> tuple[float, ...]:
    n = len(stacks)
    if depth == 0 or (sb == 0.0 and bb == 0.0 and ante == 0.0):
        return tuple(calculate_malmuth_harville_icm(list(stacks), list(payouts)))
    active = _active_positions(stacks, button_idx)
    if len(active) <= 1:
        return tuple(calculate_malmuth_harville_icm(list(stacks), list(payouts)))

    next_btn = active[1]
    ev = [0.0] * n
    for weight, next_stacks in _transition_branches(stacks, active, sb, bb, ante, p_bvb_clash, p_bb_defend):
        sub_ev = _fgs_recursive(
            next_stacks,
            payouts,
            depth - 1,
            next_btn,
            sb,
            bb,
            ante,
            p_bvb_clash,
            p_bb_defend,
        )
        for i in range(n):
            ev[i] += weight * sub_ev[i]
    return tuple(ev)


def _calculate_fgs_equity_reference(
    stacks: Sequence[float],
    payouts: Sequence[float],
    *,
    depth: int = 1,
    sb: float = 0.5,
    bb: float = 1.0,
    ante: float = 0.0,
    button_idx: int = 0,
    p_bvb_clash: float = 0.35,
    p_bb_defend: float = 0.25,
) -> list[float]:
    """Oraculo FGS recursivo de referencia (nao acelerado) para paridade e benchmark."""
    _validate_fgs_inputs(stacks, payouts, depth, sb, bb, ante, p_bvb_clash, p_bb_defend)
    n = len(stacks)
    if n == 0 or len(payouts) == 0 or sum(stacks) <= 0.0:
        return [0.0] * n
    return list(
        _fgs_recursive(
            tuple(float(s) for s in stacks),
            tuple(float(p) for p in payouts),
            depth,
            button_idx % n,
            float(sb),
            float(bb),
            float(ante),
            float(p_bvb_clash),
            float(p_bb_defend),
        )
    )


def calculate_fgs_equity(
    stacks: Sequence[float],
    payouts: Sequence[float],
    *,
    depth: int = 1,
    sb: float = 0.5,
    bb: float = 1.0,
    ante: float = 0.0,
    button_idx: int = 0,
    p_bvb_clash: float = 0.35,
    p_bb_defend: float = 0.25,
) -> list[float]:
    """Calcula equidade FGS deterministica em T$ (profundidade em maos com rotacao de button)."""
    return calculate_fgs_equity_fast(
        stacks,
        payouts,
        depth=depth,
        sb=sb,
        bb=bb,
        ante=ante,
        button_idx=button_idx,
        p_bvb_clash=p_bvb_clash,
        p_bb_defend=p_bb_defend,
    )


def _spot_hand_posts(spot: PushFoldSpot) -> list[float]:
    active = _active_positions(spot.stacks, spot.button_idx)
    if len(active) <= 1:
        return [0.0] * len(spot.stacks)
    if len(active) == 2:
        sb_seat, bb_seat = active[0], active[1]
    else:
        sb_seat, bb_seat = active[1], active[2]
    return _forced_posts(spot.stacks, sb_seat, bb_seat, spot.sb, spot.bb, spot.ante)


def _spot_outcomes(spot: PushFoldSpot) -> tuple[list[float], list[float], list[float], list[float], int]:
    """Retorna (fold, steal, win, lose, next_button_idx) em stacks apos a mao."""
    posts = _spot_hand_posts(spot)
    hero = spot.hero_idx
    villain = spot.villain_idx
    base_after_posts = [s - c for s, c in zip(spot.stacks, posts, strict=True)]
    pot_dead = sum(posts)

    fold_stacks = list(base_after_posts)
    fold_stacks[villain] += pot_dead

    steal_stacks = list(base_after_posts)
    steal_stacks[hero] += pot_dead

    eff_add = min(base_after_posts[hero], base_after_posts[villain])
    win_stacks = list(base_after_posts)
    win_stacks[hero] += pot_dead + eff_add
    win_stacks[villain] -= eff_add

    lose_stacks = list(base_after_posts)
    lose_stacks[villain] += pot_dead + eff_add
    lose_stacks[hero] -= eff_add

    active = _active_positions(spot.stacks, spot.button_idx)
    next_btn = active[1] if len(active) > 1 else spot.button_idx
    return fold_stacks, steal_stacks, win_stacks, lose_stacks, next_btn


def _eval_model_hero_equity(
    model_name: str,
    stacks: list[float],
    spot: PushFoldSpot,
    next_btn: int,
    s_grid: np.ndarray,
    u_curve: np.ndarray,
) -> float:
    pool = sum(spot.payouts[: len(stacks)])
    total = sum(stacks)
    hero = spot.hero_idx
    if total <= 0.0:
        return 0.0
    if model_name == "chip_ev":
        return stacks[hero] / total * pool
    if model_name == "icm_ev":
        return calculate_malmuth_harville_icm(stacks, list(spot.payouts))[hero]
    if model_name == "fgs_1":
        return calculate_fgs_equity(
            stacks, spot.payouts, depth=1, sb=spot.sb, bb=spot.bb, ante=spot.ante, button_idx=next_btn
        )[hero]
    if model_name == "fgs_2":
        return calculate_fgs_equity(
            stacks, spot.payouts, depth=2, sb=spot.sb, bb=spot.bb, ante=spot.ante, button_idx=next_btn
        )[hero]
    if model_name == "fgs_3":
        return calculate_fgs_equity(
            stacks, spot.payouts, depth=3, sb=spot.sb, bb=spot.bb, ante=spot.ante, button_idx=next_btn
        )[hero]
    # pmev_mfg: composicao PMev f1..f5 modulada pela curvatura MFG (colapsa exatamente em WTA)
    if spot.is_wta or len(spot.payouts) <= 1:
        return stacks[hero] / total * pool
    norm_s = 100.0 * stacks[hero] / total
    mfg_share = float(np.interp(norm_s, s_grid, u_curve)) / max(
        1e-9, float(np.sum([np.interp(100.0 * s / total, s_grid, u_curve) for s in stacks]))
    )
    pipeline = PMevCompositionalPipeline(risk_aversion=1.08, dirichlet_alpha=0.15)
    pmev_vec = pipeline.evaluate(
        TournamentState(tuple(stacks), spot.payouts),
        orbit_cost_bb=spot.sb + spot.bb,
        p_ruin_vector=None,
    ).value.decision_vector
    return 0.5 * float(pmev_vec[hero]) + 0.5 * (mfg_share * pool)


def _eval_spot_for_model(
    model_name: str,
    spot: PushFoldSpot,
    eq_grid: Sequence[float],
    s_grid: np.ndarray,
    u_curve: np.ndarray,
) -> list[tuple[float, float, float, bool]]:
    """Retorna lista de (fold_ev, push_ev, push_share, should_push) para cada equity."""
    fold_s, steal_s, win_s, lose_s, next_btn = _spot_outcomes(spot)
    pool = max(1e-9, sum(spot.payouts[: len(spot.stacks)]))
    fold_ev = _eval_model_hero_equity(model_name, fold_s, spot, next_btn, s_grid, u_curve)
    steal_ev = _eval_model_hero_equity(model_name, steal_s, spot, next_btn, s_grid, u_curve)
    win_ev = _eval_model_hero_equity(model_name, win_s, spot, next_btn, s_grid, u_curve)
    lose_ev = _eval_model_hero_equity(model_name, lose_s, spot, next_btn, s_grid, u_curve)

    out: list[tuple[float, float, float, bool]] = []
    for eq in eq_grid:
        showdown_ev = eq * win_ev + (1.0 - eq) * lose_ev
        push_ev = (1.0 - spot.call_prob) * steal_ev + spot.call_prob * showdown_ev
        share = min(1.0 - 1e-6, max(1e-6, push_ev / pool))
        out.append((fold_ev, push_ev, share, push_ev >= fold_ev))
    return out


def _score_model(
    model_evals: list[tuple[float, float, float, bool]],
    ref_evals: list[tuple[float, float, float, bool]],
) -> dict[str, float]:
    briers: list[float] = []
    loglosses: list[float] = []
    policy_evs: list[float] = []
    regrets: list[float] = []
    agreements = 0

    for m_ev, r_ev in zip(model_evals, ref_evals, strict=True):
        _, _, m_share, m_push = m_ev
        r_fold, r_push_ev, r_share, r_push = r_ev
        briers.append((m_share - r_share) ** 2)
        loglosses.append(-(r_share * log(m_share) + (1.0 - r_share) * log(1.0 - m_share)))
        chosen_ev = r_push_ev if m_push else r_fold
        opt_ev = max(r_push_ev, r_fold)
        policy_evs.append(chosen_ev)
        regrets.append(opt_ev - chosen_ev)
        if m_push == r_push:
            agreements += 1

    n = max(1, len(model_evals))
    return {
        "brier_equity_share": round(sum(briers) / n, 8),
        "logloss_equity_share": round(sum(loglosses) / n, 6),
        "mean_policy_ev_t_dollars": round(sum(policy_evs) / n, 6),
        "mean_regret_t_dollars": round(sum(regrets) / n, 6),
        "policy_agreement_rate": round(agreements / n, 4),
    }


def evaluate_fgs_decisional_benchmark(
    *,
    spots: Sequence[PushFoldSpot] = CANONICAL_SPOTS,
    equity_grid: Sequence[float] = DEFAULT_EQUITY_GRID,
) -> dict[str, Any]:
    """Avalia Brier/LogLoss e EV/Regret decisional em T$ (ChipEV, ICMev, FGS 1-3, PMev/MFG)."""
    mfg_res = solve_pmev_mfg_1d(
        Mfg1DConfig(
            grid_size=48,
            time_steps=20,
            s_max=100.0,
            blind_drift=2.0,
            sigma=12.0,
            concavity_beta=0.72,
            max_mfg_iters=40,
            tol=1e-4,
        )
    )
    s_grid = np.asarray(mfg_res.stack_grid, dtype=np.float64)
    u_curve = np.asarray(mfg_res.value_surface[0], dtype=np.float64)
    models = ("chip_ev", "icm_ev", "fgs_1", "fgs_2", "fgs_3", "pmev_mfg")

    evals_by_model: dict[str, list[tuple[float, float, float, bool]]] = {m: [] for m in models}
    for spot in spots:
        for m in models:
            evals_by_model[m].extend(_eval_spot_for_model(m, spot, equity_grid, s_grid, u_curve))

    ref_evals = evals_by_model["fgs_3"]
    by_model = {m: _score_model(evals_by_model[m], ref_evals) for m in models}

    # Controle negativo WTA (spin_wta): todos os modelos FGS(1..3) devem colapsar em ChipEV/ICMev
    wta_chip = calculate_fgs_equity(
        WTA_CONTROL_SPOT.stacks,
        WTA_CONTROL_SPOT.payouts,
        depth=0,
        sb=WTA_CONTROL_SPOT.sb,
        bb=WTA_CONTROL_SPOT.bb,
        ante=WTA_CONTROL_SPOT.ante,
        button_idx=WTA_CONTROL_SPOT.button_idx,
    )
    max_wta_diff = max(
        max(
            abs(a - b)
            for a, b in zip(
                calculate_fgs_equity(
                    WTA_CONTROL_SPOT.stacks,
                    WTA_CONTROL_SPOT.payouts,
                    depth=d,
                    sb=WTA_CONTROL_SPOT.sb,
                    bb=WTA_CONTROL_SPOT.bb,
                    ante=WTA_CONTROL_SPOT.ante,
                    button_idx=WTA_CONTROL_SPOT.button_idx,
                ),
                wta_chip,
                strict=True,
            )
        )
        for d in (1, 2, 3)
    )
    wta_ref = _eval_spot_for_model("fgs_3", WTA_CONTROL_SPOT, equity_grid, s_grid, u_curve)
    wta_chip_eval = _eval_spot_for_model("chip_ev", WTA_CONTROL_SPOT, equity_grid, s_grid, u_curve)
    wta_chip_score = _score_model(wta_chip_eval, wta_ref)

    return {
        "depth_unit": FGS_DEPTH_UNIT,
        "harness_scope": HARNESS_SCOPE,
        "n_spots": len(spots),
        "n_decisions": len(spots) * len(equity_grid),
        "reference_note": (
            "piSCO-lite usa continuacao FGS(depth=3) como referencia deterministica; "
            "fgs_3 coincide com a referencia por construcao, enquanto chip_ev, icm_ev, "
            "fgs_1, fgs_2 e pmev_mfg sao avaliados de forma independente."
        ),
        "by_model": by_model,
        "comparisons": {
            "pmev_beats_chipev_decisional": (
                by_model["pmev_mfg"]["mean_regret_t_dollars"] < by_model["chip_ev"]["mean_regret_t_dollars"]
            ),
            "pmev_beats_icm_decisional": (
                by_model["pmev_mfg"]["mean_regret_t_dollars"] < by_model["icm_ev"]["mean_regret_t_dollars"]
            ),
            "pmev_beats_fgs3_decisional": (
                by_model["pmev_mfg"]["mean_regret_t_dollars"] < by_model["fgs_3"]["mean_regret_t_dollars"]
            ),
            "fgs3_beats_icm_decisional": (
                by_model["fgs_3"]["mean_regret_t_dollars"] < by_model["icm_ev"]["mean_regret_t_dollars"]
            ),
            "fgs3_beats_chipev_decisional": (
                by_model["fgs_3"]["mean_regret_t_dollars"] < by_model["chip_ev"]["mean_regret_t_dollars"]
            ),
        },
        "wta_negative_control": {
            "spot_id": WTA_CONTROL_SPOT.spot_id,
            "max_equity_diff_vs_chipev": round(max_wta_diff, 12),
            "max_regret_diff_t_dollars": wta_chip_score["mean_regret_t_dollars"],
            "wta_control_passed": max_wta_diff <= 1e-6 and wta_chip_score["mean_regret_t_dollars"] <= 1e-6,
        },
    }
