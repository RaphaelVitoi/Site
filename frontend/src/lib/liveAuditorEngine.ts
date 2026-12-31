/**
 * IDENTITY: Motor Deterministico Browser do PMev Live Auditor (Onda 2 - 3A)
 * PATH: frontend/src/lib/liveAuditorEngine.ts
 * ROLE: Executa auditoria causal Zero-PII 100% no cliente (sem enviar Hand History
 *       nem nomes de jogadores pela rede), usando Malmuth-Harville exato e RP canonico.
 */

import { calculateMalmuthHarville } from './icmMatrix';
import { premioDeRiscoCanonico } from './perspectiva';
import { applyHRCStructure, parseHRCStructures, type HRCStructureSource } from './hrcStructure';
import { completeField, fieldSetup } from './fieldCompletion';
import type { TournamentSnapshot } from './tournamentContext';
import {
  MAX_AUDITOR_HANDS,
  sanitizeAndParseHandHistory,
  sha256HexSync,
  type HeroAction,
  type IcmRegimeSeal,
  type SanitizedHandRecord,
  type SourceFormat,
} from './hh-sanitizer';

export type { HeroAction };

export const LIVE_AUDITOR_ENGINE_VERSION = 'pmev-live-auditor-browser-v1';

export type CausalAxis = 'risk_advantage' | 'rio_multiway' | 'bounty_offset' | 'edge_collapse';

export type AssumedPresetId = 'ft-9max-50-30-20' | 'ft-6max-40-27-18-15' | 'bubble-4max-50-30-20';

export interface AssumedPayoutPreset {
  id: AssumedPresetId;
  label: string;
  fractions: readonly number[];
  minField: number;
}

export const ASSUMED_PAYOUT_PRESETS: readonly AssumedPayoutPreset[] = [
  { id: 'ft-9max-50-30-20', label: 'FT 9-max (50/30/20)', fractions: [0.5, 0.3, 0.2], minField: 9 },
  { id: 'ft-6max-40-27-18-15', label: 'FT 6-max (40/27/18/15)', fractions: [0.4, 0.27, 0.18, 0.15], minField: 6 },
  { id: 'bubble-4max-50-30-20', label: 'Bolha 4-max (50/30/20)', fractions: [0.5, 0.3, 0.2], minField: 4 },
];

export type AssumedPayoutScenarioConfig =
  | { kind: 'preset'; presetId: AssumedPresetId }
  | { kind: 'hrc-structure'; rawStructureJson: string; structureIndex?: number; remainingPlayersOverride?: number };

export interface NormalizedStackEntry {
  seat_label: string;
  stack_bb: number;
}

export interface AuditLeakSpot {
  hand_index: number;
  source_format: SourceFormat;
  regime_seal: IcmRegimeSeal;
  structure_id: string | null;
  icm_approximation: 'exact_mh' | 'cluster_exact_n10';
  fgs_applied: boolean;
  fgs_ev_t_dollars: number | null;
  hero_position: string;
  villain_position: string;
  hero_stack_bb: number;
  spr: number;
  street: string;
  board: string;
  hero_cards: string | null;
  active_players_in_pot: number;
  is_pko: boolean;
  equity_source: 'hrc_declared' | 'deterministic_hand_model' | 'neutral_baseline';
  raw_equity: number;
  effective_equity: number;
  chip_ev_t_dollars: number;
  icm_ev_t_dollars: number;
  pmev_t_dollars: number;
  bubble_factor: number;
  hero_rp_pct: number;
  villain_rp_pct: number;
  risk_advantage_pp: number;
  mdf_chipev_pct: number;
  mdf_pmev_pct: number;
  mdf_compression_pp: number;
  bounty_ev_t_dollars: number;
  hero_action: HeroAction;
  optimal_action: HeroAction;
  action_evs_t_dollars: Record<HeroAction, number>;
  ev_loss_t_dollars: number;
  ev_loss_pct_buyin: number;
  primary_axis: CausalAxis;
  axis_loss_t_dollars: Record<CausalAxis, number>;
  axis_weights_pct: Record<CausalAxis, number>;
  normalized_stacks: NormalizedStackEntry[];
  table_icm_equities?: number[];
  total_prize_pool?: number;
  causal_explanation: string;
}

export interface AuditFunnel {
  maos_lidas: number;
  maos_sanitizadas: number;
  maos_icm_exato: number;
  maos_icm_cluster_n10: number;
  maos_cenario_assumido: number;
  maos_excluidas_field_parcial: number;
  maos_excluidas_fora_escopo: number;
  pii_tokens_redacted: number;
  truncated_by_limit: boolean;
  tempo_ms: number;
}

export interface LiveAuditReport {
  engine_version: string;
  source_format: SourceFormat;
  session_reproducibility_hash: string;
  zero_pii_verified: true;
  funnel: AuditFunnel;
  total_ev_loss_t_dollars: number;
  total_ev_loss_pct_buyin: number;
  axis_summary: Record<CausalAxis, { ev_loss_t_dollars: number; spot_count: number }>;
  assumed_scenario_meta: {
    active: boolean;
    kind: 'none' | 'preset' | 'hrc-structure';
    label: string;
    disclaimer: string;
  };
  partial_field_notices: {
    count: number;
    seal: IcmRegimeSeal;
    reasons: Record<string, number>;
    note: string;
  };
  out_of_scope_notices: {
    count: number;
    reasons: Record<string, number>;
    note: string;
  };
  top_leaks: AuditLeakSpot[];
}

const PAIR_EQ: Readonly<Record<string, number>> = {
  A: 0.85, K: 0.82, Q: 0.8, J: 0.77, T: 0.75, '9': 0.72, '8': 0.69,
  '7': 0.66, '6': 0.63, '5': 0.6, '4': 0.57, '3': 0.54, '2': 0.5,
};

const RANK_VAL: Readonly<Record<string, number>> = {
  '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8,
  '9': 9, T: 10, J: 11, Q: 12, K: 13, A: 14,
};

function roundTo(val: number, digits: number): number {
  const factor = 10 ** digits;
  return Math.round(val * factor) / factor;
}

function estimatePreflopHuEquity(cards: string): number {
  const r1 = (cards[0] ?? '7').toUpperCase();
  const s1 = (cards[1] ?? 's').toLowerCase();
  const r2 = (cards[2] ?? '2').toUpperCase();
  const s2 = (cards[3] ?? 'o').toLowerCase();
  if (r1 === r2) return PAIR_EQ[r1] ?? 0.55;
  const v1 = RANK_VAL[r1] ?? 7;
  const v2 = RANK_VAL[r2] ?? 6;
  const hi = Math.max(v1, v2);
  const lo = Math.min(v1, v2);
  const gap = hi - lo;
  let base = 0.24 + hi * 0.0185 + lo * 0.0095;
  if (s1 === s2) base += 0.032;
  if (gap === 1) base += 0.022;
  else if (gap === 2) base += 0.01;
  else if (gap >= 5) base -= 0.018;
  return Math.max(0.3, Math.min(0.7, base));
}

