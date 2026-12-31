'use client';

/**
 * IDENTITY: Orquestrador da UI do PMev Live Auditor MVP (Onda 2 - 3A)
 * PATH: frontend/src/components/simulator/LiveAuditorContent.tsx
 * ROLE: Upload drag-and-drop (PS / GG / HRC) + sessao-exemplo em 1 clique ->
 *       Top 10 vazamentos causais de PMev em < 60s com sanitizacao 100% local (Zero-PII).
 */

import { useCallback, useMemo, useRef, useState } from 'react';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { MAX_AUDITOR_FILE_BYTES } from '@/lib/hh-sanitizer';
import {
  ASSUMED_PAYOUT_PRESETS,
  buildAuditableJsonExport,
  DEMO_SYNTHETIC_SESSION_TEXT,
  runLiveAudit,
  type AssumedPayoutScenarioConfig,
  type AuditLeakSpot,
  type CausalAxis,
  type HeroAction,
  type LiveAuditReport,
} from '@/lib/liveAuditorEngine';
import { evaluateSocraticSpotClient, type SocraticEvaluationResult } from '@/lib/socraticSpotEngine';
import type { IcmRegimeSeal } from '@/lib/hh-sanitizer';

const EQUITY_SOURCE_META: Readonly<Record<AuditLeakSpot['equity_source'], string>> = {
  hrc_declared: 'HRC Declarada',
  deterministic_hand_model: 'Modelo 169-mãos (heurístico)',
  neutral_baseline: 'Baseline Neutro (sem cartas)',
};

const SEAL_BADGE_META: Readonly<Record<IcmRegimeSeal, { label: string; className: string }>> = {
  EXACT_ICM_STATE: {
    label: 'EXACT_ICM_STATE',
    className: 'border-accent-emerald/30 bg-emerald-950/70 text-accent-emerald-light',
  },
  EXACT_FIELD_CLUSTER_N10: {
    label: 'EXACT_FIELD_CLUSTER_N10 (N>10)',
    className: 'border-sky-400/30 bg-slate-800/90 text-sky-300',
  },
  ASSUMED_PAYOUT_SCENARIO: {
    label: 'ASSUMED_PAYOUT_SCENARIO (Assumido)',
    className: 'border-amber-400/40 bg-amber-950/70 text-amber-200',
  },
  PARTIAL_FIELD_ESTIMATE: {
    label: 'PARTIAL_FIELD_ESTIMATE',
    className: 'border-amber-400/30 bg-amber-950/60 text-amber-300',
  },
};

type AxisFilter = 'all' | CausalAxis;

const AXIS_META: Readonly<Record<CausalAxis, { label: string; shortLabel: string; colorClass: string; barClass: string }>> = {
  risk_advantage: {
    label: 'Risk Advantage / BF',
    shortLabel: 'Risk Adv',
    colorClass: 'text-accent-indigo-light border-accent-indigo/30 bg-accent-indigo/10',
    barClass: 'bg-accent-indigo',
  },
  rio_multiway: {
    label: 'RIO Multiway',
    shortLabel: 'RIO MW',
    colorClass: 'text-accent-rose-light border-accent-rose/30 bg-accent-rose/10',
    barClass: 'bg-accent-rose',
  },
  bounty_offset: {
    label: 'Bounty Offset (PKO)',
    shortLabel: 'Bounty PKO',
    colorClass: 'text-amber-300 border-amber-400/30 bg-amber-500/10',
    barClass: 'bg-amber-400',
  },
  edge_collapse: {
    label: 'Colapso de Edge / MDF',
    shortLabel: 'Edge / MDF',
    colorClass: 'text-accent-emerald-light border-accent-emerald/30 bg-accent-emerald/10',
    barClass: 'bg-accent-emerald',
  },
};

const OUT_OF_SCOPE_LABELS: Readonly<Record<string, string>> = {
  unsupported_mystery_bounty: 'Mystery Bounty',
  unsupported_bb_ante: 'BB-ante',
  unsupported_non_nlhe_mtt: 'Fora de NLHE MTT / Outlier',
};

const AXIS_ORDER: readonly CausalAxis[] = ['risk_advantage', 'rio_multiway', 'bounty_offset', 'edge_collapse'];

function triggerBlobDownload(content: string | Blob, filename: string, mimeType: string) {
  const blob = content instanceof Blob ? content : new Blob([content], { type: mimeType });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement('a');
  anchor.href = url;
  anchor.download = filename;
  document.body.appendChild(anchor);
  anchor.click();
  anchor.remove();
  URL.revokeObjectURL(url);
}

