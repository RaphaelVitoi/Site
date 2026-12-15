export const CANONICAL_RANKS = ['A', 'K', 'Q', 'J', 'T', '9', '8', '7', '6', '5', '4', '3', '2'] as const;

export interface AkqResult {
  readonly pot: number;
  readonly bet: number;
  readonly hero_bet_ace_freq: number;
  readonly hero_check_king_freq: number;
  readonly hero_bluff_queen_freq: number;
  readonly villain_call_ace_freq: number;
  readonly villain_call_king_freq: number;
  readonly villain_fold_queen_freq: number;
  readonly game_value_hero: number;
}

export interface ClairvoyanceResult {
  readonly pot: number;
  readonly bet: number;
  readonly alpha: number;
  readonly defense_frequency: number;
  readonly value_bet_cutoff: number;
  readonly bluff_cutoff: number;
  readonly game_value_player_x: number;
  readonly bluff_to_value_ratio: number;
}

export interface JandaMdfResult {
  readonly pot: number;
  readonly bet: number;
  readonly alpha: number;
  readonly mdf: number;
  readonly mdf_percentage: number;
  readonly pot_odds_percentage: number;
  readonly is_multiway: boolean;
  readonly num_defenders: number;
  readonly individual_mdf: number;
}

export interface JandaBluffRatiosResult {
  readonly bet_fraction_of_pot: number;
  readonly alpha: number;
  readonly river_bluff_to_value_ratio: number;
  readonly river_bluff_percentage: number;
  readonly turn_bluff_to_value_ratio: number;
  readonly turn_bluff_percentage: number;
  readonly flop_bluff_to_value_ratio: number;
  readonly flop_bluff_percentage: number;
}

export interface JandaGeometricStep {
  readonly street_index: number;
  readonly street_name: string;
  readonly starting_pot: number;
  readonly bet_size: number;
  readonly pot_fraction: number;
  readonly final_pot_if_called: number;
  readonly remaining_stack_after_bet: number;
}

export interface JandaGeometricResult {
  readonly starting_pot: number;
  readonly effective_stack: number;
  readonly target_final_pot: number;
  readonly num_streets: number;
  readonly constant_pot_fraction: number;
  readonly pot_fraction_percentage: number;
  readonly steps: readonly JandaGeometricStep[];
}

export interface PmevHeatmapCell {
  readonly hand: string;
  readonly deepsolver_freq: number;
  readonly pmev_freq: number;
  readonly delta: number;
  readonly strength: number;
  readonly action: 'EXPAND' | 'CONTRACT' | 'EQUAL';
}

export interface PmevHeatmapResult {
  readonly pmev_threshold: number;
  readonly deepsolver_matrix: readonly (readonly number[])[];
  readonly pmev_matrix: readonly (readonly number[])[];
  readonly delta_matrix: readonly (readonly number[])[];
  readonly total_deepsolver_combos: number;
  readonly total_pmev_combos: number;
  readonly combo_delta: number;
  readonly expanded_hands_count: number;
  readonly contracted_hands_count: number;
  readonly expanded_hands: readonly string[];
  readonly contracted_hands: readonly string[];
  readonly ev_fold_bb: number | null;
  readonly players_behind: number | null;
  readonly cells: readonly PmevHeatmapCell[];
}

export interface LocalPmevHeatmapParams {
  readonly deepsolver_range: number[][];
  readonly pot: number;
  readonly call_amount: number;
  readonly bubble_factor: number;
  readonly stack_bb: number;
  readonly position: string;
  readonly loss_aversion_lambda: number;
  readonly time_to_blind_minutes?: number;
  readonly edge_base?: number;
  readonly aggression?: number;
  readonly ante_bb?: number;
  readonly structure_speed?: string;
}

const roundTo = (val: number, digits: number): number => {
  const factor = 10 ** digits;
  return Math.round(val * factor) / factor;
};

const clampPositive = (val: number, minVal = 0.01): number => (Number.isFinite(val) && val > minVal ? val : minVal);

