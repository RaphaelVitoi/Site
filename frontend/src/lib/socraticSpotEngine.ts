/**
 * IDENTITY: Semente do Loop Socratico Verificado (Espelho Client-Side Zero-LLM)
 * PATH: src/lib/socraticSpotEngine.ts
 * ROLE: Espelho deterministico de engine/socratic_verifier.py + control_plane/z3_gate.py.
 *       Verifica 4 invariantes formais antes de liberar qualquer mediacao socratica.
 *       Fail-closed: qualquer violacao bloqueia texto livre e entrega apenas numeros do solver.
 */

import type { AuditLeakSpot, CausalAxis, HeroAction } from '@/lib/liveAuditorEngine';

export interface SocraticInvariantCheck {
  clauseId:
    | 'inv_icm_conservation'
    | 'inv_ev_loss_non_negative'
    | 'inv_ev_direction_coherence'
    | 'inv_risk_premium_coherence';
  label: string;
  passed: boolean;
  detail: string;
}

export interface SocraticEvaluationResult {
  z3ContractStatus: 'SAT' | 'UNSAT';
  unsatCore: string[];
  clauses: SocraticInvariantCheck[];
  abstained: boolean;
  freeTextBlocked: boolean;
  mediationMode: 'VERIFIED_SOCRATIC' | 'DETERMINISTIC_FALLBACK';
  studentMatchedOptimal: boolean;
  studentAction: HeroAction;
  optimalAction: HeroAction;
  headline: string;
  guidingQuestion: string;
  abstentionReason: string | null;
}

export interface SocraticInvariantOverride {
  tableIcmEquities?: number[];
  totalPrizePool?: number;
  evLossTDollars?: number;
  heroEvTaken?: number;
  optimalEv?: number;
  bubbleFactor?: number;
  heroRpPct?: number;
  villainRpPct?: number;
  riskAdvantagePp?: number;
}

const AXIS_QUESTIONS: Readonly<Record<CausalAxis, string>> = {
  risk_advantage:
    'Compare o Risk Premium do Hero com o do vilão: quem absorve mais dano em T$ ao ser eliminado neste stack?',
  rio_multiway:
    'Em pote multiway, como a penalidade estrutural reduz sua equidade realizada frente ao ICM bruto?',
  bounty_offset:
    'Quando você cobre o vilão em PKO, quanto do Risk Premium é compensado pelo valor do bounty em T$?',
  edge_collapse:
    'Com a compressão de MDF sob pressão de bolha/stack curto, ainda existe edge para defender passivamente?',
};

