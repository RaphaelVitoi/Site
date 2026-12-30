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
from typing import Final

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
    _TableParams,
)

__all__ = ["calculate_fgs_equity_fast"]

_BTN_MAP_3IN4: Final[tuple[tuple[int, ...], ...]] = (
    (0, 0, 1, 2),
    (0, 1, 1, 2),
    (0, 1, 2, 2),
    (0, 1, 2, 0),
)


def _rot3_in(s0: float, s1: float, s2: float, btn: int) -> tuple[float, float, float]:
    if btn == 0:
        return (s0, s1, s2)
    if btn == 1:
        return (s1, s2, s0)
    return (s2, s0, s1)


def _rot3_out(e0: float, e1: float, e2: float, btn: int) -> tuple[float, float, float]:
    if btn == 0:
        return (e0, e1, e2)
    if btn == 1:
        return (e2, e0, e1)
    return (e1, e2, e0)


def _rot4_in(s0: float, s1: float, s2: float, s3: float, btn: int) -> tuple[float, float, float, float]:
    if btn == 0:
        return (s0, s1, s2, s3)
    if btn == 1:
        return (s1, s2, s3, s0)
    if btn == 2:
        return (s2, s3, s0, s1)
    return (s3, s0, s1, s2)


def _rot4_out(e0: float, e1: float, e2: float, e3: float, btn: int) -> tuple[float, float, float, float]:
    if btn == 0:
        return (e0, e1, e2, e3)
    if btn == 1:
        return (e3, e0, e1, e2)
    if btn == 2:
        return (e2, e3, e0, e1)
    return (e1, e2, e3, e0)


def _hu_branch(
    na: float,
    nb: float,
    pa: float,
    pb: float,
    p_out: float,
    p_tie: float,
    dn: int,
    cfg: _TableParams,
) -> tuple[float, float, float]:
    if nb <= 0.0:
        return (pa, p_tie, p_tie)
    if na <= 0.0:
        return (p_tie, pa, p_tie)
    sub_b, sub_a, sub_o = _short_hu_tuple(nb, na, pa, pb, p_out, p_tie, dn, cfg)
    return (sub_a, sub_b, sub_o)


def _hu_step_pot(
    sa: float,
    sb_s: float,
    p: tuple[float, float, float, float],
    dn: int,
    cfg: _TableParams,
) -> tuple[float, float, float]:
    pa, pb, p_out, p_tie = p
    fa = cfg.ante + cfg.sb
    ca = sa if sa < fa else fa
    fb = cfg.ante + cfg.bb
    cb = sb_s if sb_s < fb else fb
    pot = ca + cb
    if pot <= 0.0:
        sub_b, sub_a, sub_o = _short_hu_tuple(sb_s, sa, pa, pb, p_out, p_tie, dn, cfg)
        return (cfg.p_pot * sub_a, cfg.p_pot * sub_b, cfg.p_pot * sub_o)
    sc = cfg.p_pot / pot
    ea = eb = eo = 0.0
    if ca > 0.0:
        w = ca * sc
        ua, ub, uo = _hu_branch(sa + cb, sb_s - cb, pa, pb, p_out, p_tie, dn, cfg)
        ea += w * ua
        eb += w * ub
        eo += w * uo
    if cb > 0.0:
        w = cb * sc
        ua, ub, uo = _hu_branch(sa - ca, sb_s + ca, pa, pb, p_out, p_tie, dn, cfg)
        ea += w * ua
        eb += w * ub
        eo += w * uo
    return (ea, eb, eo)


def _hu_step_clash(
    sa: float,
    sb_s: float,
    p: tuple[float, float, float, float],
    dn: int,
    cfg: _TableParams,
    p_cl: float,
    cap: float,
) -> tuple[float, float, float]:
    pa, pb, p_out, p_tie = p
    eff = sa if sa < sb_s else sb_s
    if cap < eff:
        eff = cap
    if eff <= 0.0:
        sub_b, sub_a, sub_o = _short_hu_tuple(sb_s, sa, pa, pb, p_out, p_tie, dn, cfg)
        return (p_cl * sub_a, p_cl * sub_b, p_cl * sub_o)
    hw = 0.5 * p_cl
    u1a, u1b, u1o = _hu_branch(sa + eff, sb_s - eff, pa, pb, p_out, p_tie, dn, cfg)
    u2a, u2b, u2o = _hu_branch(sa - eff, sb_s + eff, pa, pb, p_out, p_tie, dn, cfg)
    return (hw * (u1a + u2a), hw * (u1b + u2b), hw * (u1o + u2o))


