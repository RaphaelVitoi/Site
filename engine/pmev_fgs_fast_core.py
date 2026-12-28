"""Kernels ICM fechados e expansao tensorial deep-stack para ``engine.pmev_fgs_fast``.

Modulo interno extraido de ``engine/pmev_fgs_fast.py`` (origem Dream-RSI
``smoke_agy_dream_focused/history/iter001/explore_b1/attempt_01``) para manter
cada arquivo coeso e abaixo do teto de 65.536 chars da alfandega Fleuma.
"""

from __future__ import annotations

from collections.abc import Sequence
from math import isfinite
from typing import Final

import numpy as np

VALID_FGS_DEPTHS: Final[frozenset[int]] = frozenset({0, 1, 2, 3})
_np_array = np.array
_np_dot = np.dot
_np_outer = np.outer
_np_add_outer = np.add.outer
_f64 = np.float64
_ERR_NEG: Final[str] = "stacks, payouts, blinds, ante e probabilidades devem ser finitos e nao negativos."

__all__ = [
    "VALID_FGS_DEPTHS",
    "_ERR_NEG",
    "_deep_3p_tuple",
    "_deep_4p_tuple",
    "_icm_3_ex_tuple",
    "_icm_3_tuple",
    "_icm_4_tuple",
    "_is_deep_3p",
    "_is_deep_4p",
    "_malmuth_harville_icm_fast",
    "_role_losses",
    "_extract_and_validate_vectors",
]


def _extract_and_validate_vectors(
    stacks: Sequence[float],
    payouts: Sequence[float],
) -> tuple[list[float], list[float]]:
    stacks_f: list[float] = []
    for v in stacks:
        fv = float(v)
        if not isfinite(fv) or fv < 0.0:
            raise ValueError(_ERR_NEG)
        stacks_f.append(fv)
    payouts_f: list[float] = []
    for v in payouts:
        fv = float(v)
        if not isfinite(fv) or fv < 0.0:
            raise ValueError(_ERR_NEG)
        payouts_f.append(fv)
    return stacks_f, payouts_f


def _icm_3_tuple(
    s0: float,
    s1: float,
    s2: float,
    p0: float,
    p1: float,
    p2: float,
) -> tuple[float, float, float]:
    """Closed-form Malmuth-Harville ICM for 3 players (0..2 busted)."""
    if s0 > 0.0 and s1 > 0.0 and s2 > 0.0:
        T = s0 + s1 + s2
        inv_t = 1.0 / T
        d0 = p0 - p2
        d1 = p1 - p2
        if d1 == 0.0:
            f = d0 * inv_t
            return (p2 + s0 * f, p2 + s1 * f, p2 + s2 * f)
        q0 = s0 / (s1 + s2)
        q1 = s1 / (s0 + s2)
        q2 = s2 / (s0 + s1)
        return (
            p2 + (s0 * inv_t) * (d0 + d1 * (q1 + q2)),
            p2 + (s1 * inv_t) * (d0 + d1 * (q0 + q2)),
            p2 + (s2 * inv_t) * (d0 + d1 * (q0 + q1)),
        )
    pos = (s0 > 0.0) + (s1 > 0.0) + (s2 > 0.0)
    if pos == 2:
        dp = p0 - p1
        if s0 == 0.0:
            inv_t = 1.0 / (s1 + s2)
            return (p2, p1 + dp * (s1 * inv_t), p1 + dp * (s2 * inv_t))
        if s1 == 0.0:
            inv_t = 1.0 / (s0 + s2)
            return (p1 + dp * (s0 * inv_t), p2, p1 + dp * (s2 * inv_t))
        inv_t = 1.0 / (s0 + s1)
        return (p1 + dp * (s0 * inv_t), p1 + dp * (s1 * inv_t), p2)
    tp = 0.5 * (p1 + p2)
    if s0 > 0.0:
        return (p0, tp, tp)
    if s1 > 0.0:
        return (tp, p0, tp)
    return (tp, tp, p0)


