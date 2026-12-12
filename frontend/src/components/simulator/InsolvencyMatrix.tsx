'use client';

/**
 * IDENTITY: Matriz de Insolvência por Street (PM × Teto RIO)
 * PATH: src/components/simulator/InsolvencyMatrix.tsx
 * ROLE: Desenha PM (perspectiva) contra o teto RIO por street a partir das
 * métricas reais de `usePmLensCalculations`, alimentado pelo DashboardSOTA.
 * PROVENIÊNCIA: sem métrica real, o componente declara o estado — nunca
 * desenha dado fabricado como se fosse medição (auditoria 2026-12-09).
 */

import { Area, AreaChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';

interface StreetMetric {
  name: string;
  PM: number;
  threshEq: number;
  loading: boolean;
}

interface InsolvencyMatrixProps {
  streetMetrics?: StreetMetric[] | null;
}

interface CustomTooltipProps {
  active?: boolean;
  payload?: Array<{
    name: string;
    value: number;
    color: string;
  }>;
  label?: string;
}

const InsolvencyTooltip = ({ active, payload, label }: CustomTooltipProps) => {
  if (!active || !payload || payload.length === 0) return null;

  return (
    <div className="pointer-events-none min-w-40 rounded-xl border border-emerald-500/30 bg-slate-950/95 p-3 font-mono shadow-2xl backdrop-blur-md">
      <div className="mb-2 flex items-center justify-between gap-3 border-b border-white/10 pb-1.5">
        <span className="text-[0.65rem] font-black tracking-wider text-white uppercase">{label}</span>
        <span className="text-text-dim text-[0.5rem] font-bold tracking-wider uppercase">Métricas Street</span>
      </div>
      <div className="flex flex-col gap-1.5">
        {payload.map((item) => (
          <div key={item.name} className="flex items-center justify-between gap-3 text-xs font-bold">
            <span
              className="flex items-center gap-1.5 text-[0.62rem] tracking-wider uppercase"
              style={{ color: item.color }}
            >
              <span className="h-1.5 w-1.5 rounded-full" style={{ backgroundColor: item.color }} />
              {item.name}
            </span>
            <span className="font-mono text-[0.72rem] font-black text-white">{item.value.toFixed(1)}%</span>
          </div>
        ))}
      </div>
    </div>
  );
};

export function InsolvencyMatrix({ streetMetrics }: Readonly<InsolvencyMatrixProps>) {
  const isLoading = streetMetrics?.some((s) => s.loading) ?? false;

  if (!streetMetrics || streetMetrics.length === 0 || isLoading) {
    return (
      <output
        aria-live="polite"
        className="flex h-64 w-full flex-col items-center justify-center gap-2 rounded-2xl border border-white/10 bg-slate-950/40 p-6 text-center"
      >
        <i className="fa-solid fa-chart-area text-text-dim text-2xl" aria-hidden="true" />
        <p className="text-text-muted m-0 text-xs font-bold tracking-widest uppercase">
          {isLoading ? 'Calculando métricas de insolvência…' : 'Sem métricas de insolvência ainda'}
        </p>
        <p className="text-text-dim m-0 max-w-md text-xs leading-relaxed">
          {isLoading
            ? 'O motor de perspectiva está calculando PM e teto RIO por street. Nenhum valor é exibido antes da medição.'
            : 'Ajuste stacks, prêmios e frequências para o motor calcular PM e teto RIO por street. Dado ilustrativo nunca substitui medição.'}
        </p>
      </output>
    );
  }

  const chartData = streetMetrics.map((s) => ({
    street: s.name === 'PRE' ? 'Pre-Flop' : s.name,
    pm: Number(s.PM.toFixed(1)),
    threshold: Number(s.threshEq.toFixed(1)),
  }));

  return (
    <div className="h-64 w-full" data-testid="insolvency-chart">
      <ResponsiveContainer width="100%" height="100%" minWidth={0} minHeight={0}>
        <AreaChart data={chartData} margin={{ top: 12, right: 36, left: -10, bottom: 4 }}>
          <defs>
            <linearGradient id="pmGradient" x1="0" y1="0" x2="0" y2="1">
              <stop offset="5%" stopColor="#10b981" stopOpacity={0.5} />
              <stop offset="95%" stopColor="#10b981" stopOpacity={0} />
            </linearGradient>
            <linearGradient id="threshGradient" x1="0" y1="0" x2="0" y2="1">
              <stop offset="5%" stopColor="#ef4444" stopOpacity={0.3} />
              <stop offset="95%" stopColor="#ef4444" stopOpacity={0} />
            </linearGradient>
          </defs>
          <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" vertical={false} />
          <XAxis
            dataKey="street"
            stroke="#475569"
            tick={{
              fill: '#94a3b8',
              fontSize: 10,
              fontWeight: 800,
              fontFamily: 'var(--font-mono)',
            }}
            axisLine={false}
            tickLine={false}
          />
          <YAxis
            stroke="#475569"
            tick={{
              fill: '#94a3b8',
              fontSize: 10,
              fontWeight: 800,
              fontFamily: 'var(--font-mono)',
            }}
            axisLine={false}
            tickLine={false}
          />
          <Tooltip isAnimationActive={false} wrapperStyle={{ zIndex: 1000 }} content={<InsolvencyTooltip />} />
          {/* Renderiza o Teto RIO primeiro (Fundo) */}
          <Area
            type="monotone"
            dataKey="threshold"
            stroke="#ef4444"
            strokeWidth={2}
            fill="url(#threshGradient)"
            name="TETO RIO"
            isAnimationActive={false}
            activeDot={{ r: 4, stroke: '#ffffff', strokeWidth: 1.5 }}
          />
          {/* Renderiza a PM (Equidade) na frente */}
          <Area
            type="monotone"
            dataKey="pm"
            stroke="#10b981"
            strokeWidth={3}
            fill="url(#pmGradient)"
            name="PERSPECTIVA (PM)"
            isAnimationActive={false}
            activeDot={{ r: 5, stroke: '#ffffff', strokeWidth: 2 }}
          />
        </AreaChart>
      </ResponsiveContainer>
    </div>
  );
}
