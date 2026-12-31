'use client';

/**
 * IDENTITY: Copiloto B2B de Variancia, Bankroll & Late-Reg (H9)
 * PATH: src/components/analytics/B2bVarianceCopilot.tsx
 * ROLE: Opera 100% Zero-PII e client-side (sem exigir Prisma ou sessao ativa) em /templo/analytics.
 *       Conecta CSV PT4/HM3/SharkScope aos presets calibrados do Sprint 2 (h=174.89 / 106.08),
 *       bandas Q10/Q50/Q90 (bootstrap estacionario local ou ponte opcional TimesFM 2.5 Apache 2.0),
 *       calculador conservativo H9 de late registration e exportacao PDF/JSON mensal.
 */

import React, { useMemo, useState } from 'react';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import {
  DEMO_B2B_STABLE_CSV,
  MTT_CALIBRATED_PRESETS,
  computeCalibratedDriftAndPower,
  evaluateConservativeLateRegH9,
  parseB2bTournamentCsv,
  type B2bForecastBackend,
  type B2bHorizonBand,
  type B2bPlayerReportRow,
  type B2bTrafficLight,
} from '@/lib/b2bCopilotEngine';
import { fetchTimesFMForecast } from '@/lib/timesfm-client';

const TRAFFIC_LIGHT_META: Readonly<Record<B2bTrafficLight, { label: string; className: string }>> = {
  VARIANCE_COMPATIBLE: {
    label: 'VARIANCE_COMPATIBLE',
    className: 'border-emerald-400/40 bg-emerald-950/70 text-emerald-200',
  },
  WATCH_DOWNSWING: {
    label: 'WATCH_DOWNSWING',
    className: 'border-amber-400/40 bg-amber-950/50 text-amber-200',
  },
  INSUFFICIENT_SAMPLE: {
    label: 'INSUFFICIENT_SAMPLE',
    className: 'border-white/20 bg-slate-800/90 text-slate-200',
  },
  DRIFT_DETECTED: {
    label: 'DRIFT_DETECTED',
    className: 'border-rose-400/40 bg-rose-950/60 text-rose-200',
  },
};

function parseCsvNumbers(raw: string): number[] {
  return raw
    .split(/[\s,;]+/)
    .map((s) => Number(s.trim()))
    .filter((v) => Number.isFinite(v) && v >= 0);
}