function postflopAdjustment(cards: string, board: string): number {
  const heroRanks = [(cards[0] ?? '').toUpperCase(), (cards[2] ?? '').toUpperCase()];
  const heroSuits = [(cards[1] ?? '').toLowerCase(), (cards[3] ?? '').toLowerCase()];
  const boardRanks: string[] = [];
  const boardSuits: string[] = [];
  for (let i = 0; i < board.length; i += 2) {
    boardRanks.push((board[i] ?? '').toUpperCase());
    boardSuits.push((board[i + 1] ?? '').toLowerCase());
  }
  const counts = new Map<string, number>();
  for (const r of [...heroRanks, ...boardRanks]) counts.set(r, (counts.get(r) ?? 0) + 1);
  const maxMult = Math.max(...counts.values());
  const boardHi = Math.max(...boardRanks.map((r) => RANK_VAL[r] ?? 2));
  const suitCounts = new Map<string, number>();
  for (const s of [...heroSuits, ...boardSuits]) suitCounts.set(s, (suitCounts.get(s) ?? 0) + 1);
  const hasFlush = [...suitCounts.values()].some((cnt) => cnt >= 5);
  const hasFlushDraw = [...suitCounts.values()].includes(4) && boardRanks.length < 5;

  if (hasFlush) return 0.34;
  if (maxMult >= 4) return 0.42;
  if (maxMult === 3) return 0.26;
  if ([...counts.values()].filter((c) => c === 2).length >= 2) return 0.16;
  const matched = heroRanks.filter((r) => boardRanks.includes(r));
  if (matched.length > 0) {
    const matchedHi = Math.max(...matched.map((r) => RANK_VAL[r] ?? 2));
    return matchedHi >= boardHi ? 0.1 : 0.02;
  }
  if (hasFlushDraw) return 0.08;
  if (heroRanks[0] === heroRanks[1] && (RANK_VAL[heroRanks[0] ?? '2'] ?? 2) > boardHi) return 0.14;
  return -0.1;
}

function edgeShortstackWeight(stackBb: number): number {
  if (stackBb <= 12) return 14;
  if (stackBb <= 18) return 6;
  return 0;
}

function resolveHandEquity(hand: SanitizedHandRecord): { eq: number; source: AuditLeakSpot['equity_source'] } {
  if (hand.hrcDeclaredEquity !== null) {
    return { eq: Math.max(0.01, Math.min(0.99, hand.hrcDeclaredEquity)), source: 'hrc_declared' };
  }
  const nPot = Math.max(2, hand.activePlayersInPot);
  if (hand.heroCards?.length === 4) {
    let eq = estimatePreflopHuEquity(hand.heroCards);
    if (hand.board.length >= 6) {
      eq = Math.max(0.05, Math.min(0.96, eq + postflopAdjustment(hand.heroCards, hand.board)));
    }
    if (nPot > 2) eq = eq ** (1 + 0.35 * (nPot - 2));
    return { eq: Math.max(0.03, Math.min(0.97, eq)), source: 'deterministic_hand_model' };
  }
  return { eq: Math.max(0.08, Math.min(0.5, 0.5 / (1 + 0.25 * (nPot - 2)))), source: 'neutral_baseline' };
}

function reduceStacksDeterministic(
  stacks: number[],
  heroIdx: number,
  villainIdx: number,
): { stacks: number[]; heroIdx: number; villainIdx: number; mode: 'exact_mh' | 'cluster_exact_n10' } {
  if (stacks.length <= 10) {
    return { stacks: [...stacks], heroIdx, villainIdx, mode: 'exact_mh' };
  }
  const others = stacks.filter((_, i) => i !== heroIdx && i !== villainIdx).sort((a, b) => b - a);
  const buckets = 8;
  const chunkSize = Math.max(1, Math.ceil(others.length / buckets));
  const pooled: number[] = [];
  for (let start = 0; start < others.length; start += chunkSize) {
    const grp = others.slice(start, start + chunkSize);
    if (grp.length > 0) pooled.push(grp.reduce((a, b) => a + b, 0));
  }
  return {
    stacks: [stacks[heroIdx] ?? 1, stacks[villainIdx] ?? 1, ...pooled.slice(0, buckets)],
    heroIdx: 0,
    villainIdx: 1,
    mode: 'cluster_exact_n10',
  };
}

function icmCached(stacks: number[], payouts: number[], cache: Map<string, number[]>): number[] {
  const key = `${stacks.map((s) => s.toFixed(3)).join(',')}|${payouts.map((p) => p.toFixed(4)).join(',')}`;
  const hit = cache.get(key);
  if (hit) return hit;
  const ev = calculateMalmuthHarville(stacks, payouts);
  if (cache.size < 4096) cache.set(key, ev);
  return ev;
}

function forcedPosts(
  stacks: number[],
  ante: number,
  sbSeat: number,
  sb: number,
  bbSeat: number,
  bb: number,
): number[] {
  return stacks.map((st, idx) => {
    if (st <= 0) return 0;
    let forced = ante;
    if (idx === sbSeat) forced += sb;
    else if (idx === bbSeat) forced += bb;
    return Math.min(st, forced);
  });
}

function showdownNextStacks(stacks: number[], posts: number[], pot: number, winner: number): number[] {
  const nxt = stacks.map((st, i) => st - (posts[i] ?? 0));
  nxt[winner] = (nxt[winner] ?? 0) + pot;
  return nxt;
}

function clashNextStacks(stacks: number[], seatA: number, seatB: number, eff: number, aWins: boolean): number[] {
  const nxt = [...stacks];
  nxt[seatA] = (nxt[seatA] ?? 0) + (aWins ? eff : -eff);
  nxt[seatB] = (nxt[seatB] ?? 0) + (aWins ? -eff : eff);
  return nxt;
}

function fgsSeats(active: number[]): { sbSeat: number; bbSeat: number; opener: number } {
  const btnSeat = active[0] ?? 0;
  const sbSeat = active.length === 2 ? btnSeat : (active[1] ?? 1);
  const bbSeat = active.length === 2 ? (active[1] ?? 1) : (active[2] ?? 2);
  const opener = active.length === 2 ? sbSeat : btnSeat;
  return { sbSeat, bbSeat, opener };
}

function addShowdownBranches(
  stacks: number[],
  n: number,
  pPot: number,
  posts: number[],
  addBranch: (weight: number, nextStacks: number[]) => void,
): void {
  const pot = posts.reduce((a, b) => a + b, 0);
  if (pot <= 0) {
    addBranch(pPot, stacks);
    return;
  }
  for (let winner = 0; winner < n; winner++) {
    const contrib = posts[winner] ?? 0;
    if (contrib <= 0) continue;
    addBranch(pPot * (contrib / pot), showdownNextStacks(stacks, posts, pot, winner));
  }
}

/**
 * Porte exato de FGS depth=1 (engine/pmev_fgs.py:_transition_branches) para 3-4 jogadores.
 * Martingala exata sem drift de fichas; soma das equidades conserva o prize pool.
 */
