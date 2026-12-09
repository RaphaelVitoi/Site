/** @format */

'use client';

import { useEffect, useMemo, useRef } from 'react';

const getLogColor = (logText: string) => {
  if (logText.includes('[ERRO]')) return 'text-rose-400';
  if (logText.includes('[MATH]') || logText.includes('[SOLVER]')) return 'text-sky-300';
  return 'text-text-main';
};

interface WasmTelemetryWidgetProps {
  wasmLogs: string[];
  resultCi: number;
  riskAdvantage?: number; // SOTA v7.0 GOLD
}

const LABELS = {
  title: 'Telemetria',
  wasm: 'WASM',
} as const;

export function WasmTelemetryWidget({ wasmLogs, resultCi, riskAdvantage = 0 }: Readonly<WasmTelemetryWidgetProps>) {
  const logContainerRef = useRef<HTMLDivElement>(null);

  const extractedLatency = useMemo(() => {
    const latencyLog = wasmLogs.findLast((l) => l.includes('em ') && l.includes('ms'));
    if (latencyLog) {
      const regex = /em ([\d.]+)ms/;
      const match = regex.exec(latencyLog);
      return match ? match[1] : '—';
    }
    return '—';
  }, [wasmLogs]);

  const extractedNodes = useMemo(() => {
    const nodesLog = wasmLogs.findLast((l) => l.includes('Nodes:'));
    if (nodesLog) {
      const regex = /Nodes: (\d+)/;
      const match = regex.exec(nodesLog);
      return match ? match[1] : '—';
    }
    return '—';
  }, [wasmLogs]);

  useEffect(() => {
    if (logContainerRef.current) {
      logContainerRef.current.scrollTop = logContainerRef.current.scrollHeight;
    }
  }, [wasmLogs]);

  return (
    <div className="glass-panel group/telemetry relative overflow-hidden p-8! lg:p-12!">
      <div className="from-accent-emerald/5 pointer-events-none absolute inset-0 bg-radial-[at_top_right] to-transparent opacity-50" />

      <div className="relative z-10 mb-10 flex flex-col justify-between gap-6 border-b border-white/10 pb-8 md:flex-row md:items-center">
        <div className="flex items-center gap-5">
          <div className="relative">
            <div className="bg-accent-emerald h-3 w-3 animate-pulse rounded-full shadow-[0_0_20px_var(--accent-emerald)]" />
            <div className="bg-accent-emerald/20 absolute inset-0 rounded-full blur-xl" />
          </div>
          <div>
            <h2 className="m-0 text-xl font-black tracking-[0.3em] text-white uppercase">{LABELS.title}</h2>
            <p className="text-text-dim m-0 mt-1.5 text-[0.72rem] leading-relaxed font-medium">
              O que o motor de cálculo está fazendo agora, a cada ajuste seu.
            </p>
          </div>
        </div>
        <div className="flex items-center gap-3">
          <span className="bg-accent-emerald/10 text-accent-emerald border-accent-emerald/20 flex items-center gap-3 rounded-xl border px-4 py-2 text-[0.6rem] font-black tracking-[0.3em] uppercase shadow-2xl">
            <span className="bg-accent-emerald h-2 w-2 animate-ping rounded-full" />
            <span>AO VIVO</span>
          </span>
        </div>
      </div>

      <div className="relative z-10 mb-8 grid grid-cols-2 gap-3 sm:grid-cols-3 sm:gap-4 lg:grid-cols-4">
        <div className="hover:border-accent-emerald/30 group/card rounded-2xl border border-white/6 bg-slate-950/40 p-4 shadow-inner transition-all duration-300 sm:p-5">
          <div className="text-text-darker group-hover/card:text-accent-emerald/60 mb-2 text-[0.5rem] font-black tracking-[0.25em] uppercase transition-colors sm:text-[0.6rem]">
            Latência
          </div>
          <div className="text-accent-emerald font-mono text-lg font-black tracking-tight tabular-nums sm:text-xl">
            {extractedLatency}
            {extractedLatency !== '—' && <span className="ml-1 text-[0.65rem] opacity-40">ms</span>}
          </div>
          <p className="text-text-dim m-0 mt-1.5 text-[0.62rem] leading-relaxed font-medium">
            Tempo do último cálculo registrado nos logs.
          </p>
        </div>

        <div className="hover:border-accent-sky/30 group/card rounded-2xl border border-white/6 bg-slate-950/40 p-4 shadow-inner transition-all duration-300 sm:p-5">
          <div className="text-text-darker group-hover/card:text-accent-sky/60 mb-2 text-[0.5rem] font-black tracking-[0.25em] uppercase transition-colors sm:text-[0.6rem]">
            Nós avaliados
          </div>
          <div className="text-accent-sky font-mono text-lg font-black tracking-tight tabular-nums sm:text-xl">
            {extractedNodes}
          </div>
          <p className="text-text-dim m-0 mt-1.5 text-[0.62rem] leading-relaxed font-medium">
            Nós do grafo avaliados no último cálculo.
          </p>
        </div>

        <div className="hover:border-accent-rose/30 group/card rounded-2xl border border-white/6 bg-slate-950/40 p-4 shadow-inner transition-all duration-300 sm:p-5">
          <div className="text-text-darker group-hover/card:text-accent-rose/60 mb-2 text-[0.5rem] font-black tracking-[0.25em] uppercase transition-colors sm:text-[0.6rem]">
            Vant. de risco
          </div>
          <div className="text-accent-rose font-mono text-lg font-black tracking-tight tabular-nums sm:text-xl">
            {riskAdvantage > 0 ? '+' : ''}
            {riskAdvantage.toFixed(1)}
            <span className="ml-0.5 text-[0.65rem] opacity-40">%</span>
          </div>
          <p className="text-text-dim m-0 mt-1.5 text-[0.62rem] leading-relaxed font-medium">
            Vantagem de risco calculada na Perspectiva.
          </p>
        </div>

        <div className="hover:border-accent-amber/30 group/card col-span-2 rounded-2xl border border-white/6 bg-slate-950/40 p-4 shadow-inner transition-all duration-300 sm:col-span-1 sm:p-5">
          <div className="text-text-darker group-hover/card:text-accent-amber/60 mb-2 text-[0.5rem] font-black tracking-[0.25em] uppercase transition-colors sm:text-[0.6rem]">
            Insolvência (Ci)
          </div>
          <div
            className={`font-mono text-lg font-black tracking-tight tabular-nums sm:text-xl ${resultCi < 1 ? 'text-accent-rose' : 'text-accent-emerald'}`}
          >
            {resultCi.toFixed(3)}
          </div>
          <p className="text-text-dim m-0 mt-1.5 text-[0.62rem] leading-relaxed font-medium">
            Índice de insolvência Ci calculado agora.
          </p>
        </div>
      </div>

      <div className="relative z-10 mb-3 flex items-center gap-2.5">
        <span className="bg-accent-emerald h-1.5 w-1.5 rounded-full" />
        <span className="text-text-muted text-[0.65rem] font-black tracking-[0.25em] uppercase">Registro ao vivo</span>
        <span className="text-text-dim text-[0.68rem] leading-relaxed font-medium">
          Cada ajuste seu recalcula o modelo e aparece aqui.
        </span>
      </div>

      <div
        ref={logContainerRef}
        className="scrollbar-hide relative z-10 h-64 overflow-y-auto rounded-3xl border border-white/5 bg-black/60 p-8 font-mono text-[0.75rem] shadow-2xl"
      >
        <div className="space-y-3">
          {wasmLogs.map((log, index) => (
            <div
              key={`${log}-${index}`}
              className="flex items-start gap-4 rounded-xl border border-transparent px-3 py-1.5 transition-all duration-300 hover:border-white/5 hover:bg-white/5"
            >
              <span className="text-accent-emerald/30 mt-1 shrink-0 font-black select-none">&gt;</span>
              <span className={`${getLogColor(log)} leading-relaxed tracking-wide`}>{log}</span>
            </div>
          ))}
        </div>
        <div className="pointer-events-none absolute top-0 right-0 p-6 opacity-5">
          <i className="fa-solid fa-code text-6xl" />
        </div>
      </div>
    </div>
  );
}