def _icm_3_ex_tuple(
    s0: float,
    s1: float,
    s2: float,
    p0: float,
    p1: float,
    p2: float,
    p_dead_2: float,
    p_dead_1: float,
) -> tuple[float, float, float]:
    """Exact ICM for 3 active seats with custom terminal tie prizes (for 3-in-4p)."""
    if s0 > 0.0 and s1 > 0.0 and s2 > 0.0:
        T = s0 + s1 + s2
        inv_t = 1.0 / T
        d0 = p0 - p2
        d1 = p1 - p2
        if d1 == 0.0:
            f = d0 * inv_t
            return (p2 + s0 * f, p2 + s1 * f, p2 + s2 * f)
        q0 = s0 / (s1 + s2)
        q1 = s1 / (s0 + s2)
        q2 = s2 / (s0 + s1)
        return (
            p2 + (s0 * inv_t) * (d0 + d1 * (q1 + q2)),
            p2 + (s1 * inv_t) * (d0 + d1 * (q0 + q2)),
            p2 + (s2 * inv_t) * (d0 + d1 * (q0 + q1)),
        )
    pos = (s0 > 0.0) + (s1 > 0.0) + (s2 > 0.0)
    if pos == 2:
        dp = p0 - p1
        if s0 == 0.0:
            inv_t = 1.0 / (s1 + s2)
            return (p_dead_2, p1 + dp * (s1 * inv_t), p1 + dp * (s2 * inv_t))
        if s1 == 0.0:
            inv_t = 1.0 / (s0 + s2)
            return (p1 + dp * (s0 * inv_t), p_dead_2, p1 + dp * (s2 * inv_t))
        inv_t = 1.0 / (s0 + s1)
        return (p1 + dp * (s0 * inv_t), p1 + dp * (s1 * inv_t), p_dead_2)
    if s0 > 0.0:
        return (p0, p_dead_1, p_dead_1)
    if s1 > 0.0:
        return (p_dead_1, p0, p_dead_1)
    return (p_dead_1, p_dead_1, p0)