function calculateFgsDepth1(
  stacks: number[],
  payouts: number[],
  params: { sb: number; bb: number; ante: number; buttonIdx: number; pBvbClash?: number; pBbDefend?: number },
  cache: Map<string, number[]>,
): number[] {
  const n = stacks.length;
  const { sb, bb, ante, buttonIdx, pBvbClash = 0.35, pBbDefend = 0.25 } = params;
  if (sb <= 0 && bb <= 0 && ante <= 0) return icmCached(stacks, payouts, cache);
  const start = ((buttonIdx % n) + n) % n;
  const active: number[] = [];
  for (let off = 0; off < n; off++) {
    const idx = (start + off) % n;
    if ((stacks[idx] ?? 0) > 0) active.push(idx);
  }
  if (active.length <= 1) return icmCached(stacks, payouts, cache);

  const { sbSeat, bbSeat, opener } = fgsSeats(active);
  const pPot = Math.max(0, 1 - pBvbClash - pBbDefend);

  const ev = new Array<number>(n).fill(0);
  const addBranch = (weight: number, nextStacks: number[]) => {
    if (weight <= 0) return;
    const sub = icmCached(nextStacks, payouts, cache);
    for (let i = 0; i < n; i++) ev[i] = (ev[i] ?? 0) + weight * (sub[i] ?? 0);
  };

  if (pPot > 0) {
    addShowdownBranches(stacks, n, pPot, forcedPosts(stacks, ante, sbSeat, sb, bbSeat, bb), addBranch);
  }

  const addClash = (seatA: number, seatB: number, prob: number, cap: number) => {
    if (prob <= 0) return;
    const eff = Math.min(stacks[seatA] ?? 0, stacks[seatB] ?? 0, cap);
    if (eff <= 0) {
      addBranch(prob, stacks);
      return;
    }
    addBranch(0.5 * prob, clashNextStacks(stacks, seatA, seatB, eff, true));
    addBranch(0.5 * prob, clashNextStacks(stacks, seatA, seatB, eff, false));
  };

  addClash(sbSeat, bbSeat, pBvbClash, Math.max(sb + bb, 2.5 * bb));
  addClash(opener, bbSeat, pBbDefend, Math.max(bb, 3.0 * bb));
  return ev;
}

function jandaVitoiDefense(pot: number, bet: number, bf: number): { mdfChipEv: number; mdfPmev: number } {
  if (pot <= 0 || bet <= 0) return { mdfChipEv: 1, mdfPmev: 1 };
  const safeBf = Math.max(1, bf);
  const eChip = bet / (pot + 2 * bet);
  const mdfChip = pot / (pot + bet);
  const ePmev = (bet * safeBf) / (pot + bet + bet * safeBf);
  const deltaRp = Math.min(0.9999, Math.max(0, ePmev - eChip));
  const denom = (pot + bet) * (1 - deltaRp);
  const mdfPmev = denom <= 0 ? 0 : Math.max(0, Math.min(1, (pot - deltaRp * (pot + bet)) / denom));
  return { mdfChipEv: mdfChip, mdfPmev };
}

function icmEvHeroGains(
  rStacks: number[],
  payouts: number[],
  cache: Map<string, number[]>,
  hIdx: number,
  vIdx: number,
  amount: number,
): number {
  const stacks = [...rStacks];
  stacks[hIdx] = (stacks[hIdx] ?? 0) + amount;
  stacks[vIdx] = Math.max(0, (stacks[vIdx] ?? 0) - amount);
  return icmCached(stacks, payouts, cache)[hIdx] ?? 0;
}

function icmEvHeroLoses(
  rStacks: number[],
  payouts: number[],
  cache: Map<string, number[]>,
  hIdx: number,
  vIdx: number,
  amount: number,
): number {
  const stacks = [...rStacks];
  stacks[hIdx] = Math.max(0, (stacks[hIdx] ?? 0) - amount);
  stacks[vIdx] = (stacks[vIdx] ?? 0) + amount;
  return icmCached(stacks, payouts, cache)[hIdx] ?? 0;
}

function resolveBountyContext(
  hand: SanitizedHandRecord,
  rpHero: number,
  equityRaw: number,
): { bountyActive: boolean; bountyRpOffset: number; bountyEvT: number } {
  const heroCovers = (hand.stacks[hand.heroIdx] ?? 0) >= (hand.stacks[hand.primaryVillainIdx] ?? 0);
  const villainBounty = hand.bounties[hand.primaryVillainIdx] ?? 0;
  const bountyActive = hand.isPko && heroCovers && villainBounty > 0;
  const bountyRpOffset = bountyActive
    ? Math.min(Math.max(0, rpHero), (villainBounty / Math.max(hand.buyinUsd, 1)) * 12)
    : 0;
  const bountyEvT = bountyActive ? equityRaw * (villainBounty * 0.5) : 0;
  return { bountyActive, bountyRpOffset, bountyEvT };
}

interface FoldOrbitContext {
  hand: SanitizedHandRecord;
  rStacks: number[];
  payouts: number[];
  cache: Map<string, number[]>;
  hIdx: number;
  vIdx: number;
  fgsApplied: boolean;
  fgsEv: number | null;
  icmEv: number;
  stackBb: number;
}

function foldEvWithOrbit(ctx: FoldOrbitContext): number {
  const { hand, rStacks, payouts, cache, hIdx, vIdx, fgsApplied, fgsEv, icmEv, stackBb } = ctx;
  const foldLoss = Math.min(rStacks[hIdx] ?? 0, Math.max(0, hand.heroInvestedChips));
  const foldStacks = [...rStacks];
  foldStacks[hIdx] = Math.max(0, (foldStacks[hIdx] ?? 0) - foldLoss);
  foldStacks[vIdx] = (foldStacks[vIdx] ?? 0) + foldLoss;
  const evFoldBase = icmCached(foldStacks, payouts, cache)[hIdx] ?? 0;
  if (fgsApplied && fgsEv !== null) {
    return evFoldBase + Math.min(0, fgsEv - icmEv);
  }
  if (stackBb >= 15) return evFoldBase;
  const orbitCost =
    (hand.smallBlind + hand.bigBlind + hand.ante * hand.tablePlayerCount) / Math.max(2, hand.tablePlayerCount);
  const driftStacks = [...foldStacks];
  driftStacks[hIdx] = Math.max(0, (driftStacks[hIdx] ?? 0) - orbitCost);
  driftStacks[vIdx] = (driftStacks[vIdx] ?? 0) + orbitCost;
  const evDrift = icmCached(driftStacks, payouts, cache)[hIdx] ?? 0;
  return evFoldBase + Math.min(0, evDrift - evFoldBase) * (1 - stackBb / 15);
}

interface CausalExplanationContext {
  hand: SanitizedHandRecord;
  bfHero: number;
  effectiveHeroRp: number;
  rpVillain: number;
  optimalAction: HeroAction;
  evLossT: number;
  evLossPctBi: number;
  mdfCompressionPp: number;
  rioPenaltyEq: number;
  bountyEvT: number;
  bountyActive: boolean;
}

