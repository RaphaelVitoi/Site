'use client';

import { useCallback, useEffect, useState } from 'react';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { executeMatrixFreeEquilibrium, type EquilibriumAlgorithm } from '@/lib/matrixFreeEquilibrium';
import { createPublicBeliefState } from '@/lib/pbsContract';
import { pseudoHarmonicMapping } from '@/lib/claudicoTranslate';

interface MatrixFreeApiPayload {
  readonly status?: string;
  readonly algorithm: EquilibriumAlgorithm;
  readonly game_value: number;
  readonly duality_gap: number;
  readonly converged: boolean;
  readonly iterations_run: number;
  readonly spectral_norm: number;
  readonly hero_strategy: readonly number[];
  readonly villain_strategy: readonly number[];
}

interface Mfg1DApiPayload {
  readonly status?: string;
  readonly converged: boolean;
  readonly iterations_run: number;
  readonly fixed_point_residual: number;
  readonly max_mass_conservation_error: number;
  readonly bust_mass_terminal: number;
  readonly prior_applied?: boolean;
  readonly prior_reason?: string;
  readonly regime?: string | null;
  readonly cell?: string | null;
  readonly mass_tourneys?: number | null;
  readonly regime_actions?: number | null;
}

const MFG_REGIME_SPEEDS = ['vanilla_regular', 'turbo', 'hyper_turbo', 'unknown_speed'] as const;
const MFG_REGIME_FORMATS = [
  'vanilla_freezeout',
  'pko_bounty',
  'rebuy_reentry',
  'satellite',
  'don_fifty50',
  'spin_wta',
] as const;
const MFG_REGIME_FIELDS = ['mtt_181p', 'mtt_46_180p', 'sng_11_45p', 'stt_4_10p', 'hu_2p', 'spin_3p'] as const;

/** SPR cru: vazio, nao-numerico/NaN ou < 0 (dominio backend ge=0) => undefined (omitir). */
function parseOptionalSpr(raw: string): number | undefined {
  const trimmed = raw.trim();
  if (!trimmed) {
    return undefined;
  }
  const parsed = Number(trimmed);
  return Number.isFinite(parsed) && parsed >= 0 ? parsed : undefined;
}

interface KktCalibrateApiPayload {
  readonly status?: string;
  readonly theta_opt: readonly number[];
  readonly initial_loss: number;
  readonly final_loss: number;
  readonly grad_norm: number;
  readonly iterations: number;
  readonly converged: boolean;
  readonly max_kkt_residual: number;
}

interface EgraphApiPayload {
  readonly status?: string;
  readonly preset: string;
  readonly original_cost: number;
  readonly optimized_cost: number;
  readonly cost_reduction: number;
  readonly eclasses: number;
  readonly enodes: number;
  readonly iterations: number;
  readonly saturated: boolean;
  readonly evaluated_original: number | null;
  readonly evaluated_optimized: number | null;
}

interface SolverPortfolioEntry {
  readonly solver_id: string;
  readonly available: boolean;
  readonly version: string | null;
}

interface SolverPortfolioApiPayload {
  readonly status?: string;
  readonly problem_class: string;
  readonly selected_solver: string;
  readonly selected_version: string | null;
  readonly solvers: readonly SolverPortfolioEntry[];
  readonly highs_crosscheck?: {
    readonly game_value?: number;
  } | null;
}

interface DeepStackApiPayload {
  readonly status?: string;
  readonly street: string;
  readonly gadget_game_bounds: Readonly<Record<string, number>>;
  readonly aggregated_action_frequencies: Readonly<Record<string, number>>;
  readonly iterations_run: number;
}

interface RebelApiPayload {
  readonly status?: string;
  readonly hero_range_entropy: number;
  readonly villain_range_entropy: number;
  readonly is_terminal: boolean;
  readonly board_card_count: number;
  readonly normalized_ranges_valid: boolean;
  readonly entropy_delta_alert: string | null;
}

interface ClaudicoApiPayload {
  readonly status?: string;
  readonly mapped_distribution: Readonly<Record<string, number>>;
  readonly target_bet: number;
}

const DEFAULT_DEEPSTACK_PAYLOAD = {
  street: 'flop',
  pot: 12,
  ranges_ip: { AA: 0.4, AKs: 0.35, QQ: 0.25 },
  ranges_oop: { KK: 0.45, JJ: 0.3, TT: 0.25 },
  opponent_cfvs: {},
  iterations: 100,
} as const;

const DEFAULT_REBEL_PAYLOAD = {
  board: ['Ah', 'Kd', '2c'],
  pot: 12.5,
  hero_range: { AA: 0.5, KK: 0.3, AKs: 0.2 },
  villain_range: { QQ: 0.4, JJ: 0.35, AKo: 0.25 },
} as const;

const DEFAULT_CLAUDICO_PAYLOAD = {
  actual_bet: 50,
  allowed_bets: [25, 75, 150],
  pot_size: 100,
} as const;

interface EngineCallState<T> {
  readonly data: T | null;
  readonly statusText: string;
  readonly mode: 'backend' | 'local-fallback' | 'pending' | 'unavailable';
}

const DEFAULT_PAYOFF_MATRIX = [1.5, 0.5, 0.5, 1.0];