export function solveAkqAnalytic(pot: number, bet: number): AkqResult {
  const p = clampPositive(pot, 0.1);
  const b = clampPositive(bet, 0.1);
  const alpha = p > b ? b / (p + b) : 0.0;
  const callKingFreq = p > b ? (p - b) / (p + b) : 0.0;
  const heroValue = p > b ? (b * (p - b)) / (6.0 * (p + b)) : 0.0;

  return {
    pot: p,
    bet: b,
    hero_bet_ace_freq: 1.0,
    hero_check_king_freq: 1.0,
    hero_bluff_queen_freq: roundTo(alpha, 6),
    villain_call_ace_freq: 1.0,
    villain_call_king_freq: roundTo(callKingFreq, 6),
    villain_fold_queen_freq: 1.0,
    game_value_hero: roundTo(heroValue, 6),
  };
}

export function solveClairvoyanceAnalytic(pot: number, bet: number): ClairvoyanceResult {
  const p = clampPositive(pot, 0.1);
  const b = clampPositive(bet, 0.1);
  const alpha = b / (p + b);
  const defenseFreq = p / (p + b);
  const valueFraction = 1.0 / (1.0 + alpha);
  const bluffFraction = alpha / (1.0 + alpha);
  const gameValue = (p * b) / (2.0 * (p + 2.0 * b));

  return {
    pot: p,
    bet: b,
    alpha: roundTo(alpha, 6),
    defense_frequency: roundTo(defenseFreq, 6),
    value_bet_cutoff: roundTo(1.0 - valueFraction, 6),
    bluff_cutoff: roundTo(bluffFraction, 6),
    game_value_player_x: roundTo(gameValue, 6),
    bluff_to_value_ratio: roundTo(alpha, 6),
  };
}

export function solveJandaMdfAnalytic(pot: number, bet: number, numDefenders = 1): JandaMdfResult {
  const p = clampPositive(pot, 0.1);
  const b = clampPositive(bet, 0.01);
  const k = Math.max(1, Math.min(9, Math.round(numDefenders)));
  const alpha = b / (p + b);
  const mdf = p / (p + b);
  const indMdf = k === 1 ? mdf : 1.0 - Math.pow(alpha, 1.0 / k);

  return {
    pot: p,
    bet: b,
    alpha: roundTo(alpha, 6),
    mdf: roundTo(mdf, 6),
    mdf_percentage: roundTo(mdf * 100.0, 2),
    pot_odds_percentage: roundTo(alpha * 100.0, 2),
    is_multiway: k > 1,
    num_defenders: k,
    individual_mdf: roundTo(indMdf, 6),
  };
}

export function solveJandaBluffRatiosAnalytic(betFractionOfPot: number): JandaBluffRatiosResult {
  const f = clampPositive(betFractionOfPot, 0.01);
  const alpha = f / (1.0 + f);
  const rRiver = alpha;
  const pctRiver = rRiver / (1.0 + rRiver);
  const rTurn = Math.pow(1.0 + alpha, 2) - 1.0;
  const pctTurn = rTurn / (1.0 + rTurn);
  const rFlop = Math.pow(1.0 + alpha, 3) - 1.0;
  const pctFlop = rFlop / (1.0 + rFlop);

  return {
    bet_fraction_of_pot: roundTo(f, 4),
    alpha: roundTo(alpha, 6),
    river_bluff_to_value_ratio: roundTo(rRiver, 4),
    river_bluff_percentage: roundTo(pctRiver * 100.0, 2),
    turn_bluff_to_value_ratio: roundTo(rTurn, 4),
    turn_bluff_percentage: roundTo(pctTurn * 100.0, 2),
    flop_bluff_to_value_ratio: roundTo(rFlop, 4),
    flop_bluff_percentage: roundTo(pctFlop * 100.0, 2),
  };
}

const STREET_NAMES = ['Flop', 'Turn', 'River'] as const;