function buildCausalExplanation(ctx: CausalExplanationContext): string {
  const {
    hand,
    bfHero,
    effectiveHeroRp,
    rpVillain,
    optimalAction,
    evLossT,
    evLossPctBi,
    mdfCompressionPp,
    rioPenaltyEq,
    bountyEvT,
    bountyActive,
  } = ctx;
  if (evLossT <= 1e-4) {
    return `${hand.heroAction} alinhado à direção ótima determinística (BF ${bfHero.toFixed(2)}, RP ${effectiveHeroRp.toFixed(1)}%).`;
  }
  const bountyNote = bountyActive ? `; bounty EV +${bountyEvT.toFixed(2)} T$` : '';
  const rioNote =
    hand.activePlayersInPot >= 3
      ? `; penalidade RIO -${(rioPenaltyEq * 100).toFixed(1)} p.p. (${hand.activePlayersInPot} jogadores)`
      : '';
  return `BF ${bfHero.toFixed(2)} (RP Hero ${effectiveHeroRp.toFixed(1)}% vs Vilão ${rpVillain.toFixed(1)}%) torna ${hand.heroAction} -${evLossT.toFixed(2)} T$ (-${evLossPctBi.toFixed(1)}% BI) vs ${optimalAction}; compressão MDF ${mdfCompressionPp.toFixed(1)} p.p.${rioNote}${bountyNote}.`;
}

interface FgsState {
  fgsEv: number | null;
  fgsApplied: boolean;
}

function resolveFgsState(
  hand: SanitizedHandRecord,
  rStacks: number[],
  payouts: number[],
  cache: Map<string, number[]>,
  reducedMode: string,
  icmEv: number,
  hIdx: number,
): FgsState {
  const eligible = rStacks.length >= 3 && rStacks.length <= 4 && hand.bigBlind > 0 && reducedMode === 'exact_mh';
  if (!eligible) return { fgsEv: null, fgsApplied: false };
  const fgsVec = calculateFgsDepth1(
    rStacks,
    payouts,
    { sb: hand.smallBlind, bb: hand.bigBlind, ante: hand.ante, buttonIdx: hand.buttonIdx % rStacks.length },
    cache,
  );
  return { fgsEv: fgsVec[hIdx] ?? icmEv, fgsApplied: true };
}

