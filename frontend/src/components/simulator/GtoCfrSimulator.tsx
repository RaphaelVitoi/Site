'use client';

/**
 * IDENTITY: Simulador GTO/CFR SOTA Quantum
 * PATH: src/components/simulator/GtoCfrSimulator.tsx
 * ROLE: Motor de visualização compacta de Decisões, Bayes e CFR.
 * PRINCIPLE: Fricção Zero & Simetria (Sem scrollbars, máxima fluidez).
 */

import { calculateBayesianUpdate, classifyVillainRandomForest, generateGeometricPath } from '../../lib/ai-models';
import { use, useEffect, useMemo, useRef, useState } from 'react';
import {
  Pie,
  PieChart,
  PolarAngleAxis,
  PolarGrid,
  PolarRadiusAxis,
  Radar,
  RadarChart,
  ResponsiveContainer,
  Tooltip,
} from 'recharts';
import { SectionHeader } from '../ui/layout/SectionHeader';
import { useSotaSync } from './hooks/useSotaSync';
import { SotaSpotContext } from './SotaContext';
import { useLoopVisibility } from './hooks/useLoopVisibility';
import { estrategiaPorRegretMatching } from '../../lib/cfrSingleDecision';
import { CfrCanvas, type CfrCanvasRef } from './ui/CfrCanvas';

