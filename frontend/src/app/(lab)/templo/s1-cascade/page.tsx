/**
 * IDENTITY: Bancada S1 Cascade — Laya mmBERT -> vegaml-0.8b -> Gemini Decision 1 -> Qwen Teacher -> Flash-Lite
 * PATH: frontend/src/app/(lab)/templo/s1-cascade/page.tsx
 * ROLE: Workbench de homologação A/B dos motores de decisão System-1.
 *       Dispara POST /api/sota/s1/probe (proxy -> Nexus :17042 /api/v1/s1/probe)
 *       e compara, no mesmo state+questions, a cascata decide_s1, os tiers
 *       isolados (laya/vegaml/gemini-decision-1), o teacher local
 *       OpenAI-compatible e o gemini-3.5-flash-lite.
 *       Integra QuestionBuilder (multi-pack), BatchRunnerPanel, GoldLabelPanel
 *       e telemetria de packs via POST /api/sota/s1/packs.
 * VERSION: v8.0 GOLD
 */

'use client';

import { useCallback, useEffect, useMemo, useState, type ReactNode } from 'react';
import { ClientFetchError, fetchJson } from '@/lib/client-fetch';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { TemploHubNavbar } from '@/components/analytics/TemploHubNavbar';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaButton } from '@/components/ui/layout/SotaButton';
import s1QuestionPacks from '@/constants/s1-question-packs.json';
import { BatchRunnerPanel } from './BatchRunnerPanel';
import { GoldLabelPanel } from './GoldLabelPanel';
import { QuestionBuilder, type QuestionPackOption } from './QuestionBuilder';
import {
  CASCADE_TIERS,
  DEFAULT_ENGINES,
  ENGINE_META,
  ENGINE_ORDER,
  STATE_PRESETS,
  type EngineId,
  type EngineProbeResult,
  type EscalationMode,
  type QuestionSpec,
  type QuestionsMap,
  type S1PackMeta,
  type S1PacksResponse,
  type S1ProbeResponse,
} from './types';

// ---------------------------------------------------------------------------
// Packs de perguntas: fonte unica em frontend/src/constants/s1-question-packs.json,
// consumida tambem por scripts/vegaml_pseudolabel.py (rotulagem flash-lite).
// Manter o JSON como contrato — divergencia envenena os labels de treino.
// ---------------------------------------------------------------------------

const S1_PACKS = s1QuestionPacks as unknown as Record<string, S1PackMeta>;

const PACK_ICONS: Record<string, string> = {
  'control-plane': 'fa-server',
  poker: 'fa-dice',
  support: 'fa-headset',
  'pmev-icm': 'fa-calculator',
  'security-governance': 'fa-shield-halved',
  'roi-curation': 'fa-coins',
  'memory-rag': 'fa-database',
  'design-ui': 'fa-palette',
};

const QUESTION_PACKS: ReadonlyArray<QuestionPackOption> = Object.entries(S1_PACKS).map(([id, pack]) => ({
  id,
  label: pack.label,
  icon: PACK_ICONS[id] ?? pack.icon,
  questions: pack.questions,
}));

// ---------------------------------------------------------------------------
// Helpers de normalização de respostas por engine
// ---------------------------------------------------------------------------

interface NormalizedCell {
  readonly display: string;
  readonly confidence: number | null;
  readonly tone: 'ok' | 'warn' | 'bad' | 'muted';
  readonly detail: string;
}

function asRecord(v: unknown): Record<string, unknown> | null {
  return typeof v === 'object' && v !== null && !Array.isArray(v) ? (v as Record<string, unknown>) : null;
}

function formatScalar(value: unknown): string {
  if (value === null || value === undefined) return '—';
  if (typeof value === 'string') return value;
  if (typeof value === 'number' || typeof value === 'boolean' || typeof value === 'bigint') {
    return String(value);
  }
  return JSON.stringify(value);
}

function toNumberOrNull(v: unknown): number | null {
  return typeof v === 'number' ? v : null;
}

function parseNoulValue(raw: unknown): number {
  if (typeof raw === 'boolean') return raw ? 1 : 0;
  if (raw !== undefined && raw !== null) return Number(raw);
  return 0.5;
}

function normalizeChoiceRecord(rec: Record<string, unknown>): NormalizedCell | null {
  if (rec.type !== 'choice' && typeof rec.choice !== 'string') return null;
  const conf = toNumberOrNull(rec.confidence);
  return {
    display: formatScalar(rec.choice),
    confidence: conf,
    tone: conf !== null && conf < 0.55 ? 'warn' : 'ok',
    detail: conf !== null ? `conf ${conf.toFixed(3)}` : 'choice',
  };
}

function normalizeNoulRecord(rec: Record<string, unknown>): NormalizedCell | null {
  if (rec.type !== 'noul' && typeof rec.noul !== 'number' && typeof rec.noul !== 'boolean') return null;
  const conf = toNumberOrNull(rec.confidence);
  const noul = parseNoulValue(rec.noul);
  return {
    display: noul >= 0.5 ? 'true' : 'false',
    confidence: conf ?? Math.max(noul, 1 - noul),
    tone: noul >= 0.5 ? 'ok' : 'warn',
    detail: `P(true)=${noul.toFixed(3)}`,
  };
}

function normalizeScoreRecord(rec: Record<string, unknown>): NormalizedCell | null {
  if (rec.type !== 'score' && typeof rec.score !== 'number') return null;
  return {
    display: `score ${formatScalar(rec.score)}`,
    confidence: toNumberOrNull(rec.confidence),
    tone: 'ok',
    detail: 'score',
  };
}

