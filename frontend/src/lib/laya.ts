/**
 * @file laya.ts
 * @path frontend/src/lib/laya.ts
 * @role Funcao TypeScript paralela de ruin_priority_from_intencao (laya S1).
 *
 * Converte o sinal System-1 (nao_latin_fraction_pct) do frontend ao prior
 * de ruína (Teorema 2) no formato [1.0, 1.30].
 *
 * PARIDADE: Fronteira backend (engine/vitoi_perspective_engine.py) <-> frontend.
 * Escala [1.0, 1.30] = latent/ingles -> ruin_prior=1.0 (desativado).
 * nao-latin/incerto -> ruin_prior > 1.0 (conservador, aniquila variância).
 *
 * @see tests/test_laya_ruin_prior_etapa0.py | engine/vitoi_perspective_engine.py::ruin_prior
 * @format
 */

import { fetchJson } from '@/lib/client-fetch';

export const CANONICAL_LAYA_MODEL = 'multilingual';
export const CANONICAL_LAYA_REPO = 'convaiinnovations/laya-multilingual';

export interface IntencaoS1 {
  idioma?: string;
  script?: string;
  is_english?: boolean;
  modelo_sugerido?: string;
  nao_latin_fraction_pct?: number;
  reason?: string;
  confidence?: number;
  noul?: number;
  choice?: string;
  score?: number;
  provenia?: {
    engine_id?: string;
    implementation_level?: string;
    runtime_used?: string;
    model_used?: string;
    intended_model?: string;
    weights_loaded?: boolean;
    fallback_used?: boolean;
    assumptions?: string[];
    limitations?: string[];
    units?: string[];
  };
}

export interface LayaPredictionPayload {
  answers: Record<string, unknown>;
  model_used: string;
  device: string;
  n_tokens: number;
  latency_ms: number;
  noul: number | null;
  choice: string | null;
  score: number | null;
  confidence?: number | null;
  provenia: {
    engine_id: string;
    implementation_level: string;
    runtime_used: string;
    model_used: string;
    intended_model: string;
    weights_loaded: boolean;
    fallback_used: boolean;
    assumptions: string[];
    limitations: string[];
    units: string[];
  };
}

/**
 * Converte intencao_s1 do Laya em prior de ruína (1.0 a 1.30).
 *
 * - 1.0 = latim/inglês (desativado, backward-compat)
 * - >1.0 = não-latim/incerto -> prior conservador (aniquila variância, SOTA GOLD)
 *
 * O clamping de 0.30 excessivo foi medido:
 * - nao-latin=100% -> prior=1.30 (teto seguro de modulação conservador)
 */
export function ruinPriorityFromIntencao(intencaoS1: IntencaoS1 | null | undefined): number {
  if (!intencaoS1) return 1.0;
  const frac = (intencaoS1.nao_latin_fraction_pct ?? 0) / 100.0;
  const prior = 1.0 + frac * 0.3;
  return Math.max(1.0, Math.min(1.3, prior));
}

/**
 * Deriva prior de ruína (Teorema 2) a partir de predição Laya Multilingual calibrada.
 *
 * Se noul ou confidence estiverem disponíveis via RLCD, modula a barreira de ruína
 * diretamente pela incerteza calibrada da rede neural.
 */
export function ruinPriorityFromLayaPrediction(prediction: LayaPredictionPayload | null | undefined): number {
  if (!prediction) return 1.0;
  if (prediction.noul !== null && prediction.noul !== undefined) {
    const noul = Number(prediction.noul);
    const prior = 1.0 + (1.0 - noul) * 0.3;
    return Math.max(1.0, Math.min(1.3, prior));
  }
  if (prediction.confidence !== null && prediction.confidence !== undefined) {
    const conf = Number(prediction.confidence);
    const prior = 1.0 + (1.0 - conf) * 0.3;
    return Math.max(1.0, Math.min(1.3, prior));
  }
  return 1.0;
}

/**
 * Fallback heurístico determinístico S1 quando o microserviço `:8192` está
 * offline — fonte TS única consumida pelas rotas `laya/predict` e
 * `laya/solve` (antes duplicada nas duas). O sinal é a fração não-latina do
 * estado, convertida no mesmo prior de ruína do backend (Teorema 2);
 * proveniência sempre declara simulação sem pesos (`fallback_used: true`).
 */
