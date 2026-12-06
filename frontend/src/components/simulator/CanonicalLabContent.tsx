'use client';

import { useCallback, useEffect, useMemo, useState } from 'react';
import { FrontierPmevLabPanel } from '@/components/simulator/FrontierPmevLabPanel';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import {
  buildPresetDeepSolverRange,
  CANONICAL_RANKS,
  computeLocalPmevHeatmap,
  getHandLabel,
  solveAkqAnalytic,
  solveClairvoyanceAnalytic,
  solveJandaBluffRatiosAnalytic,
  solveJandaGeometricAnalytic,
  solveJandaMdfAnalytic,
  type AkqResult,
  type ClairvoyanceResult,
  type JandaBluffRatiosResult,
  type JandaGeometricResult,
  type JandaMdfResult,
  type PmevHeatmapResult,
} from '@/lib/canonical-solvers';

type CanonicalTabId = 'heatmap' | 'akq-clairvoyance' | 'janda-mdf' | 'janda-geometric' | 'pmev-frontier';
type ProvenanceMode = 'backend' | 'local-fallback';

const TABS: readonly { id: CanonicalTabId; label: string; icon: string }[] = [
  { id: 'heatmap', label: 'Heatmap PMev 13×13', icon: 'fa-table-cells' },
  { id: 'akq-clairvoyance', label: 'AKQ & Clairvoyance', icon: 'fa-scale-balanced' },
  { id: 'janda-mdf', label: 'Janda MDF & Blefe', icon: 'fa-chart-line' },
  { id: 'janda-geometric', label: 'Sizing Geométrico', icon: 'fa-sliders' },
  { id: 'pmev-frontier', label: 'Motores PMev v2/v3 & WASM', icon: 'fa-bolt' },
];

const POSITIONS = ['UTG', 'MP', 'HJ', 'CO', 'BTN', 'SB', 'BB'] as const;

async function postJsonWithFallback<T>(
  url: string,
  body: Record<string, unknown>,
  fallback: () => T,
): Promise<{ data: T; provenance: ProvenanceMode; note: string | null }> {
  try {
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
      cache: 'no-store',
    });
    if (res.ok) {
      const json = (await res.json()) as T & { status?: string };
      if (!json.status || json.status === 'SUCCESS') {
        return { data: json, provenance: 'backend', note: null };
      }
    }
    const reason =
      res.status === 401
        ? 'Modo Analítico Local — faça login para executar no motor Python SOTA.'
        : `Modo Analítico Local (backend HTTP ${res.status}).`;
    return { data: fallback(), provenance: 'local-fallback', note: reason };
  } catch {
    return {
      data: fallback(),
      provenance: 'local-fallback',
      note: 'Modo Analítico Local — gateway offline no momento.',
    };
  }
}

function getHeatmapCellStyle(delta: number, pmevFreq: number): string {
  if (delta > 0.05) {
    return 'border-emerald-400/50 bg-emerald-500/25 text-emerald-100';
  }
  if (delta < -0.05) {
    return 'border-rose-400/50 bg-rose-500/25 text-rose-100';
  }
  if (pmevFreq > 0.5) {
    return 'border-indigo-400/40 bg-indigo-500/20 text-indigo-100';
  }
  if (pmevFreq > 0) {
    return 'border-amber-400/30 bg-amber-500/15 text-amber-100';
  }
  return 'border-white/5 bg-slate-950/60 text-text-dim';
}

function ProvenanceBadge({ mode, note }: Readonly<{ mode: ProvenanceMode; note: string | null }>) {
  const isBackend = mode === 'backend';
  return (
    <div className="flex flex-wrap items-center gap-2">
      <span
        className={`inline-flex items-center gap-1.5 rounded-full border px-3 py-1 font-mono text-[10px] font-bold uppercase ${
          isBackend
            ? 'border-emerald-400/30 bg-emerald-500/15 text-emerald-200'
            : 'border-amber-400/30 bg-amber-500/15 text-amber-200'
        }`}
      >
        <i className={`fa-solid ${isBackend ? 'fa-bolt' : 'fa-calculator'} text-[9px]`} aria-hidden="true" />
        {isBackend ? 'Backend Python SOTA' : 'Analítico Local (Fechado)'}
      </span>
      {note && <span className="text-text-muted font-mono text-[11px]">{note}</span>}
      {activeTab === 'pmev-frontier' && <FrontierPmevLabPanel />}
    </div>
  );
}