def _icm_4_tuple(
    s0: float,
    s1: float,
    s2: float,
    s3: float,
    p0: float,
    p1: float,
    p2: float,
    p3: float,
) -> tuple[float, float, float, float]:
    """Closed-form Malmuth-Harville ICM for 4 players (0..3 busted)."""
    if s0 > 0.0 and s1 > 0.0 and s2 > 0.0 and s3 > 0.0:
        T = s0 + s1 + s2 + s3
        inv_t = 1.0 / T
        d0 = p0 - p3
        d1 = p1 - p3
        d2 = p2 - p3
        r0 = 1.0 / (s1 + s2 + s3)
        r1 = 1.0 / (s0 + s2 + s3)
        r2 = 1.0 / (s0 + s1 + s3)
        r3 = 1.0 / (s0 + s1 + s2)
        q0 = s0 * r0
        q1 = s1 * r1
        q2 = s2 * r2
        q3 = s3 * r3
        x0 = s0 * inv_t
        x1 = s1 * inv_t
        x2 = s2 * inv_t
        x3 = s3 * inv_t
        if d2 != 0.0:
            u01 = s0 + s1
            u02 = s0 + s2
            u03 = s0 + s3
            u12 = s1 + s2
            u13 = s1 + s3
            u23 = s2 + s3
            f01 = (s0 * q1 + s1 * q0) / u23
            f02 = (s0 * q2 + s2 * q0) / u13
            f03 = (s0 * q3 + s3 * q0) / u12
            f12 = (s1 * q2 + s2 * q1) / u03
            f13 = (s1 * q3 + s3 * q1) / u02
            f23 = (s2 * q3 + s3 * q2) / u01
            return (
                p3 + x0 * (d0 + d1 * (q1 + q2 + q3) + d2 * (f12 + f13 + f23)),
                p3 + x1 * (d0 + d1 * (q0 + q2 + q3) + d2 * (f02 + f03 + f23)),
                p3 + x2 * (d0 + d1 * (q0 + q1 + q3) + d2 * (f01 + f03 + f13)),
                p3 + x3 * (d0 + d1 * (q0 + q1 + q2) + d2 * (f01 + f02 + f12)),
            )
        return (
            p3 + x0 * (d0 + d1 * (q1 + q2 + q3)),
            p3 + x1 * (d0 + d1 * (q0 + q2 + q3)),
            p3 + x2 * (d0 + d1 * (q0 + q1 + q3)),
            p3 + x3 * (d0 + d1 * (q0 + q1 + q2)),
        )
    pos = (s0 > 0.0) + (s1 > 0.0) + (s2 > 0.0) + (s3 > 0.0)
    if pos == 3:
        if s0 == 0.0:
            e1, e2, e3 = _icm_3_tuple(s1, s2, s3, p0, p1, p2)
            return (p3, e1, e2, e3)
        if s1 == 0.0:
            e0, e2, e3 = _icm_3_tuple(s0, s2, s3, p0, p1, p2)
            return (e0, p3, e2, e3)
        if s2 == 0.0:
            e0, e1, e3 = _icm_3_tuple(s0, s1, s3, p0, p1, p2)
            return (e0, e1, p3, e3)
        e0, e1, e2 = _icm_3_tuple(s0, s1, s2, p0, p1, p2)
        return (e0, e1, e2, p3)
    if pos == 2:
        tp = 0.5 * (p2 + p3)
        dp = p0 - p1
        if s0 > 0.0:
            if s1 > 0.0:
                inv_t = 1.0 / (s0 + s1)
                return (p1 + dp * (s0 * inv_t), p1 + dp * (s1 * inv_t), tp, tp)
            if s2 > 0.0:
                inv_t = 1.0 / (s0 + s2)
                return (p1 + dp * (s0 * inv_t), tp, p1 + dp * (s2 * inv_t), tp)
            inv_t = 1.0 / (s0 + s3)
            return (p1 + dp * (s0 * inv_t), tp, tp, p1 + dp * (s3 * inv_t))
        if s1 > 0.0:
            if s2 > 0.0:
                inv_t = 1.0 / (s1 + s2)
                return (tp, p1 + dp * (s1 * inv_t), p1 + dp * (s2 * inv_t), tp)
            inv_t = 1.0 / (s1 + s3)
            return (tp, p1 + dp * (s1 * inv_t), tp, p1 + dp * (s3 * inv_t))
        inv_t = 1.0 / (s2 + s3)
        return (tp, tp, p1 + dp * (s2 * inv_t), p1 + dp * (s3 * inv_t))
    tp = (p1 + p2 + p3) / 3.0
    if s0 > 0.0:
        return (p0, tp, tp, tp)
    if s1 > 0.0:
        return (tp, p0, tp, tp)
    if s2 > 0.0:
        return (tp, tp, p0, tp)
    return (tp, tp, tp, p0)


def _malmuth_harville_icm_fast(stacks: list[float], payouts: list[float]) -> list[float]:
    n = len(stacks)
    ev = [0.0] * n
    if not n or not payouts or sum(stacks) <= 0.0:
        return ev
    m = len(payouts)
    if n == 3:
        return list(
            _icm_3_tuple(
                stacks[0],
                stacks[1],
                stacks[2],
                payouts[0],
                payouts[1] if m > 1 else 0.0,
                payouts[2] if m > 2 else 0.0,
            )
        )
    if n == 4:
        return list(
            _icm_4_tuple(
                stacks[0],
                stacks[1],
                stacks[2],
                stacks[3],
                payouts[0],
                payouts[1] if m > 1 else 0.0,
                payouts[2] if m > 2 else 0.0,
                payouts[3] if m > 3 else 0.0,
            )
        )
    active = [i for i, s in enumerate(stacks) if s > 0.0]
    k = len(active)
    prizes = payouts[:n]
    pm = len(prizes)
    if k < n and k < pm:
        terminal_prize = sum(prizes[k:]) / (n - k)
        for i in range(n):
            if stacks[i] == 0.0:
                ev[i] = terminal_prize
    if k == 1:
        ev[active[0]] = prizes[0] if pm > 0 else 0.0
        return ev
    if k == 2:
        a, b = active
        pa = prizes[0] if pm > 0 else 0.0
        pb = prizes[1] if pm > 1 else 0.0
        dp = pa - pb
        sa, sb_s = stacks[a], stacks[b]
        inv_t = 1.0 / (sa + sb_s)
        ev[a] = pb + dp * (sa * inv_t)
        ev[b] = pb + dp * (sb_s * inv_t)
        return ev
    states: dict[int, float] = {0: 1.0}
    for prize in prizes[:k]:
        next_states: dict[int, float] = {}
        for mask, prob in states.items():
            rem = [i for i in active if not (mask & (1 << i))]
            chips = 0.0
            for i in rem:
                chips += stacks[i]
            inv_c = prob / chips
            for i in rem:
                branch = stacks[i] * inv_c
                ev[i] += branch * prize
                nm = mask | (1 << i)
                next_states[nm] = next_states.get(nm, 0.0) + branch
        states = next_states
    return ev