def _short_hu_tuple(
    sa: float,
    sb_s: float,
    pa: float,
    pb: float,
    p_out: float,
    p_tie: float,
    depth: int,
    cfg: _TableParams,
) -> tuple[float, float, float]:
    """Zero-allocation heads-up solver returning (ea, eb, e_busted). Seat a is SB/opener, seat b is BB."""
    if depth == 0 or abs(pb - p_tie) <= 0.0:
        inv_t = 1.0 / (sa + sb_s)
        dp = pa - pb
        return (pb + dp * (sa * inv_t), pb + dp * (sb_s * inv_t), p_out)
    max_loss = 0.0
    if cfg.p_pot > 0.0:
        max_loss = cfg.ante + (cfg.sb if cfg.sb > cfg.bb else cfg.bb)
    if cfg.p_bvb > 0.0 and cfg.bvb_cap > max_loss:
        max_loss = cfg.bvb_cap
    if cfg.p_def > 0.0 and cfg.def_cap > max_loss:
        max_loss = cfg.def_cap
    d_loss = depth * max_loss
    if sa > d_loss and sb_s > d_loss:
        inv_t = 1.0 / (sa + sb_s)
        dp = pa - pb
        return (pb + dp * (sa * inv_t), pb + dp * (sb_s * inv_t), p_out)

    p = (pa, pb, p_out, p_tie)
    dn = depth - 1
    ea = eb = eo = 0.0
    if cfg.p_pot > 0.0:
        da, db, do = _hu_step_pot(sa, sb_s, p, dn, cfg)
        ea += da
        eb += db
        eo += do
    if cfg.p_bvb > 0.0:
        da, db, do = _hu_step_clash(sa, sb_s, p, dn, cfg, cfg.p_bvb, cfg.bvb_cap)
        ea += da
        eb += db
        eo += do
    if cfg.p_def > 0.0:
        da, db, do = _hu_step_clash(sa, sb_s, p, dn, cfg, cfg.p_def, cfg.def_cap)
        ea += da
        eb += db
        eo += do
    return (ea, eb, eo)


def _eval_3p_child(
    s0: float,
    s1: float,
    s2: float,
    prizes: tuple[float, float, float],
    dn: int,
    cfg: _TableParams,
) -> tuple[float, float, float]:
    p0, p1, p2 = prizes
    if dn == 0:
        return _icm_3_tuple(s0, s1, s2, p0, p1, p2)
    return _short_3p_tuple(s0, s1, s2, p0, p1, p2, dn, 1, cfg)


def _step_3p_pot(
    r: tuple[float, float, float],
    prizes: tuple[float, float, float],
    dn: int,
    cfg: _TableParams,
) -> tuple[float, float, float]:
    r0, r1, r2 = r
    c0 = r0 if r0 < cfg.ante else cfg.ante
    f1 = cfg.ante + cfg.sb
    c1 = r1 if r1 < f1 else f1
    f2 = cfg.ante + cfg.bb
    c2 = r2 if r2 < f2 else f2
    pot = c0 + c1 + c2
    if pot <= 0.0:
        u0, u1, u2 = _eval_3p_child(r0, r1, r2, prizes, dn, cfg)
        return (cfg.p_pot * u0, cfg.p_pot * u1, cfg.p_pot * u2)
    sc = cfg.p_pot / pot
    b0 = r0 - c0
    b1 = r1 - c1
    b2 = r2 - c2
    e0 = e1 = e2 = 0.0
    if c0 > 0.0:
        w = c0 * sc
        u0, u1, u2 = _eval_3p_child(b0 + pot, b1, b2, prizes, dn, cfg)
        e0 += w * u0
        e1 += w * u1
        e2 += w * u2
    if c1 > 0.0:
        w = c1 * sc
        u0, u1, u2 = _eval_3p_child(b0, b1 + pot, b2, prizes, dn, cfg)
        e0 += w * u0
        e1 += w * u1
        e2 += w * u2
    if c2 > 0.0:
        w = c2 * sc
        u0, u1, u2 = _eval_3p_child(b0, b1, b2 + pot, prizes, dn, cfg)
        e0 += w * u0
        e1 += w * u1
        e2 += w * u2
    return (e0, e1, e2)


