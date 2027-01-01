import rawCapabilities from '../../../data/engine_capabilities.json';
import rawEvidenceBundle from '../../../data/pmev_evidence_bundle.v1.json';
import rawSensitivity from '../../../data/pmev_benchmark.json';
import rawHypotheses from '../../../data/pmev_hypotheses.json';
import rawColabBenchmarkL4 from '../../../data/pmev_sprint1_benchmark_a100.json';
import { PMEV_BENCHMARK } from '@/lib/pmevBenchmark';
import { parsePmevEvidenceBundle, type PmevEvidenceBundleV1 } from '@/lib/pmevEvidenceContract';

const FRONTIER_ENGINE_IDS = new Set([
  'matrix-free-equilibrium-solver',
  'pmev-mfg-1d-solver',
  'pmev-kkt-implicit-calibrator',
  'pmev-egraph-optimizer',
  'solver-portfolio-router',
]);

export interface FrontierEngineCapabilitySummary {
  readonly engine_id: string;
  readonly display_name: string;
  readonly implementation_level: string;
  readonly runtimes: readonly string[];
  readonly api_routes: readonly string[];
  readonly limitations: readonly string[];
}

export interface HypothesisEntry {
  readonly id: string;
  readonly enunciado: string;
  readonly baseline: string;
  readonly criterio_falsificacao: string;
  readonly onde_testar: string;
  readonly estado_evidencia:
    | 'sem_evidencia'
    | 'evidencia_transcrita_nao_reproduzivel'
    | 'evidencia_computacional'
    | 'evidencia_reproduzivel';
  readonly implementacoes: readonly string[];
  readonly nota: string;
}

export interface SensitivityRow {
  readonly stack_bb: number;
  readonly bubble_factor: number;
  readonly position: string;
  readonly time_to_blind_minutes: number;
  readonly pot_odds: number;
  readonly icm_req_equity: number;
  readonly pmev_req_equity: number;
  readonly delta_equity: number;
  readonly regime: string;
}

export interface RealDatasetSummary {
  readonly schema: string;
  readonly generatedAt: string;
  readonly digestSha256: string;
  readonly totalStates: number;
  readonly structuresCount: number;
  readonly structures: readonly {
    readonly id: string;
    readonly rotulo: string;
    readonly estados: number;
    readonly torneios: number;
  }[];
}

export interface ReproducibilitySeal {
  readonly bundleSha256: string;
  readonly digestAmostra: string;
  readonly seed: number;
  readonly bootstrapResamples: number;
  readonly bootstrapUnit: 'tournament';
  readonly funnel: {
    readonly scannedTournaments: number;
    readonly eligibleNlheTotal: number;
    readonly eligibleWithFinish: number;
    readonly matchedHands: number;
  };
  readonly evidenceEndpoint: string;
  readonly falsifyEndpoint: string;
}

export interface ColabBenchmarkMetricCi {
  readonly mean: number | null;
  readonly ci_lo: number | null;
  readonly ci_hi: number | null;
  readonly n: number;
}

export interface ColabArm1Entry {
  readonly method: string;
  readonly n_cases: number;
  readonly valid_prob_rate: number;
  readonly simplex_pass_rate: number;
  readonly brier_multiclass: ColabBenchmarkMetricCi;
  readonly log_loss: ColabBenchmarkMetricCi;
  readonly brier_itm: ColabBenchmarkMetricCi;
  readonly prize_mse_dollars: ColabBenchmarkMetricCi;
  readonly median_latency_ms: number;
}

export interface ColabArm2Entry {
  readonly model: string;
  readonly hf_id: string;
  readonly n_scenarios: number;
  readonly json_parse_rate: number;
  readonly icm_ev_mae_dollars: ColabBenchmarkMetricCi;
  readonly icm_ev_mae_pct_pool: ColabBenchmarkMetricCi;
  readonly spearman_icm_ev: number;
  readonly conservation_abs_err_dollars: ColabBenchmarkMetricCi;
  readonly bubble_factor_mae: ColabBenchmarkMetricCi;
  readonly risk_advantage_sign_acc: number;
  readonly risk_advantage_sign_inversion_rate: number;
  readonly median_latency_ms: number;
}

export interface ColabPairedFgsNote {
  readonly nCases: number;
  readonly oracleIcmMse: { readonly mean: number; readonly ciLo: number; readonly ciHi: number };
  readonly oracleFgsMse: { readonly mean: number; readonly ciLo: number; readonly ciHi: number };
  readonly deltaFgsMinusIcm: { readonly mean: number; readonly ciLo: number; readonly ciHi: number };
}

export interface ColabBlindBenchmarkRun {
  readonly runId: string;
  readonly schema: string;
  readonly generatedAtUtc: string;
  readonly repoHead: string;
  readonly gpu: string;
  readonly vramGb: number;
  readonly hardwareLabel: string;
  readonly modelsEvaluated: readonly string[];
  readonly seed: number;
  readonly bootstrapResamples: number;
  readonly sourceBenchmarkSha256: string;
  readonly resultsPath: string;
  readonly resultsSha256: string;
  readonly summaryReportPath: string;
  readonly summaryReportSha256: string;
  readonly arm1Results: readonly ColabArm1Entry[];
  readonly arm2Results: readonly ColabArm2Entry[];
  readonly pairedNLe4Note: ColabPairedFgsNote;
}

