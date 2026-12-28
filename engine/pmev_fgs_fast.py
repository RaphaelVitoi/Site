"""Solver FGS acelerado (exato, sem aproximacao) promovido via Dream-RSI + Fleuma.

Origem:
    ``labs/dream_rsi/workspaces/smoke_agy_dream_focused/history/iter001/explore_b1/attempt_01/artifact/program.py``
    (15.04x speedup vs ``_fgs_recursive``, ``max_abs_err = 1.42e-14`` no evaluator;
    32/32 casos fora da grade ``<= 1.42e-14`` e 250/250 fuzz ``<= 1.21e-13``).

Exporta ``calculate_fgs_equity_fast`` com a mesma assinatura e semantica de
``engine.pmev_fgs.calculate_fgs_equity``. Kernels ICM fechados e deep-stack
residem em ``engine.pmev_fgs_fast_core``; o oraculo ``_fgs_recursive`` permanece
em ``engine/pmev_fgs.py`` para auditoria continua de paridade.
"""

from __future__ import annotations

from collections.abc import Sequence
from math import isfinite

from engine.pmev_fgs_fast_core import (
    _ERR_NEG,
    VALID_FGS_DEPTHS,
    _deep_3p_tuple,
    _deep_4p_tuple,
    _extract_and_validate_vectors,
    _icm_3_ex_tuple,
    _icm_3_tuple,
    _icm_4_tuple,
    _is_deep_3p,
    _is_deep_4p,
    _malmuth_harville_icm_fast,
    _role_losses,
)

__all__ = ["calculate_fgs_equity_fast"]


def _short_hu_tuple(
    sa: float,
    sb_s: float,
    pa: float,
    pb: float,
    p_out: float,
    p_tie: float,
    depth: int,
    sb: float,
    bb: float,
    ante: float,
    p_pot: float,
    p_bvb: float,
    p_def: float,
    bvb_cap: float,
    def_cap: float,
) -> tuple[float, float, float]:
    """Zero-allocation heads-up solver returning (ea, eb, e_busted). Seat a is SB/opener, seat b is BB."""
    if depth == 0 or pb == p_tie:
        inv_t = 1.0 / (sa + sb_s)
        dp = pa - pb
        return (pb + dp * (sa * inv_t), pb + dp * (sb_s * inv_t), p_out)
    # Safe deep heads-up martingale collapse (covers sb > bb too)
    max_loss = 0.0
    if p_pot > 0.0:
        max_loss = ante + (sb if sb > bb else bb)
    if p_bvb > 0.0 and bvb_cap > max_loss:
        max_loss = bvb_cap
    if p_def > 0.0 and def_cap > max_loss:
        max_loss = def_cap
    d_loss = depth * max_loss
    if sa > d_loss and sb_s > d_loss:
        inv_t = 1.0 / (sa + sb_s)
        dp = pa - pb
        return (pb + dp * (sa * inv_t), pb + dp * (sb_s * inv_t), p_out)

    ea = eb = eo = 0.0
    dn = depth - 1
    if p_pot > 0.0:
        fa = ante + sb
        ca = sa if sa < fa else fa
        fb = ante + bb
        cb = sb_s if sb_s < fb else fb
        pot = ca + cb
        if pot > 0.0:
            sc = p_pot / pot
            if ca > 0.0:
                w = ca * sc
                na, nb = sa + cb, sb_s - cb
                if nb <= 0.0:
                    ea += w * pa
                    eb += w * p_tie
                    eo += w * p_tie
                else:
                    sub_b, sub_a, sub_o = _short_hu_tuple(
                        nb, na, pa, pb, p_out, p_tie, dn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
                    )
                    ea += w * sub_a
                    eb += w * sub_b
                    eo += w * sub_o
            if cb > 0.0:
                w = cb * sc
                na, nb = sa - ca, sb_s + ca
                if na <= 0.0:
                    ea += w * p_tie
                    eb += w * pa
                    eo += w * p_tie
                else:
                    sub_b, sub_a, sub_o = _short_hu_tuple(
                        nb, na, pa, pb, p_out, p_tie, dn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
                    )
                    ea += w * sub_a
                    eb += w * sub_b
                    eo += w * sub_o
        else:
            sub_b, sub_a, sub_o = _short_hu_tuple(
                sb_s, sa, pa, pb, p_out, p_tie, dn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
            )
            ea += p_pot * sub_a
            eb += p_pot * sub_b
            eo += p_pot * sub_o

    for p_cl, cap in ((p_bvb, bvb_cap), (p_def, def_cap)):
        if p_cl > 0.0:
            eff = sa if sa < sb_s else sb_s
            if cap < eff:
                eff = cap
            if eff > 0.0:
                hw = 0.5 * p_cl
                na, nb = sa + eff, sb_s - eff
                if nb <= 0.0:
                    ea += hw * pa
                    eb += hw * p_tie
                    eo += hw * p_tie
                else:
                    sub_b, sub_a, sub_o = _short_hu_tuple(
                        nb, na, pa, pb, p_out, p_tie, dn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
                    )
                    ea += hw * sub_a
                    eb += hw * sub_b
                    eo += hw * sub_o
                na, nb = sa - eff, sb_s + eff
                if na <= 0.0:
                    ea += hw * p_tie
                    eb += hw * pa
                    eo += hw * p_tie
                else:
                    sub_b, sub_a, sub_o = _short_hu_tuple(
                        nb, na, pa, pb, p_out, p_tie, dn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
                    )
                    ea += hw * sub_a
                    eb += hw * sub_b
                    eo += hw * sub_o
            else:
                sub_b, sub_a, sub_o = _short_hu_tuple(
                    sb_s, sa, pa, pb, p_out, p_tie, dn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
                )
                ea += p_cl * sub_a
                eb += p_cl * sub_b
                eo += p_cl * sub_o
    return (ea, eb, eo)