export function B2bVarianceCopilot() {
  const [rawCsv, setRawCsv] = useState<string>('');
  const [ingestSource, setIngestSource] = useState<string>('');
  const [bankrollBi, setBankrollBi] = useState<number>(100);
  const [useKnownRoi, setUseKnownRoi] = useState<boolean>(false);
  const [expectedRoiPct, setExpectedRoiPct] = useState<number>(15);
  const [selectedPlayer, setSelectedPlayer] = useState<string>('ALL');

  const [timesfmOverride, setTimesfmOverride] = useState<{
    backend: B2bForecastBackend;
    cqrApplied: boolean;
    horizon50: B2bHorizonBand;
    statusMessage: string;
  } | null>(null);
  const [isQueryingTimesfm, setIsQueryingTimesfm] = useState<boolean>(false);
  const [exportStatus, setExportStatus] = useState<string | null>(null);
  const [isExportingPdf, setIsExportingPdf] = useState<boolean>(false);

  // Calculador Conservativo H9 (fields pequenos)
  const [h9StacksRaw, setH9StacksRaw] = useState<string>('5000, 3000, 2000');
  const [h9PayoutsRaw, setH9PayoutsRaw] = useState<string>('500, 300, 200');
  const [h9EntrantStack, setH9EntrantStack] = useState<number>(1500);
  const [h9NetContribution, setH9NetContribution] = useState<number>(100);
  const [h9HasRake, setH9HasRake] = useState<boolean>(false);
  const [h9HasBounty, setH9HasBounty] = useState<boolean>(false);
  const [h9HasOverlay, setH9HasOverlay] = useState<boolean>(false);
  const [h9LargeField, setH9LargeField] = useState<boolean>(false);

  const ingest = useMemo(() => (ingestSource.trim() ? parseB2bTournamentCsv(ingestSource) : null), [ingestSource]);

  const effectiveExpectedRoi = useKnownRoi ? expectedRoiPct : null;
  const activePreset = useKnownRoi
    ? MTT_CALIBRATED_PRESETS.known_expected_roi
    : MTT_CALIBRATED_PRESETS.baseline_window;

  const playerReports: B2bPlayerReportRow[] = useMemo(() => {
    if (!ingest || ingest.mixedCurrencyDetected || ingest.rowsValid === 0) return [];
    return ingest.playerLabels.map((label) => ({
      playerLabel: label,
      analysis: computeCalibratedDriftAndPower(
        ingest.rows.filter((r) => r.playerLabel === label),
        { expectedRoiPct: effectiveExpectedRoi, bankrollBi },
      ),
    }));
  }, [ingest, effectiveExpectedRoi, bankrollBi]);

  const activeRows = useMemo(() => {
    if (!ingest || ingest.mixedCurrencyDetected || ingest.rowsValid === 0) return [];
    return selectedPlayer === 'ALL'
      ? ingest.rows
      : ingest.rows.filter((r) => r.playerLabel === selectedPlayer);
  }, [ingest, selectedPlayer]);

  const activeAnalysis = useMemo(() => {
    if (activeRows.length === 0) return null;
    return computeCalibratedDriftAndPower(activeRows, {
      expectedRoiPct: effectiveExpectedRoi,
      bankrollBi,
    });
  }, [activeRows, effectiveExpectedRoi, bankrollBi]);

  const h9Result = useMemo(
    () =>
      evaluateConservativeLateRegH9({
        incumbentStacks: parseCsvNumbers(h9StacksRaw),
        payoutsBefore: parseCsvNumbers(h9PayoutsRaw),
        entrantStack: h9EntrantStack,
        netContribution: h9NetContribution,
        hasRake: h9HasRake,
        hasBounty: h9HasBounty,
        hasOverlay: h9HasOverlay,
        largeField: h9LargeField,
      }),
    [h9StacksRaw, h9PayoutsRaw, h9EntrantStack, h9NetContribution, h9HasRake, h9HasBounty, h9HasOverlay, h9LargeField],
  );

  let h9BadgeLabel = 'ENTRADAS INVÁLIDAS';
  if (!h9Result.outsideConservativeScope && h9Result.conserved) {
    h9BadgeLabel = `CONSERVADO (res=${h9Result.conservationResidual.toExponential(1)})`;
  } else if (h9Result.outsideConservativeScope) {
    h9BadgeLabel = 'FORA DA HIPÓTESE BASE H9';
  }

  const displayedBackend: B2bForecastBackend = timesfmOverride?.backend ?? activeAnalysis?.forecastBackend ?? 'stationary_bootstrap';
  const displayedCqr = timesfmOverride?.cqrApplied ?? activeAnalysis?.asymmetricCqrApplied ?? false;
  const displayedBands = useMemo(() => {
    if (!activeAnalysis) return [];
    if (!timesfmOverride) return activeAnalysis.bands;
    return activeAnalysis.bands.map((b) => (b.horizon === 50 ? timesfmOverride.horizon50 : b));
  }, [activeAnalysis, timesfmOverride]);

  const handleFileUpload = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;
    const text = await file.text();
    setIngestSource(text);
    setRawCsv('');
    setSelectedPlayer('ALL');
    setTimesfmOverride(null);
    setExportStatus(null);
  };

  const handleLoadDemo = () => {
    setIngestSource(DEMO_B2B_STABLE_CSV);
    setRawCsv('');
    setSelectedPlayer('ALL');
    setTimesfmOverride(null);
    setExportStatus(null);
  };

  const handleQueryTimesFm = async () => {
    if (activeRows.length < 8) return;
    setIsQueryingTimesfm(true);
    try {
      let cum = 0;
      const series = activeRows.map((r) => {
        cum += r.roi;
        return Number(cum.toFixed(4));
      });
      const resp = await fetchTimesFMForecast({
        series: series.slice(-256),
        horizon: 50,
        target_name: 'bankroll_cumulative_bi',
        preferred_model_key: 'timesfm-2.5-200m',
        mode: 'commercial_production',
      });
      const item = resp.results['bankroll_cumulative_bi'];
      if (!item || item.mean_prediction.length === 0) {
        throw new Error('Resposta TimesFM vazia.');
      }
      const weightsLoaded = Boolean(item.weights_loaded ?? resp.weights_loaded);
      const backend: B2bForecastBackend = weightsLoaded ? 'timesfm-weights' : 'analytic-linear-extrapolation';
      const last = series.at(-1) ?? 0;
      const h50 = {
        horizon: 50,
        q10Bi: Number(((item.quantile_10.at(-1) ?? last) - last).toFixed(2)),
        q50Bi: Number(((item.mean_prediction.at(-1) ?? last) - last).toFixed(2)),
        q90Bi: Number(((item.quantile_90.at(-1) ?? last) - last).toFixed(2)),
      };
      setTimesfmOverride({
        backend,
        cqrApplied: false,
        horizon50: h50,
        statusMessage: weightsLoaded
          ? 'TimesFM 2.5 Apache 2.0 (timesfm-weights) ativo para H=50.'
          : 'Backend respondeu sem pesos carregados (analytic-linear-extrapolation declarado explicitamente).',
      });
    } catch {
      setTimesfmOverride(null);
      setExportStatus('TimesFM 2.5 indisponível ou sem sessão — mantendo stationary_bootstrap local.');
    } finally {
      setIsQueryingTimesfm(false);
    }
  };

  const buildPdfPayload = () => {
    const currency = ingest?.currenciesFound[0] ?? 'USD';
    return {
      report_type: 'b2b_monthly' as const,
      currency,
      bankroll_bi: bankrollBi,
      forecast_backend: displayedBackend,
      nominal_coverage_pct: 80,
      asymmetric_cqr_applied: displayedCqr,
      cusum_threshold_h: activePreset.cusumThresholdH,
      cusum_slack_k: activePreset.cusumSlackK,
      players: playerReports.map((pr) => {
        const h250 = pr.analysis.bands.find((b) => b.horizon === 250) ?? pr.analysis.bands.at(-1);
        return {
          player_label: pr.playerLabel,
          n_tournaments: pr.analysis.nTotal,
          observed_roi_pct: pr.analysis.observedRoiPct,
          q10_bi: h250?.q10Bi ?? 0,
          q50_bi: h250?.q50Bi ?? 0,
          q90_bi: h250?.q90Bi ?? 0,
          risk_of_ruin_pct: pr.analysis.riskOfRuinPct,
          traffic_light: pr.analysis.trafficLight,
          cusum_stat: pr.analysis.maxCusumStat,
          cusum_threshold_h: pr.analysis.cusumThresholdH,
          max_drawdown_bi: pr.analysis.maxDrawdownBi,
          mde_80_pct_roi: pr.analysis.power.mde80PctRoi,
        };
      }),
    };
  };

  const handleExportJson = () => {
    if (!ingest || playerReports.length === 0) return;
    const payload = {
      ...buildPdfPayload(),
      zero_pii_verified: true,
      pii_tokens_redacted: ingest.piiTokensRedacted,
      timesfm_30_blocked: true,
      rows_read: ingest.rowsRead,
      rows_valid: ingest.rowsValid,
      malformed_rows: ingest.malformedRows,
    };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'relatorio_b2b_variancia_pmev.json';
    link.click();
    URL.revokeObjectURL(url);
    setExportStatus('JSON mensal Zero-PII exportado localmente.');
  };

  const handleExportPdf = async () => {
    if (playerReports.length === 0) return;
    setIsExportingPdf(true);
    setExportStatus(null);
    try {
      const response = await fetch('/api/sota/pmev-pdf', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(buildPdfPayload()),
      });
      if (!response.ok) {
        const err = (await response.json().catch(() => ({}))) as { error?: string };
        setExportStatus(err.error ?? 'Falha ao gerar PDF mensal B2B.');
        return;
      }
      const blob = await response.blob();
      const url = URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url;
      link.download = 'relatorio_b2b_variancia_pmev.pdf';
      link.click();
      URL.revokeObjectURL(url);
      setExportStatus('PDF mensal B2B (Zero-PII) gerado com sucesso.');
    } catch {
      setExportStatus('Erro de rede ao solicitar o PDF mensal B2B.');
    } finally {
      setIsExportingPdf(false);
    }
  };

  return (
    <section className="mt-10 space-y-6" aria-label="Copiloto B2B de Variância, Bankroll e Late-Reg">
      <GlassPanel className="space-y-5 p-6">
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div>
            <div className="flex flex-wrap items-center gap-2">
              <span className="inline-flex items-center gap-1.5 rounded-full border border-emerald-400/40 bg-emerald-950/70 px-3 py-1 font-mono text-[10px] font-bold tracking-wider text-emerald-200 uppercase">
                <i className="fa-solid fa-shield-halved" aria-hidden="true" />
                {' '}
                Zero-PII · Player_1..K
              </span>
              <span className="inline-flex items-center gap-1.5 rounded-full border border-white/15 bg-slate-800/90 px-3 py-1 font-mono text-[10px] font-bold tracking-wider text-slate-200 uppercase">
                <i className="fa-solid fa-bolt" aria-hidden="true" />
                Preset Sprint 2: h={activePreset.cusumThresholdH.toFixed(2)} · k={activePreset.cusumSlackK.toFixed(2)} · cap=20 BI
              </span>
              <span className="inline-flex items-center gap-1.5 rounded-full border border-amber-400/35 bg-amber-950/50 px-3 py-1 font-mono text-[10px] font-bold tracking-wider text-amber-200 uppercase">
                TimesFM 3.0 bloqueado comercialmente
              </span>
            </div>
            <h2 className="mt-3 mb-0 text-lg font-black tracking-tight text-white uppercase sm:text-xl">
              Copiloto B2B: Variância, Drift &amp; Late-Reg (H9)
            </h2>
            <p className="text-text-muted mt-1 mb-0 text-xs">
              Funciona 100% no navegador sem exigir Prisma ou sessão ativa. Compatível com CSV PT4, HM3 e SharkScope.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            <label className="inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-xl border border-white/15 bg-slate-800/90 px-4 py-2 text-xs font-bold text-white uppercase hover:bg-slate-700/90">
              <i className="fa-solid fa-cloud-arrow-up" aria-hidden="true" />
              <span>Enviar CSV</span>
              <input type="file" accept=".csv,.txt" onChange={(e) => void handleFileUpload(e)} className="sr-only" />
            </label>
            <button
              type="button"
              onClick={handleLoadDemo}
              className="inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-xl border border-accent-indigo/50 bg-accent-indigo-surface px-4 py-2 text-xs font-bold text-white uppercase hover:brightness-110"
            >
              <i className="fa-solid fa-play" aria-hidden="true" />
              <span>Carregar CSV-Exemplo (3 Players)</span>
            </button>
          </div>
        </div>

        <div className="grid grid-cols-1 gap-4 lg:grid-cols-4">
          <div className="lg:col-span-2">
            <label htmlFor="b2b-csv-textarea" className="text-text-muted mb-1 block font-mono text-[10px] font-bold uppercase">
              Ou cole o CSV de torneios (date, player, buy_in, rake, prize, bounty, field_size)
            </label>
            <textarea
              id="b2b-csv-textarea"
              rows={3}
              value={rawCsv}
              onChange={(e) => {
                setRawCsv(e.target.value);
                setIngestSource(e.target.value);
                setTimesfmOverride(null);
              }}
              placeholder="date,player,buy_in,rake,prize,bounty,field_size,entries,currency"
              className="w-full rounded-xl border border-white/10 bg-slate-950/70 p-3 font-mono text-xs text-white placeholder:text-slate-500"
            />
          </div>

          <div className="space-y-3 rounded-xl border border-white/10 bg-slate-950/60 p-3">
            <label htmlFor="b2b-bankroll-input" className="text-text-muted block font-mono text-[10px] font-bold uppercase">
              Bankroll de Referência (BI)
            </label>
            <input
              id="b2b-bankroll-input"
              type="number"
              min={10}
              max={10000}
              value={bankrollBi}
              onChange={(e) => setBankrollBi(Math.max(10, Number(e.target.value) || 100))}
              className="w-full rounded-lg border border-white/15 bg-slate-900 px-3 py-2 font-mono text-xs text-white"
            />
          </div>

          <div className="space-y-2 rounded-xl border border-white/10 bg-slate-950/60 p-3">
            <span className="text-text-muted block font-mono text-[10px] font-bold uppercase">Modo Calibrado Sprint 2</span>
            <label className="flex cursor-pointer items-center gap-2 text-xs text-white">
              <input
                type="checkbox"
                checked={useKnownRoi}
                onChange={(e) => setUseKnownRoi(e.target.checked)}
              />
              <span>ROI esperado conhecido (h=174.89)</span>
            </label>
            {useKnownRoi && (
              <input
                type="number"
                aria-label="ROI esperado em percentual"
                value={expectedRoiPct}
                onChange={(e) => setExpectedRoiPct(Number(e.target.value) || 0)}
                className="w-full rounded-lg border border-white/15 bg-slate-900 px-3 py-1.5 font-mono text-xs text-white"
              />
            )}
          </div>
        </div>

        {ingest && (
          <div className="space-y-3">
            <div className="flex flex-wrap items-center gap-3 font-mono text-xs text-slate-300">
              <span>Lidas: <strong className="text-white">{ingest.rowsRead}</strong></span>
              <span>Válidas: <strong className="text-emerald-200">{ingest.rowsValid}</strong></span>
              <span>Malformadas: <strong className={ingest.malformedRows > 0 ? 'text-amber-200' : 'text-white'}>{ingest.malformedRows}</strong></span>
              <span>Moedas: <strong className="text-white">{ingest.currenciesFound.join(', ') || '—'}</strong></span>
              <span>Nomes anonimizados localmente: <strong className="text-emerald-200">{ingest.piiTokensRedacted}</strong></span>
            </div>

            {ingest.mixedCurrencyDetected && (
              <div role="alert" className="rounded-xl border border-rose-400/40 bg-rose-950/60 p-3 text-xs text-rose-100">
                <i className="fa-solid fa-triangle-exclamation mr-2" aria-hidden="true" />
                Moeda mista detectada ({ingest.currenciesFound.join(', ')}). Agregação bloqueada em modo fail-closed.
              </div>
            )}

            {!ingest.mixedCurrencyDetected && ingest.playerLabels.length > 0 && (
              <fieldset
                className="m-0 flex min-w-0 flex-wrap items-center gap-2 border-0 p-0"
                aria-label="Filtrar jogador anonimizado"
              >
                <button
                  type="button"
                  onClick={() => setSelectedPlayer('ALL')}
                  className={`min-h-11 cursor-pointer rounded-full border px-3.5 py-1.5 font-mono text-[11px] font-bold uppercase ${
                    selectedPlayer === 'ALL'
                      ? 'border-accent-indigo bg-accent-indigo-surface text-white'
                      : 'border-white/15 bg-slate-900/70 text-slate-300'
                  }`}
                >
                  Stable ({ingest.rowsValid})
                </button>
                {ingest.playerLabels.map((label) => (
                  <button
                    key={label}
                    type="button"
                    onClick={() => setSelectedPlayer(label)}
                    className={`min-h-11 cursor-pointer rounded-full border px-3.5 py-1.5 font-mono text-[11px] font-bold ${
                      selectedPlayer === label
                        ? 'border-accent-indigo bg-accent-indigo-surface text-white'
                        : 'border-white/15 bg-slate-900/70 text-slate-300'
                    }`}
                  >
                    {label}
                  </button>
                ))}
              </fieldset>
            )}
          </div>
        )}
      </GlassPanel>

      {activeAnalysis && ingest && !ingest.mixedCurrencyDetected && (
        <>
          <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
            {/* Semáforo Downswing vs Drift Real */}
            <GlassPanel className="space-y-4 p-6">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <h3 className="m-0 text-sm font-black tracking-wider text-white uppercase">
                  Semáforo Downswing vs. Drift Real
                </h3>
                <span className={`rounded-full border px-3 py-1 font-mono text-[10px] font-bold ${TRAFFIC_LIGHT_META[activeAnalysis.trafficLight].className}`}>
                  {TRAFFIC_LIGHT_META[activeAnalysis.trafficLight].label}
                </span>
              </div>

              <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
                <KpiBox label="N Torneios" value={String(activeAnalysis.nTotal)} />
                <KpiBox label="ROI Obs." value={`${activeAnalysis.observedRoiPct.toFixed(1)}%`} />
                <KpiBox label="CUSUM / h" value={`${activeAnalysis.maxCusumStat.toFixed(1)} / ${activeAnalysis.cusumThresholdH.toFixed(2)}`} />
                <KpiBox label="Max DD" value={`${activeAnalysis.maxDrawdownBi.toFixed(1)} BI`} />
              </div>

              <p className="m-0 text-xs text-slate-300">{activeAnalysis.note}</p>

              <div className="rounded-xl border border-amber-400/25 bg-amber-950/40 p-3 font-mono text-[11px] text-amber-100">
                <i className="fa-solid fa-circle-info mr-1.5" aria-hidden="true" />
                <strong>PowerAssessment (α=5%):</strong> MDE 80% ={' '}
                {activeAnalysis.power.mde80PctRoi !== null ? `${activeAnalysis.power.mde80PctRoi.toFixed(1)}%` : 'N/A'} ·
                Poder -5pp: {(activeAnalysis.power.powerDrop5pp * 100).toFixed(1)}% ·
                -10pp: {(activeAnalysis.power.powerDrop10pp * 100).toFixed(1)}% ·
                -20pp: {(activeAnalysis.power.powerDrop20pp * 100).toFixed(1)}%
              </div>
            </GlassPanel>

            {/* Bandas de Variancia Q10 / Q50 / Q90 */}
            <GlassPanel className="space-y-4 p-6">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <h3 className="m-0 text-sm font-black tracking-wider text-white uppercase">
                  Bandas de Variância (Q10 / Q50 / Q90)
                </h3>
                <button
                  type="button"
                  disabled={isQueryingTimesfm}
                  onClick={() => void handleQueryTimesFm()}
                  className="inline-flex min-h-11 cursor-pointer items-center gap-1.5 rounded-xl border border-white/15 bg-slate-800/90 px-3 py-1.5 font-mono text-[10px] font-bold text-white uppercase hover:bg-slate-700/90 disabled:opacity-60"
                >
                  <i className="fa-solid fa-chart-column" aria-hidden="true" />
                  <span>{isQueryingTimesfm ? 'Consultando...' : 'Consultar TimesFM 2.5 (Apache 2.0)'}</span>
                </button>
              </div>

              <div className="flex flex-wrap items-center gap-2 font-mono text-[10px] text-slate-300">
                <span className="rounded-full border border-white/15 bg-slate-800/90 px-2.5 py-0.5 text-white">
                  Backend: <strong>{displayedBackend}</strong>
                </span>
                <span className="rounded-full border border-white/15 bg-slate-800/90 px-2.5 py-0.5">
                  Cobertura nominal: {activeAnalysis.nominalCoveragePct}%
                </span>
                <span className="rounded-full border border-white/15 bg-slate-800/90 px-2.5 py-0.5">
                  CQR assimétrico: {displayedCqr ? 'Sim' : 'Não (bootstrap local)'}
                </span>
                <span className="rounded-full border border-white/15 bg-slate-800/90 px-2.5 py-0.5">
                  RoR ({bankrollBi} BI): {activeAnalysis.riskOfRuinPct.toFixed(1)}%
                </span>
              </div>

              {timesfmOverride && (
                <p className="m-0 font-mono text-[11px] text-emerald-200">{timesfmOverride.statusMessage}</p>
              )}

              <div className="grid grid-cols-1 gap-3 sm:grid-cols-3">
                {displayedBands.map((b) => (
                  <div key={b.horizon} className="rounded-xl border border-white/10 bg-slate-950/70 p-3 font-mono text-xs">
                    <div className="text-[10px] text-slate-400 uppercase">Horizonte +{b.horizon} MTTs</div>
                    <div className="mt-1 flex justify-between text-rose-200"><span>Q10</span><span>{b.q10Bi.toFixed(1)} BI</span></div>
                    <div className="flex justify-between text-white font-bold"><span>Q50</span><span>{b.q50Bi.toFixed(1)} BI</span></div>
                    <div className="flex justify-between text-emerald-200"><span>Q90</span><span>{b.q90Bi.toFixed(1)} BI</span></div>
                  </div>
                ))}
              </div>
            </GlassPanel>
          </div>

          {/* Relatório Mensal B2B Anonimizado */}
          <GlassPanel className="space-y-4 p-6">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <h3 className="m-0 text-sm font-black tracking-wider text-white uppercase">
                  Relatório Mensal B2B (Player_1..K)
                </h3>
                <p className="text-text-muted m-0 text-xs">
                  Nomes reais nunca entram na tabela, no JSON nem no PDF enviado para `/api/sota/pmev-pdf`.
                </p>
              </div>
              <div className="flex flex-wrap items-center gap-2">
                <button
                  type="button"
                  onClick={handleExportJson}
                  className="inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-xl border border-white/15 bg-slate-800/90 px-4 py-2 text-xs font-bold text-white uppercase hover:bg-slate-700/90"
                >
                  <i className="fa-solid fa-file-code" aria-hidden="true" />
                  <span>Exportar JSON B2B</span>
                </button>
                <button
                  type="button"
                  disabled={isExportingPdf}
                  onClick={() => void handleExportPdf()}
                  className="inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-xl border border-accent-indigo/50 bg-accent-indigo-surface px-4 py-2 text-xs font-bold text-white uppercase hover:brightness-110 disabled:opacity-60"
                >
                  <i className="fa-solid fa-file-pdf" aria-hidden="true" />
                  <span>{isExportingPdf ? 'Gerando PDF...' : 'Exportar Relatório PDF B2B'}</span>
                </button>
              </div>
            </div>

            {exportStatus && (
              <output className="m-0 block font-mono text-xs text-slate-300">{exportStatus}</output>
            )}

            <div className="overflow-x-auto">
              <table className="w-full min-w-170 text-left font-mono text-xs">
                <thead className="border-b border-white/10 text-[10px] text-slate-400 uppercase">
                  <tr>
                    <th className="py-2 pr-3">Jogador</th>
                    <th className="py-2 pr-3">N</th>
                    <th className="py-2 pr-3">ROI Obs.</th>
                    <th className="py-2 pr-3">Q10–Q90 (+250)</th>
                    <th className="py-2 pr-3">RoR ({bankrollBi} BI)</th>
                    <th className="py-2 pr-3">CUSUM / h</th>
                    <th className="py-2">Semáforo</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-white/5">
                  {playerReports.map((pr) => {
                    const h250 = pr.analysis.bands.find((b) => b.horizon === 250);
                    const badge = TRAFFIC_LIGHT_META[pr.analysis.trafficLight];
                    return (
                      <tr key={pr.playerLabel}>
                        <td className="py-2.5 pr-3 font-bold text-white">{pr.playerLabel}</td>
                        <td className="py-2.5 pr-3 text-slate-300">{pr.analysis.nTotal}</td>
                        <td className="py-2.5 pr-3 text-white">{pr.analysis.observedRoiPct.toFixed(1)}%</td>
                        <td className="py-2.5 pr-3 text-slate-300">
                          {h250 ? `${h250.q10Bi.toFixed(1)} a ${h250.q90Bi.toFixed(1)} BI` : '—'}
                        </td>
                        <td className="py-2.5 pr-3 text-slate-300">{pr.analysis.riskOfRuinPct.toFixed(1)}%</td>
                        <td className="py-2.5 pr-3 text-slate-300">
                          {pr.analysis.maxCusumStat.toFixed(1)} / {pr.analysis.cusumThresholdH.toFixed(2)}
                        </td>
                        <td className="py-2.5">
                          <span className={`inline-flex rounded-full border px-2.5 py-0.5 text-[10px] font-bold ${badge.className}`}>
                            {badge.label}
                          </span>
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </GlassPanel>
        </>
      )}

      {/* Calculador Conservativo de Late Registration (H9) */}
      <GlassPanel className="space-y-4 p-6">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <h3 className="m-0 text-sm font-black tracking-wider text-white uppercase">
              Calculador Conservativo de Late Registration (H9)
            </h3>
            <p className="text-text-muted m-0 text-xs">
              Identidade contábil exata de Malmuth-Harville (fields pequenos): sum(delta_incumbentes) + bônus_entrante = 0.
            </p>
          </div>
          <span
            className={`rounded-full border px-3 py-1 font-mono text-[10px] font-bold ${
              h9Result.conserved && !h9Result.outsideConservativeScope
                ? 'border-emerald-400/40 bg-emerald-950/70 text-emerald-200'
                : 'border-amber-400/40 bg-amber-950/50 text-amber-200'
            }`}
          >
            {h9BadgeLabel}
          </span>
        </div>

        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
          <label className="block text-[10px] font-mono text-slate-400 uppercase">
            Stacks Incumbentes{' '}
            <input
              type="text"
              value={h9StacksRaw}
              onChange={(e) => setH9StacksRaw(e.target.value)}
              className="mt-1 w-full rounded-lg border border-white/15 bg-slate-950/70 px-3 py-2 text-xs text-white"
            />
          </label>
          <label className="block text-[10px] font-mono text-slate-400 uppercase">
            Payouts Atuais{' '}
            <input
              type="text"
              value={h9PayoutsRaw}
              onChange={(e) => setH9PayoutsRaw(e.target.value)}
              className="mt-1 w-full rounded-lg border border-white/15 bg-slate-950/70 px-3 py-2 text-xs text-white"
            />
          </label>
          <label className="block text-[10px] font-mono text-slate-400 uppercase">
            Stack Entrante{' '}
            <input
              type="number"
              min={1}
              value={h9EntrantStack}
              onChange={(e) => setH9EntrantStack(Math.max(1, Number(e.target.value) || 1))}
              className="mt-1 w-full rounded-lg border border-white/15 bg-slate-950/70 px-3 py-2 text-xs text-white"
            />
          </label>
          <label className="block text-[10px] font-mono text-slate-400 uppercase">
            Contribuição Líquida ($){' '}
            <input
              type="number"
              min={0}
              value={h9NetContribution}
              onChange={(e) => setH9NetContribution(Math.max(0, Number(e.target.value) || 0))}
              className="mt-1 w-full rounded-lg border border-white/15 bg-slate-950/70 px-3 py-2 text-xs text-white"
            />
          </label>
        </div>

        <div className="flex flex-wrap gap-4 text-xs text-slate-200">
          <label className="flex cursor-pointer items-center gap-1.5">
            <input type="checkbox" checked={h9HasRake} onChange={(e) => setH9HasRake(e.target.checked)} />
            <span>Inclui rake</span>
          </label>
          <label className="flex cursor-pointer items-center gap-1.5">
            <input type="checkbox" checked={h9HasBounty} onChange={(e) => setH9HasBounty(e.target.checked)} />
            <span>Inclui bounty/PKO</span>
          </label>
          <label className="flex cursor-pointer items-center gap-1.5">
            <input type="checkbox" checked={h9HasOverlay} onChange={(e) => setH9HasOverlay(e.target.checked)} />
            <span>Overlay garantido</span>
          </label>
          <label className="flex cursor-pointer items-center gap-1.5">
            <input type="checkbox" checked={h9LargeField} onChange={(e) => setH9LargeField(e.target.checked)} />
            <span>Field grande (N&gt;10)</span>
          </label>
        </div>

        {h9Result.scopeWarnings.length > 0 && (
          <div role="alert" className="space-y-1 rounded-xl border border-amber-400/40 bg-amber-950/50 p-3 text-xs text-amber-100">
            {h9Result.scopeWarnings.map((w) => (
              <p key={w} className="m-0">
                <i className="fa-solid fa-triangle-exclamation mr-1.5" aria-hidden="true" />
                {w}
              </p>
            ))}
          </div>
        )}

        <div className="grid grid-cols-1 gap-3 sm:grid-cols-3 font-mono text-xs">
          <KpiBox label="Equity ICM Entrante" value={`$${h9Result.entrantEquity.toFixed(2)}`} />
          <KpiBox label="Bônus Líquido Entrante" value={`${h9Result.entrantBonus >= 0 ? '+' : ''}$${h9Result.entrantBonus.toFixed(2)}`} />
          <KpiBox
            label="Soma Delta Incumbentes"
            value={`${h9Result.incumbentDeltas.reduce((a, b) => a + b, 0).toFixed(2)}`}
          />
        </div>
      </GlassPanel>
    </section>
  );
}

function KpiBox({ label, value }: Readonly<{ label: string; value: string }>) {
  return (
    <div className="rounded-xl border border-white/10 bg-slate-950/70 p-3">
      <div className="font-mono text-[10px] text-slate-400 uppercase">{label}</div>
      <div className="mt-1 font-mono text-sm font-black text-white tabular-nums">{value}</div>
    </div>
  );
}