def _role_losses(
    sb: float,
    bb: float,
    ante: float,
    p_pot: float,
    p_bvb: float,
    p_def: float,
    bvb_cap: float,
    def_cap: float,
) -> tuple[float, float, float, float]:
    """Exact maximum chip loss per role: (btn, sb, bb, utg)."""
    l_btn = ante if p_pot > 0.0 else 0.0
    if p_def > 0.0 and def_cap > l_btn:
        l_btn = def_cap
    l_sb = (ante + sb) if p_pot > 0.0 else 0.0
    if p_bvb > 0.0 and bvb_cap > l_sb:
        l_sb = bvb_cap
    l_bb = (ante + bb) if p_pot > 0.0 else 0.0
    if p_bvb > 0.0 and bvb_cap > l_bb:
        l_bb = bvb_cap
    if p_def > 0.0 and def_cap > l_bb:
        l_bb = def_cap
    l_utg = ante if p_pot > 0.0 else 0.0
    return l_btn, l_sb, l_bb, l_utg


def _is_deep_3p(
    s0: float,
    s1: float,
    s2: float,
    btn: int,
    depth: int,
    l_btn: float,
    l_sb: float,
    l_bb: float,
) -> bool:
    if btn == 0:
        r0, r1, r2 = s0, s1, s2
    elif btn == 1:
        r0, r1, r2 = s1, s2, s0
    else:
        r0, r1, r2 = s2, s0, s1
    if depth == 1:
        return r0 > l_btn and r1 > l_sb and r2 > l_bb
    if depth == 2:
        # Hand 0: (btn, sb, bb); Hand 1: (bb, btn, sb)
        return r0 > (l_btn + l_bb) and r1 > (l_sb + l_btn) and r2 > (l_bb + l_sb)
    tot = l_btn + l_sb + l_bb
    return r0 > tot and r1 > tot and r2 > tot


def _is_deep_4p(
    s0: float,
    s1: float,
    s2: float,
    s3: float,
    btn: int,
    depth: int,
    l_btn: float,
    l_sb: float,
    l_bb: float,
    l_utg: float,
) -> bool:
    if btn == 0:
        r0, r1, r2, r3 = s0, s1, s2, s3
    elif btn == 1:
        r0, r1, r2, r3 = s1, s2, s3, s0
    elif btn == 2:
        r0, r1, r2, r3 = s2, s3, s0, s1
    else:
        r0, r1, r2, r3 = s3, s0, s1, s2
    if depth == 1:
        return r0 > l_btn and r1 > l_sb and r2 > l_bb and r3 > l_utg
    if depth == 2:
        return r0 > (l_btn + l_utg) and r1 > (l_sb + l_btn) and r2 > (l_bb + l_sb) and r3 > (l_utg + l_bb)
    return (
        r0 > (l_btn + l_utg + l_bb)
        and r1 > (l_sb + l_btn + l_utg)
        and r2 > (l_bb + l_sb + l_btn)
        and r3 > (l_utg + l_bb + l_sb)
    )