export function GtoCfrSimulator() {
  const { physics, isHydrated } = useSotaSync();
  const spot = use(SotaSpotContext);
  const cfrCanvasRef = useRef<CfrCanvasRef>(null);
  const workerRef = useRef<Worker | null>(null);

  const villainStats = useMemo(() => ({ vpip: 25, pfr: 20, agg: 3 }), []);
  const [actionProb, setActionProb] = useState({ val: 0.7, blf: 0.3 });
  const [priorBelief, setPriorBelief] = useState(0.3);
  const [painelCfrRef, lacoAtivo] = useLoopVisibility();

  // Estratégia só existe com spot ativo. Até 2026-09-17 o estado inicial FOLD 100% ficava na tela como resultado,
  // porque o worker descartava o pedido (SIM-01).
  const actionMetrics = spot?.actionMetrics;
  const cfrStrategy = useMemo(() => {
    const fold = actionMetrics?.fold?.perspectiva;
    const call = actionMetrics?.call?.perspectiva;
    const raise = actionMetrics?.raise?.perspectiva;
    if (fold === undefined || call === undefined || raise === undefined) return null;
    return estrategiaPorRegretMatching({ FOLD: fold, CALL: call, RAISE: raise });
  }, [actionMetrics]);

  // SOTA: Debouncing de inputs de range para evitar colapso de UI em threads intensivas
  const [debouncedPrior, setDebouncedPrior] = useState(0.3);
  const [debouncedBlf, setDebouncedBlf] = useState(0.3);

  useEffect(() => {
    const handler = setTimeout(() => {
      setDebouncedPrior(priorBelief);
      setDebouncedBlf(actionProb.blf);
    }, 150);
    return () => clearTimeout(handler);
  }, [priorBelief, actionProb.blf]);

  const COLORS = ['var(--accent-indigo)', 'var(--accent-emerald)', 'var(--accent-amber)', 'var(--accent-danger)'];

  // Cálculos otimizados para Economia de Shannon (Antevisão Matemática)
  const geometricPath = useMemo(
    () => generateGeometricPath(physics.pot, physics.heroStack, 3),
    [physics.pot, physics.heroStack],
  );
  const posteriorBelief = useMemo(
    () => calculateBayesianUpdate(debouncedPrior, actionProb.val, debouncedBlf),
    [debouncedPrior, actionProb.val, debouncedBlf],
  );

  const archetype = useMemo(
    () => classifyVillainRandomForest(villainStats.vpip, villainStats.pfr, villainStats.agg, 'polarized'),
    [villainStats],
  );

  // Parâmetros do laço num ref: mudar pote ou spot não encerra e recria o worker (SIM-06).
  const paramsRef = useRef({ pot: physics.pot, stack: physics.heroStack, equity: 50 });
  paramsRef.current = {
    pot: physics.pot,
    stack: physics.heroStack,
    equity: actionMetrics?.call?.perspectiva ?? 50,
  };

  // SOTA: Injeção Vetorial Zero-Copy (WebGPU) acoplada à Perspectiva
  useEffect(() => {
    if (!isHydrated) return;
    const worker = new Worker(new URL('./workers/cfr.worker.ts', import.meta.url), { type: 'module' });
    workerRef.current = worker;

    // Trava de ocupado: um pedido por vez. Sem ela, o setTimeout de 33 ms enfileirava pedidos mais rápido do que
    // o worker respondia, e o laço seguia com a aba oculta ou o painel fora da tela (SIM-06).
    let ocupado = false;
    let temporizador: ReturnType<typeof setTimeout> | undefined;
    worker.onmessage = (e: MessageEvent) => {
      ocupado = false;
      if (e.data.matrix) cfrCanvasRef.current?.updateMatrix(e.data.matrix);
    };
    worker.onerror = () => {
      ocupado = false;
    };

    const loop = () => {
      if (!ocupado && lacoAtivo.current) {
        ocupado = true;
        worker.postMessage({ id: 'gto_cfr_tick', nodes: 13, kappa: 0.85, ...paramsRef.current });
      }
      temporizador = setTimeout(loop, 33);
    };
    loop();

    return () => {
      clearTimeout(temporizador);
      worker.terminate();
      workerRef.current = null;
    };
  }, [isHydrated, lacoAtivo]);

  if (!isHydrated)
    return (
      <div className="flex min-h-125 w-full animate-pulse flex-col items-center justify-center rounded-4xl border border-white/5 bg-black/20 p-24 shadow-[inset_0_0_50px_rgba(0,0,0,0.5)]">
        <i className="fa-solid fa-atom text-accent-indigo mb-4 animate-spin text-3xl opacity-50" />
        <div className="text-text-muted font-mono text-[0.65rem] font-black tracking-widest uppercase">
          Hidratando simetria do solver...
        </div>
      </div>
    );

  return (
    <div className="animate-sota-in space-y-6">
      <SectionHeader
        step="IA"
        label="Inteligência Artificial"
        title="Decisão do solver"
        description="Convergência CFR e Teoria da Perspectiva."
      />

      <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
        {/* A* PATHFINDING (Symmetrical & Compact) */}
        <div className="glass-panel border-accent-indigo/20 group relative flex flex-col gap-6 overflow-hidden rounded-3xl border p-8 shadow-2xl">
          <div className="bg-accent-indigo/10 pointer-events-none absolute -top-16 -right-16 h-32 w-32 rounded-full blur-[50px]" />
          <div className="relative z-10 flex items-start justify-between">
            <h2 className="text-text-bright flex items-center gap-3 text-[0.65rem] font-black tracking-[0.2em] uppercase">
              <div className="bg-accent-indigo h-1.5 w-1.5 rounded-full shadow-[0_0_8px_var(--accent-indigo)]" />
              <span>Radar de A* (Quantum)</span>
            </h2>
            <span className="text-accent-indigo/50 bg-accent-indigo/5 rounded px-2 py-1 text-[0.6rem] font-black tracking-widest uppercase">
              Optimal Sizing
            </span>
          </div>

          <div className="relative z-10 mt-2 h-64 w-full">
            <ResponsiveContainer width="100%" height="100%" minWidth={0} minHeight={0}>
              <RadarChart data={geometricPath} cx="50%" cy="50%" outerRadius="70%">
                <defs>
                  <linearGradient id="colorAStar" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="var(--accent-indigo)" stopOpacity={0.6} />
                    <stop offset="95%" stopColor="var(--accent-indigo)" stopOpacity={0.05} />
                  </linearGradient>
                  <filter id="glowAStar" x="-20%" y="-20%" width="140%" height="140%">
                    <feGaussianBlur stdDeviation="4" result="blur" />
                    <feComposite in="SourceGraphic" in2="blur" operator="over" />
                  </filter>
                </defs>
                <PolarGrid stroke="rgba(255,255,255,0.08)" strokeDasharray="3 3" />
                <PolarAngleAxis
                  dataKey="street"
                  tick={{
                    fill: '#818cf8',
                    fontSize: 10,
                    fontWeight: 900,
                    fontFamily: 'var(--font-mono)',
                    letterSpacing: '0.1em',
                  }}
                />
                <PolarRadiusAxis angle={90} domain={[0, 'dataMax + 10']} tick={false} axisLine={false} />
                <Radar
                  name="Bet Size"
                  dataKey="betSize"
                  stroke="var(--accent-indigo)"
                  fill="url(#colorAStar)"
                  fillOpacity={1}
                  strokeWidth={3}
                  filter="url(#glowAStar)"
                  isAnimationActive={false}
                />
                <Tooltip
                  isAnimationActive={false}
                  allowEscapeViewBox={{ x: true, y: true }}
                  wrapperStyle={{ zIndex: 1000 }}
                  contentStyle={{
                    backgroundColor: 'rgba(15,23,42,0.95)',
                    border: '1px solid rgba(99,102,241,0.3)',
                    borderRadius: '12px',
                    fontSize: '11px',
                    fontWeight: 'bold',
                    fontFamily: 'var(--font-mono)',
                    boxShadow: '0 10px 25px -5px rgba(0,0,0,0.5)',
                  }}
                  itemStyle={{ color: 'var(--accent-indigo-light)' }}
                />
              </RadarChart>
            </ResponsiveContainer>
          </div>

          <div className="relative z-10 grid grid-cols-3 gap-3">
            {geometricPath.map((node: { street: string; betSize: number }) => (
              <div
                key={`path-${node.street}`}
                className="group-hover:border-accent-indigo/20 rounded-xl border border-white/5 bg-black/40 p-3 text-center shadow-inner transition-colors duration-500"
              >
                <div className="text-text-darker mb-1 text-[0.6rem] font-black tracking-[0.2em] uppercase">
                  {node.street}
                </div>
                <div className="text-accent-indigo-light font-mono text-sm font-black">
                  {node.betSize.toFixed(1)}
                  <span className="text-accent-indigo/50 ml-1 text-[0.6rem]">bb</span>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* BAYESIAN FILTER (Visual Symmetry) */}
        <div className="glass-panel border-accent-emerald/20 group relative flex flex-col gap-6 overflow-hidden rounded-3xl border p-8 shadow-2xl">
          <div className="bg-accent-emerald/10 pointer-events-none absolute -bottom-16 -left-16 h-32 w-32 rounded-full blur-[50px]" />
          <div className="relative z-10 flex items-start justify-between">
            <h2 className="text-text-bright flex items-center gap-3 text-[0.65rem] font-black tracking-[0.2em] uppercase">
              <div className="bg-accent-emerald h-1.5 w-1.5 rounded-full shadow-[0_0_8px_var(--accent-emerald)]" />
              <span>Bayes Update</span>
            </h2>
            <span className="text-accent-emerald/50 bg-accent-emerald/5 rounded px-2 py-1 text-[0.6rem] font-black tracking-widest uppercase">
              {archetype}
            </span>
          </div>
          <p className="text-text-dim relative z-10 -mt-3 font-mono text-[0.6rem] leading-relaxed">
            Perfil ilustrativo (VPIP {villainStats.vpip} · PFR {villainStats.pfr} · AF {villainStats.agg}); não é dado
            medido de um vilão real.
          </p>

          <div className="group-hover:border-accent-emerald/20 relative z-10 flex flex-1 flex-col items-center justify-center rounded-2xl border border-white/5 bg-black/40 py-8 shadow-inner transition-colors duration-500">
            <span className="text-text-darker mb-2 text-[0.6rem] font-black tracking-[0.3em] uppercase">
              Posterior P(Valor)
            </span>
            <div className="font-mono text-5xl font-black tracking-tighter text-white drop-shadow-[0_0_15px_rgba(16,185,129,0.3)]">
              {(posteriorBelief * 100).toFixed(1)}%
            </div>
          </div>

          <div className="relative z-10 mt-auto grid grid-cols-2 gap-6">
            <div className="space-y-1">
              <div className="text-text-muted flex justify-between text-[0.6rem] font-black tracking-widest uppercase">
                <span>Prior Belief</span>
                <span className="text-accent-emerald-light font-mono">{(priorBelief * 100).toFixed(0)}%</span>
              </div>
              <input
                title="Prior Belief"
                aria-label="Prior Belief"
                type="range"
                min="0"
                max="1"
                step="0.05"
                value={priorBelief}
                onChange={(e) => setPriorBelief(Number.parseFloat(e.target.value))}
                className="accent-accent-emerald h-1.5 w-full cursor-pointer appearance-none rounded-full bg-white/10"
              />
            </div>
            <div className="space-y-1">
              <div className="text-text-muted flex justify-between text-[0.6rem] font-black tracking-widest uppercase">
                <span>P(Bluff)</span>
                <span className="text-accent-amber font-mono">{(actionProb.blf * 100).toFixed(0)}%</span>
              </div>
              <input
                title="Probabilidade de Blefe"
                aria-label="Probabilidade de Blefe"
                type="range"
                min="0"
                max="1"
                step="0.05"
                value={actionProb.blf}
                onChange={(e) =>
                  setActionProb({
                    ...actionProb,
                    blf: Number.parseFloat(e.target.value),
                  })
                }
                className="accent-accent-amber h-1.5 w-full cursor-pointer appearance-none rounded-full bg-white/10"
              />
            </div>
          </div>
        </div>

        {/* CFR STRATEGY (Full Width but Shallow) */}
        <div
          ref={painelCfrRef}
          className="glass-panel border-accent-amber/20 group relative overflow-hidden rounded-3xl border p-8 shadow-2xl md:col-span-2"
        >
          <div className="bg-accent-amber/5 pointer-events-none absolute top-1/2 left-1/2 h-64 w-64 -translate-x-1/2 -translate-y-1/2 rounded-full blur-[80px]" />

          {/* SOTA: WebGPU Background Injection */}
          <CfrCanvas ref={cfrCanvasRef} nodes={13} />

          <div className="relative z-10 mb-8 flex items-center justify-between">
            <h2 className="text-text-bright flex items-center gap-3 text-[0.65rem] font-black tracking-[0.2em] uppercase">
              <div className="bg-accent-amber h-1.5 w-1.5 rounded-full shadow-[0_0_8px_var(--accent-amber)]" />
              <span>CFR Convergence</span>
            </h2>
            <div className="text-accent-amber bg-accent-amber/5 border-accent-amber/20 rounded border px-3 py-1 font-mono text-[0.6rem] font-black tracking-widest uppercase">
              {cfrStrategy === null ? 'Sem spot ativo' : 'Regret matching · EV do spot'}
            </div>
          </div>

          {cfrStrategy === null ? (
            <output className="text-text-muted relative z-10 m-0 block text-[0.7rem] leading-relaxed">
              Nenhum spot ativo: a estratégia só é calculada sobre as EVs de um spot do Simulador Mestre.
            </output>
          ) : (
            <div className="relative z-10 flex flex-col items-center gap-12 md:flex-row">
              <div className="relative h-40 min-h-40 w-40 min-w-40 shrink-0">
                <ResponsiveContainer width="100%" height="100%" minWidth={0} minHeight={0}>
                  <PieChart>
                    <defs>
                      <filter id="glowPie" x="-20%" y="-20%" width="140%" height="140%">
                        <feGaussianBlur stdDeviation="3" result="blur" />
                        <feComposite in="SourceGraphic" in2="blur" operator="over" />
                      </filter>
                    </defs>
                    <Pie
                      data={cfrStrategy.map((item, index) => ({
                        ...item,
                        fill: COLORS[index % COLORS.length],
                      }))}
                      innerRadius={45}
                      outerRadius={60}
                      paddingAngle={5}
                      dataKey="strategy"
                      stroke="none"
                      filter="url(#glowPie)"
                      isAnimationActive={false}
                    />
                  </PieChart>
                </ResponsiveContainer>
                <div className="pointer-events-none absolute inset-0 flex flex-col items-center justify-center">
                  <span className="text-text-darker font-mono text-[0.5rem] font-black tracking-[0.3em] uppercase">
                    Nash
                  </span>
                  <span className="font-mono text-[0.7rem] font-black tracking-widest text-white uppercase">Eq</span>
                </div>
              </div>

              <div className="grid w-full flex-1 grid-cols-1 gap-6 sm:grid-cols-3">
                {cfrStrategy.map((item, index) => {
                  const barProps = {
                    style: {
                      transform: `translateX(-${100 - item.strategy}%)`,
                      backgroundColor: COLORS[index % COLORS.length],
                    },
                  };
                  return (
                    <div
                      key={`strat-${item.action}`}
                      className="rounded-2xl border border-white/5 bg-black/40 p-5 shadow-inner transition-colors group-hover:border-white/10"
                    >
                      <div className="mb-3 flex items-center justify-between">
                        <span className="text-text-muted font-mono text-[0.65rem] font-black tracking-widest uppercase">
                          {item.action}
                        </span>
                        <span className="font-mono text-[0.8rem] font-black text-white">
                          {item.strategy.toFixed(1)}%
                        </span>
                      </div>
                      <div className="relative h-2 w-full overflow-hidden rounded-full border border-white/5 bg-white/5">
                        <div
                          className="absolute inset-0 h-full w-full origin-left shadow-[0_0_10px_rgba(255,255,255,0.5)] transition-transform duration-1000 ease-out"
                          {...barProps}
                        ></div>
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