function normalizeTypedRecord(rec: Record<string, unknown>): NormalizedCell | null {
  return normalizeChoiceRecord(rec) ?? normalizeNoulRecord(rec) ?? normalizeScoreRecord(rec);
}

function normalizeRawScalar(qspec: QuestionSpec, value: unknown): NormalizedCell {
  if (qspec.type === 'noul') {
    const b = value === true || value === 'true' || value === 'True' || value === 1;
    return { display: b ? 'true' : 'false', confidence: null, tone: 'muted', detail: 'teacher/LLM' };
  }
  if (qspec.type === 'score') {
    return { display: `score ${formatScalar(value)}`, confidence: null, tone: 'muted', detail: 'teacher/LLM' };
  }
  return { display: formatScalar(value), confidence: null, tone: 'muted', detail: 'teacher/LLM' };
}

function normalizeProbeAnswer(qspec: QuestionSpec, raw: unknown): NormalizedCell {
  const rec = asRecord(raw);
  if (rec !== null) {
    const typed = normalizeTypedRecord(rec);
    if (typed !== null) return typed;
    return normalizeRawScalar(qspec, rec.answer ?? rec.value ?? rec.result ?? raw);
  }
  return normalizeRawScalar(qspec, raw);
}

function engineAnswersOf(result: EngineProbeResult | undefined): Record<string, unknown> {
  const answers = result?.answers;
  return typeof answers === 'object' && answers !== null ? (answers as Record<string, unknown>) : {};
}

function cascadeTierOf(engineId: string): { label: string; color: string } {
  return CASCADE_TIERS.find((t) => t.engine === engineId) ?? { label: engineId, color: 'bg-white/40' };
}

/** Extrai a opcao "gold" de uma resposta crua de probe, no formato do GoldLabelPanel. */
function goldDefaultFor(qspec: QuestionSpec, raw: unknown): string | undefined {
  const rec = asRecord(raw);
  if (qspec.type === 'noul') {
    const value = rec ? (rec.noul ?? rec.answer ?? rec.value) : raw;
    return parseNoulValue(value) >= 0.5 ? 'true' : 'false';
  }
  if (qspec.type === 'score') {
    const value = rec ? (rec.score ?? rec.answer ?? rec.value) : raw;
    const n = Number(value);
    return Number.isFinite(n) ? String(Math.round(n)) : undefined;
  }
  const value = rec ? (rec.choice ?? rec.answer ?? rec.value) : raw;
  return typeof value === 'string' ? value : undefined;
}

// ---------------------------------------------------------------------------
// Sub-componentes
// ---------------------------------------------------------------------------

interface StatusStripProps {
  readonly probing: boolean;
  readonly lastRunAt: string | null;
  readonly enginesEnabled: ReadonlySet<EngineId>;
}

function StatusStrip({ probing, lastRunAt, enginesEnabled }: Readonly<StatusStripProps>) {
  return (
    <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
      <GlassPanel className="border-cyan-500/30 bg-cyan-950/20 p-4">
        <div className="text-text-muted mb-1 flex items-center justify-between font-mono text-xs tracking-wider uppercase">
          <span>Cascata S1</span>
          <i className="fa-solid fa-layer-group text-cyan-400" />
        </div>
        <div className="text-sm font-black text-cyan-200">Laya → vegaml → Decision 1</div>
        <div className="text-text-muted mt-1 font-mono text-xs">decide_s1 · escalonamento parcial</div>
      </GlassPanel>

      <GlassPanel className="border-violet-500/30 bg-violet-950/20 p-4">
        <div className="text-text-muted mb-1 flex items-center justify-between font-mono text-xs tracking-wider uppercase">
          <span>Teacher Local</span>
          <i className="fa-solid fa-graduation-cap text-violet-400" />
        </div>
        <div className="text-sm font-black text-violet-200">Qwen OpenAI-compat</div>
        <div className="text-text-muted mt-1 font-mono text-xs">CHICO_S1_TEACHER_URL</div>
      </GlassPanel>

      <GlassPanel className="border-amber-500/30 bg-amber-950/20 p-4">
        <div className="text-text-muted mb-1 flex items-center justify-between font-mono text-xs tracking-wider uppercase">
          <span>Flash-Lite</span>
          <i className="fa-solid fa-bolt text-amber-400" />
        </div>
        <div className="text-sm font-black text-amber-200">gemini-3.5-flash-lite</div>
        <div className="text-text-muted mt-1 font-mono text-xs">pool de chaves Gemini</div>
      </GlassPanel>

      <GlassPanel
        className={`border p-4 transition-all ${
          probing ? 'border-emerald-500/40 bg-emerald-950/20' : 'border-white/10 bg-white/5'
        }`}
      >
        <div className="text-text-muted mb-1 flex items-center justify-between font-mono text-xs tracking-wider uppercase">
          <span>Execução</span>
          <i
            className={`fa-solid ${probing ? 'fa-circle-notch fa-spin text-emerald-400' : 'fa-clock text-white/40'}`}
          />
        </div>
        <div className={`text-sm font-black ${probing ? 'text-emerald-300' : 'text-white/70'}`}>
          {probing ? 'Sondando motores...' : 'Idle'}
        </div>
        <div className="text-text-muted mt-1 font-mono text-xs">
          {enginesEnabled.size} engines · {lastRunAt ?? 'sem execuções'}
        </div>
      </GlassPanel>
    </div>
  );
}

