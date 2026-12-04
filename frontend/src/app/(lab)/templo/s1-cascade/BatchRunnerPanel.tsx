/**
 * IDENTITY: Painel de lote (Batch Runner) da Bancada S1 Cascade.
 * PATH: frontend/src/app/(lab)/templo/s1-cascade/BatchRunnerPanel.tsx
 * ROLE: Roda decide_s1 em lote via POST /api/sota/s1/batch e resume consenso/latencia (p50/p95/engine).
 * VERSION: v8.0 GOLD
 */

'use client';

import { useState } from 'react';
import { ClientFetchError, fetchJson } from '@/lib/client-fetch';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaButton } from '@/components/ui/layout/SotaButton';
import type { BatchItemResult, BatchSummary, EscalationMode, QuestionsMap, S1BatchResponse, StatePreset } from './types';

const MAX_BATCH_ITEMS = 100;

interface BatchRunnerPanelProps {
  readonly questions: QuestionsMap | null;
  readonly presets: ReadonlyArray<StatePreset>;
  readonly packId: string;
  readonly escalationMode: EscalationMode;
  readonly preferCloud: boolean;
  readonly minConfidence: number | null;
}

function formatBatchError(err: unknown): string {
  if (err instanceof ClientFetchError) return `HTTP ${err.status}: ${err.message}`;
  if (err instanceof Error) return err.message;
  return 'Falha na requisição do batch S1.';
}

function parseCustomLines(raw: string): string[] {
  return raw
    .split('\n')
    .map((l) => l.trim())
    .filter((l) => l.length > 0)
    .slice(0, MAX_BATCH_ITEMS);
}

export function BatchRunnerPanel({
  questions,
  presets,
  packId,
  escalationMode,
  preferCloud,
  minConfidence,
}: Readonly<BatchRunnerPanelProps>) {
  const [customLines, setCustomLines] = useState('');
  const [running, setRunning] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [summary, setSummary] = useState<BatchSummary | null>(null);
  const [rows, setRows] = useState<BatchItemResult[]>([]);

  const packPresets = presets.filter((p) => p.pack === packId);
  const custom = parseCustomLines(customLines);
  const stateLabels = custom.length > 0 ? custom : packPresets.map((p) => p.state);
  const canRun = !running && questions !== null && Object.keys(questions).length > 0 && stateLabels.length > 0;

  const run = async () => {
    if (!questions) return;
    setRunning(true);
    setError(null);
    try {
      const items = stateLabels.map((state, idx) => ({ id: `item-${idx + 1}`, state }));
      const body: Record<string, unknown> = {
        items,
        questions,
        escalation_mode: escalationMode,
        prefer_cloud: preferCloud,
      };
      if (minConfidence !== null) body['min_confidence'] = minConfidence;
      const json = await fetchJson<S1BatchResponse>('/api/sota/s1/batch', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
        timeoutMs: 170_000,
      });
      if (!json || json.status === 'ERROR') throw new Error(json?.error || 'Resposta inválida do batch S1.');
      setSummary(json.summary ?? null);
      setRows(json.results ?? []);
    } catch (err: unknown) {
      setError(formatBatchError(err));
    } finally {
      setRunning(false);
    }
  };

  return (
    <GlassPanel className="border-white/10 p-6">
      <h3 className="mb-1 flex items-center gap-2 text-base font-bold text-white">
        <i className="fa-solid fa-layer-group text-emerald-400" /> Batch Runner
      </h3>
      <p className="text-text-muted mb-4 text-xs">
        Usa as questões atuais. Sem linhas customizadas, roda os {packPresets.length} cenários do pack selecionado (
        <code className="text-cyan-300">{packId}</code>).
      </p>

      <label htmlFor="batch-lines" className="text-text-muted mb-1 block font-mono text-xs">
        Estados customizados (1 por linha, máx. {MAX_BATCH_ITEMS})
      </label>
      <textarea
        id="batch-lines"
        value={customLines}
        onChange={(e) => setCustomLines(e.target.value)}
        rows={4}
        className="text-text-bright w-full rounded-lg border border-white/10 bg-black/40 p-3 font-mono text-xs focus:border-cyan-400 focus:outline-none"
      />

      <div className="mt-4 flex items-center justify-between">
        <span className="text-text-muted font-mono text-xs">{stateLabels.length} itens · modo {escalationMode}</span>
        <SotaButton onClick={run} disabled={!canRun} className="px-6 py-2">
          {running ? (
            <>
              <i className="fa-solid fa-circle-notch fa-spin mr-2" /> Executando...
            </>
          ) : (
            <>
              <i className="fa-solid fa-play mr-2" /> Rodar Lote
            </>
          )}
        </SotaButton>
      </div>

      {error && (
        <div className="mt-4 rounded-lg border border-rose-500/40 bg-rose-950/40 p-3 text-xs text-rose-300">{error}</div>
      )}

      {summary && (
        <div className="mt-5 space-y-4">
          <div className="grid grid-cols-2 gap-3 font-mono text-xs sm:grid-cols-5">
            <SummaryStat label="total" value={String(summary.total)} />
            <SummaryStat label="ok" value={String(summary.ok)} tone="text-emerald-300" />
            <SummaryStat label="falhas" value={String(summary.failed)} tone={summary.failed > 0 ? 'text-rose-300' : ''} />
            <SummaryStat label="p50" value={`${summary.p50_ms}ms`} />
            <SummaryStat label="p95" value={`${summary.p95_ms}ms`} />
          </div>
          <div className="flex flex-wrap gap-2">
            {Object.entries(summary.by_engine).map(([engine, count]) => (
              <span
                key={engine}
                className="rounded-full border border-white/10 bg-white/5 px-3 py-1 font-mono text-[11px] text-cyan-200"
              >
                {engine}: {count}
              </span>
            ))}
          </div>
          <div className="overflow-x-auto">
            <table className="w-full min-w-120 text-left font-mono text-xs">
              <thead>
                <tr className="text-text-muted border-b border-white/10 tracking-wider uppercase">
                  <th className="px-3 py-2">Item</th>
                  <th className="px-3 py-2">Engine</th>
                  <th className="px-3 py-2">Latência</th>
                  <th className="px-3 py-2">Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-white/5">
                {rows.map((row) => (
                  <tr key={`${row.index}-${row.id}`}>
                    <td className="px-3 py-2 text-cyan-200">{String(row.id)}</td>
                    <td className="px-3 py-2">{row.result?.engine ?? '—'}</td>
                    <td className="px-3 py-2">
                      {row.result?.latency_ms === undefined ? '—' : `${Math.round(row.result.latency_ms)}ms`}
                    </td>
                    <td className={`px-3 py-2 ${row.ok ? 'text-emerald-300' : 'text-rose-300'}`}>
                      {row.ok ? 'OK' : (row.error ?? 'erro').slice(0, 80)}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </GlassPanel>
  );
}

function SummaryStat({ label, value, tone = '' }: Readonly<{ label: string; value: string; tone?: string }>) {
  return (
    <div className="rounded-lg border border-white/10 bg-black/30 p-2">
      <div className="text-text-muted text-[10px] uppercase">{label}</div>
      <div className={`text-sm font-black text-white ${tone}`}>{value}</div>
    </div>
  );
}