export function LiveAuditorContent() {
  const fileInputRef = useRef<HTMLInputElement | null>(null);
  const hrcInputRef = useRef<HTMLInputElement | null>(null);
  const [report, setReport] = useState<LiveAuditReport | null>(null);
  const [lastRawText, setLastRawText] = useState<string>('');
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [pdfStatus, setPdfStatus] = useState<string | null>(null);
  const [isDragging, setIsDragging] = useState(false);
  const [isExportingPdf, setIsExportingPdf] = useState(false);
  const [axisFilter, setAxisFilter] = useState<AxisFilter>('all');
  const [expandedIndex, setExpandedIndex] = useState<number | null>(null);
  const [socraticSpotIndex, setSocraticSpotIndex] = useState<number | null>(null);
  const [socraticChoice, setSocraticChoice] = useState<HeroAction>('FOLD');
  const [socraticRationale, setSocraticRationale] = useState('');
  const [socraticResult, setSocraticResult] = useState<SocraticEvaluationResult | null>(null);
  const [pastedText, setPastedText] = useState('');

  const executeAuditText = useCallback((rawText: string, assumedScenario?: AssumedPayoutScenarioConfig) => {
    setErrorMsg(null);
    setPdfStatus(null);
    try {
      const nextReport = runLiveAudit(rawText, assumedScenario ? { assumedScenario } : undefined);
      setLastRawText(rawText);
      setReport(nextReport);
      setAxisFilter('all');
      setExpandedIndex(nextReport.top_leaks[0]?.hand_index ?? null);
    } catch (err) {
      if (!assumedScenario) setReport(null);
      setErrorMsg(err instanceof Error ? err.message : 'Falha ao analisar o arquivo enviado.');
    }
  }, []);

  const handleHrcStructureFile = useCallback(
    async (event: React.ChangeEvent<HTMLInputElement>) => {
      const file = event.target.files?.[0];
      event.target.value = '';
      if (!file || !lastRawText) return;
      if (file.size > MAX_AUDITOR_FILE_BYTES) {
        setErrorMsg('Arquivo de estrutura HRC excede o limite máximo de 5 MB.');
        return;
      }
      const rawStructureJson = await file.text();
      executeAuditText(lastRawText, { kind: 'hrc-structure', rawStructureJson });
    },
    [executeAuditText, lastRawText],
  );

  const handleFile = useCallback(
    async (file: File) => {
      if (file.size > MAX_AUDITOR_FILE_BYTES) {
        setReport(null);
        setErrorMsg('Arquivo excede o limite máximo de 5 MB.');
        return;
      }
      const lowerName = file.name.toLowerCase();
      if (!lowerName.endsWith('.txt') && !lowerName.endsWith('.json')) {
        setReport(null);
        setErrorMsg('Formato não suportado: envie arquivos .txt (PokerStars/GGPoker/HRC) ou .json (HRC).');
        return;
      }
      const text = await file.text();
      executeAuditText(text);
    },
    [executeAuditText],
  );

  const handleDrop = useCallback(
    (event: React.DragEvent<HTMLDivElement>) => {
      event.preventDefault();
      setIsDragging(false);
      const file = event.dataTransfer.files[0];
      if (file) {
        void handleFile(file);
      }
    },
    [handleFile],
  );

  const handleFileChange = useCallback(
    (event: React.ChangeEvent<HTMLInputElement>) => {
      const file = event.target.files?.[0];
      if (file) {
        void handleFile(file);
      }
      event.target.value = '';
    },
    [handleFile],
  );

  const handleExportJson = useCallback(() => {
    if (!report) return;
    const json = buildAuditableJsonExport(report);
    triggerBlobDownload(json, `pmev-live-audit-${report.session_reproducibility_hash.slice(0, 12)}.json`, 'application/json');
  }, [report]);

  const handleExportPdf = useCallback(async () => {
    if (!report) return;
    setIsExportingPdf(true);
    setPdfStatus(null);
    try {
      const payload = {
        report_type: 'live_auditor',
        session_hash: report.session_reproducibility_hash,
        source_format: report.source_format === 'unknown' ? 'pokerstars' : report.source_format,
        funnel: {
          maos_lidas: report.funnel.maos_lidas,
          maos_sanitizadas: report.funnel.maos_sanitizadas,
          maos_icm_exato: report.funnel.maos_icm_exato,
          maos_icm_cluster_n10: report.funnel.maos_icm_cluster_n10,
          maos_cenario_assumido: report.funnel.maos_cenario_assumido,
          maos_excluidas_field_parcial: report.funnel.maos_excluidas_field_parcial,
          maos_excluidas_fora_escopo: report.funnel.maos_excluidas_fora_escopo,
          tempo_ms: report.funnel.tempo_ms,
        },
        total_ev_loss_t_dollars: report.total_ev_loss_t_dollars,
        total_ev_loss_pct_buyin: report.total_ev_loss_pct_buyin,
        top_leaks: report.top_leaks.map((spot) => ({
          hand_index: spot.hand_index,
          regime_seal: spot.regime_seal === 'PARTIAL_FIELD_ESTIMATE' ? 'ASSUMED_PAYOUT_SCENARIO' : spot.regime_seal,
          hero_position: spot.hero_position,
          hero_action: spot.hero_action,
          optimal_action: spot.optimal_action,
          primary_axis: spot.primary_axis,
          bubble_factor: spot.bubble_factor,
          hero_rp_pct: spot.hero_rp_pct,
          villain_rp_pct: spot.villain_rp_pct,
          ev_loss_t_dollars: spot.ev_loss_t_dollars,
          ev_loss_pct_buyin: spot.ev_loss_pct_buyin,
          hero_stack_bb: spot.hero_stack_bb,
          active_players_in_pot: spot.active_players_in_pot,
          seat_labels: spot.normalized_stacks.map((entry) => entry.seat_label),
          equity_source: spot.equity_source,
          fgs_applied: spot.fgs_applied,
          mdf_compression_pp: spot.mdf_compression_pp,
        })),
      };
      const resp = await fetch('/api/sota/pmev-pdf', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });
      if (!resp.ok) {
        const body = (await resp.json().catch(() => ({}))) as { error?: string };
        setPdfStatus(body.error ?? 'Não foi possível gerar o PDF neste momento.');
        return;
      }
      const blob = await resp.blob();
      triggerBlobDownload(blob, 'relatorio_pmev_live_auditor.pdf', 'application/pdf');
      setPdfStatus('PDF Zero-PII gerado e baixado com sucesso.');
    } catch {
      setPdfStatus('Falha de conexão ao gerar PDF. Use Exportar JSON (100% local) como alternativa.');
    } finally {
      setIsExportingPdf(false);
    }
  }, [report]);

  const filteredLeaks = useMemo<AuditLeakSpot[]>(() => {
    if (!report) return [];
    if (axisFilter === 'all') return report.top_leaks;
    return report.top_leaks.filter((spot) => spot.primary_axis === axisFilter);
  }, [report, axisFilter]);

  return (
    <main className="sota-container mt-8 space-y-10 pb-24">
      {/* 1. Upload Drag-and-Drop + Zero-PII Banner + Sessao Exemplo */}
      <section>
        <GlassPanel className="rounded-4xl border-accent-indigo/20 bg-linear-to-r from-slate-900/90 via-slate-950/95 to-slate-900/90 p-6 sm:p-8">
          <div className="mb-6 flex flex-wrap items-center justify-between gap-4">
            <div className="space-y-1">
              <div className="flex items-center gap-2 text-[0.65rem] font-mono font-black tracking-[0.25em] text-accent-emerald-light uppercase">
                <i className="fa-solid fa-shield-halved" aria-hidden="true" />
                <span>Sanitização Local Ativa · 0 nomes de jogadores enviados</span>
              </div>
              <h2 className="m-0 text-xl font-black text-white uppercase sm:text-2xl">
                Upload de Hand History ou HRC
              </h2>
              <p className="m-0 text-xs text-text-muted">
                Escopo: Texas Hold&apos;em No Limit MTT (PokerStars, GGPoker, HRC) · sem BB-ante nem Mystery Bounty · 100% no browser.
              </p>
            </div>

            <button
              type="button"
              onClick={() => executeAuditText(DEMO_SYNTHETIC_SESSION_TEXT)}
              className="inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-2xl border border-accent-indigo bg-accent-indigo-surface px-5 py-2.5 text-xs font-black tracking-wider text-white uppercase transition-all hover:brightness-110 active:scale-95"
            >
              <i className="fa-solid fa-bolt" aria-hidden="true" />
              <span>Testar Sessão-Exemplo (1 clique)</span>
            </button>
          </div>

          <div
            onDragOver={(e) => {
              e.preventDefault();
              setIsDragging(true);
            }}
            onDragLeave={() => setIsDragging(false)}
            onDrop={handleDrop}
            className={`flex flex-col items-center justify-center rounded-3xl border-2 border-dashed p-8 text-center transition-all ${
              isDragging
                ? 'border-accent-indigo bg-accent-indigo/10'
                : 'border-white/15 bg-white/5 hover:border-white/30'
            }`}
          >
            <i className="fa-solid fa-cloud-arrow-up mb-3 text-3xl text-accent-indigo-light" aria-hidden="true" />
            <p className="m-0 text-sm font-bold text-white">
              Arraste seu arquivo `.txt` ou `.json` aqui (máx. 5 MB / 2.000 mãos)
            </p>
            <p className="mt-1 mb-4 text-xs text-text-muted">
              Todos os nicks são substituídos em memória por `Hero` e `Villain_1..N` antes do cálculo.
            </p>
            <input
              ref={fileInputRef}
              type="file"
              accept=".txt,.json"
              aria-label="Enviar Hand History ou HRC"
              onChange={handleFileChange}
              className="sr-only"
            />
            <button
              type="button"
              onClick={() => fileInputRef.current?.click()}
              className="inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-2xl border border-white/15 bg-white/10 px-5 py-2 text-xs font-bold tracking-wider text-white uppercase hover:bg-white/15"
            >
              <i className="fa-solid fa-folder-open" aria-hidden="true" />
              <span>Selecionar Arquivo</span>
            </button>
          </div>

          <div className="mt-5 space-y-2">
            <label htmlFor="hh-paste-input" className="block text-[0.65rem] font-mono font-bold tracking-wider text-text-dim uppercase">
              Ou cole o texto HH / JSON HRC diretamente (processado localmente):
            </label>
            <div className="flex flex-col gap-2 sm:flex-row">
              <textarea
                id="hh-paste-input"
                value={pastedText}
                onChange={(e) => setPastedText(e.target.value)}
                rows={3}
                placeholder="Cole aqui uma ou mais mãos PokerStars, GGPoker ou spot JSON HRC..."
                className="w-full rounded-2xl border border-white/10 bg-slate-950/70 p-3 font-mono text-xs text-text-bright placeholder:text-text-dim focus:border-accent-indigo focus:outline-none"
              />
              <button
                type="button"
                onClick={() => executeAuditText(pastedText)}
                className="inline-flex min-h-11 shrink-0 cursor-pointer items-center justify-center gap-2 rounded-2xl border border-accent-emerald/40 bg-emerald-950/70 px-5 py-2 text-xs font-black tracking-wider text-accent-emerald-light uppercase hover:bg-emerald-900/70"
              >
                <i className="fa-solid fa-play" aria-hidden="true" />
                <span>Auditar</span>
              </button>
            </div>
          </div>

          {errorMsg && (
            <div
              role="alert"
              className="mt-4 flex items-center gap-2 rounded-2xl border border-accent-rose/40 bg-rose-950/70 px-4 py-3 text-xs font-bold text-accent-rose-light"
            >
              <i className="fa-solid fa-triangle-exclamation" aria-hidden="true" />
              <span>{errorMsg}</span>
            </div>
          )}
        </GlassPanel>
      </section>

      {/* 2. Funil de Elegibilidade + Regime ICM */}
      {report && (
        <>
          <section className="space-y-4">
            <div className="grid grid-cols-2 gap-3 md:grid-cols-3 lg:grid-cols-6">
              <MetricTile label="Mãos Lidas" value={String(report.funnel.maos_lidas)} />
              <MetricTile label="ICM Exato (N≤10)" value={String(report.funnel.maos_icm_exato)} accent="emerald" />
              {report.funnel.maos_icm_cluster_n10 > 0 ? (
                <MetricTile label="Cluster (N>10)" value={String(report.funnel.maos_icm_cluster_n10)} accent="indigo" />
              ) : (
                <MetricTile label="Sanitizadas" value={String(report.funnel.maos_sanitizadas)} accent="indigo" />
              )}
              {report.funnel.maos_cenario_assumido > 0 ? (
                <MetricTile label="Cenário Assumido" value={String(report.funnel.maos_cenario_assumido)} accent="amber" />
              ) : (
                <MetricTile label="Excluídas (Parcial)" value={String(report.funnel.maos_excluidas_field_parcial)} accent="amber" />
              )}
              <MetricTile
                label="Perda Top 10"
                value={`-${report.total_ev_loss_t_dollars.toFixed(2)} T$`}
                sub={`-${report.total_ev_loss_pct_buyin.toFixed(1)}% BI`}
                accent="rose"
              />
              <MetricTile
                label="Tempo"
                value={`${report.funnel.tempo_ms.toFixed(1)} ms`}
                sub={`#${report.session_reproducibility_hash.slice(0, 8)}`}
              />
            </div>

            {report.out_of_scope_notices.count > 0 && (
              <output
                className="flex items-start gap-3 rounded-2xl border border-rose-400/35 bg-rose-950/60 px-4 py-3 text-xs text-rose-100"
              >
                <i className="fa-solid fa-triangle-exclamation mt-0.5 text-rose-300" aria-hidden="true" />
                <div className="space-y-1">
                  <strong className="font-black uppercase">
                    {report.out_of_scope_notices.count} mão(s) bloqueada(s) fora do escopo NLHE MTT.
                  </strong>{' '}
                  <span>
                    {Object.entries(report.out_of_scope_notices.reasons)
                      .map(([k, v]) => `${OUT_OF_SCOPE_LABELS[k] ?? k}: ${v}`)
                      .join(' · ')}
                  </span>
                </div>
              </output>
            )}

            {(report.partial_field_notices.count > 0 || report.assumed_scenario_meta.active) && (
              <div className="space-y-3 rounded-2xl border border-amber-400/35 bg-amber-950/50 px-4 py-4 text-xs text-amber-100">
                <div className="flex items-start gap-3">
                  <i className="fa-solid fa-circle-info mt-0.5 text-amber-300" aria-hidden="true" />
                  <div className="space-y-1">
                    {report.assumed_scenario_meta.active ? (
                      <>
                        <strong className="font-black uppercase">
                          Cenário Assumido Ativo ({report.assumed_scenario_meta.label}) — não medido da HH.
                        </strong>{' '}
                        <span>
                          {report.funnel.maos_cenario_assumido} mão(s) exibida(s) sob selo ASSUMED_PAYOUT_SCENARIO
                          (excluídas: {report.partial_field_notices.count}). {report.assumed_scenario_meta.disclaimer}
                        </span>
                      </>
                    ) : (
                      <>
                        <strong className="font-black uppercase">
                          {report.partial_field_notices.count} mão(s) com selo PARTIAL_FIELD_ESTIMATE excluída(s) do ranking exato.
                        </strong>{' '}
                        <span>{report.partial_field_notices.note}</span>
                      </>
                    )}
                  </div>
                </div>

                {lastRawText && (
                  <div className="flex flex-wrap items-center gap-2 border-t border-amber-400/20 pt-3">
                    <span className="font-mono text-[0.65rem] font-bold tracking-wider text-amber-200 uppercase">
                      Simular parciais com:
                    </span>
                    {ASSUMED_PAYOUT_PRESETS.map((preset) => (
                      <button
                        key={preset.id}
                        type="button"
                        onClick={() => executeAuditText(lastRawText, { kind: 'preset', presetId: preset.id })}
                        className="min-h-11 cursor-pointer rounded-xl border border-amber-400/35 bg-amber-950/70 px-3 py-1.5 font-mono text-[0.65rem] font-bold text-amber-100 hover:bg-amber-900/70"
                      >
                        {preset.label}
                      </button>
                    ))}
                    <input
                      ref={hrcInputRef}
                      type="file"
                      accept=".json"
                      aria-label="Anexar Estrutura HRC JSON"
                      onChange={(e) => void handleHrcStructureFile(e)}
                      className="sr-only"
                    />
                    <button
                      type="button"
                      onClick={() => hrcInputRef.current?.click()}
                      className="inline-flex min-h-11 cursor-pointer items-center gap-1.5 rounded-xl border border-sky-400/35 bg-slate-800/90 px-3 py-1.5 font-mono text-[0.65rem] font-bold text-sky-200 hover:bg-slate-700/90"
                    >
                      <i className="fa-solid fa-file-lines" aria-hidden="true" />
                      <span>Anexar Estrutura HRC (.json)</span>
                    </button>
                    {report.assumed_scenario_meta.active && (
                      <button
                        type="button"
                        onClick={() => executeAuditText(lastRawText)}
                        className="min-h-11 cursor-pointer rounded-xl border border-white/20 bg-white/10 px-3 py-1.5 font-mono text-[0.65rem] font-bold text-white hover:bg-white/15"
                      >
                        Voltar ao Modo Estrito
                      </button>
                    )}
                  </div>
                )}
              </div>
            )}

            <div className="flex flex-wrap items-center justify-between gap-3">
              <div className="text-[0.7rem] font-mono text-text-muted">
                Tokens de nome anonimizados localmente:{' '}
                <strong className="text-white">{report.funnel.pii_tokens_redacted}</strong> · Formato:{' '}
                <strong className="text-white uppercase">{report.source_format}</strong> · SHA-256:{' '}
                <span className="text-accent-indigo-light">{report.session_reproducibility_hash.slice(0, 16)}</span>
              </div>

              <div className="flex flex-wrap items-center gap-2">
                <button
                  type="button"
                  onClick={handleExportJson}
                  className="inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-2xl border border-white/15 bg-white/5 px-4 py-2 text-xs font-bold tracking-wider text-white uppercase hover:bg-white/10"
                >
                  <i className="fa-solid fa-file-code" aria-hidden="true" />
                  <span>Exportar JSON Auditável</span>
                </button>
                <button
                  type="button"
                  disabled={isExportingPdf}
                  onClick={() => void handleExportPdf()}
                  className="inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-2xl border border-accent-indigo/50 bg-accent-indigo-surface px-4 py-2 text-xs font-bold tracking-wider text-white uppercase hover:brightness-110 disabled:opacity-60"
                >
                  <i className="fa-solid fa-file-pdf" aria-hidden="true" />
                  <span>{isExportingPdf ? 'Gerando PDF...' : 'Exportar Relatório PDF'}</span>
                </button>
              </div>
            </div>

            {pdfStatus && (
              <output className="m-0 block text-xs font-mono text-text-muted">{pdfStatus}</output>
            )}
          </section>

          {/* 3. Painel Top 10 Vazamentos */}
          <section className="space-y-5">
            <div className="flex flex-wrap items-center justify-between gap-4">
              <div>
                <h2 className="m-0 text-lg font-black tracking-tight text-white uppercase sm:text-xl">
                  Top 10 Vazamentos de PMev
                </h2>
                <p className="m-0 text-xs text-text-muted">
                  Ranqueados em EV perdido determinístico (T$ e % do buy-in) com selos epistêmicos segregados.
                </p>
              </div>

              <fieldset
                className="m-0 flex min-w-0 flex-wrap items-center gap-2 border-0 p-0"
                aria-label="Filtrar por eixo causal"
              >
                <FilterButton active={axisFilter === 'all'} onClick={() => setAxisFilter('all')}>
                  Todos ({report.top_leaks.length})
                </FilterButton>
                {AXIS_ORDER.map((axis) => {
                  const count = report.top_leaks.filter((s) => s.primary_axis === axis).length;
                  return (
                    <FilterButton key={axis} active={axisFilter === axis} onClick={() => setAxisFilter(axis)}>
                      {AXIS_META[axis].shortLabel} ({count})
                    </FilterButton>
                  );
                })}
              </fieldset>
            </div>

            {filteredLeaks.length === 0 ? (
              <GlassPanel className="rounded-3xl border-white/10 bg-slate-950/50 p-8 text-center text-sm text-text-muted">
                Nenhum vazamento neste filtro de eixo causal.
              </GlassPanel>
            ) : (
              <div className="space-y-3">
                {filteredLeaks.map((spot, rankIdx) => {
                  const isExpanded = expandedIndex === spot.hand_index;
                  const meta = AXIS_META[spot.primary_axis];
                  const sealBadge = SEAL_BADGE_META[spot.regime_seal];
                  return (
                    <GlassPanel
                      key={spot.hand_index}
                      className="overflow-hidden rounded-3xl border-white/10 bg-slate-950/70 transition-all hover:border-white/20"
                    >
                      <button
                        type="button"
                        aria-expanded={isExpanded}
                        onClick={() => setExpandedIndex(isExpanded ? null : spot.hand_index)}
                        className="flex min-h-11 w-full cursor-pointer flex-wrap items-center justify-between gap-4 p-5 text-left"
                      >
                        <div className="flex flex-wrap items-center gap-3">
                          <span className="inline-flex h-8 w-8 items-center justify-center rounded-xl bg-white/10 font-mono text-xs font-black text-white">
                            #{rankIdx + 1}
                          </span>
                          <div>
                            <div className="flex flex-wrap items-center gap-2">
                              <span className="font-mono text-xs font-black text-white">
                                Mão #{spot.hand_index} · {spot.hero_position} ({spot.hero_stack_bb.toFixed(1)} BB)
                              </span>
                              <span className={`rounded-full border px-2 py-0.5 font-mono text-[0.6rem] font-bold ${sealBadge.className}`}>
                                {sealBadge.label}
                              </span>
                              <span className={`rounded-full border px-2 py-0.5 font-mono text-[0.6rem] font-bold ${meta.colorClass}`}>
                                {meta.label}
                              </span>
                            </div>
                            <p className="mt-1 mb-0 text-xs text-text-muted">
                              Ação tomada: <strong className="text-white">{spot.hero_action}</strong> → Direção ótima:{' '}
                              <strong className="text-accent-emerald-light">{spot.optimal_action}</strong> · {spot.active_players_in_pot}p ({spot.street})
                            </p>
                          </div>
                        </div>

                        <div className="flex items-center gap-4">
                          <div className="text-right font-mono">
                            <div className="text-sm font-black text-accent-rose-light tabular-nums">
                              -{spot.ev_loss_t_dollars.toFixed(2)} T$
                            </div>
                            <div className="text-[0.65rem] text-text-dim tabular-nums">
                              -{spot.ev_loss_pct_buyin.toFixed(1)}% Buy-in
                            </div>
                          </div>
                          <i
                            className={`fa-solid ${isExpanded ? 'fa-chevron-up' : 'fa-chevron-down'} text-xs text-text-dim`}
                            aria-hidden="true"
                          />
                        </div>
                      </button>

                      {isExpanded && (
                        <div className="space-y-5 border-t border-white/10 bg-slate-900/50 p-5">
                          {/* Faixa A — Nucleo Exato */}
                          <div className="space-y-2 rounded-2xl border border-accent-emerald/25 bg-emerald-950/25 p-4">
                            <div className="flex flex-wrap items-center justify-between gap-2">
                              <span className="font-mono text-[0.65rem] font-black tracking-wider text-accent-emerald-light uppercase">
                                Núcleo Exato ({spot.icm_approximation === 'cluster_exact_n10' ? 'Cluster N>10' : 'Malmuth-Harville ICM'} · Janda-Vitoi)
                              </span>
                              <span className="font-mono text-[0.6rem] text-text-muted">
                                {spot.fgs_applied ? 'FGS d=1 Ativo (3–4p)' : 'FGS Inativo (N>4 ou HU)'}
                              </span>
                            </div>
                            <div className="grid grid-cols-2 gap-3 sm:grid-cols-4 lg:grid-cols-7">
                              <DetailCell label="ChipEV" value={`${spot.chip_ev_t_dollars.toFixed(2)} T$`} />
                              <DetailCell label="ICMev" value={`${spot.icm_ev_t_dollars.toFixed(2)} T$`} />
                              <DetailCell
                                label="FGS (d=1)"
                                value={spot.fgs_ev_t_dollars !== null ? `${spot.fgs_ev_t_dollars.toFixed(2)} T$` : 'N/A'}
                              />
                              <DetailCell label="Bubble Factor" value={spot.bubble_factor.toFixed(2)} />
                              <DetailCell label="RP Hero / Vilão" value={`${spot.hero_rp_pct.toFixed(1)}% / ${spot.villain_rp_pct.toFixed(1)}%`} />
                              <DetailCell label="ΔRP Risk Adv" value={`${spot.risk_advantage_pp >= 0 ? '+' : ''}${spot.risk_advantage_pp.toFixed(1)} p.p.`} />
                              <DetailCell label="MDF Chip → PMev" value={`${spot.mdf_chipev_pct.toFixed(0)}% → ${spot.mdf_pmev_pct.toFixed(0)}%`} />
                            </div>
                          </div>

                          {/* Faixa B — Triagem Deterministica */}
                          <div className="space-y-3 rounded-2xl border border-amber-400/20 bg-amber-950/20 p-4">
                            <div className="flex flex-wrap items-center justify-between gap-2">
                              <span className="font-mono text-[0.65rem] font-black tracking-wider text-amber-200 uppercase">
                                Triagem Determinística (Aproximação sem range completo do vilão)
                              </span>
                              <div className="flex flex-wrap items-center gap-1.5 font-mono text-[0.6rem]">
                                <span className="rounded-full border border-white/10 bg-white/5 px-2 py-0.5 text-text-bright">
                                  Eq: {EQUITY_SOURCE_META[spot.equity_source]} ({(spot.raw_equity * 100).toFixed(0)}% → {(spot.effective_equity * 100).toFixed(0)}%)
                                </span>
                                <span className="rounded-full border border-white/10 bg-white/5 px-2 py-0.5 text-text-muted">
                                  FE: Paramétrica (RP Vilão)
                                </span>
                                <span className="rounded-full border border-white/10 bg-white/5 px-2 py-0.5 text-text-muted">
                                  PMev Ref: {spot.pmev_t_dollars.toFixed(2)} T$
                                </span>
                              </div>
                            </div>
                            <p className="m-0 text-xs leading-relaxed text-text-bright">{spot.causal_explanation}</p>
                          </div>

                          <div className="space-y-2">
                            <div className="text-[0.65rem] font-mono font-bold tracking-wider text-text-dim uppercase">
                              Decomposição Causal nos 4 Eixos
                            </div>
                            <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">
                              {AXIS_ORDER.map((axis) => {
                                const pct = spot.axis_weights_pct[axis];
                                const loss = spot.axis_loss_t_dollars[axis];
                                return (
                                  <div key={axis} className="space-y-1 rounded-xl border border-white/5 bg-white/5 p-3">
                                    <div className="flex items-center justify-between text-[0.7rem] font-mono">
                                      <span className="text-text-muted">{AXIS_META[axis].label}</span>
                                      <span className="font-bold text-white tabular-nums">
                                        {pct.toFixed(1)}% (-{loss.toFixed(2)} T$)
                                      </span>
                                    </div>
                                    <div className="h-1.5 w-full overflow-hidden rounded-full bg-white/10">
                                      <div
                                        className={`h-full rounded-full ${AXIS_META[axis].barClass}`}
                                        style={{ width: `${Math.min(100, Math.max(0, pct))}%` }}
                                      />
                                    </div>
                                  </div>
                                );
                              })}
                            </div>
                          </div>

                          <div className="flex flex-wrap items-center gap-2 text-[0.7rem] font-mono text-text-muted">
                            <span className="text-text-dim uppercase">Stacks normalizados:</span>
                            {spot.normalized_stacks.map((entry) => (
                              <span
                                key={entry.seat_label}
                                className="rounded-lg border border-white/10 bg-white/5 px-2 py-0.5 text-white"
                              >
                                {entry.seat_label}: {entry.stack_bb.toFixed(1)} BB
                              </span>
                            ))}
                            {spot.board && (
                              <span className="rounded-lg border border-accent-indigo/30 bg-accent-indigo/10 px-2 py-0.5 text-accent-indigo-light">
                                Board: {spot.board}
                              </span>
                            )}
                          </div>

                          {/* Semente do Loop Socratico Verificado (Z3 + Gate Fail-Closed) */}
                          <div className="space-y-3 border-t border-white/10 pt-4">
                            <div className="flex flex-wrap items-center justify-between gap-2">
                              <button
                                type="button"
                                onClick={() => {
                                  if (socraticSpotIndex === spot.hand_index) {
                                    setSocraticSpotIndex(null);
                                    setSocraticResult(null);
                                  } else {
                                    setSocraticSpotIndex(spot.hand_index);
                                    setSocraticChoice('FOLD');
                                    setSocraticRationale('');
                                    setSocraticResult(null);
                                  }
                                }}
                                className="inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-xl border border-accent-indigo/50 bg-accent-indigo-surface px-4 py-2 font-mono text-xs font-bold text-white uppercase hover:brightness-110"
                              >
                                <i className="fa-solid fa-bolt" aria-hidden="true" />
                                <span>Treinar este spot (Modo Socrático)</span>
                              </button>
                              <span className="font-mono text-[0.65rem] text-text-dim">
                                Contrato Z3 (timeout 50ms) · Gate fail-closed · Zero matemática livre
                              </span>
                            </div>

                            {socraticSpotIndex === spot.hand_index && (
                              <div className="space-y-4 rounded-2xl border border-white/15 bg-slate-950/80 p-4">
                                {/* Etapa 1: Hipotese do Aluno (acao otima oculta ate submissao) */}
                                <div className="space-y-3">
                                  <div className="flex flex-wrap items-center justify-between gap-2">
                                    <span className="font-mono text-[0.65rem] font-black tracking-wider text-accent-indigo-light uppercase">
                                      Etapa 1 — Hipótese do Aluno (ação ótima oculta)
                                    </span>
                                    <span className="font-mono text-[0.6rem] text-slate-300">
                                      Mão #{spot.hand_index} · {spot.hero_position} · {spot.hero_stack_bb.toFixed(1)} BB · {spot.street} · [{spot.regime_seal}]
                                    </span>
                                  </div>

                                  <div className="flex flex-wrap gap-2" role="radiogroup" aria-label="Escolha sua hipótese de ação">
                                    {(['FOLD', 'CALL', 'RAISE_SHOVE'] as const).map((action) => (
                                      <button
                                        key={action}
                                        type="button"
                                        role="radio"
                                        aria-checked={socraticChoice === action}
                                        onClick={() => setSocraticChoice(action)}
                                        className={`min-h-11 cursor-pointer rounded-xl border px-4 py-2 font-mono text-xs font-bold uppercase ${
                                          socraticChoice === action
                                            ? 'border-accent-indigo bg-accent-indigo-surface text-white'
                                            : 'border-white/15 bg-slate-900/70 text-slate-300'
                                        }`}
                                      >
                                        {action}
                                      </button>
                                    ))}
                                  </div>

                                  <input
                                    type="text"
                                    value={socraticRationale}
                                    onChange={(e) => setSocraticRationale(e.target.value)}
                                    aria-label="Justificativa curta do aluno"
                                    placeholder="Justificativa curta (opcional, ex.: pressão ICM / risco de eliminação)"
                                    className="w-full rounded-xl border border-white/15 bg-slate-900/70 px-3 py-2 font-mono text-xs text-white placeholder:text-slate-500"
                                  />

                                  <button
                                    type="button"
                                    onClick={() =>
                                      setSocraticResult(
                                        evaluateSocraticSpotClient(spot, socraticChoice, socraticRationale),
                                      )
                                    }
                                    className="inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-xl border border-emerald-400/40 bg-emerald-950/70 px-4 py-2 font-mono text-xs font-bold text-emerald-200 uppercase hover:brightness-110"
                                  >
                                    <i className="fa-solid fa-shield-halved" aria-hidden="true" />
                                    <span>Verificar Hipótese (Contrato Z3)</span>
                                  </button>
                                </div>

                                {socraticResult && (
                                  <div className="space-y-3 border-t border-white/10 pt-3">
                                    {/* Etapa 2: Prova Formal Z3 */}
                                    <div className="flex flex-wrap items-center justify-between gap-2">
                                      <span className="font-mono text-[0.65rem] font-black tracking-wider text-white uppercase">
                                        Etapa 2 — Prova Formal dos Invariantes (Z3)
                                      </span>
                                      <span
                                        className={`rounded-full border px-2.5 py-0.5 font-mono text-[0.65rem] font-bold ${
                                          socraticResult.z3ContractStatus === 'SAT'
                                            ? 'border-emerald-400/40 bg-emerald-950/70 text-emerald-200'
                                            : 'border-rose-400/40 bg-rose-950/60 text-rose-200'
                                        }`}
                                      >
                                        {socraticResult.z3ContractStatus}
                                      </span>
                                    </div>

                                    <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">
                                      {socraticResult.clauses.map((clause) => (
                                        <div
                                          key={clause.clauseId}
                                          className="rounded-xl border border-white/10 bg-slate-900/70 p-2.5 font-mono text-[0.65rem]"
                                        >
                                          <div className={clause.passed ? 'font-bold text-emerald-200' : 'font-bold text-rose-200'}>
                                            {clause.passed ? 'SAT' : 'UNSAT'} · {clause.label}
                                          </div>
                                          <div className="mt-0.5 text-slate-400">{clause.detail}</div>
                                        </div>
                                      ))}
                                    </div>

                                    {/* Etapa 3: Gate Fail-Closed + Mediacao Ancorada */}
                                    <div
                                      className={`space-y-2 rounded-xl border p-3 ${
                                        socraticResult.abstained
                                          ? 'border-rose-400/40 bg-rose-950/60 text-rose-100'
                                          : 'border-emerald-400/30 bg-emerald-950/40 text-emerald-100'
                                      }`}
                                    >
                                      <div className="flex flex-wrap items-center justify-between gap-2 font-mono text-[0.65rem] font-bold uppercase">
                                        <span>Etapa 3 — Mediação Ancorada ({socraticResult.mediationMode})</span>
                                        <span>Zero matemática livre · Fallback determinístico estruturado</span>
                                      </div>
                                      <p className="m-0 text-xs font-bold">{socraticResult.headline}</p>
                                      <p className="m-0 text-xs text-slate-200">
                                        Pergunta socrática: {socraticResult.guidingQuestion}
                                      </p>
                                      <div className="font-mono text-[0.65rem] text-slate-300">
                                        Sua hipótese: <strong className="text-white">{socraticResult.studentAction}</strong> · Direção ótima do solver:{' '}
                                        <strong className="text-emerald-200">{socraticResult.optimalAction}</strong> · BF:{' '}
                                        <strong className="text-white">{spot.bubble_factor.toFixed(2)}</strong> · ΔRP:{' '}
                                        <strong className="text-white">{spot.risk_advantage_pp.toFixed(1)} p.p.</strong>
                                      </div>
                                    </div>
                                  </div>
                                )}
                              </div>
                            )}
                          </div>
                        </div>
                      )}
                    </GlassPanel>
                  );
                })}
              </div>
            )}
          </section>
        </>
      )}
    </main>
  );
}

