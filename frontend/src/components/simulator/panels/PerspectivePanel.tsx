/** @format */

'use client';

/**
 * IDENTITY: Dashboard de Perspectiva Matemática SOTA v7.0 GOLD (VITOI - GOLD)
 * PATH: src/components/simulator/panels/PerspectivePanel.tsx
 * ROLE: Visualização da Física Quântica do Poker: Piso Dinâmico, RIO Exponencial e Valuation.
 */

import { usePerspectiveCalculations } from '@/components/simulator/hooks/usePerspectiveCalculations';
import { PerspectiveChart } from '@/components/simulator/ui/PerspectiveChart';
import { SotaTooltip } from '@/components/simulator/ui/SotaTooltip';
import { GravitationalScannerPanel } from '@/components/simulator/ui/GravitationalScannerPanel';
import { useEffect, useMemo, useRef, useState } from 'react';
import { WasmTelemetryWidget } from './WasmTelemetryWidget';
import { useSotaSync } from '@/components/simulator/hooks/useSotaSync';
import { ProspectRiskCorridorWidget } from '@/components/simulator/ui/ProspectRiskCorridorWidget';
import type { CanonicalAnchor } from '@/lib/prospectCorridor';
import type { PerspectiveWorkerRequest, SimulatorWorkerResponse } from '../workers/insolvencyProtocol';
import { KAPPA_HM2, resumoKappaHm2 } from '@/lib/kappaCalibration';

const DEFAULT_STACKS = [9.4, 52.4, 22.2, 7, 44.3, 24.3, 40, 13.4, 55];
const DEFAULT_PRIZES = [237.34, 170.96, 135.17, 109.99, 90.28, 73.95, 59.92, 47.56, 36.47];

const LABELS = {
  advantagePrefix: 'Vantagem: ',
  opponents: 'Oponentes',
  nearPayjump: 'Perto de Payjump',
  blindsRising: 'Blinds Subindo',
  kappaCredibility: 'Credibilidade κ',
  sunkCostPot: 'Sunk Cost · Pot',
  estimatedEquity: 'Equity Estimada',
  psiEntropyFactor: 'Fator Ψ (Entropia)',
  realizationFactor: 'Fator de Realização Posicional (R)',
  layer1Title: 'LAYER 1 · ICMev',
  layer1Desc: 'Perspectiva base e ingênua (Física Newtoniana).',
  baseEquity: 'Base Equity',
  layer2Title: 'LAYER 2 · ESPERANÇA MATEMÁTICA',
  valuationFactor: 'Valuation Factor',
  rioLiability: 'Dívida RIO',
  asymmetry: 'Assimetria',
  layer3Title: 'LAYER 3 · EXPECTATIVA PREDITIVA',
  floorEvFold: 'Piso (EV_fold)',
  fgsHealth: 'FGS Health',
  organicStatus: 'Status Orgânico',
  layer4Title: 'LAYER 4 · PERSPECTIVA (PM)',
  amortizedEdge: 'Edge Amortizada',
  riskAdvantage: 'Risk Advantage',
  insolvencyCi: 'Insolvência Cᵢ',
  rpCeiling: 'Teto do RP',
  marginalZone: 'Zona Marginal',
  unstableEquilibrium: 'Equilíbrio Instável',
  marginalDesc: 'Decisão altamente sensível à imprecisão de range e entropia informacional.',
  sotaProtocol: 'Protocolo',
  guideline: 'Diretriz',
  extremeRiskAversion: 'Extrema Aversão ao Risco Identificada',
  extremeRiskDesc:
    'A pressão de payjump induz o overfold estrutural. A inversão de EVs da teoria pura exige um desvio (exploit) estritamente proporcional à credibilidade informacional (Axioma Lipe Piv).',
} as const;

interface PerspectivePanelProps {
  initialStacks?: number[];
  initialPrizes?: number[];
  scenarioId?: string;
  anteSize?: number;
  heroInvestedBb?: number;
  currentPotBb?: number;
  initialActivePlayers?: number;
  initialPkoValue?: number;
  initialIsNearPayjump?: boolean;
  initialBlindsRising?: boolean;
  hudOnly?: boolean; // SOTA v7.0 GOLD
}

function getStatusThemeClass(status: string | undefined): string {
  switch (status) {
    case 'tilt':
      return 'text-accent-rose border-rose-500/20 bg-rose-500/10 shadow-rose-500/5';
    case 'protecting':
      return 'text-accent-emerald border-emerald-500/20 bg-emerald-500/10 shadow-emerald-500/5';
    case 'bubble':
      return 'text-accent-indigo border-indigo-500/20 bg-indigo-500/10 shadow-indigo-500/5';
    default:
      return 'text-text-muted border-white/5 bg-black/40';
  }
}

function getStatusIndicatorClass(status: string | undefined): string {
  switch (status) {
    case 'tilt':
      return 'bg-accent-rose shadow-[0_0_8px_var(--accent-rose)] animate-pulse';
    case 'protecting':
      return 'bg-accent-emerald shadow-[0_0_8px_var(--accent-emerald)] animate-pulse';
    case 'bubble':
      return 'bg-accent-indigo shadow-[0_0_8px_var(--accent-indigo)] animate-pulse';
    default:
      return 'bg-slate-500';
  }
}

function getStatusLabel(status: string | undefined): string {
  switch (status) {
    case 'tilt':
      return 'TILT / RISK SEEKING';
    case 'protecting':
      return 'PROTECTING WIN';
    case 'bubble':
      return 'BUBBLE SURVIVAL';
    default:
      return 'BASELINE EV';
  }
}