def _canonical_hand_3p(
    sb: float,
    bb: float,
    ante: float,
    p_pot: float,
    p_bvb: float,
    p_def: float,
    bvb_cap: float,
    def_cap: float,
) -> tuple[list[float], list[float], list[float], list[float]]:
    w: list[float] = []
    d0: list[float] = []
    d1: list[float] = []
    d2: list[float] = []
    if p_pot > 0.0:
        if ante > 0.0:
            pot = 3.0 * ante + sb + bb
            sc = p_pot / pot
            c0 = ante
            c1 = ante + sb
            c2 = ante + bb
            w.extend((c0 * sc, c1 * sc, c2 * sc))
            d0.extend((pot - c0, -c0, -c0))
            d1.extend((-c1, pot - c1, -c1))
            d2.extend((-c2, -c2, pot - c2))
        else:
            pot = sb + bb
            if pot > 0.0:
                sc = p_pot / pot
                if sb > 0.0:
                    w.append(sb * sc)
                    d0.append(0.0)
                    d1.append(bb)
                    d2.append(-bb)
                if bb > 0.0:
                    w.append(bb * sc)
                    d0.append(0.0)
                    d1.append(-sb)
                    d2.append(sb)
            else:
                w.append(p_pot)
                d0.append(0.0)
                d1.append(0.0)
                d2.append(0.0)
    if p_bvb > 0.0:
        if bvb_cap > 0.0:
            hw = 0.5 * p_bvb
            w.extend((hw, hw))
            d0.extend((0.0, 0.0))
            d1.extend((bvb_cap, -bvb_cap))
            d2.extend((-bvb_cap, bvb_cap))
        else:
            w.append(p_bvb)
            d0.append(0.0)
            d1.append(0.0)
            d2.append(0.0)
    if p_def > 0.0:
        if def_cap > 0.0:
            hw = 0.5 * p_def
            w.extend((hw, hw))
            d0.extend((def_cap, -def_cap))
            d1.extend((0.0, 0.0))
            d2.extend((-def_cap, def_cap))
        else:
            w.append(p_def)
            d0.append(0.0)
            d1.append(0.0)
            d2.append(0.0)
    return w, d0, d1, d2


def _canonical_hand_4p(
    sb: float,
    bb: float,
    ante: float,
    p_pot: float,
    p_bvb: float,
    p_def: float,
    bvb_cap: float,
    def_cap: float,
) -> tuple[list[float], list[float], list[float], list[float], list[float]]:
    w: list[float] = []
    d0: list[float] = []
    d1: list[float] = []
    d2: list[float] = []
    d3: list[float] = []
    if p_pot > 0.0:
        if ante > 0.0:
            pot = 4.0 * ante + sb + bb
            sc = p_pot / pot
            c0 = ante
            c1 = ante + sb
            c2 = ante + bb
            c3 = ante
            w.extend((c0 * sc, c1 * sc, c2 * sc, c3 * sc))
            d0.extend((pot - c0, -c0, -c0, -c0))
            d1.extend((-c1, pot - c1, -c1, -c1))
            d2.extend((-c2, -c2, pot - c2, -c2))
            d3.extend((-c3, -c3, -c3, pot - c3))
        else:
            pot = sb + bb
            if pot > 0.0:
                sc = p_pot / pot
                if sb > 0.0:
                    w.append(sb * sc)
                    d0.append(0.0)
                    d1.append(bb)
                    d2.append(-bb)
                    d3.append(0.0)
                if bb > 0.0:
                    w.append(bb * sc)
                    d0.append(0.0)
                    d1.append(-sb)
                    d2.append(sb)
                    d3.append(0.0)
            else:
                w.append(p_pot)
                d0.append(0.0)
                d1.append(0.0)
                d2.append(0.0)
                d3.append(0.0)
    if p_bvb > 0.0:
        if bvb_cap > 0.0:
            hw = 0.5 * p_bvb
            w.extend((hw, hw))
            d0.extend((0.0, 0.0))
            d1.extend((bvb_cap, -bvb_cap))
            d2.extend((-bvb_cap, bvb_cap))
            d3.extend((0.0, 0.0))
        else:
            w.append(p_bvb)
            d0.append(0.0)
            d1.append(0.0)
            d2.append(0.0)
            d3.append(0.0)
    if p_def > 0.0:
        if def_cap > 0.0:
            hw = 0.5 * p_def
            w.extend((hw, hw))
            d0.extend((def_cap, -def_cap))
            d1.extend((0.0, 0.0))
            d2.extend((-def_cap, def_cap))
            d3.extend((0.0, 0.0))
        else:
            w.append(p_def)
            d0.append(0.0)
            d1.append(0.0)
            d2.append(0.0)
            d3.append(0.0)
    return w, d0, d1, d2, d3