function MetricTile({
  label,
  value,
  sub,
  accent,
}: Readonly<{ label: string; value: string; sub?: string; accent?: 'emerald' | 'indigo' | 'amber' | 'rose' }>) {
  let colorClass = 'text-white';
  if (accent === 'emerald') colorClass = 'text-accent-emerald-light';
  else if (accent === 'indigo') colorClass = 'text-accent-indigo-light';
  else if (accent === 'amber') colorClass = 'text-amber-300';
  else if (accent === 'rose') colorClass = 'text-accent-rose-light';

  return (
    <div className="rounded-2xl border border-white/10 bg-slate-950/70 p-4">
      <div className="text-[0.6rem] font-mono font-bold tracking-wider text-text-dim uppercase">{label}</div>
      <div className={`mt-1 font-mono text-lg font-black tabular-nums ${colorClass}`}>{value}</div>
      {sub && <div className="mt-0.5 font-mono text-[0.65rem] text-text-muted tabular-nums">{sub}</div>}
    </div>
  );
}

function DetailCell({ label, value }: Readonly<{ label: string; value: string }>) {
  return (
    <div className="rounded-xl border border-white/5 bg-white/5 p-2.5">
      <div className="text-[0.6rem] font-mono text-text-dim uppercase">{label}</div>
      <div className="mt-0.5 font-mono text-xs font-bold text-white tabular-nums">{value}</div>
    </div>
  );
}

function FilterButton({
  active,
  onClick,
  children,
}: Readonly<{ active: boolean; onClick: () => void; children: React.ReactNode }>) {
  return (
    <button
      type="button"
      onClick={onClick}
      className={`min-h-11 cursor-pointer rounded-full border px-3.5 py-1.5 text-[0.65rem] font-mono font-bold uppercase transition-all ${
        active
          ? 'border-accent-indigo bg-accent-indigo-surface text-white'
          : 'border-white/10 bg-white/5 text-text-muted hover:bg-white/10 hover:text-white'
      }`}
    >
      {children}
    </button>
  );
}