export function simularPredicaoHeuristica(
  state: string | Record<string, unknown>,
  questions?: Record<string, unknown>,
  modelOverride?: string,
): LayaPredictionPayload {
  const stateText = typeof state === 'string' ? state : JSON.stringify(state);
  const clean = stateText || '';
  const nonLatinMatch = clean.match(/[^\u0000-\u024F\u1E00-\u1EFF]/g);
  const nonLatinCount = nonLatinMatch ? nonLatinMatch.length : 0;
  const frac = clean.length > 0 ? nonLatinCount / clean.length : 0.0;
  const rp = ruinPriorityFromIntencao({ nao_latin_fraction_pct: Number((frac * 100).toFixed(2)) });
  const noul = Math.max(0.0, Math.min(1.0, Number((1.0 - (rp - 1.0) / 0.3).toFixed(4))));

  const targetModel = modelOverride || CANONICAL_LAYA_MODEL;

  return {
    answers: questions || {},
    model_used: targetModel,
    device: 'edge-runtime-ts',
    n_tokens: Math.min(8192, Math.max(1, Math.round(clean.length / 4))),
    latency_ms: 1.25,
    noul,
    choice: noul > 0.7 ? 'simple' : 'complex',
    score: noul,
    confidence: Math.max(0.5, noul),
    provenia: {
      engine_id: 'laya-s1-predict-ts-simulation',
      implementation_level: 'simulation',
      runtime_used: 'nextjs-typescript',
      model_used: CANONICAL_LAYA_REPO,
      intended_model: targetModel,
      weights_loaded: false,
      fallback_used: true,
      assumptions: [
        'laya-predict-ts-simulation',
        'canonical-model=multilingual',
        'shannon-entropy-parity',
        'solver-bridge-coupled',
      ],
      limitations: ['typescript-edge-runtime-simulation', 'no-torch-cuda-in-next-edge', 'advisory-modulation'],
      units: ['ms', 'tokens', 'probability', 'score'],
    },
  };
}

export interface LayaSolverBridgePayload {
  target_solver: string;
  adapted_parameters: Record<string, unknown>;
  s1_prediction: LayaPredictionPayload;
  ruin_priority: number;
  framework_signals: Record<string, unknown>;
  provenia: {
    engine_id: string;
    implementation_level: string;
    runtime_used: string;
    model_used: string;
    intended_model: string;
    weights_loaded: boolean;
    fallback_used: boolean;
    assumptions: string[];
    limitations: string[];
    units: string[];
  };
}

interface SolverAdaptContext {
  rp: number;
  noul: number;
  choice: string;
}

type SolverAdapterFn = (
  params: Record<string, unknown>,
  signals: Record<string, unknown>,
  ctx: SolverAdaptContext,
) => void;

function adaptPluribus(
  params: Record<string, unknown>,
  signals: Record<string, unknown>,
  { rp, noul, choice }: SolverAdaptContext,
): void {
  const baseIters = Number(params['iterations'] ?? 500);
  if (noul > 0.7 || choice === 'complex') {
    params['iterations'] = Math.round(baseIters * 1.5);
    params['lambda_factor'] = Number((Number(params['lambda_factor'] ?? 1.2) * rp).toFixed(4));
  }
  signals['pluribus_depth_multiplier'] = choice === 'complex' ? 1.2 : 1.0;
}

function adaptDeepstack(
  params: Record<string, unknown>,
  signals: Record<string, unknown>,
  { noul }: SolverAdaptContext,
): void {
  const baseTol = Number(params['tolerance'] ?? 0.01);
  params['tolerance'] = Number((baseTol * (1.0 + noul * 0.5)).toFixed(6));
  signals['continual_resolving_tightened'] = noul > 0.5;
}

function adaptPmevPerspective(
  params: Record<string, unknown>,
  signals: Record<string, unknown>,
  { rp }: SolverAdaptContext,
): void {
  params['ruin_prior'] = rp;
  signals['pmev_barrier_inflation'] = Number((((rp - 1.0) / 0.3) * 100.0).toFixed(2));
}

function adaptCfrPlus(
  params: Record<string, unknown>,
  signals: Record<string, unknown>,
  { noul }: SolverAdaptContext,
): void {
  params['discount_alpha'] = Number((0.6 + 0.3 * (1.0 - noul)).toFixed(4));
  signals['cfr_regret_matching_plus'] = true;
  signals['cfr_discount_alpha'] = params['discount_alpha'];
}

function adaptMonteCarlo(
  params: Record<string, unknown>,
  signals: Record<string, unknown>,
  { rp, noul, choice }: SolverAdaptContext,
): void {
  const baseSamples = Number(params['simulations_count'] ?? 10000);
  if (noul > 0.6 || choice === 'complex') {
    params['simulations_count'] = Math.round(baseSamples * 1.5);
  }
  params['ruin_prior'] = rp;
  const baseConf = Number(params['confidence_level'] ?? 0.95);
  params['confidence_level'] = Number(Math.min(0.99, baseConf + (noul > 0.5 ? 0.02 : 0.0)).toFixed(4));
  signals['monte_carlo_sample_expansion'] = noul > 0.6 || choice === 'complex';
  signals['ruin_barrier_factor'] = rp;
}