interface CascadeStepperProps {
  readonly cascade: EngineProbeResult | undefined;
}

function cascadeStepClass(isActive: boolean, isPassed: boolean): string {
  if (isActive) return 'border-cyan-400/50 bg-cyan-500/15 shadow-lg shadow-cyan-500/10';
  if (isPassed) return 'border-emerald-500/30 bg-emerald-500/5';
  return 'border-white/10 bg-white/5 opacity-60';
}

function CascadeStepper({ cascade }: Readonly<CascadeStepperProps>) {
  const engineId = cascade?.engine ?? '';
  const activeIdx = CASCADE_TIERS.findIndex((t) => t.engine === engineId);
  return (
    <div className="flex flex-wrap items-center gap-2">
      {CASCADE_TIERS.map((tier, idx) => {
        const isActive = idx === activeIdx;
        const isPassed = activeIdx >= 0 && idx < activeIdx;
        return (
          <div key={tier.engine} className="flex max-w-full min-w-0 items-center gap-1.5">
            <div
              title={tier.label}
              className={`flex min-w-0 items-center gap-1.5 rounded-lg border px-2.5 py-1.5 transition-all ${cascadeStepClass(isActive, isPassed)}`}
            >
              <span className={`h-2 w-2 shrink-0 rounded-full ${tier.color} ${isActive ? 'animate-pulse' : ''}`} />
              <span
                className={`truncate font-mono text-[11px] font-bold ${isActive ? 'text-cyan-200' : 'text-text-muted'}`}
              >
                {tier.label}
              </span>
              {isActive && <i className="fa-solid fa-caret-right shrink-0 text-[10px] text-cyan-300" />}
            </div>
            {idx < CASCADE_TIERS.length - 1 && (
              <i className="fa-solid fa-chevron-right hidden shrink-0 text-[10px] text-white/30 sm:block" />
            )}
          </div>
        );
      })}
    </div>
  );
}

interface ComparisonMatrixProps {
  readonly questions: QuestionsMap;
  readonly results: Record<string, EngineProbeResult>;
  readonly activeEngines: EngineId[];
}

const CELL_TONE_CLASS: Record<NormalizedCell['tone'], string> = {
  ok: 'border-emerald-500/30 bg-emerald-500/10 text-emerald-300',
  warn: 'border-amber-500/30 bg-amber-500/10 text-amber-300',
  bad: 'border-rose-500/30 bg-rose-500/10 text-rose-300',
  muted: 'text-text-muted border-white/10 bg-white/5',
};