function auditSingleHand(hand: SanitizedHandRecord, cache: Map<string, number[]>): AuditLeakSpot {
  const reduced = reduceStacksDeterministic(hand.stacks, hand.heroIdx, hand.primaryVillainIdx);
  const rStacks = reduced.stacks;
  const hIdx = reduced.heroIdx;
  const vIdx = reduced.villainIdx;
  const payouts = hand.payouts.slice(0, rStacks.length);
  const pool = payouts.reduce((a, b) => a + b, 0);
  const totalChips = Math.max(1e-9, rStacks.reduce((a, b) => a + b, 0));

  const baseIcm = icmCached(rStacks, payouts, cache);
  const chipEv = ((rStacks[hIdx] ?? 0) / totalChips) * pool;
  const icmEv = baseIcm[hIdx] ?? 0;
  const effStack = Math.min(rStacks[hIdx] ?? 0, rStacks[vIdx] ?? 0);

  const { fgsEv, fgsApplied } = resolveFgsState(hand, rStacks, payouts, cache, reduced.mode, icmEv, hIdx);

  const winAllin = [...rStacks];
  winAllin[hIdx] = (winAllin[hIdx] ?? 0) + effStack;
  winAllin[vIdx] = Math.max(0, (winAllin[vIdx] ?? 0) - effStack);
  const evWinAllin = icmCached(winAllin, payouts, cache);

  const loseAllin = [...rStacks];
  loseAllin[hIdx] = Math.max(0, (loseAllin[hIdx] ?? 0) - effStack);
  loseAllin[vIdx] = (loseAllin[vIdx] ?? 0) + effStack;
  const evLoseAllin = icmCached(loseAllin, payouts, cache);

  const deltaWinH = Math.max(1e-6, (evWinAllin[hIdx] ?? 0) - icmEv);
  const deltaLoseH = Math.max(1e-6, icmEv - (evLoseAllin[hIdx] ?? 0));
  const bfHero = deltaLoseH / deltaWinH;

  const baseVilIcm = baseIcm[vIdx] ?? 0;
  const deltaWinV = Math.max(1e-6, (evLoseAllin[vIdx] ?? 0) - baseVilIcm);
  const deltaLoseV = Math.max(1e-6, baseVilIcm - (evWinAllin[vIdx] ?? 0));
  const bfVillain = deltaLoseV / deltaWinV;

  const potOddsRaw = hand.betToCallChips / Math.max(1e-6, hand.potChips + 2 * hand.betToCallChips);
  const potOdds = Math.min(0.5, Math.max(0.05, potOddsRaw));
  const rpHero = premioDeRiscoCanonico(bfHero, potOdds);
  const rpVillain = premioDeRiscoCanonico(bfVillain, potOdds);

  const { eq: equityRaw, source: equitySource } = resolveHandEquity(hand);
  const { bountyActive, bountyRpOffset, bountyEvT } = resolveBountyContext(hand, rpHero, equityRaw);
  const effectiveHeroRp = Math.max(0, rpHero - bountyRpOffset);
  const riskAdvantagePp = rpVillain - effectiveHeroRp;

  let rioPenaltyEq = 0;
  if (hand.activePlayersInPot >= 3) {
    const kOpp = hand.activePlayersInPot - 1;
    rioPenaltyEq = Math.min(0.25, (kOpp * kOpp - 1) * 0.025 * (1 + Math.max(0, effectiveHeroRp) / 30));
  }
  const effectiveEquity = Math.max(0.01, Math.min(0.99, equityRaw - rioPenaltyEq));

  const { mdfChipEv, mdfPmev } = jandaVitoiDefense(hand.potChips, Math.max(hand.betToCallChips, hand.bigBlind), Math.max(1, bfHero));
  const mdfCompressionPp = Math.max(0, (mdfChipEv - mdfPmev) * 100);
  const stackBb = (hand.stacks[hand.heroIdx] ?? 0) / Math.max(hand.bigBlind, 1e-6);
  const spr = effStack / Math.max(hand.potChips, hand.bigBlind);

  const riskCall = Math.min(effStack, Math.max(hand.bigBlind * 0.5, hand.betToCallChips));
  const potWinCall = Math.min(effStack, Math.max(riskCall, hand.potChips * 0.65));
  const evCallWin = icmEvHeroGains(rStacks, payouts, cache, hIdx, vIdx, potWinCall);
  const evCallLose = icmEvHeroLoses(rStacks, payouts, cache, hIdx, vIdx, riskCall);
  const evFoldT = foldEvWithOrbit({ hand, rStacks, payouts, cache, hIdx, vIdx, fgsApplied, fgsEv, icmEv, stackBb });

  const rioLossT = Math.max(0, (equityRaw - effectiveEquity) * Math.max(0, evCallWin - evCallLose));
  const evCallT = effectiveEquity * evCallWin + (1 - effectiveEquity) * evCallLose + bountyEvT;

  const baseFe = 0.16 + 0.012 * Math.max(0, rpVillain) + (riskAdvantagePp > 5 ? 0.06 : 0);
  const foldEquity = Math.min(0.72, Math.max(0.12, baseFe / Math.max(1, (hand.activePlayersInPot - 1) * 0.75)));
  const shoveWinPot = Math.min(effStack, Math.max(hand.potChips, hand.bigBlind * 1.5));
  const evShoveFold = icmEvHeroGains(rStacks, payouts, cache, hIdx, vIdx, shoveWinPot);
  const evShoveCalled = effectiveEquity * (evWinAllin[hIdx] ?? 0) + (1 - effectiveEquity) * (evLoseAllin[hIdx] ?? 0) + bountyEvT;
  const evRaiseShoveT = foldEquity * evShoveFold + (1 - foldEquity) * evShoveCalled;

  const actionEvs: Record<HeroAction, number> = {
    FOLD: roundTo(evFoldT, 4),
    CALL: roundTo(evCallT, 4),
    RAISE_SHOVE: roundTo(evRaiseShoveT, 4),
  };
  let optimalAction: HeroAction = 'FOLD';
  if (actionEvs.CALL > actionEvs[optimalAction]) optimalAction = 'CALL';
  if (actionEvs.RAISE_SHOVE > actionEvs[optimalAction]) optimalAction = 'RAISE_SHOVE';

  const heroEv = actionEvs[hand.heroAction];
  const evLossT = roundTo(Math.max(0, actionEvs[optimalAction] - heroEv), 4);
  const evLossPctBi = roundTo((evLossT / Math.max(hand.buyinUsd, 0.01)) * 100, 2);

  const edgePenalty = mdfCompressionPp * 0.55 + edgeShortstackWeight(stackBb) + (spr <= 2.5 ? 4 : 0);
  const rawWeights: Record<CausalAxis, number> = {
    risk_advantage: Math.max(0, Math.abs(effectiveHeroRp) * 0.8 + Math.abs(riskAdvantagePp) * 0.6),
    rio_multiway: hand.activePlayersInPot >= 3 ? Math.max(0, rioLossT * 18) : 0,
    bounty_offset: bountyActive ? Math.max(0, bountyEvT * 4.5) : 0,
    edge_collapse: Math.max(0, edgePenalty),
  };
  let totalW = rawWeights.risk_advantage + rawWeights.rio_multiway + rawWeights.bounty_offset + rawWeights.edge_collapse;
  if (totalW <= 1e-9) {
    rawWeights.risk_advantage = 1;
    totalW = 1;
  }

  let primaryAxis: CausalAxis = 'risk_advantage';
  for (const ax of ['rio_multiway', 'bounty_offset', 'edge_collapse'] as const) {
    if (rawWeights[ax] > rawWeights[primaryAxis]) primaryAxis = ax;
  }

  const axisWeightsPct: Record<CausalAxis, number> = {
    risk_advantage: roundTo((rawWeights.risk_advantage / totalW) * 100, 2),
    rio_multiway: roundTo((rawWeights.rio_multiway / totalW) * 100, 2),
    bounty_offset: roundTo((rawWeights.bounty_offset / totalW) * 100, 2),
    edge_collapse: roundTo((rawWeights.edge_collapse / totalW) * 100, 2),
  };
  const axisLossT: Record<CausalAxis, number> = {
    risk_advantage: roundTo(evLossT * (rawWeights.risk_advantage / totalW), 4),
    rio_multiway: roundTo(evLossT * (rawWeights.rio_multiway / totalW), 4),
    bounty_offset: roundTo(evLossT * (rawWeights.bounty_offset / totalW), 4),
    edge_collapse: roundTo(evLossT * (rawWeights.edge_collapse / totalW), 4),
  };

  const causalExplanation = buildCausalExplanation({
    hand,
    bfHero,
    effectiveHeroRp,
    rpVillain,
    optimalAction,
    evLossT,
    evLossPctBi,
    mdfCompressionPp,
    rioPenaltyEq,
    bountyEvT,
    bountyActive,
  });

  const effectiveSeal: IcmRegimeSeal =
    reduced.mode === 'cluster_exact_n10' && hand.regimeSeal === 'EXACT_ICM_STATE'
      ? 'EXACT_FIELD_CLUSTER_N10'
      : hand.regimeSeal;
  // Convencao uniforme (Patch 04): pmev_t_dollars e sempre o EV pos-decisao da acao otima
  // deterministica (ja incorporando drift FGS d=1 no ramo FOLD); fgs_ev_t_dollars preserva o pre-decisao.
  const pmevRef = actionEvs[optimalAction];

  return {
    hand_index: hand.handIndex,
    source_format: hand.sourceFormat,
    regime_seal: effectiveSeal,
    structure_id: hand.structureId,
    icm_approximation: reduced.mode,
    fgs_applied: fgsApplied,
    fgs_ev_t_dollars: fgsEv !== null ? roundTo(fgsEv, 4) : null,
    hero_position: hand.heroPosition,
    villain_position: hand.villainPosition,
    hero_stack_bb: roundTo(stackBb, 2),
    spr: roundTo(spr, 2),
    street: hand.street,
    board: hand.board,
    hero_cards: hand.heroCards,
    active_players_in_pot: hand.activePlayersInPot,
    is_pko: hand.isPko,
    equity_source: equitySource,
    raw_equity: roundTo(equityRaw, 4),
    effective_equity: roundTo(effectiveEquity, 4),
    chip_ev_t_dollars: roundTo(chipEv, 4),
    icm_ev_t_dollars: roundTo(icmEv, 4),
    pmev_t_dollars: pmevRef,
    bubble_factor: roundTo(bfHero, 3),
    hero_rp_pct: roundTo(effectiveHeroRp, 2),
    villain_rp_pct: roundTo(rpVillain, 2),
    risk_advantage_pp: roundTo(riskAdvantagePp, 2),
    mdf_chipev_pct: roundTo(mdfChipEv * 100, 2),
    mdf_pmev_pct: roundTo(mdfPmev * 100, 2),
    mdf_compression_pp: roundTo(mdfCompressionPp, 2),
    bounty_ev_t_dollars: roundTo(bountyEvT, 4),
    hero_action: hand.heroAction,
    optimal_action: optimalAction,
    action_evs_t_dollars: actionEvs,
    ev_loss_t_dollars: evLossT,
    ev_loss_pct_buyin: evLossPctBi,
    primary_axis: primaryAxis,
    axis_loss_t_dollars: axisLossT,
    axis_weights_pct: axisWeightsPct,
    normalized_stacks: hand.stacks.slice(0, 9).map((st, idx) => ({
      seat_label: hand.seatLabels[idx] ?? `Villain_${idx}`,
      stack_bb: roundTo(st / Math.max(hand.bigBlind, 1e-6), 2),
    })),
    table_icm_equities: baseIcm.map((v) => roundTo(v, 4)),
    total_prize_pool: roundTo(pool, 4),
    causal_explanation: causalExplanation,
  };
}

