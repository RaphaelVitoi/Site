'use client';

import Link from 'next/link';
import { useMemo, useState } from 'react';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { ROUTES } from '@/constants/routes';
import type { BenchmarkHubPayload } from '@/lib/pmev-benchmark-hub';

type Locale = 'pt' | 'en';
type HypothesisFilter = 'all' | 'implemented' | 'enunciated';

const COPY = {
  pt: {
    localeLabel: 'Idioma do Paper Vivo',
    heroNotice:
      'Separação estrita entre evidência fechada em dataset real (15.459 estados ICM × ChipEV), matriz paramétrica de sensibilidade (PMev 3.2) e o ledger das 12 hipóteses falsificáveis H1–H12.',
    exportJson: 'Exportar JSON',
    exportCsv: 'Exportar CSV',
    statsReal: 'Estados Reais (ICM × ChipEV)',
    statsRegimes: 'Cenários de Sensibilidade',
    statsHypotheses: 'Hipóteses H1–H12',
    statsReproducible: 'H1–H12 Reproduzíveis',
    digestLabel: 'Digest SHA-256 da amostra',
    sensitivityTitle: 'I. Matriz Paramétrica de Sensibilidade (PMev vs. ICMev)',
    sensitivitySub:
      'Filtre por profundidade de stack, posição e regime estrutural para comparar Pot Odds, equidade requerida ICMev e PMev.',
    stackFilter: 'Stack (BB)',
    posFilter: 'Posição',
    regimeFilter: 'Regime',
    allLabel: 'Todos',
    colStack: 'Stack',
    colBf: 'BF',
    colPos: 'Posição',
    colBlinds: 'Blinds (min)',
    colPotOdds: 'Pot Odds',
    colIcm: 'ICMev Req',
    colPmev: 'PMev Req',
    colDelta: 'Δ Equidade',
    colRegime: 'Regime',
    hypTitle: 'II. Ledger Mestre de Hipóteses Falsificáveis (H1–H12)',
    hypSub:
      'Implementar uma fórmula em Python não muda `estado_evidencia`. Apenas confrontos reproduzíveis fora da amostra elevam o status.',
    hypAll: 'Todas (12)',
    hypImpl: 'Com módulo Python',
    hypEnunc: 'Apenas enunciadas',
    baselineLbl: 'Baseline',
    falsifLbl: 'Critério de Falsificação',
    whereLbl: 'Módulo / Local',
    bridgesTitle: 'III. Curvas Reais & Execução em Borda',
    bridgeRealTitle: 'O ICM contra a mesa real (15.459 estados)',
    bridgeRealDesc: 'Gráficos de calibração ITM/vitória, Brier Score e amostra estratificada de PokerStars.',
    bridgeCanonTitle: 'Laboratório Canônico & Heatmap PMev 13×13',
    bridgeCanonDesc: 'Calcule AKQ, Clairvoyance, Janda MDF e delta de combos em tempo real.',
    bridgeArchTitle: 'Arquitetura em 6 Camadas (SSOT)',
    bridgeArchDesc: 'Leia o tratado completo de topologia científica e contrato das hipóteses.',
    frontierTitle: 'IV. Motores de Fronteira PMev v2/v3 & Paridade de API',
    frontierSub: 'Inventário vivo extraído do SSOT engine_capabilities.json com rotas REST e crosscheck LP HiGHS.',
    frontierProbeBtn: 'Executar Sonda Portfolio + Crosscheck HiGHS',
    frontierSimLink: 'Abrir no Laboratório Canônico',
    frontierUpdatedLbl: 'Catálogo SSOT atualizado em',
    sealTitle: 'VI. Selo de Reprodutibilidade & Protocolo de Falsificação Externa',
    sealSub:
      'Todos os artefatos necessários para auditar, reproduzir e tentar falsificar o Paper Vivo fora da amostra.',
    sealBundleSha: 'SHA-256 do bundle (bundle_sha256)',
    sealDigest: 'Digest SHA-256 da amostra (digest_amostra)',
    sealSeed: 'Semente determinística (seed)',
    sealBootstrap: 'Bootstrap de confiança',
    sealBootstrapValue: (n: number) => `${n.toLocaleString('pt-BR')} reamostragens — bootstrap por torneio (nunca por mão)`,
    sealFunnelLbl: 'Funil HM2 auditado',
    sealFunnelValue: (scanned: number, withFinish: number, hands: number) =>
      `${scanned.toLocaleString('pt-BR')} torneios escaneados → ${withFinish.toLocaleString('pt-BR')} NLHE elegíveis com colocação final → ${hands.toLocaleString('pt-BR')} mãos correspondentes`,
    falsifyKitTitle: 'Protocolo de Tentativa de Falsificação Externa',
    falsifyStep1:
      'Baixe o pacote versionado (Exportar JSON / Exportar CSV) contendo bundle_sha256, digest_amostra, seed e unidade de bootstrap por torneio.',
    falsifyStep2:
      'Reproduza as métricas localmente com bootstrap agrupado por torneio (nunca por mão) e valide desenhos causais de intervenção única (H3/H4/H8) em POST /api/v1/pmev/falsify (mode: "controlled_experiment") e GET /api/v1/pmev/evidence.',
    falsifyStep3:
      'Submeta contraexemplos estruturados citando ID da hipótese (H1–H12), bucket de regime e critério de falsificação violado.',
    noEvidence: 'sem evidência',
    transcribed: 'transcrita (não reproduzível)',
    computational: 'computacional (in silico)',
    reproducible: 'reproduzível',
    colabTitle: 'V-B. Benchmark Cego Multi-Modelo (LLMs vs. Oráculo Determinístico)',
    colabSub:
      'Execução verificada em hardware real com semente fixa e bootstrap de 2.000 reamostras. Rodadas futuras em escala maior (ex.: 72B-AWQ) serão empilhadas sem sobrescrever esta linha de base.',
    colabHardwarePrefix: 'Hardware real medido',
    colabJsonCardTitle: 'Sintaxe ≠ Conservação',
    colabJsonCardBody:
      'JSON válido em ambos os modelos nos 240 cenários de fronteira — mas ambos violam leis matemáticas de ICM/PMev.',
    colab14bCardTitle: 'Qwen2.5-14B-AWQ (Braço 2)',
    colab14bCardBody:
      'Inverte o sinal de Risk Advantage em 38.3% dos cenários (acurácia 47.9%), MAE % Pool 9.56% e erro de conservação $1.85.',
    colab7bCardTitle: 'Qwen2.5-7B-AWQ (Braço 2)',
    colab7bCardBody:
      'Colapso de conservação ($289.36) e escala (MAE % Pool 109.10%, inversão 27.9%) — prova empírica de que ICM/PMev exige solver determinístico.',
    colabArm2Title: 'Braço 2 — 240 Cenários de Fronteira PMev / ICM / Risk Advantage',
    colabArm1Title: 'Braço 1 — 48 Estados Reais Observados (Lugar Final Real)',
    colabPairedTitle: 'Nota pareada obrigatória (recorte n=30, n <= 4)',
    colabPairedPrefix: 'No mesmo subconjunto n=30 (n <= 4), Oracle_ICM =',
    colabPairedMid: 'e Oracle_FGS_d1 =',
    colabPairedDelta: '— Δ (FGS - ICM) =',
    colabPairedSuffix:
      '(IC 95% cruza zero: estatisticamente indistinguíveis). Não compare 12.0746 (n=30) diretamente contra 46.7371 (n=48).',
  },
  en: {
    localeLabel: 'Live Paper Language',
    heroNotice:
      'Strict epistemic separation between empirical tournament states (15,459 ICM vs ChipEV observations), parametric sensitivity matrix (PMev 3.2), and the H1–H12 falsifiable hypotheses ledger.',
    exportJson: 'Export JSON',
    exportCsv: 'Export CSV',
    statsReal: 'Real States (ICM × ChipEV)',
    statsRegimes: 'Sensitivity Scenarios',
    statsHypotheses: 'Hypotheses H1–H12',
    statsReproducible: 'Reproducible H1–H12',
    digestLabel: 'Sample SHA-256 Digest',
    sensitivityTitle: 'I. Parametric Sensitivity Matrix (PMev vs. ICMev)',
    sensitivitySub:
      'Filter by stack depth, seat position, and structural regime to inspect Pot Odds, ICMev threshold, and PMev threshold.',
    stackFilter: 'Stack (BB)',
    posFilter: 'Position',
    regimeFilter: 'Regime',
    allLabel: 'All',
    colStack: 'Stack',
    colBf: 'BF',
    colPos: 'Position',
    colBlinds: 'Blinds (min)',
    colPotOdds: 'Pot Odds',
    colIcm: 'ICMev Req',
    colPmev: 'PMev Req',
    colDelta: 'Δ Equity',
    colRegime: 'Regime',
    hypTitle: 'II. Falsifiable Hypotheses Ledger (H1–H12)',
    hypSub:
      'Implementing a formula in Python does not upgrade `estado_evidencia`. Only reproducible out-of-sample tests change evidence status.',
    hypAll: 'All (12)',
    hypImpl: 'With Python module',
    hypEnunc: 'Enunciated only',
    baselineLbl: 'Baseline',
    falsifLbl: 'Falsification Criterion',
    whereLbl: 'Module / Target',
    bridgesTitle: 'III. Empirical Calibration Curves & Live Edge Execution',
    bridgeRealTitle: 'ICM vs Real Tournament Tables (15,459 states)',
    bridgeRealDesc: 'Calibration bins for ITM/win probabilities, Brier Score, and stratified PokerStars states.',
    bridgeCanonTitle: 'Canonical Lab & 13×13 PMev Heatmap',
    bridgeCanonDesc: 'Run Chen & Ankenman AKQ, Clairvoyance, Janda MDF, and combo delta matrices live.',
    bridgeArchTitle: '6-Layer Architecture Treatise (SSOT)',
    bridgeArchDesc: 'Read the complete topology and experimental contract directly from source.',
    frontierTitle: 'IV. PMev v2/v3 Frontier Engines & API Parity',
    frontierSub: 'Live SSOT inventory from engine_capabilities.json wired to REST endpoints and HiGHS LP crosscheck.',
    frontierProbeBtn: 'Run Portfolio Probe + HiGHS Crosscheck',
    frontierSimLink: 'Open in Canonical Lab',
    frontierUpdatedLbl: 'SSOT Catalog updated_at',
    sealTitle: 'VI. Reproducibility Seal & External Falsification Protocol',
    sealSub:
      'All artifacts required to independently audit, reproduce, and attempt to falsify the Live Paper out-of-sample.',
    sealBundleSha: 'Bundle SHA-256 (bundle_sha256)',
    sealDigest: 'Sample SHA-256 Digest (digest_amostra)',
    sealSeed: 'Deterministic seed',
    sealBootstrap: 'Confidence bootstrap',
    sealBootstrapValue: (n: number) => `${n.toLocaleString('en-US')} resamples — tournament-level bootstrap (never per hand)`,
    sealFunnelLbl: 'Audited HM2 funnel',
    sealFunnelValue: (scanned: number, withFinish: number, hands: number) =>
      `${scanned.toLocaleString('en-US')} scanned tournaments → ${withFinish.toLocaleString('en-US')} eligible NLHE with final finish → ${hands.toLocaleString('en-US')} matched hands`,
    falsifyKitTitle: 'External Falsification Attempt Protocol',
    falsifyStep1:
      'Download the versioned bundle (Export JSON / Export CSV) carrying bundle_sha256, digest_amostra, seed, and tournament-level bootstrap unit.',
    falsifyStep2:
      'Reproduce metrics locally using tournament-clustered bootstrap (never hand-level) and validate single-intervention causal designs (H3/H4/H8) via POST /api/v1/pmev/falsify (mode: "controlled_experiment") and GET /api/v1/pmev/evidence.',
    falsifyStep3:
      'Report structured counterexamples citing hypothesis ID (H1–H12), regime bucket, and the exact falsification criterion breached.',
    noEvidence: 'no evidence yet',
    transcribed: 'transcribed (non-reproducible)',
    computational: 'computational (in silico)',
    reproducible: 'reproducible',
    colabTitle: 'V-B. Blind Multi-Model Benchmark (LLMs vs. Deterministic Oracle)',
    colabSub:
      'Verified real-hardware run with fixed seed and 2,000 bootstrap resamples. Future larger-scale runs (e.g., 72B-AWQ) will be stacked without overwriting this baseline.',
    colabHardwarePrefix: 'Measured hardware',
    colabJsonCardTitle: 'Syntax ≠ Conservation',
    colabJsonCardBody:
      'Valid JSON from both models across all 240 frontier scenarios — yet both break core ICM/PMev mathematical invariants.',
    colab14bCardTitle: 'Qwen2.5-14B-AWQ (Arm 2)',
    colab14bCardBody:
      'Inverts the Risk Advantage sign in 38.3% of scenarios (accuracy 47.9%), MAE % Pool 9.56%, and conservation error $1.85.',
    colab7bCardTitle: 'Qwen2.5-7B-AWQ (Arm 2)',
    colab7bCardBody:
      'Conservation collapse ($289.36) and scale blow-up (MAE % Pool 109.10%, inversion 27.9%) — empirical proof that ICM/PMev requires a deterministic solver.',
    colabArm2Title: 'Arm 2 — 240 PMev / ICM / Risk Advantage Frontier Scenarios',
    colabArm1Title: 'Arm 1 — 48 Observed Real States (Actual Final Finish)',
    colabPairedTitle: 'Mandatory paired note (n=30 subset, n <= 4)',
    colabPairedPrefix: 'On the exact same n=30 subset (n <= 4), Oracle_ICM =',
    colabPairedMid: 'and Oracle_FGS_d1 =',
    colabPairedDelta: '— Δ (FGS - ICM) =',
    colabPairedSuffix:
      '(95% CI crosses zero: statistically indistinguishable). Do not compare 12.0746 (n=30) directly against 46.7371 (n=48).',
  },
} as const;

