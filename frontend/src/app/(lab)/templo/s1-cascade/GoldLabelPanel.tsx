/**
 * IDENTITY: Painel de Gold Label da Bancada S1 Cascade.
 * PATH: frontend/src/app/(lab)/templo/s1-cascade/GoldLabelPanel.tsx
 * ROLE: Human-in-the-loop — corrige a resposta esperada por questao e grava em
 *       data/vegaml_gold_<pack>.jsonl via POST /api/sota/s1/gold (alimenta calibracao vegaml).
 * VERSION: v8.0 GOLD
 */

'use client';

import { useState } from 'react';
import { ClientFetchError, fetchJson } from '@/lib/client-fetch';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaButton } from '@/components/ui/layout/SotaButton';
import type { QuestionSpec, QuestionsMap, S1GoldResponse } from './types';

interface GoldLabelPanelProps {
  readonly questions: QuestionsMap;
  /** Respostas pre-preenchidas (consenso/cascata) como string por qid. */
  readonly defaults: Readonly<Record<string, string>>;
  readonly packId: string;
  readonly state: unknown;
  readonly disabledReason: string | null;
}

function optionsFor(spec: QuestionSpec): string[] {
  if (spec.type === 'noul') return ['true', 'false'];
  if (spec.type === 'score') {
    const n = Array.isArray(spec.criteria) ? spec.criteria.length : 0;
    return Array.from({ length: n }, (_, i) => String(i));
  }
  return !Array.isArray(spec.criteria) && spec.criteria ? Object.keys(spec.criteria) : [];
}

function toExpectedValue(spec: QuestionSpec, raw: string): string | number | boolean {
  if (spec.type === 'noul') return raw === 'true';
  if (spec.type === 'score') return Number(raw);
  return raw;
}

function formatGoldError(err: unknown): string {
  if (err instanceof ClientFetchError) return `HTTP ${err.status}: ${err.message}`;
  if (err instanceof Error) return err.message;
  return 'Falha ao salvar gold label.';
}

export function GoldLabelPanel({ questions, defaults, packId, state, disabledReason }: Readonly<GoldLabelPanelProps>) {
  const [overrides, setOverrides] = useState<Record<string, string>>({});
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState<{ ok: boolean; text: string } | null>(null);

  const valueOf = (qid: string, spec: QuestionSpec): string => {
    const value = overrides[qid] ?? defaults[qid];
    return value !== undefined && optionsFor(spec).includes(value) ? value : '';
  };

  const save = async () => {
    const expected: Record<string, string | number | boolean> = {};
    for (const [qid, spec] of Object.entries(questions)) {
      const value = valueOf(qid, spec);
      if (value !== '') expected[qid] = toExpectedValue(spec, value);
    }
    if (Object.keys(expected).length === 0) {
      setMessage({ ok: false, text: 'Selecione ao menos uma resposta esperada.' });
      return;
    }
    setSaving(true);
    setMessage(null);
    try {
      const json = await fetchJson<S1GoldResponse>('/api/sota/s1/gold', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ pack_id: packId, state, questions, expected }),
        timeoutMs: 30_000,
      });
      if (!json || json.status === 'ERROR') throw new Error(json?.error || 'Resposta inválida do gold.');
      setMessage({ ok: true, text: `Gravado ${json.id ?? ''} em ${json.file ?? 'data/'}` });
    } catch (err: unknown) {
      setMessage({ ok: false, text: formatGoldError(err) });
    } finally {
      setSaving(false);
    }
  };

  return (
    <GlassPanel className="border-emerald-500/30 bg-emerald-950/10 p-6">
      <h3 className="mb-1 flex items-center gap-2 text-base font-bold text-white">
        <i className="fa-solid fa-stamp text-emerald-400" /> Salvar Gold Label
      </h3>
      <p className="text-text-muted mb-4 text-xs">
        Ajuste a resposta esperada (pré-preenchida pela cascata) e grave em{' '}
        <code className="text-emerald-300">data/vegaml_gold_{packId}.jsonl</code> para calibração futura.
      </p>

      <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
        {Object.entries(questions).map(([qid, spec]) => (
          <div key={qid}>
            <label htmlFor={`gold-${qid}`} className="text-text-muted mb-1 block font-mono text-xs">
              {qid} <span className="text-white/40">({spec.type})</span>
            </label>
            <select
              id={`gold-${qid}`}
              value={valueOf(qid, spec)}
              onChange={(e) => setOverrides((prev) => ({ ...prev, [qid]: e.target.value }))}
              className="text-text-bright w-full rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 font-mono text-xs focus:border-emerald-400 focus:outline-none"
            >
              <option value="">— sem rótulo —</option>
              {optionsFor(spec).map((opt) => (
                <option key={opt} value={opt} className="bg-bg-elevated text-text-bright">
                  {opt}
                </option>
              ))}
            </select>
          </div>
        ))}
      </div>

      <div className="mt-4 flex items-center justify-between gap-3">
        <span className="text-text-muted font-mono text-[11px]">{disabledReason ?? `pack: ${packId}`}</span>
        <SotaButton onClick={save} disabled={saving || disabledReason !== null} className="px-6 py-2">
          {saving ? (
            <>
              <i className="fa-solid fa-circle-notch fa-spin mr-2" /> Salvando...
            </>
          ) : (
            <>
              <i className="fa-solid fa-floppy-disk mr-2" /> Salvar Gold Label
            </>
          )}
        </SotaButton>
      </div>

      {message && (
        <div
          className={`mt-3 rounded-lg border p-3 font-mono text-xs ${
            message.ok
              ? 'border-emerald-500/40 bg-emerald-950/40 text-emerald-300'
              : 'border-rose-500/40 bg-rose-950/40 text-rose-300'
          }`}
        >
          {message.text}
        </div>
      )}
    </GlassPanel>
  );
}
