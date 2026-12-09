/**
 * IDENTITY: Widget do Corredor Estocástico e Âncoras Canônicas (SOTA v8.0 GOLD)
 * PATH: src/components/simulator/ui/ProspectRiskCorridorWidget.tsx
 * ROLE: Exibe elementos específicos (âncoras ativáveis) com critérios lógicos explícitos,
 *       a visualização da tendência central (μ) e bandas de desvio-padrão (±1σ, ±2σ),
 *       curva contínua de densidade gaussiana e modelagem de Prospect Theory (Kahneman-Tversky).
 *
 * @format
 */

'use client';

import { useMemo, useState } from 'react';
import {
  CANONICAL_ANCHORS,
  calculateStochasticCorridor,
  type CanonicalAnchor,
  type StochasticCorridorInput,
} from '@/lib/prospectCorridor';

// Escala SVG para o corredor (-40% a +50%)
const MIN_RANGE = -40;
const MAX_RANGE = 50;
const RANGE_SPAN = MAX_RANGE - MIN_RANGE;

function toSvgX(val: number): number {
  const clamped = Math.max(MIN_RANGE, Math.min(MAX_RANGE, val));
  return ((clamped - MIN_RANGE) / RANGE_SPAN) * 100;
}

interface ProspectRiskCorridorWidgetProps {
  rawEquity: number;
  realizationFactor: number;
  psiFactor: number;
  potOdds?: number;
  spr?: number;
  numPlayers?: number;
  lossAversionLambda?: number;
  isNearPayjump?: boolean;
  activeAnchorId: string;
  onSelectAnchor: (anchor: CanonicalAnchor) => void;
}

