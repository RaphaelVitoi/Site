"""Auditoria deterministica ponta a ponta do Sprint Cientifico 1 (100% local).

Executa com semente fixa ``20261213``, zero rede e zero GPU:
1. Paridade FGS fast vs FGS exact (>= 200 cenarios, <= 1e-8, conservacao <= 1e-9).
2. Paridade WASM (Rust/WASM compilado) vs Python em Matrix-Free Equilibrium
   (PDHG/OGDA, >= 100 cenarios, <= 1e-6), simplex multiway poker equity
   (calculate_multiway_equity_zerocopy, <= 1e-9) e paridade TS vs Python em
   Malmuth-Harville ICM (>= 100 cenarios, <= 1e-6).
3. Fronteiras formais H4, H7, H9 e H12 com controles negativos.
4. Integridade SHA-256 do bundle, 48 amostras publicas (<= 1e-9), auditoria
   estatica/dinamica do bootstrap por torneio e fronteira honesta H8 (0/7).

Grava ``reports/auditoria_sprint1_pmev.json`` e ``reports/auditoria_sprint1_pmev.md``.
"""

from __future__ import annotations

import ast
from collections import Counter
from collections.abc import Iterable
import itertools
import json
import math
from pathlib import Path
import random
import subprocess
import sys
import tempfile
from typing import Any

RAIZ = Path(__file__).resolve().parents[2]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from api.v1.handlers_pmev_frontier import _canonical_bundle_sha256  # noqa: E402
from engine.icm_matrix import calculate_malmuth_harville_icm  # noqa: E402
from engine.matrix_free_equilibrium import solve_matrix_game_ogda, solve_matrix_game_pdhg  # noqa: E402
from engine.pmev_aula12_evidence import EXPECTED_PAIR_COUNT, load_aula12_pairs  # noqa: E402
from engine.pmev_baselines import chip_ev_dollars  # noqa: E402
from engine.pmev_falsification import (  # noqa: E402
    evaluate_bic_parsimony,
    evaluate_late_registration_utility,
    evaluate_river_defense_mdf,
    evaluate_spr_optionality,
)
from engine.pmev_fgs import _calculate_fgs_equity_reference, calculate_fgs_equity  # noqa: E402
from engine.pmev_hh_benchmark import HeroObservation, run_benchmark  # noqa: E402
from engine.pmev_hh_canon import CanonicalStructure  # noqa: E402
from engine.pmev_late_registration import LateRegistrationScenario, evaluate_late_registration  # noqa: E402
from engine.pmev_scenario import count_reproducible_pairs  # noqa: E402
from engine.pmev_spec import TournamentState  # noqa: E402

SEED = 20261213
FGS_PARITY_TOL = 1e-8
POOL_CONSERVATION_TOL = 1e-9
WASM_PY_TOL = 1e-6
SIMPLEX_TOL = 1e-9
SAMPLES_TOL = 1e-9
ORACLE_RIVER_TOL = 1e-12
ORACLE_TURN_MAX_ERR_TOL = 0.015
ORACLE_TURN_BIAS_TOL = 0.005
ORACLE_TURN_ITERATIONS = 20000
ORACLE_RIVER_ITERATIONS = 100

RANKS = "23456789TJQKA"
SUITS = "shdc"

BUNDLE_PATH = RAIZ / "data" / "pmev_evidence_bundle.v1.json"
BENCHMARK_PATH = RAIZ / "data" / "pmev_benchmark_icm_chipev.v1.json"
HH_BENCHMARK_PY = RAIZ / "engine" / "pmev_hh_benchmark.py"
REPORT_JSON_PATH = RAIZ / "reports" / "auditoria_sprint1_pmev.json"
REPORT_MD_PATH = RAIZ / "reports" / "auditoria_sprint1_pmev.md"

_NODE_PARITY_RUNNER = r"""
import { existsSync, readFileSync } from 'node:fs';
import { registerHooks } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';

registerHooks({
  resolve(specifier, context, nextResolve) {
    if (
      (specifier.startsWith('./') || specifier.startsWith('../')) &&
      !path.extname(specifier) &&
      context.parentURL?.endsWith('.ts')
    ) {
      const candidate = path.resolve(path.dirname(fileURLToPath(context.parentURL)), `${specifier}.ts`);
      if (existsSync(candidate)) {
        return { url: pathToFileURL(candidate).href, shortCircuit: true };
      }
    }
    return nextResolve(specifier, context);
  },
});

const input = JSON.parse(readFileSync(0, 'utf8'));
const root = input.root;
const genDir = path.join(root, 'frontend', 'src', 'lib', 'engine', 'generated');
const mod = await import(pathToFileURL(path.join(genDir, 'vitoi_equity_engine.js')).href);
const wasmBytes = readFileSync(path.join(genDir, 'vitoi_equity_engine_bg.wasm'));
const wasmOut = mod.initSync({ module: new WebAssembly.Module(wasmBytes) });

const icmMod = await import(pathToFileURL(path.join(root, 'frontend', 'src', 'lib', 'icmMatrix.ts')).href);

const matrixResults = input.matrixCases.map((c) => {
  const arr = Float64Array.from(c.payoffs);
  const raw = c.algorithm === 'ogda'
    ? mod.solve_matrix_game_ogda_wasm(arr, c.rows, c.cols, c.max_iters, c.tol, c.step_scale)
    : mod.solve_matrix_game_pdhg_wasm(arr, c.rows, c.cols, c.max_iters, c.tol, c.theta);
  const vals = Array.from(raw);
  return {
    game_value: vals[0],
    duality_gap: vals[1],
    iterations_run: vals[2],
    spectral_norm: vals[3],
    hero_strategy: vals.slice(4, 4 + c.rows),
    villain_strategy: vals.slice(4 + c.rows, 4 + c.rows + c.cols),
  };
});

const multiwayResults = input.multiwayCases.map((c) => {
  const size = c.num_players * 1326;
  const ptr = mod.alloc_range_buffer(size);
  try {
    const view = new Float64Array(wasmOut.memory.buffer, ptr, size);
    view.fill(c.weight);
    const out = mod.calculate_multiway_equity_zerocopy(
      ptr,
      c.num_players,
      BigInt(c.board_mask),
      c.iterations,
      c.seed,
    );
    const vals = Array.from(out);
    return {
      equities: vals.slice(0, c.num_players),
      aborted: vals[c.num_players],
    };
  } finally {
    mod.free_range_buffer(ptr, size);
  }
});

const multiwayOracleResults = (input.multiwayOracleCases ?? []).map((c) => {
  const size = c.num_players * 1326;
  const ptr = mod.alloc_range_buffer(size);
  try {
    const view = new Float64Array(wasmOut.memory.buffer, ptr, size);
    view.fill(0.0);
    for (let p = 0; p < c.num_players; p++) {
      const offset = p * 1326;
      for (const [comboIdx, weight] of c.player_ranges[p]) {
        view[offset + comboIdx] = weight;
      }
    }
    const out = mod.calculate_multiway_equity_zerocopy(
      ptr,
      c.num_players,
      BigInt(c.board_mask),
      c.iterations,
      c.seed,
    );
    const vals = Array.from(out);
    return {
      equities: vals.slice(0, c.num_players),
      aborted: vals[c.num_players],
    };
  } finally {
    mod.free_range_buffer(ptr, size);
  }
});

const icmResults = input.icmCases.map((c) => icmMod.calculateMalmuthHarville(c.stacks, c.payouts));

process.stdout.write(JSON.stringify({ matrixResults, multiwayResults, multiwayOracleResults, icmResults }));
"""