function adaptTimesfm(
  params: Record<string, unknown>,
  signals: Record<string, unknown>,
  { rp, noul }: SolverAdaptContext,
): void {
  const baseHorizon = Number(params['horizon'] ?? 5);
  if (noul > 0.5) {
    params['horizon'] = Math.round(baseHorizon * (1.0 + noul * 0.5));
  }
  params['quantile_focus'] = rp > 1.1 ? 'quantile_90' : 'quantile_50';
  const rawMode = params['mode'];
  const mode = typeof rawMode === 'string' ? rawMode.toLowerCase() : 'commercial';
  params['preferred_model'] = mode === 'research' ? 'timesfm-3.0-330m' : 'timesfm-2.5-200m';
  signals['timesfm_volatility_prior'] = Number(noul.toFixed(4));
  signals['timesfm_ruin_adjusted_horizon'] = params['horizon'] ?? baseHorizon;
}

function adaptDreamRsi(
  params: Record<string, unknown>,
  signals: Record<string, unknown>,
  { rp, noul, choice }: SolverAdaptContext,
): void {
  const baseMargin = Number(params['pruning_margin'] ?? 0.02);
  params['pruning_margin'] = Number((baseMargin * rp).toFixed(4));
  params['s1_pruning_threshold'] = Number((0.2 + 0.15 * (1.0 - noul)).toFixed(4));
  params['fast_path_heuristic'] = choice !== 'complex' && noul < 0.4;
  signals['dream_rsi_pruning_tightened'] = rp > 1.1;
  signals['s1_pre_filtering_enabled'] = true;
}

function adaptProspectTheory(
  params: Record<string, unknown>,
  _signals: Record<string, unknown>,
  { rp }: SolverAdaptContext,
): void {
  const lambdaLoss = Number(params['loss_aversion_lambda'] ?? 2.25);
  params['loss_aversion_lambda'] = Number((lambdaLoss * rp).toFixed(4));
}

function adaptShannonEntropy(
  _params: Record<string, unknown>,
  signals: Record<string, unknown>,
  { noul }: SolverAdaptContext,
): void {
  signals['shannon_uncertainty_bits'] = Number((noul > 0 ? -noul * Math.log2(Math.max(noul, 1e-6)) : 0.0).toFixed(4));
}

function adaptGenericFramework(
  params: Record<string, unknown>,
  signals: Record<string, unknown>,
  { noul, choice }: SolverAdaptContext,
): void {
  params['horizon_expansion_factor'] = Number((1.0 + noul * 0.5).toFixed(4));
  signals['framework_cognitive_load'] = choice;
}

const SOLVER_ADAPTERS: Record<string, SolverAdapterFn> = {
  pluribus: adaptPluribus,
  deepstack: adaptDeepstack,
  'pmev-perspective': adaptPmevPerspective,
  'cfr-plus': adaptCfrPlus,
  'monte-carlo': adaptMonteCarlo,
  timesfm: adaptTimesfm,
  'timesfm-forecaster': adaptTimesfm,
  'dream-rsi': adaptDreamRsi,
  'dream-timesfm': adaptDreamRsi,
  'pmev-dream': adaptDreamRsi,
  'prospect-theory': adaptProspectTheory,
  'shannon-entropy': adaptShannonEntropy,
  libratus: adaptGenericFramework,
  antevisao: adaptGenericFramework,
  'systems-theory': adaptGenericFramework,
  'universal-importer': adaptGenericFramework,
};

/**
 * Modula parâmetros de solvers analíticos no frontend com base em sinais S1 da Laya.
 * Espelha fielmente a lógica de llm/laya_solver_adapter.py.
 */