def _deep_3p_tuple(
    bs0: float,
    bs1: float,
    bs2: float,
    p0: float,
    p1: float,
    p2: float,
    depth: int,
    btn: int,
    sb: float,
    bb: float,
    ante: float,
    p_pot: float,
    p_bvb: float,
    p_def: float,
    bvb_cap: float,
    def_cap: float,
) -> tuple[float, float, float]:
    if btn == 0:
        r0, r1, r2 = bs0, bs1, bs2
    elif btn == 1:
        r0, r1, r2 = bs1, bs2, bs0
    else:
        r0, r1, r2 = bs2, bs0, bs1

    T = r0 + r1 + r2
    inv_t = 1.0 / T
    w, d0, d1, d2 = _canonical_hand_3p(sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap)
    k = len(w)

    if depth == 1:
        ep2_0 = ep2_1 = 0.0
        for i in range(k):
            wi = w[i]
            s0 = r0 + d0[i]
            s1 = r1 + d1[i]
            s2 = r2 + d2[i]
            q0 = s0 / (s1 + s2)
            q1 = s1 / (s0 + s2)
            q2 = s2 / (s0 + s1)
            ep2_0 += wi * s0 * (q1 + q2)
            ep2_1 += wi * s1 * (q0 + q2)
    elif depth == 2:
        ep2_0 = ep2_1 = 0.0
        for i in range(k):
            wi = w[i]
            a0 = r0 + d0[i]
            a1 = r1 + d1[i]
            a2 = r2 + d2[i]
            for j in range(k):
                wij = wi * w[j]
                s0 = a0 + d2[j]
                s1 = a1 + d0[j]
                s2 = a2 + d1[j]
                q0 = s0 / (s1 + s2)
                q1 = s1 / (s0 + s2)
                q2 = s2 / (s0 + s1)
                ep2_0 += wij * s0 * (q1 + q2)
                ep2_1 += wij * s1 * (q0 + q2)
    else:
        # Single array conversion + separable 2D dot contraction (avoids BLAS @ overhead)
        arr = _np_array((w, d0, d1, d2), dtype=_f64)
        wa, a0_, a1_, a2_ = arr[0], arr[1], arr[2], arr[3]
        W01 = _np_outer(wa, wa).ravel()
        S0 = _np_add_outer(a0_, a2_).ravel()
        S1 = _np_add_outer(a1_, a0_).ravel()
        S2 = _np_add_outer(a2_, a1_).ravel()
        s0 = S0[:, None] + a1_
        s0 += r0
        s1 = S1[:, None] + a2_
        s1 += r1
        s2 = S2[:, None] + a0_
        s2 += r2
        q0 = s0 / (s1 + s2)
        q1 = s1 / (s0 + s2)
        q2 = s2 / (s0 + s1)
        ep2_0 = float(_np_dot(W01, (s0 * (q1 + q2)).dot(wa)))
        ep2_1 = float(_np_dot(W01, (s1 * (q0 + q2)).dot(wa)))

    d0i = (p0 - p2) * inv_t
    d1i = (p1 - p2) * inv_t
    e0 = p2 + d0i * r0 + d1i * ep2_0
    e1 = p2 + d0i * r1 + d1i * ep2_1
    e2 = (p0 + p1 + p2) - e0 - e1
    if btn == 0:
        return (e0, e1, e2)
    if btn == 1:
        return (e2, e0, e1)
    return (e1, e2, e0)


