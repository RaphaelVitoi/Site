"""H11: Blind OOS computational confrontation of linear pot odds vs PMev/FGS.

Replaces the legacy external-pros study specification (disallowed under the
zero-external-pros guardrail) with a reproducible, multi-seed out-of-sample
computational experiment on 3-player and 4-player tournament bubble/FT spots.

Policies compared:
  - LinearPotOddsPolicy: calls iff hand_equity >= call / (pot + call).
  - PmevFgsPolicy: calls iff E[FGS(depth=1) | call] >= FGS(depth=1) | fold.

Includes a mandatory Winner-Take-All (WTA) negative control verifying that both
policies collapse to identical expected value (max_ev_diff <= 1e-8) when only
first place pays.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

import numpy as np

from engine.pmev_fgs import calculate_fgs_equity

__all__ = [
    "PotOddsSpot",
    "SeedSummary",
    "evaluate_h11_pot_odds_insolvency",
    "evaluate_linear_pot_odds_call",
    "evaluate_pmev_fgs_call",
]


@dataclass(frozen=True, slots=True)
class PotOddsSpot:
    """Single 3-4 player shove/call decision spot in T$ and chip units."""

    stacks: tuple[float, ...]
    payouts: tuple[float, ...]
    hero_idx: int
    villain_idx: int
    dead_pot: float
    call_amount: float
    hand_equity: float
    sb: float
    bb: float
    ante: float
    button_idx: int


@dataclass(frozen=True, slots=True)
class SeedSummary:
    """Per-seed OOS regret metrics for linear pot odds vs PMev/FGS."""

    seed: int
    n_spots: int
    mean_regret_t_dollars: float
    disagreement_rate: float
    max_regret_t_dollars: float


def evaluate_linear_pot_odds_call(dead_pot: float, call_amount: float, hand_equity: float) -> bool:
    """Linear chip pot-odds rule: call iff equity >= call / (dead_pot + 2 * call)."""
    total_pot = dead_pot + 2.0 * call_amount
    if total_pot <= 0.0:
        return False
    required_eq = call_amount / total_pot
    return hand_equity >= required_eq


def _post_call_outcomes(spot: PotOddsSpot) -> tuple[float, float, float]:
    """Return (ev_fold, ev_win, ev_lose) for hero in T$ using FGS(depth=1)."""
    stacks_fold = list(spot.stacks)
    # Hero forfeits posted chips into the dead pot; villain collects dead_pot.
    # For exact chip conservation, dead_pot is redistributed only on win/fold.
    eff = min(spot.call_amount, spot.stacks[spot.hero_idx], spot.stacks[spot.villain_idx])
    stacks_fold[spot.villain_idx] += spot.dead_pot
    # Split any rounding discrepancy is avoided because caller guarantees dead_pot is outside stacks.
    stacks_win = list(spot.stacks)
    stacks_win[spot.hero_idx] += spot.dead_pot + eff
    stacks_win[spot.villain_idx] = max(0.0, stacks_win[spot.villain_idx] - eff)

    stacks_lose = list(spot.stacks)
    stacks_lose[spot.hero_idx] = max(0.0, stacks_lose[spot.hero_idx] - eff)
    stacks_lose[spot.villain_idx] += spot.dead_pot + eff

    n = len(spot.stacks)
    next_btn = (spot.button_idx + 1) % n
    ev_fold = calculate_fgs_equity(
        stacks_fold,
        spot.payouts,
        depth=1,
        sb=spot.sb,
        bb=spot.bb,
        ante=spot.ante,
        button_idx=next_btn,
    )[spot.hero_idx]
    ev_win = calculate_fgs_equity(
        stacks_win,
        spot.payouts,
        depth=1,
        sb=spot.sb,
        bb=spot.bb,
        ante=spot.ante,
        button_idx=next_btn,
    )[spot.hero_idx]
    ev_lose = calculate_fgs_equity(
        stacks_lose,
        spot.payouts,
        depth=1,
        sb=spot.sb,
        bb=spot.bb,
        ante=spot.ante,
        button_idx=next_btn,
    )[spot.hero_idx]
    return float(ev_fold), float(ev_win), float(ev_lose)


def evaluate_pmev_fgs_call(spot: PotOddsSpot) -> tuple[bool, float, float]:
    """Evaluate exact FGS(depth=1) call vs fold EV for hero.

    Returns (should_call, ev_call_t_dollars, ev_fold_t_dollars).
    """
    ev_fold, ev_win, ev_lose = _post_call_outcomes(spot)
    ev_call = spot.hand_equity * ev_win + (1.0 - spot.hand_equity) * ev_lose
    return ev_call >= ev_fold, float(ev_call), float(ev_fold)


def _sample_spots(seed: int, n_spots: int, *, wta: bool = False) -> list[PotOddsSpot]:
    rng = np.random.default_rng(seed)
    spots: list[PotOddsSpot] = []
    for _ in range(n_spots):
        n_players = int(rng.choice([3, 4]))
        if wta:
            payouts: tuple[float, ...] = (100.0,)
        elif n_players == 3:
            payouts = (65.0, 35.0)
        else:
            payouts = (50.0, 30.0, 20.0)

        hero_stack = float(rng.uniform(7.0, 22.0))
        villain_stack = float(rng.uniform(8.0, 26.0))
        others = [float(rng.uniform(5.0, 24.0)) for _ in range(n_players - 2)]
        stacks = (hero_stack, villain_stack, *others)
        sb, bb, ante = 0.5, 1.0, 0.1
        # Effective shove size bounded by shorter of hero/villain minus posted blinds.
        max_call = max(2.0, min(hero_stack, villain_stack) - bb)
        call_amount = float(rng.uniform(2.5, max_call))
        dead_pot = sb + bb + n_players * ante
        # Sample hand equity near linear pot-odds threshold where ICM insolvency concentrates.
        linear_req = call_amount / (dead_pot + 2.0 * call_amount)
        hand_equity = float(np.clip(linear_req + rng.uniform(-0.04, 0.16), 0.18, 0.72))
        spots.append(
            PotOddsSpot(
                stacks=stacks,
                payouts=payouts,
                hero_idx=0,
                villain_idx=1,
                dead_pot=dead_pot,
                call_amount=call_amount,
                hand_equity=hand_equity,
                sb=sb,
                bb=bb,
                ante=ante,
                button_idx=int(rng.integers(0, n_players)),
            )
        )
    return spots


def _bootstrap_ci95(values: list[float], *, seed: int, n_boot: int = 2000) -> tuple[float, float, float]:
    arr = np.asarray(values, dtype=np.float64)
    if arr.size == 0:
        return 0.0, 0.0, 0.0
    mean_val = float(np.mean(arr))
    if arr.size == 1:
        return mean_val, mean_val, mean_val
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, arr.size, size=(n_boot, arr.size))
    means = np.mean(arr[idx], axis=1)
    lo, hi = np.percentile(means, [2.5, 97.5])
    return round(mean_val, 6), round(float(lo), 6), round(float(hi), 6)


def evaluate_h11_pot_odds_insolvency(
    seeds: tuple[int, ...] = (20261213, 20261214, 20261215, 20261216, 20261217),
    spots_per_seed: int = 60,
    mde_t_dollars: float = 0.25,
) -> dict[str, Any]:
    """Run blind multi-seed OOS confrontation of linear pot odds vs PMev/FGS(d=1)."""
    if not seeds or spots_per_seed < 10:
        raise ValueError("Require non-empty seeds and spots_per_seed >= 10.")

    all_regrets: list[float] = []
    all_disagreements = 0
    seed_summaries: list[SeedSummary] = []

    for seed in seeds:
        spots = _sample_spots(seed, spots_per_seed, wta=False)
        seed_regrets: list[float] = []
        seed_disagreements = 0
        for spot in spots:
            linear_call = evaluate_linear_pot_odds_call(spot.dead_pot, spot.call_amount, spot.hand_equity)
            fgs_call, ev_call, ev_fold = evaluate_pmev_fgs_call(spot)
            chosen_ev = ev_call if linear_call else ev_fold
            optimal_ev = ev_call if fgs_call else ev_fold
            regret = max(0.0, optimal_ev - chosen_ev)
            seed_regrets.append(regret)
            all_regrets.append(regret)
            if linear_call != fgs_call:
                seed_disagreements += 1
                all_disagreements += 1
        seed_summaries.append(
            SeedSummary(
                seed=seed,
                n_spots=len(spots),
                mean_regret_t_dollars=round(float(np.mean(seed_regrets)), 6),
                disagreement_rate=round(seed_disagreements / len(spots), 6),
                max_regret_t_dollars=round(float(np.max(seed_regrets)), 6),
            )
        )

    mean_regret, ci95_low, ci95_high = _bootstrap_ci95(all_regrets, seed=seeds[0])

    # Mandatory WTA negative control: linear pot odds and FGS must match in EV up to float noise.
    wta_spots = _sample_spots(seeds[0] + 777, 25, wta=True)
    wta_max_ev_diff = 0.0
    for spot in wta_spots:
        total_chips = sum(spot.stacks) + spot.dead_pot
        eff = min(spot.call_amount, spot.stacks[spot.hero_idx], spot.stacks[spot.villain_idx])
        chip_ev_call = (
            (
                spot.hand_equity * (spot.stacks[spot.hero_idx] + spot.dead_pot + eff)
                + (1.0 - spot.hand_equity) * max(0.0, spot.stacks[spot.hero_idx] - eff)
            )
            / total_chips
            * 100.0
        )
        chip_ev_fold = spot.stacks[spot.hero_idx] / total_chips * 100.0
        _, fgs_call_ev, fgs_fold_ev = evaluate_pmev_fgs_call(spot)
        wta_max_ev_diff = max(wta_max_ev_diff, abs(fgs_call_ev - chip_ev_call), abs(fgs_fold_ev - chip_ev_fold))

    wta_control_passed = wta_max_ev_diff <= 1e-8
    verdict = "corroborada" if (ci95_low > mde_t_dollars and wta_control_passed) else "falsificada"

    return {
        "id": "H11",
        "enunciado": "Insolvencia de Pot Odds em Confronto Computacional OOS",
        "estado_evidencia": "evidencia_computacional",
        "verdict": verdict,
        "solvers": ["pmev_pot_odds_insolvency", "pmev_fgs", "icm_matrix"],
        "data_regime": "blind_oos_computational_3_4p_fgs1_confrontation",
        "seeds": list(seeds),
        "n_spots_total": len(all_regrets),
        "mde_t_dollars": mde_t_dollars,
        "mean_regret_t_dollars": mean_regret,
        "ci95_low_t_dollars": ci95_low,
        "ci95_high_t_dollars": ci95_high,
        "disagreement_rate": round(all_disagreements / len(all_regrets), 6),
        "wta_negative_control": {
            "n_spots": len(wta_spots),
            "max_ev_diff_t_dollars": round(wta_max_ev_diff, 12),
            "control_passed": wta_control_passed,
        },
        "by_seed": [asdict(s) for s in seed_summaries],
        "limitations": (
            "Experimento computacional OOS cego em spots 3-4 jogadores usando FGS(depth=1) "
            "como referencia; sem participantes humanos externos."
        ),
    }
