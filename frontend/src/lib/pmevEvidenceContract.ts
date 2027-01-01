export const PMEV_EVIDENCE_SCHEMA = 'pmev-evidence-bundle/v1' as const;

export type EvidenceStateValue =
  | 'sem_evidencia'
  | 'evidencia_transcrita_nao_reproduzivel'
  | 'evidencia_computacional'
  | 'evidencia_reproduzivel';

export type HypothesisVerdictValue =
  'corroborada' | 'parcial_por_regime' | 'falsificada' | 'inconclusiva' | 'sem_dados_externos';

export interface PmevEvidenceFunnel {
  readonly tourneydata_distinct: number;
  readonly excluded_non_nlhe: number;
  readonly eligible_nlhe_total: number;
  readonly eligible_with_finish: number;
  readonly hands_scanned: number;
  readonly hands_matched_eligible_nlhe: number;
}

export interface PmevRegimeBucketsSummary {
  readonly speed_buckets: Readonly<Record<string, number>>;
  readonly format_buckets: Readonly<Record<string, number>>;
  readonly field_buckets: Readonly<Record<string, number>>;
}

export interface PmevMfgSpeedSummary {
  readonly speed_bucket: string;
  readonly converged: boolean;
  readonly iterations: number;
  readonly fixed_point_residual: number;
  readonly bf_stack20: number;
  readonly rp_stack20: number;
  readonly bf_stack60: number;
  readonly rp_stack60: number;
  readonly time_erosion_s20: number;
  readonly time_erosion_s70: number;
}

export interface PmevHypothesisVerdictEntry {
  readonly id: string;
  readonly enunciado: string;
  readonly estado_evidencia: EvidenceStateValue;
  readonly verdict: HypothesisVerdictValue;
  readonly solvers: readonly string[];
  readonly missing_requirement?: string;
}

export interface PmevEvidenceBundleV1 {
  readonly schema: typeof PMEV_EVIDENCE_SCHEMA;
  readonly seed: number;
  readonly bootstrap_resamples: number;
  readonly digest_amostra: string;
  readonly bundle_sha256: string;
  readonly generated_at?: string;
  readonly runtime_seconds?: number;
  readonly funnel: PmevEvidenceFunnel;
  readonly buckets_summary: PmevRegimeBucketsSummary;
  readonly mfg_1d_by_speed_bucket: Readonly<Record<string, PmevMfgSpeedSummary>>;
  readonly hypotheses: readonly PmevHypothesisVerdictEntry[];
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}

function assertFiniteInt(value: unknown, label: string): number {
  if (typeof value !== 'number' || !Number.isFinite(value) || !Number.isInteger(value) || value < 0) {
    throw new Error(`Invalid integer field ${label}`);
  }
  return value;
}

function assertNumber(value: unknown, label: string): number {
  if (typeof value !== 'number' || !Number.isFinite(value)) {
    throw new TypeError(`Invalid number field ${label}`);
  }
  return value;
}

function assertCountRecord(value: unknown, label: string): Readonly<Record<string, number>> {
  if (!isRecord(value)) {
    throw new Error(`Invalid record field ${label}`);
  }
  const out: Record<string, number> = {};
  for (const [k, v] of Object.entries(value)) {
    out[k] = assertFiniteInt(v, `${label}.${k}`);
  }
  return out;
}

const VALID_EVIDENCE_STATES: ReadonlySet<string> = new Set([
  'sem_evidencia',
  'evidencia_transcrita_nao_reproduzivel',
  'evidencia_computacional',
  'evidencia_reproduzivel',
]);

const VALID_VERDICTS: ReadonlySet<string> = new Set([
  'corroborada',
  'parcial_por_regime',
  'falsificada',
  'inconclusiva',
  'sem_dados_externos',
]);

function asEvidenceString(value: unknown): string {
  if (typeof value === 'string') {
    return value;
  }
  if (typeof value === 'number' || typeof value === 'boolean') {
    return String(value);
  }
  return '';
}

type BundleShape = Record<string, unknown> & {
  funnel: Record<string, unknown>;
  buckets_summary: Record<string, unknown>;
  mfg_1d_by_speed_bucket: Record<string, unknown>;
  hypotheses: unknown[];
  bundle_sha256: string;
  digest_amostra: string;
};

function assertBundleShape(raw: Record<string, unknown>): asserts raw is BundleShape {
  if (raw.schema !== PMEV_EVIDENCE_SCHEMA) {
    throw new Error(`Unexpected schema: ${String(raw.schema)}`);
  }
  if (typeof raw.bundle_sha256 !== 'string' || raw.bundle_sha256.length < 16) {
    throw new Error('Missing valid bundle_sha256');
  }
  if (typeof raw.digest_amostra !== 'string' || !raw.digest_amostra) {
    throw new Error('Missing digest_amostra');
  }
  if (!isRecord(raw.funnel)) {
    throw new Error('Missing funnel object');
  }
  if (!isRecord(raw.buckets_summary)) {
    throw new Error('Missing buckets_summary object');
  }
  if (!isRecord(raw.mfg_1d_by_speed_bucket)) {
    throw new Error('Missing mfg_1d_by_speed_bucket object');
  }
  if (!Array.isArray(raw.hypotheses) || raw.hypotheses.length !== 12) {
    throw new Error('Expected exactly 12 hypotheses');
  }
}