function applyHrcStructureToPartialHand(
  hand: SanitizedHandRecord,
  structure: HRCStructureSource,
  remainingPlayersOverride?: number,
): SanitizedHandRecord {
  const intStacks = hand.stacks.map((s) => Math.max(1, Math.round(s)));
  const tableChips = intStacks.reduce((sum, s) => sum + s, 0);
  const tol = Math.max(1, 0.005 * structure.chips);

  // Caso 1: estrutura HRC prova que a mesa atual contem 100% das fichas (mesa final real).
  if (Math.abs(tableChips - structure.chips) <= tol) {
    const promotedSeal: IcmRegimeSeal = hand.stacks.length <= 10 ? 'EXACT_ICM_STATE' : 'EXACT_FIELD_CLUSTER_N10';
    return {
      ...hand,
      regimeSeal: promotedSeal,
      exclusionReason: null,
      structureId: `hrc-structure:${structure.name}`,
      payouts: structure.fullPrizes.slice(0, hand.stacks.length),
    };
  }

  // Caso 2: mesa menor que o total da estrutura -> completa field via fieldCompletion.ts (selo ASSUMED).
  if (tableChips < structure.chips) {
    try {
      const selectedIds = intStacks.map((_, idx) => `seat_${idx + 1}`);
      const baseSnapshot: TournamentSnapshot = {
        rawInput: '',
        sourceFormat: 'hand-history',
        tournamentType: 'MTT',
        variant: 'NLHE',
        stackUnit: 'chips',
        bigBlind: Math.max(1, Math.round(hand.bigBlind)),
        players: intStacks.map((stack, idx) => ({
          id: selectedIds[idx] ?? `seat_${idx + 1}`,
          name: hand.seatLabels[idx] ?? `Villain_${idx}`,
          stack,
          seat: idx + 1,
        })),
        suggestedPlayerIds: selectedIds,
      };
      const withStructure = applyHRCStructure(baseSnapshot, {
        ...structure,
        chips: Math.round(structure.chips),
      });
      const setup = fieldSetup(withStructure, selectedIds, withStructure.bigBlind);
      const rawRemaining =
        remainingPlayersOverride && Number.isSafeInteger(remainingPlayersOverride)
          ? remainingPlayersOverride
          : setup.suggestedCount;
      const clampedRemaining = Math.max(hand.stacks.length, Math.min(10000, rawRemaining));
      const completed = completeField(
        withStructure,
        selectedIds,
        clampedRemaining,
        'table-mean-estimate',
        withStructure.bigBlind,
      );
      const completedStacks = completed.players.map((p) => p.stack);
      const completedLabels = completed.players.map((_, idx) =>
        idx < hand.seatLabels.length ? (hand.seatLabels[idx] ?? `Villain_${idx}`) : `Villain_${idx}`,
      );
      const completedBounties = completedStacks.map((_, idx) => hand.bounties[idx] ?? 0);
      return {
        ...hand,
        regimeSeal: 'ASSUMED_PAYOUT_SCENARIO',
        exclusionReason: null,
        structureId: `hrc-field-completion:${structure.name}`,
        stacks: completedStacks,
        seatLabels: completedLabels,
        bounties: completedBounties,
        payouts: completed.prizes ?? structure.fullPrizes.slice(0, completedStacks.length),
        isPko: hand.isPko || Boolean(structure.bountyType?.toLowerCase().includes('pko')),
      };
    } catch {
      return {
        ...hand,
        exclusionReason: 'hrc_field_completion_failed',
      };
    }
  }

  return {
    ...hand,
    exclusionReason: 'hrc_structure_chips_mismatch',
  };
}

function applyAssumedScenario(
  hands: SanitizedHandRecord[],
  config?: AssumedPayoutScenarioConfig,
): { hands: SanitizedHandRecord[]; meta: LiveAuditReport['assumed_scenario_meta'] } {
  if (!config) {
    return {
      hands,
      meta: { active: false, kind: 'none', label: '', disclaimer: '' },
    };
  }
  if (config.kind === 'preset') {
    const preset = ASSUMED_PAYOUT_PRESETS.find((p) => p.id === config.presetId);
    if (!preset) throw new Error('Preset de premiação desconhecido.');
    const transformed = hands.map((h) => {
      if (h.regimeSeal !== 'PARTIAL_FIELD_ESTIMATE') return h;
      const pool = Math.max(1, h.buyinUsd * Math.max(h.stacks.length, preset.minField));
      const payouts = preset.fractions.slice(0, h.stacks.length).map((f) => f * pool);
      return {
        ...h,
        regimeSeal: 'ASSUMED_PAYOUT_SCENARIO' as IcmRegimeSeal,
        exclusionReason: null,
        structureId: `assumed-preset:${preset.id}`,
        payouts,
      };
    });
    return {
      hands: transformed,
      meta: {
        active: true,
        kind: 'preset',
        label: preset.label,
        disclaimer: 'Premiação assumida pelo usuário (não medida da HH). Mãos promovidas nunca entram em ICM Exato.',
      },
    };
  }

  const structures = parseHRCStructures(config.rawStructureJson);
  const chosen = structures[config.structureIndex ?? 0] ?? structures[0];
  if (!chosen) throw new Error('Nenhuma estrutura HRC válida encontrada no arquivo JSON.');
  if (/(?:^|[^a-z0-9])mystery(?:[\s_-]+bounty)?(?=$|[^a-z0-9])/i.test(`${chosen.name} ${chosen.bountyType ?? ''}`)) {
    throw new Error("Escopo atual bloqueia Mystery Bounty: anexe apenas estruturas Texas Hold'em No Limit MTT.");
  }
  const transformed = hands.map((h) =>
    h.regimeSeal === 'PARTIAL_FIELD_ESTIMATE'
      ? applyHrcStructureToPartialHand(h, chosen, config.remainingPlayersOverride)
      : h,
  );
  return {
    hands: transformed,
    meta: {
      active: true,
      kind: 'hrc-structure',
      label: chosen.name,
      disclaimer:
        'Estrutura HRC anexada: mesa com 100% das fichas é promovida; mesas parciais usam fieldCompletion.ts sob ASSUMED_PAYOUT_SCENARIO.',
    },
  };
}

