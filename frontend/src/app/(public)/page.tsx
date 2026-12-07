import type { Metadata } from 'next';
import Link from 'next/link';
import { ROUTES } from '@/constants/routes';
import { DownwardDriftWidget } from '@/components/home/DownwardDriftWidget';
import { HomeVideo } from '@/components/home/HomeVideo';
import { ModuleExplorer } from '@/components/home/ModuleExplorer';

export const metadata: Metadata = {
  title: {
    absolute: 'Raphael Vitoi | Nexus — ICM Pós-Flop, Risk Premium & PMev',
  },
  description:
    'A Nova Fronteira do Edge no Poker de Torneios: Geometria do Risco, Teoria da Perspectiva Matemática (PMev), Aulas SOTA e Laboratórios GTO/CFR.',
};

/* ─── Tokens ────────────────────────────────────────────────────────────────
   Light-mode ethereal system:
     bg-canvas   #F5F4F0   (paper white, warm)
     bg-card     #FAFAF8   (lifted surface)
     text-ink    #111110   (near-black)
     text-body   #3D3C3A   (readable dark-grey)
     text-muted  #888884   (secondary)
     text-ghost  #B4B2AE   (tertiary / labels)
     border      #E4E2DC   (hair-line)
     gold        #B8965A   (single warm accent)
   ─────────────────────────────────────────────────────────────────────────── */

