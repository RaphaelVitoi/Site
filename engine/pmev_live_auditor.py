"""Motor deterministico de auditoria causal PMev Live Auditor (Onda 2 — 3A).

Consome exclusivamente interfaces publicas validadas (sem alterar os modulos
congelados do Sprint 1):
- ``engine.pmev_hh_auditor`` (parser + sanitizador Zero-PII + guarda de regime)
- ``engine.icm_matrix.calculate_malmuth_harville_icm`` (Malmuth-Harville exato)
- ``engine.pmev_fgs.calculate_fgs_equity`` (FGS depth=1 para 3 <= n <= 4)
- ``engine.pmev_baselines.chip_ev_dollars`` (ChipEV baseline linear)
- ``engine.vitoi_perspective_engine`` (RP canonico e MDF Janda-Vitoi)

Otimizacao algoritmica:
- Em vez de computar a matriz completa N x N (2 * N^2 chamadas ICM por mao),
  computa apenas 3 avaliacoes Malmuth-Harville por spot (base, hero win, hero lose)
  sobre o par (hero_idx, primary_villain_idx) com cache de lote por
  (stacks_arredondados, payouts).
- Para N > 10 (ex.: HRC com ``otherstacks``), agrega deterministicamente
  ``otherstacks`` em clusters ate N <= 10 preservando soma exata de fichas e
  prize pool, rotulando ``icm_approximation = "cluster_exact_n10"``.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from enum import StrEnum
import hashlib
import json
import math
import time
from typing import Any, Final

from engine.icm_matrix import calculate_malmuth_harville_icm
from engine.pmev_baselines import chip_ev_dollars
from engine.pmev_fgs import calculate_fgs_equity
from engine.pmev_hh_auditor import (
    MAX_HANDS_PER_BATCH,
    IcmRegimeSeal,
    SanitizedHandRecord,
    parse_hh_batch,
)
from engine.vitoi_perspective_engine import VitoiPerspectiveEngine, premio_de_risco_canonico

ENGINE_VERSION: Final[str] = "pmev-live-auditor-deterministic-v1"

__all__ = [
    "ENGINE_VERSION",
    "CausalAxis",
    "audit_session",
    "generate_synthetic_demo_session",
]


class CausalAxis(StrEnum):
    """Os 4 eixos causais de vazamento PMev."""

    RISK_ADVANTAGE = "risk_advantage"
    RIO_MULTIWAY = "rio_multiway"
    BOUNTY_OFFSET = "bounty_offset"
    EDGE_COLLAPSE = "edge_collapse"


# Tabela deterministica simplificada de equidade pre-flop contra range medio HU.
_PAIR_EQ: Final[dict[str, float]] = {
    "A": 0.85,
    "K": 0.82,
    "Q": 0.80,
    "J": 0.77,
    "T": 0.75,
    "9": 0.72,
    "8": 0.69,
    "7": 0.66,
    "6": 0.63,
    "5": 0.60,
    "4": 0.57,
    "3": 0.54,
    "2": 0.50,
}
_RANK_VAL: Final[dict[str, int]] = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "T": 10,
    "J": 11,
    "Q": 12,
    "K": 13,
    "A": 14,
}


def _estimate_preflop_hu_equity(hero_cards: str) -> float:
    r1, s1 = hero_cards[0].upper(), hero_cards[1].lower()
    r2, s2 = hero_cards[2].upper(), hero_cards[3].lower()
    if r1 == r2:
        return _PAIR_EQ.get(r1, 0.55)
    v1, v2 = _RANK_VAL.get(r1, 7), _RANK_VAL.get(r2, 6)
    hi, lo = (v1, v2) if v1 > v2 else (v2, v1)
    suited = s1 == s2
    gap = hi - lo
    base = 0.24 + (hi * 0.0185) + (lo * 0.0095)
    if suited:
        base += 0.032
    if gap == 1:
        base += 0.022
    elif gap == 2:
        base += 0.010
    elif gap >= 5:
        base -= 0.018
    return max(0.30, min(0.70, base))


def _postflop_board_adjustment(hero_cards: str, board: str) -> float:
    hero_ranks = [hero_cards[0].upper(), hero_cards[2].upper()]
    hero_suits = [hero_cards[1].lower(), hero_cards[3].lower()]
    board_ranks = [board[i].upper() for i in range(0, len(board), 2)]
    board_suits = [board[i + 1].lower() for i in range(0, len(board), 2)]
    all_ranks = hero_ranks + board_ranks
    counts = Counter(all_ranks)
    max_mult = max(counts.values())
    board_hi = max(_RANK_VAL.get(r, 2) for r in board_ranks)

    # Flush draw / flush check
    suit_counts = Counter(hero_suits + board_suits)
    has_flush = any(cnt >= 5 for cnt in suit_counts.values())
    has_flush_draw = any(cnt == 4 for cnt in suit_counts.values()) and len(board_ranks) < 5

    if has_flush:
        return 0.34
    if max_mult >= 4:
        return 0.42
    if max_mult == 3:
        return 0.26
    if list(counts.values()).count(2) >= 2:
        return 0.16
    if any(hero_ranks.count(r) > 0 and board_ranks.count(r) > 0 for r in hero_ranks):
        matched_hi = max(_RANK_VAL.get(r, 2) for r in hero_ranks if r in board_ranks)
        return 0.10 if matched_hi >= board_hi else 0.02
    if has_flush_draw:
        return 0.08
    if hero_ranks[0] == hero_ranks[1] and _RANK_VAL.get(hero_ranks[0], 2) > board_hi:
        return 0.14
    return -0.10


def _resolve_hand_equity(hand: SanitizedHandRecord) -> tuple[float, str]:
    if hand.hrc_declared_equity is not None:
        return max(0.01, min(0.99, hand.hrc_declared_equity)), "hrc_declared"
    n_pot = max(2, hand.active_players_in_pot)
    if hand.hero_cards and len(hand.hero_cards) == 4:
        eq = _estimate_preflop_hu_equity(hand.hero_cards)
        if hand.board and len(hand.board) >= 6:
            eq = max(0.05, min(0.96, eq + _postflop_board_adjustment(hand.hero_cards, hand.board)))
        if n_pot > 2:
            eq = eq ** (1.0 + 0.35 * (n_pot - 2))
        return max(0.03, min(0.97, eq)), "deterministic_hand_model"
    return max(0.08, min(0.50, 0.50 / (1.0 + 0.25 * (n_pot - 2)))), "neutral_baseline"


def _reduce_stacks_deterministic(
    stacks: tuple[float, ...],
    hero_idx: int,
    villain_idx: int,
) -> tuple[list[float], int, int, str]:
    """Mantem Hero e Vilao exatos e agrega excedentes em ate 10 assentos."""
    n = len(stacks)
    if n <= 10:
        return list(stacks), hero_idx, villain_idx, "exact_mh"

    # Preserva hero e villain exatos, ordena os demais e agrupa em 8 buckets.
    others = [stacks[i] for i in range(n) if i not in (hero_idx, villain_idx)]
    others.sort(reverse=True)
    target_other_buckets = 8
    chunk_size = max(1, math.ceil(len(others) / target_other_buckets))
    pooled: list[float] = []
    for start in range(0, len(others), chunk_size):
        grp = others[start : start + chunk_size]
        if grp:
            pooled.append(sum(grp))
    reduced = [stacks[hero_idx], stacks[villain_idx], *pooled[:target_other_buckets]]
    return reduced, 0, 1, "cluster_exact_n10"


def _icm_with_cache(
    stacks: Sequence[float],
    payouts: tuple[float, ...],
    cache: dict[tuple[tuple[float, ...], tuple[float, ...]], list[float]],
) -> list[float]:
    key = (tuple(round(s, 3) for s in stacks), tuple(round(p, 4) for p in payouts))
    cached = cache.get(key)
    if cached is not None:
        return cached
    ev = calculate_malmuth_harville_icm([float(s) for s in stacks], list(payouts))
    if len(cache) < 4096:
        cache[key] = ev
    return ev


def _compute_pairwise_icm_state(
    hand: SanitizedHandRecord,
    cache: dict[tuple[tuple[float, ...], tuple[float, ...]], list[float]],
) -> dict[str, Any]:
    red_stacks, h_idx, v_idx, icm_mode = _reduce_stacks_deterministic(
        hand.stacks, hand.hero_idx, hand.primary_villain_idx
    )
    payouts = hand.payouts[: len(red_stacks)]
    base_icm = _icm_with_cache(red_stacks, payouts, cache)
    chip_evs = chip_ev_dollars(red_stacks, list(payouts))

    eff_stack = min(red_stacks[h_idx], red_stacks[v_idx])
    win_allin = list(red_stacks)
    win_allin[h_idx] += eff_stack
    win_allin[v_idx] = max(0.0, win_allin[v_idx] - eff_stack)
    ev_win_allin = _icm_with_cache(win_allin, payouts, cache)

    lose_allin = list(red_stacks)
    lose_allin[h_idx] = max(0.0, lose_allin[h_idx] - eff_stack)
    lose_allin[v_idx] += eff_stack
    ev_lose_allin = _icm_with_cache(lose_allin, payouts, cache)

    delta_win_h = max(1e-6, ev_win_allin[h_idx] - base_icm[h_idx])
    delta_lose_h = max(1e-6, base_icm[h_idx] - ev_lose_allin[h_idx])
    bf_hero = delta_lose_h / delta_win_h

    delta_win_v = max(1e-6, ev_lose_allin[v_idx] - base_icm[v_idx])
    delta_lose_v = max(1e-6, base_icm[v_idx] - ev_win_allin[v_idx])
    bf_villain = delta_lose_v / delta_win_v

    fgs_ev: float | None = None
    fgs_applied = False
    if 3 <= len(red_stacks) <= 4 and hand.big_blind > 0.0 and icm_mode == "exact_mh":
        btn_idx = hand.button_idx % len(red_stacks)
        fgs_vec = calculate_fgs_equity(
            red_stacks,
            list(payouts),
            depth=1,
            sb=hand.small_blind,
            bb=hand.big_blind,
            ante=hand.ante,
            button_idx=btn_idx,
        )
        fgs_ev = float(fgs_vec[h_idx])
        fgs_applied = True

    return {
        "red_stacks": red_stacks,
        "payouts": payouts,
        "h_idx": h_idx,
        "v_idx": v_idx,
        "icm_mode": icm_mode,
        "base_icm": base_icm,
        "chip_ev": float(chip_evs[h_idx]),
        "icm_ev": float(base_icm[h_idx]),
        "fgs_ev": fgs_ev,
        "fgs_applied": fgs_applied,
        "eff_stack": eff_stack,
        "bf_hero": bf_hero,
        "bf_villain": bf_villain,
    }


def _edge_shortstack_weight(stack_bb: float) -> float:
    if stack_bb <= 12.0:
        return 14.0
    if stack_bb <= 18.0:
        return 6.0
    return 0.0


def _decompose_axes(
    *,
    ev_loss_t: float,
    effective_hero_rp: float,
    risk_advantage_pp: float,
    rio_loss_t: float,
    bounty_ev_t: float,
    mdf_compression_pp: float,
    stack_bb: float,
    spr: float,
    active_players_in_pot: int,
    is_pko: bool,
) -> tuple[dict[str, float], dict[str, float], CausalAxis]:
    raw_weights = {
        CausalAxis.RISK_ADVANTAGE.value: max(0.0, abs(effective_hero_rp) * 0.8 + abs(risk_advantage_pp) * 0.6),
        CausalAxis.RIO_MULTIWAY.value: max(0.0, rio_loss_t * 18.0) if active_players_in_pot >= 3 else 0.0,
        CausalAxis.BOUNTY_OFFSET.value: max(0.0, bounty_ev_t * 4.5) if is_pko else 0.0,
        CausalAxis.EDGE_COLLAPSE.value: max(
            0.0,
            mdf_compression_pp * 0.55 + _edge_shortstack_weight(stack_bb) + (4.0 if spr <= 2.5 else 0.0),
        ),
    }
    total_w = sum(raw_weights.values())
    if total_w <= 1e-9:
        raw_weights[CausalAxis.RISK_ADVANTAGE.value] = 1.0
        total_w = 1.0

    pct_map = {k: round((v / total_w) * 100.0, 2) for k, v in raw_weights.items()}
    t_map = {k: round(ev_loss_t * (v / total_w), 4) for k, v in raw_weights.items()}
    primary_key = max(raw_weights, key=lambda k: raw_weights[k])
    return t_map, pct_map, CausalAxis(primary_key)


_IcmCache = dict[tuple[tuple[float, ...], tuple[float, ...]], list[float]]


def _icm_ev_hero_gains(
    red_stacks: list[float],
    payouts: tuple[float, ...],
    cache: _IcmCache,
    h_idx: int,
    v_idx: int,
    amount: float,
) -> float:
    stacks = list(red_stacks)
    stacks[h_idx] += amount
    stacks[v_idx] = max(0.0, stacks[v_idx] - amount)
    return _icm_with_cache(stacks, payouts, cache)[h_idx]


def _icm_ev_hero_loses(
    red_stacks: list[float],
    payouts: tuple[float, ...],
    cache: _IcmCache,
    h_idx: int,
    v_idx: int,
    amount: float,
) -> float:
    stacks = list(red_stacks)
    stacks[h_idx] = max(0.0, stacks[h_idx] - amount)
    stacks[v_idx] += amount
    return _icm_with_cache(stacks, payouts, cache)[h_idx]


def _resolve_bounty_context(
    hand: SanitizedHandRecord,
    rp_hero: float,
    equity_raw: float,
) -> tuple[float, bool, float, float]:
    """Eixo 3: Bounty Offset PKO (ativo apenas quando Hero cobre o vilao e ha bounty real).

    Retorna (villain_bounty, bounty_active, bounty_rp_offset, bounty_ev_t).
    """
    hero_covers = hand.stacks[hand.hero_idx] >= hand.stacks[hand.primary_villain_idx]
    villain_bounty = hand.bounties[hand.primary_villain_idx] if hand.primary_villain_idx < len(hand.bounties) else 0.0
    bounty_active = hand.is_pko and hero_covers and villain_bounty > 0.0
    bounty_rp_offset = (
        min(max(0.0, rp_hero), (villain_bounty / max(hand.buyin_usd, 1.0)) * 12.0) if bounty_active else 0.0
    )
    bounty_ev_t = equity_raw * (villain_bounty * 0.5) if bounty_active else 0.0
    return villain_bounty, bounty_active, bounty_rp_offset, bounty_ev_t


def _fold_ev_with_orbit(
    state: dict[str, Any],
    hand: SanitizedHandRecord,
    red_stacks: list[float],
    payouts: tuple[float, ...],
    cache: _IcmCache,
    h_idx: int,
    v_idx: int,
    icm_ev: float,
    stack_bb: float,
) -> float:
    """Fold paga o custo ja investido + atrito de orbita em stacks curtos (ou FGS quando disponivel)."""
    fold_loss = min(red_stacks[h_idx], max(0.0, hand.hero_invested_chips))
    fold_stacks = list(red_stacks)
    fold_stacks[h_idx] = max(0.0, fold_stacks[h_idx] - fold_loss)
    fold_stacks[v_idx] += fold_loss
    ev_fold_base = _icm_with_cache(fold_stacks, payouts, cache)[h_idx]
    if state["fgs_applied"] and state["fgs_ev"] is not None:
        orbit_drift_t = min(0.0, float(state["fgs_ev"]) - icm_ev)
    elif stack_bb < 15.0:
        orbit_cost = (hand.small_blind + hand.big_blind + hand.ante * hand.table_player_count) / max(
            2, hand.table_player_count
        )
        drift_stacks = list(fold_stacks)
        drift_stacks[h_idx] = max(0.0, drift_stacks[h_idx] - orbit_cost)
        drift_stacks[v_idx] += orbit_cost
        ev_drift = _icm_with_cache(drift_stacks, payouts, cache)[h_idx]
        orbit_drift_t = min(0.0, ev_drift - ev_fold_base) * (1.0 - stack_bb / 15.0)
    else:
        orbit_drift_t = 0.0
    return ev_fold_base + orbit_drift_t


def _build_causal_explanation(
    hand: SanitizedHandRecord,
    bf_hero: float,
    effective_hero_rp: float,
    rp_villain: float,
    optimal_action: str,
    ev_loss_t: float,
    ev_loss_pct_bi: float,
    mdf_compression_pp: float,
    rio_penalty_eq: float,
    bounty_ev_t: float,
    bounty_active: bool,
) -> str:
    if ev_loss_t <= 1e-4:
        return f"{hand.hero_action} alinhado a direcao otima deterministica (BF {bf_hero:.2f}, RP {effective_hero_rp:.1f}%)."
    bounty_note = f"; bounty EV +{bounty_ev_t:.2f} T$" if bounty_active else ""
    rio_note = (
        f"; penalidade RIO -{rio_penalty_eq * 100.0:.1f} p.p. ({hand.active_players_in_pot} jogadores)"
        if hand.active_players_in_pot >= 3
        else ""
    )
    return (
        f"BF {bf_hero:.2f} (RP Hero {effective_hero_rp:.1f}% vs Vilao {rp_villain:.1f}%) torna "
        f"{hand.hero_action} -{ev_loss_t:.2f} T$ (-{ev_loss_pct_bi:.1f}% BI) vs {optimal_action}; "
        f"compressao MDF {mdf_compression_pp:.1f} p.p.{rio_note}{bounty_note}."
    )


def _audit_single_hand(
    hand: SanitizedHandRecord,
    cache: dict[tuple[tuple[float, ...], tuple[float, ...]], list[float]],
) -> dict[str, Any]:
    state = _compute_pairwise_icm_state(hand, cache)
    red_stacks: list[float] = state["red_stacks"]
    payouts: tuple[float, ...] = state["payouts"]
    h_idx: int = state["h_idx"]
    v_idx: int = state["v_idx"]
    icm_ev: float = state["icm_ev"]
    eff_stack: float = state["eff_stack"]
    bf_hero: float = state["bf_hero"]
    bf_villain: float = state["bf_villain"]

    pot_odds_raw = hand.bet_to_call_chips / max(1e-6, hand.pot_chips + 2.0 * hand.bet_to_call_chips)
    pot_odds = min(0.5, max(0.05, pot_odds_raw))
    rp_hero = premio_de_risco_canonico(bf_hero, pot_odds)
    rp_villain = premio_de_risco_canonico(bf_villain, pot_odds)

    equity_raw, equity_source = _resolve_hand_equity(hand)
    _villain_bounty, bounty_active, bounty_rp_offset, bounty_ev_t = _resolve_bounty_context(hand, rp_hero, equity_raw)
    effective_hero_rp = max(0.0, rp_hero - bounty_rp_offset)
    risk_advantage_pp = rp_villain - effective_hero_rp

    # Eixo 2: RIO exponencial multiway.
    if hand.active_players_in_pot >= 3:
        k_opp = hand.active_players_in_pot - 1
        rio_penalty_eq = min(0.25, ((k_opp * k_opp - 1) * 0.025) * (1.0 + max(0.0, effective_hero_rp) / 30.0))
    else:
        rio_penalty_eq = 0.0
    effective_equity = max(0.01, min(0.99, equity_raw - rio_penalty_eq))

    # Eixo 4: Colapso de Edge / MDF (Janda-Vitoi) + atrito de orbita.
    defense = VitoiPerspectiveEngine.calculate_janda_vitoi_defense(
        hand.pot_chips,
        max(hand.bet_to_call_chips, hand.big_blind),
        max(1.0, bf_hero),
    )
    mdf_chipev = float(defense["mdf_chipev"])
    mdf_pmev = float(defense["mdf_pmev"])
    mdf_compression_pp = max(0.0, (mdf_chipev - mdf_pmev) * 100.0)
    stack_bb = hand.stacks[hand.hero_idx] / max(hand.big_blind, 1e-6)
    spr = eff_stack / max(hand.pot_chips, hand.big_blind)

    # Transicoes ICM reais para FOLD, CALL e RAISE_SHOVE.
    risk_call = min(eff_stack, max(hand.big_blind * 0.5, hand.bet_to_call_chips))
    pot_win_call = min(eff_stack, max(risk_call, hand.pot_chips * 0.65))
    ev_call_win = _icm_ev_hero_gains(red_stacks, payouts, cache, h_idx, v_idx, pot_win_call)
    ev_call_lose = _icm_ev_hero_loses(red_stacks, payouts, cache, h_idx, v_idx, risk_call)
    ev_fold_t = _fold_ev_with_orbit(state, hand, red_stacks, payouts, cache, h_idx, v_idx, icm_ev, stack_bb)

    rio_loss_t = max(0.0, (equity_raw - effective_equity) * max(0.0, ev_call_win - ev_call_lose))
    ev_call_t = (effective_equity * ev_call_win) + ((1.0 - effective_equity) * ev_call_lose) + bounty_ev_t

    # Raise/Shove: fold equity modulada pela pressao ICM sobre o vilao (reduzida multiway).
    base_fe = 0.16 + 0.012 * max(0.0, rp_villain) + (0.06 if risk_advantage_pp > 5.0 else 0.0)
    fold_equity = min(0.72, max(0.12, base_fe / max(1.0, (hand.active_players_in_pot - 1) * 0.75)))
    shove_win_pot = min(eff_stack, max(hand.pot_chips, hand.big_blind * 1.5))
    ev_shove_fold = _icm_ev_hero_gains(red_stacks, payouts, cache, h_idx, v_idx, shove_win_pot)
    ev_shove_win = _icm_ev_hero_gains(red_stacks, payouts, cache, h_idx, v_idx, eff_stack)
    ev_shove_lose = _icm_ev_hero_loses(red_stacks, payouts, cache, h_idx, v_idx, eff_stack)

    ev_shove_called = (effective_equity * ev_shove_win) + ((1.0 - effective_equity) * ev_shove_lose) + bounty_ev_t
    ev_raise_shove_t = (fold_equity * ev_shove_fold) + ((1.0 - fold_equity) * ev_shove_called)

    action_evs = {
        "FOLD": round(ev_fold_t, 4),
        "CALL": round(ev_call_t, 4),
        "RAISE_SHOVE": round(ev_raise_shove_t, 4),
    }
    optimal_action = max(action_evs, key=lambda act: action_evs[act])
    hero_ev = action_evs.get(hand.hero_action, action_evs["CALL"])
    ev_loss_t = round(max(0.0, action_evs[optimal_action] - hero_ev), 4)
    ev_loss_pct_bi = round((ev_loss_t / max(hand.buyin_usd, 0.01)) * 100.0, 2)

    axis_t, axis_pct, primary_axis = _decompose_axes(
        ev_loss_t=ev_loss_t,
        effective_hero_rp=effective_hero_rp,
        risk_advantage_pp=risk_advantage_pp,
        rio_loss_t=rio_loss_t,
        bounty_ev_t=bounty_ev_t,
        mdf_compression_pp=mdf_compression_pp,
        stack_bb=stack_bb,
        spr=spr,
        active_players_in_pot=hand.active_players_in_pot,
        is_pko=bounty_active,
    )

    explanation = _build_causal_explanation(
        hand=hand,
        bf_hero=bf_hero,
        effective_hero_rp=effective_hero_rp,
        rp_villain=rp_villain,
        optimal_action=optimal_action,
        ev_loss_t=ev_loss_t,
        ev_loss_pct_bi=ev_loss_pct_bi,
        mdf_compression_pp=mdf_compression_pp,
        rio_penalty_eq=rio_penalty_eq,
        bounty_ev_t=bounty_ev_t,
        bounty_active=bounty_active,
    )

    normalized_stacks = [
        {"seat_label": hand.seat_labels[i], "stack_bb": round(hand.stacks[i] / max(hand.big_blind, 1e-6), 2)}
        for i in range(min(len(hand.stacks), 9))
    ]
    # Convencao uniforme (Patch 04): ``pmev_t_dollars`` e sempre o EV pos-decisao
    # da acao otima deterministica (que ja incorpora o drift FGS d=1 no ramo FOLD);
    # ``fgs_ev_t_dollars`` preserva o valor pre-decisao do estado FGS d=1.
    pmev_ref = round(action_evs[optimal_action], 4)

    effective_seal = (
        IcmRegimeSeal.EXACT_FIELD_CLUSTER_N10.value
        if state["icm_mode"] == "cluster_exact_n10" and hand.regime_seal == IcmRegimeSeal.EXACT_ICM_STATE
        else hand.regime_seal.value
    )
    return {
        "hand_index": hand.hand_index,
        "source_format": hand.source_format.value,
        "regime_seal": effective_seal,
        "structure_id": hand.structure_id,
        "icm_approximation": state["icm_mode"],
        "fgs_applied": state["fgs_applied"],
        "hero_position": hand.hero_position,
        "villain_position": hand.villain_position,
        "hero_stack_bb": round(stack_bb, 2),
        "spr": round(spr, 2),
        "street": hand.street,
        "board": hand.board,
        "hero_cards": hand.hero_cards,
        "active_players_in_pot": hand.active_players_in_pot,
        "is_pko": hand.is_pko,
        "equity_source": equity_source,
        "raw_equity": round(equity_raw, 4),
        "effective_equity": round(effective_equity, 4),
        "chip_ev_t_dollars": round(state["chip_ev"], 4),
        "icm_ev_t_dollars": round(icm_ev, 4),
        "pmev_t_dollars": round(pmev_ref, 4),
        "fgs_ev_t_dollars": round(float(state["fgs_ev"]), 4) if state["fgs_ev"] is not None else None,
        "bubble_factor": round(bf_hero, 3),
        "hero_rp_pct": round(effective_hero_rp, 2),
        "villain_rp_pct": round(rp_villain, 2),
        "risk_advantage_pp": round(risk_advantage_pp, 2),
        "mdf_chipev_pct": round(mdf_chipev * 100.0, 2),
        "mdf_pmev_pct": round(mdf_pmev * 100.0, 2),
        "mdf_compression_pp": round(mdf_compression_pp, 2),
        "bounty_ev_t_dollars": round(bounty_ev_t, 4),
        "hero_action": hand.hero_action,
        "optimal_action": optimal_action,
        "action_evs_t_dollars": action_evs,
        "ev_loss_t_dollars": ev_loss_t,
        "ev_loss_pct_buyin": ev_loss_pct_bi,
        "primary_axis": primary_axis.value,
        "axis_loss_t_dollars": axis_t,
        "axis_weights_pct": axis_pct,
        "normalized_stacks": normalized_stacks,
        "causal_explanation": explanation,
    }


def audit_session(raw_text: str, *, max_hands: int = MAX_HANDS_PER_BATCH) -> dict[str, Any]:
    """Audita uma sessao inteira (PS/GG/HRC) em modo stateless Zero-PII."""
    t0 = time.perf_counter()
    batch = parse_hh_batch(raw_text, max_hands=max_hands)
    icm_cache: dict[tuple[tuple[float, ...], tuple[float, ...]], list[float]] = {}

    eligible_seals = (
        IcmRegimeSeal.EXACT_ICM_STATE,
        IcmRegimeSeal.EXACT_FIELD_CLUSTER_N10,
        IcmRegimeSeal.ASSUMED_PAYOUT_SCENARIO,
    )
    exact_hands = [h for h in batch.sanitized_hands if h.regime_seal == IcmRegimeSeal.EXACT_ICM_STATE]
    cluster_hands = [h for h in batch.sanitized_hands if h.regime_seal == IcmRegimeSeal.EXACT_FIELD_CLUSTER_N10]
    assumed_hands = [h for h in batch.sanitized_hands if h.regime_seal == IcmRegimeSeal.ASSUMED_PAYOUT_SCENARIO]
    partial_hands = [h for h in batch.sanitized_hands if h.regime_seal not in eligible_seals]

    eligible_hands = [h for h in batch.sanitized_hands if h.regime_seal in eligible_seals]
    audited = [_audit_single_hand(h, icm_cache) for h in eligible_hands]
    audited.sort(key=lambda item: (-item["ev_loss_t_dollars"], item["hand_index"]))
    top_leaks = audited[:10]

    axis_totals: dict[str, float] = {ax.value: 0.0 for ax in CausalAxis}
    axis_counts: dict[str, int] = {ax.value: 0 for ax in CausalAxis}
    for spot in audited:
        for k, val in spot["axis_loss_t_dollars"].items():
            axis_totals[k] = round(axis_totals[k] + val, 4)
        if spot["ev_loss_t_dollars"] > 1e-4:
            axis_counts[spot["primary_axis"]] += 1

    partial_reasons = Counter(h.exclusion_reason or "incomplete_field_or_payouts" for h in partial_hands)
    tempo_ms = round((time.perf_counter() - t0) * 1000.0, 2)

    total_ev_loss_t = round(sum(spot["ev_loss_t_dollars"] for spot in top_leaks), 4)
    total_ev_loss_pct_bi = round(sum(spot["ev_loss_pct_buyin"] for spot in top_leaks), 2)

    hash_payload = {
        "engine_version": ENGINE_VERSION,
        "sanitized_fingerprint": batch.sanitized_fingerprint,
        "top_leaks": [
            (s["hand_index"], s["ev_loss_t_dollars"], s["optimal_action"], s["primary_axis"]) for s in top_leaks
        ],
    }
    session_hash = hashlib.sha256(
        json.dumps(hash_payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()

    return {
        "engine_version": ENGINE_VERSION,
        "source_format": batch.source_format.value,
        "session_reproducibility_hash": session_hash,
        "zero_pii_verified": True,
        "funnel": {
            "maos_lidas": batch.total_hands_read,
            "maos_sanitizadas": len(batch.sanitized_hands),
            "maos_icm_exato": len(exact_hands),
            "maos_icm_cluster_n10": len(cluster_hands),
            "maos_cenario_assumido": len(assumed_hands),
            "maos_excluidas_field_parcial": len(partial_hands),
            "maos_excluidas_fora_escopo": batch.out_of_scope_excluded,
            "pii_tokens_redacted": batch.pii_tokens_redacted,
            "truncated_by_limit": batch.truncated_by_limit,
            "tempo_ms": tempo_ms,
        },
        "total_ev_loss_t_dollars": total_ev_loss_t,
        "total_ev_loss_pct_buyin": total_ev_loss_pct_bi,
        "axis_summary": {
            ax.value: {
                "ev_loss_t_dollars": axis_totals[ax.value],
                "spot_count": axis_counts[ax.value],
            }
            for ax in CausalAxis
        },
        "partial_field_notices": {
            "count": len(partial_hands),
            "seal": IcmRegimeSeal.PARTIAL_FIELD_ESTIMATE.value,
            "reasons": dict(partial_reasons),
            "note": (
                "Mesas parciais sem vetor global de stacks/premios nao sao exibidas como estado ICM exato."
                if partial_hands
                else ""
            ),
        },
        "out_of_scope_notices": {
            "count": batch.out_of_scope_excluded,
            "reasons": dict(batch.out_of_scope_reasons),
            "note": (
                "Maos fora do escopo Texas Hold'em No Limit MTT (Mystery Bounty, BB-ante ou outliers) foram bloqueadas."
                if batch.out_of_scope_excluded > 0
                else ""
            ),
        },
        "top_leaks": top_leaks,
    }


def generate_synthetic_demo_session(n_hands: int = 16) -> str:
    """Gera sessao sintetica anonima realista (STT 9-max exata + MTT parcial) para teste/benchmark."""
    _DEMO_RAISE_300_TO_600 = "raises 300 to 600"
    _DEMO_CALL_600 = "calls 600"
    if n_hands < 1:
        return ""
    blocks: list[str] = []
    # Mix de stacks que somam exatamente 13500 (9 x 1500, familia canonica ps-stt-9p-9.20-0.80).
    stack_templates: list[tuple[int, ...]] = [
        (4200, 3100, 2200, 1800, 1200, 1000),
        (5100, 3600, 2800, 2000),
        (6000, 4000, 3500),
        (4800, 3200, 2500, 1700, 1300),
    ]
    hand_templates = [
        ("As Td", _DEMO_RAISE_300_TO_600, _DEMO_CALL_600),
        ("Kd Qc", _DEMO_RAISE_300_TO_600, _DEMO_CALL_600),
        ("7c 2d", "raises 400 to 800", "calls 800"),
        ("Ah 9s", "raises 200 to 400", "folds"),
        ("Jc Td", _DEMO_RAISE_300_TO_600, _DEMO_CALL_600),
        ("Qs 8h", "raises 250 to 500", "calls 500"),
    ]
    for idx in range(1, n_hands + 1):
        # 1 em cada 8 maos e mesa parcial de MTT para exercitar exclusao honesta.
        if idx % 8 == 0:
            blocks.append(
                f"PokerStars Hand #{990000 + idx}: Tournament #880001, $20+$2 USD Hold'em No Limit - "
                f"Level VIII (200/400) - 2026/12/30 12:0{idx % 10}:00 ET\n"
                f"Table '880001 4' 9-max Seat #1 is the button\n"
                f"Seat 1: DemoVillainA (14,200 in chips)\n"
                f"Seat 3: DemoHero (8,400 in chips)\n"
                f"Seat 6: DemoVillainB (21,600 in chips)\n"
                f"DemoHero: posts small blind 200\n"
                f"DemoVillainB: posts big blind 400\n"
                f"*** HOLE CARDS ***\n"
                f"Dealt to DemoHero [Kh 9d]\n"
                f"DemoVillainA: raises 400 to 800\n"
                f"DemoHero: calls 600\n"
                f"DemoVillainB: folds\n"
                f"*** SUMMARY ***\n"
                f"Total pot 2,000 | Rake 0\n"
            )
            continue

        stacks = stack_templates[idx % len(stack_templates)]
        cards, v_act, h_act = hand_templates[idx % len(hand_templates)]
        seat_lines = "\n".join(
            f"Seat {i + 1}: {'DemoHero' if i == 1 else f'DemoVillain{i + 1}'} ({st} in chips)"
            for i, st in enumerate(stacks)
        )
        blocks.append(
            f"PokerStars Hand #{500000 + idx}: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - "
            f"Level VII (100/200) - 2026/12/30 11:{idx % 60:02d}:00 ET\n"
            f"Table '770001 1' 9-max Seat #1 is the button\n"
            f"{seat_lines}\n"
            f"DemoVillain1: posts the ante 25\n"
            f"DemoHero: posts the ante 25\n"
            f"DemoVillain3: posts the ante 25\n"
            f"DemoHero: posts small blind 100\n"
            f"DemoVillain3: posts big blind 200\n"
            f"*** HOLE CARDS ***\n"
            f"Dealt to DemoHero [{cards}]\n"
            f"DemoVillain1: {v_act}\n"
            f"DemoHero: {h_act}\n"
            f"DemoVillain3: {'calls 400' if idx % 3 == 0 else 'folds'}\n"
            f"*** SUMMARY ***\n"
            f"Total pot {1200 + (idx % 4) * 200} | Rake 0\n"
        )
    return "\n".join(blocks)