def _step_3p_clash(
    r: tuple[float, float, float],
    prizes: tuple[float, float, float],
    dn: int,
    cfg: _TableParams,
    p_cl: float,
    cap: float,
    seat_a: int,
) -> tuple[float, float, float]:
    r0, r1, r2 = r
    sa = r0 if seat_a == 0 else r1
    eff = sa if sa < r2 else r2
    if cap < eff:
        eff = cap
    if eff <= 0.0:
        u0, u1, u2 = _eval_3p_child(r0, r1, r2, prizes, dn, cfg)
        return (p_cl * u0, p_cl * u1, p_cl * u2)
    hw = 0.5 * p_cl
    if seat_a == 1:
        u10, u11, u12 = _eval_3p_child(r0, r1 + eff, r2 - eff, prizes, dn, cfg)
        u20, u21, u22 = _eval_3p_child(r0, r1 - eff, r2 + eff, prizes, dn, cfg)
    else:
        u10, u11, u12 = _eval_3p_child(r0 + eff, r1, r2 - eff, prizes, dn, cfg)
        u20, u21, u22 = _eval_3p_child(r0 - eff, r1, r2 + eff, prizes, dn, cfg)
    return (hw * (u10 + u20), hw * (u11 + u21), hw * (u12 + u22))


def _short_3p_busted(
    s0: float,
    s1: float,
    s2: float,
    p0: float,
    p1: float,
    p_dead_2: float,
    p_dead_1: float,
    depth: int,
    btn: int,
    cfg: _TableParams,
) -> tuple[float, float, float]:
    st = (s0, s1, s2)
    alive = [(btn + off) % 3 for off in range(3) if st[(btn + off) % 3] > 0.0]
    if len(alive) == 1:
        out = [p_dead_1, p_dead_1, p_dead_1]
        out[alive[0]] = p0
        return (out[0], out[1], out[2])
    a0, a1 = alive[0], alive[1]
    ea, eb, eo = _short_hu_tuple(st[a0], st[a1], p0, p1, p_dead_2, p_dead_1, depth, cfg)
    out = [eo, eo, eo]
    out[a0] = ea
    out[a1] = eb
    return (out[0], out[1], out[2])


def _short_3p_tuple(
    s0: float,
    s1: float,
    s2: float,
    p0: float,
    p1: float,
    p2: float,
    depth: int,
    btn: int,
    cfg: _TableParams,
) -> tuple[float, float, float]:
    """Zero-allocation register-based 3-player solver with inlined nd==0 leaves."""
    if depth == 0:
        return _icm_3_tuple(s0, s1, s2, p0, p1, p2)
    if s0 <= 0.0 or s1 <= 0.0 or s2 <= 0.0:
        return _short_3p_busted(s0, s1, s2, p0, p1, p2, 0.5 * (p1 + p2), depth, btn, cfg)
    if _is_deep_3p(s0, s1, s2, btn, depth, cfg):
        return _deep_3p_tuple(s0, s1, s2, p0, p1, p2, depth, btn, cfg)
    r = _rot3_in(s0, s1, s2, btn)
    prizes = (p0, p1, p2)
    dn = depth - 1
    e0 = e1 = e2 = 0.0
    if cfg.p_pot > 0.0:
        u0, u1, u2 = _step_3p_pot(r, prizes, dn, cfg)
        e0 += u0
        e1 += u1
        e2 += u2
    if cfg.p_bvb > 0.0:
        u0, u1, u2 = _step_3p_clash(r, prizes, dn, cfg, cfg.p_bvb, cfg.bvb_cap, 1)
        e0 += u0
        e1 += u1
        e2 += u2
    if cfg.p_def > 0.0:
        u0, u1, u2 = _step_3p_clash(r, prizes, dn, cfg, cfg.p_def, cfg.def_cap, 0)
        e0 += u0
        e1 += u1
        e2 += u2
    return _rot3_out(e0, e1, e2, btn)


