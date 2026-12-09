import rawCalibration from '../../../data/kappa_calibration.json';

/**
 * IDENTITY: Calibração hm2 do fator kappa (ponte dataset → UI)
 * PATH: src/lib/kappaCalibration.ts
 * ROLE: Expõe o kappa derivado de `data/hm2` por
 * `scripts/validation/calibrar_kappa_hm2.py` para os toggles de calibração
 * em PmLensPanel/PerspectivePanel. As contagens são medidas (60 mil mãos de
 * torneio); a baseline da derivação é premissa declarada no JSON de origem
 * e repetida no resumo — nunca apresentada como medição.
 */

export interface KappaCalibration {
  readonly kappa: number;
  readonly tournamentHandsAnalyzed: number;
  readonly aggressionPreflop: number;
  readonly baselineAggression: number;
  readonly generatedAt: string;
}

interface RawCalibration {
  generated_at?: unknown;
  source?: { tournament_hands_analyzed?: unknown };
  metrics?: { aggression_preflop?: unknown };
  derivation?: { kappa?: unknown; baseline_aggression?: unknown };
}

function validar(raw: unknown): KappaCalibration | null {
  if (!raw || typeof raw !== 'object') return null;
  const r = raw as RawCalibration;
  const kappa = r.derivation?.kappa;
  const hands = r.source?.tournament_hands_analyzed;
  const aggression = r.metrics?.aggression_preflop;
  const baseline = r.derivation?.baseline_aggression;
  if (typeof kappa !== 'number' || !(kappa > 0) || kappa > 1) return null;
  if (typeof hands !== 'number' || !(hands > 0)) return null;
  if (typeof aggression !== 'number' || !Number.isFinite(aggression)) return null;
  if (typeof baseline !== 'number' || !Number.isFinite(baseline)) return null;
  return {
    kappa,
    tournamentHandsAnalyzed: hands,
    aggressionPreflop: aggression,
    baselineAggression: baseline,
    generatedAt: typeof r.generated_at === 'string' ? r.generated_at : '',
  };
}

export const KAPPA_HM2: KappaCalibration | null = validar(rawCalibration);

export function resumoKappaHm2(): string {
  if (!KAPPA_HM2) return 'Calibração hm2 indisponível (JSON ausente ou inválido).';
  const n = KAPPA_HM2.tournamentHandsAnalyzed.toLocaleString('pt-BR');
  return (
    `κ calibrado hm2: ${KAPPA_HM2.kappa.toFixed(2)} — derivado de ${n} mãos de torneio ` +
    `(agressão pré-flop ${KAPPA_HM2.aggressionPreflop.toFixed(3)} vs baseline declarada ` +
    `${KAPPA_HM2.baselineAggression.toFixed(2)}; baseline é premissa, contagens são medidas).`
  );
}