export interface BenchmarkHubPayload {
  readonly sensitivityVersion: string;
  readonly sensitivityRows: readonly SensitivityRow[];
  readonly hypotheses: readonly HypothesisEntry[];
  readonly realDatasetSummary: RealDatasetSummary;
  readonly capabilitiesUpdatedAt: string;
  readonly totalEnginesCount: number;
  readonly frontierEngines: readonly FrontierEngineCapabilitySummary[];
  readonly evidenceBundle: PmevEvidenceBundleV1;
  readonly reproducibilitySeal: ReproducibilitySeal;
  readonly colabBlindBenchmarks: readonly ColabBlindBenchmarkRun[];
}

export function getBenchmarkHubData(): BenchmarkHubPayload {
  const sensitivityData = rawSensitivity as {
    benchmark_version: string;
    rows: SensitivityRow[];
  };
  const hypothesesData = rawHypotheses as {
    hipoteses: HypothesisEntry[];
  };
  const capabilitiesData = rawCapabilities as {
    updated_at: string;
    capabilities: readonly FrontierEngineCapabilitySummary[];
  };
  const colabL4Data = rawColabBenchmarkL4 as {
    schema: string;
    generated_at_utc: string;
    repo_head: string;
    gpu: string;
    vram_gb: number;
    seed: number;
    bootstrap_resamples: number;
    source_benchmark_sha256: string;
    arm1_results: readonly ColabArm1Entry[];
    arm2_results: readonly ColabArm2Entry[];
  };

  const evidenceBundle = parsePmevEvidenceBundle(rawEvidenceBundle);

  const colabL4Run: ColabBlindBenchmarkRun = {
    runId: 'l4-qwen25-14b-7b-awq-2026-12-30',
    schema: colabL4Data.schema,
    generatedAtUtc: colabL4Data.generated_at_utc,
    repoHead: colabL4Data.repo_head,
    gpu: colabL4Data.gpu,
    vramGb: colabL4Data.vram_gb,
    hardwareLabel: `${colabL4Data.gpu} (${colabL4Data.vram_gb.toFixed(1)} GB VRAM)`,
    modelsEvaluated: colabL4Data.arm2_results.map((r) => r.hf_id),
    seed: colabL4Data.seed,
    bootstrapResamples: colabL4Data.bootstrap_resamples,
    sourceBenchmarkSha256: colabL4Data.source_benchmark_sha256,
    resultsPath: 'data/pmev_sprint1_benchmark_a100.json',
    resultsSha256: '6a072cb4c301cdf5a2cb8a1416f98573e6d6901faad13fa7ba4662e77a27c1cc',
    summaryReportPath: 'reports/RESUMO_SPRINT1_BENCHMARK_A100.md',
    summaryReportSha256: 'f6287f7e6972cc145539edafd10984c6e6520a612f3d5a63c31fa7c6277b09a7',
    arm1Results: colabL4Data.arm1_results,
    arm2Results: colabL4Data.arm2_results,
    pairedNLe4Note: {
      nCases: 30,
      oracleIcmMse: { mean: 12.0399, ciLo: 7.3891, ciHi: 17.1762 },
      oracleFgsMse: { mean: 12.0746, ciLo: 7.3885, ciHi: 17.259 },
      deltaFgsMinusIcm: { mean: 0.0347, ciLo: -0.0023, ciHi: 0.1066 },
    },
  };

  return {
    sensitivityVersion: sensitivityData.benchmark_version,
    sensitivityRows: sensitivityData.rows,
    hypotheses: hypothesesData.hipoteses,
    capabilitiesUpdatedAt: capabilitiesData.updated_at,
    totalEnginesCount: capabilitiesData.capabilities.length,
    frontierEngines: capabilitiesData.capabilities
      .filter((entry) => FRONTIER_ENGINE_IDS.has(entry.engine_id))
      .map((entry) => ({
        engine_id: entry.engine_id,
        display_name: entry.display_name,
        implementation_level: entry.implementation_level,
        runtimes: entry.runtimes,
        api_routes: entry.api_routes,
        limitations: entry.limitations,
      })),
    evidenceBundle,
    reproducibilitySeal: {
      bundleSha256: evidenceBundle.bundle_sha256,
      digestAmostra: evidenceBundle.digest_amostra,
      seed: evidenceBundle.seed,
      bootstrapResamples: evidenceBundle.bootstrap_resamples,
      bootstrapUnit: 'tournament',
      funnel: {
        scannedTournaments: evidenceBundle.funnel.tourneydata_distinct,
        eligibleNlheTotal: evidenceBundle.funnel.eligible_nlhe_total,
        eligibleWithFinish: evidenceBundle.funnel.eligible_with_finish,
        matchedHands: evidenceBundle.funnel.hands_matched_eligible_nlhe,
      },
      evidenceEndpoint: '/api/v1/pmev/evidence',
      falsifyEndpoint: '/api/v1/pmev/falsify',
    },
    realDatasetSummary: {
      schema: PMEV_BENCHMARK.schema,
      generatedAt: PMEV_BENCHMARK.gerado_em,
      digestSha256: PMEV_BENCHMARK.digest_amostra,
      totalStates: PMEV_BENCHMARK.estados_total,
      structuresCount: PMEV_BENCHMARK.estruturas.length,
      structures: PMEV_BENCHMARK.estruturas.map((s) => ({
        id: s.id,
        rotulo: s.rotulo,
        estados: s.estados,
        torneios: s.torneios,
      })),
    },
    colabBlindBenchmarks: [colabL4Run],
  };
}