export function evaluateSocraticSpotClient(
  spot: AuditLeakSpot,
  studentAction: HeroAction,
  studentRationale = '',
  override?: SocraticInvariantOverride,
): SocraticEvaluationResult {
  const _rationaleTrimmed = studentRationale.trim();
  void _rationaleTrimmed;

  const icmEqs = override?.tableIcmEquities ?? spot.table_icm_equities;
  const prizePool = override?.totalPrizePool ?? spot.total_prize_pool;
  const evLoss = override?.evLossTDollars ?? spot.ev_loss_t_dollars;
  const heroEv = override?.heroEvTaken ?? spot.action_evs_t_dollars[spot.hero_action];
  const optimalEv = override?.optimalEv ?? spot.action_evs_t_dollars[spot.optimal_action];
  const bf = override?.bubbleFactor ?? spot.bubble_factor;
  const heroRp = override?.heroRpPct ?? spot.hero_rp_pct;
  const villainRp = override?.villainRpPct ?? spot.villain_rp_pct;
  const riskAdv = override?.riskAdvantagePp ?? spot.risk_advantage_pp;

  const conservationTol = 1e-2;
  const evTol = 2e-2;
  const rpTol = 0.05;

  const clauses: SocraticInvariantCheck[] = [];

  // 1. Conservacao ICM
  let icmPassed = Number.isFinite(spot.icm_ev_t_dollars) && spot.icm_ev_t_dollars >= 0;
  let icmDetail = `ICMev=${spot.icm_ev_t_dollars.toFixed(2)} T$ >= 0`;
  if (icmEqs && icmEqs.length > 0 && prizePool !== undefined) {
    const sumIcm = icmEqs.reduce((a, b) => a + b, 0);
    const diff = Math.abs(sumIcm - prizePool);
    icmPassed = Number.isFinite(sumIcm) && Number.isFinite(prizePool) && prizePool > 0 && diff <= conservationTol;
    icmDetail = `|sum(ICM)=${sumIcm.toFixed(3)} - pool=${prizePool.toFixed(3)}| = ${diff.toFixed(4)} <= ${conservationTol}`;
  }
  clauses.push({
    clauseId: 'inv_icm_conservation',
    label: 'Conservação de Equity ICM',
    passed: icmPassed,
    detail: icmDetail,
  });

  // 2. ev_loss >= 0
  const evLossPassed = Number.isFinite(evLoss) && evLoss >= 0;
  clauses.push({
    clauseId: 'inv_ev_loss_non_negative',
    label: 'Não-negatividade de EV Loss',
    passed: evLossPassed,
    detail: `ev_loss=${Number.isFinite(evLoss) ? evLoss.toFixed(4) : 'NaN'} T$ >= 0`,
  });

  // 3. Coerencia de direcao do EV pos-decisao
  const evGap = optimalEv - heroEv;
  const gapErr = Math.abs(evGap - evLoss);
  const sameActionOk = spot.hero_action !== spot.optimal_action || evLoss <= evTol;
  const dirPassed =
    Number.isFinite(evGap) &&
    Number.isFinite(gapErr) &&
    evGap >= -evTol &&
    gapErr <= evTol &&
    sameActionOk;
  clauses.push({
    clauseId: 'inv_ev_direction_coherence',
    label: 'Coerência de Direção do EV Pós-Decisão',
    passed: dirPassed,
    detail: `opt(${optimalEv.toFixed(2)}) - hero(${heroEv.toFixed(2)}) = ${evGap.toFixed(2)} vs loss=${evLoss.toFixed(2)}`,
  });

  // 4. Coerencia do Bubble Factor / Risk Premium / Risk Advantage
  const rpDiff = villainRp - heroRp;
  const rpErr = Math.abs(rpDiff - riskAdv);
  const rpPassed =
    Number.isFinite(bf) &&
    Number.isFinite(heroRp) &&
    Number.isFinite(villainRp) &&
    Number.isFinite(riskAdv) &&
    bf >= 1 - 1e-6 &&
    heroRp >= -1e-6 &&
    villainRp >= -1e-6 &&
    rpErr <= rpTol;
  clauses.push({
    clauseId: 'inv_risk_premium_coherence',
    label: 'Coerência BF / RP / ΔRP',
    passed: rpPassed,
    detail: `BF=${bf.toFixed(2)} | RP_v(${villainRp.toFixed(1)}) - RP_h(${heroRp.toFixed(1)}) = ${rpDiff.toFixed(1)} vs ΔRP=${riskAdv.toFixed(1)}`,
  });

  const unsatCore = clauses.filter((c) => !c.passed).map((c) => c.clauseId);
  const matched = studentAction === spot.optimal_action;
  const guidingQuestion = AXIS_QUESTIONS[spot.primary_axis];

  if (unsatCore.length > 0) {
    return {
      z3ContractStatus: 'UNSAT',
      unsatCore,
      clauses,
      abstained: true,
      freeTextBlocked: true,
      mediationMode: 'DETERMINISTIC_FALLBACK',
      studentMatchedOptimal: matched,
      studentAction,
      optimalAction: spot.optimal_action,
      headline: `Abstenção fail-closed: contrato Z3 violado (${unsatCore.join(', ')}).`,
      guidingQuestion,
      abstentionReason: `Falha formal nos invariantes: ${unsatCore.join(', ')}`,
    };
  }

  return {
    z3ContractStatus: 'SAT',
    unsatCore: [],
    clauses,
    abstained: false,
    freeTextBlocked: true,
    mediationMode: 'VERIFIED_SOCRATIC',
    studentMatchedOptimal: matched,
    studentAction,
    optimalAction: spot.optimal_action,
    headline: matched
      ? `Hipótese alinhada ao solver (${spot.optimal_action}). Todos os 4 invariantes verificados SAT.`
      : `Divergência detectada: sua hipótese (${studentAction}) difere do solver (${spot.optimal_action}). Perda medida: -${spot.ev_loss_t_dollars.toFixed(2)} T$.`,
    guidingQuestion,
    abstentionReason: null,
  };
}
