'use client';

/**
 * IDENTITY: Painel de Fundamentação Teórica SOTA v8.0 GOLD
 * PATH: src/components/simulator/panels/TheoryPanel.tsx
 * ROLE: Síntese de doutrina analítica, física de assimetria, matriz SPR, frequências Nash, vetores de exploit e quiz didático.
 * AESTHETIC: SOTA Gold Standard (Proportional Containers, Glassmorphism, Zero-Overflow, Universal Scenario Adaptation).
 */

import type { Scenario, SprStage } from '@/components/simulator/solver/types';
import { calcBF, calculateRiskAdvantageDelta } from '@/components/simulator/solver/utils';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import { useEffect, useMemo, useState } from 'react';

interface TheoryPanelProps {
  scenario: Scenario;
  effectiveSprData?: SprStage[];
  effectiveStacks?: number[];
  effectiveIpRp?: number;
  effectiveOopRp?: number;
}

type TheoryLens = 'doctrine' | 'spr' | 'exploit' | 'quiz' | 'all';

export default function TheoryPanel({
  scenario,
  effectiveSprData,
  effectiveStacks,
  effectiveIpRp = 0,
  effectiveOopRp = 0,
}: Readonly<TheoryPanelProps>) {
  const [activeLens, setActiveLens] = useState<TheoryLens>('doctrine');
  const [selectedOptionId, setSelectedOptionId] = useState<string | null>(null);
  const [showFeedback, setShowFeedback] = useState(false);

  // Reset do quiz ao trocar de cenário
  useEffect(() => {
    setSelectedOptionId(null);
    setShowFeedback(false);
  }, [scenario.id]);

  const ipRp = effectiveIpRp || scenario.ipRp || 0;
  const oopRp = effectiveOopRp || scenario.oopRp || 0;
  const ipBf = calcBF(ipRp);
  const oopBf = calcBF(oopRp);
  const riskAdvantageDelta = calculateRiskAdvantageDelta(ipRp, oopRp);

  const activeSprData = useMemo(() => effectiveSprData ?? scenario.sprData ?? [], [effectiveSprData, scenario.sprData]);

  const preflopPot = useMemo(
    () => activeSprData.find((s) => s.name === 'PRE' || s.name === 'FLOP')?.potSize || 2.5,
    [activeSprData],
  );

  const effStack = useMemo(
    () => Math.min(effectiveStacks?.[0] || scenario.stacks[0] || 40, effectiveStacks?.[1] || scenario.stacks[1] || 40),
    [effectiveStacks, scenario.stacks],
  );

  const categoryBadge = useMemo(() => {
    switch (scenario.category) {
      case 'baseline':
        return {
          label: 'Referencial Base',
          border: 'border-accent-sky/30',
          text: 'text-accent-sky-light',
          bg: 'bg-accent-sky/10',
        };
      case 'toyGame':
        return {
          label: 'Toy Game SOTA',
          border: 'border-accent-amber/30',
          text: 'text-accent-amber-light',
          bg: 'bg-accent-amber/10',
        };
      case 'clinical':
      default:
        return {
          label: 'Estudo Clínico',
          border: 'border-accent-indigo/30',
          text: 'text-accent-indigo-light',
          bg: 'bg-accent-indigo/10',
        };
    }
  }, [scenario.category]);

  const hasIpAdvantage = riskAdvantageDelta > 0;
  const hasOopAdvantage = riskAdvantageDelta < 0;

  let asymmetryBadgeStyle = 'bg-white/5 border-white/10 text-text-dim';
  let asymmetryIcon = 'fa-equals';
  let asymmetryText = 'Simetria Estrita de Pressão (0.0 p.p.)';

  if (hasIpAdvantage) {
    asymmetryBadgeStyle = 'bg-accent-emerald/15 border-accent-emerald/30 text-accent-emerald';
    asymmetryIcon = 'fa-bolt-lightning';
    asymmetryText = `IP com Vantagem de Risco (+${riskAdvantageDelta.toFixed(1)} p.p.)`;
  } else if (hasOopAdvantage) {
    asymmetryBadgeStyle = 'bg-accent-rose/15 border-accent-rose/30 text-accent-rose';
    asymmetryIcon = 'fa-scale-unbalanced';
    asymmetryText = `OOP com Vantagem de Risco (${riskAdvantageDelta.toFixed(1)} p.p.)`;
  }

  return (
    <div className="glass-panel animate-sota-in bg-bg-panel/90 group/theory-root relative flex w-full flex-col gap-6 overflow-hidden rounded-3xl border border-white/10 p-4 shadow-2xl backdrop-blur-2xl sm:p-6 lg:p-7">
      {/* Ambient Lighting Orbs */}
      <div className="bg-accent-indigo/10 pointer-events-none absolute -top-32 -left-32 h-96 w-96 rounded-full blur-[120px]" />
      <div className="bg-accent-rose/10 pointer-events-none absolute -right-32 -bottom-32 h-96 w-96 rounded-full blur-[120px]" />

      {/* ═══ 1. CENÁRIO HERO & IDENTIDADE ═══ */}
      <header className="relative z-10 flex flex-col gap-3 border-b border-white/8 pb-4">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex items-center gap-2">
            <span
              className={`rounded-full border px-2.5 py-0.5 font-mono text-[0.6rem] font-bold tracking-wider uppercase ${categoryBadge.bg} ${categoryBadge.border} ${categoryBadge.text}`}
            >
              {categoryBadge.label}
            </span>
            <span className="text-text-muted rounded-full border border-white/10 bg-white/5 px-2.5 py-0.5 font-mono text-[0.6rem] font-bold tracking-wider uppercase">
              Cenário {scenario.id.toUpperCase()}
            </span>
          </div>
          <div className="flex items-center gap-2">
            <span className="bg-accent-indigo/15 text-accent-indigo-light border-accent-indigo/30 rounded-lg border px-3 py-1 text-[0.65rem] font-black tracking-widest uppercase shadow-sm">
              {scenario.verdict}
            </span>
            <span className="text-text-darker hidden text-[0.6rem] font-black tracking-[0.25em] uppercase sm:inline-block">
              Protocolo SOTA v8.0
            </span>
          </div>
        </div>

        <div className="flex flex-wrap items-baseline justify-between gap-4">
          <div>
            <h2 className="m-0 flex items-center gap-3 text-xl font-black tracking-wider text-white uppercase sm:text-2xl">
              <i className={`fa-solid ${scenario.icon || 'fa-book-open'} text-accent-indigo text-lg`} />
              <span>{scenario.narrativeTitle}</span>
            </h2>
            <p className="text-text-muted m-0 mt-0.5 text-xs font-medium sm:text-sm">
              {scenario.name} · <span className="text-text-dim italic">{scenario.narrativeSubtitle}</span>
            </p>
          </div>
        </div>
      </header>

      {/* ═══ 2. SELETOR DE LENTES TEÓRICAS (SEGMENTED CONTROL) ═══ */}
      <nav
        aria-label="Lentes teóricas do cenário"
        className="relative z-10 grid grid-cols-5 gap-1 rounded-2xl border border-white/10 bg-slate-950/80 p-1.5 shadow-inner sm:gap-2"
      >
        {[
          { id: 'doctrine', label: 'Doutrina', icon: 'fa-book-open' },
          { id: 'spr', label: 'SPR & Nash', icon: 'fa-water' },
          { id: 'exploit', label: 'Exploit', icon: 'fa-crosshairs' },
          { id: 'quiz', label: 'Quiz', icon: 'fa-graduation-cap' },
          { id: 'all', label: 'Geral', icon: 'fa-layer-group' },
        ].map((tab) => {
          const isActive = activeLens === tab.id;
          return (
            <button
              key={tab.id}
              type="button"
              onClick={() => setActiveLens(tab.id as TheoryLens)}
              className={`flex w-full cursor-pointer items-center justify-center gap-1 rounded-xl border px-1 py-2 text-[0.62rem] font-black tracking-wider uppercase transition-all duration-200 sm:gap-1.5 sm:px-2 sm:py-2.5 sm:text-[0.7rem] ${
                isActive
                  ? 'bg-accent-indigo-surface border-accent-indigo-light text-white shadow-lg ring-1 shadow-indigo-500/25 ring-white/20'
                  : 'text-text-dim border-white/5 bg-slate-900/60 hover:border-white/15 hover:bg-slate-800 hover:text-white'
              }`}
            >
              <i className={`fa-solid ${tab.icon} text-[0.65rem] ${isActive ? 'text-white' : 'text-text-dim'}`} />
              <span>{tab.label}</span>
            </button>
          );
        })}
      </nav>

      {/* ═══ 3. CONTEÚDO DAS LENTES ═══ */}
      <div className="relative z-10 flex flex-col gap-6">
        {/* ─── LENTE 1: DOUTRINA & DINÂMICA DE CONFRONTO ─── */}
        {(activeLens === 'doctrine' || activeLens === 'all') && (
          <section className="animate-sota-in flex flex-col gap-5">
            {/* Card Doutrina Analítica */}
            <div className="border-accent-indigo/20 group/doctrine hover:border-accent-indigo/40 relative overflow-hidden rounded-2xl border bg-slate-950/50 p-5 shadow-inner transition-all sm:p-6">
              <div className="mb-4 flex items-center gap-3">
                <div className="bg-accent-indigo/15 border-accent-indigo/30 text-accent-indigo-light flex h-8 w-8 items-center justify-center rounded-lg border">
                  <i className="fa-solid fa-book-open-reader text-sm" />
                </div>
                <div>
                  <h3 className="m-0 text-xs font-black tracking-wider text-white uppercase">Doutrina Analítica</h3>
                  <p className="text-text-dim m-0 font-mono text-[0.6rem] tracking-widest uppercase">
                    Fundamentação Epistêmica do Spot
                  </p>
                </div>
              </div>
              <div className="font-sans text-[0.82rem] leading-relaxed text-indigo-50/85 sm:text-[0.88rem]">
                <SotaMarkdown content={scenario.theory || 'Sem doutrina cadastrada.'} />
              </div>
            </div>

            {/* Morfologia Concreta das Posições (Dinâmica por Cenário) */}
            <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
              {/* Agressor (IP) */}
              <div className="border-accent-indigo/25 relative flex flex-col justify-between gap-3 overflow-hidden rounded-2xl border bg-slate-950/40 p-4 transition-all hover:bg-slate-950/60 sm:p-5">
                <div className="flex items-center justify-between">
                  <span className="text-accent-indigo-light flex items-center gap-1.5 font-mono text-[0.6rem] font-bold tracking-widest uppercase">
                    <i className="fa-solid fa-chess-knight text-[0.65rem]" />
                    Agressor ({scenario.ipPos})
                  </span>
                  <span className="bg-accent-indigo/15 border-accent-indigo/30 text-accent-indigo-light rounded border px-2 py-0.5 text-[0.6rem] font-bold">
                    {scenario.ipMorph || 'Agressor'}
                  </span>
                </div>
                <div className="flex items-baseline justify-between border-y border-white/5 py-2.5">
                  <div>
                    <span className="font-mono text-2xl font-black text-white tabular-nums">{ipRp.toFixed(1)}%</span>
                    <span className="text-text-dim ml-1.5 text-[0.65rem] font-bold tracking-widest uppercase">RP</span>
                  </div>
                  <div className="text-right">
                    <span className="text-accent-indigo-light font-mono text-sm font-bold tabular-nums">
                      {ipBf.toFixed(2)}x
                    </span>
                    <span className="text-text-dim ml-1 text-[0.6rem] font-bold tracking-widest uppercase">BF</span>
                  </div>
                </div>
                <p className="text-text-muted m-0 text-[0.72rem] leading-relaxed font-medium">
                  {ipRp < 15
                    ? 'Vantagem de alavancagem: custo marginal reduzido por ficha perdida permite pressionar sem risco existencial.'
                    : 'Auto-restrição: RP elevado penaliza overbets e impõe potes controlados para evitar ruína.'}
                </p>
              </div>

              {/* Defensor (OOP) */}
              <div className="border-accent-rose/25 relative flex flex-col justify-between gap-3 overflow-hidden rounded-2xl border bg-slate-950/40 p-4 transition-all hover:bg-slate-950/60 sm:p-5">
                <div className="flex items-center justify-between">
                  <span className="text-accent-rose-light flex items-center gap-1.5 font-mono text-[0.6rem] font-bold tracking-widest uppercase">
                    <i className="fa-solid fa-shield-halved text-[0.65rem]" />
                    Defensor ({scenario.oopPos})
                  </span>
                  <span className="bg-accent-rose/15 border-accent-rose/30 text-accent-rose-light rounded border px-2 py-0.5 text-[0.6rem] font-bold">
                    {scenario.oopMorph || 'Defensor'}
                  </span>
                </div>
                <div className="flex items-baseline justify-between border-y border-white/5 py-2.5">
                  <div>
                    <span className="font-mono text-2xl font-black text-white tabular-nums">{oopRp.toFixed(1)}%</span>
                    <span className="text-text-dim ml-1.5 text-[0.65rem] font-bold tracking-widest uppercase">RP</span>
                  </div>
                  <div className="text-right">
                    <span className="text-accent-rose-light font-mono text-sm font-bold tabular-nums">
                      {oopBf.toFixed(2)}x
                    </span>
                    <span className="text-text-dim ml-1 text-[0.6rem] font-bold tracking-widest uppercase">BF</span>
                  </div>
                </div>
                <p className="text-text-muted m-0 text-[0.72rem] leading-relaxed font-medium">
                  {oopRp > 25
                    ? 'Paralisia estrutural: custo catastrófico da colisão all-in obriga o abandono do MDF tradicional em favor de overfold seletivo.'
                    : 'Defesa resiliente: RP controlado permite defender ranges mais amplos sem comprometimento terminal.'}
                </p>
              </div>
            </div>

            {/* Diagnóstico de Assimetria Direcional */}
            <div className="flex flex-col items-start justify-between gap-3 rounded-2xl border border-white/8 bg-slate-950/60 p-4 sm:flex-row sm:items-center">
              <div className="flex items-center gap-3">
                <div
                  className={`flex h-9 w-9 items-center justify-center rounded-xl border text-sm ${asymmetryBadgeStyle}`}
                >
                  <i className={`fa-solid ${asymmetryIcon}`} />
                </div>
                <div>
                  <p className="text-text-dim m-0 font-mono text-[0.6rem] font-bold tracking-wider uppercase">
                    Vetor de Assimetria de Risco · ΔRP (IP → OOP)
                  </p>
                  <p className="m-0 text-xs font-black text-white sm:text-sm">{asymmetryText}</p>
                </div>
              </div>
              <div className="text-left sm:text-right">
                <span className="text-text-dim block font-mono text-[0.6rem] tracking-wider uppercase">
                  Veredito Estrutural
                </span>
                <span className="text-accent-indigo-light font-mono text-xs font-bold">{scenario.verdict}</span>
              </div>
            </div>
          </section>
        )}

        {/* ─── LENTE 2: DISSIPAÇÃO DE RISCO (SPR & FREQUÊNCIAS NASH) ─── */}
        {(activeLens === 'spr' || activeLens === 'all') && (
          <section className="animate-sota-in flex flex-col gap-5">
            {/* Tabela de Diluição de SPR */}
            <div className="flex flex-col gap-4 rounded-2xl border border-white/8 bg-slate-950/50 p-5">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2.5">
                  <i className="fa-solid fa-water text-accent-sky text-sm" />
                  <h3 className="m-0 text-xs font-black tracking-wider text-white uppercase">
                    Matriz de Dissipação de Risco (SPR)
                  </h3>
                </div>
                <span className="text-text-dim font-mono text-[0.6rem] tracking-widest uppercase">
                  Amortecimento Termodinâmico
                </span>
              </div>

              <div className="no-scrollbar overflow-x-auto rounded-xl border border-white/5">
                <table className="w-full text-left font-mono text-xs tabular-nums">
                  <thead className="text-text-dim bg-white/5 text-[0.6rem] tracking-wider uppercase">
                    <tr>
                      <th className="p-3 pl-4 font-bold">Street</th>
                      <th className="p-3 font-bold">Pote (BB)</th>
                      <th className="p-3 text-center font-bold">Stack Res.</th>
                      <th className="p-3 text-center font-bold">Fator SPR</th>
                      <th className="p-3 pr-4 text-right font-bold">RP Residual</th>
                    </tr>
                  </thead>
                  <tbody className="text-text-muted divide-y divide-white/5">
                    {activeSprData.map((stage) => {
                      const investido = Math.max(0, (stage.potSize - preflopPot) / 2);
                      const residual = Math.max(0, effStack - investido);
                      const sprValue = stage.potSize > 0 ? residual / stage.potSize : Infinity;
                      const sprText = sprValue === Infinity ? '∞' : sprValue.toFixed(1);
                      let sprColor = 'text-accent-rose';
                      if (sprValue >= 4) {
                        sprColor = 'text-accent-emerald';
                      } else if (sprValue >= 1.5) {
                        sprColor = 'text-accent-amber';
                      }

                      return (
                        <tr key={stage.name} className="transition-colors hover:bg-white/5">
                          <td className="text-accent-sky p-3 pl-4 font-bold tracking-wider uppercase">{stage.name}</td>
                          <td className="p-3 font-black text-white">{stage.potSize.toFixed(1)}</td>
                          <td className="text-text-dim p-3 text-center">{residual.toFixed(1)}</td>
                          <td className={`p-3 text-center font-black ${sprColor}`}>{sprText}</td>
                          <td className="p-3 pr-4 text-right font-black text-white">{stage.rpValue.toFixed(1)}%</td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>
              <p className="text-text-dim m-0 text-[0.68rem] leading-relaxed italic">
                O SPR amortece a gravidade do ICM à medida que o pote se agiganta em relação aos stacks remanescentes.
              </p>
            </div>

            {/* Blueprint de Frequências Nash por Street */}
            {scenario.defaultStreetFreqs && (
              <div className="flex flex-col gap-4 rounded-2xl border border-white/8 bg-slate-950/50 p-5">
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-2.5">
                    <i className="fa-solid fa-chart-column text-accent-emerald text-sm" />
                    <h3 className="m-0 text-xs font-black tracking-wider text-white uppercase">
                      Blueprint de Equilíbrio Nash (Ações por Street)
                    </h3>
                  </div>
                  <span className="text-text-dim font-mono text-[0.6rem] tracking-widest uppercase">
                    Frequências Canônicas
                  </span>
                </div>

                <div className="grid grid-cols-1 gap-3 md:grid-cols-3">
                  {(['flop', 'turn', 'river'] as const).map((streetKey) => {
                    const freqs = scenario.defaultStreetFreqs[streetKey];
                    if (!freqs) return null;

                    return (
                      <div
                        key={streetKey}
                        className="flex flex-col gap-2.5 rounded-xl border border-white/5 bg-black/30 p-3.5"
                      >
                        <div className="flex items-center justify-between border-b border-white/5 pb-1.5">
                          <span className="text-accent-emerald text-[0.65rem] font-black tracking-widest uppercase">
                            {streetKey.toUpperCase()}
                          </span>
                          <span className="text-text-darker font-mono text-[0.6rem] uppercase">IP vs OOP</span>
                        </div>

                        {/* Agressor (IP) */}
                        <div className="space-y-1">
                          <div className="text-text-dim flex justify-between font-mono text-[0.6rem]">
                            <span>IP Check: {freqs.ip_check}%</span>
                            <span>B.Small: {freqs.ip_bet_small}%</span>
                            <span>B.Large: {freqs.ip_bet_large}%</span>
                          </div>
                          <div className="flex h-2 w-full overflow-hidden rounded-full bg-white/5">
                            <div
                              style={{ width: `${freqs.ip_check}%` }}
                              className="bg-slate-500 transition-all"
                              title={`Check ${freqs.ip_check}%`}
                            />
                            <div
                              style={{ width: `${freqs.ip_bet_small}%` }}
                              className="bg-accent-indigo transition-all"
                              title={`Bet Small ${freqs.ip_bet_small}%`}
                            />
                            <div
                              style={{ width: `${freqs.ip_bet_large}%` }}
                              className="bg-accent-rose transition-all"
                              title={`Bet Large ${freqs.ip_bet_large}%`}
                            />
                          </div>
                        </div>

                        {/* Defensor (OOP) */}
                        <div className="space-y-1">
                          <div className="text-text-dim flex justify-between font-mono text-[0.6rem]">
                            <span>OOP Call: {freqs.oop_call}%</span>
                            <span>Fold: {freqs.oop_fold}%</span>
                            <span>Raise: {freqs.oop_raise}%</span>
                          </div>
                          <div className="flex h-2 w-full overflow-hidden rounded-full bg-white/5">
                            <div
                              style={{ width: `${freqs.oop_call}%` }}
                              className="bg-accent-emerald transition-all"
                              title={`Call ${freqs.oop_call}%`}
                            />
                            <div
                              style={{ width: `${freqs.oop_fold}%` }}
                              className="bg-rose-950 transition-all"
                              title={`Fold ${freqs.oop_fold}%`}
                            />
                            <div
                              style={{ width: `${freqs.oop_raise}%` }}
                              className="bg-accent-amber transition-all"
                              title={`Raise ${freqs.oop_raise}%`}
                            />
                          </div>
                        </div>
                      </div>
                    );
                  })}
                </div>
              </div>
            )}
          </section>
        )}

        {/* ─── LENTE 3: VETORES DE EXPLOIT & DIRETRIZES ─── */}
        {(activeLens === 'exploit' || activeLens === 'all') && (
          <section className="animate-sota-in flex flex-col gap-4">
            <div className="flex items-center justify-between border-b border-white/5 pb-2">
              <div className="flex items-center gap-2">
                <i className="fa-solid fa-crosshairs text-accent-amber text-sm" />
                <h3 className="m-0 text-xs font-black tracking-wider text-white uppercase">
                  Diretrizes Estratégicas & Vetores de Exploit
                </h3>
              </div>
              <span className="text-text-dim font-mono text-[0.6rem] tracking-widest uppercase">
                {scenario.exploit.length} Vetores Acionáveis
              </span>
            </div>

            <div className="grid grid-cols-1 gap-3">
              {scenario.exploit.map((rule, idx) => (
                <div
                  key={rule.slice(0, 20)}
                  className="border-accent-amber/20 hover:border-accent-amber/40 group relative flex items-start gap-4 overflow-hidden rounded-2xl border bg-slate-950/50 p-4 transition-all sm:p-5"
                >
                  <div className="bg-accent-amber-surface/10 border-accent-amber/30 text-accent-amber flex h-8 w-8 shrink-0 items-center justify-center rounded-xl border font-mono text-xs font-black">
                    0{idx + 1}
                  </div>
                  <div className="flex-1">
                    <span className="text-accent-amber-light mb-1 block font-mono text-[0.6rem] font-bold tracking-widest uppercase">
                      Vetor Tático 0{idx + 1}
                    </span>
                    <p className="text-text-bright m-0 text-xs leading-relaxed font-medium sm:text-sm">{rule}</p>
                  </div>
                </div>
              ))}
            </div>

            <div className="text-text-muted flex items-center gap-3 rounded-xl border border-white/5 bg-black/30 p-4 text-[0.72rem] leading-relaxed">
              <i className="fa-solid fa-lightbulb text-accent-amber shrink-0 text-base" />
              <span>
                <strong>Princípio PMev:</strong> No poker de torneios, a exploração não é adivinhação; é a punição
                matemática de oponentes que não ajustam seus ranges à assimetria gravitacional do ICM.
              </span>
            </div>
          </section>
        )}

        {/* ─── LENTE 4: CHECKPOINT DIDÁTICO (QUIZ INTERATIVO) ─── */}
        {(activeLens === 'quiz' || activeLens === 'all') && scenario.quiz && (
          <section className="animate-sota-in flex flex-col gap-4">
            <div className="border-accent-indigo/30 relative flex flex-col gap-5 overflow-hidden rounded-2xl border bg-slate-950/60 p-5 shadow-xl sm:p-6">
              <div className="flex items-center justify-between border-b border-white/8 pb-3">
                <div className="flex items-center gap-2.5">
                  <i className="fa-solid fa-graduation-cap text-accent-indigo text-sm" />
                  <h3 className="m-0 text-xs font-black tracking-wider text-white uppercase">
                    Laboratório de Retenção Teórica
                  </h3>
                </div>
                <span className="text-accent-indigo-light font-mono text-[0.6rem] tracking-widest uppercase">
                  Quiz Interativo
                </span>
              </div>

              {/* Pergunta */}
              <div>
                <span className="text-text-dim mb-1.5 block font-mono text-[0.6rem] font-bold tracking-wider uppercase">
                  Desafio Conceitual
                </span>
                <p className="m-0 text-sm leading-snug font-bold text-white sm:text-base">{scenario.quiz.question}</p>
              </div>

              {/* Alternativas */}
              <div className="grid grid-cols-1 gap-2.5">
                {scenario.quiz.options.map((option, index) => {
                  const optId = option.id || String.fromCodePoint(65 + index);
                  const isSelected = selectedOptionId === optId;
                  let buttonStyle = 'bg-white/5 border-white/10 text-text-muted hover:bg-white/10 hover:text-white';

                  if (showFeedback) {
                    if (option.isCorrect) {
                      buttonStyle = 'bg-accent-emerald/20 border-accent-emerald text-accent-emerald font-bold';
                    } else if (isSelected && !option.isCorrect) {
                      buttonStyle = 'bg-accent-rose/20 border-accent-rose text-accent-rose font-bold';
                    } else {
                      buttonStyle = 'opacity-40 bg-white/5 border-white/5 text-text-dim';
                    }
                  } else if (isSelected) {
                    buttonStyle = 'bg-accent-indigo/25 border-accent-indigo text-white font-bold';
                  }

                  return (
                    <button
                      key={optId}
                      type="button"
                      disabled={showFeedback}
                      onClick={() => {
                        setSelectedOptionId(optId);
                        setShowFeedback(true);
                      }}
                      className={`flex w-full cursor-pointer items-center justify-between gap-3 rounded-xl border p-3.5 text-left text-xs transition-all duration-200 sm:text-sm ${buttonStyle}`}
                    >
                      <div className="flex items-center gap-3">
                        <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-lg border border-white/10 bg-black/40 font-mono text-xs font-black">
                          {optId}
                        </span>
                        <span className="leading-snug">{option.text}</span>
                      </div>
                      {showFeedback && option.isCorrect && (
                        <i className="fa-solid fa-circle-check text-accent-emerald shrink-0 text-base" />
                      )}
                      {showFeedback && isSelected && !option.isCorrect && (
                        <i className="fa-solid fa-circle-xmark text-accent-rose shrink-0 text-base" />
                      )}
                    </button>
                  );
                })}
              </div>

              {/* Feedback Didático e Explicação */}
              {showFeedback && (
                <div className="animate-sota-in flex flex-col gap-3 rounded-xl border border-white/10 bg-black/40 p-4">
                  <div className="flex items-center justify-between">
                    <span className="text-accent-indigo-light flex items-center gap-2 font-mono text-[0.65rem] font-bold tracking-widest uppercase">
                      <i className="fa-solid fa-brain" />
                      <span>Fundamentação Teórica</span>
                    </span>
                    <button
                      type="button"
                      onClick={() => {
                        setSelectedOptionId(null);
                        setShowFeedback(false);
                      }}
                      className="text-text-dim cursor-pointer font-mono text-[0.62rem] font-bold underline hover:text-white"
                    >
                      Tentar Novamente
                    </button>
                  </div>
                  <p className="text-text-muted m-0 text-xs leading-relaxed font-medium sm:text-[0.82rem]">
                    {scenario.quiz.explanation}
                  </p>
                </div>
              )}
            </div>
          </section>
        )}
      </div>
    </div>
  );
}