def _eval_3in4_child(
    s0: float,
    s1: float,
    s2: float,
    prizes: tuple[float, float, float, float, float],
    dn: int,
    cfg: _TableParams,
) -> tuple[float, float, float]:
    p0, p1, p2, p_dead_2, p_dead_1 = prizes
    if dn == 0:
        return _icm_3_ex_tuple(s0, s1, s2, p0, p1, p2, p_dead_2, p_dead_1)
    return _short_3in4_tuple(s0, s1, s2, p0, p1, p2, p_dead_2, p_dead_1, dn, 1, cfg)


def _step_3in4_pot(
    r: tuple[float, float, float],
    prizes: tuple[float, float, float, float, float],
    dn: int,
    cfg: _TableParams,
) -> tuple[float, float, float]:
    r0, r1, r2 = r
    c0 = r0 if r0 < cfg.ante else cfg.ante
    f1 = cfg.ante + cfg.sb
    c1 = r1 if r1 < f1 else f1
    f2 = cfg.ante + cfg.bb
    c2 = r2 if r2 < f2 else f2
    pot = c0 + c1 + c2
    if pot <= 0.0:
        u0, u1, u2 = _eval_3in4_child(r0, r1, r2, prizes, dn, cfg)
        return (cfg.p_pot * u0, cfg.p_pot * u1, cfg.p_pot * u2)
    sc = cfg.p_pot / pot
    b0 = r0 - c0
    b1 = r1 - c1
    b2 = r2 - c2
    e0 = e1 = e2 = 0.0
    if c0 > 0.0:
        w = c0 * sc
        u0, u1, u2 = _eval_3in4_child(b0 + pot, b1, b2, prizes, dn, cfg)
        e0 += w * u0
        e1 += w * u1
        e2 += w * u2
    if c1 > 0.0:
        w = c1 * sc
        u0, u1, u2 = _eval_3in4_child(b0, b1 + pot, b2, prizes, dn, cfg)
        e0 += w * u0
        e1 += w * u1
        e2 += w * u2
    if c2 > 0.0:
        w = c2 * sc
        u0, u1, u2 = _eval_3in4_child(b0, b1, b2 + pot, prizes, dn, cfg)
        e0 += w * u0
        e1 += w * u1
        e2 += w * u2
    return (e0, e1, e2)


def _step_3in4_clash(
    r: tuple[float, float, float],
    prizes: tuple[float, float, float, float, float],
    dn: int,
    cfg: _TableParams,
    p_cl: float,
    cap: float,
    seat_a: int,
) -> tuple[float, float, float]:
    r0, r1, r2 = r
    sa = r0 if seat_a == 0 else r1
    eff = sa if sa < r2 else r2
    if cap < eff:
        eff = cap
    if eff <= 0.0:
        u0, u1, u2 = _eval_3in4_child(r0, r1, r2, prizes, dn, cfg)
        return (p_cl * u0, p_cl * u1, p_cl * u2)
    hw = 0.5 * p_cl
    if seat_a == 1:
        u10, u11, u12 = _eval_3in4_child(r0, r1 + eff, r2 - eff, prizes, dn, cfg)
        u20, u21, u22 = _eval_3in4_child(r0, r1 - eff, r2 + eff, prizes, dn, cfg)
    else:
        u10, u11, u12 = _eval_3in4_child(r0 + eff, r1, r2 - eff, prizes, dn, cfg)
        u20, u21, u22 = _eval_3in4_child(r0 - eff, r1, r2 + eff, prizes, dn, cfg)
    return (hw * (u10 + u20), hw * (u11 + u21), hw * (u12 + u22))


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
    cfg: _TableParams,
) -> tuple[float, float, float]:
    """Exact 3-active-in-4p solver returning (e0, e1, e2); 4th busted seat is p_tot - e0 - e1 - e2."""
    if depth == 0:
        return _icm_3_ex_tuple(s0, s1, s2, p0, p1, p2, p_dead_2, p_dead_1)
    if s0 <= 0.0 or s1 <= 0.0 or s2 <= 0.0:
        return _short_3p_busted(s0, s1, s2, p0, p1, p_dead_2, p_dead_1, depth, btn, cfg)
    if _is_deep_3p(s0, s1, s2, btn, depth, cfg):
        return _deep_3p_tuple(s0, s1, s2, p0, p1, p2, depth, btn, cfg)
    r = _rot3_in(s0, s1, s2, btn)
    prizes = (p0, p1, p2, p_dead_2, p_dead_1)
    dn = depth - 1
    e0 = e1 = e2 = 0.0
    if cfg.p_pot > 0.0:
        u0, u1, u2 = _step_3in4_pot(r, prizes, dn, cfg)
        e0 += u0
        e1 += u1
        e2 += u2
    if cfg.p_bvb > 0.0:
        u0, u1, u2 = _step_3in4_clash(r, prizes, dn, cfg, cfg.p_bvb, cfg.bvb_cap, 1)
        e0 += u0
        e1 += u1
        e2 += u2
    if cfg.p_def > 0.0:
        u0, u1, u2 = _step_3in4_clash(r, prizes, dn, cfg, cfg.p_def, cfg.def_cap, 0)
        e0 += u0
        e1 += u1
        e2 += u2
    return _rot3_out(e0, e1, e2, btn)