def _short_3p_tuple(
    s0: float,
    s1: float,
    s2: float,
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
    l_btn: float,
    l_sb: float,
    l_bb: float,
) -> tuple[float, float, float]:
    """Zero-allocation register-based 3-player solver with inlined nd==0 leaves."""
    if depth == 0:
        return _icm_3_tuple(s0, s1, s2, p0, p1, p2)
    z0 = s0 <= 0.0
    z1 = s1 <= 0.0
    z2 = s2 <= 0.0
    if not (z0 or z1 or z2):
        if _is_deep_3p(s0, s1, s2, btn, depth, l_btn, l_sb, l_bb):
            return _deep_3p_tuple(
                s0, s1, s2, p0, p1, p2, depth, btn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
            )
        if btn == 0:
            r0, r1, r2 = s0, s1, s2
        elif btn == 1:
            r0, r1, r2 = s1, s2, s0
        else:
            r0, r1, r2 = s2, s0, s1
        e0 = e1 = e2 = 0.0
        dn = depth - 1
        leaf = dn == 0
        if p_pot > 0.0:
            c0 = r0 if r0 < ante else ante
            f1 = ante + sb
            c1 = r1 if r1 < f1 else f1
            f2 = ante + bb
            c2 = r2 if r2 < f2 else f2
            pot = c0 + c1 + c2
            if pot > 0.0:
                sc = p_pot / pot
                b0 = r0 - c0
                b1 = r1 - c1
                b2 = r2 - c2
                if c0 > 0.0:
                    w = c0 * sc
                    u0, u1, u2 = (
                        _icm_3_tuple(b0 + pot, b1, b2, p0, p1, p2)
                        if leaf
                        else _short_3p_tuple(
                            b0 + pot,
                            b1,
                            b2,
                            p0,
                            p1,
                            p2,
                            dn,
                            1,
                            sb,
                            bb,
                            ante,
                            p_pot,
                            p_bvb,
                            p_def,
                            bvb_cap,
                            def_cap,
                            l_btn,
                            l_sb,
                            l_bb,
                        )
                    )
                    e0 += w * u0
                    e1 += w * u1
                    e2 += w * u2
                if c1 > 0.0:
                    w = c1 * sc
                    u0, u1, u2 = (
                        _icm_3_tuple(b0, b1 + pot, b2, p0, p1, p2)
                        if leaf
                        else _short_3p_tuple(
                            b0,
                            b1 + pot,
                            b2,
                            p0,
                            p1,
                            p2,
                            dn,
                            1,
                            sb,
                            bb,
                            ante,
                            p_pot,
                            p_bvb,
                            p_def,
                            bvb_cap,
                            def_cap,
                            l_btn,
                            l_sb,
                            l_bb,
                        )
                    )
                    e0 += w * u0
                    e1 += w * u1
                    e2 += w * u2
                if c2 > 0.0:
                    w = c2 * sc
                    u0, u1, u2 = (
                        _icm_3_tuple(b0, b1, b2 + pot, p0, p1, p2)
                        if leaf
                        else _short_3p_tuple(
                            b0,
                            b1,
                            b2 + pot,
                            p0,
                            p1,
                            p2,
                            dn,
                            1,
                            sb,
                            bb,
                            ante,
                            p_pot,
                            p_bvb,
                            p_def,
                            bvb_cap,
                            def_cap,
                            l_btn,
                            l_sb,
                            l_bb,
                        )
                    )
                    e0 += w * u0
                    e1 += w * u1
                    e2 += w * u2
            else:
                u0, u1, u2 = (
                    _icm_3_tuple(r0, r1, r2, p0, p1, p2)
                    if leaf
                    else _short_3p_tuple(
                        r0,
                        r1,
                        r2,
                        p0,
                        p1,
                        p2,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += p_pot * u0
                e1 += p_pot * u1
                e2 += p_pot * u2
        if p_bvb > 0.0:
            eff = r1 if r1 < r2 else r2
            if bvb_cap < eff:
                eff = bvb_cap
            if eff > 0.0:
                hw = 0.5 * p_bvb
                u0, u1, u2 = (
                    _icm_3_tuple(r0, r1 + eff, r2 - eff, p0, p1, p2)
                    if leaf
                    else _short_3p_tuple(
                        r0,
                        r1 + eff,
                        r2 - eff,
                        p0,
                        p1,
                        p2,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += hw * u0
                e1 += hw * u1
                e2 += hw * u2
                u0, u1, u2 = (
                    _icm_3_tuple(r0, r1 - eff, r2 + eff, p0, p1, p2)
                    if leaf
                    else _short_3p_tuple(
                        r0,
                        r1 - eff,
                        r2 + eff,
                        p0,
                        p1,
                        p2,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += hw * u0
                e1 += hw * u1
                e2 += hw * u2
            else:
                u0, u1, u2 = (
                    _icm_3_tuple(r0, r1, r2, p0, p1, p2)
                    if leaf
                    else _short_3p_tuple(
                        r0,
                        r1,
                        r2,
                        p0,
                        p1,
                        p2,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += p_bvb * u0
                e1 += p_bvb * u1
                e2 += p_bvb * u2
        if p_def > 0.0:
            eff = r0 if r0 < r2 else r2
            if def_cap < eff:
                eff = def_cap
            if eff > 0.0:
                hw = 0.5 * p_def
                u0, u1, u2 = (
                    _icm_3_tuple(r0 + eff, r1, r2 - eff, p0, p1, p2)
                    if leaf
                    else _short_3p_tuple(
                        r0 + eff,
                        r1,
                        r2 - eff,
                        p0,
                        p1,
                        p2,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += hw * u0
                e1 += hw * u1
                e2 += hw * u2
                u0, u1, u2 = (
                    _icm_3_tuple(r0 - eff, r1, r2 + eff, p0, p1, p2)
                    if leaf
                    else _short_3p_tuple(
                        r0 - eff,
                        r1,
                        r2 + eff,
                        p0,
                        p1,
                        p2,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += hw * u0
                e1 += hw * u1
                e2 += hw * u2
            else:
                u0, u1, u2 = (
                    _icm_3_tuple(r0, r1, r2, p0, p1, p2)
                    if leaf
                    else _short_3p_tuple(
                        r0,
                        r1,
                        r2,
                        p0,
                        p1,
                        p2,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += p_def * u0
                e1 += p_def * u1
                e2 += p_def * u2
        if btn == 0:
            return (e0, e1, e2)
        if btn == 1:
            return (e2, e0, e1)
        return (e1, e2, e0)

    if z0 + z1 + z2 >= 2:
        tp = 0.5 * (p1 + p2)
        if not z0:
            return (p0, tp, tp)
        if not z1:
            return (tp, p0, tp)
        return (tp, tp, p0)
    p_tie = 0.5 * (p1 + p2)
    if z0:
        if btn == 2:
            e2, e1, e0 = _short_hu_tuple(
                s2, s1, p0, p1, p2, p_tie, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
            )
        else:
            e1, e2, e0 = _short_hu_tuple(
                s1, s2, p0, p1, p2, p_tie, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
            )
        return (e0, e1, e2)
    if z1:
        if btn == 0:
            e0, e2, e1 = _short_hu_tuple(
                s0, s2, p0, p1, p2, p_tie, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
            )
        else:
            e2, e0, e1 = _short_hu_tuple(
                s2, s0, p0, p1, p2, p_tie, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
            )
        return (e0, e1, e2)
    if btn == 1:
        e1, e0, e2 = _short_hu_tuple(
            s1, s0, p0, p1, p2, p_tie, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
        )
    else:
        e0, e1, e2 = _short_hu_tuple(
            s0, s1, p0, p1, p2, p_tie, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
        )
    return (e0, e1, e2)


def _short_3in4_tuple(
    s0: float,
    s1: float,
    s2: float,
    p0: float,
    p1: float,
    p2: float,
    p_dead_2: float,
    p_dead_1: float,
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
    l_btn: float,
    l_sb: float,
    l_bb: float,
) -> tuple[float, float, float]:
    """Exact 3-active-in-4p solver returning (e0, e1, e2); 4th busted seat is p_tot - e0 - e1 - e2.

    Uses _icm_3_ex_tuple at EVERY depth==0 leaf (including zero-pot and zero-eff branches).
    """
    if depth == 0:
        return _icm_3_ex_tuple(s0, s1, s2, p0, p1, p2, p_dead_2, p_dead_1)
    z0 = s0 <= 0.0
    z1 = s1 <= 0.0
    z2 = s2 <= 0.0
    if not (z0 or z1 or z2):
        if _is_deep_3p(s0, s1, s2, btn, depth, l_btn, l_sb, l_bb):
            return _deep_3p_tuple(
                s0, s1, s2, p0, p1, p2, depth, btn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
            )
        if btn == 0:
            r0, r1, r2 = s0, s1, s2
        elif btn == 1:
            r0, r1, r2 = s1, s2, s0
        else:
            r0, r1, r2 = s2, s0, s1
        e0 = e1 = e2 = 0.0
        dn = depth - 1
        leaf = dn == 0
        if p_pot > 0.0:
            c0 = r0 if r0 < ante else ante
            f1 = ante + sb
            c1 = r1 if r1 < f1 else f1
            f2 = ante + bb
            c2 = r2 if r2 < f2 else f2
            pot = c0 + c1 + c2
            if pot > 0.0:
                sc = p_pot / pot
                b0 = r0 - c0
                b1 = r1 - c1
                b2 = r2 - c2
                if c0 > 0.0:
                    w = c0 * sc
                    u0, u1, u2 = (
                        _icm_3_ex_tuple(b0 + pot, b1, b2, p0, p1, p2, p_dead_2, p_dead_1)
                        if leaf
                        else _short_3in4_tuple(
                            b0 + pot,
                            b1,
                            b2,
                            p0,
                            p1,
                            p2,
                            p_dead_2,
                            p_dead_1,
                            dn,
                            1,
                            sb,
                            bb,
                            ante,
                            p_pot,
                            p_bvb,
                            p_def,
                            bvb_cap,
                            def_cap,
                            l_btn,
                            l_sb,
                            l_bb,
                        )
                    )
                    e0 += w * u0
                    e1 += w * u1
                    e2 += w * u2
                if c1 > 0.0:
                    w = c1 * sc
                    u0, u1, u2 = (
                        _icm_3_ex_tuple(b0, b1 + pot, b2, p0, p1, p2, p_dead_2, p_dead_1)
                        if leaf
                        else _short_3in4_tuple(
                            b0,
                            b1 + pot,
                            b2,
                            p0,
                            p1,
                            p2,
                            p_dead_2,
                            p_dead_1,
                            dn,
                            1,
                            sb,
                            bb,
                            ante,
                            p_pot,
                            p_bvb,
                            p_def,
                            bvb_cap,
                            def_cap,
                            l_btn,
                            l_sb,
                            l_bb,
                        )
                    )
                    e0 += w * u0
                    e1 += w * u1
                    e2 += w * u2
                if c2 > 0.0:
                    w = c2 * sc
                    u0, u1, u2 = (
                        _icm_3_ex_tuple(b0, b1, b2 + pot, p0, p1, p2, p_dead_2, p_dead_1)
                        if leaf
                        else _short_3in4_tuple(
                            b0,
                            b1,
                            b2 + pot,
                            p0,
                            p1,
                            p2,
                            p_dead_2,
                            p_dead_1,
                            dn,
                            1,
                            sb,
                            bb,
                            ante,
                            p_pot,
                            p_bvb,
                            p_def,
                            bvb_cap,
                            def_cap,
                            l_btn,
                            l_sb,
                            l_bb,
                        )
                    )
                    e0 += w * u0
                    e1 += w * u1
                    e2 += w * u2
            else:
                u0, u1, u2 = (
                    _icm_3_ex_tuple(r0, r1, r2, p0, p1, p2, p_dead_2, p_dead_1)
                    if leaf
                    else _short_3in4_tuple(
                        r0,
                        r1,
                        r2,
                        p0,
                        p1,
                        p2,
                        p_dead_2,
                        p_dead_1,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += p_pot * u0
                e1 += p_pot * u1
                e2 += p_pot * u2
        if p_bvb > 0.0:
            eff = r1 if r1 < r2 else r2
            if bvb_cap < eff:
                eff = bvb_cap
            if eff > 0.0:
                hw = 0.5 * p_bvb
                u0, u1, u2 = (
                    _icm_3_ex_tuple(r0, r1 + eff, r2 - eff, p0, p1, p2, p_dead_2, p_dead_1)
                    if leaf
                    else _short_3in4_tuple(
                        r0,
                        r1 + eff,
                        r2 - eff,
                        p0,
                        p1,
                        p2,
                        p_dead_2,
                        p_dead_1,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += hw * u0
                e1 += hw * u1
                e2 += hw * u2
                u0, u1, u2 = (
                    _icm_3_ex_tuple(r0, r1 - eff, r2 + eff, p0, p1, p2, p_dead_2, p_dead_1)
                    if leaf
                    else _short_3in4_tuple(
                        r0,
                        r1 - eff,
                        r2 + eff,
                        p0,
                        p1,
                        p2,
                        p_dead_2,
                        p_dead_1,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += hw * u0
                e1 += hw * u1
                e2 += hw * u2
            else:
                u0, u1, u2 = (
                    _icm_3_ex_tuple(r0, r1, r2, p0, p1, p2, p_dead_2, p_dead_1)
                    if leaf
                    else _short_3in4_tuple(
                        r0,
                        r1,
                        r2,
                        p0,
                        p1,
                        p2,
                        p_dead_2,
                        p_dead_1,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += p_bvb * u0
                e1 += p_bvb * u1
                e2 += p_bvb * u2
        if p_def > 0.0:
            eff = r0 if r0 < r2 else r2
            if def_cap < eff:
                eff = def_cap
            if eff > 0.0:
                hw = 0.5 * p_def
                u0, u1, u2 = (
                    _icm_3_ex_tuple(r0 + eff, r1, r2 - eff, p0, p1, p2, p_dead_2, p_dead_1)
                    if leaf
                    else _short_3in4_tuple(
                        r0 + eff,
                        r1,
                        r2 - eff,
                        p0,
                        p1,
                        p2,
                        p_dead_2,
                        p_dead_1,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += hw * u0
                e1 += hw * u1
                e2 += hw * u2
                u0, u1, u2 = (
                    _icm_3_ex_tuple(r0 - eff, r1, r2 + eff, p0, p1, p2, p_dead_2, p_dead_1)
                    if leaf
                    else _short_3in4_tuple(
                        r0 - eff,
                        r1,
                        r2 + eff,
                        p0,
                        p1,
                        p2,
                        p_dead_2,
                        p_dead_1,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += hw * u0
                e1 += hw * u1
                e2 += hw * u2
            else:
                u0, u1, u2 = (
                    _icm_3_ex_tuple(r0, r1, r2, p0, p1, p2, p_dead_2, p_dead_1)
                    if leaf
                    else _short_3in4_tuple(
                        r0,
                        r1,
                        r2,
                        p0,
                        p1,
                        p2,
                        p_dead_2,
                        p_dead_1,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                    )
                )
                e0 += p_def * u0
                e1 += p_def * u1
                e2 += p_def * u2
        if btn == 0:
            return (e0, e1, e2)
        if btn == 1:
            return (e2, e0, e1)
        return (e1, e2, e0)

    if z0 + z1 + z2 >= 2:
        if not z0:
            return (p0, p_dead_1, p_dead_1)
        if not z1:
            return (p_dead_1, p0, p_dead_1)
        return (p_dead_1, p_dead_1, p0)
    # Exactly 2 active (and 1 already busted outside => 2 total dead at depth==0, 3 total dead if another busts)
    if z0:
        if btn == 2:
            e2, e1, e0 = _short_hu_tuple(
                s2, s1, p0, p1, p_dead_2, p_dead_1, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
            )
        else:
            e1, e2, e0 = _short_hu_tuple(
                s1, s2, p0, p1, p_dead_2, p_dead_1, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
            )
        return (e0, e1, e2)
    if z1:
        if btn == 0:
            e0, e2, e1 = _short_hu_tuple(
                s0, s2, p0, p1, p_dead_2, p_dead_1, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
            )
        else:
            e2, e0, e1 = _short_hu_tuple(
                s2, s0, p0, p1, p_dead_2, p_dead_1, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
            )
        return (e0, e1, e2)
    if btn == 1:
        e1, e0, e2 = _short_hu_tuple(
            s1, s0, p0, p1, p_dead_2, p_dead_1, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
        )
    else:
        e0, e1, e2 = _short_hu_tuple(
            s0, s1, p0, p1, p_dead_2, p_dead_1, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
        )
    return (e0, e1, e2)


def _short_4p_tuple(
    s0: float,
    s1: float,
    s2: float,
    s3: float,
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
    l_btn: float,
    l_sb: float,
    l_bb: float,
    l_utg: float,
) -> tuple[float, float, float, float]:
    """Zero-allocation register-based 4-player solver with inlined leaves and exact 3-in-4 reduction."""
    if depth == 0:
        return _icm_4_tuple(s0, s1, s2, s3, p0, p1, p2, p3)
    if s0 > 0.0 and s1 > 0.0 and s2 > 0.0 and s3 > 0.0:
        if _is_deep_4p(s0, s1, s2, s3, btn, depth, l_btn, l_sb, l_bb, l_utg):
            return _deep_4p_tuple(
                s0, s1, s2, s3, p0, p1, p2, p3, depth, btn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
            )
        if btn == 0:
            r0, r1, r2, r3 = s0, s1, s2, s3
        elif btn == 1:
            r0, r1, r2, r3 = s1, s2, s3, s0
        elif btn == 2:
            r0, r1, r2, r3 = s2, s3, s0, s1
        else:
            r0, r1, r2, r3 = s3, s0, s1, s2
        e0 = e1 = e2 = e3 = 0.0
        dn = depth - 1
        leaf = dn == 0
        if p_pot > 0.0:
            c0 = r0 if r0 < ante else ante
            f1 = ante + sb
            c1 = r1 if r1 < f1 else f1
            f2 = ante + bb
            c2 = r2 if r2 < f2 else f2
            c3 = r3 if r3 < ante else ante
            pot = c0 + c1 + c2 + c3
            if pot > 0.0:
                sc = p_pot / pot
                b0 = r0 - c0
                b1 = r1 - c1
                b2 = r2 - c2
                b3 = r3 - c3
                if c0 > 0.0:
                    w = c0 * sc
                    u0, u1, u2, u3 = (
                        _icm_4_tuple(b0 + pot, b1, b2, b3, p0, p1, p2, p3)
                        if leaf
                        else _short_4p_tuple(
                            b0 + pot,
                            b1,
                            b2,
                            b3,
                            p0,
                            p1,
                            p2,
                            p3,
                            dn,
                            1,
                            sb,
                            bb,
                            ante,
                            p_pot,
                            p_bvb,
                            p_def,
                            bvb_cap,
                            def_cap,
                            l_btn,
                            l_sb,
                            l_bb,
                            l_utg,
                        )
                    )
                    e0 += w * u0
                    e1 += w * u1
                    e2 += w * u2
                    e3 += w * u3
                if c1 > 0.0:
                    w = c1 * sc
                    u0, u1, u2, u3 = (
                        _icm_4_tuple(b0, b1 + pot, b2, b3, p0, p1, p2, p3)
                        if leaf
                        else _short_4p_tuple(
                            b0,
                            b1 + pot,
                            b2,
                            b3,
                            p0,
                            p1,
                            p2,
                            p3,
                            dn,
                            1,
                            sb,
                            bb,
                            ante,
                            p_pot,
                            p_bvb,
                            p_def,
                            bvb_cap,
                            def_cap,
                            l_btn,
                            l_sb,
                            l_bb,
                            l_utg,
                        )
                    )
                    e0 += w * u0
                    e1 += w * u1
                    e2 += w * u2
                    e3 += w * u3
                if c2 > 0.0:
                    w = c2 * sc
                    u0, u1, u2, u3 = (
                        _icm_4_tuple(b0, b1, b2 + pot, b3, p0, p1, p2, p3)
                        if leaf
                        else _short_4p_tuple(
                            b0,
                            b1,
                            b2 + pot,
                            b3,
                            p0,
                            p1,
                            p2,
                            p3,
                            dn,
                            1,
                            sb,
                            bb,
                            ante,
                            p_pot,
                            p_bvb,
                            p_def,
                            bvb_cap,
                            def_cap,
                            l_btn,
                            l_sb,
                            l_bb,
                            l_utg,
                        )
                    )
                    e0 += w * u0
                    e1 += w * u1
                    e2 += w * u2
                    e3 += w * u3
                if c3 > 0.0:
                    w = c3 * sc
                    u0, u1, u2, u3 = (
                        _icm_4_tuple(b0, b1, b2, b3 + pot, p0, p1, p2, p3)
                        if leaf
                        else _short_4p_tuple(
                            b0,
                            b1,
                            b2,
                            b3 + pot,
                            p0,
                            p1,
                            p2,
                            p3,
                            dn,
                            1,
                            sb,
                            bb,
                            ante,
                            p_pot,
                            p_bvb,
                            p_def,
                            bvb_cap,
                            def_cap,
                            l_btn,
                            l_sb,
                            l_bb,
                            l_utg,
                        )
                    )
                    e0 += w * u0
                    e1 += w * u1
                    e2 += w * u2
                    e3 += w * u3
            else:
                u0, u1, u2, u3 = (
                    _icm_4_tuple(r0, r1, r2, r3, p0, p1, p2, p3)
                    if leaf
                    else _short_4p_tuple(
                        r0,
                        r1,
                        r2,
                        r3,
                        p0,
                        p1,
                        p2,
                        p3,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                        l_utg,
                    )
                )
                e0 += p_pot * u0
                e1 += p_pot * u1
                e2 += p_pot * u2
                e3 += p_pot * u3
        if p_bvb > 0.0:
            eff = r1 if r1 < r2 else r2
            if bvb_cap < eff:
                eff = bvb_cap
            if eff > 0.0:
                hw = 0.5 * p_bvb
                u0, u1, u2, u3 = (
                    _icm_4_tuple(r0, r1 + eff, r2 - eff, r3, p0, p1, p2, p3)
                    if leaf
                    else _short_4p_tuple(
                        r0,
                        r1 + eff,
                        r2 - eff,
                        r3,
                        p0,
                        p1,
                        p2,
                        p3,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                        l_utg,
                    )
                )
                e0 += hw * u0
                e1 += hw * u1
                e2 += hw * u2
                e3 += hw * u3
                u0, u1, u2, u3 = (
                    _icm_4_tuple(r0, r1 - eff, r2 + eff, r3, p0, p1, p2, p3)
                    if leaf
                    else _short_4p_tuple(
                        r0,
                        r1 - eff,
                        r2 + eff,
                        r3,
                        p0,
                        p1,
                        p2,
                        p3,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                        l_utg,
                    )
                )
                e0 += hw * u0
                e1 += hw * u1
                e2 += hw * u2
                e3 += hw * u3
            else:
                u0, u1, u2, u3 = (
                    _icm_4_tuple(r0, r1, r2, r3, p0, p1, p2, p3)
                    if leaf
                    else _short_4p_tuple(
                        r0,
                        r1,
                        r2,
                        r3,
                        p0,
                        p1,
                        p2,
                        p3,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                        l_utg,
                    )
                )
                e0 += p_bvb * u0
                e1 += p_bvb * u1
                e2 += p_bvb * u2
                e3 += p_bvb * u3
        if p_def > 0.0:
            eff = r0 if r0 < r2 else r2
            if def_cap < eff:
                eff = def_cap
            if eff > 0.0:
                hw = 0.5 * p_def
                u0, u1, u2, u3 = (
                    _icm_4_tuple(r0 + eff, r1, r2 - eff, r3, p0, p1, p2, p3)
                    if leaf
                    else _short_4p_tuple(
                        r0 + eff,
                        r1,
                        r2 - eff,
                        r3,
                        p0,
                        p1,
                        p2,
                        p3,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                        l_utg,
                    )
                )
                e0 += hw * u0
                e1 += hw * u1
                e2 += hw * u2
                e3 += hw * u3
                u0, u1, u2, u3 = (
                    _icm_4_tuple(r0 - eff, r1, r2 + eff, r3, p0, p1, p2, p3)
                    if leaf
                    else _short_4p_tuple(
                        r0 - eff,
                        r1,
                        r2 + eff,
                        r3,
                        p0,
                        p1,
                        p2,
                        p3,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                        l_utg,
                    )
                )
                e0 += hw * u0
                e1 += hw * u1
                e2 += hw * u2
                e3 += hw * u3
            else:
                u0, u1, u2, u3 = (
                    _icm_4_tuple(r0, r1, r2, r3, p0, p1, p2, p3)
                    if leaf
                    else _short_4p_tuple(
                        r0,
                        r1,
                        r2,
                        r3,
                        p0,
                        p1,
                        p2,
                        p3,
                        dn,
                        1,
                        sb,
                        bb,
                        ante,
                        p_pot,
                        p_bvb,
                        p_def,
                        bvb_cap,
                        def_cap,
                        l_btn,
                        l_sb,
                        l_bb,
                        l_utg,
                    )
                )
                e0 += p_def * u0
                e1 += p_def * u1
                e2 += p_def * u2
                e3 += p_def * u3
        if btn == 0:
            return (e0, e1, e2, e3)
        if btn == 1:
            return (e3, e0, e1, e2)
        if btn == 2:
            return (e2, e3, e0, e1)
        return (e1, e2, e3, e0)

    # At least one busted player: exact zero-allocation reduction
    p_tot = p0 + p1 + p2 + p3
    pos = (s0 > 0.0) + (s1 > 0.0) + (s2 > 0.0) + (s3 > 0.0)
    if pos <= 1:
        return _icm_4_tuple(s0, s1, s2, s3, p0, p1, p2, p3)
    if pos == 3:
        p_dead_2 = 0.5 * (p2 + p3)
        p_dead_1 = (p1 + p2 + p3) / 3.0
        if s0 <= 0.0:
            nb = 0 if btn <= 1 else (1 if btn == 2 else 2)
            ra, rb, rc = _short_3in4_tuple(
                s1,
                s2,
                s3,
                p0,
                p1,
                p2,
                p_dead_2,
                p_dead_1,
                depth,
                nb,
                sb,
                bb,
                ante,
                p_pot,
                p_bvb,
                p_def,
                bvb_cap,
                def_cap,
                l_btn,
                l_sb,
                l_bb,
            )
            return (p_tot - ra - rb - rc, ra, rb, rc)
        if s1 <= 0.0:
            nb = 0 if btn == 0 else (1 if btn <= 2 else 2)
            ra, rb, rc = _short_3in4_tuple(
                s0,
                s2,
                s3,
                p0,
                p1,
                p2,
                p_dead_2,
                p_dead_1,
                depth,
                nb,
                sb,
                bb,
                ante,
                p_pot,
                p_bvb,
                p_def,
                bvb_cap,
                def_cap,
                l_btn,
                l_sb,
                l_bb,
            )
            return (ra, p_tot - ra - rb - rc, rb, rc)
        if s2 <= 0.0:
            nb = 0 if btn == 0 else (1 if btn == 1 else 2)
            ra, rb, rc = _short_3in4_tuple(
                s0,
                s1,
                s3,
                p0,
                p1,
                p2,
                p_dead_2,
                p_dead_1,
                depth,
                nb,
                sb,
                bb,
                ante,
                p_pot,
                p_bvb,
                p_def,
                bvb_cap,
                def_cap,
                l_btn,
                l_sb,
                l_bb,
            )
            return (ra, rb, p_tot - ra - rb - rc, rc)
        nb = btn if btn < 3 else 0
        ra, rb, rc = _short_3in4_tuple(
            s0,
            s1,
            s2,
            p0,
            p1,
            p2,
            p_dead_2,
            p_dead_1,
            depth,
            nb,
            sb,
            bb,
            ante,
            p_pot,
            p_bvb,
            p_def,
            bvb_cap,
            def_cap,
            l_btn,
            l_sb,
            l_bb,
        )
        return (ra, rb, rc, p_tot - ra - rb - rc)

    # pos == 2: heads-up with 2 already busted
    p_dead_2 = 0.5 * (p2 + p3)
    p_dead_1 = (p1 + p2 + p3) / 3.0
    st = (s0, s1, s2, s3)
    a0 = a1 = -1
    for off in range(4):
        idx = (btn + off) & 3
        if st[idx] > 0.0:
            if a0 == -1:
                a0 = idx
            else:
                a1 = idx
                break
    ra, rb, eo = _short_hu_tuple(
        st[a0], st[a1], p0, p1, p_dead_2, p_dead_1, depth, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap
    )
    out = [eo, eo, eo, eo]
    out[a0] = ra
    out[a1] = rb
    return (out[0], out[1], out[2], out[3])


def _fgs_general_recursive(
    stacks: list[float],
    payouts: list[float],
    depth: int,
    button_idx: int,
    sb: float,
    bb: float,
    ante: float,
    p_pot: float,
    p_bvb: float,
    p_def: float,
    bvb_cap: float,
    def_cap: float,
    n: int,
) -> list[float]:
    if depth == 0:
        return _malmuth_harville_icm_fast(stacks, payouts)
    start = button_idx % n
    active = [(start + off) % n for off in range(n) if stacks[(start + off) % n] > 0.0]
    k = len(active)
    if k <= 1:
        return _malmuth_harville_icm_fast(stacks, payouts)
    if k == 2:
        sb_seat = active[0]
        bb_seat = active[1]
        btn_seat = sb_seat
        next_btn = bb_seat
    else:
        btn_seat = active[0]
        sb_seat = active[1]
        bb_seat = active[2]
        next_btn = sb_seat
    ev = [0.0] * n
    d_next = depth - 1

    if p_pot > 0.0:
        posts = [0.0] * n
        pot = 0.0
        for idx in active:
            forced = ante
            if idx == sb_seat:
                forced += sb
            elif idx == bb_seat:
                forced += bb
            c = stacks[idx]
            if forced < c:
                c = forced
            posts[idx] = c
            pot += c
        if pot > 0.0:
            base_s = [stacks[i] - posts[i] for i in range(n)]
            scale = p_pot / pot
            for winner in active:
                c = posts[winner]
                if c <= 0.0:
                    continue
                nxt = base_s.copy()
                nxt[winner] += pot
                w = c * scale
                sub = _fgs_general_recursive(
                    nxt, payouts, d_next, next_btn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap, n
                )
                for i in range(n):
                    ev[i] += w * sub[i]
        else:
            sub = _fgs_general_recursive(
                stacks, payouts, d_next, next_btn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap, n
            )
            for i in range(n):
                ev[i] += p_pot * sub[i]

    if p_bvb > 0.0:
        eff_bvb = stacks[sb_seat]
        s_bb = stacks[bb_seat]
        if s_bb < eff_bvb:
            eff_bvb = s_bb
        if bvb_cap < eff_bvb:
            eff_bvb = bvb_cap
        if eff_bvb > 0.0:
            hw = 0.5 * p_bvb
            nxt = stacks.copy()
            nxt[sb_seat] += eff_bvb
            nxt[bb_seat] -= eff_bvb
            sub = _fgs_general_recursive(
                nxt, payouts, d_next, next_btn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap, n
            )
            for i in range(n):
                ev[i] += hw * sub[i]
            nxt = stacks.copy()
            nxt[sb_seat] -= eff_bvb
            nxt[bb_seat] += eff_bvb
            sub = _fgs_general_recursive(
                nxt, payouts, d_next, next_btn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap, n
            )
            for i in range(n):
                ev[i] += hw * sub[i]
        else:
            sub = _fgs_general_recursive(
                stacks, payouts, d_next, next_btn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap, n
            )
            for i in range(n):
                ev[i] += p_bvb * sub[i]

    if p_def > 0.0:
        eff_def = stacks[btn_seat]
        s_bb = stacks[bb_seat]
        if s_bb < eff_def:
            eff_def = s_bb
        if def_cap < eff_def:
            eff_def = def_cap
        if eff_def > 0.0:
            hw = 0.5 * p_def
            nxt = stacks.copy()
            nxt[btn_seat] += eff_def
            nxt[bb_seat] -= eff_def
            sub = _fgs_general_recursive(
                nxt, payouts, d_next, next_btn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap, n
            )
            for i in range(n):
                ev[i] += hw * sub[i]
            nxt = stacks.copy()
            nxt[btn_seat] -= eff_def
            nxt[bb_seat] += eff_def
            sub = _fgs_general_recursive(
                nxt, payouts, d_next, next_btn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap, n
            )
            for i in range(n):
                ev[i] += hw * sub[i]
        else:
            sub = _fgs_general_recursive(
                stacks, payouts, d_next, next_btn, sb, bb, ante, p_pot, p_bvb, p_def, bvb_cap, def_cap, n
            )
            for i in range(n):
                ev[i] += p_def * sub[i]
    return ev


def calculate_fgs_equity_fast(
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
    if depth not in VALID_FGS_DEPTHS:
        raise ValueError(f"depth invalido ({depth}); valores suportados: {sorted(VALID_FGS_DEPTHS)}.")
    sb_f = float(sb)
    bb_f = float(bb)
    ante_f = float(ante)
    p_bvb_f = float(p_bvb_clash)
    p_def_f = float(p_bb_defend)
    if (
        not isfinite(sb_f)
        or sb_f < 0.0
        or not isfinite(bb_f)
        or bb_f < 0.0
        or not isfinite(ante_f)
        or ante_f < 0.0
        or not isfinite(p_bvb_f)
        or p_bvb_f < 0.0
        or not isfinite(p_def_f)
        or p_def_f < 0.0
    ):
        raise ValueError(_ERR_NEG)
    if p_bvb_f + p_def_f > 1.0 + 1e-12:
        raise ValueError("p_bvb_clash + p_bb_defend nao pode exceder 1.0.")

    n = len(stacks)
    m = len(payouts)

    if n == 3:
        s0 = float(stacks[0])
        s1 = float(stacks[1])
        s2 = float(stacks[2])
        if not isfinite(s0) or s0 < 0.0 or not isfinite(s1) or s1 < 0.0 or not isfinite(s2) or s2 < 0.0:
            raise ValueError(_ERR_NEG)
        for v in payouts:
            fv = float(v)
            if not isfinite(fv) or fv < 0.0:
                raise ValueError(_ERR_NEG)
        if m == 0:
            return [0.0, 0.0, 0.0]
        total = s0 + s1 + s2
        if total <= 0.0:
            return [0.0, 0.0, 0.0]
        p0 = float(payouts[0])
        p1 = float(payouts[1]) if m > 1 else 0.0
        p2 = float(payouts[2]) if m > 2 else 0.0
        if p1 == p2:
            if p0 == p2:
                return [p2, p2, p2]
            scale = (p0 - p2) / total
            return [
                p2 + s0 * scale if s0 > 0.0 else p2,
                p2 + s1 * scale if s1 > 0.0 else p2,
                p2 + s2 * scale if s2 > 0.0 else p2,
            ]
        if depth == 0 or (sb_f == 0.0 and bb_f == 0.0 and ante_f == 0.0):
            return list(_icm_3_tuple(s0, s1, s2, p0, p1, p2))
        p_pot = 1.0 - p_bvb_f - p_def_f
        if p_pot < 0.0:
            p_pot = 0.0
        bvb_cap = sb_f + bb_f
        t_bvb = 2.5 * bb_f
        if t_bvb > bvb_cap:
            bvb_cap = t_bvb
        def_cap = 3.0 * bb_f
        l_btn, l_sb, l_bb, _ = _role_losses(sb_f, bb_f, ante_f, p_pot, p_bvb_f, p_def_f, bvb_cap, def_cap)
        return list(
            _short_3p_tuple(
                s0,
                s1,
                s2,
                p0,
                p1,
                p2,
                depth,
                button_idx % 3,
                sb_f,
                bb_f,
                ante_f,
                p_pot,
                p_bvb_f,
                p_def_f,
                bvb_cap,
                def_cap,
                l_btn,
                l_sb,
                l_bb,
            )
        )

    if n == 4:
        s0 = float(stacks[0])
        s1 = float(stacks[1])
        s2 = float(stacks[2])
        s3 = float(stacks[3])
        if (
            not isfinite(s0)
            or s0 < 0.0
            or not isfinite(s1)
            or s1 < 0.0
            or not isfinite(s2)
            or s2 < 0.0
            or not isfinite(s3)
            or s3 < 0.0
        ):
            raise ValueError(_ERR_NEG)
        for v in payouts:
            fv = float(v)
            if not isfinite(fv) or fv < 0.0:
                raise ValueError(_ERR_NEG)
        if m == 0:
            return [0.0, 0.0, 0.0, 0.0]
        total = s0 + s1 + s2 + s3
        if total <= 0.0:
            return [0.0, 0.0, 0.0, 0.0]
        p0 = float(payouts[0])
        p1 = float(payouts[1]) if m > 1 else 0.0
        p2 = float(payouts[2]) if m > 2 else 0.0
        p3 = float(payouts[3]) if m > 3 else 0.0
        if p1 == p3 and p2 == p3:
            if p0 == p3:
                return [p3, p3, p3, p3]
            scale = (p0 - p3) / total
            return [
                p3 + s0 * scale if s0 > 0.0 else p3,
                p3 + s1 * scale if s1 > 0.0 else p3,
                p3 + s2 * scale if s2 > 0.0 else p3,
                p3 + s3 * scale if s3 > 0.0 else p3,
            ]
        if depth == 0 or (sb_f == 0.0 and bb_f == 0.0 and ante_f == 0.0):
            return list(_icm_4_tuple(s0, s1, s2, s3, p0, p1, p2, p3))
        p_pot = 1.0 - p_bvb_f - p_def_f
        if p_pot < 0.0:
            p_pot = 0.0
        bvb_cap = sb_f + bb_f
        t_bvb = 2.5 * bb_f
        if t_bvb > bvb_cap:
            bvb_cap = t_bvb
        def_cap = 3.0 * bb_f
        l_btn, l_sb, l_bb, l_utg = _role_losses(sb_f, bb_f, ante_f, p_pot, p_bvb_f, p_def_f, bvb_cap, def_cap)
        return list(
            _short_4p_tuple(
                s0,
                s1,
                s2,
                s3,
                p0,
                p1,
                p2,
                p3,
                depth,
                button_idx & 3,
                sb_f,
                bb_f,
                ante_f,
                p_pot,
                p_bvb_f,
                p_def_f,
                bvb_cap,
                def_cap,
                l_btn,
                l_sb,
                l_bb,
                l_utg,
            )
        )

    stacks_f, payouts_f = _extract_and_validate_vectors(stacks, payouts)
    if n == 0 or m == 0:
        return [0.0] * n
    total = sum(stacks_f)
    if total <= 0.0:
        return [0.0] * n
    if n == 1:
        return [payouts_f[0]]
    p0 = payouts_f[0]
    p_tail = payouts_f[1] if m > 1 else 0.0
    equal_tail = True
    for idx in range(2, n):
        pv = payouts_f[idx] if idx < m else 0.0
        if pv != p_tail:
            equal_tail = False
            break
    if equal_tail:
        if p0 == p_tail:
            return [p_tail] * n
        scale = (p0 - p_tail) / total
        return [p_tail + s * scale if s > 0.0 else p_tail for s in stacks_f]
    if depth == 0 or (sb_f == 0.0 and bb_f == 0.0 and ante_f == 0.0):
        return _malmuth_harville_icm_fast(stacks_f, payouts_f)
    p_pot = 1.0 - p_bvb_f - p_def_f
    if p_pot < 0.0:
        p_pot = 0.0
    bvb_cap = max(sb_f + bb_f, 2.5 * bb_f)
    def_cap = 3.0 * bb_f
    return _fgs_general_recursive(
        stacks_f, payouts_f, depth, button_idx % n, sb_f, bb_f, ante_f, p_pot, p_bvb_f, p_def_f, bvb_cap, def_cap, n
    )