export function runLiveAudit(
  rawText: string,
  options?: { maxHands?: number; assumedScenario?: AssumedPayoutScenarioConfig },
): LiveAuditReport {
  const t0 = typeof performance !== 'undefined' ? performance.now() : Date.now();
  const batch = sanitizeAndParseHandHistory(rawText, options?.maxHands ?? MAX_AUDITOR_HANDS);
  const { hands: resolvedHands, meta: assumedMeta } = applyAssumedScenario(batch.sanitizedHands, options?.assumedScenario);
  const icmCache = new Map<string, number[]>();

  const exactHands = resolvedHands.filter((h) => h.regimeSeal === 'EXACT_ICM_STATE');
  const clusterHands = resolvedHands.filter((h) => h.regimeSeal === 'EXACT_FIELD_CLUSTER_N10');
  const assumedHands = resolvedHands.filter((h) => h.regimeSeal === 'ASSUMED_PAYOUT_SCENARIO');
  const partialHands = resolvedHands.filter((h) => h.regimeSeal === 'PARTIAL_FIELD_ESTIMATE');

  const eligibleHands = resolvedHands.filter((h) => h.regimeSeal !== 'PARTIAL_FIELD_ESTIMATE');
  const audited = eligibleHands.map((h) => auditSingleHand(h, icmCache));
  audited.sort((a, b) => b.ev_loss_t_dollars - a.ev_loss_t_dollars || a.hand_index - b.hand_index);
  const topLeaks = audited.slice(0, 10);

  const axisSummary: LiveAuditReport['axis_summary'] = {
    risk_advantage: { ev_loss_t_dollars: 0, spot_count: 0 },
    rio_multiway: { ev_loss_t_dollars: 0, spot_count: 0 },
    bounty_offset: { ev_loss_t_dollars: 0, spot_count: 0 },
    edge_collapse: { ev_loss_t_dollars: 0, spot_count: 0 },
  };
  for (const spot of audited) {
    for (const ax of ['risk_advantage', 'rio_multiway', 'bounty_offset', 'edge_collapse'] as const) {
      axisSummary[ax].ev_loss_t_dollars = roundTo(axisSummary[ax].ev_loss_t_dollars + spot.axis_loss_t_dollars[ax], 4);
    }
    if (spot.ev_loss_t_dollars > 1e-4) axisSummary[spot.primary_axis].spot_count += 1;
  }

  const reasons: Record<string, number> = {};
  for (const h of partialHands) {
    const key = h.exclusionReason ?? 'incomplete_field_or_payouts';
    reasons[key] = (reasons[key] ?? 0) + 1;
  }

  const t1 = typeof performance !== 'undefined' ? performance.now() : Date.now();
  const totalEvLossT = roundTo(topLeaks.reduce((sum, s) => sum + s.ev_loss_t_dollars, 0), 4);
  const totalEvLossPctBi = roundTo(topLeaks.reduce((sum, s) => sum + s.ev_loss_pct_buyin, 0), 2);
  const sessionHash = sha256HexSync(
    JSON.stringify({
      engine_version: LIVE_AUDITOR_ENGINE_VERSION,
      sanitized_fingerprint: batch.sanitizedFingerprint,
      assumed_scenario: assumedMeta.active ? `${assumedMeta.kind}:${assumedMeta.label}` : 'none',
      top_leaks: topLeaks.map((s) => [s.hand_index, s.ev_loss_t_dollars, s.optimal_action, s.primary_axis]),
    }),
  );

  return {
    engine_version: LIVE_AUDITOR_ENGINE_VERSION,
    source_format: batch.sourceFormat,
    session_reproducibility_hash: sessionHash,
    zero_pii_verified: true,
    funnel: {
      maos_lidas: batch.totalHandsRead,
      maos_sanitizadas: batch.sanitizedHands.length,
      maos_icm_exato: exactHands.length,
      maos_icm_cluster_n10: clusterHands.length,
      maos_cenario_assumido: assumedHands.length,
      maos_excluidas_field_parcial: partialHands.length,
      maos_excluidas_fora_escopo: batch.outOfScopeExcluded,
      pii_tokens_redacted: batch.piiTokensRedacted,
      truncated_by_limit: batch.truncatedByLimit,
      tempo_ms: roundTo(Math.max(0, t1 - t0), 2),
    },
    total_ev_loss_t_dollars: totalEvLossT,
    total_ev_loss_pct_buyin: totalEvLossPctBi,
    axis_summary: axisSummary,
    assumed_scenario_meta: assumedMeta,
    partial_field_notices: {
      count: partialHands.length,
      seal: 'PARTIAL_FIELD_ESTIMATE',
      reasons,
      note:
        partialHands.length > 0
          ? 'Mesas parciais sem vetor global de stacks/prêmios não são exibidas como estado ICM exato.'
          : '',
    },
    out_of_scope_notices: {
      count: batch.outOfScopeExcluded,
      reasons: batch.outOfScopeReasons,
      note:
        batch.outOfScopeExcluded > 0
          ? "Mãos fora do escopo Texas Hold'em No Limit MTT (Mystery Bounty, BB-ante ou outliers) foram bloqueadas."
          : '',
    },
    top_leaks: topLeaks,
  };
}

export function buildAuditableJsonExport(report: LiveAuditReport): string {
  return JSON.stringify(report, null, 2);
}

