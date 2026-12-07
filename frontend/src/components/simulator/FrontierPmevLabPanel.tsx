'use client';

import { useCallback, useEffect, useState } from 'react';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { executeMatrixFreeEquilibrium, type EquilibriumAlgorithm } from '@/lib/matrixFreeEquilibrium';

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

function StatusTag({
  mode,
  text,
}: Readonly<{ mode: EngineCallState<unknown>['mode']; text: string }>) {
  const toneClass = STATUS_TAG_TONE_CLASSES[mode];
  const icon = mode === 'backend' ? 'fa-bolt' : 'fa-calculator';

  return (
    <span className={`inline-flex items-center gap-1.5 rounded-full border px-2.5 py-1 font-mono text-[10px] ${toneClass}`}>
      <i className={`fa-solid ${icon} text-[9px]`} aria-hidden="true" />
      <span>{text}</span>
    </span>
  );
}

export function FrontierPmevLabPanel() {
  // 1. Matrix-Free OGDA/PDHG
  const [algo, setAlgo] = useState<EquilibriumAlgorithm>('pdhg');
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
    const local = executeMatrixFreeEquilibrium({
      payoffs: DEFAULT_PAYOFF_MATRIX,
      rows: 2,
      cols: 2,
      algorithm: algo,
      maxIters: 2000,
      tol: 1e-6,
    });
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
      statusText: `Local (${local.runtimeUsed}) · HTTP ${res.status}`,
    });
  }, [algo]);

  const runMfg1d = useCallback(async () => {
    const res = await postCanonicalSolver<Mfg1DApiPayload>('mfg-1d', {
      grid_size: 32,
      time_steps: 20,
      sigma: mfgSigma,
      blind_drift: mfgBlindDrift,
      concavity_beta: mfgBeta,
      max_mfg_iters: 40,
    });
    if (res.ok) {
      setMfgState({ data: res.data, mode: 'backend', statusText: 'Backend Python SOTA' });
    } else {
      setMfgState({ data: null, mode: 'unavailable', statusText: res.message });
    }
  }, [mfgSigma, mfgBlindDrift, mfgBeta]);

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
                <span className="text-text-muted block text-[10px]">Bust Terminal ({mfgState.data.iterations_run} it)</span>
                <span className="text-white">{(mfgState.data.bust_mass_terminal * 100).toFixed(2)}%</span>
              </div>
            </div>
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
              <p className="text-text-muted m-0 mt-1 text-xs">Extração global de custo sobre operadores simbólicos PMev.</p>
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
    </div>
  );
}