export function ProspectRiskCorridorWidget({
  rawEquity,
  realizationFactor,
  psiFactor,
  potOdds = 0.33,
  spr = 2.0,
  numPlayers = 2,
  lossAversionLambda = 2.25,
  isNearPayjump = false,
  activeAnchorId,
  onSelectAnchor,
}: Readonly<ProspectRiskCorridorWidgetProps>) {
  const [viewMode, setViewMode] = useState<'corridor' | 'gaussian' | 'prospect_curve'>('corridor');
  const [localLambda, setLocalLambda] = useState<number>(lossAversionLambda);

  const corridorInput: StochasticCorridorInput = useMemo(
    () => ({
      rawEquity,
      realizationFactor,
      psiFactor,
      potOdds,
      spr,
      numPlayers,
      lossAversionLambda: localLambda,
      isNearPayjump,
    }),
    [rawEquity, realizationFactor, psiFactor, potOdds, spr, numPlayers, localLambda, isNearPayjump],
  );

  const corridor = useMemo(() => calculateStochasticCorridor(corridorInput), [corridorInput]);

  const currentAnchor = useMemo(() => {
    return (
      CANONICAL_ANCHORS.find((a) => a.id === activeAnchorId) ||
      CANONICAL_ANCHORS.find((a) => a.id === corridor.matchedAnchorId) ||
      CANONICAL_ANCHORS[0]
    );
  }, [activeAnchorId, corridor.matchedAnchorId]);

  const xZero = toSvgX(0);
  const xMu = toSvgX(corridor.mu);
  const x1Lower = toSvgX(corridor.band1sLower);
  const x1Upper = toSvgX(corridor.band1sUpper);
  const x2Lower = toSvgX(corridor.band2sLower);
  const x2Upper = toSvgX(corridor.band2sUpper);

  // Curva Gaussiana SVG (PDF: Probability Density Function)
  const gaussianPoints = useMemo(() => {
    const pts: { x: number; y: number }[] = [];
    const mu = corridor.mu;
    const sigma = Math.max(1.0, corridor.sigma);

    for (let xVal = MIN_RANGE; xVal <= MAX_RANGE; xVal += 1.5) {
      const z = (xVal - mu) / sigma;
      const pdf = (1 / (sigma * Math.sqrt(2 * Math.PI))) * Math.exp(-0.5 * z * z);
      // Normalização de altura para viewBox 100 x 50
      const normY = 46 - pdf * sigma * 95;
      pts.push({ x: toSvgX(xVal), y: Math.max(4, Math.min(48, normY)) });
    }

    const pathD = pts.map((p, idx) => `${idx === 0 ? 'M' : 'L'} ${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(' ');
    return pathD;
  }, [corridor.mu, corridor.sigma]);

  // Curva de Prospecto Kahneman & Tversky v(x)
  const prospectPoints = useMemo(() => {
    const pts: { x: number; y: number }[] = [];
    const alpha = 0.88;
    const beta = 0.88;
    const lambda = localLambda;

    for (let xVal = -30; xVal <= 30; xVal += 1) {
      let vx = 0;
      if (xVal >= 0) {
        vx = Math.pow(xVal, alpha);
      } else {
        vx = -lambda * Math.pow(Math.abs(xVal), beta);
      }

      // Mapear xVal de [-30, 30] para [5, 95] e vx para [45, 5]
      const svgX = 50 + (xVal / 30) * 45;
      const svgY = 25 - (vx / 45) * 24;
      pts.push({ x: svgX, y: Math.max(4, Math.min(46, svgY)) });
    }

    const pathD = pts.map((p, idx) => `${idx === 0 ? 'M' : 'L'} ${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(' ');
    return pathD;
  }, [localLambda]);

  const statusTheme = useMemo(() => {
    switch (corridor.decisionStatus) {
      case 'soberana':
        return {
          badgeClass: 'text-accent-emerald border-emerald-500/30 bg-emerald-500/10',
          dotClass: 'bg-accent-emerald shadow-[0_0_8px_var(--accent-emerald)]',
          label: 'AÇÃO SOBERANA (ROBUSTA SOB 1σ)',
          band1sFill: 'rgba(16, 185, 129, 0.25)',
          band2sFill: 'rgba(16, 185, 129, 0.10)',
          strokeColor: '#10b981',
        };
      case 'marginal':
        return {
          badgeClass: 'text-accent-amber border-amber-500/30 bg-amber-500/10',
          dotClass: 'bg-accent-amber shadow-[0_0_8px_var(--accent-amber)] animate-pulse',
          label: 'ZONA MARGINAL (SENSÍVEL À VARIÂNCIA)',
          band1sFill: 'rgba(245, 158, 11, 0.25)',
          band2sFill: 'rgba(245, 158, 11, 0.10)',
          strokeColor: '#f59e0b',
        };
      case 'insolvente':
      default:
        return {
          badgeClass: 'text-accent-rose border-rose-500/30 bg-rose-500/10',
          dotClass: 'bg-accent-rose shadow-[0_0_8px_var(--accent-rose)] animate-pulse',
          label: 'INSOLVÊNCIA DE PERSPECTIVA (OVERFOLD)',
          band1sFill: 'rgba(244, 63, 94, 0.25)',
          band2sFill: 'rgba(244, 63, 94, 0.10)',
          strokeColor: '#f43f5e',
        };
    }
  }, [corridor.decisionStatus]);

  const modeMeta = {
    corridor: {
      title: 'Onde a tendência se situa',
      caption:
        'A faixa larga reúne 95% dos cenários (±2σ); a interna, 68% (±1σ). A linha marca a tendência μ; a tracejada, o equilíbrio em 0%.',
    },
    gaussian: {
      title: 'Probabilidade ao redor da tendência',
      caption:
        'Perto de μ o resultado é mais provável; quanto mais longe, mais raro. A altura da curva é a chance de cada resultado.',
    },
    prospect_curve: {
      title: 'Como ganhos e perdas pesam',
      caption:
        'Ganhos aliviam com rapidez (côncavo); perdas doem mais conforme λ aumenta — por isso o lado esquerdo é o mais íngreme.',
    },
  } as const;

  return (
    <div className="relative overflow-hidden rounded-3xl border border-white/6 bg-slate-950/60 p-6 shadow-inner md:p-8">
      <div className="bg-accent-indigo/10 pointer-events-none absolute -top-20 -right-20 h-44 w-44 rounded-full blur-3xl" />

      {/* HEADER DO MOTOR EXPERIMENTAL */}
      <div className="flex flex-col gap-4 border-b border-white/5 pb-6 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <div className="flex items-center gap-3">
            <span className="bg-accent-indigo flex h-2 w-2 animate-pulse rounded-full shadow-[0_0_10px_var(--accent-indigo)]" />
            <span className="text-accent-indigo-light text-[0.65rem] font-black tracking-[0.3em] uppercase">
              Cenários e incerteza
            </span>
          </div>
          <p className="text-text-dim m-0 mt-1.5 max-w-xl text-[0.72rem] leading-relaxed font-medium">
            Escolha um cenário conhecido ou ajuste os controles acima — e veja onde a sua tendência se situa, e o quanto
            ela pode variar.
          </p>
        </div>

        {/* STATUS DA DECISÃO */}
        <div
          className={`flex items-center gap-2.5 rounded-xl border px-4 py-2 font-mono text-[0.6rem] font-black tracking-widest uppercase shadow-lg transition-all ${statusTheme.badgeClass}`}
        >
          <span className={`h-1.5 w-1.5 rounded-full ${statusTheme.dotClass}`} />
          {statusTheme.label}
        </div>
      </div>

      {/* SELETOR DE ÂNCORAS CANÔNICAS ATIVÁVEIS */}
      <div className="my-6">
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <span className="flex items-center gap-2.5">
            <span className="border-accent-indigo/40 text-accent-indigo-light flex h-6 w-6 shrink-0 items-center justify-center rounded-full border bg-black/60 font-mono text-[0.65rem] font-black">
              1
            </span>
            <span className="text-text-muted text-[0.65rem] font-black tracking-[0.25em] uppercase">
              Escolha o cenário de referência
            </span>
          </span>
          <span className="text-text-darker text-[0.6rem] font-bold tracking-wider uppercase">
            Um clique calibra Ψ, R e a urgência
          </span>
        </div>

        <div className="grid grid-cols-1 gap-2.5 sm:grid-cols-2 lg:grid-cols-5">
          {CANONICAL_ANCHORS.map((anchor) => {
            const isSelected = activeAnchorId === anchor.id;
            return (
              <button
                key={anchor.id}
                type="button"
                onClick={() => onSelectAnchor(anchor)}
                aria-pressed={isSelected}
                className={`group relative flex cursor-pointer flex-col items-start justify-between rounded-2xl border p-3.5 text-left transition-all duration-300 ${
                  isSelected
                    ? 'border-accent-indigo/50 bg-accent-indigo/10 shadow-[0_0_20px_rgba(99,102,241,0.2)]'
                    : 'border-white/5 bg-black/40 hover:border-white/15 hover:bg-slate-900/50'
                }`}
              >
                <div className="flex w-full items-center justify-between gap-1">
                  <span className="rounded-md border border-white/10 bg-white/5 px-2 py-0.5 text-[0.6rem] font-black text-white uppercase">
                    {anchor.tag}
                  </span>
                  {isSelected && (
                    <span className="text-accent-indigo-light flex items-center gap-1.5 font-mono text-[0.6rem] font-black tracking-widest uppercase">
                      <span className="bg-accent-indigo h-1.5 w-1.5 rounded-full shadow-[0_0_8px_var(--accent-indigo)]" />
                      <span>ATIVA</span>
                    </span>
                  )}
                </div>

                <div className="mt-2.5">
                  <strong className="block text-[0.68rem] font-black tracking-wide text-white">{anchor.name}</strong>
                  <span className="text-text-dim block text-[0.6rem] font-medium">{anchor.subtitle}</span>
                </div>

                <div className="text-text-muted mt-3 flex w-full items-center justify-between border-t border-white/5 pt-2 font-mono text-[0.6rem]">
                  <span>Ψ {anchor.defaults.psiFactor.toFixed(2)}x</span>
                  <span>R {anchor.defaults.realizationFactor.toFixed(2)}x</span>
                </div>
              </button>
            );
          })}
        </div>
      </div>

      {/* PAINEL DE CRITÉRIOS LÓGICOS EXPLÍCITOS */}
      {currentAnchor && (
        <div className="mb-6 rounded-2xl border border-white/10 bg-black/60 p-5 shadow-inner">
          <div className="flex flex-col gap-3 sm:flex-row sm:items-start sm:justify-between">
            <div className="max-w-3xl space-y-1.5">
              <div className="flex flex-wrap items-center gap-2.5">
                <span className="border-accent-indigo/40 text-accent-indigo-light flex h-6 w-6 shrink-0 items-center justify-center rounded-full border bg-black/60 font-mono text-[0.65rem] font-black">
                  2
                </span>
                <span className="text-accent-indigo-light text-[0.65rem] font-black tracking-[0.25em] uppercase">
                  Por que este cenário: o critério por trás dele
                </span>
                <span className="text-text-darker font-mono text-[0.6rem] font-bold uppercase">
                  {currentAnchor.teoremaRef}
                </span>
              </div>
              <p className="m-0 text-[0.85rem] leading-relaxed font-medium text-indigo-100/90">
                {currentAnchor.criterioLogico}
              </p>
              <div className="text-text-dim pt-1 text-[0.68rem] leading-relaxed italic">
                &ldquo;{currentAnchor.diretrizEstrategica}&rdquo;
              </div>
            </div>

            {/* SINTESE PARAMETRICA */}
            <div className="flex shrink-0 flex-wrap items-center gap-3 rounded-xl border border-white/5 bg-slate-900/60 px-4 py-2.5 font-mono text-[0.6rem]">
              <div className="flex flex-col">
                <span className="text-text-darker text-[0.5rem] font-bold uppercase">Ψ Fator</span>
                <span className="text-accent-rose-light font-black">{psiFactor.toFixed(2)}x</span>
              </div>
              <div className="h-6 w-px bg-white/5" />
              <div className="flex flex-col">
                <span className="text-text-darker text-[0.5rem] font-bold uppercase">R Realiz.</span>
                <span className="text-accent-emerald font-black">{realizationFactor.toFixed(2)}x</span>
              </div>
              <div className="h-6 w-px bg-white/5" />
              <div className="flex flex-col">
                <span className="text-text-darker text-[0.5rem] font-bold uppercase">λ Aversão</span>
                <span className="text-accent-amber font-black">{localLambda.toFixed(2)}</span>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* SELETOR DE MODO DE VISUALIZAÇÃO GRÁFICA (ADITIVO SOTA) */}
      <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-1.5 rounded-xl border border-white/10 bg-black/60 p-1">
          <button
            type="button"
            onClick={() => setViewMode('corridor')}
            aria-pressed={viewMode === 'corridor'}
            className={`rounded-lg px-3 py-1.5 font-mono text-[0.6rem] font-bold uppercase transition-all ${
              viewMode === 'corridor' ? 'bg-accent-indigo text-white shadow-sm' : 'text-text-dim hover:text-white'
            }`}
          >
            Corredor (μ ± σ)
          </button>
          <button
            type="button"
            onClick={() => setViewMode('gaussian')}
            aria-pressed={viewMode === 'gaussian'}
            className={`rounded-lg px-3 py-1.5 font-mono text-[0.6rem] font-bold uppercase transition-all ${
              viewMode === 'gaussian' ? 'bg-accent-indigo text-white shadow-sm' : 'text-text-dim hover:text-white'
            }`}
          >
            Densidade Gaussiana (PDF)
          </button>
          <button
            type="button"
            onClick={() => setViewMode('prospect_curve')}
            aria-pressed={viewMode === 'prospect_curve'}
            className={`rounded-lg px-3 py-1.5 font-mono text-[0.6rem] font-bold uppercase transition-all ${
              viewMode === 'prospect_curve' ? 'bg-accent-indigo text-white shadow-sm' : 'text-text-dim hover:text-white'
            }`}
          >
            Curva Kahneman-Tversky v(x)
          </button>
        </div>

        {/* AJUSTE DINÂMICO DE AVERSÃO À PERDA λ */}
        <div className="flex items-center gap-2 font-mono text-[0.6rem]">
          <span className="text-text-muted">Sensibilidade λ:</span>
          <input
            type="range"
            min="1.0"
            max="3.5"
            step="0.05"
            value={localLambda}
            onChange={(e) => setLocalLambda(Number.parseFloat(e.target.value))}
            className="accent-accent-amber h-1.5 w-20 cursor-pointer rounded-lg bg-white/10"
            aria-label="Ajustar coeficiente lambda de aversão à perda"
          />
          <span className="text-accent-amber font-bold">{localLambda.toFixed(2)}x</span>
        </div>
      </div>

      {/* VISUALIZAÇÃO DO CORREDOR ESTOCÁSTICO (SVG RESPONSIVO) */}
      <div className="rounded-3xl border border-white/6 bg-slate-950/40 p-5 shadow-inner md:p-6">
        <div className="flex items-center justify-between gap-3">
          <span className="flex items-center gap-2.5">
            <span className="border-accent-indigo/40 text-accent-indigo-light flex h-6 w-6 shrink-0 items-center justify-center rounded-full border bg-black/60 font-mono text-[0.65rem] font-black">
              3
            </span>
            <span className="text-[0.68rem] font-black tracking-[0.2em] text-white uppercase">
              {modeMeta[viewMode].title}
            </span>
          </span>
          <span className="text-text-muted font-mono text-[0.65rem] font-bold tabular-nums">
            μ = {corridor.mu > 0 ? `+${corridor.mu.toFixed(1)}%` : `${corridor.mu.toFixed(1)}%`} &middot; σ = ±
            {corridor.sigma.toFixed(1)}%
          </span>
        </div>
        <p className="text-text-dim m-0 mt-2 max-w-3xl text-[0.72rem] leading-relaxed font-medium">
          {modeMeta[viewMode].caption}
        </p>

        <div
          className={`relative mt-4 overflow-hidden border-t border-white/5 px-1 pt-9 pb-7 ${
            viewMode === 'prospect_curve' ? 'h-64' : 'h-40'
          } transition-[height] duration-300`}
        >
          {viewMode === 'corridor' && (
            <div className="relative h-full w-full" role="img" aria-label="Gráfico do Corredor Estocástico">
              {/* Trilha de escala (-40% a +50%) */}
              <div className="absolute inset-x-0 top-1/2 h-16 -translate-y-1/2 rounded-full border border-white/6 bg-white/3" />
              {/* Banda 2σ (95% dos cenários) */}
              <div
                className="absolute top-1/2 h-16 -translate-y-1/2 rounded-full"
                style={{
                  left: `${Math.min(x2Lower, x2Upper)}%`,
                  width: `${Math.max(0.5, Math.abs(x2Upper - x2Lower))}%`,
                  backgroundColor: statusTheme.band2sFill,
                }}
              />
              {/* Banda 1σ (68% dos cenários) */}
              <div
                className="absolute top-1/2 h-9 -translate-y-1/2 rounded-full"
                style={{
                  left: `${Math.min(x1Lower, x1Upper)}%`,
                  width: `${Math.max(0.5, Math.abs(x1Upper - x1Lower))}%`,
                  backgroundColor: statusTheme.band1sFill,
                }}
              />
              {/* Tiques de escala em −20% e +20% */}
              <div
                className="absolute top-1/2 h-20 w-px -translate-y-1/2 bg-white/8"
                style={{ left: `${toSvgX(-20)}%` }}
              />
              <div
                className="absolute top-1/2 h-20 w-px -translate-y-1/2 bg-white/8"
                style={{ left: `${toSvgX(20)}%` }}
              />
              {/* Tiques nas bordas das bandas */}
              <div
                className="absolute top-1/2 h-20 w-px -translate-y-1/2 bg-white/15"
                style={{ left: `${x2Lower}%` }}
              />
              <div
                className="absolute top-1/2 h-20 w-px -translate-y-1/2 bg-white/15"
                style={{ left: `${x2Upper}%` }}
              />
              <div
                className="absolute top-1/2 h-12 w-px -translate-y-1/2 bg-white/10"
                style={{ left: `${x1Lower}%` }}
              />
              <div
                className="absolute top-1/2 h-12 w-px -translate-y-1/2 bg-white/10"
                style={{ left: `${x1Upper}%` }}
              />
              {/* Linha de equilíbrio (0%) */}
              <div
                className="absolute top-0 bottom-4 w-px border-l border-dashed border-white/30"
                style={{ left: `${xZero}%` }}
              />
              <span
                className="text-text-muted absolute bottom-0 -translate-x-1/2 font-mono text-[0.55rem] font-bold whitespace-nowrap"
                style={{ left: `${xZero}%` }}
              >
                0%
              </span>
              {/* Tendência μ */}
              <div
                className="absolute top-7 bottom-4 w-0.75 -translate-x-1/2 rounded-full"
                style={{ left: `${xMu}%`, backgroundColor: statusTheme.strokeColor }}
              />
              <div
                className="absolute top-1/2 h-4 w-4 -translate-x-1/2 -translate-y-1/2 rotate-45 rounded-sm border-2 bg-white shadow-lg"
                style={{ left: `${xMu}%`, borderColor: statusTheme.strokeColor }}
              />
              <span
                className="absolute top-0 -translate-x-1/2 rounded-md bg-slate-950/90 px-1.5 py-0.5 font-mono text-xs font-black whitespace-nowrap tabular-nums"
                style={{ left: `${xMu}%`, color: statusTheme.strokeColor }}
              >
                μ {corridor.mu > 0 ? `+${corridor.mu.toFixed(1)}%` : `${corridor.mu.toFixed(1)}%`}
              </span>
            </div>
          )}

          {viewMode === 'gaussian' && (
            <svg
              className="mx-auto h-full w-full max-w-3xl"
              viewBox="0 0 100 50"
              preserveAspectRatio="none"
              aria-label="Gráfico do Corredor Estocástico"
            >
              <defs>
                <linearGradient id="corredorGaussFill" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="0%" stopColor={statusTheme.strokeColor} stopOpacity={0.35} />
                  <stop offset="100%" stopColor={statusTheme.strokeColor} stopOpacity={0.02} />
                </linearGradient>
              </defs>
              {/* Grade horizontal */}
              <line
                x1="0"
                y1="16"
                x2="100"
                y2="16"
                stroke="rgba(255,255,255,0.05)"
                strokeWidth="0.5"
                strokeDasharray="2, 2"
              />
              <line
                x1="0"
                y1="31"
                x2="100"
                y2="31"
                stroke="rgba(255,255,255,0.05)"
                strokeWidth="0.5"
                strokeDasharray="2, 2"
              />
              {/* Eixo horizontal */}
              <line x1="0" y1="46" x2="100" y2="46" stroke="rgba(255,255,255,0.18)" strokeWidth="0.6" />
              {/* Linha Zero */}
              <line
                x1={xZero}
                y1="4"
                x2={xZero}
                y2="46"
                stroke="#64748b"
                strokeWidth="0.6"
                strokeDasharray="1.5, 1.5"
              />
              {/* Área sob a curva */}
              <path d={`${gaussianPoints} L 100 46 L 0 46 Z`} fill="url(#corredorGaussFill)" stroke="none" />
              {/* Linhas ±1σ (mesmos limites do modo corredor) */}
              <line
                x1={x1Lower}
                y1="4"
                x2={x1Lower}
                y2="46"
                stroke="rgba(255,255,255,0.18)"
                strokeWidth="0.6"
                strokeDasharray="1.5, 1.5"
              />
              <line
                x1={x1Upper}
                y1="4"
                x2={x1Upper}
                y2="46"
                stroke="rgba(255,255,255,0.18)"
                strokeWidth="0.6"
                strokeDasharray="1.5, 1.5"
              />
              {/* Linha Central μ */}
              <line x1={xMu} y1="4" x2={xMu} y2="46" stroke={statusTheme.strokeColor} strokeWidth="1" />
              {/* Curva Gaussiana */}
              <path d={gaussianPoints} fill="none" stroke={statusTheme.strokeColor} strokeWidth="1.8" />
              {/* Ponto μ no pico da curva */}
              <circle
                cx={xMu}
                cy={46 - 95 / Math.sqrt(2 * Math.PI)}
                r="1.8"
                fill="#ffffff"
                stroke={statusTheme.strokeColor}
                strokeWidth="1"
              />
            </svg>
          )}

          {viewMode === 'prospect_curve' && (
            <svg
              className="mx-auto h-full w-full max-w-3xl"
              viewBox="0 0 100 50"
              preserveAspectRatio="none"
              aria-label="Gráfico do Corredor Estocástico"
            >
              <defs>
                <linearGradient id="prospectFill" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="0%" stopColor="#f59e0b" stopOpacity={0.18} />
                  <stop offset="100%" stopColor="#f59e0b" stopOpacity={0.02} />
                </linearGradient>
              </defs>
              {/* Eixos cartesianos X e Y centrados em (50, 25) */}
              <line x1="5" y1="25" x2="95" y2="25" stroke="rgba(255,255,255,0.18)" strokeWidth="0.6" />
              <line x1="50" y1="5" x2="50" y2="45" stroke="rgba(255,255,255,0.18)" strokeWidth="0.6" />
              {/* Área sob a curva de Kahneman-Tversky v(x) */}
              <path d={`${prospectPoints} L 95 25 L 5 25 Z`} fill="url(#prospectFill)" stroke="none" />
              {/* Curva Assimétrica de Kahneman-Tversky v(x) */}
              <path d={prospectPoints} fill="none" stroke="#f59e0b" strokeWidth="2" />
              {/* Extremidades livres: sem marcadores (o aspecto largo do SVG os distorceria) */}
            </svg>
          )}
          {viewMode === 'prospect_curve' && (
            <>
              <span className="absolute top-2 left-3 text-[0.55rem] font-black tracking-[0.25em] text-rose-300/70 uppercase">
                Perdas
              </span>
              <span className="absolute top-2 right-3 text-[0.55rem] font-black tracking-[0.25em] text-emerald-300/70 uppercase">
                Ganhos
              </span>
            </>
          )}
        </div>

        {/* LEGENDA POR MODO */}
        {viewMode === 'corridor' && (
          <div className="text-text-darker mt-3 flex items-center justify-between font-mono text-[0.62rem]">
            <span>Worst-Case (VaR -2σ): {corridor.band2sLower}%</span>
            <span className="text-text-muted">Piso Breakeven: 0.0%</span>
            <span>Upside (+2σ): +{corridor.band2sUpper}%</span>
          </div>
        )}
        {viewMode === 'gaussian' && (
          <div className="text-text-darker relative mt-3 h-4 font-mono text-[0.62rem]">
            <span className="absolute left-0">−40%</span>
            <span className="text-text-muted absolute -translate-x-1/2" style={{ left: `${xZero}%` }}>
              0% · equilíbrio
            </span>
            <span className="absolute right-0">+50%</span>
          </div>
        )}
        {viewMode === 'prospect_curve' && (
          <div className="mt-3 flex items-center justify-between text-[0.68rem]">
            <span className="text-text-muted flex items-center gap-2">
              <span className="bg-accent-rose h-2 w-2 rounded-full" />
              <span>Perdas pesam mais (λ)</span>
            </span>
            <span className="text-text-darker font-mono">0</span>
            <span className="text-text-muted flex items-center gap-2">
              <span className="bg-accent-emerald h-2 w-2 rounded-full" />
              <span>Ganhos aliviam</span>
            </span>
          </div>
        )}
      </div>

      {/* METRICAS CHAVE CONSOLIDADAS */}
      <div className="mt-6 grid grid-cols-2 gap-3 sm:grid-cols-4">
        <div className="rounded-2xl border border-white/6 bg-slate-950/40 p-3.5">
          <span className="text-text-muted block text-[0.6rem] font-black tracking-widest uppercase">
            Tendência Central (μ)
          </span>
          <strong
            className={`mt-1 block font-mono text-xl font-black tabular-nums ${
              corridor.mu >= 0 ? 'text-accent-emerald' : 'text-accent-rose'
            }`}
          >
            {corridor.mu >= 0 ? `+${corridor.mu.toFixed(1)}%` : `${corridor.mu.toFixed(1)}%`}
          </strong>
          <span className="text-text-dim text-[0.6rem]">Margem sobre equilíbrio</span>
        </div>

        <div className="rounded-2xl border border-white/6 bg-slate-950/40 p-3.5">
          <span className="text-text-muted block text-[0.6rem] font-black tracking-widest uppercase">
            Dispersão (σ)
          </span>
          <strong className="mt-1 block font-mono text-xl font-black text-white tabular-nums">
            ±{corridor.sigma.toFixed(1)}%
          </strong>
          <span className="text-text-dim text-[0.6rem]">Volatilidade estocástica</span>
        </div>

        <div className="rounded-2xl border border-white/6 bg-slate-950/40 p-3.5">
          <span className="text-text-muted block text-[0.6rem] font-black tracking-widest uppercase">
            Prob. de Solvência
          </span>
          <strong className="text-accent-indigo-light mt-1 block font-mono text-xl font-black tabular-nums">
            {(corridor.solvencyProbability * 100).toFixed(1)}%
          </strong>
          <span className="text-text-dim text-[0.6rem]">P(PMev &gt; Baseline)</span>
        </div>

        <div className="rounded-2xl border border-white/6 bg-slate-950/40 p-3.5">
          <span className="text-text-muted block text-[0.6rem] font-black tracking-widest uppercase">
            Equidade Efetiva (E × R)
          </span>
          <strong className="text-accent-amber mt-1 block font-mono text-xl font-black tabular-nums">
            {corridor.effectiveEquityPct.toFixed(1)}%
          </strong>
          <span className="text-text-dim text-[0.6rem]">Necessária: {corridor.requiredEquityPct.toFixed(1)}%</span>
        </div>
      </div>
    </div>
  );
}
