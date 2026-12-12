/**
 * IDENTITY: Laboratório Toy Games (Predator Mode)
 * PATH: src/app/toy-games/page.tsx
 * ROLE: Renderizar cenários didáticos extremos de ICM para gamificação do aprendizado.
 * BINDING: embutido em `app/(public)/biblioteca/toy-games/page.tsx` como seção
 * interativa do artigo (sem <main>/h1 próprios — a casca é do ArticleShell).
 * PROVENIÊNCIA: modelo didático linear do protótipo (coeficientes ilustrativos
 * de deslocamento de bluff/defesa vs cEV); o equilíbrio calculado de verdade
 * roda nos motores Nash/CFR do simulador — este palco é intuição, não solver.
 * TELEOLOGY: Evoluir para consumir engines de NashSolver reais no navegador, testando o Risk Premium do usuário em tempo real.
 */
'use client';

import { useState } from 'react';

export type PlayerState = {
  pos: string;
  stack: string;
  rp: number;
  morph: string;
};
export type Scenario = {
  id: string;
  title: string;
  env: string;
  icon: string;
  verdict: { label: string; className: string };
  ip: PlayerState;
  oop: PlayerState;
  theory: string;
  exploit: string;
};

const SCENARIOS_DATABASE: Scenario[] = [
  {
    id: 'paradoxo',
    title: 'O Paradoxo do Valuation',
    env: 'Estrutura Padrão (Mid vs Big)',
    icon: '⚖️',
    verdict: {
      label: 'Agressão Estrangulada',
      className: 'text-rose-400 border-rose-500/30 bg-rose-950/50',
    },
    ip: {
      pos: 'BTN',
      stack: '40 bb',
      rp: 21.4,
      morph: 'Inelástico (Valor Estrito)',
    },
    oop: {
      pos: 'BB (CL)',
      stack: '55 bb',
      rp: 12.9,
      morph: 'Defensivo Condensado',
    },
    theory: `<h3 class="text-white font-bold text-xl mb-4 tracking-tight">O Instinto Traído pela Matemática</h3><p class="text-text-main leading-relaxed mb-4 text-[15px]">O senso comum dita que o BTN com 40bb possui conforto suficiente para oprimir a mesa. Contudo, o HRC revela o pesadelo: o "RP de ida" do BTN é quase o dobro do "RP de volta" do BB.</p>`,
    exploit: `<p>Se você é o BTN, a sua Desvantagem de Risco é a sua algema...</p>`,
  },
  {
    id: 'pacto',
    title: 'O Pacto Silencioso',
    env: 'Colisão de Gigantes',
    icon: '🤝',
    verdict: {
      label: 'Evitação de Ruína',
      className: 'text-indigo-400 border-indigo-500/30 bg-indigo-950/50',
    },
    ip: {
      pos: 'Vice CL',
      stack: '65 bb',
      rp: 24.5,
      morph: 'Linear Especulativo',
    },
    oop: { pos: 'CL', stack: '70 bb', rp: 23.5, morph: 'Flat Call Massivo' },
    theory: `<h3 class="text-white font-bold text-xl mb-4 tracking-tight">A Mútua Destruição Assegurada</h3><p class="text-text-main leading-relaxed mb-4 text-[15px]">Dois gigantes colidem. É essencial notar que esta dinâmica ocorre quase estritamente entre os dois CLs.</p>`,
    exploit: `<p>O GTO dita passividade. Contudo, se o seu adversário sente que deve mandar na mesa...</p>`,
  },
  {
    id: 'batata',
    title: 'O Efeito Batata Quente',
    env: 'A Dinâmica do Shove',
    icon: '🔥',
    verdict: {
      label: 'Transferência de Fardo',
      className: 'text-amber-400 border-amber-500/30 bg-amber-950/50',
    },
    ip: { pos: 'UTG (Shove)', stack: '25 bb', rp: 15, morph: 'Polar Máximo' },
    oop: {
      pos: 'BB (Call)',
      stack: '20 bb',
      rp: 19.5,
      morph: 'Bluffcatcher Rígido',
    },
    theory: `<h3 class="text-white font-bold text-xl mb-4 tracking-tight">O Peso de Agir Primeiro</h3><p class="text-text-main leading-relaxed mb-4 text-[15px]">Quando o UTG faz um open-shove direto, ele altera organicamente a utilidade da mão.</p>`,
    exploit: `<p>Se você é o Agressor, expanda zonas de shove contra adversários aterrorizados.</p>`,
  },
  {
    id: 'agonia',
    title: 'Agonia do Bluffcatcher',
    env: 'Teto do MDF (Condensado vs Polar)',
    icon: '💔',
    verdict: {
      label: 'MDF Quebrado',
      className: 'text-sky-400 border-sky-500/30 bg-sky-950/50',
    },
    ip: {
      pos: 'CL (Pot Bet)',
      stack: '80 bb',
      rp: 4.5,
      morph: 'Polar Extremado',
    },
    oop: {
      pos: 'Mid (Call)',
      stack: '30 bb',
      rp: 22,
      morph: 'Condensado Sangrante',
    },
    theory: `<h3 class="text-white font-bold text-xl mb-4 tracking-tight">O Colapso do MDF</h3><p class="text-text-main leading-relaxed mb-4 text-[15px]">A ilusão do MDF (Minimum Defense Frequency) morre aqui. O CL faz uma aposta Pot-Size. O Mid-stack tem um <em>bluffcatcher</em> puro. Em ChipEV, defenderia metade das vezes.</p><p class="text-text-main leading-relaxed mb-6 text-[15px]">No ICM, um range estritamente condensado contra um range polar com <strong>Vantagem de Risco</strong> gera dissipação de equidade absurda. A pressão de 22% obriga o Mid a "quebrar" a matemática e foldar mãos médias mecanicamente (Teto do RP).</p>`,
    exploit: `<p>O solver não só autoriza, como exige que o CL abuse dessa falha estrutural do range defensivo.</p>`,
  },
  {
    id: 'lama',
    title: 'Guerra na Lama',
    env: 'Micro vs Micro (Escada)',
    icon: '⚔️',
    verdict: {
      label: 'Fome de Laddering',
      className: 'text-emerald-400 border-emerald-500/30 bg-emerald-950/50',
    },
    ip: { pos: 'Micro', stack: '12 bb', rp: 8.5, morph: 'Push Estendido' },
    oop: { pos: 'Micro', stack: '10 bb', rp: 7.5, morph: 'Call Seletivo' },
    theory: `<h3 class="text-white font-bold text-xl mb-4 tracking-tight">O Minitorneio de Sobrevivência</h3><p class="text-text-main leading-relaxed mb-4 text-[15px]">Com gigantes monopolizando as fichas, os <em>shorts</em> jogam na lama. A probabilidade matemática de qualquer um deles cravar o torneio é nula.</p><p class="text-text-main leading-relaxed mb-6 text-[15px]">O instinto grita "ChipEV puro!". Falso. A abundância de outros shorts eleva drasticamente o <strong>EV do Fold</strong>. Cruzar os braços garante <em>laddering</em> à medida que os outros caem. A sobrevida passiva vale dólares, exigindo um prêmio de risco moderado (~8%) para justificar a abdicação dessa garantia.</p>`,
    exploit: `<p>Se o vilão sofre de aversão cega ao risco para garantir um payjump, a matemática exige que você roube os blinds agressivamente.</p>`,
  },
  {
    id: 'ameaca',
    title: 'A Ameaça Orgânica',
    env: 'Dominância Absoluta (God Mode)',
    icon: '👑',
    verdict: {
      label: 'Criação de Monstros',
      className: 'text-fuchsia-400 border-fuchsia-500/30 bg-fuchsia-950/50',
    },
    ip: {
      pos: 'God Mode (CL)',
      stack: '90 bb',
      rp: 12,
      morph: 'Polar Controlado',
    },
    oop: { pos: 'Vice', stack: '25 bb', rp: 21, morph: 'Inelástico Defensivo' },
    theory: `<h3 class="text-white font-bold text-xl mb-4 tracking-tight">O Limite do God Mode</h3><p class="text-text-main leading-relaxed mb-4 text-[15px]">O CL (90bb) ataca o Vice (25bb). O CL é imune à eliminação; a teoria linear diria que ele tem RP 0% e pode esmagar o <em>board</em>.</p><p class="text-text-main leading-relaxed mb-6 text-[15px]">Mas o torneio é orgânico. A <strong>Elasticidade do Bubble Factor</strong> intervém. Se o CL aplicar <em>hero-bluffs</em> arrogantes e dobrar o Vice, este salta para 50bb+. <strong>O CL acaba de armar o único rival capaz de usurpar o seu império.</strong> O solver impõe ~12% de RP à liderança, blindando o jogador contra o erro de criar o próprio carrasco.</p>`,
    exploit: `<p>O Vice sofre uma pressão letal de 21%. Expurgue os overbluffs contra ranges inelásticos e mude a marcha inteiramente para Thin Value.</p>`,
  },
  {
    id: 'chipev',
    title: 'O Vácuo Matemático',
    env: 'Sem Payjumps (ChipEV Puro)',
    icon: '⚙️',
    verdict: {
      label: 'MDF Perfeito',
      className: 'text-text-muted border-slate-500/30 bg-slate-900/50',
    },
    ip: { pos: 'Qualquer IP', stack: '100 bb', rp: 0, morph: 'Polar Perfeito' },
    oop: { pos: 'Qualquer OOP', stack: '100 bb', rp: 0, morph: 'Defesa Base' },
    theory: `<h3 class="text-white font-bold text-xl mb-4 tracking-tight">O Equilíbrio Linear</h3><p class="text-text-main leading-relaxed mb-4 text-[15px]">Início de torneio ou Cash Game. Não há ICM. A utilidade das fichas é estritamente linear: 1 ficha vale 1 ficha.</p><p class="text-text-main leading-relaxed mb-6 text-[15px]">O Nash Equilibrium atua como um relógio suíço. Contra uma aposta do tamanho do pote, o <strong>Alpha</strong> dita exatos 33.3% de bluffs. O <strong>MDF</strong> repousa em perfeitos 50.0%. A matemática não sofre deformações emocionais ou utilitárias.</p>`,
    exploit: `<p>Sem a proteção das bolhas de prêmios, a exploração baseia-se em punir desvios de frequência estritos com precisão mecânica.</p>`,
  },
];

