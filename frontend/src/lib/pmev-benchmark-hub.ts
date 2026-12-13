import rawCapabilities from '../../../data/engine_capabilities.json';
import rawEvidenceBundle from '../../../data/pmev_evidence_bundle.v1.json';
import rawSensitivity from '../../../data/pmev_benchmark.json';
import rawHypotheses from '../../../data/pmev_hypotheses.json';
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
  readonly estado_evidencia: 'sem_evidencia' | 'evidencia_transcrita_nao_reproduzivel' | 'evidencia_reproduzivel';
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

export interface BenchmarkHubPayload {
  readonly sensitivityVersion: string;
  readonly sensitivityRows: readonly SensitivityRow[];
  readonly hypotheses: readonly HypothesisEntry[];
  readonly realDatasetSummary: RealDatasetSummary;
  readonly capabilitiesUpdatedAt: string;
  readonly totalEnginesCount: number;
  readonly frontierEngines: readonly FrontierEngineCapabilitySummary[];
  readonly evidenceBundle: PmevEvidenceBundleV1;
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
    evidenceBundle: parsePmevEvidenceBundle(rawEvidenceBundle),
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
  };
}