export default function Home() {
  return (
    <div data-surface="editorial" className="light-page font-body min-h-screen overflow-x-hidden text-[#1C1B1A]">
      {/* ════════════════════════════════════════════════════════════
          HERO — Classical Mastpiece
      ════════════════════════════════════════════════════════════ */}
      <section className="relative flex flex-col items-center overflow-hidden px-6 pt-32 pb-20 text-center sm:pt-40 sm:pb-24 lg:pt-52 lg:pb-36">
        {/* Subtle Fibonacci watermark in background */}
        <div className="pointer-events-none absolute top-10 right-10 opacity-[0.03] select-none">
          <svg width="450" height="450" viewBox="0 0 320 320" fill="none" aria-hidden="true">
            <path d="M 320 320 Q 320 160 160 160" stroke="#0D0C0A" strokeWidth="0.6" fill="none" />
            <path d="M 160 160 Q 160 260 60 260" stroke="#0D0C0A" strokeWidth="0.5" fill="none" />
            <path d="M 60 260 Q 60 222 98 222" stroke="#0D0C0A" strokeWidth="0.5" fill="none" />
            <path d="M 98 222 Q 122 222 122 184" stroke="#0D0C0A" strokeWidth="0.4" fill="none" />
          </svg>
        </div>

        {/* Eyebrow */}
        <div className="mb-8 flex items-center gap-5 opacity-75 sm:mb-12">
          <div className="h-px w-8.5 bg-[#1C1B1A]" />
          <span className="font-mono text-xs tracking-[0.14em] text-[#1C1B1A] uppercase">
            Poker Racional · Risk Premium Edition
          </span>
          <div className="h-px w-8.5 bg-[#1C1B1A]" />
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
            <circle cx="12" cy="12" r="11" stroke="#B09460" strokeWidth="0.6" />
            <polygon points="12,1.5 22.5,12 12,22.5 1.5,12" stroke="#1C1B1A" strokeWidth="0.6" />
            <rect x="4.2" y="4.2" width="15.6" height="15.6" stroke="#B09460" strokeWidth="0.45" strokeOpacity="0.7" />
            <line x1="12" y1="1" x2="12" y2="23" stroke="#1C1B1A" strokeWidth="0.4" strokeDasharray="1 1.5" />
            <line x1="1" y1="12" x2="23" y2="12" stroke="#1C1B1A" strokeWidth="0.4" strokeDasharray="1 1.5" />
            <line x1="4.2" y1="4.2" x2="19.8" y2="19.8" stroke="#B09460" strokeWidth="0.3" strokeOpacity="0.4" />
            <line x1="19.8" y1="4.2" x2="4.2" y2="19.8" stroke="#B09460" strokeWidth="0.3" strokeOpacity="0.4" />
            <circle cx="12" cy="12" r="1.2" fill="#1C1B1A" />
          </svg>
        </div>

        {/* Primary headline */}
        <h1 className="font-display mb-8 max-w-[18ch] text-[clamp(2.8rem,8vw,6.5rem)] leading-[1.05] tracking-tight text-[#0D0C0A]">
          O Edge Mudou
          <br />
          de Lugar.
        </h1>

        {/* Subheadline */}
        <p className="mx-auto mb-6 max-w-xl text-[clamp(1.1rem,1.8vw,1.35rem)] leading-[1.8] font-normal text-[#262423]">
          Jogar ChipEV em spots de mesa final custa, em média,{' '}
          <span className="font-bold text-[#0D0C0A]">mais de 10% do seu ROI</span> — e a maioria dos profissionais ainda
          não sabe disso.
        </p>

        {/* Tertiary line */}
        <p className="mb-4 font-mono text-xs tracking-[0.14em] text-[#625f5a] uppercase">
          ICM Pós-Flop · Downward Drift · Risk Premium
        </p>

        {/* Lastro visível da tese + glossário (O5 Goldfish) */}
        <p className="mb-10 text-sm text-[#625f5a] sm:mb-14">
          A matemática por trás:{' '}
          <Link href="/biblioteca/geometria-do-risco" className="font-bold text-[#0D0C0A] underline underline-offset-4">
            Geometria do Risco
          </Link>{' '}
          ·{' '}
          <Link href="/aulas/conceitos-icm" className="font-bold text-[#0D0C0A] underline underline-offset-4">
            O que é ICM? Glossário
          </Link>
        </p>

        {/* CTAs */}
        <div className="relative z-10 flex flex-col items-center justify-center gap-4 sm:flex-row">
          <Link
            href="/simulador"
            className="flex items-center gap-2.5 rounded-md bg-[#0D0C0A] px-8.5 py-3.75 font-mono text-sm tracking-[0.14em] text-[#F5F3EE] uppercase shadow-[0_4px_16px_rgba(13,12,10,0.05)] transition-all duration-300 hover:bg-[#2A2825] hover:shadow-[0_8px_24px_rgba(13,12,10,0.1)]"
          >
            <i className="fa-solid fa-scale-unbalanced text-[#B09460]" /> Simulador Mestre
          </Link>
          <Link
            href="/simulador/gto-cfr"
            className="flex items-center gap-2.5 rounded-md border border-[#DED9D2] bg-transparent px-8.5 py-3.75 font-mono text-sm tracking-[0.14em] text-[#262423] uppercase transition-all duration-300 hover:border-[#0D0C0A] hover:text-[#0D0C0A]"
          >
            <i className="fa-solid fa-network-wired text-[#B09460]" /> Laboratório CFR
          </Link>
          <Link
            href="/biblioteca"
            className="flex items-center gap-2.5 rounded-md border border-[#EDE8E1] bg-transparent px-8.5 py-3.75 font-mono text-sm tracking-[0.14em] text-[#625f5a] uppercase transition-all duration-300 hover:border-[#DED9D2] hover:text-[#262423]"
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
            <h2 className="font-display text-[clamp(2rem,3.5vw,2.8rem)] leading-[1.1] tracking-tight text-[#0D0C0A]">
              A "Mentira" do ICM Tradicional
            </h2>
            <div className="h-px w-10 bg-[#B09460]" />
            <div className="space-y-6 text-[1.12rem] leading-[1.85] text-[#262423]">
              <p>
                Se você é como a maioria dos regulares de MTT, aprendeu que o ICM é um simples interruptor que "liga" na
                bolha ou na mesa final. Estudou tabelas de Push/Fold. Dominou o HRC e o ICMIZER.
              </p>
              <p>
                <span className="font-bold text-[#0D0C0A]">A verdade é dura:</span> o poker evoluiu, e o seu edge no
                pré-flop está desaparecendo. Hoje, os solvers resolveram essa dinâmica — o gap de habilidade real no
                pré-flop é mínimo.
              </p>
              <p className="font-serif text-[1.18rem] leading-[1.75] text-[#0D0C0A] italic">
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
            <h2 className="font-display text-[clamp(2rem,3vw,2.5rem)] leading-[1.1] tracking-tight text-[#0D0C0A]">
              O Custo
              <br />
              Invisível
            </h2>
            <p className="font-mono text-xs tracking-[0.14em] text-[#625f5a] uppercase">GTO Wizard Data</p>
          </div>
          <div className="space-y-6 pt-2 text-[1.12rem] leading-[1.85] text-[#262423]">
            <blockquote className="border-l-2 border-[#B09460] pl-6 font-serif text-[1.2rem] leading-[1.75] text-[#1C1B1A] italic">
              "Jogar uma estratégia padrão de ChipEV em spots de mesa final custa, em média, 10% a 12% de todo o buy-in
              do torneio em $EV."
            </blockquote>
            <p>
              Em potes 3-bet? O erro custa{' '}
              <span className="font-bold text-[#0D0C0A]">mais de 30% do valor da jogada</span>.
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
            <h2 className="font-display text-center text-[clamp(1.8rem,3.5vw,2.8rem)] tracking-tight text-[#0D0C0A]">
              Comentários Estratégicos
            </h2>
            <p className="mx-auto max-w-lg text-[1.1rem] leading-[1.8] font-normal text-[#262423]">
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
            <h2 className="font-display text-center text-[clamp(1.8rem,3.5vw,2.8rem)] tracking-tight text-[#0D0C0A]">
              ICM Pós-Flop — A Fronteira
            </h2>
            <p className="mx-auto max-w-lg text-[1.1rem] leading-[1.8] font-normal text-[#262423]">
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
            <h2 className="font-display text-center text-[clamp(1.8rem,3.5vw,2.8rem)] tracking-tight text-[#0D0C0A]">
              Ementa Completa — 5 Módulos
            </h2>
            <p className="mx-auto max-w-xl text-[1.1rem] leading-[1.8] font-normal text-[#262423]">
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
            <h2 className="font-display text-center text-[clamp(1.8rem,3.5vw,2.8rem)] tracking-tight text-[#0D0C0A]">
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
            <h2 className="font-display text-center text-[clamp(1.8rem,3.5vw,2.8rem)] tracking-tight text-[#0D0C0A]">
              Cockpit de Ferramentas Visuais SOTA
            </h2>
            <p className="mx-auto max-w-xl text-[1.1rem] leading-[1.8] font-normal text-[#262423]">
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
                className="group flex flex-col justify-between rounded-xl border border-[#DED9D2] bg-[#FAFAF8] p-8 shadow-[0_4px_20px_rgba(13,12,10,0.02)] transition-all duration-500 hover:border-[#B09460]/60 hover:shadow-[0_8px_32px_rgba(176,148,96,0.08)]"
              >
                <div className="space-y-4">
                  <div className="flex items-center justify-between">
                    <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-[#0D0C0A] text-[#B09460] shadow-sm">
                      <i className={`fa-solid ${tool.icon} text-sm`} />
                    </div>
                    <span className="font-mono text-[0.68rem] font-bold tracking-[0.14em] text-[#765421] uppercase">
                      {tool.tag}
                    </span>
                  </div>
                  <h3 className="font-display text-lg font-bold tracking-tight text-[#0D0C0A]">{tool.title}</h3>
                  <p className="font-serif text-[0.98rem] leading-[1.7] text-[#262423]">{tool.desc}</p>
                </div>
                <div className="mt-6 border-t border-[#EDE8E1] pt-6">
                  <Link
                    href={tool.href}
                    className="inline-flex items-center gap-2 font-mono text-xs font-bold tracking-[0.12em] text-[#0D0C0A] uppercase transition-colors group-hover:text-[#765421]"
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
                className="group flex items-center justify-between gap-3 rounded-xl border border-[#DED9D2] bg-[#FAFAF8] px-5 py-4 transition-all duration-300 hover:border-[#B09460]/60 hover:shadow-[0_6px_20px_rgba(176,148,96,0.08)]"
              >
                <div className="flex items-center gap-3.5">
                  <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-[#0D0C0A] text-[#B09460]">
                    <i className={`fa-solid ${item.icon} text-xs`} aria-hidden="true" />
                  </div>
                  <div>
                    <div className="font-mono text-xs font-bold tracking-[0.08em] text-[#0D0C0A] uppercase">
                      {item.label}
                    </div>
                    <div className="font-serif text-xs text-[#625f5a]">{item.desc}</div>
                  </div>
                </div>
                <i
                  className="fa-solid fa-arrow-right text-[10px] text-[#765421] transition-transform group-hover:translate-x-1"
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
        <div className="flex flex-col items-start justify-between gap-10 rounded-xl border border-[#DED9D2] bg-[#FAFAF8] p-10 shadow-[0_4px_20px_rgba(13,12,10,0.02)] md:flex-row md:items-center md:p-14">
          <div className="max-w-xl space-y-5">
            <p className="font-mono text-xs font-bold tracking-[0.14em] text-[#765421] uppercase">
              Atlas Didático-Científico (SSOT)
            </p>
            <h3 className="font-display text-[clamp(1.6rem,3vw,2.2rem)] leading-tight tracking-tight text-[#0D0C0A]">
              Enciclopédia Teórica PMev — 17 Obras Canônicas
            </h3>
            <p className="font-serif text-[1.1rem] leading-[1.8] text-[#262423]">
              Explore diretamente a fonte única sem redundância: modelagem formal de <strong>PKO</strong>,{' '}
              <strong>Mystery Bounty</strong>, <strong>Satélites</strong>, <strong>Rebuy &amp; Late-Reg</strong>, os{' '}
              <strong>10 Teoremas</strong>, a <strong>Prova Formal do River</strong> e a{' '}
              <strong>Arquitetura em 6 Camadas (H1–H12)</strong>.
            </p>
          </div>
          <div className="relative z-10 flex shrink-0 flex-col gap-3 sm:flex-row md:flex-col">
            <Link
              href={ROUTES.ENCICLOPEDIA}
              className="flex items-center justify-center gap-3 rounded-md bg-[#0D0C0A] px-8 py-4 font-mono text-xs tracking-[0.14em] whitespace-nowrap text-[#F5F3EE] uppercase transition-all duration-300 hover:bg-[#2A2825]"
            >
              <i className="fa-solid fa-book-journal-whills text-[#B09460]" aria-hidden="true" />
              <span>Abrir Enciclopédia PMev</span>
            </Link>
            <Link
              href={ROUTES.BIBLIOTECA}
              className="flex items-center justify-center gap-3 rounded-md border border-[#DED9D2] bg-white px-8 py-3 font-mono text-xs tracking-[0.14em] whitespace-nowrap text-[#262423] uppercase transition-all duration-300 hover:border-[#0D0C0A] hover:text-[#0D0C0A]"
            >
              <i className="fa-solid fa-book-open text-[#765421]" aria-hidden="true" />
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
              <h2 className="font-display mt-5 text-[clamp(2.5rem,5vw,3.6rem)] leading-[0.95] tracking-tight text-[#0D0C0A]">
                Raphael
                <br />
                Vitoi
              </h2>
              <p className="mt-4 font-mono text-xs font-bold tracking-[0.14em] text-[#765421] uppercase">
                Educador · Profissional · Escritor
              </p>
            </div>

            <div className="h-px bg-[#DED9D2]" />

            {/* Roman style stats scale */}
            <div className="grid grid-cols-3 gap-0">
              {[
                { value: '10+', label: 'Anos de Mesa' },
                { value: '90', label: 'Quizzes Criados' },
                { value: '10', label: 'Fontes Validadas' },
              ].map((s, i) => (
                <div key={s.label} className={`pb-1 ${i > 0 ? 'border-l border-[#DED9D2] pl-4' : ''}`}>
                  <p className="font-display text-[1.8rem] leading-none font-bold tracking-[-0.03em] text-[#765421]">
                    {s.value}
                  </p>
                  <p className="mt-2 font-mono text-xs tracking-[0.14em] text-[#625f5a] uppercase">{s.label}</p>
                </div>
              ))}
            </div>

            {/* Tags */}
            <div className="flex flex-wrap gap-2">
              {['ICM e Risk Premium', 'GTO e Equilíbrio', 'Embaixador GTO Wizard', 'Psicologia (UEMG)'].map((tag) => (
                <span key={tag} className="rounded-full border border-[#DED9D2] px-3.5 py-1.5 text-sm text-[#262423]">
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
                  className="flex h-10.5 w-10.5 items-center justify-center rounded-md border border-[#DED9D2] bg-[#FAFAF7] text-[#625f5a] transition-all duration-300 hover:border-[#0D0C0A] hover:text-[#0D0C0A]"
                >
                  <i className={`fa-brands ${s.icon} text-[14px]`} />
                </Link>
              ))}
            </div>
          </div>

          {/* Right Column — exact trueicm biography refined semantic */}
          <div className="w-full space-y-8">
            <div className="h-px bg-[#DED9D2]" />

            <div className="space-y-6 font-serif text-[1.15rem] leading-[1.85] text-[#262423]">
              <p className="font-mono text-xs font-bold tracking-[0.14em] text-[#765421] uppercase">
                A intersecção entre Geometria do Risco, Teoria dos Jogos e Ciência do Comportamento
              </p>
              <p>
                Formado em Psicologia pela UEMG, Raphael transpõe o estudo dos processos cognitivos para o ambiente
                lógico do poker. Sua metodologia abdica de intuições vagas em favor de{' '}
                <span className="font-bold text-[#0D0C0A]">Análise Bayesiana</span>,{' '}
                <span className="font-bold text-[#0D0C0A]">Teoria de Sistemas</span> e{' '}
                <span className="font-bold text-[#0D0C0A]">Análise Socrática</span>. Cada torneio é visto como um
                ecossistema de variáveis matemáticas e psicológicas que exige resposta fundamentada.
              </p>
              <p>
                Membro-fundador de times como RegLife, MRJ Poker Team, Like A Boss e DuckRiver. Ex-instrutor do 4bet.
                Especialista e embaixador DeepSolver e GTO Wizard. Todo o conteúdo do TrueICM nasceu de centenas de
                horas de estudo e validação cruzada com{' '}
                <span className="font-bold text-[#0D0C0A]">10 fontes independentes</span>.
              </p>
            </div>

            <blockquote className="border-l-[1.5px] border-[#B09460] pl-5.5 text-[1.1rem] leading-[1.8] text-[#1C1B1A] italic">
              "O edge não está nas cartas que você recebe, mas na precisão com que você avalia o risco de jogá-las."
            </blockquote>

            <div className="relative z-10 flex flex-wrap gap-4 pt-3">
              <Link
                href="/quem-sou"
                className="flex items-center gap-2 rounded-md bg-[#0D0C0A] px-7 py-3.25 font-mono text-xs tracking-[0.14em] text-[#F5F3EE] uppercase transition-all duration-300 hover:bg-[#2A2825]"
              >
                Ver a trilha completa
              </Link>
              <Link
                href="https://trueicm.com"
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-center gap-2 rounded-md border border-[#DED9D2] bg-[#F5F3EE] px-7 py-3.25 font-mono text-xs tracking-[0.14em] text-[#262423] uppercase transition-all duration-300 hover:border-[#0D0C0A] hover:text-[#0D0C0A]"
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
    <div className="mx-auto max-w-260 px-10">
      <div className="h-px bg-[#DED9D2]" />
    </div>
  );
}

function Section({ children }: { readonly children: React.ReactNode }) {
  return <section className="sota-deferred-section mx-auto max-w-260 px-10 py-24">{children}</section>;
}

function Label({ children }: { readonly children: React.ReactNode }) {
  return (
    <div className="flex items-center gap-4">
      <div className="h-px w-6 bg-[#B09460]" />
      <span className="font-mono text-xs font-bold tracking-[0.14em] text-[#625f5a] uppercase">{children}</span>
    </div>
  );
}

function EyebrowCentered({ children }: { readonly children: React.ReactNode }) {
  return (
    <div className="flex items-center justify-center gap-5">
      <div className="h-px w-6 bg-[#DED9D2]" />
      <span className="font-mono text-xs font-bold tracking-[0.14em] text-[#625f5a] uppercase">{children}</span>
      <div className="h-px w-6 bg-[#DED9D2]" />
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
      className={`group rounded border border-[#DED9D2] bg-[#FAFAF7] px-8 py-7.5 transition-all duration-500 hover:border-[#B09460]/55 hover:shadow-[0_6px_30px_rgba(176,148,96,0.06)] ${wide ? 'md:col-span-2' : ''}`}
    >
      <p className="mb-4.5 font-mono text-xs font-bold tracking-[0.14em] text-[#765421]">{num}</p>
      <h3 className="mb-3 text-[0.88rem] font-bold tracking-wider text-[#0D0C0A] uppercase">{title}</h3>
      <p className="font-serif text-[1.05rem] leading-[1.76] text-[#262423]">{desc}</p>
    </div>
  );
}