def _eval_4p_child(
    s0: float,
    s1: float,
    s2: float,
    s3: float,
    prizes: tuple[float, float, float, float],
    dn: int,
    cfg: _TableParams,
) -> tuple[float, float, float, float]:
    p0, p1, p2, p3 = prizes
    if dn == 0:
        return _icm_4_tuple(s0, s1, s2, s3, p0, p1, p2, p3)
    return _short_4p_tuple(s0, s1, s2, s3, p0, p1, p2, p3, dn, 1, cfg)


def _step_4p_pot(
    r: tuple[float, float, float, float],
    prizes: tuple[float, float, float, float],
    dn: int,
    cfg: _TableParams,
) -> tuple[float, float, float, float]:
    r0, r1, r2, r3 = r
    c0 = r0 if r0 < cfg.ante else cfg.ante
    f1 = cfg.ante + cfg.sb
    c1 = r1 if r1 < f1 else f1
    f2 = cfg.ante + cfg.bb
    c2 = r2 if r2 < f2 else f2
    c3 = r3 if r3 < cfg.ante else cfg.ante
    pot = c0 + c1 + c2 + c3
    if pot <= 0.0:
        u0, u1, u2, u3 = _eval_4p_child(r0, r1, r2, r3, prizes, dn, cfg)
        return (cfg.p_pot * u0, cfg.p_pot * u1, cfg.p_pot * u2, cfg.p_pot * u3)
    sc = cfg.p_pot / pot
    base = (r0 - c0, r1 - c1, r2 - c2, r3 - c3)
    cs = (c0, c1, c2, c3)
    e0 = e1 = e2 = e3 = 0.0
    for idx in range(4):
        ci = cs[idx]
        if ci <= 0.0:
            continue
        w = ci * sc
        nxt = [base[0], base[1], base[2], base[3]]
        nxt[idx] += pot
        u0, u1, u2, u3 = _eval_4p_child(nxt[0], nxt[1], nxt[2], nxt[3], prizes, dn, cfg)
        e0 += w * u0
        e1 += w * u1
        e2 += w * u2
        e3 += w * u3
    return (e0, e1, e2, e3)


def _step_4p_clash(
    r: tuple[float, float, float, float],
    prizes: tuple[float, float, float, float],
    dn: int,
    cfg: _TableParams,
    p_cl: float,
    cap: float,
    seat_a: int,
) -> tuple[float, float, float, float]:
    r0, r1, r2, r3 = r
    sa = r0 if seat_a == 0 else r1
    eff = sa if sa < r2 else r2
    if cap < eff:
        eff = cap
    if eff <= 0.0:
        u0, u1, u2, u3 = _eval_4p_child(r0, r1, r2, r3, prizes, dn, cfg)
        return (p_cl * u0, p_cl * u1, p_cl * u2, p_cl * u3)
    hw = 0.5 * p_cl
    if seat_a == 1:
        u1 = _eval_4p_child(r0, r1 + eff, r2 - eff, r3, prizes, dn, cfg)
        u2 = _eval_4p_child(r0, r1 - eff, r2 + eff, r3, prizes, dn, cfg)
    else:
        u1 = _eval_4p_child(r0 + eff, r1, r2 - eff, r3, prizes, dn, cfg)
        u2 = _eval_4p_child(r0 - eff, r1, r2 + eff, r3, prizes, dn, cfg)
    return (hw * (u1[0] + u2[0]), hw * (u1[1] + u2[1]), hw * (u1[2] + u2[2]), hw * (u1[3] + u2[3]))