export function CanonicalLabContent() {
  const [activeTab, setActiveTab] = useState<CanonicalTabId>('heatmap');

  // Heatmap PMev controls & result
  const presetRange = useMemo(() => buildPresetDeepSolverRange(), []);
  const [hmPot, setHmPot] = useState(4.5);
  const [hmCall, setHmCall] = useState(2.2);
  const [hmBf, setHmBf] = useState(1.85);
  const [hmStack, setHmStack] = useState(22);
  const [hmPosition, setHmPosition] = useState('CO');
  const [hmLambda, setHmLambda] = useState(2.25);
  const [hmState, setHmState] = useState<{
    data: PmevHeatmapResult;
    provenance: ProvenanceMode;
    note: string | null;
  }>(() => ({
    data: computeLocalPmevHeatmap({
      deepsolver_range: presetRange,
      pot: 4.5,
      call_amount: 2.2,
      bubble_factor: 1.85,
      stack_bb: 22,
      position: 'CO',
      loss_aversion_lambda: 2.25,
    }),
    provenance: 'local-fallback',
    note: null,
  }));

  // AKQ & Clairvoyance controls & results
  const [cgPot, setCgPot] = useState(100);
  const [cgBet, setCgBet] = useState(50);
  const [akqState, setAkqState] = useState<{
    data: AkqResult;
    provenance: ProvenanceMode;
    note: string | null;
  }>(() => ({
    data: solveAkqAnalytic(100, 50),
    provenance: 'local-fallback',
    note: null,
  }));
  const [clairState, setClairState] = useState<{
    data: ClairvoyanceResult;
    provenance: ProvenanceMode;
    note: string | null;
  }>(() => ({
    data: solveClairvoyanceAnalytic(100, 50),
    provenance: 'local-fallback',
    note: null,
  }));

  // Janda MDF & Bluff ratios
  const [jPot, setJPot] = useState(10);
  const [jBet, setJBet] = useState(6.6);
  const [jDefenders, setJDefenders] = useState(2);
  const [jBetFraction, setJBetFraction] = useState(0.66);
  const [mdfState, setMdfState] = useState<{
    data: JandaMdfResult;
    provenance: ProvenanceMode;
    note: string | null;
  }>(() => ({
    data: solveJandaMdfAnalytic(10, 6.6, 2),
    provenance: 'local-fallback',
    note: null,
  }));
  const [bluffState, setBluffState] = useState<{
    data: JandaBluffRatiosResult;
    provenance: ProvenanceMode;
    note: string | null;
  }>(() => ({
    data: solveJandaBluffRatiosAnalytic(0.66),
    provenance: 'local-fallback',
    note: null,
  }));

  // Janda Geometric Sizing
  const [geoPot, setGeoPot] = useState(10);
  const [geoStack, setGeoStack] = useState(45);
  const [geoStreets, setGeoStreets] = useState(3);
  const [geoState, setGeoState] = useState<{
    data: JandaGeometricResult;
    provenance: ProvenanceMode;
    note: string | null;
  }>(() => ({
    data: solveJandaGeometricAnalytic(10, 45, 3),
    provenance: 'local-fallback',
    note: null,
  }));

  const runHeatmap = useCallback(async () => {
    const payload = {
      deepsolver_range: presetRange,
      pot: hmPot,
      call_amount: hmCall,
      bubble_factor: hmBf,
      stack_bb: hmStack,
      position: hmPosition,
      loss_aversion_lambda: hmLambda,
    };
    const res = await postJsonWithFallback('/api/sota/pmev-heatmap', payload, () => computeLocalPmevHeatmap(payload));
    setHmState(res);
  }, [presetRange, hmPot, hmCall, hmBf, hmStack, hmPosition, hmLambda]);

  const runAkqAndClairvoyance = useCallback(async () => {
    const [akqRes, clairRes] = await Promise.all([
      postJsonWithFallback('/api/sota/canonical', { solver: 'akq', payload: { pot: cgPot, bet: cgBet } }, () =>
        solveAkqAnalytic(cgPot, cgBet),
      ),
      postJsonWithFallback('/api/sota/canonical', { solver: 'clairvoyance', payload: { pot: cgPot, bet: cgBet } }, () =>
        solveClairvoyanceAnalytic(cgPot, cgBet),
      ),
    ]);
    setAkqState(akqRes);
    setClairState(clairRes);
  }, [cgPot, cgBet]);

  const runJandaMdfAndBluff = useCallback(async () => {
    const [mdfRes, bluffRes] = await Promise.all([
      postJsonWithFallback(
        '/api/sota/canonical',
        { solver: 'janda-mdf', payload: { pot: jPot, bet: jBet, num_defenders: jDefenders } },
        () => solveJandaMdfAnalytic(jPot, jBet, jDefenders),
      ),
      postJsonWithFallback(
        '/api/sota/canonical',
        { solver: 'janda-bluff-ratios', payload: { bet_fraction_of_pot: jBetFraction } },
        () => solveJandaBluffRatiosAnalytic(jBetFraction),
      ),
    ]);
    setMdfState(mdfRes);
    setBluffState(bluffRes);
  }, [jPot, jBet, jDefenders, jBetFraction]);

  const runGeometric = useCallback(async () => {
    const res = await postJsonWithFallback(
      '/api/sota/canonical',
      {
        solver: 'janda-geometric',
        payload: { pot: geoPot, effective_stack: geoStack, num_streets: geoStreets },
      },
      () => solveJandaGeometricAnalytic(geoPot, geoStack, geoStreets),
    );
    setGeoState(res);
  }, [geoPot, geoStack, geoStreets]);

  useEffect(() => {
    if (activeTab === 'heatmap') void runHeatmap();
    else if (activeTab === 'akq-clairvoyance') void runAkqAndClairvoyance();
    else if (activeTab === 'janda-mdf') void runJandaMdfAndBluff();
    else if (activeTab === 'janda-geometric') void runGeometric();
  }, [activeTab, runHeatmap, runAkqAndClairvoyance, runJandaMdfAndBluff, runGeometric]);

  return (
    <div className="sota-container flex flex-col gap-8">
      <nav aria-label="Módulos do Laboratório Canônico" className="flex flex-wrap items-center justify-center gap-2">
        {TABS.map((tab) => {
          const isActive = activeTab === tab.id;
          return (
            <button
              key={tab.id}
              type="button"
              aria-pressed={isActive}
              onClick={() => setActiveTab(tab.id)}
              className={`flex items-center gap-2 rounded-full border px-4 py-2 text-xs font-black tracking-wider uppercase transition-all ${
                isActive
                  ? 'border-accent-indigo/60 bg-accent-indigo/20 text-white shadow-[0_0_20px_rgba(99,102,241,0.2)]'
                  : 'text-text-muted border-white/10 bg-white/5 hover:bg-white/10 hover:text-white'
              }`}
            >
              <i className={`fa-solid ${tab.icon} text-xs`} aria-hidden="true" />
              <span>{tab.label}</span>
            </button>
          );
        })}
      </nav>

      {activeTab === 'heatmap' && (
        <GlassPanel className="border-white/10 p-6 sm:p-8">
          <div className="mb-6 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
            <div>
              <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">
                Matriz Comparativa 13×13: DeepSolver vs PMev
              </h2>
              <p className="text-text-muted m-0 mt-1 text-sm">
                Expansão e contração de combos de call após aplicar Bubble Factor, pressão de órbita e aversão à perda
                λ.
              </p>
            </div>
            <ProvenanceBadge mode={hmState.provenance} note={hmState.note} />
          </div>

          <div className="mb-6 grid grid-cols-2 gap-4 sm:grid-cols-3 lg:grid-cols-6">
            <label className="flex flex-col gap-1 font-mono text-xs">
              <span className="text-text-muted">Pote (BB)</span>
              <input
                type="number"
                min={0.5}
                step={0.5}
                value={hmPot}
                onChange={(e) => setHmPot(Number(e.target.value) || 0.5)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 text-white"
              />
            </label>
            <label className="flex flex-col gap-1 font-mono text-xs">
              <span className="text-text-muted">Call (BB)</span>
              <input
                type="number"
                min={0.5}
                step={0.5}
                value={hmCall}
                onChange={(e) => setHmCall(Number(e.target.value) || 0.5)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 text-white"
              />
            </label>
            <label className="flex flex-col gap-1 font-mono text-xs">
              <span className="text-text-muted">Bubble Factor</span>
              <input
                type="number"
                min={1}
                max={4}
                step={0.05}
                value={hmBf}
                onChange={(e) => setHmBf(Number(e.target.value) || 1)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 text-white"
              />
            </label>
            <label className="flex flex-col gap-1 font-mono text-xs">
              <span className="text-text-muted">Stack (BB)</span>
              <input
                type="number"
                min={1}
                max={200}
                step={1}
                value={hmStack}
                onChange={(e) => setHmStack(Number(e.target.value) || 1)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 text-white"
              />
            </label>
            <label className="flex flex-col gap-1 font-mono text-xs">
              <span className="text-text-muted">Posição</span>
              <select
                value={hmPosition}
                onChange={(e) => setHmPosition(e.target.value)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 text-white"
              >
                {POSITIONS.map((p) => (
                  <option key={p} value={p}>
                    {p}
                  </option>
                ))}
              </select>
            </label>
            <label className="flex flex-col gap-1 font-mono text-xs">
              <span className="text-text-muted">Lambda (λ)</span>
              <input
                type="number"
                min={1}
                max={5}
                step={0.05}
                value={hmLambda}
                onChange={(e) => setHmLambda(Number(e.target.value) || 1)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 text-white"
              />
            </label>
          </div>

          <div className="mb-6 grid grid-cols-2 gap-4 sm:grid-cols-4">
            <div className="rounded-xl border border-white/10 bg-slate-950/60 p-4">
              <span className="text-text-muted block font-mono text-[10px] uppercase">Limiar PMev Req</span>
              <span className="text-xl font-black text-white">{(hmState.data.pmev_threshold * 100).toFixed(1)}%</span>
            </div>
            <div className="rounded-xl border border-white/10 bg-slate-950/60 p-4">
              <span className="text-text-muted block font-mono text-[10px] uppercase">Combos (Solver → PMev)</span>
              <span className="text-xl font-black text-white">
                {hmState.data.total_deepsolver_combos.toFixed(0)} → {hmState.data.total_pmev_combos.toFixed(0)}
              </span>
            </div>
            <div className="rounded-xl border border-emerald-400/20 bg-emerald-500/10 p-4">
              <span className="block font-mono text-[10px] text-emerald-200 uppercase">Mãos Expandidas</span>
              <span className="text-xl font-black text-emerald-100">{hmState.data.expanded_hands_count}</span>
            </div>
            <div className="rounded-xl border border-rose-400/20 bg-rose-500/10 p-4">
              <span className="block font-mono text-[10px] text-rose-200 uppercase">Mãos Contraídas</span>
              <span className="text-xl font-black text-rose-100">{hmState.data.contracted_hands_count}</span>
            </div>
          </div>

          <div className="overflow-x-auto">
            <div
              className="grid min-w-[540px] grid-cols-13 gap-1"
              role="grid"
              aria-label="Matriz 13 por 13 ChipEV versus PMev"
            >
              {CANONICAL_RANKS.map((_, r) =>
                CANONICAL_RANKS.map((__, c) => {
                  const label = getHandLabel(r, c);
                  const pmevFreq = hmState.data.pmev_matrix[r]?.[c] ?? 0;
                  const delta = hmState.data.delta_matrix[r]?.[c] ?? 0;
                  const styleClass = getHeatmapCellStyle(delta, pmevFreq);
                  return (
                    <div
                      key={label}
                      title={`${label}: PMev ${(pmevFreq * 100).toFixed(0)}% | Delta ${(delta * 100).toFixed(0)}%`}
                      className={`flex aspect-square flex-col items-center justify-center rounded border font-mono text-[10px] font-bold ${styleClass}`}
                    >
                      <span>{label}</span>
                      <span className="text-[8px] opacity-80">{Math.round(pmevFreq * 100)}%</span>
                    </div>
                  );
                }),
              )}
            </div>
          </div>
        </GlassPanel>
      )}

      {activeTab === 'akq-clairvoyance' && (
        <GlassPanel className="border-white/10 p-6 sm:p-8">
          <div className="mb-6 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
            <div>
              <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">
                Chen & Ankenman: Jogo AKQ & Clairvoyance [0, 1]
              </h2>
              <p className="text-text-muted m-0 mt-1 text-sm">
                Equilíbrios de Nash em forma fechada para jogos de meia-rua, blefe ótimo α e indiferença defensiva.
              </p>
            </div>
            <ProvenanceBadge mode={akqState.provenance} note={akqState.note} />
          </div>

          <div className="mb-6 grid grid-cols-1 gap-4 sm:grid-cols-2">
            <label className="flex flex-col gap-1 font-mono text-xs">
              <span className="text-text-muted">Tamanho do Pote (P)</span>
              <input
                type="number"
                min={1}
                step={5}
                value={cgPot}
                onChange={(e) => setCgPot(Number(e.target.value) || 1)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 text-white"
              />
            </label>
            <label className="flex flex-col gap-1 font-mono text-xs">
              <span className="text-text-muted">Tamanho da Aposta (B)</span>
              <input
                type="number"
                min={1}
                step={5}
                value={cgBet}
                onChange={(e) => setCgBet(Number(e.target.value) || 1)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 text-white"
              />
            </label>
          </div>

          <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
            <div className="rounded-2xl border border-white/10 bg-slate-950/60 p-5">
              <h3 className="text-accent-indigo-light mb-3 text-sm font-black tracking-widest uppercase">
                Jogo AKQ Discreto (Cap. 13)
              </h3>
              <dl className="grid grid-cols-2 gap-3 font-mono text-xs">
                <div>
                  <dt className="text-text-muted">Hero Bet Ás</dt>
                  <dd className="text-base font-bold text-white">
                    {(akqState.data.hero_bet_ace_freq * 100).toFixed(1)}%
                  </dd>
                </div>
                <div>
                  <dt className="text-text-muted">Hero Blefa Dama (α)</dt>
                  <dd className="text-base font-bold text-amber-200">
                    {(akqState.data.hero_bluff_queen_freq * 100).toFixed(2)}%
                  </dd>
                </div>
                <div>
                  <dt className="text-text-muted">Vilão Call Rei (1 - α)</dt>
                  <dd className="text-base font-bold text-emerald-200">
                    {(akqState.data.villain_call_king_freq * 100).toFixed(2)}%
                  </dd>
                </div>
                <div>
                  <dt className="text-text-muted">Valor do Jogo (Hero)</dt>
                  <dd className="text-base font-bold text-white">{akqState.data.game_value_hero.toFixed(4)}</dd>
                </div>
              </dl>
            </div>

            <div className="rounded-2xl border border-white/10 bg-slate-950/60 p-5">
              <h3 className="text-accent-cyan mb-3 text-sm font-black tracking-widest uppercase">
                Clairvoyance Game [0, 1] (Cap. 11)
              </h3>
              <dl className="grid grid-cols-2 gap-3 font-mono text-xs">
                <div>
                  <dt className="text-text-muted">Alpha (Pot Odds)</dt>
                  <dd className="text-base font-bold text-amber-200">{(clairState.data.alpha * 100).toFixed(2)}%</dd>
                </div>
                <div>
                  <dt className="text-text-muted">Defesa Ótima (MDF)</dt>
                  <dd className="text-base font-bold text-emerald-200">
                    {(clairState.data.defense_frequency * 100).toFixed(2)}%
                  </dd>
                </div>
                <div>
                  <dt className="text-text-muted">Cutoff Valor / Blefe</dt>
                  <dd className="text-base font-bold text-white">
                    {(clairState.data.value_bet_cutoff * 100).toFixed(1)}% /{' '}
                    {(clairState.data.bluff_cutoff * 100).toFixed(1)}%
                  </dd>
                </div>
                <div>
                  <dt className="text-text-muted">Valor do Jogo V(X)</dt>
                  <dd className="text-base font-bold text-white">{clairState.data.game_value_player_x.toFixed(4)}</dd>
                </div>
              </dl>
            </div>
          </div>
        </GlassPanel>
      )}

      {activeTab === 'janda-mdf' && (
        <GlassPanel className="border-white/10 p-6 sm:p-8">
          <div className="mb-6 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
            <div>
              <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">
                Matthew Janda: MDF Multiway & Proporções de Blefe
              </h2>
              <p className="text-text-muted m-0 mt-1 text-sm">
                Responsabilidade defensiva compartilhada em potes multiway e razão ideal de blefes em Flop, Turn e
                River.
              </p>
            </div>
            <ProvenanceBadge mode={mdfState.provenance} note={mdfState.note} />
          </div>

          <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
            <div className="rounded-2xl border border-white/10 bg-slate-950/60 p-5">
              <div className="mb-4 grid grid-cols-3 gap-3 font-mono text-xs">
                <label className="flex flex-col gap-1">
                  <span className="text-text-muted">Pote (BB)</span>
                  <input
                    type="number"
                    min={0.5}
                    step={0.5}
                    value={jPot}
                    onChange={(e) => setJPot(Number(e.target.value) || 0.5)}
                    className="rounded-lg border border-white/10 bg-slate-900 px-2.5 py-1.5 text-white"
                  />
                </label>
                <label className="flex flex-col gap-1">
                  <span className="text-text-muted">Bet (BB)</span>
                  <input
                    type="number"
                    min={0.5}
                    step={0.5}
                    value={jBet}
                    onChange={(e) => setJBet(Number(e.target.value) || 0.5)}
                    className="rounded-lg border border-white/10 bg-slate-900 px-2.5 py-1.5 text-white"
                  />
                </label>
                <label className="flex flex-col gap-1">
                  <span className="text-text-muted">Defensores (k)</span>
                  <input
                    type="number"
                    min={1}
                    max={9}
                    step={1}
                    value={jDefenders}
                    onChange={(e) => setJDefenders(Number(e.target.value) || 1)}
                    className="rounded-lg border border-white/10 bg-slate-900 px-2.5 py-1.5 text-white"
                  />
                </label>
              </div>
              <dl className="grid grid-cols-3 gap-3 font-mono text-xs">
                <div>
                  <dt className="text-text-muted">MDF Total</dt>
                  <dd className="text-lg font-black text-white">{mdfState.data.mdf_percentage.toFixed(1)}%</dd>
                </div>
                <div>
                  <dt className="text-text-muted">MDF Individual</dt>
                  <dd className="text-lg font-black text-emerald-200">
                    {(mdfState.data.individual_mdf * 100).toFixed(1)}%
                  </dd>
                </div>
                <div>
                  <dt className="text-text-muted">Pot Odds (α)</dt>
                  <dd className="text-lg font-black text-amber-200">{mdfState.data.pot_odds_percentage.toFixed(1)}%</dd>
                </div>
              </dl>
            </div>

            <div className="rounded-2xl border border-white/10 bg-slate-950/60 p-5">
              <div className="mb-4 font-mono text-xs">
                <label className="flex flex-col gap-1">
                  <span className="text-text-muted">
                    Fração da Aposta sobre o Pote (f = {jBetFraction.toFixed(2)}x)
                  </span>
                  <input
                    type="number"
                    min={0.1}
                    max={5}
                    step={0.05}
                    value={jBetFraction}
                    onChange={(e) => setJBetFraction(Number(e.target.value) || 0.1)}
                    className="rounded-lg border border-white/10 bg-slate-900 px-2.5 py-1.5 text-white"
                  />
                </label>
              </div>
              <dl className="grid grid-cols-3 gap-3 font-mono text-xs">
                <div>
                  <dt className="text-text-muted">Flop (3 ruas)</dt>
                  <dd className="text-lg font-black text-rose-200">
                    {bluffState.data.flop_bluff_percentage.toFixed(1)}% blefe
                  </dd>
                </div>
                <div>
                  <dt className="text-text-muted">Turn (2 ruas)</dt>
                  <dd className="text-lg font-black text-amber-200">
                    {bluffState.data.turn_bluff_percentage.toFixed(1)}% blefe
                  </dd>
                </div>
                <div>
                  <dt className="text-text-muted">River (1 rua)</dt>
                  <dd className="text-lg font-black text-emerald-200">
                    {bluffState.data.river_bluff_percentage.toFixed(1)}% blefe
                  </dd>
                </div>
              </dl>
            </div>
          </div>
        </GlassPanel>
      )}

      {activeTab === 'janda-geometric' && (
        <GlassPanel className="border-white/10 p-6 sm:p-8">
          <div className="mb-6 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
            <div>
              <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">
                Dimensionamento Geométrico Multi-Rua (All-In em N Streets)
              </h2>
              <p className="text-text-muted m-0 mt-1 text-sm">
                Fração constante do pote <span className="font-mono">r = [(P + 2S)/P]^(1/n) / 2 - 1/2</span> para
                alavancagem perfeita até o river.
              </p>
            </div>
            <ProvenanceBadge mode={geoState.provenance} note={geoState.note} />
          </div>

          <div className="mb-6 grid grid-cols-1 gap-4 sm:grid-cols-3">
            <label className="flex flex-col gap-1 font-mono text-xs">
              <span className="text-text-muted">Pote Inicial (BB)</span>
              <input
                type="number"
                min={1}
                step={1}
                value={geoPot}
                onChange={(e) => setGeoPot(Number(e.target.value) || 1)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 text-white"
              />
            </label>
            <label className="flex flex-col gap-1 font-mono text-xs">
              <span className="text-text-muted">Stack Efetivo (BB)</span>
              <input
                type="number"
                min={1}
                step={1}
                value={geoStack}
                onChange={(e) => setGeoStack(Number(e.target.value) || 1)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 text-white"
              />
            </label>
            <label className="flex flex-col gap-1 font-mono text-xs">
              <span className="text-text-muted">Streets (1 a 5)</span>
              <input
                type="number"
                min={1}
                max={5}
                step={1}
                value={geoStreets}
                onChange={(e) => setGeoStreets(Number(e.target.value) || 1)}
                className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 text-white"
              />
            </label>
          </div>

          <div className="mb-5 flex flex-wrap gap-6 rounded-xl border border-indigo-400/20 bg-indigo-500/10 p-4 font-mono text-xs">
            <div>
              <span className="text-text-muted block uppercase">Sizing Geométrico Constante</span>
              <span className="text-xl font-black text-white">
                {geoState.data.pot_fraction_percentage.toFixed(2)}% do pote
              </span>
            </div>
            <div>
              <span className="text-text-muted block uppercase">Pote Final Alvo</span>
              <span className="text-xl font-black text-emerald-200">
                {geoState.data.target_final_pot.toFixed(2)} BB
              </span>
            </div>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full border-collapse text-left font-mono text-xs">
              <thead>
                <tr className="text-text-muted border-b border-white/10 text-[10px] uppercase">
                  <th className="py-2 pr-4">Street</th>
                  <th className="py-2 pr-4">Pote Inicial</th>
                  <th className="py-2 pr-4">Aposta (BB)</th>
                  <th className="py-2 pr-4">Pote se Pagar</th>
                  <th className="py-2">Stack Restante</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-white/5">
                {geoState.data.steps.map((step) => (
                  <tr key={step.street_index}>
                    <td className="py-2.5 pr-4 font-bold text-white">{step.street_name}</td>
                    <td className="text-text-muted py-2.5 pr-4">{step.starting_pot.toFixed(2)} BB</td>
                    <td className="py-2.5 pr-4 font-bold text-amber-200">{step.bet_size.toFixed(2)} BB</td>
                    <td className="text-text-muted py-2.5 pr-4">{step.final_pot_if_called.toFixed(2)} BB</td>
                    <td className="py-2.5 text-emerald-200">{step.remaining_stack_after_bet.toFixed(2)} BB</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </GlassPanel>
      )}
      {activeTab === 'pmev-frontier' && <FrontierPmevLabPanel />}
    </div>
  );
}