export function adaptForSolverClient(
  solverName: string,
  prediction: LayaPredictionPayload,
  baseParameters?: Record<string, unknown>,
): LayaSolverBridgePayload {
  // Paridade com llm/laya_solver_adapter.py: solver fora do conjunto
  // suportado normaliza para 'universal-importer' (nunca vaza a chave crua).
  const rawSolverKey = (solverName || '').toLowerCase().trim();
  const solverKey = rawSolverKey in SOLVER_ADAPTERS ? rawSolverKey : 'universal-importer';
  const params: Record<string, unknown> = { ...baseParameters };
  const signals: Record<string, unknown> = {};

  const rp = ruinPriorityFromLayaPrediction(prediction);
  const noul = prediction.noul ?? 0.0;
  const choice = prediction.choice ?? 'moderate';

  const adapter = SOLVER_ADAPTERS[solverKey];
  if (adapter) {
    adapter(params, signals, { rp, noul, choice });
  }

  signals['s1_confidence_score'] = prediction.score ?? 0.5;

  return {
    target_solver: solverKey,
    adapted_parameters: params,
    s1_prediction: prediction,
    ruin_priority: rp,
    framework_signals: signals,
    provenia: {
      engine_id: `laya-solver-adapter-${solverKey}-ts`,
      implementation_level: prediction.provenia?.weights_loaded
        ? 'trained-model'
        : prediction.provenia?.implementation_level || 'simulation',
      runtime_used: prediction.provenia?.runtime_used || 'nextjs-typescript',
      model_used: prediction.model_used,
      intended_model: CANONICAL_LAYA_MODEL,
      weights_loaded: Boolean(prediction.provenia?.weights_loaded),
      fallback_used: Boolean(prediction.provenia?.fallback_used),
      assumptions: [
        ...(prediction.provenia?.assumptions || []),
        `solver-adapted=${solverKey}`,
        'laya-s1-ts-solver-adapter',
        'ruin-priority-injected',
      ],
      limitations: [...(prediction.provenia?.limitations || []), 'adapter-modulation-is-advisory'],
      units: ['ruin_priority', 'adaptation_factor'],
    },
  };
}

/**
 * Heavy unit. Test reference: engine/vitoi_perspective_engine.py::premioDeRiscoCanonico
 */
export const LAYA_TEST_REFERENCE = {
  testMapping: {
    latim: 1.0,
    misto: 1.15,
    naoLatim: 1.3,
    exagerado: 1.3,
  },
};

export interface SpeculativeSolveOutput {
  speculativeResult: LayaSolverBridgePayload;
  settledPromise: Promise<LayaSolverBridgePayload>;
  isSpeculative: true;
}

/**
 * Executa o padrao de Execucao Especulativa S1/S2 no frontend.
 * Retorna imediatamente a predicao heuristica/S1 em <10ms e dispara uma Promise
 * em segundo plano para validar/reconciliar com o solver S2 real (API ou WASM).
 */
export function speculativeSolve(
  solverName: string,
  stateTextOrDict: string | Record<string, unknown>,
  baseParameters?: Record<string, unknown>,
  fastPrediction?: LayaPredictionPayload,
  options?: { readonly timeoutMs?: number },
): SpeculativeSolveOutput {
  const initialPrediction: LayaPredictionPayload = fastPrediction || {
    answers: {},
    model_used: CANONICAL_LAYA_MODEL,
    device: 'edge-client (speculative)',
    n_tokens: 0,
    latency_ms: 1.0,
    noul: 0.95,
    choice: 'simple',
    score: 0.95,
    confidence: 1.0,
    provenia: {
      engine_id: 'laya-s1-speculative-fast-path',
      implementation_level: 'primitive',
      runtime_used: 'frontend-speculative',
      model_used: CANONICAL_LAYA_MODEL,
      intended_model: CANONICAL_LAYA_MODEL,
      weights_loaded: false,
      fallback_used: true,
      assumptions: ['speculative-draft-optimistic'],
      limitations: ['provisional-awaiting-s2-settlement'],
      units: ['ms', 'probability'],
    },
  };

  const speculativeResult = adaptForSolverClient(solverName, initialPrediction, baseParameters);

  const settledPromise = (async (): Promise<LayaSolverBridgePayload> => {
    try {
      if (typeof fetch !== 'undefined') {
        // Contrato real da rota: { solver_name, state, base_parameters } →
        // { status, bridge_result }. Desembrulhar o envelope é obrigatório —
        // devolver o envelope como payload era o bug corrigido em 2026-12-09.
        const data = await fetchJson<{ bridge_result?: LayaSolverBridgePayload }>('/api/sota/laya/solve', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            solver_name: solverName,
            state: stateTextOrDict,
            base_parameters: baseParameters || {},
          }),
          timeoutMs: options?.timeoutMs ?? 4_000,
        });
        if (data?.bridge_result) return data.bridge_result;
      }
    } catch {
      // Fail-open: em caso de timeout ou rede indisponivel, mantem o resultado especulativo
    }
    return speculativeResult;
  })();

  return {
    speculativeResult,
    settledPromise,
    isSpeculative: true,
  };
}
