import type { Metadata } from 'next';
import Link from 'next/link';
import { ROUTES } from '@/constants/routes';
import dynamic from 'next/dynamic';
import { DownwardDriftWidget } from '@/components/home/DownwardDriftWidget';
import { ModuleExplorer } from '@/components/home/ModuleExplorer';

const HomeVideo = dynamic(() => import('@/components/home/HomeVideo').then((m) => m.HomeVideo), {
  loading: () => <div className="bg-light-surface aspect-video w-full rounded-md" aria-hidden="true" />,
});

export const metadata: Metadata = {
  title: {
    absolute: 'Raphael Vitoi | Nexus — ICM Pós-Flop, Risk Premium & PMev',
  },
  description:
    'A Nova Fronteira do Edge no Poker de Torneios: Geometria do Risco, Teoria da Perspectiva Matemática (PMev), Aulas SOTA e Laboratórios GTO/CFR.',
};

/* ─── Tokens (sistema light de globals.css) ───────────────────────────────
   canvas    --color-light-canvas      (paper white, warm)
   surface   --color-light-surface     (lifted surface)
   ink       --color-light-text-main   (near-black)
   body      --color-light-text-main   (emphasis; muted abaixo p/ secundario)
   muted     --color-light-text-muted  (secondary / labels)
   border    --color-light-border      (hair-line)
   gold      --color-light-text-accent (single warm accent)
   ─────────────────────────────────────────────────────────────────────────── */