export default function PerspectivePanel({
  initialStacks,
  initialPrizes,
  scenarioId,
  anteSize = 12.5,
  heroInvestedBb = 1,
  currentPotBb = 2.5,
  initialActivePlayers = 2,
  initialPkoValue = 0,
  initialIsNearPayjump = false,
  initialBlindsRising = false,
  hudOnly = false,
}: Readonly<PerspectivePanelProps>) {
  const { physics } = useSotaSync();
  const referenceStatus = physics.referenceStatus;

  const stacks = useMemo(
    () => (initialStacks && initialStacks.length > 0 ? initialStacks : DEFAULT_STACKS),
    [initialStacks],
  );
  const prizes = useMemo(
    () => (initialPrizes && initialPrizes.length > 0 ? initialPrizes : DEFAULT_PRIZES),
    [initialPrizes],
  );

  // --- ESTADO DO SIMULADOR ---
  const [winProb, setWinProb] = useState(0.55);
  const [realization, setRealization] = useState(1);
  const edgeBase = 1.2;
  const [bountyValue, setBountyValue] = useState(initialPkoValue);
  const [numPlayers, setNumPlayers] = useState(initialActivePlayers);
  const [isNearPayjump, setIsNearPayjump] = useState(initialIsNearPayjump);
  const [blindsRising, setBlindsRising] = useState(initialBlindsRising);
  const [kappa, setKappa] = useState(0.5);
  const [usandoKappaHm2, setUsandoKappaHm2] = useState(false);
  const [humanNoiseFactor, setHumanNoiseFactor] = useState(0);
  const [activeAnchorId, setActiveAnchorId] = useState<string>('custom');

  const handleSelectAnchor = (anchor: CanonicalAnchor) => {
    setActiveAnchorId(anchor.id);
    setHumanNoiseFactor(Math.max(0, Math.min(1, anchor.defaults.psiFactor - 0.5)));
    setRealization(anchor.defaults.realizationFactor);
    setNumPlayers(anchor.defaults.numPlayers);
    setIsNearPayjump(anchor.defaults.isNearPayjump);
    setBlindsRising(anchor.defaults.blindsRising);
  };

  // ... (rest of states unchanged)
  const [wasmLogs, setWasmLogs] = useState<string[]>([
    '> [MODELO] Inicializando cálculo exploratório de cenário.',
    '> [WORKER] Aguardando cálculo em segundo plano...',
  ]);
  const workerRef = useRef<Worker | null>(null);
  const requestIdRef = useRef(0);

  useEffect(() => {
    // SOTA: Delegação O(1) para a Thread do WebWorker, blindando a Main Thread do React
    workerRef.current ??= new Worker(new URL('@/components/simulator/workers/insolvency.worker.ts', import.meta.url), {
      type: 'module',
    });

    workerRef.current.onmessage = (e: MessageEvent<SimulatorWorkerResponse | undefined>) => {
      if (e.data?.id !== requestIdRef.current) return;
      if (e.data.type === 'WASM_RESULT') {
        setWasmLogs((prev) => [...prev, '> [MODELO] Cenário calculado pelo modelo TypeScript existente.'].slice(-50));
      } else if (e.data.type === 'ERROR') {
        const detail = e.data.error;
        setWasmLogs((prev) => [...prev, `> [ERRO] ${detail}`].slice(-50));
      }
    };

    return () => {
      workerRef.current?.terminate();
      workerRef.current = null;
    };
  }, []);

  useEffect(() => {
    setNumPlayers(initialActivePlayers);
    setBountyValue(initialPkoValue);
    setIsNearPayjump(initialIsNearPayjump);
    setBlindsRising(initialBlindsRising);
  }, [scenarioId, initialActivePlayers, initialPkoValue, initialIsNearPayjump, initialBlindsRising]);

  const safeHeroInvestedBb =
    Number.isNaN(Number(heroInvestedBb)) || heroInvestedBb == null ? 1 : Number(heroInvestedBb);
  const safeAnteSize = Number.isNaN(Number(anteSize)) || anteSize == null ? 12.5 : Number(anteSize);
  const potSize = Number.isNaN(Number(currentPotBb)) || currentPotBb == null ? 2.5 : Number(currentPotBb);
  const foldEvBb = useMemo(
    () => -(Math.abs(safeHeroInvestedBb) + safeAnteSize / 100),
    [safeHeroInvestedBb, safeAnteSize],
  );
  const heroCost = Math.abs(foldEvBb);

  // Engatilha o re-cálculo e telemetria sempre que os parâmetros quânticos mudarem
  useEffect(() => {
    setWasmLogs((prev) =>
      [...prev, `> [MODELO] Calculando cenário com ${stacks.length} stacks, Ψ=${humanNoiseFactor.toFixed(2)}.`].slice(
        -50,
      ),
    );

    const heroRp = prizes.length > 0 ? 15 : 0; // Simplificação para o log, o worker usa real
    const villainRp = prizes.length > 0 ? 15 : 0;

    workerRef.current?.postMessage({
      type: 'CALCULATE_PERSPECTIVE',
      id: ++requestIdRef.current,
      payload: {
        stacks,
        prizes,
        kappa,
        numPlayers,
        bountyValue,
        potSize,
        heroCost,
        winProb,
        realization,
        edgeBase,
        isNearPayjump,
        blindsRising,
        humanNoiseFactor,
        heroRp,
        villainRp,
        stackEff: stacks[0] || 40,
        referenceStatus,
      },
    } satisfies PerspectiveWorkerRequest);
  }, [
    stacks,
    prizes,
    kappa,
    numPlayers,
    bountyValue,
    potSize,
    heroCost,
    winProb,
    realization,
    edgeBase,
    isNearPayjump,
    blindsRising,
    humanNoiseFactor,
    referenceStatus,
  ]);

  // SOTA v4.2: Orquestração de Cálculo Modularizada
  const { result, chartData } = usePerspectiveCalculations({
    stacks,
    prizes,
    potSize,
    heroCost,
    winProb,
    realization,
    edgeBase,
    bountyValue,
    kappa,
    numPlayers,
    isNearPayjump,
    blindsRising,
    humanNoiseFactor,
    referenceStatus,
  });

  // Display mappings extracted to reduce cognitive complexity and avoid nested ternaries in JSX
  const statusDisplay = useMemo(() => {
    const isActionBetter = result.isActionBetterThanFold;
    return {
      riskAdvantageSign: result.riskAdvantage > 0 ? '+' : '',
      perspectivaSign: result.perspectivaPct > 0 ? '+' : '',
      organicStatus: isActionBetter ? 'Soberano' : 'Insolvente',
      protocoloLabel: isActionBetter ? 'Agressão Dominante' : 'Omissão Estratégica',
      diretrizLabel: isActionBetter
        ? 'A utilidade da colisão neutraliza a erosão do tempo.'
        : 'A omissão preserva o capital sistêmico da órbita.',
      perspectivaColorClass: isActionBetter
        ? 'text-accent-emerald group-hover/pm:drop-shadow-[0_0_30px_rgba(16,185,129,0.4)]'
        : 'text-accent-danger group-hover/pm:drop-shadow-[0_0_30px_rgba(244,63,94,0.4)]',
      payjumpStatusLabel: isNearPayjump ? 'LADDERING ATIVO' : 'EQUILÍBRIO ESTÁVEL',
      payjumpDotClass: isNearPayjump
        ? 'bg-accent-emerald animate-pulse shadow-[0_0_8px_var(--accent-emerald)]'
        : 'bg-text-darker',
      opponentsMode: numPlayers > 2 ? ' MW' : ' HU',
    };
  }, [result.isActionBetterThanFold, result.riskAdvantage, result.perspectivaPct, isNearPayjump, numPlayers]);

  const breakevenPoint = chartData.find((p) => p['PM Quantum'] >= 0);
  let synthesisPlain = 'Em linguagem simples: a Perspectiva está no piso do fold — ação e omissão se equivalem.';
  if (result.perspectivaPct > 0) {
    synthesisPlain =
      'Em linguagem simples: a Perspectiva supera o piso do fold — a ação tem valor esperado positivo neste spot.';
  } else if (result.perspectivaPct < 0) {
    synthesisPlain =
      'Em linguagem simples: a Perspectiva está abaixo do piso do fold — omitir preserva mais equity do que colidir.';
  }

  if (hudOnly) {
    return (
      <div className="animate-sota-in flex flex-col gap-10">
        {/* GRÁFICO HUD (Visualização Crítica) */}
        <div className="glass-panel border-white/5 p-8! shadow-2xl lg:p-10!">
          <div className="mb-8 flex items-center justify-between">
            <h2 className="m-0 flex items-center gap-4 text-xs font-black tracking-[0.4em] text-white uppercase">
              <div className="bg-accent-indigo h-2 w-2 rounded-full shadow-[0_0_10px_var(--accent-indigo)]" />
              Equidade Dinâmica
            </h2>
            <span className="text-text-darker text-[0.6rem] font-black tracking-[0.3em] uppercase">
              {LABELS.advantagePrefix}
              {statusDisplay.riskAdvantageSign}
              {result.riskAdvantage.toFixed(1)}%
            </span>
          </div>
          <div className="h-64 w-full overflow-hidden rounded-3xl border border-white/5 bg-black/40 p-4 shadow-inner">
            <PerspectiveChart chartData={chartData} />
          </div>
        </div>

        {/* TELEMETRIA SOTA WASM (Motor de Observabilidade) */}
        <WasmTelemetryWidget wasmLogs={wasmLogs} resultCi={result.ci} riskAdvantage={result.riskAdvantage} />
      </div>
    );
  }

  return (
    <div className="glass-panel bg-bg-panel/80 relative flex flex-col gap-8 overflow-hidden rounded-4xl border border-white/10 p-8 shadow-2xl backdrop-blur-3xl transition-all duration-500 lg:p-12">
      <div className="bg-accent-indigo/5 pointer-events-none absolute -top-24 -right-24 h-48 w-48 rounded-full blur-3xl" />

      <div className="flex flex-col items-start justify-between gap-6 border-b border-white/5 pb-6 sm:flex-row sm:items-center">
        <div>
          <h2 className="text-accent-indigo-light m-0 flex items-center gap-3 text-[0.75rem] font-black tracking-[0.3em] uppercase">
            <div className="bg-accent-indigo h-2 w-2 rounded-full shadow-[0_0_10px_var(--accent-indigo)]" />
            Perspectiva Matemática
          </h2>
          <p className="text-text-dim m-0 mt-1.5 max-w-md text-[0.6rem] leading-relaxed font-medium tracking-widest uppercase">
            Física da Decisão: Piso Dinâmico (EV_fold) e Dívida RIO
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-4">
          <div
            className={`flex items-center gap-3 rounded-xl border px-5 py-2.5 text-[0.6rem] font-black tracking-[0.2em] uppercase shadow-2xl transition-all ${isNearPayjump ? 'text-accent-emerald border-emerald-500/20 bg-emerald-500/10 shadow-emerald-500/5' : 'text-text-darker border-white/5 bg-black/40'}`}
          >
            <div className={`h-1.5 w-1.5 rounded-full ${statusDisplay.payjumpDotClass}`} />
            {statusDisplay.payjumpStatusLabel}
          </div>

          <div
            className={`flex items-center gap-3 rounded-xl border px-5 py-2.5 text-[0.6rem] font-black tracking-[0.2em] uppercase shadow-2xl transition-all ${getStatusThemeClass(referenceStatus)}`}
          >
            <div className={`h-1.5 w-1.5 rounded-full ${getStatusIndicatorClass(referenceStatus)}`} />
            {getStatusLabel(referenceStatus)}
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 gap-6 rounded-3xl border border-white/5 bg-black/40 p-6 shadow-inner md:grid-cols-2 lg:p-10">
        {/* SOTA Scanner Gravitacional */}
        <div className="mb-4 md:col-span-2">
          <GravitationalScannerPanel stacks={stacks.slice(0, numPlayers)} heroIdx={0} />
        </div>

        <div className="flex items-center gap-3 md:col-span-2">
          <span className="bg-accent-indigo h-1.5 w-1.5 rounded-full shadow-[0_0_10px_var(--accent-indigo)]" />
          <span className="text-accent-indigo-light text-[0.65rem] font-black tracking-[0.3em] uppercase">
            Ajuste a mesa
          </span>
          <span className="h-px flex-1 bg-white/6" />
        </div>

        <div className="space-y-3 rounded-2xl border border-white/6 bg-slate-950/40 p-5 shadow-inner transition-colors duration-300 hover:border-white/10">
          <div className="flex items-center justify-between px-1">
            <label
              htmlFor="perspective-opponents"
              className="text-text-muted text-[0.6rem] font-black tracking-[0.25em] uppercase"
            >
              {LABELS.opponents}
            </label>
            <span className="rounded-lg border border-white/10 bg-black/60 px-2.5 py-1 font-mono text-[0.65rem] font-black text-white tabular-nums shadow-inner">
              {numPlayers}
              {statusDisplay.opponentsMode}
            </span>
          </div>
          <p className="text-text-dim m-0 px-1 text-[0.68rem] leading-relaxed font-medium">
            Com quantos adversários ativos você está jogando agora.
          </p>
          <input
            id="perspective-opponents"
            type="range"
            min="2"
            max="5"
            step="1"
            value={numPlayers}
            onChange={(e) => setNumPlayers(Number.parseInt(e.target.value))}
            className="sota-range-slider sota-slider-indigo cursor-pointer"
          />
        </div>

        <div className="flex flex-col justify-center gap-3 rounded-2xl border border-white/6 bg-slate-950/40 p-5 shadow-inner transition-colors duration-300 hover:border-white/10">
          <label htmlFor="perspective-payjump" className="group flex cursor-pointer items-start gap-3 active:scale-95">
            <input
              id="perspective-payjump"
              aria-label={LABELS.nearPayjump}
              type="checkbox"
              checked={isNearPayjump}
              onChange={(e) => setIsNearPayjump(e.target.checked)}
              className="accent-accent-indigo mt-0.5 h-4 w-4 shrink-0 cursor-pointer rounded-lg border-white/10 bg-black/60"
            />
            <span className="flex flex-col gap-0.5">
              <span className="text-text-muted text-[0.6rem] font-black tracking-[0.2em] uppercase transition-colors group-hover:text-white">
                {LABELS.nearPayjump}
              </span>
              <span className="text-text-dim text-[0.68rem] leading-relaxed font-medium tracking-normal normal-case">
                Prêmio saltando perto: cair agora custa mais caro.
              </span>
            </span>
          </label>
          <label htmlFor="perspective-blinds" className="group flex cursor-pointer items-start gap-3 active:scale-95">
            <input
              id="perspective-blinds"
              aria-label={LABELS.blindsRising}
              type="checkbox"
              checked={blindsRising}
              onChange={(e) => setBlindsRising(e.target.checked)}
              className="accent-accent-indigo mt-0.5 h-4 w-4 shrink-0 cursor-pointer rounded-lg border-white/10 bg-black/60"
            />
            <span className="flex flex-col gap-0.5">
              <span className="text-text-muted text-[0.6rem] font-black tracking-[0.2em] uppercase transition-colors group-hover:text-white">
                {LABELS.blindsRising}
              </span>
              <span className="text-text-dim text-[0.68rem] leading-relaxed font-medium tracking-normal normal-case">
                Blinds subindo pressionam o tempo de sobrevivência.
              </span>
            </span>
          </label>
        </div>

        <div className="space-y-3 rounded-2xl border border-white/6 bg-slate-950/40 p-5 shadow-inner transition-colors duration-300 hover:border-white/10">
          <div className="flex items-center justify-between px-1">
            <label
              htmlFor="perspective-kappa"
              className="text-text-muted text-[0.6rem] font-black tracking-[0.25em] uppercase"
            >
              {LABELS.kappaCredibility}
            </label>
            <span className="rounded-lg border border-white/10 bg-black/60 px-2.5 py-1 font-mono text-[0.65rem] font-black text-white tabular-nums shadow-inner">
              {Math.round(kappa * 100)}%
            </span>
          </div>
          <p className="text-text-dim m-0 px-1 text-[0.68rem] leading-relaxed font-medium">
            Quanto você confia nas informações e na leitura da mesa.
          </p>
          <input
            id="perspective-kappa"
            type="range"
            min="0"
            max="1"
            step="0.05"
            value={kappa}
            onChange={(e) => {
              setKappa(Number.parseFloat(e.target.value));
              setUsandoKappaHm2(false);
            }}
            className="sota-range-slider sota-slider-indigo cursor-pointer"
          />
          <div className="flex items-center gap-3 px-1">
            <button
              type="button"
              disabled={!KAPPA_HM2}
              onClick={() => {
                if (!KAPPA_HM2) return;
                setKappa(KAPPA_HM2.kappa);
                setUsandoKappaHm2(true);
              }}
              className="rounded-lg border border-white/10 bg-white/5 px-3 py-1.5 font-mono text-[10px] font-bold text-white uppercase transition-colors hover:bg-white/10 disabled:opacity-40"
            >
              Calibrar κ via hm2
            </button>
            {usandoKappaHm2 && <span className="text-text-dim text-[10px]">{resumoKappaHm2()}</span>}
          </div>
        </div>

        <div className="flex flex-col justify-center gap-1 rounded-2xl border border-white/6 bg-slate-950/40 p-5 shadow-inner transition-colors duration-300 hover:border-white/10">
          <span className="text-text-muted px-1 text-[0.6rem] font-black tracking-[0.25em] uppercase">
            {LABELS.sunkCostPot}
          </span>
          <div className="text-accent-amber px-1 font-mono text-xl font-black tracking-tighter tabular-nums">
            -{heroCost.toFixed(2)}bb <span className="text-text-darker mx-1">/</span> {potSize.toFixed(1)}bb
          </div>
          <p className="text-text-dim m-0 px-1 text-[0.68rem] leading-relaxed font-medium">
            O que você já investiu diante do pote atual.
          </p>
        </div>

        <div className="space-y-3 rounded-2xl border border-white/6 bg-slate-950/40 p-5 shadow-inner transition-colors duration-300 hover:border-white/10">
          <div className="flex items-center justify-between px-1">
            <label
              htmlFor="perspective-equity"
              className="text-text-muted text-[0.6rem] font-black tracking-[0.25em] uppercase"
            >
              {LABELS.estimatedEquity}
            </label>
            <span className="rounded-lg border border-white/10 bg-black/60 px-2.5 py-1 font-mono text-[0.65rem] font-black text-white tabular-nums shadow-inner">
              {Math.round(winProb * 100)}%
            </span>
          </div>
          <p className="text-text-dim m-0 px-1 text-[0.68rem] leading-relaxed font-medium">
            Sua chance estimada de vencer o pote até o river.
          </p>
          <input
            id="perspective-equity"
            type="range"
            min="0"
            max="1"
            step="0.01"
            value={winProb}
            onChange={(e) => setWinProb(Number.parseFloat(e.target.value))}
            className="sota-range-slider sota-slider-indigo cursor-pointer"
          />
        </div>

        <div className="space-y-3 rounded-2xl border border-white/6 bg-slate-950/40 p-5 shadow-inner transition-colors duration-300 hover:border-white/10">
          <div className="flex items-center justify-between px-1">
            <label
              htmlFor="perspective-human-noise"
              className="text-text-muted text-[0.6rem] font-black tracking-[0.25em] uppercase"
            >
              {LABELS.psiEntropyFactor}
            </label>
            <span className="rounded-lg border border-white/10 bg-black/60 px-2.5 py-1 font-mono text-[0.65rem] font-black text-white tabular-nums shadow-inner">
              {Math.round(humanNoiseFactor * 100)}%
            </span>
          </div>
          <p className="text-text-dim m-0 px-1 text-[0.68rem] leading-relaxed font-medium">
            Ruído humano e entropia ao redor da mesa.
          </p>
          <input
            id="perspective-human-noise"
            type="range"
            min="0"
            max="1"
            step="0.05"
            value={humanNoiseFactor}
            onChange={(e) => setHumanNoiseFactor(Number.parseFloat(e.target.value))}
            className="sota-range-slider sota-slider-indigo cursor-pointer"
          />
        </div>

        <div className="space-y-3 rounded-2xl border border-white/6 bg-slate-950/40 p-5 shadow-inner transition-colors duration-300 hover:border-white/10 md:col-span-2">
          <div className="flex items-center justify-between px-1">
            <label
              htmlFor="perspective-realization"
              className="text-text-muted text-[0.6rem] font-black tracking-[0.25em] uppercase"
            >
              {LABELS.realizationFactor}
            </label>
            <span className="rounded-lg border border-white/10 bg-black/60 px-3 py-1 font-mono text-[0.65rem] font-black text-white tabular-nums shadow-inner">
              {realization.toFixed(2)}x
            </span>
          </div>
          <p className="text-text-dim m-0 px-1 text-[0.68rem] leading-relaxed font-medium">
            Quanto da sua equity você realmente converte em fichas.
          </p>
          <input
            id="perspective-realization"
            type="range"
            min="0.5"
            max="1.5"
            step="0.05"
            value={realization}
            onChange={(e) => setRealization(Number.parseFloat(e.target.value))}
            className="sota-range-slider sota-slider-indigo cursor-pointer"
          />
        </div>
      </div>

      {/* SOTA: MOTOR EXPERIMENTAL · CORREDOR ESTOCÁSTICO & ÂNCORAS CANÔNICAS ATIVÁVEIS */}
      <ProspectRiskCorridorWidget
        rawEquity={winProb}
        realizationFactor={realization}
        psiFactor={1.0 + humanNoiseFactor * 0.5}
        potOdds={heroCost / (potSize + heroCost || 1)}
        spr={stacks[0] ? stacks[0] / (potSize || 1) : 2.0}
        numPlayers={numPlayers}
        lossAversionLambda={referenceStatus === 'bubble' ? 3.0 : 2.25}
        isNearPayjump={isNearPayjump}
        activeAnchorId={activeAnchorId}
        onSelectAnchor={handleSelectAnchor}
      />

      {/* PIPELINE DE TRANSMUTAÇÃO QUANTUM */}
      <div className="scrollbar-hide relative flex flex-col gap-5">
        <div className="flex items-center gap-3">
          <span className="bg-accent-indigo h-1.5 w-1.5 rounded-full shadow-[0_0_10px_var(--accent-indigo)]" />
          <span className="text-accent-indigo-light text-[0.65rem] font-black tracking-[0.3em] uppercase">
            Da equidade base à Perspectiva
          </span>
          <span className="h-px flex-1 bg-white/6" />
          <span className="text-text-darker hidden text-[0.6rem] font-medium tracking-wider sm:block">
            Passe o mouse em cada camada para a leitura
          </span>
        </div>
        <div
          aria-hidden="true"
          className="pointer-events-none absolute top-14 bottom-4 left-10.25 hidden w-px bg-white/8 sm:block"
        />
        <SotaTooltip
          fullWidth
          title="LAYER 1: ICMev (Snapshot)"
          content="A fotografia estática. Fichas convertidas em equidade de prêmio (Malmuth-Harville). Ignora completamente a variância, a posição e o tempo. Útil como base, perigoso como conclusão."
          align="left"
          theme="indigo"
        >
          <div className="group/layer relative flex w-full flex-col items-start justify-between gap-6 overflow-hidden rounded-3xl border border-white/6 bg-slate-950/40 p-6 shadow-inner transition-colors duration-300 hover:border-white/10 hover:bg-slate-900/50 md:flex-row md:items-center lg:p-8">
            <div className="pointer-events-none absolute inset-0 bg-radial-[at_top_right] from-white/5 to-transparent opacity-0 transition-opacity group-hover/layer:opacity-100" />
            <div className="relative z-10 space-y-2">
              <span className="flex items-center gap-3">
                <span className="text-text-muted flex h-9 w-9 shrink-0 items-center justify-center rounded-full border border-white/10 bg-black/60 font-mono text-sm font-black">
                  1
                </span>
                <span className="text-text-main text-[0.75rem] font-black tracking-[0.3em] uppercase">
                  {LABELS.layer1Title}
                </span>
              </span>
              <p className="text-text-darker group-hover/layer:text-text-dim m-0 text-[0.75rem] leading-relaxed font-medium transition-colors">
                {LABELS.layer1Desc}
              </p>
            </div>
            <div className="relative z-10 mt-6 flex flex-col items-start gap-1 md:mt-0 md:items-end">
              <span className="text-text-darker text-[0.6rem] font-black tracking-[0.3em] uppercase">
                {LABELS.baseEquity}
              </span>
              <span className="font-mono text-3xl font-black tracking-tighter text-white tabular-nums">
                {result.currentEquityPct.toFixed(2)}%
              </span>
            </div>
          </div>
        </SotaTooltip>

        <SotaTooltip
          fullWidth
          title="LAYER 2: Esperança Matemática"
          content="A injeção da Lógica. O Valuation corrige a assimetria (fichas ganhas vs perdidas) e a Dívida RIO pune a insolvência de múltiplos jogadores no pote."
          align="left"
          theme="indigo"
        >
          <div className="group/layer relative flex w-full flex-col items-start justify-between gap-6 overflow-hidden rounded-3xl border border-white/6 bg-slate-950/40 p-6 shadow-inner transition-colors duration-300 hover:border-white/10 hover:bg-slate-900/50 md:flex-row md:items-center lg:p-8">
            <div className="from-accent-amber/5 pointer-events-none absolute inset-0 bg-radial-[at_top_right] to-transparent opacity-0 transition-opacity group-hover/layer:opacity-100" />
            <div className="relative z-10 flex flex-col gap-4">
              <span className="flex items-center gap-3">
                <span className="text-accent-amber flex h-9 w-9 shrink-0 items-center justify-center rounded-full border border-amber-500/30 bg-black/60 font-mono text-sm font-black">
                  2
                </span>
                <span className="text-accent-amber text-[0.75rem] font-black tracking-[0.3em] uppercase">
                  {LABELS.layer2Title}
                </span>
              </span>
              <p className="text-text-dim m-0 max-w-md text-[0.72rem] leading-relaxed font-medium">
                Quanto suas fichas valem mais — ou menos — que a equidade fria.
              </p>
              <div className="flex flex-wrap items-center gap-6">
                <div className="flex flex-col gap-1.5">
                  <span className="text-text-darker text-[0.6rem] font-black tracking-[0.3em] uppercase">
                    {LABELS.valuationFactor}
                  </span>
                  <strong className="text-accent-amber rounded-xl border border-white/10 bg-black/50 px-3.5 py-1.5 font-mono text-lg font-black tabular-nums shadow-inner">
                    {result.valuation.toFixed(2)}x
                  </strong>
                </div>
                <div className="h-10 w-px bg-white/5" />
                <div className="flex flex-col gap-1.5">
                  <span className="text-text-darker text-[0.6rem] font-black tracking-[0.3em] uppercase">
                    {LABELS.rioLiability}
                  </span>
                  <strong className="rounded-xl border border-white/10 bg-black/50 px-3.5 py-1.5 font-mono text-lg font-black text-white tabular-nums shadow-inner">
                    -{result.rioLiability.toFixed(2)}%
                  </strong>
                </div>
              </div>
            </div>
            <div className="relative z-10 mt-6 flex flex-col items-start gap-1 md:mt-0 md:items-end">
              <span className="text-text-darker text-[0.6rem] font-black tracking-[0.3em] uppercase">
                {LABELS.asymmetry}
              </span>
              <span className="text-accent-amber font-mono text-4xl font-black tracking-tighter tabular-nums drop-shadow-[0_0_15px_rgba(245,158,11,0.3)]">
                {((result.valuation - 1) * 100).toFixed(0)}%
              </span>
            </div>
          </div>
        </SotaTooltip>

        <SotaTooltip
          fullWidth
          title="LAYER 3: Expectativa Preditiva"
          content="A Psicologia do Tempo. FGS mede a urgência da sobrevivência (t-3 blinds) e o Piso Dinâmico estabelece o verdadeiro custo do fold."
          align="left"
          theme="indigo"
        >
          <div className="group/layer relative flex w-full flex-col items-start justify-between gap-6 overflow-hidden rounded-3xl border border-white/6 bg-slate-950/40 p-6 shadow-inner transition-colors duration-300 hover:border-white/10 hover:bg-slate-900/50 md:flex-row md:items-center lg:p-8">
            <div className="from-accent-emerald/5 pointer-events-none absolute inset-0 bg-radial-[at_top_right] to-transparent opacity-0 transition-opacity group-hover/layer:opacity-100" />
            <div className="relative z-10 flex flex-col gap-4">
              <span className="flex items-center gap-3">
                <span className="text-accent-emerald flex h-9 w-9 shrink-0 items-center justify-center rounded-full border border-emerald-500/30 bg-black/60 font-mono text-sm font-black">
                  3
                </span>
                <span className="text-accent-emerald text-[0.75rem] font-black tracking-[0.3em] uppercase">
                  {LABELS.layer3Title}
                </span>
              </span>
              <p className="text-text-dim m-0 max-w-md text-[0.72rem] leading-relaxed font-medium">
                O tempo e a sobrevivência mudam o valor real do fold.
              </p>
              <div className="flex flex-wrap items-center gap-6">
                <div className="flex flex-col gap-1.5">
                  <span className="text-text-darker text-[0.6rem] font-black tracking-[0.3em] uppercase">
                    {LABELS.floorEvFold}
                  </span>
                  <strong className="text-accent-emerald rounded-xl border border-white/10 bg-black/50 px-3.5 py-1.5 font-mono text-lg font-black tabular-nums shadow-inner">
                    {result.dynamicEvFold.toFixed(2)}%
                  </strong>
                </div>
                <div className="h-10 w-px bg-white/5" />
                <div className="flex flex-col gap-1.5">
                  <span className="text-text-darker text-[0.6rem] font-black tracking-[0.3em] uppercase">
                    {LABELS.fgsHealth}
                  </span>
                  <strong className="rounded-xl border border-white/10 bg-black/50 px-3.5 py-1.5 font-mono text-lg font-black text-white tabular-nums shadow-inner">
                    {result.fgsHealth.toFixed(2)}x
                  </strong>
                </div>
              </div>
            </div>
            <div className="relative z-10 mt-6 flex flex-col items-start gap-1 md:mt-0 md:items-end">
              <span className="text-text-darker text-[0.6rem] font-black tracking-[0.3em] uppercase">
                {LABELS.organicStatus}
              </span>
              <span className="text-accent-emerald text-2xl font-black tracking-[0.25em] uppercase drop-shadow-[0_0_20px_rgba(16,185,129,0.4)]">
                {statusDisplay.organicStatus}
              </span>
            </div>
          </div>
        </SotaTooltip>

        <SotaTooltip
          fullWidth
          title="LAYER 4: Perspectiva Matemática"
          content="A síntese final. Se o valor é positivo, a utilidade da colisão supera o piso do fold e o desgaste do tempo — a ação se justifica."
          align="left"
          theme="indigo"
        >
          <div className="group/pm border-accent-indigo/25 from-accent-indigo/10 to-bg-panel/60 hover:border-accent-indigo/40 relative flex w-full flex-col gap-6 overflow-hidden rounded-3xl border bg-linear-to-br via-slate-950/90 p-6 shadow-xl backdrop-blur-2xl transition-colors duration-300 lg:p-8">
            <div className="from-accent-indigo/5 pointer-events-none absolute inset-0 bg-radial-[at_center_center] to-transparent" />
            <div className="relative z-10 flex flex-col items-start justify-between gap-8 md:flex-row md:items-center">
              <div className="flex flex-col gap-4">
                <span className="flex items-center gap-3">
                  <span className="border-accent-indigo/40 text-accent-indigo-light flex h-9 w-9 shrink-0 items-center justify-center rounded-full border bg-black/60 font-mono text-sm font-black">
                    4
                  </span>
                  <span className="text-accent-indigo-light text-[0.75rem] font-black tracking-[0.3em] uppercase">
                    {LABELS.layer4Title}
                  </span>
                </span>
                <p className="text-text-dim m-0 max-w-md text-[0.72rem] leading-relaxed font-medium">
                  A decisão final: a perspectiva acima ou abaixo do piso do fold.
                </p>
                <div className="flex flex-wrap items-center gap-6">
                  <div className="flex flex-col gap-1">
                    <span className="text-text-darker text-[0.6rem] font-black tracking-widest uppercase">
                      {LABELS.amortizedEdge}
                    </span>
                    <strong className="rounded-xl border border-white/10 bg-black/50 px-3.5 py-1.5 font-mono text-lg font-black text-white tabular-nums shadow-inner">
                      {result.amortizedEdge.toFixed(2)}x
                    </strong>
                  </div>
                  <div className="flex flex-col gap-1">
                    <span className="text-text-darker text-[0.6rem] font-black tracking-widest uppercase">
                      {LABELS.riskAdvantage}
                    </span>
                    <strong className="text-accent-indigo-light rounded-xl border border-white/10 bg-black/50 px-3.5 py-1.5 font-mono text-lg font-black tabular-nums shadow-inner">
                      {statusDisplay.riskAdvantageSign}
                      {result.riskAdvantage.toFixed(1)}%
                    </strong>
                  </div>
                  <div className="flex flex-col gap-1">
                    <span className="text-text-darker text-[0.6rem] font-black tracking-widest uppercase">
                      {LABELS.insolvencyCi}
                    </span>
                    <strong className="rounded-xl border border-white/10 bg-black/50 px-3.5 py-1.5 font-mono text-lg font-black text-white tabular-nums shadow-inner">
                      {result.ci.toFixed(2)}
                    </strong>
                  </div>
                  <div className="flex flex-col gap-1">
                    <span className="text-text-darker text-[0.6rem] font-black tracking-widest uppercase">
                      {LABELS.rpCeiling}
                    </span>
                    <strong className="rounded-xl border border-white/10 bg-black/50 px-3.5 py-1.5 font-mono text-lg font-black text-white tabular-nums shadow-inner">
                      {Math.round(result.threshEq * 100)}%
                    </strong>
                  </div>
                </div>
              </div>
              <div className="flex flex-col items-start gap-1.5 md:items-end">
                <span className="text-text-dim mb-0.5 text-[0.6rem] font-black tracking-[0.3em] uppercase">
                  Métrica Soberana
                </span>
                <span
                  className={`font-mono text-5xl font-black tracking-tighter tabular-nums drop-shadow-2xl transition-all duration-700 lg:text-6xl ${statusDisplay.perspectivaColorClass}`}
                >
                  {statusDisplay.perspectivaSign}
                  {result.perspectivaPct.toFixed(2)}%
                </span>
              </div>
            </div>
            {Math.abs(result.perspectivaPct) <= 10 * (1 - kappa) && (
              <div className="text-accent-pink-light group/marginal relative mt-2 flex flex-col gap-3 overflow-hidden rounded-2xl border border-rose-500/20 bg-rose-500/10 p-6 text-[0.8rem] leading-relaxed font-medium shadow-xl">
                <div className="from-accent-rose/5 pointer-events-none absolute inset-0 bg-linear-to-r to-transparent" />
                <div className="relative z-10 flex items-center gap-4">
                  <div className="bg-accent-rose/20 border-accent-rose/30 flex h-10 w-10 shrink-0 items-center justify-center rounded-xl border shadow-lg">
                    <i className="fa-solid fa-triangle-exclamation text-accent-rose-light animate-pulse text-lg"></i>
                  </div>
                  <strong className="text-accent-rose-light text-[0.7rem] font-black tracking-[0.3em] uppercase">
                    {LABELS.marginalZone} &middot;{' '}
                    <span className="text-text-darker">{LABELS.unstableEquilibrium}</span>
                  </strong>
                </div>
                <p className="m-0 pl-14 leading-relaxed font-medium opacity-80">{LABELS.marginalDesc}</p>
                <div className="text-text-bright border-accent-rose/40 mt-1 ml-4 rounded-r-xl border-l-4 bg-black/20 px-5 py-1.5 pl-10 font-bold italic">
                  &quot;O tamanho do desvio (exploit) deve ser estritamente proporcional à credibilidade da sua
                  informação.&quot; — Axioma Lipe Piv
                </div>
              </div>
            )}
          </div>
        </SotaTooltip>
      </div>

      {/* EQUITY CURVES CHART */}
      <div className="w-full">
        <div className="mb-3 flex items-center gap-3">
          <span className="bg-accent-indigo h-1.5 w-1.5 rounded-full shadow-[0_0_10px_var(--accent-indigo)]" />
          <span className="text-accent-indigo-light text-[0.65rem] font-black tracking-[0.3em] uppercase">
            Curvas de equity
          </span>
          <span className="h-px flex-1 bg-white/6" />
          <span className="text-text-darker hidden text-[0.6rem] font-medium tracking-wider sm:block">
            {breakevenPoint
              ? `Equilíbrio em ≈${breakevenPoint.name} de equity`
              : 'Perspectiva sempre abaixo do equilíbrio'}
          </span>
        </div>
        <p className="text-text-dim m-0 mb-3 max-w-3xl text-[0.72rem] leading-relaxed font-medium">
          Recalculamos a Perspectiva para cada equity hipotética de 0 a 100%, mantendo os seus ajustes. A linha cruza o
          zero no ponto de equilíbrio: abaixo dele, o fold é melhor; acima, a ação.
        </p>
        <div className="h-80 w-full">
          <PerspectiveChart chartData={chartData} />
        </div>
      </div>

      {/* DIAGNÓSTICO SOTA */}
      <div className="group/diag border-accent-indigo/30 from-accent-indigo/10 hover:border-accent-indigo/40 relative overflow-hidden rounded-3xl border border-l-2 bg-linear-to-br via-black/40 to-black/60 p-6 text-[0.8rem] leading-relaxed text-indigo-100/90 shadow-xl backdrop-blur-xl transition-colors duration-300 lg:p-8">
        <div className="from-accent-indigo/5 pointer-events-none absolute inset-0 bg-radial-[at_center_center] to-transparent" />
        <div className="relative z-10 mb-2 flex items-center gap-3">
          <div className="bg-accent-indigo h-2 w-2 rounded-full shadow-[0_0_15px_var(--accent-indigo)]"></div>
          <strong className="text-accent-indigo-light text-[0.65rem] font-black tracking-[0.4em] uppercase">
            Síntese da decisão
          </strong>
        </div>
        <p className="text-text-dim relative z-10 m-0 text-[0.72rem] leading-relaxed font-medium">
          O que o modelo conclui com os ajustes acima — e o que fazer a partir daqui.
        </p>
        <p className="relative z-10 mt-3 mb-0 max-w-4xl text-[1.02rem] leading-relaxed font-medium text-white/90">
          {result.diagnostico}
        </p>
        <p className="text-text-dim relative z-10 mt-2 mb-0 max-w-3xl text-[0.78rem] leading-relaxed font-medium">
          {synthesisPlain}
        </p>
        <div className="relative z-10 mt-6 grid gap-4 sm:grid-cols-2">
          <div className="rounded-2xl border border-white/6 bg-black/40 p-4 shadow-inner">
            <span className="text-text-darker block text-[0.6rem] font-black tracking-[0.25em] uppercase">
              {LABELS.sotaProtocol} recomendado
            </span>
            <span className="text-text-main mt-2 inline-block rounded-lg border border-white/10 bg-white/5 px-3 py-1.5 text-[0.7rem] font-black tracking-widest uppercase">
              {statusDisplay.protocoloLabel}
            </span>
          </div>
          <div className="rounded-2xl border border-white/6 bg-black/40 p-4 shadow-inner">
            <span className="text-text-darker block text-[0.6rem] font-black tracking-[0.25em] uppercase">
              {LABELS.guideline}
            </span>
            <p className="text-text-muted m-0 mt-2 text-[0.85rem] leading-relaxed font-medium italic">
              {statusDisplay.diretrizLabel}
            </p>
          </div>
        </div>
        {isNearPayjump && (
          <div className="text-accent-gold group/payjump relative mt-8 overflow-hidden rounded-2xl border border-amber-500/30 bg-amber-500/10 p-6 leading-relaxed font-bold shadow-xl">
            <div className="absolute top-0 right-0 p-6 opacity-10 transition-opacity group-hover/payjump:opacity-20">
              <i className="fa-solid fa-bolt-lightning text-6xl"></i>
            </div>
            <div className="relative z-10 mb-3 flex items-center gap-3">
              <i className="fa-solid fa-bolt-lightning text-accent-amber animate-pulse text-lg"></i>
              <span className="text-[0.7rem] font-black tracking-[0.3em] uppercase">{LABELS.extremeRiskAversion}</span>
            </div>
            <p className="relative z-10 m-0 text-[0.85rem] leading-relaxed">{LABELS.extremeRiskDesc}</p>
          </div>
        )}
      </div>

      {/* TELEMETRIA SOTA WASM (Motor de Observabilidade) */}
      <WasmTelemetryWidget wasmLogs={wasmLogs} resultCi={result.ci} riskAdvantage={result.riskAdvantage} />
    </div>
  );
}
