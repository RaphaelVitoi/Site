'use client';

import { memo } from 'react';
import { CartesianGrid, Line, LineChart, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';

interface PerspectivePoint {
  name: string;
  'PM Quantum': number;
}

interface PerspectiveChartProps {
  chartData: PerspectivePoint[];
}

const INITIAL_CHART_DIMENSION = { width: 100, height: 100 };

export const PerspectiveChart = memo(({ chartData }: Readonly<PerspectiveChartProps>) => {
  return (
    <div className="h-full min-h-0 w-full rounded-2xl border border-white/5 bg-slate-950/60 pt-6 pr-4 pb-2 shadow-inner">
      <ResponsiveContainer
        width="100%"
        height="100%"
        minWidth={0}
        minHeight={0}
        initialDimension={INITIAL_CHART_DIMENSION}
      >
        <LineChart data={chartData} margin={{ top: 8, right: 16, bottom: 22, left: 4 }}>
          <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" vertical={false} />
          <XAxis
            dataKey="name"
            fontSize={8}
            tick={{ fill: '#475569' }}
            axisLine={false}
            tickLine={false}
            label={{
              value: 'Equity hipotética (%)',
              position: 'insideBottom',
              offset: -10,
              fill: '#94a3b8',
              fontSize: 11,
            }}
          />
          <YAxis
            width={56}
            fontSize={8}
            tick={{ fill: '#475569' }}
            axisLine={false}
            tickLine={false}
            tickFormatter={(v) => `${v.toFixed(0)}%`}
            label={{ value: 'Perspectiva (%)', angle: -90, position: 'insideLeft', fill: '#94a3b8', fontSize: 11 }}
          />
          <Tooltip
            isAnimationActive={false}
            allowEscapeViewBox={{ x: true, y: true }}
            wrapperStyle={{ zIndex: 1000 }}
            contentStyle={{
              background: 'var(--bg-panel)',
              border: '1px solid rgba(255,255,255,0.1)',
              fontSize: '0.6rem',
              borderRadius: '8px',
            }}
            formatter={(value) => [`${Number(value).toFixed(2)}%`, 'Perspectiva']}
            labelFormatter={(label) => `Equity ${typeof label === 'string' || typeof label === 'number' ? label : '—'}`}
          />
          <ReferenceLine y={0} stroke="#475569" strokeDasharray="3 3" />
          <Line
            type="monotone"
            dataKey="PM Quantum"
            stroke="#818cf8"
            strokeWidth={2.5}
            dot={false}
            isAnimationActive={false}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
});

PerspectiveChart.displayName = 'PerspectiveChart';