def _short_4p_busted(
    st: tuple[float, float, float, float],
    prizes: tuple[float, float, float, float],
    depth: int,
    btn: int,
    cfg: _TableParams,
) -> tuple[float, float, float, float]:
    s0, s1, s2, s3 = st
    p0, p1, p2, p3 = prizes
    pos = (s0 > 0.0) + (s1 > 0.0) + (s2 > 0.0) + (s3 > 0.0)
    if pos <= 1:
        return _icm_4_tuple(s0, s1, s2, s3, p0, p1, p2, p3)
    p_dead_2 = 0.5 * (p2 + p3)
    p_dead_1 = (p1 + p2 + p3) / 3.0
    if pos == 3:
        dead_idx = next(i for i in range(4) if st[i] <= 0.0)
        rem = [st[i] for i in range(4) if i != dead_idx]
        nb = _BTN_MAP_3IN4[dead_idx][btn]
        ra, rb, rc = _short_3in4_tuple(rem[0], rem[1], rem[2], p0, p1, p2, p_dead_2, p_dead_1, depth, nb, cfg)
        dead_ev = (p0 + p1 + p2 + p3) - ra - rb - rc
        out = [dead_ev, dead_ev, dead_ev, dead_ev]
        alive = [i for i in range(4) if i != dead_idx]
        out[alive[0]] = ra
        out[alive[1]] = rb
        out[alive[2]] = rc
        return (out[0], out[1], out[2], out[3])
    alive = [(btn + off) & 3 for off in range(4) if st[(btn + off) & 3] > 0.0]
    a0, a1 = alive[0], alive[1]
    ra, rb, eo = _short_hu_tuple(st[a0], st[a1], p0, p1, p_dead_2, p_dead_1, depth, cfg)
    out = [eo, eo, eo, eo]
    out[a0] = ra
    out[a1] = rb
    return (out[0], out[1], out[2], out[3])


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
    cfg: _TableParams,
) -> tuple[float, float, float, float]:
    """Zero-allocation register-based 4-player solver with inlined leaves and exact 3-in-4 reduction."""
    if depth == 0:
        return _icm_4_tuple(s0, s1, s2, s3, p0, p1, p2, p3)
    if s0 <= 0.0 or s1 <= 0.0 or s2 <= 0.0 or s3 <= 0.0:
        return _short_4p_busted((s0, s1, s2, s3), (p0, p1, p2, p3), depth, btn, cfg)
    if _is_deep_4p(s0, s1, s2, s3, btn, depth, cfg):
        return _deep_4p_tuple(s0, s1, s2, s3, p0, p1, p2, p3, depth, btn, cfg)
    r = _rot4_in(s0, s1, s2, s3, btn)
    prizes = (p0, p1, p2, p3)
    dn = depth - 1
    e0 = e1 = e2 = e3 = 0.0
    if cfg.p_pot > 0.0:
        u0, u1, u2, u3 = _step_4p_pot(r, prizes, dn, cfg)
        e0 += u0
        e1 += u1
        e2 += u2
        e3 += u3
    if cfg.p_bvb > 0.0:
        u0, u1, u2, u3 = _step_4p_clash(r, prizes, dn, cfg, cfg.p_bvb, cfg.bvb_cap, 1)
        e0 += u0
        e1 += u1
        e2 += u2
        e3 += u3
    if cfg.p_def > 0.0:
        u0, u1, u2, u3 = _step_4p_clash(r, prizes, dn, cfg, cfg.p_def, cfg.def_cap, 0)
        e0 += u0
        e1 += u1
        e2 += u2
        e3 += u3
    return _rot4_out(e0, e1, e2, e3, btn)