export default function Home() {
  return (
    <div data-surface="editorial" className="light-page font-body text-light-text-main min-h-screen overflow-x-hidden">
      {/* ════════════════════════════════════════════════════════════
          HERO — Classical Mastpiece
      ════════════════════════════════════════════════════════════ */}
      <section className="relative flex flex-col items-center overflow-hidden px-6 pt-32 pb-20 text-center sm:pt-40 sm:pb-24 lg:pt-52 lg:pb-36">
        {/* Subtle Fibonacci watermark in background */}
        <div className="pointer-events-none absolute top-10 right-10 opacity-[0.03] select-none">
          <svg width="450" height="450" viewBox="0 0 320 320" fill="none" aria-hidden="true">
            <path d="M 320 320 Q 320 160 160 160" stroke="var(--color-light-text-main)" strokeWidth="0.6" fill="none" />
            <path d="M 160 160 Q 160 260 60 260" stroke="var(--color-light-text-main)" strokeWidth="0.5" fill="none" />
            <path d="M 60 260 Q 60 222 98 222" stroke="var(--color-light-text-main)" strokeWidth="0.5" fill="none" />
            <path d="M 98 222 Q 122 222 122 184" stroke="var(--color-light-text-main)" strokeWidth="0.4" fill="none" />
          </svg>
        </div>

        {/* Eyebrow */}
        <div className="mb-8 flex items-center gap-5 opacity-75 sm:mb-12">
          <div className="bg-light-text-main h-px w-8.5" />
          <span className="text-light-text-main font-mono text-xs tracking-[0.14em] uppercase">
            Poker Racional · Risk Premium Edition
          </span>
          <div className="bg-light-text-main h-px w-8.5" />
        </div>

        {/* Monumental Pacioli Logo */}
        <div className="relative mb-10 flex items-center justify-center sm:mb-14">
          <svg
            width="120"
            height="120"
            viewBox="0 0 24 24"
            fill="none"
            className="opacity-80 transition-all duration-700 hover:scale-105"
            aria-label="Logo Pacioli - Poker Racional"
            role="img"
          >
            <circle cx="12" cy="12" r="11" stroke="var(--color-light-text-accent)" strokeWidth="0.6" />
            <polygon points="12,1.5 22.5,12 12,22.5 1.5,12" stroke="var(--color-light-text-main)" strokeWidth="0.6" />
            <rect
              x="4.2"
              y="4.2"
              width="15.6"
              height="15.6"
              stroke="var(--color-light-text-accent)"
              strokeWidth="0.45"
              strokeOpacity="0.7"
            />
            <line
              x1="12"
              y1="1"
              x2="12"
              y2="23"
              stroke="var(--color-light-text-main)"
              strokeWidth="0.4"
              strokeDasharray="1 1.5"
            />
            <line
              x1="1"
              y1="12"
              x2="23"
              y2="12"
              stroke="var(--color-light-text-main)"
              strokeWidth="0.4"
              strokeDasharray="1 1.5"
            />
            <line
              x1="4.2"
              y1="4.2"
              x2="19.8"
              y2="19.8"
              stroke="var(--color-light-text-accent)"
              strokeWidth="0.3"
              strokeOpacity="0.4"
            />
            <line
              x1="19.8"
              y1="4.2"
              x2="4.2"
              y2="19.8"
              stroke="var(--color-light-text-accent)"
              strokeWidth="0.3"
              strokeOpacity="0.4"
            />
            <circle cx="12" cy="12" r="1.2" fill="var(--color-light-text-main)" />
          </svg>
        </div>

        {/* Primary headline */}
        <h1 className="font-display text-light-text-main mb-8 max-w-[18ch] text-[clamp(2.8rem,8vw,6.5rem)] leading-[1.05] tracking-tight">
          O Edge Mudou
          <br />
          de Lugar.
        </h1>

        {/* Subheadline */}
        <p className="text-light-text-main mx-auto mb-6 max-w-xl text-[clamp(1.1rem,1.8vw,1.35rem)] leading-[1.8] font-normal">
          Jogar ChipEV em spots de mesa final pode custar{' '}
          <span className="text-light-text-main font-bold">uma fatia relevante do seu ROI</span> — e a maioria dos
          profissionais ainda não sabe disso.
        </p>

        {/* Tertiary line */}
        <p className="text-light-text-muted mb-4 font-mono text-xs tracking-[0.14em] uppercase">
          ICM Pós-Flop · Downward Drift · Risk Premium
        </p>

        {/* Lastro visível da tese + glossário (O5 Goldfish) */}
        <p className="text-light-text-muted mb-10 text-sm sm:mb-14">
          A matemática por trás:{' '}
          <Link
            href="/biblioteca/geometria-do-risco"
            className="text-light-text-main font-bold underline underline-offset-4"
          >
            Geometria do Risco
          </Link>{' '}
          ·{' '}
          <Link href="/aulas/conceitos-icm" className="text-light-text-main font-bold underline underline-offset-4">
            O que é ICM? Glossário
          </Link>
        </p>

        {/* CTAs */}
        <div className="relative z-10 flex flex-col items-center justify-center gap-4 sm:flex-row">
          <Link
            href="/simulador"
            className="bg-light-text-main text-light-canvas flex items-center gap-2.5 rounded-md px-8.5 py-3.75 font-mono text-sm tracking-[0.14em] uppercase shadow-[0_4px_16px_rgba(13,12,10,0.05)] transition-all duration-300 hover:bg-[var(--color-light-text-main)] hover:shadow-[0_8px_24px_rgba(13,12,10,0.1)]"
          >
            <i className="fa-solid fa-scale-unbalanced text-light-text-accent" /> Simulador Mestre
          </Link>
          <Link
            href="/simulador/gto-cfr"
            className="border-light-border text-light-text-main hover:text-light-text-main flex items-center gap-2.5 rounded-md border bg-transparent px-8.5 py-3.75 font-mono text-sm tracking-[0.14em] uppercase transition-all duration-300 hover:border-[var(--color-light-text-main)]"
          >
            <i className="fa-solid fa-network-wired text-light-text-accent" /> Laboratório CFR
          </Link>
          <Link
            href="/biblioteca"
            className="border-light-canvas text-light-text-muted hover:text-light-text-main flex items-center gap-2.5 rounded-md border bg-transparent px-8.5 py-3.75 font-mono text-sm tracking-[0.14em] uppercase transition-all duration-300 hover:border-[var(--color-light-border)]"
          >
            <i className="fa-solid fa-book-open" /> Biblioteca
          </Link>
        </div>
      </section>

      {/* ── rule ── */}
      <Rule />

      {/* ════════════════════════════════════════════════════════════
          A "MENTIRA" DO ICM
      ════════════════════════════════════════════════════════════ */}
      <Section>
        <div className="grid grid-cols-1 items-center gap-16 lg:grid-cols-[1.2fr_1fr]">
          {/* Left */}
          <div className="space-y-8">
            <Label>A Tese Central</Label>
            <h2 className="font-display text-light-text-main text-[clamp(2rem,3.5vw,2.8rem)] leading-[1.1] tracking-tight">
              A "Mentira" do ICM Tradicional
            </h2>
            <div className="h-px w-10 bg-[var(--color-light-text-accent)]" />
            <div className="text-light-text-main space-y-6 text-[1.12rem] leading-[1.85]">
              <p>
                Se você é como a maioria dos regulares de MTT, aprendeu que o ICM é um simples interruptor que "liga" na
                bolha ou na mesa final. Estudou tabelas de Push/Fold. Dominou o HRC e o ICMIZER.
              </p>
              <p>
                <span className="text-light-text-main font-bold">A verdade é dura:</span> o poker evoluiu, e o seu edge
                no pré-flop está desaparecendo. Hoje, os solvers resolveram essa dinâmica — o gap de habilidade real no
                pré-flop é mínimo.
              </p>
              <p className="text-light-text-main font-serif text-[1.18rem] leading-[1.75] italic">
                O ICM Pós-Flop e o Paradigma da Perspectiva Matemática definem a nova fronteira de lucratividade.
              </p>
            </div>
          </div>

          {/* Right — Drift Widget */}
          <DownwardDriftWidget />
        </div>
      </Section>

      <Rule />

      {/* ════════════════════════════════════════════════════════════
          O CUSTO INVISÍVEL
      ════════════════════════════════════════════════════════════ */}
      <Section>
        <div className="grid grid-cols-1 items-start gap-16 lg:grid-cols-[300px_1fr]">
          <div className="space-y-5">
            <Label>Telemetria</Label>
            <h2 className="font-display text-light-text-main text-[clamp(2rem,3vw,2.5rem)] leading-[1.1] tracking-tight">
              O Custo
              <br />
              Invisível
            </h2>
            <p className="text-light-text-muted font-mono text-xs tracking-[0.14em] uppercase">GTO Wizard Data</p>
          </div>
          <div className="text-light-text-main space-y-6 pt-2 text-[1.12rem] leading-[1.85]">
            <blockquote className="text-light-text-main border-l-2 border-[var(--color-light-text-accent)] pl-6 font-serif text-[1.2rem] leading-[1.75] italic">
              "Jogar uma estratégia padrão de ChipEV em spots de mesa final custa, em média, 10% a 12% de todo o buy-in
              do torneio em $EV."
            </blockquote>
            <p>
              Em potes 3-bet, o erro pode passar de 30% do valor da jogada — o valor exato depende do spot, e o
              simulador abaixo calcula o seu caso.
            </p>
            <p>
              Você grindou por 8 horas. Chegou na FT. E em duas decisões de c-bet mal calibradas, devolveu todo o lucro
              esperado do torneio. Não porque jogou "mal", mas porque utilizou a matemática errada.
            </p>
          </div>
        </div>
      </Section>

      <Rule />

      {/* ════════════════════════════════════════════════════════════
          VIDEO — Gallery Frame
      ════════════════════════════════════════════════════════════ */}
      <Section>
        <div className="space-y-12">
          <div className="space-y-4 text-center">
            <EyebrowCentered>Transmissão Técnica</EyebrowCentered>
            <h2 className="font-display text-light-text-main text-center text-[clamp(1.8rem,3.5vw,2.8rem)] tracking-tight">
              Comentários Estratégicos
            </h2>
            <p className="text-light-text-main mx-auto max-w-lg text-[1.1rem] leading-[1.8] font-normal">
              Mergulho audiovisual na física do poker sob pressão de ICM e a simulação de Toy-Games.
            </p>
          </div>

          {/* Gallery frame video wrap */}
          <HomeVideo />
        </div>
      </Section>

      <Rule />

      {/* ════════════════════════════════════════════════════════════
          O MAPA
      ════════════════════════════════════════════════════════════ */}
      <Section>
        <div className="space-y-16">
          <div className="space-y-4 text-center">
            <EyebrowCentered>O Mapa</EyebrowCentered>
            <h2 className="font-display text-light-text-main text-center text-[clamp(1.8rem,3.5vw,2.8rem)] tracking-tight">
              ICM Pós-Flop — A Fronteira
            </h2>
            <p className="text-light-text-main mx-auto max-w-lg text-[1.1rem] leading-[1.8] font-normal">
              Não tabelas de push/fold. A física do jogo pós-flop sob pressão extrema de mesas finais.
            </p>
          </div>

          <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
            {[
              {
                num: 'I',
                title: 'O Downward Drift',
                desc: 'A heurística que ajusta automaticamente seus sizings e frequências para a realidade do ICM pós-flop, evitando vazamento silencioso de $EV.',
              },
              {
                num: 'II',
                title: 'Toy-Games de Laboratório',
                desc: 'Cenários puros para provar matematicamente conceitos contra-intuitivos — às vezes, quem tem menos risco deve foldar mais.',
              },
              {
                num: 'III',
                title: 'O Teto do Risk Premium',
                desc: 'Por que overbluffar o Chip Leader é suicídio matemático, e onde está o limite preciso da agressão e do fold-equity.',
              },
              {
                num: 'IV',
                title: 'A Mesa como Organismo',
                desc: 'Como uma colisão de all-in entre dois oponentes altera instantaneamente a utilidade do seu próprio stack, sem você tocar nas fichas.',
              },
            ].map((p) => (
              <PillarCard key={p.num} num={p.num} title={p.title} desc={p.desc} />
            ))}
          </div>
        </div>
      </Section>

      <Rule />

      {/* ════════════════════════════════════════════════════════════
          EMENTA 5 MÓDULOS — Fibonacci Scale
      ════════════════════════════════════════════════════════════ */}
      <Section>
        <div className="space-y-16">
          <div className="space-y-4 text-center">
            <EyebrowCentered>Estrutura de Ensino</EyebrowCentered>
            <h2 className="font-display text-light-text-main text-center text-[clamp(1.8rem,3.5vw,2.8rem)] tracking-tight">
              Ementa Completa — 5 Módulos
            </h2>
            <p className="text-light-text-main mx-auto max-w-xl text-[1.1rem] leading-[1.8] font-normal">
              Uma jornada técnica do problema à aplicação prática de estratégias não-lineares.
            </p>
          </div>

          <ModuleExplorer />
        </div>
      </Section>

      <Rule />

      {/* ════════════════════════════════════════════════════════════
          DIFERENCIAIS
      ════════════════════════════════════════════════════════════ */}
      <Section>
        <div className="space-y-16">
          <div className="space-y-4 text-center">
            <EyebrowCentered>Diferenciação</EyebrowCentered>
            <h2 className="font-display text-light-text-main text-center text-[clamp(1.8rem,3.5vw,2.8rem)] tracking-tight">
              Por que o Poker Racional é Diferente?
            </h2>
          </div>
          <div className="grid grid-cols-1 gap-6 md:grid-cols-3">
            {[
              {
                num: 'I',
                title: 'Metodologia de Toy-Games',
                desc: 'Isolamento cirúrgico de variáveis para construir intuição profunda antes de aplicá-las a situações de jogo complexo.',
              },
              {
                num: 'II',
                title: 'Conceitos Nomeados Próprios',
                desc: 'Termos e heurísticas originais: Teto do Risk Premium, Downward Drift, Vantagem de Risco.',
              },
              {
                num: 'III',
                title: 'ICM Pós-Flop como Tese',
                desc: 'Focamos na maior e mais inexplorada fronteira de ROI: o pós-flop sob pressão de mesas finais.',
              },
              {
                num: 'IV',
                title: 'Crítica Fundamentada a Solvers',
                desc: 'Entender solvers como mapa, não território, para explorar erros humanos com precisão analítica.',
              },
              {
                num: 'V',
                title: 'Conexões Interdisciplinares',
                desc: 'Prospect Theory, Teoria dos Sistemas e Nash sob lentes estruturais — embasando cada ação técnica.',
                wide: true,
              },
            ].map((p) => (
              <PillarCard key={p.num} num={p.num} title={p.title} desc={p.desc} {...(p.wide ? { wide: true } : {})} />
            ))}
          </div>
        </div>
      </Section>

      <Rule />

      {/* ════════════════════════════════════════════════════════════
          SUÍTE DE FERRAMENTAS VISUAIS & MOTORES SOTA
      ════════════════════════════════════════════════════════════ */}
      <Section>
        <div className="space-y-16">
          <div className="space-y-4 text-center">
            <EyebrowCentered>Motores e Laboratórios Gráficos</EyebrowCentered>
            <h2 className="font-display text-light-text-main text-center text-[clamp(1.8rem,3.5vw,2.8rem)] tracking-tight">
              Cockpit de Ferramentas Visuais SOTA
            </h2>
            <p className="text-light-text-main mx-auto max-w-xl text-[1.1rem] leading-[1.8] font-normal">
              Motores interativos com renderização gráfica vetorial, aceleração WebAssembly e modelagem Bayesiana em
              tempo real.
            </p>
          </div>

          <div className="grid grid-cols-1 gap-6 md:grid-cols-3">
            {[
              {
                icon: 'fa-calculator',
                tag: 'Motor Principal · 9-Max',
                title: 'Topologia Visual da Mesa',
                desc: 'Mesa interativa em feltro com cálculo de equidade, fichas 3D dinâmicas, sizing tático e comparação direta de linhas ICMev vs ChipEV.',
                href: '/simulador',
                btnText: 'Acessar Laboratório Mestre',
              },
              {
                icon: 'fa-atom',
                tag: 'Física de Risco',
                title: 'Matriz de Distorções ICM',
                desc: 'Mapeamento contínuo da convexidade do prêmio, distorções de pot odds e o colapso da Minimal Defense Frequency sob pressão de bolha.',
                href: '/simulador/distorcoes',
                btnText: 'Explorar Distorções',
              },
              {
                icon: 'fa-network-wired',
                tag: 'IA & Teoria dos Jogos',
                title: 'Heatmap 13x13 & CFR+',
                desc: 'Matriz de 169 spots com dimensionamento geométrico Janda multirua, previsão preditiva TimesFM e exportação de ranges em notação formal.',
                href: '/simulador/gto-cfr',
                btnText: 'Laboratório CFR+',
              },
            ].map((tool) => (
              <div
                key={tool.title}
                className="group border-light-border bg-light-surface flex flex-col justify-between rounded-xl border px-6 py-8 sm:p-12 lg:p-16 shadow-[0_4px_20px_rgba(13,12,10,0.02)] transition-all duration-500 hover:border-[var(--color-light-text-accent)]/60 hover:shadow-[0_8px_32px_rgba(176,148,96,0.08)]"
              >
                <div className="space-y-4">
                  <div className="flex items-center justify-between">
                    <div className="bg-light-text-main text-light-text-accent flex h-10 w-10 items-center justify-center rounded-lg shadow-sm">
                      <i className={`fa-solid ${tool.icon} text-sm`} />
                    </div>
                    <span className="text-light-text-accent font-mono text-[0.68rem] font-bold tracking-[0.14em] uppercase">
                      {tool.tag}
                    </span>
                  </div>
                  <h3 className="font-display text-light-text-main text-lg font-bold tracking-tight">{tool.title}</h3>
                  <p className="text-light-text-main font-serif text-[0.98rem] leading-[1.7]">{tool.desc}</p>
                </div>
                <div className="border-light-canvas mt-6 border-t pt-6">
                  <Link
                    href={tool.href}
                    className="text-light-text-main inline-flex items-center gap-2 min-h-11 font-mono text-xs font-bold tracking-[0.12em] uppercase transition-colors group-hover:text-[var(--color-light-text-accent)]"
                  >
                    <span>{tool.btnText}</span>
                    <i className="fa-solid fa-arrow-right text-[10px] transition-transform group-hover:translate-x-1" />
                  </Link>
                </div>
              </div>
            ))}
          </div>

          <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {[
              {
                icon: 'fa-book-journal-whills',
                label: 'Enciclopédia PMev',
                desc: '11 Volumes + 6 Tratados (SSOT)',
                href: ROUTES.ENCICLOPEDIA,
              },
              {
                icon: 'fa-flask-vial',
                label: 'Lab Canônico & Heatmap',
                desc: 'AKQ, Janda e Matriz PMev 13×13',
                href: ROUTES.SIMULADOR_CANONICO,
              },
              {
                icon: 'fa-graduation-cap',
                label: 'Aulas Curriculares',
                desc: 'Trilha Masterclass e Pós-Flop',
                href: ROUTES.AULAS.INDEX,
              },
              {
                icon: 'fa-compass',
                label: 'Templo SOTA',
                desc: 'Panóptico EV, Gemma, Laya e Cascata',
                href: ROUTES.TEMPLO.INDEX,
              },
            ].map((item) => (
              <Link
                key={item.href}
                href={item.href}
                className="group border-light-border bg-light-surface flex items-center justify-between gap-3 rounded-xl border px-5 py-4 transition-all duration-300 hover:border-[var(--color-light-text-accent)]/60 hover:shadow-[0_6px_20px_rgba(176,148,96,0.08)]"
              >
                <div className="flex items-center gap-3.5">
                  <div className="bg-light-text-main text-light-text-accent flex h-9 w-9 shrink-0 items-center justify-center rounded-lg">
                    <i className={`fa-solid ${item.icon} text-xs`} aria-hidden="true" />
                  </div>
                  <div>
                    <div className="text-light-text-main font-mono text-xs font-bold tracking-[0.08em] uppercase">
                      {item.label}
                    </div>
                    <div className="text-light-text-muted font-serif text-xs">{item.desc}</div>
                  </div>
                </div>
                <i
                  className="fa-solid fa-arrow-right text-light-text-accent text-[10px] transition-transform group-hover:translate-x-1"
                  aria-hidden="true"
                />
              </Link>
            ))}
          </div>
        </div>
      </Section>

      <Rule />

      {/* ════════════════════════════════════════════════════════════
          ENCICLOPÉDIA & ACERVO CANÔNICO (SSOT)
      ════════════════════════════════════════════════════════════ */}
      <Section>
        <div className="border-light-border bg-light-surface flex flex-col items-start justify-between gap-10 rounded-xl border p-10 shadow-[0_4px_20px_rgba(13,12,10,0.02)] md:flex-row md:items-center md:p-14">
          <div className="max-w-xl space-y-5">
            <p className="text-light-text-accent font-mono text-xs font-bold tracking-[0.14em] uppercase">
              Atlas Didático-Científico (SSOT)
            </p>
            <h3 className="font-display text-light-text-main text-[clamp(1.6rem,3vw,2.2rem)] leading-tight tracking-tight">
              Enciclopédia Teórica PMev — 17 Obras Canônicas
            </h3>
            <p className="text-light-text-main font-serif text-[1.1rem] leading-[1.8]">
              Explore diretamente a fonte única sem redundância: modelagem formal de <strong>PKO</strong>,{' '}
              <strong>Mystery Bounty</strong>, <strong>Satélites</strong>, <strong>Rebuy &amp; Late-Reg</strong>, os{' '}
              <strong>10 Teoremas</strong>, a <strong>Prova Formal do River</strong> e a{' '}
              <strong>Arquitetura em 6 Camadas (H1–H12)</strong>.
            </p>
          </div>
          <div className="relative z-10 flex shrink-0 flex-col gap-3 sm:flex-row md:flex-col">
            <Link
              href={ROUTES.ENCICLOPEDIA}
              className="bg-light-text-main text-light-canvas flex items-center justify-center gap-3 rounded-md px-8 py-4 font-mono text-xs tracking-[0.14em] whitespace-nowrap uppercase transition-all duration-300 hover:bg-[var(--color-light-text-main)]"
            >
              <i className="fa-solid fa-book-journal-whills text-light-text-accent" aria-hidden="true" />
              <span>Abrir Enciclopédia PMev</span>
            </Link>
            <Link
              href={ROUTES.BIBLIOTECA}
              className="border-light-border text-light-text-main hover:text-light-text-main flex items-center justify-center min-h-11 gap-3 rounded-md border bg-white px-8 py-3 font-mono text-xs tracking-[0.14em] whitespace-nowrap uppercase transition-all duration-300 hover:border-[var(--color-light-text-main)]"
            >
              <i className="fa-solid fa-book-open text-light-text-accent" aria-hidden="true" />
              <span>Explorar Toda a Biblioteca</span>
            </Link>
          </div>
        </div>
      </Section>

      <Rule />

      {/* ════════════════════════════════════════════════════════════
          AUTOR — trueicm.com official bio & social alignments
      ════════════════════════════════════════════════════════════ */}
      <Section>
        <div className="grid grid-cols-1 items-start gap-0 lg:grid-cols-[38.2%_61.8%]">
          {/* Left Column — φ-proportion identity */}
          <div className="space-y-8 pb-14 lg:pr-16 lg:pb-0">
            <div>
              <Label>O especialista por trás do TrueICM</Label>
              <h2 className="font-display text-light-text-main mt-5 text-[clamp(2.5rem,5vw,3.6rem)] leading-[0.95] tracking-tight">
                Raphael
                <br />
                Vitoi
              </h2>
              <p className="text-light-text-accent mt-4 font-mono text-xs font-bold tracking-[0.14em] uppercase">
                Educador · Profissional · Escritor
              </p>
            </div>

            <div className="bg-light-border h-px" />

            {/* Roman style stats scale */}
            <div className="grid grid-cols-3 gap-0">
              {[
                { value: '10+', label: 'Anos de Mesa' },
                { value: '90', label: 'Quizzes Criados' },
                { value: '10', label: 'Fontes Validadas' },
              ].map((s, i) => (
                <div key={s.label} className={`pb-1 ${i > 0 ? 'border-light-border border-l pl-4' : ''}`}>
                  <p className="font-display text-light-text-accent text-[1.8rem] leading-none font-bold tracking-[-0.03em]">
                    {s.value}
                  </p>
                  <p className="text-light-text-muted mt-2 font-mono text-xs tracking-[0.14em] uppercase">{s.label}</p>
                </div>
              ))}
            </div>

            {/* Tags */}
            <div className="flex flex-wrap gap-2">
              {['ICM e Risk Premium', 'GTO e Equilíbrio', 'Embaixador GTO Wizard', 'Psicologia (UEMG)'].map((tag) => (
                <span
                  key={tag}
                  className="border-light-border text-light-text-main rounded-full border px-3.5 py-1.5 text-sm"
                >
                  {tag}
                </span>
              ))}
            </div>

            {/* Refined social button links */}
            <div className="flex gap-2.5">
              {[
                { icon: 'fa-instagram', label: 'Instagram', href: 'https://instagram.com/raphaelvitoi' },
                { icon: 'fa-youtube', label: 'YouTube', href: 'https://youtube.com/@RaphaelVitoiPoker' },
                { icon: 'fa-twitch', label: 'Twitch', href: 'https://twitch.tv/raphaelvitoi' },
                { icon: 'fa-globe', label: 'TrueICM', href: 'https://trueicm.com' },
              ].map((s) => (
                <Link
                  key={s.label}
                  href={s.href}
                  target="_blank"
                  rel="noopener noreferrer"
                  title={s.label}
                  className="border-light-border bg-light-surface text-light-text-muted hover:text-light-text-main flex h-11 w-11 items-center justify-center rounded-md border transition-all duration-300 hover:border-[var(--color-light-text-main)]"
                >
                  <i className={`fa-brands ${s.icon} text-[14px]`} />
                </Link>
              ))}
            </div>
          </div>

          {/* Right Column — exact trueicm biography refined semantic */}
          <div className="w-full space-y-8">
            <div className="bg-light-border h-px" />

            <div className="text-light-text-main space-y-6 font-serif text-[1.15rem] leading-[1.85]">
              <p className="text-light-text-accent font-mono text-xs font-bold tracking-[0.14em] uppercase">
                A intersecção entre Geometria do Risco, Teoria dos Jogos e Ciência do Comportamento
              </p>
              <p>
                Formado em Psicologia pela UEMG, Raphael transpõe o estudo dos processos cognitivos para o ambiente
                lógico do poker. Sua metodologia abdica de intuições vagas em favor de{' '}
                <span className="text-light-text-main font-bold">Análise Bayesiana</span>,{' '}
                <span className="text-light-text-main font-bold">Teoria de Sistemas</span> e{' '}
                <span className="text-light-text-main font-bold">Análise Socrática</span>. Cada torneio é visto como um
                ecossistema de variáveis matemáticas e psicológicas que exige resposta fundamentada.
              </p>
              <p>
                Membro-fundador de times como RegLife, MRJ Poker Team, Like A Boss e DuckRiver. Ex-instrutor do 4bet.
                Especialista e embaixador DeepSolver e GTO Wizard. Todo o conteúdo do TrueICM nasceu de centenas de
                horas de estudo e validação cruzada com{' '}
                <span className="text-light-text-main font-bold">10 fontes independentes</span>.
              </p>
            </div>

            <blockquote className="text-light-text-main border-l-[1.5px] border-[var(--color-light-text-accent)] pl-5.5 text-[1.1rem] leading-[1.8] italic">
              "O edge não está nas cartas que você recebe, mas na precisão com que você avalia o risco de jogá-las."
            </blockquote>

            <div className="relative z-10 flex flex-wrap gap-4 pt-3">
              <Link
                href="/quem-sou"
                className="bg-light-text-main text-light-canvas flex items-center min-h-11 gap-2 rounded-md px-7 py-3.25 font-mono text-xs tracking-[0.14em] uppercase transition-all duration-300 hover:bg-[var(--color-light-text-main)]"
              >
                Ver a trilha completa
              </Link>
              <Link
                href="https://trueicm.com"
                target="_blank"
                rel="noopener noreferrer"
                className="border-light-border bg-light-canvas text-light-text-main hover:text-light-text-main flex items-center gap-2 rounded-md border px-7 py-3.25 font-mono text-xs tracking-[0.14em] uppercase transition-all duration-300 hover:border-[var(--color-light-text-main)]"
              >
                TrueICM.com <i className="fa-solid fa-arrow-up-right-from-square ml-1 text-[0.52rem]" />
              </Link>
            </div>
          </div>
        </div>
      </Section>
    </div>
  );
}