def _build_fgs_cases(seed: int) -> list[dict[str, Any]]:
    rng = random.Random(seed)  # noqa: S311 -- grade deterministica de auditoria  # Record-Id: auditoria-sprint1-pmev
    payouts_3p = [(100.0,), (65.0, 35.0), (50.0, 30.0, 20.0)]
    payouts_4p = [(100.0,), (65.0, 35.0), (50.0, 30.0, 20.0), (45.0, 30.0, 15.0, 10.0)]
    cases: list[dict[str, Any]] = []
    # 120 cenarios 3p + 120 cenarios 4p = 240 cenarios
    for idx in range(240):
        is_4p = idx >= 120
        n_players = 4 if is_4p else 3
        depth = idx % 4
        ante = 0.0 if (idx // 4) % 2 == 0 else 0.125
        pool_opts = payouts_4p if is_4p else payouts_3p
        payouts = pool_opts[(idx // 8) % len(pool_opts)]
        regime = idx % 3
        if regime == 0:
            stacks = tuple(round(rng.uniform(4.0, 25.0), 2) for _ in range(n_players))
        elif regime == 1:
            stacks = tuple(round(rng.uniform(1.0, 4.0), 2) for _ in range(n_players))
        else:
            leader = round(rng.uniform(22.0, 40.0), 2)
            others = tuple(round(rng.uniform(1.5, 9.0), 2) for _ in range(n_players - 1))
            stacks = (leader, *others)
        cases.append(
            {
                "stacks": stacks,
                "payouts": payouts,
                "depth": depth,
                "sb": 0.5,
                "bb": 1.0,
                "ante": ante,
                "button_idx": idx % n_players,
                "p_bvb_clash": 0.35,
                "p_bb_defend": 0.25,
            }
        )
    return cases


def audit_fgs_parity(seed: int = SEED) -> dict[str, Any]:
    """Compara FGS fast vs oraculo recursivo exacto em 240 cenarios."""
    cases = _build_fgs_cases(seed)
    max_abs_err = 0.0
    max_pool_err = 0.0
    wta_max_err = 0.0
    worst_case: dict[str, Any] | None = None

    for case in cases:
        fast = calculate_fgs_equity(
            case["stacks"],
            case["payouts"],
            depth=case["depth"],
            sb=case["sb"],
            bb=case["bb"],
            ante=case["ante"],
            button_idx=case["button_idx"],
            p_bvb_clash=case["p_bvb_clash"],
            p_bb_defend=case["p_bb_defend"],
        )
        exact = _calculate_fgs_equity_reference(
            case["stacks"],
            case["payouts"],
            depth=case["depth"],
            sb=case["sb"],
            bb=case["bb"],
            ante=case["ante"],
            button_idx=case["button_idx"],
            p_bvb_clash=case["p_bvb_clash"],
            p_bb_defend=case["p_bb_defend"],
        )
        err = max(abs(a - b) for a, b in zip(fast, exact, strict=True))
        pool = sum(case["payouts"][: len(case["stacks"])])
        pool_err = max(abs(sum(fast) - pool), abs(sum(exact) - pool))
        if err > max_abs_err:
            max_abs_err = err
            worst_case = {
                "stacks": list(case["stacks"]),
                "payouts": list(case["payouts"]),
                "depth": case["depth"],
                "ante": case["ante"],
                "err": err,
            }
        max_pool_err = max(max_pool_err, pool_err)
        if len(case["payouts"]) == 1:
            chip = chip_ev_dollars(list(case["stacks"]), list(case["payouts"]))
            wta_err = max(abs(a - b) for a, b in zip(fast, chip, strict=True))
            wta_max_err = max(wta_max_err, wta_err)

    passed = (
        len(cases) >= 200
        and max_abs_err <= FGS_PARITY_TOL
        and max_pool_err <= POOL_CONSERVATION_TOL
        and wta_max_err <= POOL_CONSERVATION_TOL
    )
    return {
        "n_scenarios": len(cases),
        "max_abs_err": max_abs_err,
        "max_pool_conservation_err": max_pool_err,
        "wta_max_err": wta_max_err,
        "tolerance_parity": FGS_PARITY_TOL,
        "tolerance_pool": POOL_CONSERVATION_TOL,
        "worst_case": worst_case,
        "passed": passed,
    }


def parse_card(label: str) -> int:
    """Converte notacao 'As' para card_id 0..51 conforme wasm-equity/lib.rs."""
    if len(label) != 2:
        raise ValueError(f"Carta invalida: {label!r}")
    rank = RANKS.index(label[0].upper())
    suit = SUITS.index(label[1].lower())
    return (rank << 2) | suit


def cards_to_mask(cards: Iterable[int]) -> int:
    mask = 0
    for c in cards:
        mask |= 1 << c
    return mask


def combo_to_index(c1: int, c2: int) -> int:
    """Indice 0..1325 na COMBO_LUT (c1 in 1..51, c2 in 0..c1-1) de wasm-equity/lib.rs."""
    if c1 == c2 or not (0 <= c1 < 52 and 0 <= c2 < 52):
        raise ValueError(f"Combo invalido: ({c1}, {c2})")
    hi, lo = (c1, c2) if c1 > c2 else (c2, c1)
    return (hi * (hi - 1)) // 2 + lo


def _find_straight_high(ranks: set[int]) -> int | None:
    for high in range(12, 3, -1):
        if all((high - step) in ranks for step in range(5)):
            return high
    if {12, 0, 1, 2, 3}.issubset(ranks):
        return 3
    return None


def _eval_non_flush(rank_counts: Counter[int]) -> tuple[int, ...]:
    quads = sorted((r for r, cnt in rank_counts.items() if cnt == 4), reverse=True)
    trips = sorted((r for r, cnt in rank_counts.items() if cnt == 3), reverse=True)
    pairs = sorted((r for r, cnt in rank_counts.items() if cnt == 2), reverse=True)
    singles = sorted(rank_counts, reverse=True)

    if quads:
        kicker = max(r for r in singles if r != quads[0])
        return (7, quads[0], kicker)
    if trips:
        other_trips = trips[1:]
        pair_candidates = sorted(other_trips + pairs, reverse=True)
        if pair_candidates:
            return (6, trips[0], pair_candidates[0])
    straight_high = _find_straight_high(set(rank_counts))
    if straight_high is not None:
        return (4, straight_high)
    if trips:
        kickers = [r for r in singles if r != trips[0]][:2]
        return (3, trips[0], *kickers)
    if len(pairs) >= 2:
        kicker = max(r for r in singles if r not in (pairs[0], pairs[1]))
        return (2, pairs[0], pairs[1], kicker)
    if pairs:
        kickers = [r for r in singles if r != pairs[0]][:3]
        return (1, pairs[0], *kickers)
    return (0, *singles[:5])


def _eval_7card_rank(cards: tuple[int, ...]) -> tuple[int, ...]:
    """Avaliador independente de 5-7 cartas em Python puro (stdlib, 0 deps)."""
    suit_groups: list[list[int]] = [[], [], [], []]
    rank_counts: Counter[int] = Counter()
    for c in cards:
        r = c >> 2
        s = c & 3
        suit_groups[s].append(r)
        rank_counts[r] += 1
    for suited_ranks in suit_groups:
        if len(suited_ranks) >= 5:
            sf_high = _find_straight_high(set(suited_ranks))
            if sf_high is not None:
                return (8, sf_high)
            top5 = sorted(suited_ranks, reverse=True)[:5]
            return (5, *top5)
    return _eval_non_flush(rank_counts)


def _exact_showdown_shares(hole_hands: tuple[tuple[int, int], ...], board: tuple[int, ...]) -> list[float]:
    scores = [_eval_7card_rank((*hand, *board)) for hand in hole_hands]
    best = max(scores)
    winners = [idx for idx, s in enumerate(scores) if s == best]
    share = 1.0 / len(winners)
    return [share if idx in winners else 0.0 for idx in range(len(hole_hands))]


def _parse_range_spec(raw_range: list[tuple[str, str, float]]) -> list[tuple[tuple[int, int], float]]:
    parsed: list[tuple[tuple[int, int], float]] = []
    for c1_s, c2_s, weight in raw_range:
        c1, c2 = parse_card(c1_s), parse_card(c2_s)
        hi, lo = (c1, c2) if c1 > c2 else (c2, c1)
        parsed.append(((hi, lo), weight))
    return parsed


def _encode_oracle_payload(
    name: str,
    board_cards: tuple[int, ...],
    player_ranges: list[list[tuple[tuple[int, int], float]]],
    iterations: int,
    seed: int,
) -> dict[str, Any]:
    encoded_ranges = [[[combo_to_index(c1, c2), w] for (c1, c2), w in pr] for pr in player_ranges]
    return {
        "name": name,
        "num_players": len(player_ranges),
        "board_mask": cards_to_mask(board_cards),
        "iterations": iterations,
        "seed": seed,
        "player_ranges": encoded_ranges,
    }


def _iter_valid_deals(
    player_ranges: list[list[tuple[tuple[int, int], float]]],
    board_set: set[int],
) -> Iterable[tuple[tuple[tuple[int, int], ...], set[int], float]]:
    unblocked = [
        [item for item in pr if item[0][0] not in board_set and item[0][1] not in board_set] for pr in player_ranges
    ]
    for choice in itertools.product(*unblocked):
        used = set(board_set)
        combo_weight = 1.0
        hole_hands: list[tuple[int, int]] = []
        collision = False
        for (c1, c2), w in choice:
            if c1 in used or c2 in used:
                collision = True
                break
            used.add(c1)
            used.add(c2)
            combo_weight *= w
            hole_hands.append((c1, c2))
        if not collision and combo_weight > 0.0:
            yield tuple(hole_hands), used, combo_weight


def _exact_river_equity(
    player_ranges: list[list[tuple[tuple[int, int], float]]],
    board5: tuple[int, ...],
) -> list[float]:
    wins = [0.0] * len(player_ranges)
    total_weight = 0.0
    for hole_tuple, _used, combo_weight in _iter_valid_deals(player_ranges, set(board5)):
        shares = _exact_showdown_shares(hole_tuple, board5)
        for p, sh in enumerate(shares):
            wins[p] += combo_weight * sh
        total_weight += combo_weight
    if total_weight <= 0.0:
        raise ValueError("Nenhuma combinacao valida no cenario river")
    return [w / total_weight for w in wins]


def _exact_turn_equity(
    player_ranges: list[list[tuple[tuple[int, int], float]]],
    board4: tuple[int, ...],
) -> list[float]:
    wins = [0.0] * len(player_ranges)
    total_weight = 0.0
    for hole_tuple, used, combo_weight in _iter_valid_deals(player_ranges, set(board4)):
        for river_card in range(52):
            if river_card in used:
                continue
            shares = _exact_showdown_shares(hole_tuple, (*board4, river_card))
            for p, sh in enumerate(shares):
                wins[p] += combo_weight * sh
            total_weight += combo_weight
    if total_weight <= 0.0:
        raise ValueError("Nenhuma combinacao valida no cenario turn")
    return [w / total_weight for w in wins]


def _build_river_oracle_cases() -> list[tuple[str, tuple[int, ...], list[list[tuple[tuple[int, int], float]]]]]:
    """32 cenarios deterministas no River cobrindo todas as 10 classes + wheel + splits + dead cards."""
    specs: list[tuple[str, tuple[str, ...], list[list[tuple[str, str, float]]]]] = [
        ("royal_vs_sf_king", ("As", "Ks", "Qs", "Js", "2c"), [[("Ts", "3d", 1.0)], [("9s", "8s", 1.0)]]),
        ("royal_board_split2", ("As", "Ks", "Qs", "Js", "Ts"), [[("2c", "3d", 1.0)], [("4h", "5c", 1.0)]]),
        ("sf_high_vs_sf_low", ("9h", "8h", "7h", "6h", "2d"), [[("Th", "3c", 1.0)], [("5h", "4c", 1.0)]]),
        ("wheel_sf_vs_6high_sf", ("5d", "4d", "3d", "2d", "Kc"), [[("Ad", "Qc", 1.0)], [("6d", "Jc", 1.0)]]),
        ("wheel_sf_vs_quads", ("5d", "4d", "3d", "2d", "2h"), [[("Ad", "Qc", 1.0)], [("2s", "2c", 1.0)]]),
        ("quads_vs_fullhouse", ("Ac", "Ad", "Ah", "Kd", "2s"), [[("As", "3c", 1.0)], [("Kc", "Kh", 1.0)]]),
        ("quads_board_kicker_win", ("7s", "7h", "7d", "7c", "2s"), [[("As", "3d", 1.0)], [("Kd", "Qh", 1.0)]]),
        ("quads_board_kicker_split", ("7s", "7h", "7d", "7c", "As"), [[("Kd", "3d", 1.0)], [("Qc", "Jh", 1.0)]]),
        ("quads_higher_vs_lower", ("Qs", "Qh", "2d", "2c", "3h"), [[("Qd", "Qc", 1.0)], [("2s", "2h", 1.0)]]),
        ("fh_over_fh_trips", ("Ks", "Kh", "9d", "9c", "2s"), [[("Kd", "3h", 1.0)], [("9s", "9h", 1.0)]]),
        ("fh_two_trips_board", ("Js", "Jh", "Jd", "8s", "8h"), [[("Jc", "2d", 1.0)], [("8d", "8c", 1.0)]]),
        ("fh_trips_vs_two_pair_rank", ("Ts", "Th", "Td", "4s", "4h"), [[("As", "2d", 1.0)], [("9s", "9h", 1.0)]]),
        ("fh_vs_flush", ("Qh", "Jh", "5h", "5d", "2h"), [[("Qc", "Qd", 1.0)], [("Ah", "Kh", 1.0)]]),
        ("flush_kicker_5th", ("Kh", "9h", "6h", "3h", "2d"), [[("5h", "Ac", 1.0)], [("4h", "Ad", 1.0)]]),
        ("flush_nut_vs_second", ("As", "Ts", "7s", "4s", "2c"), [[("Ks", "3d", 1.0)], [("Qs", "Jd", 1.0)]]),
        (
            "flush_board_split3",
            ("As", "Ks", "Js", "8s", "5s"),
            [[("2c", "3d", 1.0)], [("4h", "6d", 1.0)], [("7c", "9h", 1.0)]],
        ),
        ("broadway_vs_wheel", ("Qs", "Jh", "Td", "3c", "2s"), [[("Ac", "Kd", 1.0)], [("5h", "4d", 1.0)]]),
        ("wheel_vs_6high_straight", ("5c", "4d", "3h", "2s", "9d"), [[("Ac", "Kd", 1.0)], [("6c", "Qd", 1.0)]]),
        ("straight_split2", ("9s", "8h", "7d", "6c", "2s"), [[("Ts", "3d", 1.0)], [("Th", "4c", 1.0)]]),
        ("straight_vs_trips", ("Tc", "9d", "8h", "8s", "2c"), [[("Jd", "Qh", 1.0)], [("8c", "2d", 1.0)]]),
        ("trips_set_vs_trips_kicker", ("Kd", "7s", "7h", "2c", "3d"), [[("7d", "4c", 1.0)], [("Kc", "Kh", 1.0)]]),
        ("trips_board_kicker_tie", ("As", "Ah", "Ad", "Ks", "2c"), [[("Qd", "3h", 1.0)], [("Qc", "4d", 1.0)]]),
        ("trips_board_kicker_win", ("9s", "9h", "9d", "4c", "2s"), [[("As", "3d", 1.0)], [("Kd", "Qh", 1.0)]]),
        ("twopair_vs_twopair_2nd", ("As", "Kd", "5h", "3c", "2s"), [[("Ah", "5d", 1.0)], [("Ad", "3s", 1.0)]]),
        ("twopair_kicker_win", ("Qs", "Qh", "8d", "8c", "2s"), [[("As", "3d", 1.0)], [("Kd", "4h", 1.0)]]),
        ("twopair_counterfeit_split", ("Js", "Jh", "Td", "Tc", "As"), [[("4d", "3c", 1.0)], [("9h", "2d", 1.0)]]),
        ("onepair_kicker_3rd", ("As", "9d", "7h", "4c", "2s"), [[("Ah", "Kc", 1.0)], [("Ad", "Qd", 1.0)]]),
        ("onepair_pocket_vs_top", ("Kh", "8d", "6c", "3s", "2h"), [[("As", "Ad", 1.0)], [("Ks", "Qd", 1.0)]]),
        ("highcard_5th_kicker", ("As", "Kd", "Qh", "9c", "2s"), [[("7d", "3c", 1.0)], [("6h", "4d", 1.0)]]),
        (
            "board_split4_play",
            ("As", "Ah", "Ks", "Kh", "Qd"),
            [[("2c", "3d", 1.0)], [("4c", "5d", 1.0)], [("6c", "7d", 1.0)], [("8c", "9d", 1.0)]],
        ),
        (
            "multiway_5p_distinct",
            ("Kd", "Qs", "9h", "4c", "2d"),
            [[("As", "Ad", 1.0)], [("Ks", "Kh", 1.0)], [("Qc", "Qh", 1.0)], [("Jc", "Tc", 1.0)], [("9s", "9c", 1.0)]],
        ),
        (
            "dead_card_range_block",
            ("As", "Kd", "7h", "4c", "2s"),
            [[("Ac", "Ad", 1.0), ("As", "Ah", 1.0)], [("Kc", "Kh", 1.0), ("Kd", "Qs", 1.0)]],
        ),
    ]
    cases: list[tuple[str, tuple[int, ...], list[list[tuple[tuple[int, int], float]]]]] = []
    for name, board_s, ranges_s in specs:
        board5 = tuple(parse_card(c) for c in board_s)
        parsed_ranges = [_parse_range_spec(pr) for pr in ranges_s]
        # Verify at least one valid non-colliding deal exists
        _exact_river_equity(parsed_ranges, board5)
        cases.append((name, board5, parsed_ranges))
    return cases


def _build_turn_oracle_cases() -> list[tuple[str, tuple[int, ...], list[list[tuple[tuple[int, int], float]]]]]:
    """22 cenarios no Turn (14 combos fixos 2-4p + 8 mini-ranges 2-3p)."""
    specs: list[tuple[str, tuple[str, ...], list[list[tuple[str, str, float]]]]] = [
        ("t_aa_vs_kk_dry", ("Qs", "7d", "3c", "2h"), [[("As", "Ah", 1.0)], [("Ks", "Kh", 1.0)]]),
        ("t_flushdraw_vs_toppair", ("Ks", "9s", "4d", "2c"), [[("As", "Qs", 1.0)], [("Kd", "Jd", 1.0)]]),
        ("t_oesd_fd_vs_set", ("9h", "8h", "3d", "2c"), [[("Th", "7h", 1.0)], [("9s", "9c", 1.0)]]),
        ("t_gutshot_vs_overpair", ("Js", "Td", "5c", "2h"), [[("As", "Ks", 1.0)], [("Qs", "Qh", 1.0)]]),
        ("t_trips_vs_fh_draw", ("8s", "8h", "Kd", "4c"), [[("8d", "7d", 1.0)], [("Ks", "Kh", 1.0)]]),
        ("t_wheel_draw_vs_aces", ("5d", "4s", "2c", "Jh"), [[("Ad", "3d", 1.0)], [("As", "Ah", 1.0)]]),
        ("t_chop_likely_board", ("As", "Kd", "Qh", "Jc"), [[("Ts", "2d", 1.0)], [("Th", "3c", 1.0)]]),
        ("t_dead_card_outs", ("7h", "6h", "2d", "9c"), [[("Ah", "Kh", 1.0)], [("Qh", "Jh", 1.0)]]),
        ("t_3p_set_fd_ovp", ("Ts", "6s", "3d", "2h"), [[("6c", "6h", 1.0)], [("As", "Ks", 1.0)], [("Qd", "Qh", 1.0)]]),
        ("t_3p_two_draws", ("Jd", "Td", "4c", "2s"), [[("Qd", "9d", 1.0)], [("Kd", "8d", 1.0)], [("As", "Ah", 1.0)]]),
        (
            "t_3p_dominated_pairs",
            ("Qs", "8d", "5c", "2h"),
            [[("As", "Ad", 1.0)], [("Ks", "Kd", 1.0)], [("Js", "Jd", 1.0)]],
        ),
        (
            "t_4p_action_turn",
            ("9s", "8s", "4d", "2c"),
            [[("As", "Ks", 1.0)], [("9d", "9h", 1.0)], [("Qd", "Td", 1.0)], [("Ah", "Ac", 1.0)]],
        ),
        (
            "t_4p_all_underpairs",
            ("As", "Kd", "Qh", "7c"),
            [[("Js", "Jd", 1.0)], [("Ts", "Td", 1.0)], [("9s", "9d", 1.0)], [("8s", "8d", 1.0)]],
        ),
        (
            "t_4p_straight_vs_chops",
            ("6d", "5d", "4c", "3s"),
            [[("7h", "2h", 1.0)], [("7c", "8c", 1.0)], [("Ad", "Kd", 1.0)], [("Qs", "Qh", 1.0)]],
        ),
        (
            "t_rng_2p_pairs_vs_draws",
            ("Js", "8s", "4d", "2c"),
            [[("As", "Ks", 1.0), ("Ts", "9s", 0.5)], [("Jh", "Jd", 1.0), ("8h", "8c", 1.0)]],
        ),
        (
            "t_rng_2p_ak_vs_qq_tt",
            ("Qd", "9c", "5h", "2s"),
            [[("As", "Ks", 1.0), ("Ah", "Kh", 1.0), ("Ac", "Kc", 1.0)], [("Qs", "Qh", 1.0), ("Ts", "Th", 0.75)]],
        ),
        (
            "t_rng_2p_weighted_bluffs",
            ("Ks", "7h", "4d", "3c"),
            [[("As", "Kd", 1.0), ("Kh", "Qd", 0.5), ("6s", "5s", 0.25)], [("7s", "7d", 1.0), ("4s", "4h", 1.0)]],
        ),
        (
            "t_rng_2p_blocked_combo",
            ("As", "Ks", "7d", "2c"),
            [[("As", "Ad", 1.0), ("Ah", "Ad", 1.0), ("Ac", "Ah", 1.0)], [("Qs", "Js", 1.0), ("Ks", "Qs", 1.0)]],
        ),
        (
            "t_rng_2p_3x3_combos",
            ("Ts", "9s", "5d", "2h"),
            [
                [("As", "Ks", 1.0), ("Qs", "Js", 1.0), ("8s", "7s", 1.0)],
                [("Ah", "Ad", 1.0), ("Kh", "Kd", 1.0), ("Th", "Td", 1.0)],
            ],
        ),
        (
            "t_rng_2p_flush_vs_boatdraw",
            ("Qh", "Jh", "7h", "7d"),
            [[("Ah", "Kh", 1.0), ("Th", "9h", 1.0)], [("Qd", "Qs", 1.0), ("Jd", "Js", 1.0)]],
        ),
        (
            "t_rng_3p_mixed",
            ("Kd", "Td", "4s", "2h"),
            [
                [("Ad", "Jd", 1.0), ("Qd", "Jd", 1.0)],
                [("Ks", "Kh", 1.0), ("Ts", "Th", 1.0)],
                [("As", "Qs", 1.0), ("Ah", "Qh", 0.5)],
            ],
        ),
        (
            "t_rng_3p_sets_vs_ovp",
            ("9s", "6d", "3c", "2h"),
            [
                [("9h", "9d", 1.0), ("6h", "6c", 1.0)],
                [("As", "Ad", 1.0), ("Ks", "Kd", 1.0)],
                [("Qs", "Qd", 1.0), ("Js", "Jd", 1.0)],
            ],
        ),
    ]
    return [(name, tuple(parse_card(c) for c in b), [_parse_range_spec(pr) for pr in rs]) for name, b, rs in specs]


def _score_river_oracle(
    cases: list[tuple[str, tuple[int, ...], list[list[tuple[tuple[int, int], float]]]]],
    results: list[dict[str, Any]],
) -> dict[str, Any]:
    max_err = 0.0
    max_simplex_err = 0.0
    aborted = 0
    worst: dict[str, Any] | None = None
    for (name, board5, pranges), wres in zip(cases, results, strict=True):
        exact = _exact_river_equity(pranges, board5)
        wasm_eq = wres["equities"]
        if wres["aborted"] != 0.0:
            aborted += 1
        simplex_err = abs(sum(wasm_eq) - 1.0)
        max_simplex_err = max(max_simplex_err, simplex_err)
        err = max(abs(a - b) for a, b in zip(wasm_eq, exact, strict=True))
        if err > max_err:
            max_err = err
            worst = {"name": name, "wasm": wasm_eq, "exact": exact, "err": err}
    passed = len(cases) >= 30 and max_err <= ORACLE_RIVER_TOL and max_simplex_err <= SIMPLEX_TOL and aborted == 0
    return {
        "scenarios": len(cases),
        "iterations": ORACLE_RIVER_ITERATIONS,
        "max_abs_err": max_err,
        "max_simplex_err": max_simplex_err,
        "aborted": aborted,
        "tolerance": ORACLE_RIVER_TOL,
        "worst_case": worst,
        "passed": passed,
    }


def _score_turn_oracle(
    cases: list[tuple[str, tuple[int, ...], list[list[tuple[tuple[int, int], float]]]]],
    results: list[dict[str, Any]],
) -> dict[str, Any]:
    max_err = 0.0
    max_se_mc = 0.0
    max_z = 0.0
    max_simplex_err = 0.0
    aborted = 0
    hero_diffs: list[float] = []
    slot_diffs: dict[int, list[float]] = {}
    worst: dict[str, Any] | None = None
    for (name, board4, pranges), wres in zip(cases, results, strict=True):
        exact = _exact_turn_equity(pranges, board4)
        wasm_eq = wres["equities"]
        if wres["aborted"] != 0.0:
            aborted += 1
        simplex_err = abs(sum(wasm_eq) - 1.0)
        max_simplex_err = max(max_simplex_err, simplex_err)
        hero_diffs.append(wasm_eq[0] - exact[0])
        for p, (we, ee) in enumerate(zip(wasm_eq, exact, strict=True)):
            slot_diffs.setdefault(p, []).append(we - ee)
            err = abs(we - ee)
            se = math.sqrt(max(ee * (1.0 - ee), 1e-12) / ORACLE_TURN_ITERATIONS)
            max_se_mc = max(max_se_mc, se)
            max_z = max(max_z, err / se)
            if err > max_err:
                max_err = err
                worst = {"name": name, "player": p, "wasm": we, "exact": ee, "err": err, "se_mc": se}
    hero_mean_bias = sum(hero_diffs) / len(hero_diffs)
    max_slot_abs_bias = max(abs(sum(ds) / len(ds)) for ds in slot_diffs.values())
    passed = (
        len(cases) >= 20
        and max_err <= ORACLE_TURN_MAX_ERR_TOL
        and abs(hero_mean_bias) <= ORACLE_TURN_BIAS_TOL
        and max_simplex_err <= SIMPLEX_TOL
        and aborted == 0
    )
    return {
        "scenarios": len(cases),
        "iterations": ORACLE_TURN_ITERATIONS,
        "max_abs_err": max_err,
        "max_se_mc": max_se_mc,
        "max_z_score": max_z,
        "hero_mean_bias": hero_mean_bias,
        "max_slot_abs_mean_bias": max_slot_abs_bias,
        "max_simplex_err": max_simplex_err,
        "aborted": aborted,
        "tolerance_max_err": ORACLE_TURN_MAX_ERR_TOL,
        "tolerance_bias": ORACLE_TURN_BIAS_TOL,
        "worst_case": worst,
        "passed": passed,
    }


def audit_wasm_multiway_oracle(seed: int = SEED) -> dict[str, Any]:
    """Confronta calculate_multiway_equity_zerocopy contra oraculo exato River e Turn em Python puro."""
    river_cases = _build_river_oracle_cases()
    turn_cases = _build_turn_oracle_cases()
    oracle_payload = [
        *[
            _encode_oracle_payload(name, board5, pranges, ORACLE_RIVER_ITERATIONS, seed + idx)
            for idx, (name, board5, pranges) in enumerate(river_cases)
        ],
        *[
            _encode_oracle_payload(name, board4, pranges, ORACLE_TURN_ITERATIONS, seed + 1000 + idx)
            for idx, (name, board4, pranges) in enumerate(turn_cases)
        ],
    ]
    node_out = _run_node_parity_batch(
        {
            "root": str(RAIZ),
            "matrixCases": [],
            "multiwayCases": [],
            "multiwayOracleCases": oracle_payload,
            "icmCases": [],
        }
    )
    results = node_out["multiwayOracleResults"]
    split = len(river_cases)
    river = _score_river_oracle(river_cases, results[:split])
    turn = _score_turn_oracle(turn_cases, results[split:])
    return {
        "river_exact": river,
        "turn_exact": turn,
        "aborted": river["aborted"] + turn["aborted"],
        "passed": river["passed"] and turn["passed"],
    }


def _build_wasm_and_icm_cases(seed: int) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    rng = random.Random(seed + 101)  # noqa: S311 -- grade deterministica de auditoria  # Record-Id: auditoria-sprint1-pmev
    matrix_cases: list[dict[str, Any]] = []
    for idx in range(100):
        rows = 2 + (idx % 4)
        cols = 2 + ((idx // 4) % 4)
        payoffs = [round(rng.uniform(-2.0, 2.0), 4) for _ in range(rows * cols)]
        matrix_cases.append(
            {
                "algorithm": "pdhg" if idx < 50 else "ogda",
                "rows": rows,
                "cols": cols,
                "payoffs": payoffs,
                "max_iters": 300,
                "tol": 1e-7,
                "theta": 1.0,
                "step_scale": 0.45,
            }
        )

    boards = [0, (1 << 0) | (1 << 13) | (1 << 26), (1 << 4) | (1 << 17) | (1 << 30) | (1 << 43)]
    multiway_cases = [
        {
            "num_players": 2 + (idx % 5),
            "board_mask": boards[idx % len(boards)],
            "iterations": 500,
            "seed": seed + idx,
            "weight": 1.0,
        }
        for idx in range(24)
    ]

    icm_cases: list[dict[str, Any]] = []
    for idx in range(100):
        n_players = 3 + (idx % 7)
        if idx % 10 == 0:
            stacks = [0.0, *[round(rng.uniform(500.0, 5000.0), 1) for _ in range(n_players - 1)]]
        else:
            stacks = [round(rng.uniform(200.0, 10000.0), 1) for _ in range(n_players)]
        if idx % 5 == 0:
            payouts = [100.0]
        else:
            n_paid = min(n_players, 2 + (idx % 4))
            raw_p = sorted((round(rng.uniform(5.0, 60.0), 2) for _ in range(n_paid)), reverse=True)
            payouts = raw_p
        icm_cases.append({"stacks": stacks, "payouts": payouts})

    return matrix_cases, multiway_cases, icm_cases


def _run_node_parity_batch(payload: dict[str, Any]) -> dict[str, Any]:
    with tempfile.NamedTemporaryFile("w", suffix=".mjs", delete=False, encoding="utf-8") as handle:
        handle.write(_NODE_PARITY_RUNNER)
        runner_path = Path(handle.name)
    try:
        proc = subprocess.run(
            ["node", str(runner_path)],
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            check=False,
            cwd=RAIZ,
            timeout=60,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"Node parity runner failed ({proc.returncode}): {proc.stderr.strip()}")
    finally:
        runner_path.unlink(missing_ok=True)
    return json.loads(proc.stdout)


def _compare_matrix_results(cases: list[dict[str, Any]], wasm_results: list[dict[str, Any]]) -> tuple[float, float]:
    max_err = 0.0
    max_simplex_err = 0.0
    for case, wres in zip(cases, wasm_results, strict=True):
        if case["algorithm"] == "ogda":
            py_res = solve_matrix_game_ogda(
                case["payoffs"],
                case["rows"],
                case["cols"],
                max_iters=case["max_iters"],
                tol=case["tol"],
                step_scale=case["step_scale"],
            )
        else:
            py_res = solve_matrix_game_pdhg(
                case["payoffs"],
                case["rows"],
                case["cols"],
                max_iters=case["max_iters"],
                tol=case["tol"],
                theta=case["theta"],
            )
        errs = [
            abs(wres["game_value"] - py_res.game_value),
            *(abs(a - b) for a, b in zip(wres["hero_strategy"], py_res.hero_strategy, strict=True)),
            *(abs(a - b) for a, b in zip(wres["villain_strategy"], py_res.villain_strategy, strict=True)),
        ]
        max_err = max(max_err, max(errs))
        max_simplex_err = max(
            max_simplex_err,
            abs(sum(wres["hero_strategy"]) - 1.0),
            abs(sum(wres["villain_strategy"]) - 1.0),
            abs(sum(py_res.hero_strategy) - 1.0),
            abs(sum(py_res.villain_strategy) - 1.0),
        )
    return max_err, max_simplex_err


def _compare_multiway_simplex(multiway_results: list[dict[str, Any]]) -> tuple[float, int, bool]:
    max_simplex_err = 0.0
    aborted_count = 0
    in_unit_interval = True
    for res in multiway_results:
        eqs = res["equities"]
        if res["aborted"] != 0.0:
            aborted_count += 1
        if any(not math.isfinite(v) or v < 0.0 or v > 1.0 for v in eqs):
            in_unit_interval = False
        max_simplex_err = max(max_simplex_err, abs(sum(eqs) - 1.0))
    return max_simplex_err, aborted_count, in_unit_interval


def _compare_icm_results(cases: list[dict[str, Any]], ts_results: list[list[float]]) -> tuple[float, float]:
    max_err = 0.0
    max_pool_err = 0.0
    for case, ts_ev in zip(cases, ts_results, strict=True):
        py_ev = calculate_malmuth_harville_icm(case["stacks"], case["payouts"])
        max_err = max(max_err, max(abs(a - b) for a, b in zip(ts_ev, py_ev, strict=True)))
        pool = sum(case["payouts"][: len(case["stacks"])])
        max_pool_err = max(max_pool_err, abs(sum(ts_ev) - pool), abs(sum(py_ev) - pool))
    return max_err, max_pool_err


def audit_wasm_and_icm_parity(seed: int = SEED) -> dict[str, Any]:
    """Audita paridade WASM<->Python (Matrix-Free + Multiway) e TS<->Python (ICM)."""
    matrix_cases, multiway_cases, icm_cases = _build_wasm_and_icm_cases(seed)
    node_payload = {
        "root": str(RAIZ),
        "matrixCases": matrix_cases,
        "multiwayCases": multiway_cases,
        "icmCases": icm_cases,
    }
    node_out = _run_node_parity_batch(node_payload)

    wasm_matrix_err, matrix_simplex_err = _compare_matrix_results(matrix_cases, node_out["matrixResults"])
    mw_simplex_err, mw_aborted, mw_bounds_ok = _compare_multiway_simplex(node_out["multiwayResults"])
    icm_ts_err, icm_pool_err = _compare_icm_results(icm_cases, node_out["icmResults"])
    max_simplex_err = max(matrix_simplex_err, mw_simplex_err)

    passed = (
        len(matrix_cases) >= 100
        and len(icm_cases) >= 100
        and wasm_matrix_err <= WASM_PY_TOL
        and icm_ts_err <= WASM_PY_TOL
        and icm_pool_err <= POOL_CONSERVATION_TOL
        and max_simplex_err <= SIMPLEX_TOL
        and mw_aborted == 0
        and mw_bounds_ok
    )
    return {
        "wasm_matrix_scenarios": len(matrix_cases),
        "wasm_matrix_max_abs_err": wasm_matrix_err,
        "wasm_multiway_scenarios": len(multiway_cases),
        "wasm_multiway_aborted": mw_aborted,
        "wasm_multiway_bounds_ok": mw_bounds_ok,
        "wasm_multiway_max_simplex_err": mw_simplex_err,
        "matrix_max_simplex_err": matrix_simplex_err,
        "max_simplex_err": max_simplex_err,
        "icm_ts_scenarios": len(icm_cases),
        "icm_ts_max_abs_err": icm_ts_err,
        "icm_max_pool_conservation_err": icm_pool_err,
        "tolerance_wasm_py": WASM_PY_TOL,
        "tolerance_simplex": SIMPLEX_TOL,
        "passed": passed,
    }


def _check_h4_frontier() -> dict[str, Any]:
    asym = evaluate_river_defense_mdf(pot=100.0, bet=50.0, delta_rp_def=0.20, s_eff=100.0)
    sym = evaluate_river_defense_mdf(pot=100.0, bet=50.0, delta_rp_def=0.0, s_eff=100.0)
    rejected_invalid = False
    try:
        evaluate_river_defense_mdf(pot=100.0, bet=50.0, delta_rp_def=1.0)
    except ValueError:
        rejected_invalid = True
    passed = (
        asym.is_decoupled
        and asym.mdf_pmev < asym.mdf_linear
        and not sym.is_decoupled
        and abs(sym.mdf_pmev - sym.mdf_linear) <= 1e-12
        and rejected_invalid
    )
    return {
        "asym_mdf_linear": asym.mdf_linear,
        "asym_mdf_pmev": asym.mdf_pmev,
        "sym_abs_diff": abs(sym.mdf_pmev - sym.mdf_linear),
        "invalid_rejected": rejected_invalid,
        "passed": passed,
    }


def _check_h7_frontier() -> dict[str, Any]:
    points = [5.0 + 0.5 * i for i in range(91)]
    results = [evaluate_spr_optionality(s) for s in points]
    short_ok = all(r.omega_value == 0.0 and not r.monotonicity_broken for r in results if r.s_eff_bb < 20.0)
    trans_ok = all(r.monotonicity_broken and r.omega_value <= 0.0 for r in results if 20.0 <= r.s_eff_bb <= 25.0)
    interior_neg = any(r.omega_value < 0.0 for r in results if 20.0 < r.s_eff_bb < 25.0)
    deep = [r for r in results if r.s_eff_bb > 25.0]
    deep_increasing = all(deep[i].omega_value < deep[i + 1].omega_value for i in range(len(deep) - 1))
    deep_pos = all(r.is_strictly_positive for r in deep)
    passed = short_ok and trans_ok and interior_neg and deep_increasing and deep_pos
    return {
        "sweep_points": len(points),
        "short_ok": short_ok,
        "transition_broken_ok": trans_ok and interior_neg,
        "deep_strictly_increasing": deep_increasing and deep_pos,
        "passed": passed,
    }


def _check_h9_frontier() -> dict[str, Any]:
    before = TournamentState(stacks=(3200.0, 1500.0, 900.0, 600.0), payouts=(50.0, 30.0, 20.0))
    net_contrib = 9.0
    pool_before = sum(before.payouts)
    scale = (pool_before + net_contrib) / pool_before
    payouts_after = tuple(p * scale for p in before.payouts)
    lr = evaluate_late_registration(
        LateRegistrationScenario(
            before=before,
            entrant_stack=1500.0,
            net_contribution=net_contrib,
            payouts_after=payouts_after,
        )
    )
    util = evaluate_late_registration_utility(before, entrant_stack=1500.0, buy_in=10.0, rake_pct=0.10)
    bad_pool_rejected = False
    try:
        LateRegistrationScenario(
            before=before,
            entrant_stack=1500.0,
            net_contribution=net_contrib,
            payouts_after=(55.0, 33.0, 25.0),
        )
    except ValueError:
        bad_pool_rejected = True
    bad_shape_rejected = False
    try:
        LateRegistrationScenario(
            before=before,
            entrant_stack=1500.0,
            net_contribution=net_contrib,
            payouts_after=(pool_before + net_contrib - 30.0, 20.0, 10.0),
        )
    except ValueError:
        bad_shape_rejected = True
    passed = (
        lr.conserved
        and abs(lr.conservation_residual) <= POOL_CONSERVATION_TOL
        and util.is_non_conserved_in_utility
        and bad_pool_rejected
        and bad_shape_rejected
    )
    return {
        "conservation_residual": lr.conservation_residual,
        "entrant_bonus": lr.entrant_bonus,
        "utility_non_conserved": util.is_non_conserved_in_utility,
        "bad_pool_rejected": bad_pool_rejected,
        "bad_shape_rejected": bad_shape_rejected,
        "passed": passed,
    }


def _check_h12_frontier() -> dict[str, Any]:
    overfit = evaluate_bic_parsimony(log_lik_d=-100.0, log_lik_f=-99.5, k_d=3, k_f=6, n_samples=1000)
    signal = evaluate_bic_parsimony(log_lik_d=-100.0, log_lik_f=-80.0, k_d=3, k_f=6, n_samples=1000)
    bad_k_rejected = False
    try:
        evaluate_bic_parsimony(log_lik_d=-100.0, log_lik_f=-99.0, k_d=5, k_f=5, n_samples=1000)
    except ValueError:
        bad_k_rejected = True
    passed = (
        not overfit.is_expansion_admissible
        and overfit.delta_bic > 0.0
        and signal.is_expansion_admissible
        and signal.delta_bic < 0.0
        and bad_k_rejected
    )
    return {
        "overfit_delta_bic": overfit.delta_bic,
        "signal_delta_bic": signal.delta_bic,
        "bad_k_rejected": bad_k_rejected,
        "passed": passed,
    }


def audit_formal_frontiers() -> dict[str, Any]:
    """Verifica H4, H7, H9 e H12 com controles positivos e negativos."""
    h4 = _check_h4_frontier()
    h7 = _check_h7_frontier()
    h9 = _check_h9_frontier()
    h12 = _check_h12_frontier()
    return {
        "H4": h4,
        "H7": h7,
        "H9": h9,
        "H12": h12,
        "passed": all(sec["passed"] for sec in (h4, h7, h9, h12)),
    }


def _check_bootstrap_unit_ast() -> bool:
    source = HH_BENCHMARK_PY.read_text(encoding="utf-8")
    tree = ast.parse(source)
    has_group_by_tournament = "n.tournament_id" in source
    has_key_resample = False
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "_bootstrap":
            fn_src = ast.get_source_segment(source, node) or ""
            has_key_resample = "list(por_torneio)" in fn_src and "rng.choice(chaves)" in fn_src
    return has_group_by_tournament and has_key_resample


def audit_bundle_samples_and_bootstrap() -> dict[str, Any]:
    """Audita bundle_sha256, 48 amostras publicas, bootstrap por torneio e fronteira H8."""
    bundle = json.loads(BUNDLE_PATH.read_text(encoding="utf-8"))
    computed_sha = _canonical_bundle_sha256(bundle)
    expected_sha = bundle.get("bundle_sha256")
    sha_match = computed_sha == expected_sha

    benchmark = json.loads(BENCHMARK_PATH.read_text(encoding="utf-8"))
    samples_checked = 0
    max_icm_err = 0.0
    max_chip_err = 0.0
    for estrutura in benchmark["estruturas"]:
        for sample in estrutura["amostras"]:
            stacks = [float(s) for s in sample["stacks"]]
            premios = [float(p) for p in sample["premios"]]
            icm_calc = calculate_malmuth_harville_icm(stacks, premios)
            chip_calc = chip_ev_dollars(stacks, premios)
            max_icm_err = max(max_icm_err, max(abs(a - b) for a, b in zip(icm_calc, sample["icm_ev"], strict=True)))
            max_chip_err = max(max_chip_err, max(abs(a - b) for a, b in zip(chip_calc, sample["chip_ev"], strict=True)))
            samples_checked += 1

    ast_ok = _check_bootstrap_unit_ast()
    synth_structure = CanonicalStructure(
        id="audit-stt3",
        buyin="$1+$0.10",
        table_max=3,
        field=3,
        starting_stack=1000,
        payout_fractions=(0.65, 0.35),
        reference_prize_pool=3.0,
        winner_take_all=False,
        canonical_tournaments=("T0",),
        blind_levels={1: (10, 20, 0)},
    )
    obs = [
        HeroObservation(f"T{t}", t * 10 + h, 1, (1500, 900, 600), 0, 1 + ((t + h) % 3))
        for t in range(6)
        for h in range(3)
    ]
    report = run_benchmark(obs, synth_structure, n_boot=200, seed=SEED)
    dynamic_ok = report.torneios == 6 and report.observacoes == 18

    h8_pairs = load_aula12_pairs()
    h8_reproducible = count_reproducible_pairs([p.contract for p in h8_pairs])

    passed = (
        sha_match
        and bundle.get("seed") == SEED
        and bundle.get("bootstrap_resamples") == 2000
        and samples_checked == 48
        and max_icm_err <= SAMPLES_TOL
        and max_chip_err <= SAMPLES_TOL
        and ast_ok
        and dynamic_ok
        and len(h8_pairs) == EXPECTED_PAIR_COUNT
        and h8_reproducible == 0
    )
    return {
        "bundle_sha256_expected": expected_sha,
        "bundle_sha256_computed": computed_sha,
        "bundle_sha256_match": sha_match,
        "bundle_seed": bundle.get("seed"),
        "bundle_bootstrap_resamples": bundle.get("bootstrap_resamples"),
        "samples_checked": samples_checked,
        "max_icm_err": max_icm_err,
        "max_chip_err": max_chip_err,
        "bootstrap_unit_is_tournament": ast_ok and dynamic_ok,
        "h8_reproducible_pairs": h8_reproducible,
        "h8_total_pairs": len(h8_pairs),
        "passed": passed,
    }


def run_full_audit(seed: int = SEED) -> dict[str, Any]:
    """Executa todos os blocos deterministicos do Sprint Cientifico 1."""
    fgs = audit_fgs_parity(seed)
    wasm_icm = audit_wasm_and_icm_parity(seed)
    oracle = audit_wasm_multiway_oracle(seed)
    frontiers = audit_formal_frontiers()
    bundle = audit_bundle_samples_and_bootstrap()
    valid = all(sec["passed"] for sec in (fgs, wasm_icm, oracle, frontiers, bundle))
    return {
        "schema": "auditoria-sprint1-pmev/v1",
        "seed": seed,
        "valid": valid,
        "verdict": "GO" if valid else "NO-GO",
        "fgs_parity": fgs,
        "wasm_and_icm_parity": wasm_icm,
        "wasm_multiway_oracle": oracle,
        "formal_frontiers": frontiers,
        "bundle_samples_and_bootstrap": bundle,
    }


def _render_markdown(result: dict[str, Any]) -> str:
    fgs = result["fgs_parity"]
    wi = result["wasm_and_icm_parity"]
    oc = result["wasm_multiway_oracle"]
    ocr = oc["river_exact"]
    oct_ = oc["turn_exact"]
    fr = result["formal_frontiers"]
    bd = result["bundle_samples_and_bootstrap"]
    verdict = result["verdict"]
    lines = [
        "---",
        "id: auditoria-sprint1-pmev",
        "tipo: auditoria",
        "escopo: Site -- Sprint Cientifico 1 (100% local, zero Colab/GPU)",
        "autor: Gemini 4 Helium",
        "criado_em: '2026-12-30'",
        "atualizado_em: '2026-12-30'",
        "caminhos:",
        "- scripts/validation/auditar_sprint1_pmev.py",
        "- reports/auditoria_sprint1_pmev.json",
        "- reports/auditoria_sprint1_pmev.md",
        "- data/pmev_evidence_bundle.v1.json",
        "- data/pmev_benchmark_icm_chipev.v1.json",
        "verificado:",
        f"- 'valid={result['valid']} / verdict={verdict} com semente fixa {result['seed']}'",
        f"- 'FGS fast vs exact: {fgs['n_scenarios']} cenarios, max_abs_err={fgs['max_abs_err']:.3e}'",
        f"- 'WASM matrix vs Python: {wi['wasm_matrix_scenarios']} cenarios, max_abs_err={wi['wasm_matrix_max_abs_err']:.3e}'",
        f"- 'WASM multiway oraculo River: {ocr['scenarios']} cenarios, max_abs_err={ocr['max_abs_err']:.3e}, aborted={ocr['aborted']}'",
        f"- 'WASM multiway oraculo Turn: {oct_['scenarios']} cenarios, max_abs_err={oct_['max_abs_err']:.4f}, hero_bias={oct_['hero_mean_bias']:+.4f}'",
        f"- 'TS ICM vs Python: {wi['icm_ts_scenarios']} cenarios, max_abs_err={wi['icm_ts_max_abs_err']:.3e}'",
        f"- '48 amostras publicas: max_icm_err={bd['max_icm_err']:.3e}, max_chip_err={bd['max_chip_err']:.3e}'",
        "nao_verificado:",
        "- 'benchmark cego multi-modelo em Colab A100 (agendado para o Patch 03)'",
        "- 'coleta de campo com 5-10 jogadores/coaches externos (protocolo versionado)'",
        "- 'reproducao externa dos 7 pares H8 em solvers comerciais (0/7 permanece honesto)'",
        "---",
        "",
        f"# Auditoria Sprint Científico 1 (Local) — Veredito: **{verdict}**",
        "",
        f"- **Semente determinística:** `{result['seed']}` | **Rede/GPU:** zero | **valid:** `{result['valid']}`",
        "",
        "| Bloco | Cenários | Erro máximo medido | Tolerância | Status |",
        "| :--- | ---: | ---: | ---: | :--- |",
        f"| FGS fast vs exact | {fgs['n_scenarios']} | `{fgs['max_abs_err']:.3e}` | `<= 1e-8` | `{'PASS' if fgs['passed'] else 'FAIL'}` |",
        f"| FGS conservação pool | {fgs['n_scenarios']} | `{fgs['max_pool_conservation_err']:.3e}` | `<= 1e-9` | `{'PASS' if fgs['passed'] else 'FAIL'}` |",
        f"| WASM Matrix-Free vs Python | {wi['wasm_matrix_scenarios']} | `{wi['wasm_matrix_max_abs_err']:.3e}` | `<= 1e-6` | `{'PASS' if wi['passed'] else 'FAIL'}` |",
        f"| WASM Multiway Simplex | {wi['wasm_multiway_scenarios']} | `{wi['max_simplex_err']:.3e}` | `<= 1e-9` | `{'PASS' if wi['wasm_multiway_aborted'] == 0 else 'FAIL'}` |",
        f"| WASM Multiway Oráculo River (exato) | {ocr['scenarios']} | `{ocr['max_abs_err']:.3e}` | `<= 1e-12` | `{'PASS' if ocr['passed'] else 'FAIL'}` |",
        f"| WASM Multiway Oráculo Turn (exato vs 20k MC) | {oct_['scenarios']} | `{oct_['max_abs_err']:.4f}` (bias `{oct_['hero_mean_bias']:+.4f}`) | `<= 0.015` / `\\|bias\\| <= 0.005` | `{'PASS' if oct_['passed'] else 'FAIL'}` |",
        f"| TS ICM vs Python | {wi['icm_ts_scenarios']} | `{wi['icm_ts_max_abs_err']:.3e}` | `<= 1e-6` | `{'PASS' if wi['passed'] else 'FAIL'}` |",
        f"| 48 amostras públicas (ICM) | {bd['samples_checked']} | `{bd['max_icm_err']:.3e}` | `<= 1e-9` | `{'PASS' if bd['max_icm_err'] <= SAMPLES_TOL else 'FAIL'}` |",
        f"| 48 amostras públicas (ChipEV) | {bd['samples_checked']} | `{bd['max_chip_err']:.3e}` | `<= 1e-9` | `{'PASS' if bd['max_chip_err'] <= SAMPLES_TOL else 'FAIL'}` |",
        f"| Fronteiras H4 / H7 / H9 / H12 | 4 | controles +/- OK | estrito | `{'PASS' if fr['passed'] else 'FAIL'}` |",
        f"| `bundle_sha256` canônico | 1 | match=`{bd['bundle_sha256_match']}` | exato | `{'PASS' if bd['bundle_sha256_match'] else 'FAIL'}` |",
        f"| Bootstrap por torneio | AST + 6×3 | `{bd['bootstrap_unit_is_tournament']}` | `True` | `{'PASS' if bd['bootstrap_unit_is_tournament'] else 'FAIL'}` |",
        f"| Fronteira honesta H8 | {bd['h8_total_pairs']} | `{bd['h8_reproducible_pairs']}/{bd['h8_total_pairs']}` | `0/7` | `HONEST` |",
        "",
    ]
    return "\n".join(lines)


def write_reports(result: dict[str, Any]) -> None:
    REPORT_JSON_PATH.write_text(
        json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    REPORT_MD_PATH.write_text(_render_markdown(result), encoding="utf-8", newline="\n")


def main() -> int:
    result = run_full_audit()
    write_reports(result)
    print(f"[SPRINT1] valid={result['valid']} verdict={result['verdict']} seed={result['seed']}")
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
