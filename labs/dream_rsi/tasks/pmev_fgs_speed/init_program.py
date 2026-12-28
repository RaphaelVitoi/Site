"""Baseline autocontido de FGS 1-3 maos para o laboratorio offline Dream-RSI.

Replica a semantica exata de ``engine.pmev_fgs.calculate_fgs_equity`` e
``engine.icm_matrix.calculate_malmuth_harville_icm`` sem imports de ``engine.*``
e usando apenas memoizacao local por chamada (zero cache global entre chamadas).
"""

from __future__ import annotations

from collections.abc import Sequence
from math import isfinite
from typing import Final

FGS_DEPTH_UNIT: Final[str] = "hands_with_button_rotation"
VALID_FGS_DEPTHS: Final[frozenset[int]] = frozenset({0, 1, 2, 3})

# EVOLVE-BLOCK-START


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


def _distribute_prize_level(
    prize: float,
    states: dict[int, float],
    active: list[int],
    stacks: Sequence[float],
    ev: list[float],
) -> dict[int, float]:
    next_states: dict[int, float] = {}
    for mask, probability in states.items():
        remaining = [i for i in active if not mask & (1 << i)]
        chips = sum(stacks[i] for i in remaining)
        for i in remaining:
            branch = probability * stacks[i] / chips
            ev[i] += branch * prize
            next_mask = mask | (1 << i)
            next_states[next_mask] = next_states.get(next_mask, 0.0) + branch
    return next_states


def _malmuth_harville_icm(stacks: Sequence[float], payouts: Sequence[float]) -> tuple[float, ...]:
    n = len(stacks)
    ev = [0.0] * n
    if not n or not payouts or sum(stacks) <= 0.0:
        return tuple(ev)
    active = [i for i, stack in enumerate(stacks) if stack > 0.0]
    zeros = n - len(active)
    prizes = payouts[:n]
    if zeros:
        terminal_prize = sum(prizes[len(active) :]) / zeros
        for i, stack in enumerate(stacks):
            if stack == 0.0:
                ev[i] = terminal_prize

    states = {0: 1.0}
    for prize in prizes[: len(active)]:
        states = _distribute_prize_level(prize, states, active, stacks, ev)
    return tuple(ev)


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
    memo: dict[tuple[tuple[float, ...], int, int], tuple[float, ...]],
) -> tuple[float, ...]:
    key = (stacks, depth, button_idx)
    cached = memo.get(key)
    if cached is not None:
        return cached

    n = len(stacks)
    if depth == 0 or (sb == 0.0 and bb == 0.0 and ante == 0.0):
        result = _malmuth_harville_icm(stacks, payouts)
        memo[key] = result
        return result

    active = _active_positions(stacks, button_idx)
    if len(active) <= 1:
        result = _malmuth_harville_icm(stacks, payouts)
        memo[key] = result
        return result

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
            memo,
        )
        for i in range(n):
            ev[i] += weight * sub_ev[i]
    result = tuple(ev)
    memo[key] = result
    return result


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
    _validate_fgs_inputs(stacks, payouts, depth, sb, bb, ante, p_bvb_clash, p_bb_defend)
    n = len(stacks)
    if n == 0 or not payouts or sum(stacks) <= 0.0:
        return [0.0] * n
    stacks_t = tuple(float(s) for s in stacks)
    payouts_t = tuple(float(p) for p in payouts)
    if depth == 0:
        return list(_malmuth_harville_icm(stacks_t, payouts_t))
    memo: dict[tuple[tuple[float, ...], int, int], tuple[float, ...]] = {}
    return list(
        _fgs_recursive(
            stacks_t,
            payouts_t,
            depth,
            button_idx % n,
            float(sb),
            float(bb),
            float(ante),
            float(p_bvb_clash),
            float(p_bb_defend),
            memo,
        )
    )


# EVOLVE-BLOCK-END