export default function ToyGamesPage() {
  const [activeScenarioId, setActiveScenarioId] = useState<string | null>('paradoxo');
  const activeScenario = SCENARIOS_DATABASE.find((s) => s.id === activeScenarioId);

  // Efeito sonoro gamificado (Radar Lock) via Web Audio API (opcional/conceitual)
  const playRadarLock = () => {
    try {
      const AudioCtx =
        globalThis.AudioContext ||
        (globalThis as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
      const ctx = new AudioCtx();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.type = 'square';
      osc.frequency.setValueAtTime(800, ctx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(1200, ctx.currentTime + 0.1);
      gain.gain.setValueAtTime(0.1, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.3);
      osc.start();
      osc.stop(ctx.currentTime + 0.3);
    } catch (e) {
      console.warn('Efeito sonoro bloqueado pelo navegador:', e);
    }
  };

  const handleScenarioSelect = (scenarioId: string) => {
    setActiveScenarioId(scenarioId);
    playRadarLock();
  };

  // Motor de Dinâmicas de Nash (Adaptado do protótipo)
  const solveNashDynamics = (ip_rp: number, oop_rp: number) => {
    let defense = 50 - oop_rp * 1.4 + ip_rp * 0.3;
    let bluff = 33.3 + oop_rp * 1.1 - ip_rp * 0.8;
    defense = Math.max(0, Math.min(100, defense));
    bluff = Math.max(0, Math.min(100, bluff));
    if (ip_rp === 0 && oop_rp === 0) {
      bluff = 33.3;
      defense = 50;
    }
    return { bluff, defense };
  };

  const dynamics = activeScenario
    ? solveNashDynamics(activeScenario.ip.rp, activeScenario.oop.rp)
    : { bluff: 33.3, defense: 50 };
  const dB = dynamics.bluff - 33.3;
  const dD = dynamics.defense - 50;

  let bluffBadgeClass = 'bg-slate-800 border-slate-700 text-text-muted';
  if (dB > 0) bluffBadgeClass = 'text-sky-400 bg-sky-500/10 border-sky-500/20';
  else if (dB < 0) bluffBadgeClass = 'text-rose-400 bg-rose-500/10 border-rose-500/20';

  let defenseBadgeClass = 'bg-slate-800 border-slate-700 text-text-muted';
  if (dD > 0) defenseBadgeClass = 'text-sky-400 bg-sky-500/10 border-sky-500/20';
  else if (dD < 0) defenseBadgeClass = 'text-rose-400 bg-rose-500/10 border-rose-500/20';

  return (
    <section aria-label="Laboratório interativo Toy Games" className="px-4 py-10">
      <div className="animate-fade-up mb-16 text-center">
        <span className="mb-4 block animate-pulse font-mono text-xs tracking-widest text-red-500 uppercase">
          [ AVISO: DINÂMICAS EXCLUSIVAS DE ICM ]
        </span>
        <h2 className="font-heading mb-4 text-3xl font-bold text-white md:text-4xl">
          Toy Games:{' '}
          <span className="bg-linear-to-r from-red-500 to-orange-500 bg-clip-text text-transparent">Predator Mode</span>
        </h2>
        <p className="text-text-dim mx-auto mt-3 max-w-2xl text-xs leading-relaxed">
          Modelo didático linear do protótipo: os deslocamentos de bluff e defesa são coeficientes ilustrativos vs
          ChipEV. O equilíbrio calculado de verdade está nos motores Nash/CFR do simulador — aqui é intuição guiada, não
          solver.
        </p>
        <p className="text-text-muted mx-auto max-w-2xl text-sm italic">
          Isolando a mecânica do Risk Premium. Sinta a impunidade de agredir quando o oponente está paralisado na Death
          Zone.
        </p>
      </div>

      {/* Seleção de Cenário */}
      <div className="animate-fade-up mb-12 flex flex-wrap justify-center gap-4 [animation-delay:100ms]">
        {SCENARIOS_DATABASE.map((sc) => (
          <button
            key={sc.id}
            onClick={() => handleScenarioSelect(sc.id)}
            className={`font-heading rounded-lg border px-6 py-3 text-sm font-bold tracking-widest uppercase transition-all duration-300 ${activeScenarioId === sc.id ? 'border-indigo-500 bg-indigo-500/20 text-indigo-400 shadow-[0_0_20px_rgba(99,102,241,0.4)]' : 'text-text-muted border-white/10 bg-slate-900/50 hover:border-slate-500'}`}
          >
            <span className="mr-2">{sc.icon}</span> {sc.title}
          </button>
        ))}
      </div>

      {/* Palco do Cenário */}
      <div className="animate-fade-up mx-auto min-h-75 max-w-4xl">
        {activeScenario && (
          <div className="glass-panel border-t-4 border-indigo-500 p-8 shadow-[inset_0_0_50px_rgba(99,102,241,0.05)]">
            <div className="mb-6 flex items-start justify-between border-b border-white/5 pb-4">
              <div>
                <span className="text-text-muted rounded-md border border-slate-700/50 bg-slate-800/50 px-3 py-1.5 text-[10px] font-black tracking-widest uppercase">
                  {activeScenario.env}
                </span>
                <h2 className="mt-4 text-2xl font-bold text-white">{activeScenario.title}</h2>
              </div>
              <span
                className={`rounded border px-3 py-1 text-[10px] font-black tracking-widest uppercase ${activeScenario.verdict.className}`}
              >
                {activeScenario.verdict.label}
              </span>
            </div>

            <div className="grid grid-cols-1 gap-8 md:grid-cols-2">
              <div className="group relative overflow-hidden rounded-xl border border-sky-500/30 bg-slate-950/50 p-6">
                <div className="absolute top-0 right-0 h-32 w-32 rounded-full bg-sky-500/10 blur-3xl transition-all group-hover:bg-sky-500/20"></div>
                <h3 className="mb-4 flex items-center justify-center gap-2 font-mono text-xs tracking-widest text-sky-400 uppercase">
                  <span>IP / Agressor</span>
                </h3>
                <div className="mb-6 text-center">
                  <div className="mb-1 text-3xl font-bold text-white">{activeScenario.ip.pos}</div>
                  <div className="data-mono text-text-muted inline-block rounded-md border border-slate-800 bg-slate-900/80 px-3 py-1 text-sm font-medium">
                    Stack: {activeScenario.ip.stack}
                  </div>
                </div>

                {/* GAUGE IP */}
                <div className="relative mx-auto my-6 h-32 w-32">
                  <svg
                    viewBox="0 0 36 36"
                    className="block h-full w-full"
                    aria-label="Gauge Risco Premium IP"
                    role="img"
                  >
                    <path
                      fill="none"
                      stroke="rgba(30, 41, 59, 0.8)"
                      strokeWidth="2.5"
                      d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                    <path
                      fill="none"
                      strokeWidth="2.5"
                      strokeLinecap="round"
                      className="stroke-sky-500 drop-shadow-[0_0_8px_rgba(14,165,233,0.6)] transition-all duration-1000 ease-out"
                      strokeDasharray={`${Math.min(100, (activeScenario.ip.rp / 26) * 100)}, 100`}
                      d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                  </svg>
                  <div className="absolute inset-0 flex flex-col items-center justify-center">
                    <span className="data-mono text-3xl font-black text-white">{activeScenario.ip.rp}%</span>
                    <span className="mt-1 text-[9px] font-bold tracking-widest text-sky-400 uppercase">R. Premium</span>
                  </div>
                </div>

                <div className="text-center">
                  <p className="text-text-dim mb-2 text-[9px] font-bold tracking-widest uppercase">
                    Morfologia de Range
                  </p>
                  <span className="inline-block rounded-lg border border-sky-500/20 bg-sky-950/30 px-4 py-2 text-xs font-bold text-sky-300">
                    {activeScenario.ip.morph}
                  </span>
                </div>
              </div>

              <div className="group relative overflow-hidden rounded-xl border border-red-500/30 bg-slate-950/50 p-6">
                <div className="absolute top-0 right-0 h-32 w-32 rounded-full bg-red-500/10 blur-3xl transition-all group-hover:bg-red-500/20"></div>
                <h3 className="mb-4 flex items-center justify-center gap-2 font-mono text-xs tracking-widest text-rose-400 uppercase">
                  <span>OOP / Defensor</span>
                </h3>
                <div className="mb-6 text-center">
                  <div className="mb-1 text-3xl font-bold text-white">{activeScenario.oop.pos}</div>
                  <div className="data-mono text-text-muted inline-block rounded-md border border-slate-800 bg-slate-900/80 px-3 py-1 text-sm font-medium">
                    Stack: {activeScenario.oop.stack}
                  </div>
                </div>

                {/* GAUGE OOP */}
                <div className="relative mx-auto my-6 h-32 w-32">
                  <svg
                    viewBox="0 0 36 36"
                    className="block h-full w-full"
                    aria-label="Gauge Risco Premium OOP"
                    role="img"
                  >
                    <path
                      fill="none"
                      stroke="rgba(30, 41, 59, 0.8)"
                      strokeWidth="2.5"
                      d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                    <path
                      fill="none"
                      strokeWidth="2.5"
                      strokeLinecap="round"
                      className="stroke-rose-500 drop-shadow-[0_0_8px_rgba(225,29,72,0.6)] transition-all duration-1000 ease-out"
                      strokeDasharray={`${Math.min(100, (activeScenario.oop.rp / 26) * 100)}, 100`}
                      d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                  </svg>
                  <div className="absolute inset-0 flex flex-col items-center justify-center">
                    <span className="data-mono text-3xl font-black text-white">{activeScenario.oop.rp}%</span>
                    <span className="mt-1 text-[9px] font-bold tracking-widest text-rose-400 uppercase">
                      R. Premium
                    </span>
                  </div>
                </div>

                <div className="text-center">
                  <p className="text-text-dim mb-2 text-[9px] font-bold tracking-widest uppercase">
                    Morfologia de Range
                  </p>
                  <span className="inline-block rounded-lg border border-rose-500/20 bg-rose-950/30 px-4 py-2 text-xs font-bold text-rose-300">
                    {activeScenario.oop.morph}
                  </span>
                </div>
              </div>
            </div>

            {/* DYNAMIC FREQUENCIES PANEL */}
            <div className="mt-8 grid grid-cols-1 gap-6 md:grid-cols-2">
              {/* Alpha / Bluff */}
              <div className="rounded-xl border-x border-t-4 border-b border-white/5 border-t-sky-500 bg-slate-900/60 p-6 transition-colors hover:border-t-sky-400">
                <div className="mb-6 flex items-start justify-between">
                  <div className="space-y-1">
                    <h3 className="text-text-muted text-[11px] font-black tracking-widest uppercase">
                      Teto de Agressão
                    </h3>
                    <p className="text-text-dim text-[10px] font-bold uppercase">Frequência Ótima de Bluff</p>
                  </div>
                  <span className={`data-mono rounded border px-2 py-1 text-xs font-bold ${bluffBadgeClass}`}>
                    {dB > 0 ? '+' : ''}
                    {dB.toFixed(1)}% vs cEV
                  </span>
                </div>
                <div>
                  <div className="mb-2 flex items-baseline gap-2">
                    <span className="data-mono text-5xl font-black tracking-tighter text-white">
                      {dynamics.bluff.toFixed(1)}
                    </span>
                    <span className="text-xl font-bold text-sky-400">%</span>
                  </div>
                  <div className="mt-4 h-1.5 w-full overflow-hidden rounded-full bg-slate-800 shadow-inner">
                    <div
                      className="h-full bg-sky-500 transition-all duration-1000 ease-out"
                      ref={(el) => {
                        if (el) el.style.width = `${dynamics.bluff}%`;
                      }}
                    ></div>
                  </div>
                </div>
              </div>

              {/* MDF / Defense */}
              <div className="rounded-xl border-x border-t-4 border-b border-white/5 border-t-rose-500 bg-slate-900/60 p-6 transition-colors hover:border-t-rose-400">
                <div className="mb-6 flex items-start justify-between">
                  <div className="space-y-1">
                    <h3 className="text-text-muted text-[11px] font-black tracking-widest uppercase">
                      Ponto de Ruptura
                    </h3>
                    <p className="text-text-dim text-[10px] font-bold uppercase">Limiar de Indiferença (Call)</p>
                  </div>
                  <span className={`data-mono rounded border px-2 py-1 text-xs font-bold ${defenseBadgeClass}`}>
                    {dD > 0 ? '+' : ''}
                    {dD.toFixed(1)}% vs cEV
                  </span>
                </div>
                <div>
                  <div className="mb-2 flex items-baseline gap-2">
                    <span className="data-mono text-5xl font-black tracking-tighter text-white">
                      {dynamics.defense.toFixed(1)}
                    </span>
                    <span className="text-xl font-bold text-rose-400">%</span>
                  </div>
                  <div className="mt-4 h-1.5 w-full overflow-hidden rounded-full bg-slate-800 shadow-inner">
                    <div
                      className="h-full bg-rose-500 transition-all duration-1000 ease-out"
                      ref={(el) => {
                        if (el) el.style.width = `${dynamics.defense}%`;
                      }}
                    ></div>
                  </div>
                </div>
              </div>
            </div>

            <div className="mt-8 border-t border-white/5 pt-6">
              <div className="prose prose-invert max-w-none">{activeScenario.theory}</div>
            </div>
          </div>
        )}
      </div>
    </section>
  );
}