const DEFAULT_KKT_PAYLOAD = {
  observations: [
    {
      base_payoff: [
        [1.0, 0.0],
        [0.0, 1.0],
      ],
      payoff_basis: [
        [
          [0.4, -0.1],
          [0.0, -0.2],
        ],
      ],
      target_hero: [0.58, 0.42],
      target_villain: [0.49, 0.51],
      weight: 1.0,
    },
    {
      base_payoff: [
        [1.2, 0.2],
        [0.1, 0.9],
      ],
      payoff_basis: [
        [
          [0.3, -0.2],
          [0.1, -0.1],
        ],
      ],
      target_hero: [0.64, 0.36],
      target_villain: [0.53, 0.47],
      weight: 1.0,
    },
    {
      base_payoff: [
        [0.8, 0.1],
        [0.3, 1.1],
      ],
      payoff_basis: [
        [
          [0.5, 0.0],
          [-0.2, 0.2],
        ],
      ],
      target_hero: [0.52, 0.48],
      target_villain: [0.56, 0.44],
      weight: 1.0,
    },
  ],
  theta_init: [0.0],
  tau: 0.25,
  l2_reg: 0.001,
  loss_type: 'kl',
  min_samples: 3,
  max_opt_iters: 60,
} as const;

async function postCanonicalSolver<T>(
  solver: string,
  payload: Record<string, unknown>,
): Promise<{ ok: true; data: T } | { ok: false; status: number; message: string }> {
  try {
    const res = await fetch('/api/sota/canonical', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ solver, payload }),
      cache: 'no-store',
    });
    const json = (await res.json().catch(() => null)) as (T & { status?: string; error?: string }) | null;
    if (res.ok && json && (!json.status || json.status === 'SUCCESS')) {
      return { ok: true, data: json };
    }
    if (res.status === 401) {
      return {
        ok: false,
        status: 401,
        message: 'Sessão autenticada necessária para executar este motor no backend Python.',
      };
    }
    return {
      ok: false,
      status: res.status,
      message: json?.error || `Backend indisponível (HTTP ${res.status}).`,
    };
  } catch {
    return { ok: false, status: 503, message: 'Gateway Nexus offline no momento.' };
  }
}

const STATUS_TAG_TONE_CLASSES: Record<EngineCallState<unknown>['mode'], string> = {
  backend: 'border-emerald-400/30 bg-emerald-500/15 text-emerald-200',
  'local-fallback': 'border-amber-400/30 bg-amber-500/15 text-amber-200',
  pending: 'border-white/10 bg-white/5 text-text-muted',
  unavailable: 'border-white/10 bg-white/5 text-text-muted',
};

function StatusTag({ mode, text }: Readonly<{ mode: EngineCallState<unknown>['mode']; text: string }>) {
  const toneClass = STATUS_TAG_TONE_CLASSES[mode];
  const icon = mode === 'backend' ? 'fa-bolt' : 'fa-calculator';

  return (
    <span
      className={`inline-flex items-center gap-1.5 rounded-full border px-2.5 py-1 font-mono text-[10px] ${toneClass}`}
    >
      <i className={`fa-solid ${icon} text-[9px]`} aria-hidden="true" />
      <span>{text}</span>
    </span>
  );
}