/* ─── Sub-components ────────────────────────────────────────────────────────── */

function Rule() {
  return (
    <div className="sota-container">
      <div className="bg-light-border h-px" />
    </div>
  );
}

function Section({ children }: { readonly children: React.ReactNode }) {
  return <section className="sota-deferred-section sota-container py-24">{children}</section>;
}

function Label({ children }: { readonly children: React.ReactNode }) {
  return (
    <div className="flex items-center gap-4">
      <div className="h-px w-6 bg-[var(--color-light-text-accent)]" />
      <span className="text-light-text-muted font-mono text-xs font-bold tracking-[0.14em] uppercase">{children}</span>
    </div>
  );
}

function EyebrowCentered({ children }: { readonly children: React.ReactNode }) {
  return (
    <div className="flex items-center justify-center gap-5">
      <div className="bg-light-border h-px w-6" />
      <span className="text-light-text-muted font-mono text-xs font-bold tracking-[0.14em] uppercase">{children}</span>
      <div className="bg-light-border h-px w-6" />
    </div>
  );
}

function PillarCard({
  num,
  title,
  desc,
  wide,
}: {
  readonly num: string;
  readonly title: string;
  readonly desc: string;
  readonly wide?: boolean;
}) {
  return (
    <div
      className={`group border-light-border bg-light-surface rounded border px-8 py-7.5 transition-all duration-500 hover:border-[var(--color-light-text-accent)]/55 hover:shadow-[0_6px_30px_rgba(176,148,96,0.06)] ${wide ? 'md:col-span-2' : ''}`}
    >
      <p className="text-light-text-accent mb-4.5 font-mono text-xs font-bold tracking-[0.14em]">{num}</p>
      <h3 className="text-light-text-main mb-3 text-[0.88rem] font-bold tracking-wider uppercase">{title}</h3>
      <p className="text-light-text-main font-serif text-[1.05rem] leading-[1.76]">{desc}</p>
    </div>
  );
}