def _gen_step_pot(
    stacks: list[float],
    payouts: list[float],
    active: list[int],
    seats: tuple[int, int, int],
    d_next: int,
    cfg: _TableParams,
    ev: list[float],
) -> None:
    sb_seat, bb_seat, next_btn = seats
    n = len(stacks)
    posts = [0.0] * n
    pot = 0.0
    for idx in active:
        forced = cfg.ante
        if idx == sb_seat:
            forced += cfg.sb
        elif idx == bb_seat:
            forced += cfg.bb
        c = stacks[idx] if stacks[idx] < forced else forced
        posts[idx] = c
        pot += c
    if pot <= 0.0:
        sub = _fgs_general_recursive(stacks, payouts, d_next, next_btn, cfg)
        for i in range(n):
            ev[i] += cfg.p_pot * sub[i]
        return
    base_s = [stacks[i] - posts[i] for i in range(n)]
    scale = cfg.p_pot / pot
    for winner in active:
        c = posts[winner]
        if c <= 0.0:
            continue
        nxt = base_s.copy()
        nxt[winner] += pot
        w = c * scale
        sub = _fgs_general_recursive(nxt, payouts, d_next, next_btn, cfg)
        for i in range(n):
            ev[i] += w * sub[i]


def _gen_step_clash(
    stacks: list[float],
    payouts: list[float],
    seat_a: int,
    bb_seat: int,
    next_btn: int,
    d_next: int,
    cfg: _TableParams,
    p_clash: float,
    cap: float,
    ev: list[float],
) -> None:
    n = len(stacks)
    eff = min(stacks[seat_a], stacks[bb_seat], cap)
    if eff <= 0.0:
        sub = _fgs_general_recursive(stacks, payouts, d_next, next_btn, cfg)
        for i in range(n):
            ev[i] += p_clash * sub[i]
        return
    hw = 0.5 * p_clash
    for sign in (1.0, -1.0):
        nxt = stacks.copy()
        nxt[seat_a] += sign * eff
        nxt[bb_seat] -= sign * eff
        sub = _fgs_general_recursive(nxt, payouts, d_next, next_btn, cfg)
        for i in range(n):
            ev[i] += hw * sub[i]


def _fgs_general_recursive(
    stacks: list[float],
    payouts: list[float],
    depth: int,
    button_idx: int,
    cfg: _TableParams,
) -> list[float]:
    n = len(stacks)
    if depth == 0:
        return _malmuth_harville_icm_fast(stacks, payouts)
    start = button_idx % n
    active = [(start + off) % n for off in range(n) if stacks[(start + off) % n] > 0.0]
    k = len(active)
    if k <= 1:
        return _malmuth_harville_icm_fast(stacks, payouts)
    if k == 2:
        sb_seat, bb_seat = active[0], active[1]
        btn_seat, next_btn = sb_seat, bb_seat
    else:
        btn_seat, sb_seat, bb_seat = active[0], active[1], active[2]
        next_btn = sb_seat
    ev = [0.0] * n
    d_next = depth - 1
    if cfg.p_pot > 0.0:
        _gen_step_pot(stacks, payouts, active, (sb_seat, bb_seat, next_btn), d_next, cfg, ev)
    if cfg.p_bvb > 0.0:
        _gen_step_clash(stacks, payouts, sb_seat, bb_seat, next_btn, d_next, cfg, cfg.p_bvb, cfg.bvb_cap, ev)
    if cfg.p_def > 0.0:
        _gen_step_clash(stacks, payouts, btn_seat, bb_seat, next_btn, d_next, cfg, cfg.p_def, cfg.def_cap, ev)
    return ev


def _validate_nonneg_finite(val: float) -> float:
    fv = float(val)
    if not isfinite(fv) or fv < 0.0:
        raise ValueError(_ERR_NEG)
    return fv


def _make_table_params(
    sb: float,
    bb: float,
    ante: float,
    p_bvb_clash: float,
    p_bb_defend: float,
) -> _TableParams:
    sb_f = _validate_nonneg_finite(sb)
    bb_f = _validate_nonneg_finite(bb)
    ante_f = _validate_nonneg_finite(ante)
    p_bvb_f = _validate_nonneg_finite(p_bvb_clash)
    p_def_f = _validate_nonneg_finite(p_bb_defend)
    if p_bvb_f + p_def_f > 1.0 + 1e-12:
        raise ValueError("p_bvb_clash + p_bb_defend nao pode exceder 1.0.")
    p_pot = 1.0 - p_bvb_f - p_def_f
    if p_pot < 0.0:
        p_pot = 0.0
    bvb_cap = max(sb_f + bb_f, 2.5 * bb_f)
    def_cap = 3.0 * bb_f
    l_btn, l_sb, l_bb, l_utg = _role_losses(sb_f, bb_f, ante_f, p_pot, p_bvb_f, p_def_f, bvb_cap, def_cap)
    return _TableParams(sb_f, bb_f, ante_f, p_pot, p_bvb_f, p_def_f, bvb_cap, def_cap, l_btn, l_sb, l_bb, l_utg)