function downloadBlob(filename: string, content: string, mimeType: string) {
  const blob = new Blob([content], { type: mimeType });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  a.click();
  URL.revokeObjectURL(url);
}

function evidenceLabel(
  status: BenchmarkHubPayload['hypotheses'][number]['estado_evidencia'],
  t: (typeof COPY)[Locale],
): { text: string; toneClass: string } {
  if (status === 'evidencia_reproduzivel') {
    return { text: t.reproducible, toneClass: 'border-emerald-400/30 bg-emerald-500/15 text-emerald-200' };
  }
  if (status === 'evidencia_computacional') {
    return { text: t.computational, toneClass: 'border-sky-400/30 bg-sky-500/15 text-sky-200' };
  }
  if (status === 'evidencia_transcrita_nao_reproduzivel') {
    return { text: t.transcribed, toneClass: 'border-amber-400/30 bg-amber-500/15 text-amber-200' };
  }
  return { text: t.noEvidence, toneClass: 'border-white/10 bg-white/5 text-text-muted' };
}

export interface EstudoHrcBenchmark {
  source: string;
  scenarioName: string;
  stackBb: number;
  bubbleFactor: number;
  icmReqEquity: number;
  pmevReqEquity: number;
  deltaEquity: number;
  hrcEvBb: number;
  pmevEvBb: number;
  monteCarloRuns: number;
}