export function FrontierPmevLabPanel() {
  // 1. Matrix-Free OGDA/PDHG
  const [algo, setAlgo] = useState<EquilibriumAlgorithm>('pdhg');
  const [localRuntime, setLocalRuntime] = useState<'typescript' | 'wasm'>('typescript');
  const [matrixState, setMatrixState] = useState<EngineCallState<MatrixFreeApiPayload>>(() => {
    const local = executeMatrixFreeEquilibrium({
      payoffs: DEFAULT_PAYOFF_MATRIX,
      rows: 2,
      cols: 2,
      algorithm: 'pdhg',
      maxIters: 2000,
      tol: 1e-6,
    });
    return {
      data: {
        algorithm: local.result.algorithm,
        game_value: local.result.gameValue,
        duality_gap: local.result.dualityGap,
        converged: local.result.converged,
        iterations_run: local.result.iterationsRun,
        spectral_norm: local.result.spectralNorm,
        hero_strategy: local.result.heroStrategy,
        villain_strategy: local.result.villainStrategy,
      },
      mode: 'local-fallback',
      statusText: `Runtime Local (${local.runtimeUsed})`,
    };
  });

  // 2. MFG 1D
  const [mfgSigma, setMfgSigma] = useState(12);
  const [mfgBlindDrift, setMfgBlindDrift] = useState(2);
  const [mfgBeta, setMfgBeta] = useState(0.75);
  const [mfgRegimeSpeed, setMfgRegimeSpeed] = useState('');
  const [mfgRegimeFormat, setMfgRegimeFormat] = useState('');
  const [mfgRegimeField, setMfgRegimeField] = useState('');
  const [mfgEffectiveSpr, setMfgEffectiveSpr] = useState('');
  const [mfgState, setMfgState] = useState<EngineCallState<Mfg1DApiPayload>>({
    data: null,
    mode: 'pending',
    statusText: 'Aguardando execução...',
  });

  // 3. KKT Implicit
  const [kktState, setKktState] = useState<EngineCallState<KktCalibrateApiPayload>>({
    data: null,
    mode: 'pending',
    statusText: 'Pronto para calibrar',
  });

  // 4. E-Graph Optimizer
  const [egraphPreset, setEgraphPreset] = useState<'f4_absorption' | 'redundant_identity' | 'double_negation'>(
    'f4_absorption',
  );
  const [egraphState, setEgraphState] = useState<EngineCallState<EgraphApiPayload>>({
    data: null,
    mode: 'pending',
    statusText: 'Aguardando execução...',
  });

  // 5. Solver Portfolio
  const [problemClass, setProblemClass] = useState<string>('zero_sum_equilibrium');
  const [portfolioState, setPortfolioState] = useState<EngineCallState<SolverPortfolioApiPayload>>({
    data: null,
    mode: 'pending',
    statusText: 'Aguardando sonda...',
  });

  // 6. DeepStack Continual Resolving (sem gêmeo TS — backend ou indisponível)
  const [deepstackState, setDeepstackState] = useState<EngineCallState<DeepStackApiPayload>>({
    data: null,
    mode: 'pending',
    statusText: 'Aguardando execução...',
  });

  // 7. Rebel PBS (fallback local via contrato pbsContract)
  const [rebelState, setRebelState] = useState<EngineCallState<RebelApiPayload>>({
    data: null,
    mode: 'pending',
    statusText: 'Aguardando avaliação...',
  });

  // 8. Claudico Translate (fallback local harmônico em lib/claudicoTranslate)
  const [claudicoState, setClaudicoState] = useState<EngineCallState<ClaudicoApiPayload>>({
    data: null,
    mode: 'pending',
    statusText: 'Aguardando tradução...',
  });

  const runMatrixFree = useCallback(async () => {
    const res = await postCanonicalSolver<MatrixFreeApiPayload>('matrix-free', {
      payoffs: DEFAULT_PAYOFF_MATRIX,
      rows: 2,
      cols: 2,
      algorithm: algo,
      max_iters: 2000,
      tol: 1e-6,
    });
    if (res.ok) {
      setMatrixState({ data: res.data, mode: 'backend', statusText: 'Backend Python SOTA' });
      return;
    }
    // Runtime local opt-in: WASM (Rust via wasm-pack) só carrega sob demanda
    // do operador; TS puro é o default e o fallback do envelope decide.
    let wasmExecutor = null;
    if (localRuntime === 'wasm') {
      try {
        const mod = await import('@/lib/equilibriumWasmRuntime.browser');
        wasmExecutor = await mod.createEquilibriumBrowserWasmExecutor();
      } catch {
        wasmExecutor = null;
      }
    }
    const local = executeMatrixFreeEquilibrium(
      {
        payoffs: DEFAULT_PAYOFF_MATRIX,
        rows: 2,
        cols: 2,
        algorithm: algo,
        maxIters: 2000,
        tol: 1e-6,
      },
      wasmExecutor ? { wasm: wasmExecutor, preferredRuntimes: ['wasm', 'typescript'] } : undefined,
    );
    setMatrixState({
      data: {
        algorithm: local.result.algorithm,
        game_value: local.result.gameValue,
        duality_gap: local.result.dualityGap,
        converged: local.result.converged,
        iterations_run: local.result.iterationsRun,
        spectral_norm: local.result.spectralNorm,
        hero_strategy: local.result.heroStrategy,
        villain_strategy: local.result.villainStrategy,
      },
      mode: 'local-fallback',
      statusText: `Local (${local.runtimeUsed}${local.fallbackUsed ? ' · fallback' : ''}) · HTTP ${res.status}`,
    });
  }, [algo, localRuntime]);

  const runMfg1d = useCallback(async () => {
    const effectiveSpr = parseOptionalSpr(mfgEffectiveSpr);
    const res = await postCanonicalSolver<Mfg1DApiPayload>('mfg-1d', {
      grid_size: 32,
      time_steps: 20,
      sigma: mfgSigma,
      blind_drift: mfgBlindDrift,
      concavity_beta: mfgBeta,
      max_mfg_iters: 40,
      ...(mfgRegimeSpeed ? { regime_speed: mfgRegimeSpeed } : {}),
      ...(mfgRegimeFormat ? { regime_format: mfgRegimeFormat } : {}),
      ...(mfgRegimeField ? { regime_field: mfgRegimeField } : {}),
      ...(effectiveSpr !== undefined ? { effective_spr: effectiveSpr } : {}),
    });
    if (res.ok) {
      setMfgState({ data: res.data, mode: 'backend', statusText: 'Backend Python SOTA' });
    } else {
      setMfgState({ data: null, mode: 'unavailable', statusText: res.message });
    }
  }, [mfgSigma, mfgBlindDrift, mfgBeta, mfgRegimeSpeed, mfgRegimeFormat, mfgRegimeField, mfgEffectiveSpr]);

  const runKktCalibrate = useCallback(async () => {
    const res = await postCanonicalSolver<KktCalibrateApiPayload>('kkt-implicit', {
      ...DEFAULT_KKT_PAYLOAD,
    });
    if (res.ok) {
      setKktState({ data: res.data, mode: 'backend', statusText: 'Backend Python SOTA' });
    } else {
      setKktState({ data: null, mode: 'unavailable', statusText: res.message });
    }
  }, []);

  const runEgraph = useCallback(async () => {
    const res = await postCanonicalSolver<EgraphApiPayload>('egraph', {
      preset: egraphPreset,
      eval_env: { p_ruin: 0.25, u_terminal: 10.0, v_continue: 40.0 },
    });
    if (res.ok) {
      setEgraphState({ data: res.data, mode: 'backend', statusText: 'Backend Python SOTA' });
    } else {
      setEgraphState({ data: null, mode: 'unavailable', statusText: res.message });
    }
  }, [egraphPreset]);

  const runPortfolio = useCallback(async () => {
    const res = await postCanonicalSolver<SolverPortfolioApiPayload>('solver-portfolio', {
      problem_class: problemClass,
      crosscheck_payoff: [
        [1.5, 0.5],
        [0.5, 1.0],
      ],
    });
    if (res.ok) {
      setPortfolioState({ data: res.data, mode: 'backend', statusText: 'Backend Python SOTA' });
    } else {
      setPortfolioState({ data: null, mode: 'unavailable', statusText: res.message });
    }
  }, [problemClass]);

  const runDeepStack = useCallback(async () => {
    const res = await postCanonicalSolver<DeepStackApiPayload>('deepstack-resolve', {
      ...DEFAULT_DEEPSTACK_PAYLOAD,
    });
    if (res.ok) {
      setDeepstackState({ data: res.data, mode: 'backend', statusText: 'Backend Python SOTA' });
    } else {
      setDeepstackState({ data: null, mode: 'unavailable', statusText: res.message });
    }
  }, []);

  const runRebel = useCallback(async () => {
    const res = await postCanonicalSolver<RebelApiPayload>('rebel-pbs', { ...DEFAULT_REBEL_PAYLOAD });
    if (res.ok) {
      setRebelState({ data: res.data, mode: 'backend', statusText: 'Backend Python SOTA' });
      return;
    }
    // Fallback local: o contrato PBS computa as mesmas entropias no browser.
    const pbs = createPublicBeliefState({
      board: [...DEFAULT_REBEL_PAYLOAD.board],
      pot: DEFAULT_REBEL_PAYLOAD.pot,
      effectiveStack: 120,
      heroRange: { ...DEFAULT_REBEL_PAYLOAD.hero_range },
      villainRange: { ...DEFAULT_REBEL_PAYLOAD.villain_range },
    });
    const heroTotal = Object.values(DEFAULT_REBEL_PAYLOAD.hero_range).reduce((a, b) => a + b, 0);
    const villainTotal = Object.values(DEFAULT_REBEL_PAYLOAD.villain_range).reduce((a, b) => a + b, 0);
    setRebelState({
      data: {
        hero_range_entropy: Number(pbs.heroRangeEntropyBits.toFixed(4)),
        villain_range_entropy: Number(pbs.villainRangeEntropyBits.toFixed(4)),
        is_terminal: pbs.isTerminal,
        board_card_count: pbs.board.length,
        normalized_ranges_valid: Math.abs(heroTotal - 1) <= 0.05 && Math.abs(villainTotal - 1) <= 0.05,
        entropy_delta_alert:
          pbs.villainRangeEntropyBits < 1.0 && Object.keys(DEFAULT_REBEL_PAYLOAD.villain_range).length > 3
            ? 'ALERTA: Range do adversario altamente polarizado (entropia < 1.0 bit).'
            : null,
      },
      mode: 'local-fallback',
      statusText: `Fallback local PBS · HTTP ${res.status}`,
    });
  }, []);

  const runClaudico = useCallback(async () => {
    const res = await postCanonicalSolver<ClaudicoApiPayload>('claudico-translate', {
      ...DEFAULT_CLAUDICO_PAYLOAD,
    });
    if (res.ok) {
      setClaudicoState({ data: res.data, mode: 'backend', statusText: 'Backend Python SOTA' });
      return;
    }
    const dist = pseudoHarmonicMapping({
      actualBet: DEFAULT_CLAUDICO_PAYLOAD.actual_bet,
      allowedBets: DEFAULT_CLAUDICO_PAYLOAD.allowed_bets,
      potSize: DEFAULT_CLAUDICO_PAYLOAD.pot_size,
    });
    setClaudicoState({
      data: {
        mapped_distribution: Object.fromEntries(Object.entries(dist).map(([k, v]) => [k, Number(v.toFixed(4))])),
        target_bet: DEFAULT_CLAUDICO_PAYLOAD.actual_bet,
      },
      mode: 'local-fallback',
      statusText: `Fallback harmônico local · HTTP ${res.status}`,
    });
  }, []);

  useEffect(() => {
    void runMatrixFree();
  }, [runMatrixFree]);

  useEffect(() => {
    void runPortfolio();
  }, [runPortfolio]);

  return (
    <div className="flex flex-col gap-6">
      {/* 1. Matrix-Free Equilibrium */}
      <GlassPanel className="border-white/10 p-6 sm:p-8">
        <div className="mb-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h2 className="m-0 text-lg font-black tracking-tight text-white uppercase">
              Matrix-Free Last-Iterate (OGDA / PDHG) · Paridade WASM / TS / Python
            </h2>
            <p className="text-text-muted m-0 mt-1 text-xs">
              Jogo soma-zero 2×2 [[1.5, 0.5], [0.5, 1.0]] (valor exato de Nash: 0.833333). Executa no backend Python ou
              em fallback local TypeScript/WASM.
            </p>
          </div>
          <StatusTag mode={matrixState.mode} text={matrixState.statusText} />
        </div>

        <div className="mb-4 flex flex-wrap items-center gap-3">
          <select
            aria-label="Algoritmo Matrix-Free"
            value={algo}
            onChange={(e) => setAlgo(e.target.value as EquilibriumAlgorithm)}
            className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 font-mono text-xs text-white uppercase"
          >
            <option value="pdhg">PDHG (Chambolle-Pock)</option>
            <option value="ogda">OGDA (Optimistic GDA)</option>
          </select>
          <select
            aria-label="Runtime local Matrix-Free"
            value={localRuntime}
            onChange={(e) => setLocalRuntime(e.target.value as 'typescript' | 'wasm')}
            className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 font-mono text-xs text-white uppercase"
            title="WASM (Rust) só carrega sob demanda; TypeScript é o fallback do envelope"
          >
            <option value="typescript">Local: TypeScript</option>
            <option value="wasm">Local: WASM (Rust)</option>
          </select>
          <button
            type="button"
            onClick={() => void runMatrixFree()}
            className="bg-accent-indigo-surface rounded-lg border border-white/15 px-4 py-2 font-mono text-xs font-bold text-white uppercase"
          >
            Resolver Equilíbrio
          </button>
        </div>

        {matrixState.data && (
          <div className="grid grid-cols-2 gap-3 font-mono text-xs sm:grid-cols-4">
            <div className="rounded-xl border border-white/10 bg-slate-950/60 p-3">
              <span className="text-text-muted block text-[10px] uppercase">Game Value</span>
              <span className="mt-1 block text-lg font-black text-emerald-200">
                {matrixState.data.game_value.toFixed(6)}
              </span>
            </div>
            <div className="rounded-xl border border-white/10 bg-slate-950/60 p-3">
              <span className="text-text-muted block text-[10px] uppercase">Duality Gap</span>
              <span className="mt-1 block text-lg font-black text-white">
                {matrixState.data.duality_gap.toExponential(2)}
              </span>
            </div>
            <div className="rounded-xl border border-white/10 bg-slate-950/60 p-3">
              <span className="text-text-muted block text-[10px] uppercase">Iterações</span>
              <span className="mt-1 block text-lg font-black text-white">{matrixState.data.iterations_run}</span>
            </div>
            <div className="rounded-xl border border-white/10 bg-slate-950/60 p-3">
              <span className="text-text-muted block text-[10px] uppercase">Hero Strategy</span>
              <span className="mt-1 block text-sm font-bold text-amber-200">
                [{matrixState.data.hero_strategy.map((p) => p.toFixed(3)).join(', ')}]
              </span>
            </div>
          </div>
        )}
      </GlassPanel>

      {/* 2 & 3: MFG 1D & KKT Implicit */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        <GlassPanel className="border-white/10 p-6">
          <div className="mb-4 flex flex-col gap-2">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h3 className="m-0 text-base font-black text-white uppercase">PMev v2 · Mean-Field Games 1D (HJB+FPK)</h3>
              <StatusTag mode={mfgState.mode} text={mfgState.statusText} />
            </div>
            <p className="text-text-muted m-0 text-xs">
              Sistema acoplado backward HJB + forward Fokker-Planck conservativo em grade de stacks.
            </p>
          </div>

          <div className="mb-4 grid grid-cols-3 gap-2 font-mono text-xs">
            <label className="flex flex-col gap-1">
              <span className="text-text-muted">Sigma (σ)</span>
              <input
                type="number"
                min={1}
                step={1}
                value={mfgSigma}
                onChange={(e) => setMfgSigma(Number(e.target.value) || 12)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-2 py-1.5 text-white"
              />
            </label>
            <label className="flex flex-col gap-1">
              <span className="text-text-muted">Blind Drift</span>
              <input
                type="number"
                min={0}
                step={0.5}
                value={mfgBlindDrift}
                onChange={(e) => setMfgBlindDrift(Number(e.target.value) || 0)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-2 py-1.5 text-white"
              />
            </label>
            <label className="flex flex-col gap-1">
              <span className="text-text-muted">Concavidade β</span>
              <input
                type="number"
                min={0.1}
                max={1}
                step={0.05}
                value={mfgBeta}
                onChange={(e) => setMfgBeta(Number(e.target.value) || 0.75)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-2 py-1.5 text-white"
              />
            </label>
          </div>

          <div className="mb-4 grid grid-cols-2 gap-2 font-mono text-xs">
            <label htmlFor="mfg-regime-speed" className="flex flex-col gap-1">
              <span className="text-text-muted">Regime speed</span>
              <select
                id="mfg-regime-speed"
                value={mfgRegimeSpeed}
                onChange={(e) => setMfgRegimeSpeed(e.target.value)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-2 py-1.5 text-white"
              >
                <option value="">(sem regime)</option>
                {MFG_REGIME_SPEEDS.map((speed) => (
                  <option key={speed} value={speed}>
                    {speed}
                  </option>
                ))}
              </select>
            </label>
            <label htmlFor="mfg-regime-format" className="flex flex-col gap-1">
              <span className="text-text-muted">Regime format</span>
              <select
                id="mfg-regime-format"
                value={mfgRegimeFormat}
                onChange={(e) => setMfgRegimeFormat(e.target.value)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-2 py-1.5 text-white"
              >
                <option value="">(sem regime)</option>
                {MFG_REGIME_FORMATS.map((format) => (
                  <option key={format} value={format}>
                    {format}
                  </option>
                ))}
              </select>
            </label>
            <label htmlFor="mfg-regime-field" className="flex flex-col gap-1">
              <span className="text-text-muted">Regime field</span>
              <select
                id="mfg-regime-field"
                value={mfgRegimeField}
                onChange={(e) => setMfgRegimeField(e.target.value)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-2 py-1.5 text-white"
              >
                <option value="">(sem regime)</option>
                {MFG_REGIME_FIELDS.map((field) => (
                  <option key={field} value={field}>
                    {field}
                  </option>
                ))}
              </select>
            </label>
            <label htmlFor="mfg-effective-spr" className="flex flex-col gap-1">
              <span className="text-text-muted">SPR efetivo (opcional)</span>
              <input
                id="mfg-effective-spr"
                type="text"
                inputMode="decimal"
                placeholder="ex.: 2.0"
                value={mfgEffectiveSpr}
                onChange={(e) => setMfgEffectiveSpr(e.target.value)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-2 py-1.5 text-white"
              />
            </label>
          </div>

          <button
            type="button"
            onClick={() => void runMfg1d()}
            className="bg-accent-indigo-surface mb-4 rounded-lg border border-white/15 px-3.5 py-2 font-mono text-xs font-bold text-white uppercase"
          >
            Resolver MFG 1D
          </button>

          {mfgState.data && (
            <div className="grid grid-cols-2 gap-2 font-mono text-xs">
              <div className="rounded-lg border border-white/10 bg-slate-950/60 p-2.5">
                <span className="text-text-muted block text-[10px]">Residual / Massa</span>
                <span className="text-emerald-200">
                  {mfgState.data.fixed_point_residual.toExponential(2)} · err{' '}
                  {mfgState.data.max_mass_conservation_error.toExponential(1)}
                </span>
              </div>
              <div className="rounded-lg border border-white/10 bg-slate-950/60 p-2.5">
                <span className="text-text-muted block text-[10px]">
                  Bust Terminal ({mfgState.data.iterations_run} it)
                </span>
                <span className="text-white">{(mfgState.data.bust_mass_terminal * 100).toFixed(2)}%</span>
              </div>
            </div>
          )}

          {mfgState.data?.prior_reason && mfgState.data.prior_reason !== 'not_requested' && (
            <p className="text-text-muted mt-2 font-mono text-[11px]">
              {typeof mfgState.data.prior_applied === 'boolean' && (
                <>Prior {mfgState.data.prior_applied ? 'aplicado' : 'não aplicado'} · </>
              )}
              <span className="rounded-full border border-white/10 bg-white/5 px-2 py-0.5">
                {mfgState.data.prior_reason}
              </span>
              {mfgState.data.regime != null && <> · regime {mfgState.data.regime}</>}
              {mfgState.data.cell != null && <> · célula {mfgState.data.cell}</>}
              {mfgState.data.mass_tourneys != null && <> · massa {mfgState.data.mass_tourneys} torneios</>}
              {mfgState.data.regime_actions != null && <> · ações regime {mfgState.data.regime_actions}</>}
            </p>
          )}
        </GlassPanel>

        <GlassPanel className="border-white/10 p-6">
          <div className="mb-4 flex flex-col gap-2">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h3 className="m-0 text-base font-black text-white uppercase">PMev v2 · Calibração Implícita KKT</h3>
              <StatusTag mode={kktState.mode} text={kktState.statusText} />
            </div>
            <p className="text-text-muted m-0 text-xs">
              Teorema da Função Implícita + L-BFGS-B offline sobre lote mínimo validado (`n = 3`, `τ = 0.25`).
            </p>
          </div>

          <button
            type="button"
            onClick={() => void runKktCalibrate()}
            className="bg-accent-indigo-surface mb-4 rounded-lg border border-white/15 px-3.5 py-2 font-mono text-xs font-bold text-white uppercase"
          >
            Calibrar Batch KKT (Offline)
          </button>

          {kktState.data && (
            <div className="grid grid-cols-2 gap-2 font-mono text-xs">
              <div className="rounded-lg border border-white/10 bg-slate-950/60 p-2.5">
                <span className="text-text-muted block text-[10px]">Loss KL (Inicial → Final)</span>
                <span className="text-emerald-200">
                  {kktState.data.initial_loss.toFixed(4)} → {kktState.data.final_loss.toFixed(4)}
                </span>
              </div>
              <div className="rounded-lg border border-white/10 bg-slate-950/60 p-2.5">
                <span className="text-text-muted block text-[10px]">θ* · |∇L|</span>
                <span className="text-white">
                  [{kktState.data.theta_opt.map((v) => v.toFixed(4)).join(', ')}] ·{' '}
                  {kktState.data.grad_norm.toExponential(2)}
                </span>
              </div>
            </div>
          )}
        </GlassPanel>
      </div>

      {/* 4 & 5: E-Graph & Solver Portfolio */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        <GlassPanel className="border-white/10 p-6">
          <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
            <div>
              <h3 className="m-0 text-base font-black text-white uppercase">PMev v3 · E-Graph Equality Saturation</h3>
              <p className="text-text-muted m-0 mt-1 text-xs">
                Extração global de custo sobre operadores simbólicos PMev.
              </p>
            </div>
            <StatusTag mode={egraphState.mode} text={egraphState.statusText} />
          </div>

          <div className="mb-4 flex flex-wrap items-center gap-2">
            <select
              aria-label="Preset E-Graph"
              value={egraphPreset}
              onChange={(e) =>
                setEgraphPreset(e.target.value as 'f4_absorption' | 'redundant_identity' | 'double_negation')
              }
              className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 font-mono text-xs text-white"
            >
              <option value="f4_absorption">f4_absorption (Bellman mix)</option>
              <option value="redundant_identity">redundant_identity (+0 / *1)</option>
              <option value="double_negation">double_negation (-(-(x*1)))</option>
            </select>
            <button
              type="button"
              onClick={() => void runEgraph()}
              className="bg-accent-indigo-surface rounded-lg border border-white/15 px-3.5 py-2 font-mono text-xs font-bold text-white uppercase"
            >
              Saturar AST
            </button>
          </div>

          {egraphState.data && (
            <div className="grid grid-cols-2 gap-2 font-mono text-xs">
              <div className="rounded-lg border border-white/10 bg-slate-950/60 p-2.5">
                <span className="text-text-muted block text-[10px]">Custo AST (Antes → Depois)</span>
                <span className="text-emerald-200">
                  {egraphState.data.original_cost} → {egraphState.data.optimized_cost} (-
                  {egraphState.data.cost_reduction})
                </span>
              </div>
              <div className="rounded-lg border border-white/10 bg-slate-950/60 p-2.5">
                <span className="text-text-muted block text-[10px]">E-Classes / E-Nodes</span>
                <span className="text-white">
                  {egraphState.data.eclasses} / {egraphState.data.enodes} (
                  {egraphState.data.saturated ? 'saturado' : 'limite'})
                </span>
              </div>
            </div>
          )}
        </GlassPanel>

        <GlassPanel className="border-white/10 p-6">
          <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
            <div>
              <h3 className="m-0 text-base font-black text-white uppercase">PMev v3 · Solver Portfolio & HiGHS LP</h3>
              <p className="text-text-muted m-0 mt-1 text-xs">Sonda real de runtime + crosscheck LP exato via HiGHS.</p>
            </div>
            <StatusTag mode={portfolioState.mode} text={portfolioState.statusText} />
          </div>

          <div className="mb-4 flex flex-wrap items-center gap-2">
            <select
              aria-label="Classe de problema do Portfolio"
              value={problemClass}
              onChange={(e) => setProblemClass(e.target.value)}
              className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 font-mono text-xs text-white"
            >
              <option value="zero_sum_equilibrium">zero_sum_equilibrium</option>
              <option value="smt_verification">smt_verification</option>
              <option value="lp_mip_optimization">lp_mip_optimization</option>
              <option value="mfg_macro_tournament">mfg_macro_tournament</option>
              <option value="kkt_offline_calibration">kkt_offline_calibration</option>
              <option value="vector_columnar_analytics">vector_columnar_analytics</option>
            </select>
            <button
              type="button"
              onClick={() => void runPortfolio()}
              className="bg-accent-indigo-surface rounded-lg border border-white/15 px-3.5 py-2 font-mono text-xs font-bold text-white uppercase"
            >
              Sondar Portfolio
            </button>
          </div>

          {portfolioState.data && (
            <div className="space-y-2 font-mono text-xs">
              <div className="rounded-lg border border-white/10 bg-slate-950/60 p-2.5">
                <span className="text-text-muted">Selecionado: </span>
                <strong className="text-emerald-200">{portfolioState.data.selected_solver}</strong>
                {portfolioState.data.highs_crosscheck?.game_value !== undefined && (
                  <span className="text-amber-200">
                    {' '}
                    · HiGHS LP Nash = {Number(portfolioState.data.highs_crosscheck.game_value).toFixed(6)}
                  </span>
                )}
              </div>
              <div className="flex flex-wrap gap-1.5">
                {portfolioState.data.solvers.map((s) => (
                  <span
                    key={s.solver_id}
                    className={`rounded-full border px-2 py-0.5 text-[10px] ${
                      s.available
                        ? 'border-emerald-400/30 bg-emerald-500/15 text-emerald-200'
                        : 'text-text-dim border-white/10 bg-white/5'
                    }`}
                  >
                    {s.solver_id}
                    {s.version ? `@${s.version}` : ' (off)'}
                  </span>
                ))}
              </div>
            </div>
          )}
        </GlassPanel>
      </div>

      {/* 6. DeepStack Continual Resolving */}
      <GlassPanel className="border-white/10 p-6">
        <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
          <div>
            <h3 className="m-0 text-base font-black text-white uppercase">
              DeepStack Continual Resolving (Gadget Bounds)
            </h3>
            <p className="text-text-muted m-0 mt-1 text-xs">
              Re-resolução contínua do subgame no flop com limites de contra-valor. Sem gêmeo TS: offline = indisponível
              declarado.
            </p>
          </div>
          <StatusTag mode={deepstackState.mode} text={deepstackState.statusText} />
        </div>
        <button
          type="button"
          onClick={() => void runDeepStack()}
          className="bg-accent-indigo-surface rounded-lg border border-white/15 px-3.5 py-2 font-mono text-xs font-bold text-white uppercase"
        >
          Resolver DeepStack
        </button>
        {deepstackState.data && (
          <div className="mt-4 space-y-2 font-mono text-xs">
            <div className="rounded-lg border border-white/10 bg-slate-950/60 p-2.5">
              <span className="text-text-muted">Frequências agregadas: </span>
              <strong className="text-emerald-200">
                {Object.entries(deepstackState.data.aggregated_action_frequencies)
                  .map(([a, f]) => `${a} ${(f * 100).toFixed(1)}%`)
                  .join(' · ')}
              </strong>
              <span className="text-text-muted"> · {deepstackState.data.iterations_run} iters</span>
            </div>
            <div className="rounded-lg border border-white/10 bg-slate-950/60 p-2.5">
              <span className="text-text-muted">Gadget bounds: </span>
              <span className="text-white">
                {Object.entries(deepstackState.data.gadget_game_bounds)
                  .map(([k, v]) => `${k}=${v.toFixed(3)}`)
                  .join(' · ')}
              </span>
            </div>
          </div>
        )}
      </GlassPanel>

      {/* 7. Rebel PBS */}
      <GlassPanel className="border-white/10 p-6">
        <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
          <div>
            <h3 className="m-0 text-base font-black text-white uppercase">
              Rebel PBS · Entropia do Public Belief State
            </h3>
            <p className="text-text-muted m-0 mt-1 text-xs">
              Entropias de Shannon dos ranges público no board Ah Kd 2c. Fallback local computa as mesmas entropias pelo
              contrato PBS.
            </p>
          </div>
          <StatusTag mode={rebelState.mode} text={rebelState.statusText} />
        </div>
        <button
          type="button"
          onClick={() => void runRebel()}
          className="bg-accent-indigo-surface rounded-lg border border-white/15 px-3.5 py-2 font-mono text-xs font-bold text-white uppercase"
        >
          Avaliar PBS
        </button>
        {rebelState.data && (
          <div className="mt-4 space-y-2 font-mono text-xs">
            <div className="grid grid-cols-2 gap-2">
              <div className="rounded-lg border border-white/10 bg-slate-950/60 p-2.5">
                <span className="text-text-muted block text-[10px]">Entropia Hero (bits)</span>
                <span className="text-emerald-200">{rebelState.data.hero_range_entropy.toFixed(4)}</span>
              </div>
              <div className="rounded-lg border border-white/10 bg-slate-950/60 p-2.5">
                <span className="text-text-muted block text-[10px]">Entropia Villain (bits)</span>
                <span className="text-amber-200">{rebelState.data.villain_range_entropy.toFixed(4)}</span>
              </div>
            </div>
            {rebelState.data.entropy_delta_alert && (
              <div className="rounded-lg border border-rose-500/30 bg-rose-950/30 p-2.5 text-rose-200">
                {rebelState.data.entropy_delta_alert}
              </div>
            )}
          </div>
        )}
      </GlassPanel>

      {/* 8. Claudico Translate */}
      <GlassPanel className="border-white/10 p-6">
        <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
          <div>
            <h3 className="m-0 text-base font-black text-white uppercase">
              Claudico · Tradução Harmônica de Aposta Off-Tree
            </h3>
            <p className="text-text-muted m-0 mt-1 text-xs">
              Aposta real de 50 BB fora da árvore distribuída nos nós vizinhos (25/75) pela relação harmônica
              pseudo-harmônica do Claudico.
            </p>
          </div>
          <StatusTag mode={claudicoState.mode} text={claudicoState.statusText} />
        </div>
        <button
          type="button"
          onClick={() => void runClaudico()}
          className="bg-accent-indigo-surface rounded-lg border border-white/15 px-3.5 py-2 font-mono text-xs font-bold text-white uppercase"
        >
          Traduzir Aposta
        </button>
        {claudicoState.data && (
          <div className="mt-4 flex flex-wrap gap-1.5 font-mono text-xs">
            {Object.entries(claudicoState.data.mapped_distribution)
              .sort(([a], [b]) => Number(a) - Number(b))
              .map(([bet, w]) => (
                <span
                  key={bet}
                  className="rounded-full border border-emerald-400/30 bg-emerald-500/15 px-2 py-0.5 text-[10px] text-emerald-200"
                >
                  {bet}bb → {(w * 100).toFixed(1)}%
                </span>
              ))}
          </div>
        )}
      </GlassPanel>
    </div>
  );
}