def _equal_tail_payoff(stacks: Sequence[float], total: float, p0: float, p_tail: float) -> list[float]:
    if abs(p0 - p_tail) <= 0.0:
        return [p_tail] * len(stacks)
    scale = (p0 - p_tail) / total
    return [p_tail + s * scale if s > 0.0 else p_tail for s in stacks]


def _no_forced_bets(cfg: _TableParams) -> bool:
    return cfg.sb <= 0.0 and cfg.bb <= 0.0 and cfg.ante <= 0.0


def _solve_3p_fast(
    stacks: Sequence[float],
    payouts: Sequence[float],
    depth: int,
    button_idx: int,
    cfg: _TableParams,
) -> list[float]:
    s0 = _validate_nonneg_finite(stacks[0])
    s1 = _validate_nonneg_finite(stacks[1])
    s2 = _validate_nonneg_finite(stacks[2])
    for v in payouts:
        _validate_nonneg_finite(v)
    m = len(payouts)
    total = s0 + s1 + s2
    if m == 0 or total <= 0.0:
        return [0.0, 0.0, 0.0]
    p0 = float(payouts[0])
    p1 = float(payouts[1]) if m > 1 else 0.0
    p2 = float(payouts[2]) if m > 2 else 0.0
    if abs(p1 - p2) <= 0.0:
        return _equal_tail_payoff((s0, s1, s2), total, p0, p2)
    if depth == 0 or _no_forced_bets(cfg):
        return list(_icm_3_tuple(s0, s1, s2, p0, p1, p2))
    return list(_short_3p_tuple(s0, s1, s2, p0, p1, p2, depth, button_idx % 3, cfg))


def _solve_4p_fast(
    stacks: Sequence[float],
    payouts: Sequence[float],
    depth: int,
    button_idx: int,
    cfg: _TableParams,
) -> list[float]:
    s0 = _validate_nonneg_finite(stacks[0])
    s1 = _validate_nonneg_finite(stacks[1])
    s2 = _validate_nonneg_finite(stacks[2])
    s3 = _validate_nonneg_finite(stacks[3])
    for v in payouts:
        _validate_nonneg_finite(v)
    m = len(payouts)
    total = s0 + s1 + s2 + s3
    if m == 0 or total <= 0.0:
        return [0.0, 0.0, 0.0, 0.0]
    p0 = float(payouts[0])
    p1 = float(payouts[1]) if m > 1 else 0.0
    p2 = float(payouts[2]) if m > 2 else 0.0
    p3 = float(payouts[3]) if m > 3 else 0.0
    if abs(p1 - p3) <= 0.0 and abs(p2 - p3) <= 0.0:
        return _equal_tail_payoff((s0, s1, s2, s3), total, p0, p3)
    if depth == 0 or _no_forced_bets(cfg):
        return list(_icm_4_tuple(s0, s1, s2, s3, p0, p1, p2, p3))
    return list(_short_4p_tuple(s0, s1, s2, s3, p0, p1, p2, p3, depth, button_idx & 3, cfg))


def _solve_general_fast(
    stacks: Sequence[float],
    payouts: Sequence[float],
    depth: int,
    button_idx: int,
    cfg: _TableParams,
) -> list[float]:
    n = len(stacks)
    m = len(payouts)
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
    if all(abs((payouts_f[idx] if idx < m else 0.0) - p_tail) <= 0.0 for idx in range(2, n)):
        return _equal_tail_payoff(stacks_f, total, p0, p_tail)
    if depth == 0 or _no_forced_bets(cfg):
        return _malmuth_harville_icm_fast(stacks_f, payouts_f)
    return _fgs_general_recursive(stacks_f, payouts_f, depth, button_idx % n, cfg)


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
    cfg = _make_table_params(sb, bb, ante, p_bvb_clash, p_bb_defend)
    n = len(stacks)
    if n == 3:
        return _solve_3p_fast(stacks, payouts, depth, button_idx, cfg)
    if n == 4:
        return _solve_4p_fast(stacks, payouts, depth, button_idx, cfg)
    return _solve_general_fast(stacks, payouts, depth, button_idx, cfg)