export function solveJandaGeometricAnalytic(pot: number, effectiveStack: number, numStreets = 3): JandaGeometricResult {
  const p = clampPositive(pot, 0.1);
  const s = clampPositive(effectiveStack, 0.1);
  const n = Math.max(1, Math.min(5, Math.round(numStreets)));
  const targetPot = p + 2.0 * s;
  const r = 0.5 * (Math.pow(targetPot / p, 1.0 / n) - 1.0);

  const steps: JandaGeometricStep[] = [];
  let currentP = p;
  let currentS = s;

  for (let i = 0; i < n; i += 1) {
    const name = i < STREET_NAMES.length ? STREET_NAMES[i] : `Street_${i + 1}`;
    const betSize = Math.min(currentS, r * currentP);
    const newP = currentP + 2.0 * betSize;
    const newS = Math.max(0.0, currentS - betSize);

    steps.push({
      street_index: i + 1,
      street_name: name ?? `Street_${i + 1}`,
      starting_pot: roundTo(currentP, 2),
      bet_size: roundTo(betSize, 2),
      pot_fraction: roundTo(r, 4),
      final_pot_if_called: roundTo(newP, 2),
      remaining_stack_after_bet: roundTo(newS, 2),
    });
    currentP = newP;
    currentS = newS;
  }

  return {
    starting_pot: roundTo(p, 2),
    effective_stack: roundTo(s, 2),
    target_final_pot: roundTo(targetPot, 2),
    num_streets: n,
    constant_pot_fraction: roundTo(r, 6),
    pot_fraction_percentage: roundTo(r * 100.0, 2),
    steps,
  };
}

export function getHandLabel(r: number, c: number): string {
  const rankR = CANONICAL_RANKS[r] ?? '2';
  const rankC = CANONICAL_RANKS[c] ?? '2';
  if (r === c) return `${rankR}${rankC}`;
  if (r < c) return `${rankR}${rankC}s`;
  return `${rankC}${rankR}o`;
}

export function getPreflopStrengthMatrix(): number[][] {
  const matrix: number[][] = [];
  for (let r = 0; r < 13; r += 1) {
    const row: number[] = [];
    for (let c = 0; c < 13; c += 1) {
      const highRank = Math.min(r, c);
      const lowRank = Math.max(r, c);
      const baseVal = 0.85 - highRank * 0.035 - lowRank * 0.02;
      let val: number;
      if (r === c) {
        val = 0.85 - r * 0.028;
      } else if (r < c) {
        val = baseVal + 0.04;
      } else {
        val = baseVal - 0.02;
      }
      row.push(Math.max(0.15, Math.min(0.95, roundTo(val, 4))));
    }
    matrix.push(row);
  }
  return matrix;
}

function toDeepSolverWeight(strength: number): number {
  if (strength >= 0.56) return 1.0;
  if (strength >= 0.5) return 0.5;
  return 0.0;
}

export function buildPresetDeepSolverRange(): number[][] {
  const strengths = getPreflopStrengthMatrix();
  return strengths.map((row) => row.map(toDeepSolverWeight));
}

const POS_PLAYERS_BEHIND: Record<string, number> = {
  UTG: 8,
  UTG1: 7,
  'UTG+1': 7,
  MP: 6,
  LJ: 6,
  HJ: 5,
  CO: 4,
  BTN: 2,
  SB: 1,
  BB: 0,
};

const SPEED_FACTORS: Record<string, number> = {
  TURBO: 1.4,
  HYPER: 1.8,
  DEEP: 0.8,
  REGULAR: 1.0,
};

function getPosMultiplier(posUpper: string): number {
  if (posUpper === 'UTG') return 1.4;
  if (posUpper === 'UTG1' || posUpper === 'UTG+1' || posUpper === 'MP' || posUpper === 'SB') return 1.2;
  if (posUpper === 'CO') return 0.9;
  return 0.75;
}

function computeCellPmevFreq(strength: number, dsFreq: number, pmevThreshold: number): number {
  if (strength >= pmevThreshold) {
    return dsFreq > 0 ? roundTo(dsFreq, 4) : roundTo(Math.min(1.0, (strength - pmevThreshold) / 0.08), 4);
  }
  if (strength >= pmevThreshold - 0.06) {
    const ratio = (strength - (pmevThreshold - 0.06)) / 0.06;
    return roundTo(dsFreq * ratio, 4);
  }
  return 0;
}

function getComboWeight(r: number, c: number): number {
  if (r === c) return 6;
  return r < c ? 4 : 12;
}

function classifyDeltaAction(delta: number): 'EXPAND' | 'CONTRACT' | 'EQUAL' {
  if (delta > 0.05) return 'EXPAND';
  if (delta < -0.05) return 'CONTRACT';
  return 'EQUAL';
}