def _deep_4p_tuple(
    bs0: float,
    bs1: float,
    bs2: float,
    bs3: float,
    p0: float,
    p1: float,
    p2: float,
    p3: float,
    depth: int,
    btn: int,
    sb: float,
    bb: float,
    ante: float,
    p_pot: float,
    p_bvb: float,
    p_def: float,
    bvb_cap: float,
    def_cap: float,
) -> tuple[float, float, float, float]:
    if btn == 0:
        r0, r1, r2, r3 = bs0, bs1, bs2, bs3
    elif btn == 1:
        r0, r1, r2, r3 = bs1, bs2, bs3, bs0
    elif btn == 2:
        r0, r1, r2, r3 = bs2, bs3, bs0, bs1
    else:
        r0, r1, r2, r3 = bs3, bs0, bs1, bs2

    T = r0 + r1 + r2 + r3
    inv_t = 1.0 / T
    d1p = p1 - p3
    d2p = p2 - p3
    has_d2 = d2p != 0.0
    w, d0, d1, d2a, d3a = _canonical_hand_4p(sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap)
    k = len(w)

    if depth == 1:
        ep2_0 = ep2_1 = ep2_2 = 0.0
        ep3_0 = ep3_1 = ep3_2 = 0.0
        for i in range(k):
            wi = w[i]
            s0 = r0 + d0[i]
            s1 = r1 + d1[i]
            s2 = r2 + d2a[i]
            s3 = r3 + d3a[i]
            u01 = s0 + s1
            u23 = s2 + s3
            q0 = s0 / (s1 + u23)
            q1 = s1 / (s0 + u23)
            q2 = s2 / (u01 + s3)
            q3 = s3 / (u01 + s2)
            ws0 = wi * s0
            ws1 = wi * s1
            ws2 = wi * s2
            ep2_0 += ws0 * (q1 + q2 + q3)
            ep2_1 += ws1 * (q0 + q2 + q3)
            ep2_2 += ws2 * (q0 + q1 + q3)
            if has_d2:
                u02 = s0 + s2
                u03 = s0 + s3
                u12 = s1 + s2
                u13 = s1 + s3
                f01 = (s0 * q1 + s1 * q0) / u23
                f02 = (s0 * q2 + s2 * q0) / u13
                f03 = (s0 * q3 + s3 * q0) / u12
                f12 = (s1 * q2 + s2 * q1) / u03
                f13 = (s1 * q3 + s3 * q1) / u02
                f23 = (s2 * q3 + s3 * q2) / u01
                ep3_0 += ws0 * (f12 + f13 + f23)
                ep3_1 += ws1 * (f02 + f03 + f23)
                ep3_2 += ws2 * (f01 + f03 + f13)
        d0i = (p0 - p3) * inv_t
        d1i = d1p * inv_t
        d2i = d2p * inv_t
        e0 = p3 + d0i * r0 + d1i * ep2_0 + d2i * ep3_0
        e1 = p3 + d0i * r1 + d1i * ep2_1 + d2i * ep3_1
        e2 = p3 + d0i * r2 + d1i * ep2_2 + d2i * ep3_2
    elif depth == 2:
        ep2_0 = ep2_1 = ep2_2 = 0.0
        ep3_0 = ep3_1 = ep3_2 = 0.0
        for i in range(k):
            wi = w[i]
            a0 = r0 + d0[i]
            a1 = r1 + d1[i]
            a2 = r2 + d2a[i]
            a3 = r3 + d3a[i]
            for j in range(k):
                wij = wi * w[j]
                s0 = a0 + d3a[j]
                s1 = a1 + d0[j]
                s2 = a2 + d1[j]
                s3 = a3 + d2a[j]
                u01 = s0 + s1
                u23 = s2 + s3
                q0 = s0 / (s1 + u23)
                q1 = s1 / (s0 + u23)
                q2 = s2 / (u01 + s3)
                q3 = s3 / (u01 + s2)
                ws0 = wij * s0
                ws1 = wij * s1
                ws2 = wij * s2
                ep2_0 += ws0 * (q1 + q2 + q3)
                ep2_1 += ws1 * (q0 + q2 + q3)
                ep2_2 += ws2 * (q0 + q1 + q3)
                if has_d2:
                    u02 = s0 + s2
                    u03 = s0 + s3
                    u12 = s1 + s2
                    u13 = s1 + s3
                    f01 = (s0 * q1 + s1 * q0) / u23
                    f02 = (s0 * q2 + s2 * q0) / u13
                    f03 = (s0 * q3 + s3 * q0) / u12
                    f12 = (s1 * q2 + s2 * q1) / u03
                    f13 = (s1 * q3 + s3 * q1) / u02
                    f23 = (s2 * q3 + s3 * q2) / u01
                    ep3_0 += ws0 * (f12 + f13 + f23)
                    ep3_1 += ws1 * (f02 + f03 + f23)
                    ep3_2 += ws2 * (f01 + f03 + f13)
        d0i = (p0 - p3) * inv_t
        d1i = d1p * inv_t
        d2i = d2p * inv_t
        e0 = p3 + d0i * r0 + d1i * ep2_0 + d2i * ep3_0
        e1 = p3 + d0i * r1 + d1i * ep2_1 + d2i * ep3_1
        e2 = p3 + d0i * r2 + d1i * ep2_2 + d2i * ep3_2
    else:
        # Single array conversion + fused (d1*ep2 + d2*ep3) + separable 2D dot
        arr = _np_array((w, d0, d1, d2a, d3a), dtype=_f64)
        wa, a0_, a1_, a2_, a3_ = arr[0], arr[1], arr[2], arr[3], arr[4]
        W01 = _np_outer(wa, wa).ravel()
        S0 = _np_add_outer(a0_, a3_).ravel()
        S1 = _np_add_outer(a1_, a0_).ravel()
        S2 = _np_add_outer(a2_, a1_).ravel()
        S3 = _np_add_outer(a3_, a2_).ravel()
        s0 = S0[:, None] + a2_
        s0 += r0
        s1 = S1[:, None] + a3_
        s1 += r1
        s2 = S2[:, None] + a0_
        s2 += r2
        s3 = S3[:, None] + a1_
        s3 += r3
        u01 = s0 + s1
        u23 = s2 + s3
        q0 = s0 / (s1 + u23)
        q1 = s1 / (s0 + u23)
        q2 = s2 / (u01 + s3)
        q3 = s3 / (u01 + s2)
        d0i = (p0 - p3) * inv_t
        if has_d2:
            u02 = s0 + s2
            u03 = s0 + s3
            u12 = s1 + s2
            u13 = s1 + s3
            f01 = (s0 * q1 + s1 * q0) / u23
            f02 = (s0 * q2 + s2 * q0) / u13
            f03 = (s0 * q3 + s3 * q0) / u12
            f12 = (s1 * q2 + s2 * q1) / u03
            f13 = (s1 * q3 + s3 * q1) / u02
            f23 = (s2 * q3 + s3 * q2) / u01
            if abs(d1p) >= abs(d2p):
                alpha = d2p / d1p
                m0 = s0 * ((q1 + q2 + q3) + alpha * (f12 + f13 + f23))
                m1 = s1 * ((q0 + q2 + q3) + alpha * (f02 + f03 + f23))
                m2 = s2 * ((q0 + q1 + q3) + alpha * (f01 + f03 + f13))
                d1i = d1p * inv_t
                e0 = p3 + d0i * r0 + d1i * float(_np_dot(W01, m0.dot(wa)))
                e1 = p3 + d0i * r1 + d1i * float(_np_dot(W01, m1.dot(wa)))
                e2 = p3 + d0i * r2 + d1i * float(_np_dot(W01, m2.dot(wa)))
            else:
                beta = d1p / d2p
                m0 = s0 * (beta * (q1 + q2 + q3) + (f12 + f13 + f23))
                m1 = s1 * (beta * (q0 + q2 + q3) + (f02 + f03 + f23))
                m2 = s2 * (beta * (q0 + q1 + q3) + (f01 + f03 + f13))
                d2i = d2p * inv_t
                e0 = p3 + d0i * r0 + d2i * float(_np_dot(W01, m0.dot(wa)))
                e1 = p3 + d0i * r1 + d2i * float(_np_dot(W01, m1.dot(wa)))
                e2 = p3 + d0i * r2 + d2i * float(_np_dot(W01, m2.dot(wa)))
        else:
            d1i = d1p * inv_t
            e0 = p3 + d0i * r0 + d1i * float(_np_dot(W01, (s0 * (q1 + q2 + q3)).dot(wa)))
            e1 = p3 + d0i * r1 + d1i * float(_np_dot(W01, (s1 * (q0 + q2 + q3)).dot(wa)))
            e2 = p3 + d0i * r2 + d1i * float(_np_dot(W01, (s2 * (q0 + q1 + q3)).dot(wa)))

    e3 = (p0 + p1 + p2 + p3) - e0 - e1 - e2
    if btn == 0:
        return (e0, e1, e2, e3)
    if btn == 1:
        return (e3, e0, e1, e2)
    if btn == 2:
        return (e2, e3, e0, e1)
    return (e1, e2, e3, e0)