export function BenchmarkPmevContent({
  data,
  estudoHrc,
}: Readonly<{ data: BenchmarkHubPayload; estudoHrc?: EstudoHrcBenchmark | undefined }>) {
  const [locale, setLocale] = useState<Locale>('pt');
  const [stackFilter, setStackFilter] = useState<string>('all');
  const [posFilter, setPosFilter] = useState<string>('all');
  const [regimeFilter, setRegimeFilter] = useState<string>('all');
  const [hypFilter, setHypFilter] = useState<HypothesisFilter>('all');
  const [portfolioProbeMsg, setPortfolioProbeMsg] = useState<string | null>(null);

  const t = COPY[locale];

  const handleRunPortfolioProbe = async () => {
    try {
      const res = await fetch('/api/sota/canonical', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          solver: 'solver-portfolio',
          payload: {
            problem_class: 'zero_sum_equilibrium',
            crosscheck_payoff: [
              [1.5, 0.5],
              [0.5, 1.0],
            ],
          },
        }),
        cache: 'no-store',
      });
      const json = (await res.json().catch(() => null)) as {
        status?: string;
        selected_solver?: string;
        highs_crosscheck?: { game_value?: number };
        error?: string;
      } | null;
      if (res.ok && json?.status === 'SUCCESS') {
        const val = json.highs_crosscheck?.game_value;
        setPortfolioProbeMsg(
          `Backend OK · solver=${json.selected_solver ?? '-'} · HiGHS Nash=${val !== undefined ? Number(val).toFixed(6) : '-'}`,
        );
      } else {
        setPortfolioProbeMsg(
          res.status === 401
            ? 'HTTP 401 — faça login para sondar o backend Python em tempo real.'
            : json?.error || `HTTP ${res.status}`,
        );
      }
    } catch {
      setPortfolioProbeMsg('Gateway Nexus offline no momento.');
    }
  };

  const uniqueStacks = useMemo(
    () => Array.from(new Set(data.sensitivityRows.map((r) => r.stack_bb))).sort((a, b) => a - b),
    [data.sensitivityRows],
  );
  const uniquePositions = useMemo(
    () => Array.from(new Set(data.sensitivityRows.map((r) => r.position))).sort((a, b) => a.localeCompare(b)),
    [data.sensitivityRows],
  );
  const uniqueRegimes = useMemo(
    () => Array.from(new Set(data.sensitivityRows.map((r) => r.regime))).sort((a, b) => a.localeCompare(b)),
    [data.sensitivityRows],
  );

  const filteredRows = useMemo(
    () =>
      data.sensitivityRows.filter((row) => {
        if (stackFilter !== 'all' && String(row.stack_bb) !== stackFilter) return false;
        if (posFilter !== 'all' && row.position !== posFilter) return false;
        if (regimeFilter !== 'all' && row.regime !== regimeFilter) return false;
        return true;
      }),
    [data.sensitivityRows, stackFilter, posFilter, regimeFilter],
  );

  const filteredHypotheses = useMemo(
    () =>
      data.hypotheses.filter((h) => {
        if (hypFilter === 'implemented') return h.implementacoes.length > 0;
        if (hypFilter === 'enunciated') return h.implementacoes.length === 0;
        return true;
      }),
    [data.hypotheses, hypFilter],
  );

  const reproducibleCount = useMemo(
    () => data.hypotheses.filter((h) => h.estado_evidencia === 'evidencia_reproduzivel').length,
    [data.hypotheses],
  );
  const computationalCount = useMemo(
    () => data.hypotheses.filter((h) => h.estado_evidencia === 'evidencia_computacional').length,
    [data.hypotheses],
  );

  const handleExportJson = () => {
    const payload = {
      schema: data.realDatasetSummary.schema,
      sensitivity_version: data.sensitivityVersion,
      digest_amostra: data.realDatasetSummary.digestSha256,
      real_states_total: data.realDatasetSummary.totalStates,
      capabilities_updated_at: data.capabilitiesUpdatedAt,
      reproducibility_seal: data.reproducibilitySeal,
      frontier_engines: data.frontierEngines,
      colab_blind_benchmarks: data.colabBlindBenchmarks,
      filtered_sensitivity_rows: filteredRows,
      hypotheses: data.hypotheses,
    };
    downloadBlob('pmev-benchmark-public-v1.json', JSON.stringify(payload, null, 2), 'application/json');
  };

  const handleExportCsv = () => {
    const headers = [
      'stack_bb',
      'bubble_factor',
      'position',
      'time_to_blind_minutes',
      'pot_odds',
      'icm_req_equity',
      'pmev_req_equity',
      'delta_equity',
      'regime',
    ];
    const lines = [
      headers.join(','),
      ...filteredRows.map((r) =>
        [
          r.stack_bb,
          r.bubble_factor,
          r.position,
          r.time_to_blind_minutes,
          r.pot_odds,
          r.icm_req_equity,
          r.pmev_req_equity,
          r.delta_equity,
          r.regime,
        ].join(','),
      ),
    ];
    downloadBlob('pmev-sensitivity-matrix.csv', lines.join('\n'), 'text/csv;charset=utf-8');
  };

  return (
    <div className="sota-container flex flex-col gap-12 py-10 md:py-16">
      {/* Controls & Epistemic Notice */}
      <GlassPanel className="border-l-accent-amber border-l-4 border-white/10 p-6">
        <div className="flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
          <div className="space-y-2">
            <div className="flex flex-wrap items-center gap-2 font-mono text-xs font-bold text-amber-200 uppercase">
              <i className="fa-solid fa-shield-halved text-xs" aria-hidden="true" />
              <span>
                {data.sensitivityVersion} · {data.realDatasetSummary.schema}
              </span>
            </div>
            <p className="text-text-muted m-0 max-w-3xl text-sm leading-relaxed">{t.heroNotice}</p>
            <p className="text-text-dim m-0 font-mono text-[11px]">
              {t.digestLabel}: <span className="text-white">{data.realDatasetSummary.digestSha256}</span>
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            <div className="flex items-center rounded-full border border-white/10 bg-slate-950/60 p-1">
              <button
                type="button"
                aria-pressed={locale === 'pt'}
                onClick={() => setLocale('pt')}
                className={`inline-flex min-h-11 items-center justify-center rounded-full px-3 py-1 font-mono text-xs font-bold uppercase transition-colors ${
                  locale === 'pt' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
                }`}
              >
                PT-BR
              </button>
              <button
                type="button"
                aria-pressed={locale === 'en'}
                onClick={() => setLocale('en')}
                className={`inline-flex min-h-11 min-w-11 items-center justify-center rounded-full px-3 py-1 font-mono text-xs font-bold uppercase transition-colors ${
                  locale === 'en' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
                }`}
              >
                EN
              </button>
            </div>

            <button
              type="button"
              onClick={handleExportJson}
              className="bg-accent-indigo-surface hover:bg-accent-indigo-surface-active inline-flex items-center gap-2 min-h-11 rounded-full border border-white/15 px-4 py-2 font-mono text-xs font-bold text-white uppercase transition-colors"
            >
              <i className="fa-solid fa-download text-[11px]" aria-hidden="true" />
              <span>{t.exportJson}</span>
            </button>
            <button
              type="button"
              onClick={handleExportCsv}
              className="inline-flex items-center gap-2 min-h-11 rounded-full border border-white/15 bg-white/5 px-4 py-2 font-mono text-xs font-bold text-white uppercase transition-colors hover:bg-white/10"
            >
              <i className="fa-solid fa-download text-[11px]" aria-hidden="true" />
              <span>{t.exportCsv}</span>
            </button>
          </div>
        </div>
      </GlassPanel>

      {/* Metrics Strip */}
      <section aria-label={t.statsReal}>
        <div className="grid grid-cols-2 gap-4 sm:grid-cols-4">
          <GlassPanel className="border-white/10 p-5">
            <span className="text-text-muted block font-mono text-[10px] uppercase">{t.statsReal}</span>
            <span className="mt-1 block text-2xl font-black text-white">
              {data.realDatasetSummary.totalStates.toLocaleString('pt-BR')}
            </span>
          </GlassPanel>
          <GlassPanel className="border-white/10 p-5">
            <span className="text-text-muted block font-mono text-[10px] uppercase">{t.statsRegimes}</span>
            <span className="mt-1 block text-2xl font-black text-white">{data.sensitivityRows.length}</span>
          </GlassPanel>
          <GlassPanel className="border-white/10 p-5">
            <span className="text-text-muted block font-mono text-[10px] uppercase">{t.statsHypotheses}</span>
            <span className="mt-1 block text-2xl font-black text-white">{data.hypotheses.length}</span>
          </GlassPanel>
          <GlassPanel className="border-white/10 p-5">
            <span className="text-text-muted block font-mono text-[10px] uppercase">{t.statsReproducible}</span>
            <span className="mt-1 block text-2xl font-black text-amber-200">
              {reproducibleCount} / {data.hypotheses.length}
            </span>
            <span className="text-text-muted mt-0.5 block font-mono text-[10px]">
              + {computationalCount} {t.computational}
            </span>
          </GlassPanel>
        </div>
      </section>

      {/* Section I: Sensitivity Matrix */}
      <section aria-label={t.sensitivityTitle} className="space-y-5">
        <div className="flex flex-col gap-4 border-b border-white/10 pb-4 md:flex-row md:items-end md:justify-between">
          <div>
            <h2 className="m-0 text-2xl font-black tracking-tight text-white uppercase">{t.sensitivityTitle}</h2>
            <p className="text-text-muted m-0 mt-1 text-sm">{t.sensitivitySub}</p>
          </div>

          <div className="flex flex-wrap gap-3 font-mono text-xs">
            <label className="flex flex-col gap-1">
              <span className="text-text-muted text-[10px] uppercase">{t.stackFilter}</span>
              <select
                value={stackFilter}
                onChange={(e) => setStackFilter(e.target.value)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-1.5 min-h-11 text-white"
              >
                <option value="all">{t.allLabel}</option>
                {uniqueStacks.map((s) => (
                  <option key={s} value={String(s)}>
                    {s} BB
                  </option>
                ))}
              </select>
            </label>

            <label className="flex flex-col gap-1">
              <span className="text-text-muted text-[10px] uppercase">{t.posFilter}</span>
              <select
                value={posFilter}
                onChange={(e) => setPosFilter(e.target.value)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-1.5 min-h-11 text-white"
              >
                <option value="all">{t.allLabel}</option>
                {uniquePositions.map((p) => (
                  <option key={p} value={p}>
                    {p}
                  </option>
                ))}
              </select>
            </label>

            <label className="flex flex-col gap-1">
              <span className="text-text-muted text-[10px] uppercase">{t.regimeFilter}</span>
              <select
                value={regimeFilter}
                onChange={(e) => setRegimeFilter(e.target.value)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-1.5 min-h-11 text-white"
              >
                <option value="all">{t.allLabel}</option>
                {uniqueRegimes.map((reg) => (
                  <option key={reg} value={reg}>
                    {reg}
                  </option>
                ))}
              </select>
            </label>
          </div>
        </div>

        <GlassPanel className="border-white/10 p-5">
          <div className="sota-scroll-inner overflow-x-auto">
            <table className="w-full border-collapse text-left font-mono text-xs">
              <thead>
                <tr className="text-text-muted border-b border-white/10 text-[10px] uppercase">
                  <th className="py-2 pr-3">{t.colStack}</th>
                  <th className="py-2 pr-3">{t.colBf}</th>
                  <th className="py-2 pr-3">{t.colPos}</th>
                  <th className="py-2 pr-3">{t.colBlinds}</th>
                  <th className="py-2 pr-3">{t.colPotOdds}</th>
                  <th className="py-2 pr-3">{t.colIcm}</th>
                  <th className="py-2 pr-3">{t.colPmev}</th>
                  <th className="py-2 pr-3">{t.colDelta}</th>
                  <th className="py-2">{t.colRegime}</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-white/5">
                {filteredRows.map((row) => {
                  const rowKey = `${row.stack_bb}-${row.bubble_factor}-${row.position}`;
                  const deltaPct = (row.delta_equity * 100).toFixed(2);
                  const deltaClass = row.delta_equity < 0 ? 'text-emerald-300' : 'text-amber-200';
                  return (
                    <tr key={rowKey} className="hover:bg-white/2">
                      <td className="py-2 pr-3 font-bold text-white">{row.stack_bb} BB</td>
                      <td className="text-text-muted py-2 pr-3">{row.bubble_factor.toFixed(1)}x</td>
                      <td className="py-2 pr-3 font-bold text-cyan-200">{row.position}</td>
                      <td className="text-text-muted py-2 pr-3">{row.time_to_blind_minutes}m</td>
                      <td className="text-text-muted py-2 pr-3">{(row.pot_odds * 100).toFixed(2)}%</td>
                      <td className="text-text-muted py-2 pr-3">{(row.icm_req_equity * 100).toFixed(2)}%</td>
                      <td className="py-2 pr-3 font-bold text-white">{(row.pmev_req_equity * 100).toFixed(2)}%</td>
                      <td className={`py-2 pr-3 font-bold ${deltaClass}`}>
                        {row.delta_equity > 0 ? `+${deltaPct}%` : `${deltaPct}%`}
                      </td>
                      <td className="text-text-dim py-2">{row.regime}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </GlassPanel>
      </section>

      {/* Section II: Hypotheses H1-H12 */}
      <section aria-label={t.hypTitle} className="space-y-5">
        <div className="flex flex-col gap-4 border-b border-white/10 pb-4 md:flex-row md:items-end md:justify-between">
          <div>
            <h2 className="m-0 text-2xl font-black tracking-tight text-white uppercase">{t.hypTitle}</h2>
            <p className="text-text-muted m-0 mt-1 text-sm">{t.hypSub}</p>
          </div>

          <div className="flex flex-wrap gap-2">
            {(
              [
                { id: 'all', label: t.hypAll },
                { id: 'implemented', label: t.hypImpl },
                { id: 'enunciated', label: t.hypEnunc },
              ] as const
            ).map((opt) => (
              <button
                key={opt.id}
                type="button"
                aria-pressed={hypFilter === opt.id}
                onClick={() => setHypFilter(opt.id)}
                className={`min-h-11 rounded-full border px-3.5 py-1.5 font-mono text-[11px] font-bold uppercase transition-colors ${
                  hypFilter === opt.id
                    ? 'border-accent-indigo/50 bg-accent-indigo-surface text-white'
                    : 'text-text-muted border-white/10 bg-white/5 hover:text-white'
                }`}
              >
                {opt.label}
              </button>
            ))}
          </div>
        </div>

        <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
          {filteredHypotheses.map((h) => {
            const evBadge = evidenceLabel(h.estado_evidencia, t);
            return (
              <GlassPanel key={h.id} className="flex flex-col justify-between border-white/10 p-5">
                <div className="space-y-3">
                  <div className="flex items-center justify-between gap-2">
                    <span className="border-accent-indigo/30 bg-accent-indigo-surface rounded-full border px-3 py-0.5 font-mono text-xs font-black text-white">
                      {h.id}
                    </span>
                    <span className={`rounded-full border px-2.5 py-0.5 font-mono text-[10px] ${evBadge.toneClass}`}>
                      {evBadge.text}
                    </span>
                  </div>

                  <h3 className="m-0 text-base font-black text-white">{h.enunciado}</h3>
                  <div className="text-text-muted space-y-1 font-mono text-xs">
                    <div>
                      <strong className="text-white">{t.baselineLbl}:</strong> {h.baseline}
                    </div>
                    <div>
                      <strong className="text-white">{t.falsifLbl}:</strong> {h.criterio_falsificacao}
                    </div>
                    <div>
                      <strong className="text-white">{t.whereLbl}:</strong> {h.onde_testar}
                    </div>
                  </div>
                </div>

                <p className="text-text-dim m-0 mt-4 border-t border-white/5 pt-3 text-xs leading-relaxed">{h.nota}</p>
              </GlassPanel>
            );
          })}
        </div>
      </section>

      {/* Section III: Bridges */}
      <section aria-label={t.bridgesTitle} className="space-y-4">
        <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">{t.bridgesTitle}</h2>
        <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
          <Link href={ROUTES.LIBRARY.ICM_MESA_REAL} className="group block">
            <GlassPanel className="hover:border-accent-indigo/40 flex h-full flex-col justify-between rounded-2xl border-white/10 p-5 transition-colors hover:bg-slate-900/60">
              <div>
                <h3 className="m-0 mb-2 text-sm font-black text-white uppercase">{t.bridgeRealTitle}</h3>
                <p className="text-text-muted m-0 text-xs leading-relaxed">{t.bridgeRealDesc}</p>
              </div>
              <span className="text-accent-indigo-light mt-4 inline-flex items-center gap-2 font-mono text-[11px] font-bold uppercase">
                <span>Abrir</span>
                <i className="fa-solid fa-arrow-right text-[10px]" aria-hidden="true" />
              </span>
            </GlassPanel>
          </Link>

          <Link href={ROUTES.SIMULADOR_CANONICO} className="group block">
            <GlassPanel className="hover:border-accent-indigo/40 flex h-full flex-col justify-between rounded-2xl border-white/10 p-5 transition-colors hover:bg-slate-900/60">
              <div>
                <h3 className="m-0 mb-2 text-sm font-black text-white uppercase">{t.bridgeCanonTitle}</h3>
                <p className="text-text-muted m-0 text-xs leading-relaxed">{t.bridgeCanonDesc}</p>
              </div>
              <span className="text-accent-indigo-light mt-4 inline-flex items-center gap-2 font-mono text-[11px] font-bold uppercase">
                <span>Abrir</span>
                <i className="fa-solid fa-arrow-right text-[10px]" aria-hidden="true" />
              </span>
            </GlassPanel>
          </Link>

          <Link href={`${ROUTES.ENCICLOPEDIA}/arquitetura-estrategica-arcabouco-pmev`} className="group block">
            <GlassPanel className="hover:border-accent-indigo/40 flex h-full flex-col justify-between rounded-2xl border-white/10 p-5 transition-colors hover:bg-slate-900/60">
              <div>
                <h3 className="m-0 mb-2 text-sm font-black text-white uppercase">{t.bridgeArchTitle}</h3>
                <p className="text-text-muted m-0 text-xs leading-relaxed">{t.bridgeArchDesc}</p>
              </div>
              <span className="text-accent-indigo-light mt-4 inline-flex items-center gap-2 font-mono text-[11px] font-bold uppercase">
                <span>Abrir</span>
                <i className="fa-solid fa-arrow-right text-[10px]" aria-hidden="true" />
              </span>
            </GlassPanel>
          </Link>
        </div>
      </section>

      {estudoHrc && (
        <section aria-label="Estudo HRC × PMev" className="space-y-4">
          <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">
            Estudo HRC × PMev <span className="text-text-muted text-sm">(banco de estudos)</span>
          </h2>
          <GlassPanel className="p-6">
            <p className="text-text-muted m-0 text-sm">
              Cenário persistido em `PmevBenchmarkStudy` —{' '}
              <strong className="text-white">{estudoHrc.scenarioName}</strong> (stack {estudoHrc.stackBb} BB, bubble
              factor {estudoHrc.bubbleFactor}), fonte: <span className="font-mono text-white">{estudoHrc.source}</span>,
              verificados com {estudoHrc.monteCarloRuns.toLocaleString('pt-BR')} rodadas Monte Carlo.
            </p>
            <div className="mt-4 grid grid-cols-2 gap-3 font-mono text-xs sm:grid-cols-4">
              <div className="rounded-xl border border-white/10 bg-slate-950/60 p-3">
                <span className="text-text-muted block text-[10px] uppercase">ICMev req</span>
                <span className="mt-1 block text-base font-black text-white">{estudoHrc.icmReqEquity.toFixed(4)}</span>
              </div>
              <div className="rounded-xl border border-white/10 bg-slate-950/60 p-3">
                <span className="text-text-muted block text-[10px] uppercase">PMev req</span>
                <span className="mt-1 block text-base font-black text-emerald-200">
                  {estudoHrc.pmevReqEquity.toFixed(4)}
                </span>
              </div>
              <div className="rounded-xl border border-white/10 bg-slate-950/60 p-3">
                <span className="text-text-muted block text-[10px] uppercase">Δ equidade (p.p.)</span>
                <span className="mt-1 block text-base font-black text-amber-200">
                  {(estudoHrc.deltaEquity * 100).toFixed(2)}
                </span>
              </div>
              <div className="rounded-xl border border-white/10 bg-slate-950/60 p-3">
                <span className="text-text-muted block text-[10px] uppercase">EV HRC → PMev (BB)</span>
                <span className="mt-1 block text-base font-black text-white">
                  {estudoHrc.hrcEvBb.toFixed(2)} → {estudoHrc.pmevEvBb.toFixed(2)}
                </span>
              </div>
            </div>
          </GlassPanel>
        </section>
      )}

      {/* Section IV: Frontier Engines & API Parity */}
      <section aria-label={t.frontierTitle} className="space-y-4">
        <div className="flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
          <div>
            <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">{t.frontierTitle}</h2>
            <p className="text-text-muted m-0 mt-1 text-sm">
              {t.frontierSub} ({t.frontierUpdatedLbl}:{' '}
              <span className="font-mono text-white">{data.capabilitiesUpdatedAt}</span> · {data.totalEnginesCount}{' '}
              engines)
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2">
            <button
              type="button"
              onClick={() => void handleRunPortfolioProbe()}
              className="bg-accent-indigo-surface rounded-full border border-white/15 px-4 py-2 font-mono text-xs font-bold text-white uppercase"
            >
              <i className="fa-solid fa-bolt mr-1.5 text-[10px]" aria-hidden="true" />
              <span>{t.frontierProbeBtn}</span>
            </button>
            <Link
              href={ROUTES.SIMULADOR_CANONICO}
              className="rounded-full border border-white/15 bg-white/5 px-4 py-2 font-mono text-xs font-bold text-white uppercase hover:bg-white/10"
            >
              {t.frontierSimLink}
            </Link>
          </div>
        </div>

        {portfolioProbeMsg && (
          <div className="rounded-xl border border-indigo-400/30 bg-indigo-500/10 px-4 py-2.5 font-mono text-xs text-indigo-200">
            {portfolioProbeMsg}
          </div>
        )}

        <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
          {data.frontierEngines.map((eng) => (
            <GlassPanel key={eng.engine_id} className="flex flex-col justify-between border-white/10 p-4">
              <div className="space-y-2">
                <div className="flex items-center justify-between gap-2">
                  <span className="font-mono text-xs font-black text-emerald-200">{eng.engine_id}</span>
                  <span className="rounded-full border border-white/10 bg-white/5 px-2 py-0.5 font-mono text-[10px] text-amber-200 uppercase">
                    {eng.implementation_level}
                  </span>
                </div>
                <p className="m-0 text-xs font-bold text-white">{eng.display_name}</p>
                <div className="text-text-muted font-mono text-[11px]">
                  Runtimes: <span className="text-white">{eng.runtimes.join(', ')}</span>
                </div>
                <div className="text-text-muted font-mono text-[11px] break-all">
                  API: <span className="text-indigo-200">{eng.api_routes.join(' · ')}</span>
                </div>
              </div>
              {eng.limitations[0] && (
                <p className="text-text-dim m-0 mt-3 border-t border-white/5 pt-2 font-mono text-[10px]">
                  {eng.limitations[0]}
                </p>
              )}
            </GlassPanel>
          ))}
        </div>
      </section>

      {/* Section V: Regime Buckets & Live Solver <-> H1-H12 Evidence */}
      <section aria-label="Estratificação por Buckets de Regime e Evidência H1-H12" className="space-y-5">
        <div className="flex flex-col gap-2 sm:flex-row sm:items-end sm:justify-between">
          <div>
            <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">
              V. Estratificação por Buckets de Regime & Evidência Solvers ↔ H1–H12
            </h2>
            <p className="text-text-muted m-0 mt-1 text-sm">
              Varredura completa do corpus HM2 (100% torneios NLHE elegíveis · split temporal estrito 70/30 por{' '}
              <span className="font-mono text-white">tournament_id</span> · Zero-PII) cruzada contra os solvers Fases
              3–5.
            </p>
          </div>
          <span className="font-mono text-[11px] text-emerald-300">
            SHA bundle: {data.evidenceBundle.bundle_sha256.slice(0, 16)}…
          </span>
        </div>

        <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
          <GlassPanel className="border-white/10 p-4">
            <span className="text-text-muted block font-mono text-[10px] uppercase">Torneios Distintos (HM2)</span>
            <span className="mt-1 block font-mono text-lg font-black text-white">
              {data.evidenceBundle.funnel.tourneydata_distinct.toLocaleString('pt-BR')}
            </span>
          </GlassPanel>
          <GlassPanel className="border-white/10 p-4">
            <span className="text-text-muted block font-mono text-[10px] uppercase">NLHE Elegíveis (100%)</span>
            <span className="mt-1 block font-mono text-lg font-black text-emerald-200">
              {data.evidenceBundle.funnel.eligible_nlhe_total.toLocaleString('pt-BR')}
            </span>
          </GlassPanel>
          <GlassPanel className="border-white/10 p-4">
            <span className="text-text-muted block font-mono text-[10px] uppercase">Com Finish Registrado</span>
            <span className="mt-1 block font-mono text-lg font-black text-white">
              {data.evidenceBundle.funnel.eligible_with_finish.toLocaleString('pt-BR')}
            </span>
          </GlassPanel>
          <GlassPanel className="border-white/10 p-4">
            <span className="text-text-muted block font-mono text-[10px] uppercase">Mãos Pareadas NLHE</span>
            <span className="mt-1 block font-mono text-lg font-black text-indigo-200">
              {data.evidenceBundle.funnel.hands_matched_eligible_nlhe.toLocaleString('pt-BR')}
            </span>
          </GlassPanel>
        </div>

        <div className="grid grid-cols-1 gap-4 lg:grid-cols-3">
          {(
            [
              ['Velocidade (speed_bucket)', data.evidenceBundle.buckets_summary.speed_buckets],
              ['Formato (format_bucket)', data.evidenceBundle.buckets_summary.format_buckets],
              ['Field (field_bucket)', data.evidenceBundle.buckets_summary.field_buckets],
            ] as const
          ).map(([title, counts]) => (
            <GlassPanel key={title} className="border-white/10 p-4">
              <h3 className="m-0 mb-2 font-mono text-xs font-black text-white uppercase">{title}</h3>
              <ul className="m-0 space-y-1 p-0 font-mono text-xs">
                {Object.entries(counts)
                  .sort((a, b) => b[1] - a[1])
                  .map(([bucket, count]) => (
                    <li key={bucket} className="flex items-center justify-between text-slate-300">
                      <span>{bucket}</span>
                      <span className="font-bold text-white">{count.toLocaleString('pt-BR')}</span>
                    </li>
                  ))}
              </ul>
            </GlassPanel>
          ))}
        </div>

        <div className="sota-scroll-inner overflow-x-auto rounded-2xl border border-white/10 bg-slate-950/60 p-4">
          <h3 className="m-0 mb-3 font-mono text-xs font-black text-white uppercase">
            Mean-Field 1D (HJB + Fokker-Planck) por Regime de Velocidade
          </h3>
          <table className="w-full border-collapse text-left font-mono text-xs">
            <thead>
              <tr className="text-text-muted border-b border-white/10 text-[10px] uppercase">
                <th className="py-2 pr-3">Regime</th>
                <th className="py-2 pr-3">Conv.</th>
                <th className="py-2 pr-3">BF (20bb)</th>
                <th className="py-2 pr-3">RP (20bb)</th>
                <th className="py-2 pr-3">BF (60bb)</th>
                <th className="py-2 pr-3">Erosão du/dt (20bb)</th>
              </tr>
            </thead>
            <tbody>
              {Object.values(data.evidenceBundle.mfg_1d_by_speed_bucket).map((mfg) => (
                <tr key={mfg.speed_bucket} className="border-b border-white/5 text-slate-200">
                  <td className="py-1.5 pr-3 font-bold text-white">{mfg.speed_bucket}</td>
                  <td className="py-1.5 pr-3">{mfg.converged ? 'OK' : 'NO'}</td>
                  <td className="py-1.5 pr-3">{mfg.bf_stack20.toFixed(4)}</td>
                  <td className="py-1.5 pr-3">{mfg.rp_stack20.toFixed(4)}</td>
                  <td className="py-1.5 pr-3">{mfg.bf_stack60.toFixed(4)}</td>
                  <td className="py-1.5 pr-3">{mfg.time_erosion_s20.toFixed(4)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <div className="grid grid-cols-1 gap-3 md:grid-cols-2 lg:grid-cols-3">
          {data.evidenceBundle.hypotheses.map((hv) => {
            let verdictColor = 'border-white/15 bg-white/5 text-slate-300';
            if (hv.verdict === 'corroborada') {
              verdictColor = 'border-emerald-400/40 bg-emerald-500/10 text-emerald-200';
            } else if (hv.verdict === 'parcial_por_regime') {
              verdictColor = 'border-amber-400/40 bg-amber-500/10 text-amber-200';
            } else if (hv.verdict === 'falsificada') {
              verdictColor = 'border-rose-400/40 bg-rose-500/10 text-rose-200';
            }
            return (
              <GlassPanel key={hv.id} className="flex flex-col justify-between border-white/10 p-4">
                <div className="space-y-2">
                  <div className="flex items-center justify-between gap-2">
                    <span className="font-mono text-xs font-black text-white">{hv.id}</span>
                    <span className={`rounded-full border px-2 py-0.5 font-mono text-[10px] uppercase ${verdictColor}`}>
                      {hv.verdict}
                    </span>
                  </div>
                  <p className="m-0 text-xs font-bold text-white">{hv.enunciado}</p>
                  <div className="text-text-muted font-mono text-[10px]">
                    Estado: <span className="text-slate-200">{hv.estado_evidencia}</span>
                  </div>
                </div>
                <div className="text-text-dim mt-2 border-t border-white/5 pt-2 font-mono text-[10px]">
                  {hv.solvers.length > 0
                    ? `Solvers: ${hv.solvers.join(', ')}`
                    : (hv.missing_requirement ?? 'Sem dataset externo')}
                </div>
              </GlassPanel>
            );
          })}
        </div>
      </section>

      {/* Section V-B: Blind Multi-Model Benchmark (Colab L4 — stacked runs) */}
      <section aria-label={t.colabTitle} className="space-y-5">
        <div className="border-b border-white/10 pb-3">
          <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">{t.colabTitle}</h2>
          <p className="text-text-muted m-0 mt-1 text-sm">{t.colabSub}</p>
        </div>

        {data.colabBlindBenchmarks.map((run) => {
          const paired = run.pairedNLe4Note;
          return (
            <div key={run.runId} className="space-y-4">
              <GlassPanel className="border-sky-400/25 p-5">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div className="space-y-1">
                    <div className="inline-flex items-center gap-2 rounded-full border border-sky-400/30 bg-slate-800/90 px-3 py-1 font-mono text-[11px] font-bold text-sky-200">
                      <i className="fa-solid fa-shield-halved text-[10px]" aria-hidden="true" />
                      <span>
                        {t.colabHardwarePrefix}: {run.hardwareLabel}
                      </span>
                    </div>
                    <p className="text-text-muted m-0 font-mono text-xs">
                      {run.modelsEvaluated.join(' · ')}
                    </p>
                  </div>
                  <div className="text-text-dim font-mono text-[11px]">
                    HEAD <span className="text-white">{run.repoHead}</span> · seed{' '}
                    <span className="text-amber-200">{run.seed}</span> ·{' '}
                    <span className="text-white">{run.bootstrapResamples.toLocaleString(locale === 'pt' ? 'pt-BR' : 'en-US')}</span>{' '}
                    bootstrap
                  </div>
                </div>
              </GlassPanel>

              <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
                <GlassPanel className="border-white/10 p-4">
                  <span className="font-mono text-[10px] font-bold text-emerald-300 uppercase">
                    {t.colabJsonCardTitle}
                  </span>
                  <span className="mt-1 block font-mono text-2xl font-black text-white">100.0% JSON OK</span>
                  <p className="text-text-muted m-0 mt-1 text-xs leading-relaxed">{t.colabJsonCardBody}</p>
                </GlassPanel>

                <GlassPanel className="border-amber-400/30 bg-amber-950/35 p-4">
                  <span className="font-mono text-[10px] font-bold text-amber-200 uppercase">
                    {t.colab14bCardTitle}
                  </span>
                  <span className="mt-1 block font-mono text-2xl font-black text-amber-100">38.3% inv. RA</span>
                  <p className="m-0 mt-1 text-xs leading-relaxed text-amber-100/90">{t.colab14bCardBody}</p>
                </GlassPanel>

                <GlassPanel className="border-rose-400/35 bg-rose-950/45 p-4">
                  <span className="font-mono text-[10px] font-bold text-rose-200 uppercase">
                    {t.colab7bCardTitle}
                  </span>
                  <span className="mt-1 block font-mono text-2xl font-black text-rose-100">$289.36 erro</span>
                  <p className="m-0 mt-1 text-xs leading-relaxed text-rose-100/90">{t.colab7bCardBody}</p>
                </GlassPanel>
              </div>

              <GlassPanel className="border-white/10 p-5">
                <h3 className="m-0 mb-3 font-mono text-xs font-black text-white uppercase">{t.colabArm2Title}</h3>
                <div className="sota-scroll-inner overflow-x-auto">
                  <table className="w-full border-collapse text-left font-mono text-xs">
                    <thead>
                      <tr className="text-text-muted border-b border-white/10 text-[10px] uppercase">
                        <th className="py-2 pr-3">Modelo</th>
                        <th className="py-2 pr-3">JSON OK</th>
                        <th className="py-2 pr-3">MAE ICM $EV (IC 95%)</th>
                        <th className="py-2 pr-3">MAE % Pool</th>
                        <th className="py-2 pr-3">Spearman</th>
                        <th className="py-2 pr-3">Conservação $</th>
                        <th className="py-2 pr-3">MAE BF</th>
                        <th className="py-2 pr-3">Acur. RA</th>
                        <th className="py-2 pr-3">Inv. RA</th>
                        <th className="py-2">p50 (ms)</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-white/5 text-slate-200">
                      {run.arm2Results.map((row) => (
                        <tr key={row.model}>
                          <td className="py-2 pr-3 font-bold text-white">{row.model}</td>
                          <td className="py-2 pr-3">{(row.json_parse_rate * 100).toFixed(1)}%</td>
                          <td className="py-2 pr-3 whitespace-nowrap">
                            {row.icm_ev_mae_dollars.mean?.toFixed(4)} [{row.icm_ev_mae_dollars.ci_lo?.toFixed(4)},{' '}
                            {row.icm_ev_mae_dollars.ci_hi?.toFixed(4)}]
                          </td>
                          <td className="py-2 pr-3">{((row.icm_ev_mae_pct_pool.mean ?? 0) * 100).toFixed(2)}%</td>
                          <td className="py-2 pr-3">{row.spearman_icm_ev.toFixed(4)}</td>
                          <td className="py-2 pr-3 whitespace-nowrap">
                            ${row.conservation_abs_err_dollars.mean?.toFixed(2)}
                          </td>
                          <td className="py-2 pr-3">{row.bubble_factor_mae.mean?.toFixed(4)}</td>
                          <td className="py-2 pr-3">{(row.risk_advantage_sign_acc * 100).toFixed(1)}%</td>
                          <td className="py-2 pr-3 font-bold text-amber-200">
                            {(row.risk_advantage_sign_inversion_rate * 100).toFixed(1)}%
                          </td>
                          <td className="py-2">{row.median_latency_ms.toFixed(1)}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </GlassPanel>

              <details
                open
                className="rounded-2xl border border-white/10 bg-slate-950/60 p-5"
              >
                <summary className="flex min-h-11 cursor-pointer items-center font-mono text-xs font-black text-white uppercase">
                  {t.colabArm1Title}
                </summary>
                <div className="mt-3 space-y-4">
                  <div
                    role="note"
                    className="rounded-xl border border-amber-400/35 bg-amber-950/50 px-4 py-3 text-xs leading-relaxed text-amber-100"
                  >
                    <strong className="font-mono font-black uppercase">{t.colabPairedTitle}:</strong>{' '}
                    {t.colabPairedPrefix}{' '}
                    <span className="font-mono font-bold">
                      {paired.oracleIcmMse.mean.toFixed(4)} [{paired.oracleIcmMse.ciLo.toFixed(4)},{' '}
                      {paired.oracleIcmMse.ciHi.toFixed(4)}]
                    </span>{' '}
                    {t.colabPairedMid}{' '}
                    <span className="font-mono font-bold">
                      {paired.oracleFgsMse.mean.toFixed(4)} [{paired.oracleFgsMse.ciLo.toFixed(4)},{' '}
                      {paired.oracleFgsMse.ciHi.toFixed(4)}]
                    </span>{' '}
                    {t.colabPairedDelta}{' '}
                    <span className="font-mono font-bold">
                      +{paired.deltaFgsMinusIcm.mean.toFixed(4)} [{paired.deltaFgsMinusIcm.ciLo.toFixed(4)}, +
                      {paired.deltaFgsMinusIcm.ciHi.toFixed(4)}]
                    </span>{' '}
                    {t.colabPairedSuffix}
                  </div>

                  <div className="sota-scroll-inner overflow-x-auto">
                    <table className="w-full border-collapse text-left font-mono text-xs">
                      <thead>
                        <tr className="text-text-muted border-b border-white/10 text-[10px] uppercase">
                          <th className="py-2 pr-3">Método</th>
                          <th className="py-2 pr-3">Prob Válida</th>
                          <th className="py-2 pr-3">Simplex OK</th>
                          <th className="py-2 pr-3">Brier Multi.</th>
                          <th className="py-2 pr-3">Log-Loss</th>
                          <th className="py-2 pr-3">Brier ITM</th>
                          <th className="py-2 pr-3">EQM Prêmio $EV (IC 95%)</th>
                          <th className="py-2">p50 (ms)</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-white/5 text-slate-200">
                        {run.arm1Results.map((row) => (
                          <tr key={row.method}>
                            <td className="py-2 pr-3 font-bold text-white">{row.method}</td>
                            <td className="py-2 pr-3">{(row.valid_prob_rate * 100).toFixed(1)}%</td>
                            <td className="py-2 pr-3">{(row.simplex_pass_rate * 100).toFixed(1)}%</td>
                            <td className="py-2 pr-3">
                              {row.brier_multiclass.mean !== null ? row.brier_multiclass.mean.toFixed(4) : 'N/A'}
                            </td>
                            <td className="py-2 pr-3">
                              {row.log_loss.mean !== null ? row.log_loss.mean.toFixed(4) : 'N/A'}
                            </td>
                            <td className="py-2 pr-3">
                              {row.brier_itm.mean !== null ? row.brier_itm.mean.toFixed(4) : 'N/A'}
                            </td>
                            <td className="py-2 pr-3 whitespace-nowrap">
                              {row.prize_mse_dollars.mean?.toFixed(4)} [{row.prize_mse_dollars.ci_lo?.toFixed(4)},{' '}
                              {row.prize_mse_dollars.ci_hi?.toFixed(4)}] (n={row.prize_mse_dollars.n})
                            </td>
                            <td className="py-2">{row.median_latency_ms.toFixed(1)}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>
              </details>

              <p className="text-text-dim m-0 font-mono text-[11px] break-all">
                SHA-256 <span className="text-slate-300">{run.resultsPath}</span>:{' '}
                <span className="text-emerald-300">{run.resultsSha256}</span> ·{' '}
                <span className="text-slate-300">{run.summaryReportPath}</span>:{' '}
                <span className="text-emerald-300">{run.summaryReportSha256}</span> · source:{' '}
                <span className="text-white">{run.sourceBenchmarkSha256.slice(0, 16)}…</span>
              </p>
            </div>
          );
        })}
      </section>

      {/* Section VI: Reproducibility Seal & External Falsification Protocol */}
      <section aria-label={t.sealTitle} className="space-y-4">
        <div className="border-b border-white/10 pb-3">
          <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">{t.sealTitle}</h2>
          <p className="text-text-muted m-0 mt-1 text-sm">{t.sealSub}</p>
        </div>

        <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
          <GlassPanel className="border-white/10 p-5">
            <dl className="m-0 space-y-3 font-mono text-xs">
              <div>
                <dt className="text-text-muted text-[10px] uppercase">{t.sealBundleSha}</dt>
                <dd className="m-0 mt-0.5 break-all text-emerald-200">{data.reproducibilitySeal.bundleSha256}</dd>
              </div>
              <div>
                <dt className="text-text-muted text-[10px] uppercase">{t.sealDigest}</dt>
                <dd className="m-0 mt-0.5 break-all text-white">{data.reproducibilitySeal.digestAmostra}</dd>
              </div>
              <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
                <div>
                  <dt className="text-text-muted text-[10px] uppercase">{t.sealSeed}</dt>
                  <dd className="m-0 mt-0.5 font-bold text-amber-200">{data.reproducibilitySeal.seed}</dd>
                </div>
                <div>
                  <dt className="text-text-muted text-[10px] uppercase">{t.sealBootstrap}</dt>
                  <dd className="m-0 mt-0.5 text-white">
                    {t.sealBootstrapValue(data.reproducibilitySeal.bootstrapResamples)}
                  </dd>
                </div>
              </div>
              <div>
                <dt className="text-text-muted text-[10px] uppercase">{t.sealFunnelLbl}</dt>
                <dd className="m-0 mt-0.5 text-slate-200">
                  {t.sealFunnelValue(
                    data.reproducibilitySeal.funnel.scannedTournaments,
                    data.reproducibilitySeal.funnel.eligibleWithFinish,
                    data.reproducibilitySeal.funnel.matchedHands,
                  )}
                </dd>
              </div>
            </dl>
          </GlassPanel>

          <GlassPanel className="border-white/10 p-5">
            <h3 className="m-0 mb-3 font-mono text-xs font-black text-white uppercase">{t.falsifyKitTitle}</h3>
            <ol className="text-text-muted m-0 list-decimal space-y-2.5 pl-5 text-xs leading-relaxed">
              <li>{t.falsifyStep1}</li>
              <li>{t.falsifyStep2}</li>
              <li>{t.falsifyStep3}</li>
            </ol>
            <div className="mt-4 flex flex-wrap gap-2 border-t border-white/5 pt-3 font-mono text-[10px] text-indigo-200">
              <span className="rounded-full border border-indigo-400/30 bg-indigo-500/10 px-2.5 py-1">
                GET {data.reproducibilitySeal.evidenceEndpoint}
              </span>
              <span className="rounded-full border border-indigo-400/30 bg-indigo-500/10 px-2.5 py-1">
                POST {data.reproducibilitySeal.falsifyEndpoint}
              </span>
            </div>
          </GlassPanel>
        </div>
      </section>
    </div>
  );
}