function parseHypothesisEntry(item: unknown, idx: number): PmevHypothesisVerdictEntry {
  if (!isRecord(item)) {
    throw new Error(`Invalid hypothesis entry at index ${idx}`);
  }
  const id = asEvidenceString(item.id);
  const estado = asEvidenceString(item.estado_evidencia);
  const verdict = asEvidenceString(item.verdict);
  if (!id.startsWith('H')) {
    throw new Error(`Invalid hypothesis id at index ${idx}`);
  }
  if (!VALID_EVIDENCE_STATES.has(estado)) {
    throw new Error(`Invalid estado_evidencia on ${id}: ${estado}`);
  }
  if (!VALID_VERDICTS.has(verdict)) {
    throw new Error(`Invalid verdict on ${id}: ${verdict}`);
  }
  const solvers = Array.isArray(item.solvers) ? item.solvers.map(String) : [];
  const missing = typeof item.missing_requirement === 'string' ? item.missing_requirement : undefined;
  return {
    id,
    enunciado: asEvidenceString(item.enunciado),
    estado_evidencia: estado as EvidenceStateValue,
    verdict: verdict as HypothesisVerdictValue,
    solvers,
    ...(missing ? { missing_requirement: missing } : {}),
  };
}

export function parsePmevEvidenceBundle(raw: unknown): PmevEvidenceBundleV1 {
  if (!isRecord(raw)) {
    throw new Error('Bundle payload must be an object');
  }
  assertBundleShape(raw);

  const funnel: PmevEvidenceFunnel = {
    tourneydata_distinct: assertFiniteInt(raw.funnel.tourneydata_distinct, 'funnel.tourneydata_distinct'),
    excluded_non_nlhe: assertFiniteInt(raw.funnel.excluded_non_nlhe, 'funnel.excluded_non_nlhe'),
    eligible_nlhe_total: assertFiniteInt(raw.funnel.eligible_nlhe_total, 'funnel.eligible_nlhe_total'),
    eligible_with_finish: assertFiniteInt(raw.funnel.eligible_with_finish, 'funnel.eligible_with_finish'),
    hands_scanned: assertFiniteInt(raw.funnel.hands_scanned, 'funnel.hands_scanned'),
    hands_matched_eligible_nlhe: assertFiniteInt(
      raw.funnel.hands_matched_eligible_nlhe,
      'funnel.hands_matched_eligible_nlhe',
    ),
  };

  const buckets_summary: PmevRegimeBucketsSummary = {
    speed_buckets: assertCountRecord(raw.buckets_summary.speed_buckets, 'speed_buckets'),
    format_buckets: assertCountRecord(raw.buckets_summary.format_buckets, 'format_buckets'),
    field_buckets: assertCountRecord(raw.buckets_summary.field_buckets, 'field_buckets'),
  };

  const mfg_1d_by_speed_bucket: Record<string, PmevMfgSpeedSummary> = {};
  for (const [sb, entry] of Object.entries(raw.mfg_1d_by_speed_bucket)) {
    if (!isRecord(entry)) {
      throw new Error(`Invalid MFG entry for ${sb}`);
    }
    mfg_1d_by_speed_bucket[sb] = {
      speed_bucket: typeof entry.speed_bucket === 'string' ? entry.speed_bucket : sb,
      converged: Boolean(entry.converged),
      iterations: assertFiniteInt(entry.iterations, `mfg.${sb}.iterations`),
      fixed_point_residual: assertNumber(entry.fixed_point_residual, `mfg.${sb}.fixed_point_residual`),
      bf_stack20: assertNumber(entry.bf_stack20, `mfg.${sb}.bf_stack20`),
      rp_stack20: assertNumber(entry.rp_stack20, `mfg.${sb}.rp_stack20`),
      bf_stack60: assertNumber(entry.bf_stack60, `mfg.${sb}.bf_stack60`),
      rp_stack60: assertNumber(entry.rp_stack60, `mfg.${sb}.rp_stack60`),
      time_erosion_s20: assertNumber(entry.time_erosion_s20, `mfg.${sb}.time_erosion_s20`),
      time_erosion_s70: assertNumber(entry.time_erosion_s70, `mfg.${sb}.time_erosion_s70`),
    };
  }

  const hypotheses: PmevHypothesisVerdictEntry[] = (raw.hypotheses as unknown[]).map((item, idx) =>
    parseHypothesisEntry(item, idx),
  );

  return {
    schema: PMEV_EVIDENCE_SCHEMA,
    seed: assertFiniteInt(raw.seed, 'seed'),
    bootstrap_resamples: assertFiniteInt(raw.bootstrap_resamples, 'bootstrap_resamples'),
    digest_amostra: raw.digest_amostra,
    bundle_sha256: raw.bundle_sha256,
    ...(typeof raw.generated_at === 'string' ? { generated_at: raw.generated_at } : {}),
    ...(typeof raw.runtime_seconds === 'number' && Number.isFinite(raw.runtime_seconds)
      ? { runtime_seconds: raw.runtime_seconds }
      : {}),
    funnel,
    buckets_summary,
    mfg_1d_by_speed_bucket,
    hypotheses,
  };
}