function ComparisonMatrix({ questions, results, activeEngines }: Readonly<ComparisonMatrixProps>) {
  const qids = Object.keys(questions);
  return (
    <div className="overflow-x-auto">
      <table className="w-full min-w-175 text-left font-mono text-xs">
        <thead>
          <tr className="text-text-muted border-b border-white/10 tracking-wider uppercase">
            <th className="px-3 py-2">Questão</th>
            {activeEngines.map((eid) => (
              <th key={eid} className="px-3 py-2">
                <div className="flex items-center gap-1.5">
                  <i className={`fa-solid ${ENGINE_META[eid].icon} text-[10px]`} />
                  {ENGINE_META[eid].label}
                </div>
              </th>
            ))}
          </tr>
        </thead>
        <tbody className="divide-y divide-white/5">
          {qids.map((qid) => {
            const qspec = questions[qid] as QuestionSpec;
            const cells = activeEngines.map((eid) => {
              const res = results[eid];
              if (!res?.ok) {
                return {
                  display: 'erro',
                  confidence: null,
                  tone: 'bad' as const,
                  detail: res?.error?.slice(0, 40) ?? 'sem resposta',
                };
              }
              const raw = engineAnswersOf(res)[qid];
              if (raw === undefined) {
                return { display: '—', confidence: null, tone: 'muted' as const, detail: 'qid ausente' };
              }
              return normalizeProbeAnswer(qspec, raw);
            });
            const uniqueDisplays = new Set(cells.map((c) => c.display));
            const consensus = uniqueDisplays.size === 1 && cells[0]?.display !== '—' && cells[0]?.display !== 'erro';
            return (
              <tr key={qid} className={consensus ? 'bg-emerald-950/15' : ''}>
                <td className="px-3 py-2.5">
                  <div className="font-bold text-cyan-200">{qid}</div>
                  <div className="text-text-muted text-[10px]">{qspec.type}</div>
                </td>
                {cells.map((cell, idx) => (
                  <td key={activeEngines[idx]} className="px-3 py-2.5">
                    <div
                      className={`inline-flex items-center gap-1.5 rounded border px-2 py-1 ${CELL_TONE_CLASS[cell.tone]}`}
                    >
                      {consensus && <i className="fa-solid fa-circle-check text-[9px] text-emerald-400" />}
                      <span className="font-bold">{cell.display}</span>
                      {cell.confidence !== null && (
                        <span className="text-[10px] opacity-80">{cell.confidence.toFixed(2)}</span>
                      )}
                    </div>
                    <div className="text-text-muted mt-1 text-[10px]">{cell.detail}</div>
                  </td>
                ))}
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}

interface CascadeDetailCardProps {
  readonly cascade: EngineProbeResult;
  readonly questions: QuestionsMap;
}

function CascadeDetailCard({ cascade, questions }: Readonly<CascadeDetailCardProps>) {
  const tier = cascadeTierOf(cascade.engine);
  const answers = engineAnswersOf(cascade);
  const prov = cascade.provenia ?? {};
  return (
    <GlassPanel className="border-cyan-500/30 bg-cyan-950/10 p-6">
      <div className="mb-4 flex flex-wrap items-center justify-between gap-3 border-b border-white/10 pb-3">
        <div>
          <h3 className="flex items-center gap-2 text-lg font-bold text-white">
            <i className="fa-solid fa-microchip text-cyan-400" /> Resposta da Cascata
          </h3>
          <p className="text-text-muted text-xs">
            Tier vencedor identificado pelo campo <code className="text-cyan-300">engine</code> do DecisionResult.
          </p>
        </div>
        <div className="flex items-center gap-2">
          <span className={`rounded-full border border-white/10 px-3 py-1 font-mono text-xs font-bold ${tier.color}`}>
            {cascade.engine}
          </span>
          <span className="text-text-muted rounded-full border border-white/10 bg-white/10 px-3 py-1 font-mono text-xs">
            {cascade.latency_ms ? `${Math.round(cascade.latency_ms)}ms` : '—'}
          </span>
          {cascade.cache_hit === true && (
            <span className="rounded-full border border-emerald-500/40 bg-emerald-500/10 px-3 py-1 font-mono text-xs text-emerald-300">
              cache
            </span>
          )}
        </div>
      </div>

      <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
        {Object.entries(questions).map(([qid, qspec]) => {
          const ans = asRecord(answers[qid]);
          const cell = normalizeProbeAnswer(qspec, answers[qid]);
          const probs =
            ans && typeof ans.probabilities === 'object' ? (ans.probabilities as Record<string, number>) : null;
          return (
            <div key={qid} className="rounded-lg border border-white/5 bg-black/40 p-3">
              <div className="mb-2 flex items-center justify-between">
                <span className="font-mono text-xs font-bold text-cyan-200">{qid}</span>
                <span className="text-text-muted font-mono text-[10px] uppercase">{qspec.type}</span>
              </div>
              <div className="flex items-baseline gap-2">
                <span className="text-lg font-black text-white">{cell.display}</span>
                {cell.confidence !== null && (
                  <span className="font-mono text-xs text-emerald-300">conf {cell.confidence.toFixed(3)}</span>
                )}
              </div>
              {ans?.abstain === true && (
                <div className="mt-1 font-mono text-[10px] text-amber-300">
                  <i className="fa-solid fa-hand mr-1" /> abstain
                  {ans.unbound === true ? ' + unbound' : ''}
                </div>
              )}
              {ans?.route === 'review' && (
                <div className="mt-1 font-mono text-[10px] text-rose-300">
                  <i className="fa-solid fa-user-check mr-1" /> route=review (banda)
                </div>
              )}
              {probs && Object.keys(probs).length > 0 && (
                <div className="mt-2 space-y-1">
                  {Object.entries(probs)
                    .sort((a, b) => b[1] - a[1])
                    .slice(0, 5)
                    .map(([opt, p]) => (
                      <div key={opt} className="flex items-center gap-2">
                        <span className="text-text-muted w-20 truncate text-[10px]">{opt}</span>
                        <div className="h-1.5 flex-1 rounded-full bg-white/10">
                          <div
                            className="h-1.5 rounded-full bg-cyan-400"
                            style={{ width: `${Math.min(100, Number(p) * 100)}%` }}
                          />
                        </div>
                        <span className="w-10 text-right font-mono text-[10px] text-cyan-200">
                          {(Number(p) * 100).toFixed(0)}%
                        </span>
                      </div>
                    ))}
                </div>
              )}
            </div>
          );
        })}
      </div>

      <div className="mt-4 grid grid-cols-2 gap-3 border-t border-white/10 pt-3 font-mono text-[11px] md:grid-cols-4">
        <div>
          <span className="text-white/50">Model:</span>{' '}
          <span className="text-cyan-200">{cascade.model ?? prov.model_used ?? '—'}</span>
        </div>
        <div>
          <span className="text-white/50">Tokens:</span>{' '}
          <span className="text-cyan-200">{cascade.n_tokens ?? '—'}</span>
        </div>
        <div>
          <span className="text-white/50">Pesos:</span>{' '}
          <span className={prov.weights_loaded ? 'text-emerald-400' : 'text-amber-400'}>
            {prov.weights_loaded ? 'loaded' : 'heuristic/none'}
          </span>
        </div>
        <div>
          <span className="text-white/50">Fallback:</span>{' '}
          <span className={prov.fallback_used ? 'text-amber-400' : 'text-emerald-400'}>
            {String(prov.fallback_used ?? false)}
          </span>
        </div>
      </div>
    </GlassPanel>
  );
}

interface EngineCardProps {
  readonly engineId: EngineId;
  readonly result: EngineProbeResult | undefined;
  readonly probing: boolean;
}

function renderEngineBadge(result: EngineProbeResult | undefined, probing: boolean): ReactNode {
  if (result) {
    return (
      <span
        className={`shrink-0 rounded-full px-2 py-0.5 font-mono text-[10px] font-bold ${
          result.ok ? 'bg-emerald-500/20 text-emerald-300' : 'bg-rose-500/20 text-rose-300'
        }`}
      >
        {result.ok ? 'OK' : 'ERRO'}
      </span>
    );
  }
  if (probing) return <i className="fa-solid fa-circle-notch fa-spin shrink-0 text-xs text-white/50" />;
  return <span className="shrink-0 font-mono text-[10px] text-white/40">idle</span>;
}

function EngineCard({ engineId, result, probing }: Readonly<EngineCardProps>) {
  const meta = ENGINE_META[engineId];
  return (
    <GlassPanel className={`min-w-0 overflow-hidden border p-4 ${meta.color}`}>
      <div className="mb-2 flex items-center justify-between gap-2">
        <span title={meta.label} className="flex min-w-0 items-center gap-1.5 text-sm font-bold text-white">
          <i className={`fa-solid ${meta.icon} shrink-0`} />
          <span className="truncate">{meta.label}</span>
        </span>
        {renderEngineBadge(result, probing)}
      </div>
      <p className="text-text-muted mb-2 text-[11px] leading-tight">{meta.desc}</p>
      {result?.error && (
        <div title={result.error} className="font-mono text-[10px] leading-snug wrap-break-word text-rose-300">
          {result.error.slice(0, 180)}
        </div>
      )}
      {result?.ok && (
        <div className="flex items-center justify-between gap-2 font-mono text-[10px]">
          <span title={result.model ?? result.engine} className="min-w-0 truncate text-white/50">
            {result.model ?? result.engine}
          </span>
          <span className="shrink-0 text-white/70">
            {result.latency_ms ? `${Math.round(result.latency_ms)}ms` : ''}
            {result.cache_hit === true ? ' · cache' : ''}
          </span>
        </div>
      )}
    </GlassPanel>
  );
}

interface TelemetryStripProps {
  readonly data: S1PacksResponse | null;
}

function TelemetryStrip({ data }: Readonly<TelemetryStripProps>) {
  if (!data) return null;
  const t = data.telemetry;
  const c = data.cache;
  const bands = data.review_bands;
  return (
    <GlassPanel className="border-white/10 p-4">
      <div className="flex flex-wrap items-center gap-x-6 gap-y-2 font-mono text-[11px]">
        <span className="text-text-muted tracking-wider uppercase">Telemetria S1</span>
        {t && (
          <>
            <span className="text-white/70">
              calls <strong className="text-cyan-200">{t.total_calls}</strong>
            </span>
            <span className="text-white/70">
              resolvidas local <strong className="text-emerald-300">{t.questions_resolved_local}</strong>
            </span>
            <span className="text-white/70">
              escaladas nuvem <strong className="text-amber-300">{t.questions_escalated_cloud}</strong>
            </span>
            <span className="text-white/70">
              economia est. <strong className="text-emerald-300">${t.estimated_usd_saved.toFixed(4)}</strong>
            </span>
            <span className="text-white/70">
              local ratio <strong className="text-cyan-200">{Math.round(t.local_ratio * 100)}%</strong>
            </span>
          </>
        )}
        {c && (
          <span className="text-white/70">
            cache{' '}
            <strong className="text-white">
              {c.size}/{c.max_size}
            </strong>{' '}
            (ttl {c.ttl_s}s · hits {c.hits} · miss {c.misses})
          </span>
        )}
        {bands && (
          <span className="text-white/70">
            bandas revisão <strong className="text-white">{Object.keys(bands.questions ?? {}).length}</strong>
            {bands.default !== null && bands.default !== undefined ? ` · default ${bands.default}` : ''}
          </span>
        )}
      </div>
    </GlassPanel>
  );
}

function formatProbeError(err: unknown): string {
  if (err instanceof ClientFetchError) return `HTTP ${err.status}: ${err.message}`;
  if (err instanceof Error) return err.message;
  return 'Falha na requisição do probe S1.';
}

// ---------------------------------------------------------------------------
// Página
// ---------------------------------------------------------------------------

export default function S1CascadePage() {
  const [stateInput, setStateInput] = useState<string>(STATE_PRESETS[0]?.state ?? '');
  const [stateMode, setStateMode] = useState<'text' | 'json'>('text');
  const [stateJsonError, setStateJsonError] = useState<string | null>(null);
  const [selectedPackIds, setSelectedPackIds] = useState<ReadonlyArray<string>>(['poker']);
  const [questionsJson, setQuestionsJson] = useState<string>(() =>
    JSON.stringify(QUESTION_PACKS.find((p) => p.id === 'poker')?.questions ?? {}, null, 2),
  );
  const [questionsError, setQuestionsError] = useState<string | null>(null);
  const [enginesEnabled, setEnginesEnabled] = useState<Set<EngineId>>(() => new Set<EngineId>(DEFAULT_ENGINES));
  const [escalationMode, setEscalationMode] = useState<EscalationMode>('unsettled_only');
  const [preferCloud, setPreferCloud] = useState<boolean>(false);
  const [minConfidence, setMinConfidence] = useState<string>('');
  const [teacherModel, setTeacherModel] = useState<string>('');
  const [probing, setProbing] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const [results, setResults] = useState<Record<string, EngineProbeResult>>({});
  const [lastRunAt, setLastRunAt] = useState<string | null>(null);
  const [showRaw, setShowRaw] = useState<boolean>(false);
  const [packsData, setPacksData] = useState<S1PacksResponse | null>(null);

  useEffect(() => {
    let cancelled = false;
    fetchJson<S1PacksResponse>('/api/sota/s1/packs', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: '{}',
      timeoutMs: 15_000,
    })
      .then((json) => {
        if (!cancelled && json?.status === 'SUCCESS') setPacksData(json);
      })
      .catch(() => {
        /* telemetria é best-effort */
      });
    return () => {
      cancelled = true;
    };
  }, []);

  const parsedQuestions = useMemo<QuestionsMap | null>(() => {
    try {
      const parsed = JSON.parse(questionsJson) as Record<string, QuestionSpec>;
      if (typeof parsed !== 'object' || parsed === null || Array.isArray(parsed)) return null;
      return parsed;
    } catch {
      return null;
    }
  }, [questionsJson]);

  const parsedState = useMemo<unknown>(() => {
    if (stateMode === 'text') return stateInput;
    try {
      const parsed = JSON.parse(stateInput) as unknown;
      setStateJsonError(null);
      return parsed;
    } catch {
      setStateJsonError('JSON de state inválido.');
      return null;
    }
  }, [stateInput, stateMode]);

  const activeEngines = useMemo<EngineId[]>(() => ENGINE_ORDER.filter((e) => enginesEnabled.has(e)), [enginesEnabled]);

  const applyStatePreset = useCallback((idx: number) => {
    const preset = STATE_PRESETS[idx];
    if (!preset) return;
    setStateInput(preset.state);
    setStateMode('text');
    setStateJsonError(null);
    setSelectedPackIds([preset.pack]);
    const pack = QUESTION_PACKS.find((p) => p.id === preset.pack);
    if (pack) setQuestionsJson(JSON.stringify(pack.questions, null, 2));
  }, []);

  const handlePacksChange = useCallback((packIds: string[], json: string) => {
    setSelectedPackIds(packIds);
    setQuestionsJson(json);
    setQuestionsError(null);
  }, []);

  const toggleEngine = useCallback((eid: EngineId) => {
    setEnginesEnabled((prev) => {
      const next = new Set(prev);
      if (next.has(eid)) next.delete(eid);
      else next.add(eid);
      return next;
    });
  }, []);

  const handleProbe = async () => {
    setProbing(true);
    setError(null);
    setQuestionsError(null);
    try {
      if (!parsedQuestions || Object.keys(parsedQuestions).length === 0) {
        setQuestionsError('Questions JSON inválido ou vazio.');
        return;
      }
      if (parsedState === null || (typeof parsedState === 'string' && parsedState.trim().length === 0)) {
        setError('State vazio ou JSON inválido.');
        return;
      }
      const body: Record<string, unknown> = {
        state: parsedState,
        questions: parsedQuestions,
        engines: activeEngines,
        prefer_cloud: preferCloud,
        escalation_mode: escalationMode,
      };
      const mc = minConfidence.trim();
      if (mc !== '') {
        const parsedMc = Number(mc);
        if (!Number.isFinite(parsedMc) || parsedMc < 0 || parsedMc > 1) {
          setError('min_confidence deve estar entre 0.0 e 1.0.');
          return;
        }
        body.min_confidence = parsedMc;
      }
      if (teacherModel.trim() !== '') body.teacher_model = teacherModel.trim();

      const json = await fetchJson<S1ProbeResponse>('/api/sota/s1/probe', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
        timeoutMs: 170_000,
      });
      if (!json || json.status === 'ERROR') {
        throw new Error(json?.error || 'Resposta inválida do probe S1.');
      }
      setResults(json.results ?? {});
      setLastRunAt(new Date().toLocaleTimeString('pt-BR'));
    } catch (err: unknown) {
      setError(formatProbeError(err));
    } finally {
      setProbing(false);
    }
  };

  const cascade = results['cascade'];
  const hasResults = Object.keys(results).length > 0;
  const canRun =
    !probing &&
    parsedState !== null &&
    !(typeof parsedState === 'string' && parsedState.trim().length === 0) &&
    parsedQuestions !== null &&
    activeEngines.length > 0;

  const goldDefaults = useMemo<Record<string, string>>(() => {
    const source = cascade?.ok ? cascade : Object.values(results).find((r) => r.ok);
    if (!source || !parsedQuestions) return {};
    const answers = engineAnswersOf(source);
    const defaults: Record<string, string> = {};
    for (const [qid, spec] of Object.entries(parsedQuestions)) {
      const value = goldDefaultFor(spec, answers[qid]);
      if (value !== undefined) defaults[qid] = value;
    }
    return defaults;
  }, [cascade, results, parsedQuestions]);

  const primaryPackId = selectedPackIds[0] ?? 'custom';
  const minConfidenceNumber = (() => {
    const trimmed = minConfidence.trim();
    if (trimmed === '') return null;
    const n = Number(trimmed);
    return Number.isFinite(n) && n >= 0 && n <= 1 ? n : null;
  })();

  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pb-24">
      <ContentPageHeader
        title="Cascata System-1"
        subtitle="Bancada de homologação A/B — Laya, VegaML, Decision 1, Qwen Teacher e Flash-Lite."
        category="Área Restrita Dev / Admin"
        icon="fa-microchip"
      />

      <TemploHubNavbar />

      <div className="sota-container relative z-10 -mt-8 space-y-8">
        <StatusStrip probing={probing} lastRunAt={lastRunAt} enginesEnabled={enginesEnabled} />
        <TelemetryStrip data={packsData} />

        <div className="grid grid-cols-1 gap-8 lg:grid-cols-12">
          {/* Coluna esquerda: input + configuração */}
          <div className="space-y-6 lg:col-span-5">
            <GlassPanel className="border-white/10 p-6">
              <h2 className="mb-4 flex items-center gap-2 text-base font-bold text-white">
                <i className="fa-solid fa-file-lines text-cyan-400" /> 1. State / Contexto
              </h2>
              <div className="mb-3">
                <label htmlFor="state-preset" className="text-text-muted mb-1 block font-mono text-xs">
                  Cenário:
                </label>
                <select
                  id="state-preset"
                  aria-label="Cenário"
                  className="text-text-bright w-full rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 text-xs focus:border-cyan-400 focus:outline-none"
                  onChange={(e) => applyStatePreset(Number(e.target.value))}
                >
                  {STATE_PRESETS.map((p, idx) => (
                    <option key={p.label} value={idx} className="bg-bg-elevated text-text-bright">
                      {p.label}
                    </option>
                  ))}
                </select>
              </div>
              <fieldset className="m-0 mb-2 flex min-w-0 gap-2 border-0 p-0" aria-label="Modo de entrada">
                {(['text', 'json'] as const).map((mode) => (
                  <button
                    key={mode}
                    type="button"
                    aria-pressed={stateMode === mode}
                    onClick={() => {
                      setStateMode(mode);
                      setStateJsonError(null);
                    }}
                    className={`rounded-lg border px-3 py-1 font-mono text-[11px] font-bold transition-all ${
                      stateMode === mode
                        ? 'border-cyan-400/50 bg-cyan-500/15 text-cyan-200'
                        : 'text-text-muted border-white/10 bg-white/5 hover:text-white'
                    }`}
                  >
                    {mode === 'text' ? 'Texto' : 'JSON'}
                  </button>
                ))}
              </fieldset>
              <textarea
                value={stateInput}
                onChange={(e) => setStateInput(e.target.value)}
                rows={5}
                placeholder={
                  stateMode === 'json'
                    ? '{"spot": "...", "meta": {...}} — objeto JSON enviado como state'
                    : 'Descreva o estado, spot, ticket ou tarefa...'
                }
                className="text-text-bright w-full rounded-lg border border-white/10 bg-black/40 p-3 font-mono text-sm leading-relaxed focus:border-cyan-400 focus:outline-none"
              />
              {stateJsonError && (
                <div className="mt-2 rounded border border-rose-500/40 bg-rose-950/40 p-2 font-mono text-[10px] text-rose-300">
                  {stateJsonError}
                </div>
              )}
              <div className="text-text-muted mt-1 text-right font-mono text-[10px]">{stateInput.length} chars</div>
            </GlassPanel>

            <GlassPanel className="border-white/10 p-6">
              <h2 className="mb-4 flex items-center gap-2 text-base font-bold text-white">
                <i className="fa-solid fa-list-check text-violet-400" /> 2. Questões Tipadas
              </h2>
              <QuestionBuilder
                packs={QUESTION_PACKS}
                selectedPackIds={selectedPackIds}
                questionsJson={questionsJson}
                onPacksChange={handlePacksChange}
                onJsonChange={(json) => {
                  setQuestionsJson(json);
                  setQuestionsError(null);
                }}
              />
              {questionsError && (
                <div className="mt-2 rounded border border-rose-500/40 bg-rose-950/40 p-2 font-mono text-[10px] text-rose-300">
                  {questionsError}
                </div>
              )}
              {parsedQuestions && (
                <div className="text-text-muted mt-1 font-mono text-[10px]">
                  {Object.keys(parsedQuestions).length} questions ·{' '}
                  {Object.values(parsedQuestions)
                    .map((q) => q.type)
                    .join(', ')}
                </div>
              )}
            </GlassPanel>

            <GlassPanel className="border-white/10 p-6">
              <h2 className="mb-4 flex items-center gap-2 text-base font-bold text-white">
                <i className="fa-solid fa-sliders text-amber-400" /> 3. Motores & Parâmetros
              </h2>
              <div className="mb-4 grid grid-cols-1 gap-2">
                {ENGINE_ORDER.map((eid) => (
                  <label
                    key={eid}
                    className={`flex cursor-pointer items-center gap-3 rounded-lg border p-3 transition-all ${
                      enginesEnabled.has(eid) ? 'border-white/20 bg-white/10' : 'border-white/5 bg-white/2 opacity-50'
                    }`}
                  >
                    <input
                      type="checkbox"
                      checked={enginesEnabled.has(eid)}
                      onChange={() => toggleEngine(eid)}
                      className="h-4 w-4 accent-cyan-400"
                    />
                    <span className="text-sm font-bold text-white">{ENGINE_META[eid].label}</span>
                  </label>
                ))}
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label htmlFor="min-conf" className="text-text-muted mb-1 block font-mono text-xs">
                    min_confidence (vazio = default)
                  </label>
                  <input
                    id="min-conf"
                    type="number"
                    step="0.05"
                    min="0"
                    max="1"
                    value={minConfidence}
                    onChange={(e) => setMinConfidence(e.target.value)}
                    placeholder="0.55"
                    className="text-text-bright w-full rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 font-mono text-xs focus:border-cyan-400 focus:outline-none"
                  />
                </div>
                <div>
                  <label htmlFor="teacher-model" className="text-text-muted mb-1 block font-mono text-xs">
                    teacher_model (opcional)
                  </label>
                  <input
                    id="teacher-model"
                    type="text"
                    value={teacherModel}
                    onChange={(e) => setTeacherModel(e.target.value)}
                    placeholder="auto (qwen2.5-coder:7b)"
                    className="text-text-bright focus:border-accent-indigo w-full rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 font-mono text-xs focus:outline-none"
                  />
                </div>
              </div>

              <div className="mt-4 grid grid-cols-2 gap-3">
                <div>
                  <label htmlFor="esc-mode" className="text-text-muted mb-1 block font-mono text-xs">
                    escalation_mode
                  </label>
                  <select
                    id="esc-mode"
                    value={escalationMode}
                    onChange={(e) => setEscalationMode(e.target.value as EscalationMode)}
                    className="text-text-bright w-full rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 text-xs focus:border-cyan-400 focus:outline-none"
                  >
                    <option value="unsettled_only" className="bg-bg-elevated text-text-bright">
                      unsettled_only (parcial)
                    </option>
                    <option value="all" className="bg-bg-elevated text-text-bright">
                      all (todas as questões)
                    </option>
                  </select>
                </div>
                <label className="text-text-muted mt-5 flex cursor-pointer items-center gap-2 font-mono text-xs">
                  <input
                    type="checkbox"
                    checked={preferCloud}
                    onChange={(e) => setPreferCloud(e.target.checked)}
                    className="h-4 w-4 accent-blue-400"
                  />
                  <span>prefer_cloud</span>
                </label>
              </div>

              <div className="mt-5 flex items-center justify-between border-t border-white/10 pt-4">
                <div className="text-text-muted font-mono text-xs">
                  Endpoint: <code className="text-cyan-300">/api/v1/s1/probe</code>
                </div>
                <SotaButton onClick={handleProbe} disabled={!canRun} className="px-6 py-2">
                  {probing ? (
                    <>
                      <i className="fa-solid fa-circle-notch fa-spin mr-2" /> Sondando...
                    </>
                  ) : (
                    <>
                      <i className="fa-solid fa-play mr-2" /> Executar Probe
                    </>
                  )}
                </SotaButton>
              </div>

              {error && (
                <div className="mt-4 rounded-lg border border-rose-500/40 bg-rose-950/40 p-3 text-xs text-rose-300">
                  <i className="fa-solid fa-triangle-exclamation mr-1.5" />
                  {error}
                </div>
              )}
            </GlassPanel>
          </div>

          {/* Coluna direita: resultados */}
          <div className="space-y-6 lg:col-span-7">
            {/* Status dos engines */}
            <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 xl:grid-cols-3">
              {activeEngines.map((eid) => (
                <EngineCard key={eid} engineId={eid} result={results[eid]} probing={probing} />
              ))}
            </div>

            {hasResults && cascade && (
              <>
                <GlassPanel className="overflow-hidden border-white/10 p-4">
                  <CascadeStepper cascade={cascade} />
                </GlassPanel>
                <CascadeDetailCard cascade={cascade} questions={parsedQuestions ?? {}} />
              </>
            )}

            {hasResults && parsedQuestions && (
              <GlassPanel className="border-white/10 p-6">
                <div className="mb-4 flex items-center justify-between">
                  <h3 className="flex items-center gap-2 text-base font-bold text-white">
                    <i className="fa-solid fa-code-compare text-emerald-400" /> Matriz de Consenso
                  </h3>
                  <span className="text-text-muted font-mono text-[10px]">verde = todos os engines concordam</span>
                </div>
                <ComparisonMatrix questions={parsedQuestions} results={results} activeEngines={activeEngines} />
              </GlassPanel>
            )}

            {parsedQuestions && Object.keys(parsedQuestions).length > 0 && (
              <BatchRunnerPanel
                questions={parsedQuestions}
                presets={STATE_PRESETS}
                packId={primaryPackId}
                escalationMode={escalationMode}
                preferCloud={preferCloud}
                minConfidence={minConfidenceNumber}
              />
            )}

            {parsedQuestions && Object.keys(parsedQuestions).length > 0 && (
              <GoldLabelPanel
                questions={parsedQuestions}
                defaults={goldDefaults}
                packId={primaryPackId}
                state={parsedState ?? stateInput}
                disabledReason={null}
              />
            )}

            {hasResults && (
              <GlassPanel className="border-white/10 p-4">
                <button
                  type="button"
                  onClick={() => setShowRaw((v) => !v)}
                  className="flex w-full items-center justify-between text-sm font-bold text-white"
                >
                  <span className="flex items-center gap-2">
                    <i className="fa-solid fa-code text-amber-400" /> Resposta Bruta (JSON)
                  </span>
                  <i className={`fa-solid ${showRaw ? 'fa-chevron-up' : 'fa-chevron-down'} text-xs text-white/50`} />
                </button>
                {showRaw && (
                  <pre className="text-text-muted mt-3 max-h-96 overflow-auto rounded bg-black/60 p-3 font-mono text-[10px] leading-relaxed">
                    {JSON.stringify(results, null, 2)}
                  </pre>
                )}
              </GlassPanel>
            )}

            {!hasResults && !probing && (
              <GlassPanel className="flex min-h-90 flex-col items-center justify-center border-dashed border-white/10 p-12 text-center">
                <i className="fa-solid fa-tower-broadcast mb-4 text-4xl text-white/20" />
                <h3 className="mb-2 text-base font-bold text-white">Pronto para o Probe S1</h3>
                <p className="text-text-muted mb-6 max-w-md text-xs leading-relaxed">
                  Configure state + questions, escolha os motores e clique em <strong>Executar Probe</strong> para
                  comparar cascata, tiers isolados, teacher local e flash-lite no mesmo input.
                </p>
                <SotaButton onClick={handleProbe} disabled={!canRun} className="px-6 py-2">
                  <i className="fa-solid fa-play mr-2" /> Testar com Cenário Padrão
                </SotaButton>
              </GlassPanel>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