export const DEMO_SYNTHETIC_SESSION_TEXT = [
  `PokerStars Hand #500001: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - Level VII (100/200) - 2026/12/30 11:01:00 ET
Table '770001 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (5100 in chips)
Seat 2: SynthHero (2800 in chips)
Seat 3: SynthRegTwo (3600 in chips)
Seat 4: SynthRegThree (2000 in chips)
SynthHero: posts small blind 100
SynthRegTwo: posts big blind 200
*** HOLE CARDS ***
Dealt to SynthHero [7c 2d]
SynthRegOne: raises 400 to 600
SynthHero: calls 500
SynthRegTwo: calls 400
*** SUMMARY ***
Total pot 1800 | Rake 0`,
  `PokerStars Hand #500002: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - Level VII (100/200) - 2026/12/30 11:02:00 ET
Table '770001 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (4200 in chips)
Seat 2: SynthHero (3100 in chips)
Seat 3: SynthRegTwo (2200 in chips)
Seat 4: SynthRegThree (1800 in chips)
Seat 5: SynthRegFour (1200 in chips)
Seat 6: SynthRegFive (1000 in chips)
SynthHero: posts small blind 100
SynthRegTwo: posts big blind 200
*** HOLE CARDS ***
Dealt to SynthHero [As Td]
SynthRegOne: raises 400 to 600
SynthHero: calls 500
SynthRegTwo: calls 400
*** SUMMARY ***
Total pot 1800 | Rake 0`,
  `PokerStars Hand #500003: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - Level VIII (150/300) - 2026/12/30 11:03:00 ET
Table '770001 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (6000 in chips)
Seat 2: SynthHero (1800 in chips)
Seat 3: SynthRegTwo (5700 in chips)
SynthHero: posts small blind 150
SynthRegTwo: posts big blind 300
*** HOLE CARDS ***
Dealt to SynthHero [Ah 9s]
SynthRegOne: raises 300 to 600
SynthHero: folds
SynthRegTwo: folds
*** SUMMARY ***
Total pot 900 | Rake 0`,
  `PokerStars Hand #500004: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - Level VII (100/200) - 2026/12/30 11:04:00 ET
Table '770001 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (4800 in chips)
Seat 2: SynthHero (3200 in chips)
Seat 3: SynthRegTwo (2500 in chips)
Seat 4: SynthRegThree (1700 in chips)
Seat 5: SynthRegFour (1300 in chips)
SynthHero: posts small blind 100
SynthRegTwo: posts big blind 200
*** HOLE CARDS ***
Dealt to SynthHero [Jc Td]
SynthRegOne: raises 400 to 600
SynthHero: calls 500
SynthRegTwo: folds
*** SUMMARY ***
Total pot 1400 | Rake 0`,
  `PokerStars Hand #500005: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - Level VIII (150/300) - 2026/12/30 11:05:00 ET
Table '770001 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (5500 in chips, $15 bounty)
Seat 2: SynthHero (4200 in chips, $25 bounty)
Seat 3: SynthRegTwo (3800 in chips, $12 bounty)
SynthHero: posts small blind 150
SynthRegTwo: posts big blind 300
*** HOLE CARDS ***
Dealt to SynthHero [Kd Qc]
SynthRegOne: raises 600 to 900
SynthHero: calls 750
SynthRegTwo: folds
*** SUMMARY ***
Total pot 2100 | Rake 0`,
  `PokerStars Hand #500006: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - Level VII (100/200) - 2026/12/30 11:06:00 ET
Table '770001 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (4500 in chips)
Seat 2: SynthHero (2400 in chips)
Seat 3: SynthRegTwo (3400 in chips)
Seat 4: SynthRegThree (3200 in chips)
SynthHero: posts small blind 100
SynthRegTwo: posts big blind 200
*** HOLE CARDS ***
Dealt to SynthHero [Qs 8h]
SynthRegOne: raises 400 to 600
SynthHero: calls 500
SynthRegTwo: calls 400
*** SUMMARY ***
Total pot 1800 | Rake 0`,
  `PokerStars Hand #500007: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - Level VIII (150/300) - 2026/12/30 11:07:00 ET
Table '770001 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (5200 in chips)
Seat 2: SynthHero (2900 in chips)
Seat 3: SynthRegTwo (2800 in chips)
Seat 4: SynthRegThree (2600 in chips)
SynthHero: posts small blind 150
SynthRegTwo: posts big blind 300
*** HOLE CARDS ***
Dealt to SynthHero [9c 7c]
SynthRegOne: raises 450 to 750
SynthHero: calls 600
SynthRegTwo: calls 450
*** SUMMARY ***
Total pot 2250 | Rake 0`,
  `PokerStars Hand #500008: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - Level VII (100/200) - 2026/12/30 11:08:00 ET
Table '770001 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (4900 in chips)
Seat 2: SynthHero (3700 in chips)
Seat 3: SynthRegTwo (2900 in chips)
Seat 4: SynthRegThree (2000 in chips)
SynthHero: posts small blind 100
SynthRegTwo: posts big blind 200
*** HOLE CARDS ***
Dealt to SynthHero [As Kh]
SynthRegOne: raises 400 to 600
SynthHero: calls 500
SynthRegTwo: folds
*** SUMMARY ***
Total pot 1400 | Rake 0`,
  `PokerStars Hand #500009: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - Level VII (100/200) - 2026/12/30 11:09:00 ET
Table '770001 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (6100 in chips)
Seat 2: SynthHero (2100 in chips)
Seat 3: SynthRegTwo (3300 in chips)
Seat 4: SynthRegThree (2000 in chips)
SynthHero: posts small blind 100
SynthRegTwo: posts big blind 200
*** HOLE CARDS ***
Dealt to SynthHero [Kh Qd]
SynthRegOne: raises 400 to 600
SynthHero: folds
SynthRegTwo: folds
*** SUMMARY ***
Total pot 900 | Rake 0`,
  `PokerStars Hand #500010: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - Level VIII (150/300) - 2026/12/30 11:10:00 ET
Table '770001 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (4000 in chips)
Seat 2: SynthHero (5200 in chips)
Seat 3: SynthRegTwo (4300 in chips)
SynthHero: posts small blind 150
SynthRegTwo: posts big blind 300
*** HOLE CARDS ***
Dealt to SynthHero [Jd Js]
SynthRegOne: raises 600 to 900
SynthHero: calls 750
SynthRegTwo: folds
*** SUMMARY ***
Total pot 2100 | Rake 0`,
  `PokerStars Hand #500011: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - Level IX (200/400) - 2026/12/30 11:11:00 ET
Table '770001 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (6500 in chips)
Seat 2: SynthHero (3500 in chips)
Seat 3: SynthRegTwo (3500 in chips)
SynthHero: posts small blind 200
SynthRegTwo: posts big blind 400
*** HOLE CARDS ***
Dealt to SynthHero [Qc 9c]
SynthRegOne: raises 800 to 1200
SynthHero: calls 1000
SynthRegTwo: calls 800
*** SUMMARY ***
Total pot 3600 | Rake 0`,
  `PokerStars Hand #500012: Tournament #770001, $9.20+$0.80 USD Hold'em No Limit - Level IX (200/400) - 2026/12/30 11:12:00 ET
Table '770001 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (5800 in chips)
Seat 2: SynthHero (4700 in chips)
Seat 3: SynthRegTwo (3000 in chips)
SynthHero: posts small blind 200
SynthRegTwo: posts big blind 400
*** HOLE CARDS ***
Dealt to SynthHero [8d 8c]
SynthRegOne: raises 800 to 1200
SynthHero: calls 1000
SynthRegTwo: folds
*** SUMMARY ***
Total pot 2800 | Rake 0`,
  // Duas mesas parciais MTT sem field completo para demonstrar o selo honesto PARTIAL_FIELD_ESTIMATE.
  `PokerStars Hand #990001: Tournament #880001, $20+$2 USD Hold'em No Limit - Level X (300/600) - 2026/12/30 12:01:00 ET
Table '880001 4' 9-max Seat #1 is the button
Seat 1: MttVillainA (18400 in chips)
Seat 3: SynthHero (9200 in chips)
Seat 6: MttVillainB (24100 in chips)
SynthHero: posts small blind 300
MttVillainB: posts big blind 600
*** HOLE CARDS ***
Dealt to SynthHero [Kh 9d]
MttVillainA: raises 600 to 1200
SynthHero: calls 900
MttVillainB: folds
*** SUMMARY ***
Total pot 3000 | Rake 0`,
  `PokerStars Hand #990002: Tournament #880001, $20+$2 USD Hold'em No Limit - Level X (300/600) - 2026/12/30 12:02:00 ET
Table '880001 4' 9-max Seat #1 is the button
Seat 1: MttVillainA (19600 in chips)
Seat 3: SynthHero (8000 in chips)
Seat 6: MttVillainB (24100 in chips)
SynthHero: posts small blind 300
MttVillainB: posts big blind 600
*** HOLE CARDS ***
Dealt to SynthHero [Ac 5d]
MttVillainA: raises 600 to 1200
SynthHero: calls 900
MttVillainB: folds
*** SUMMARY ***
Total pot 3000 | Rake 0`,
].join('\n\n');