export function computeLocalPmevHeatmap(params: LocalPmevHeatmapParams): PmevHeatmapResult {
  const posUpper = params.position.toUpperCase();
  const actualPlayersBehind = POS_PLAYERS_BEHIND[posUpper] ?? 4;
  const anteBb = params.ante_bb ?? 1.0;
  const totalDeadMoney = Math.max(params.pot, 1.5 + anteBb);
  const bf = Math.max(1.0, params.bubble_factor);
  const icmDenom = totalDeadMoney + params.call_amount * bf;
  const icmReq =
    icmDenom > 0 ? (params.call_amount * bf) / icmDenom : params.call_amount / (totalDeadMoney + params.call_amount);

  const timeToBlind = params.time_to_blind_minutes ?? 5.0;
  const speedFactor = SPEED_FACTORS[(params.structure_speed ?? 'REGULAR').toUpperCase()] ?? 1.0;
  const timePenalty = timeToBlind <= 4.0 ? Math.max(0.0, (4.0 - timeToBlind) * 0.25 * speedFactor) : 0.0;
  const posMultiplier = getPosMultiplier(posUpper);
  const evFoldBb = (-(1.5 + anteBb) / Math.max(actualPlayersBehind + 1, 2)) * (1.0 + timePenalty) * posMultiplier;

  const lambdaWeight =
    (Math.pow(Math.max(bf, 0.01), 0.88) / Math.max(bf, 0.01)) * (2.25 / Math.max(params.loss_aversion_lambda, 1.0));
  const edgeBase = params.edge_base ?? 0.08;
  const aggression = params.aggression ?? 0.7;
  const edgeEff = edgeBase * Math.log10(Math.max(params.stack_bb, 1.0)) + 0.15 * aggression * 0.1;
  const orbitPressureAdj = Math.abs(evFoldBb) * (params.stack_bb <= 20.0 ? 0.045 : 0.02);
  const edgeDiscount = edgeEff * (params.stack_bb >= 40.0 ? 0.35 : -0.25);

  const pmevThreshold = roundTo(
    Math.max(0.01, Math.min(0.99, icmReq * lambdaWeight - orbitPressureAdj + edgeDiscount)),
    4,
  );

  const strengths = getPreflopStrengthMatrix();
  const dsMatrix = params.deepsolver_range;
  const pmevMatrix: number[][] = [];
  const deltaMatrix: number[][] = [];
  const cells: PmevHeatmapCell[] = [];
  const expandedHands: string[] = [];
  const contractedHands: string[] = [];
  let totalDsCombos = 0;
  let totalPmevCombos = 0;

  for (let r = 0; r < 13; r += 1) {
    const pRow: number[] = [];
    const dRow: number[] = [];
    for (let c = 0; c < 13; c += 1) {
      const label = getHandLabel(r, c);
      const strength = strengths[r]?.[c] ?? 0.5;
      const dsFreq = dsMatrix[r]?.[c] ?? 0;
      const pmevFreq = computeCellPmevFreq(strength, dsFreq, pmevThreshold);
      const delta = roundTo(pmevFreq - dsFreq, 4);

      pRow.push(pmevFreq);
      dRow.push(delta);

      const comboWeight = getComboWeight(r, c);
      totalDsCombos += dsFreq * comboWeight;
      totalPmevCombos += pmevFreq * comboWeight;

      const action = classifyDeltaAction(delta);
      if (action === 'EXPAND') expandedHands.push(label);
      else if (action === 'CONTRACT') contractedHands.push(label);

      cells.push({
        hand: label,
        deepsolver_freq: roundTo(dsFreq, 4),
        pmev_freq: pmevFreq,
        delta,
        strength,
        action,
      });
    }
    pmevMatrix.push(pRow);
    deltaMatrix.push(dRow);
  }

  return {
    pmev_threshold: pmevThreshold,
    deepsolver_matrix: dsMatrix,
    pmev_matrix: pmevMatrix,
    delta_matrix: deltaMatrix,
    total_deepsolver_combos: roundTo(totalDsCombos, 1),
    total_pmev_combos: roundTo(totalPmevCombos, 1),
    combo_delta: roundTo(totalPmevCombos - totalDsCombos, 1),
    expanded_hands_count: expandedHands.length,
    contracted_hands_count: contractedHands.length,
    expanded_hands: expandedHands,
    contracted_hands: contractedHands,
    ev_fold_bb: roundTo(evFoldBb, 4),
    players_behind: actualPlayersBehind,
    cells,
  };
}
