/**
 * IDENTITY: Validação Científica do Smart Sniper (GOLD v7.0 GOLD)
 * PATH: src/app/biblioteca/validacao-smart-sniper/page.tsx
 * ROLE: Artigo acadêmico/técnico com análise de Monte Carlo, Sharpe e Barbell.
 */

import JsonLd from '@/components/seo/JsonLd';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SectionHeader } from '@/components/ui/layout/SectionHeader';
import Link from 'next/link';

export const metadata = {
  title: 'Validação Científica do Smart Sniper GOLD',
  description:
    'Análise comparativa via Monte Carlo, Índice de Sharpe e Teoria de Portfólio aplicada ao poker MTT GOLD v7.0 GOLD.',
};

const articleSchema = {
  '@context': 'https://schema.org',
  '@type': 'TechArticle',
  headline: 'Validação Científica do Protocolo Smart Sniper GOLD: v7.0 GOLD',
  description:
    'Investigação da eficácia matemática de estratégias de grind em MTTs através de 10.000 simulações de Monte Carlo.',
  author: { '@type': 'Person', name: 'Raphael Vitoi' },
};

export default function ValidacaoSmartSniperPage() {
  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden">
      <JsonLd data={articleSchema} />

      {/* Header Central de Página */}
      <div className="sota-container pt-12">
        <div className="mb-12 flex flex-col justify-between gap-8 md:flex-row md:items-center">
          <div>
            <h1 className="from-text-bright to-text-dim font-heading m-0 bg-linear-to-r bg-clip-text text-[clamp(2rem,5vw,3rem)] font-black tracking-tighter text-transparent">
              Otimização de Variância
            </h1>
            <p className="text-text-muted m-0 mt-4 max-w-145 text-[0.9rem] leading-relaxed">
              Validação Científica do Protocolo Smart Sniper. Análise exegética via Monte Carlo, Índice de Sharpe e
              Teoria de Portfólio.
            </p>
            <div className="mt-6 flex flex-wrap items-center gap-4">
              <span className="bg-accent-indigo/10 border-accent-indigo/20 text-accent-indigo-light inline-flex items-center gap-2 rounded-lg border px-3 py-1.5 font-mono text-[0.65rem] font-bold tracking-widest uppercase">
                <span className="bg-accent-emerald h-2 w-2 rounded-full shadow-[0_0_8px_rgba(16,185,129,0.5)]" /> Artigo
                Científico
              </span>
              <span className="text-text-dim font-mono text-[0.7rem] font-bold tracking-widest uppercase">
                Validação Estratégica
              </span>
            </div>
          </div>

          <div className="flex items-center gap-2">
            <Link
              href="/biblioteca"
              className="bg-bg-elevated/40 text-text-muted hover:text-text-bright hover:bg-bg-elevated flex items-center gap-2 rounded-xl border border-white/5 px-4 py-2 text-[0.75rem] font-bold transition-all"
            >
              <i className="fa-solid fa-arrow-left text-[0.7rem]" /> BIBLIOTECA
            </Link>
          </div>
        </div>
      </div>

      <SectionHeader
        step="01"
        label="Abstract"
        title="Resumo do Estudo"
        description="Investigação da eficácia matemática de diferentes abordagens de grind através de simulações de alta fidelidade."
      />
      <div className="sota-container pb-12">
        <GlassPanel className="p-8 sm:p-12 lg:p-16">
          <div className="prose prose-invert prose-lg text-text-muted font-body mx-auto max-w-(--measure-wide)">
            <p>
              Este estudo investiga a eficácia matemática de diferentes abordagens de grind em torneios multi-mesa (MTT)
              de No-Limit Hold&apos;em. Através de 10.000 simulações de Monte Carlo, comparamos a estratégia tradicional
              de alto volume (<em>Mass Multitabling</em>) com o{' '}
              <strong className="text-text-bright">Protocolo Smart Sniper</strong>, caracterizado por seleção de Small
              Fields, entrada tardia estratégica (<em>Late Reg</em>) e alocação assimétrica de capital aos domingos{' '}
              {'('}
              <em>Capped Spend, High ABI</em>). Os resultados demonstram que o Protocolo Sniper oferece um{' '}
              <strong className="text-accent-emerald">Índice de Sharpe 8x superior</strong> à estratégia de volume puro,
              reduzindo o risco de prejuízo para &lt;3% enquanto mantém potencial de lucros de seis dígitos anuais.
            </p>
          </div>
        </GlassPanel>
      </div>

      <SectionHeader
        step="02"
        label="Fundamentação"
        title="Fundamentação Teórica"
        description="A arbitragem do ICM no registro tardio, o custo da diluição e o fator Small Field."
      />
      <div className="sota-container pb-12">
        <GlassPanel className="p-8 sm:p-12 lg:p-16">
          <div className="prose prose-invert prose-lg text-text-muted font-body mx-auto max-w-(--measure-wide)">
            <h3 className="text-text-bright font-heading">1.1 A Arbitragem do ICM no Registro Tardio</h3>
            <p>
              A base matemática da estratégia reside em uma ineficiência estrutural do ICM {'('}
              <em>Independent Chip Model</em>) durante o período de registro tardio. Conforme jogadores são eliminados e
              o torneio avança, a equidade do prize pool é redistribuída passivamente entre as stacks ainda ativas.
            </p>

            <div className="bg-accent-emerald/10 border-accent-emerald my-10 rounded-r-2xl border-l-4 px-6 py-8 sm:p-12 lg:p-16">
              <h4 className="text-accent-emerald font-heading mt-0 mb-4 text-lg font-bold">Evidência Quantificada</h4>
              <p className="text-text-main leading-relaxed">
                Simulações computacionais comprovam que uma stack inserida no momento de fechamento do registro possui
                um valor monetário ($EV) entre <strong className="text-text-bright">4,7% e 16,0% superior</strong> ao
                valor do buy-in. O registro tardio atua como um subsídio matemático: ROI base positivo antes que
                qualquer carta seja distribuída.
              </p>
              <p className="text-accent-emerald-light m-0 font-mono text-[0.8rem]">
                Ponto ótimo: entrada com 30-50bb (Late Reg 2x Average). Captura 5-8% de ágio sem a volatilidade de
                entrar com &lt;15bb.
              </p>
            </div>

            <h3 className="text-text-bright font-heading">1.2 O Custo da Diluição (Deep Stack)</h3>
            <p>
              A decisão de registrar no Nível 1 (Deep Stack 100bb+) impõe um custo oculto: cada novo jogador que se
              registra dilui a equidade das stacks existentes em{' '}
              <strong className="text-text-bright">~0,28% por entrada</strong>. Um jogador que registra no Level 1 de um
              torneio com 500 entrantes pagou passivamente por 4 horas de diluição antes de receber qualquer retorno
              competitivo.
            </p>

            <h3 className="text-text-bright font-heading">1.3 O Fator Small Field e a Redução de Variância</h3>
            <p>
              A variância em MTTs não é linear; é <strong className="text-text-bright">exponencial</strong> em relação
              ao tamanho do field:
            </p>

            <div className="sota-scroll-inner my-10 overflow-x-auto">
              <table className="bg-bg-elevated/20 w-full border-collapse overflow-hidden rounded-xl text-left">
                <thead>
                  <tr className="text-text-bright border-b border-white/5 bg-white/5 font-mono text-[0.65rem] tracking-[0.15em] uppercase">
                    <th className="px-6 py-4">Tamanho do Field</th>
                    <th className="px-6 py-4">Probabilidade de FT</th>
                    <th className="px-6 py-4">Impacto na Curva</th>
                  </tr>
                </thead>
                <tbody className="text-text-muted text-sm">
                  <tr className="border-b border-white/5 transition-colors hover:bg-white/5">
                    <td className="text-text-main px-6 py-4 font-bold">3.000 jogadores (Large)</td>
                    <td className="text-accent-rose px-6 py-4 font-mono">~0,3%</td>
                    <td className="px-6 py-4">Downswings de centenas de buy-ins. Bankroll astronômico necessário.</td>
                  </tr>
                  <tr className="transition-colors hover:bg-white/5">
                    <td className="text-text-main px-6 py-4 font-bold">300 jogadores (Small)</td>
                    <td className="text-accent-emerald px-6 py-4 font-mono">~3,3%</td>
                    <td className="px-6 py-4">Fluxo de caixa constante. Curva de crescimento suave e previsível.</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </GlassPanel>
      </div>

      {/* Simulação e Resultados */}
      <SectionHeader
        step="03"
        label="Dados"
        title="Performance Financeira"
        description="Simulações de Monte Carlo com 10.000 iterações revelam a estabilidade do Protocolo Sniper."
      />
      <div className="sota-container pb-12">
        <div className="grid grid-cols-1 gap-8 lg:grid-cols-2">
          <GlassPanel className="px-6 py-8 sm:p-12 lg:p-16">
            <h3 className="text-text-bright font-heading mb-6 text-lg font-bold">Vetor Semanal (Renda Fixa)</h3>
            <ul className="list-none space-y-4 pl-0">
              <li className="flex justify-between border-b border-white/5 pb-2 text-sm">
                <span className="text-text-dim font-mono text-[0.7rem] tracking-wider uppercase">
                  Alocação de Volume
                </span>
                <span className="text-text-main font-bold">92%</span>
              </li>
              <li className="flex justify-between border-b border-white/5 pb-2 text-sm">
                <span className="text-text-dim font-mono text-[0.7rem] tracking-wider uppercase">ROI Esperado</span>
                <span className="text-accent-emerald font-bold">30%</span>
              </li>
              <li className="flex justify-between border-b border-white/5 pb-2 text-sm">
                <span className="text-text-dim font-mono text-[0.7rem] tracking-wider uppercase">Desvio Padrão</span>
                <span className="text-text-main font-bold">70 BI</span>
              </li>
            </ul>
          </GlassPanel>
          <GlassPanel className="px-6 py-8 sm:p-12 lg:p-16">
            <h3 className="text-text-bright font-heading mb-6 text-lg font-bold">Vetor Domingo (Venture Capital)</h3>
            <ul className="list-none space-y-4 pl-0">
              <li className="flex justify-between border-b border-white/5 pb-2 text-sm">
                <span className="text-text-dim font-mono text-[0.7rem] tracking-wider uppercase">
                  Alocação de Volume
                </span>
                <span className="text-text-main font-bold">8%</span>
              </li>
              <li className="flex justify-between border-b border-white/5 pb-2 text-sm">
                <span className="text-text-dim font-mono text-[0.7rem] tracking-wider uppercase">ROI Esperado</span>
                <span className="text-accent-emerald font-bold">40%</span>
              </li>
              <li className="flex justify-between border-b border-white/5 pb-2 text-sm">
                <span className="text-text-dim font-mono text-[0.7rem] tracking-wider uppercase">Desvio Padrão</span>
                <span className="text-text-main font-bold">130 BI</span>
              </li>
            </ul>
          </GlassPanel>
        </div>
      </div>

      <SectionHeader
        step="04"
        label="Veredito"
        title="A Estratégia Barbell"
        description="A eliminação do meio-termo medíocre e a busca pela convexidade positiva. Q.E.D."
      />
      <div className="sota-container pb-24">
        <GlassPanel className="p-8 sm:p-12 lg:p-16">
          <div className="prose prose-invert prose-lg text-text-muted font-body mx-auto max-w-(--measure-wide)">
            <p>
              A validação científica aponta que o sucesso do modelo reside na aplicação da{' '}
              <strong className="text-text-bright">Teoria da Convexidade de Nassim Taleb</strong> (Barbell Strategy) ao
              poker:
            </p>

            <div className="bg-bg-elevated/50 border-accent-emerald/20 my-10 rounded-2xl border px-6 py-8 sm:p-12 lg:p-16">
              <p className="text-accent-emerald mb-4 font-mono text-[0.7rem] tracking-[0.2em] uppercase">
                Q.E.D. — Quod Erat Demonstrandum
              </p>
              <p className="text-text-bright mb-6 text-xl leading-relaxed font-medium">
                O Protocolo Sniper é estatisticamente superior para a construção de carreira sustentável.
              </p>
              <div className="grid grid-cols-1 gap-8 md:grid-cols-2">
                <div className="text-sm">
                  <strong className="text-text-main font-heading mb-2 block tracking-wide">
                    Eficiência & Longevidade
                  </strong>
                  <p className="m-0 leading-relaxed">
                    Captura ágio via arbitragem de ICM e previne o burnout inerente aos modelos de volume insano.
                  </p>
                </div>
                <div className="text-sm">
                  <strong className="text-text-main font-heading mb-2 block tracking-wide">
                    Assimetria de Retorno
                  </strong>
                  <p className="m-0 leading-relaxed">
                    O domingo destrava a cauda longa (Big Hits) sem expor o capital a riscos de ruína irracionais.
                  </p>
                </div>
              </div>
            </div>
          </div>
        </GlassPanel>
      </div>

      <div className="sota-container pb-24">
        <div className="flex justify-between border-t border-white/5 pt-12">
          <Link
            href="/biblioteca/smart-sniper"
            className="text-accent-indigo-light hover:text-text-bright flex items-center gap-2 text-sm font-bold transition-colors"
          >
            <i className="fa-solid fa-arrow-left" /> PROTOCOLO SMART SNIPER
          </Link>
          <Link
            href="/biblioteca/estado-da-arte"
            className="text-accent-indigo-light hover:text-text-bright flex items-center gap-2 text-sm font-bold transition-colors"
          >
            ESTADO DA ARTE <i className="fa-solid fa-arrow-right" />
          </Link>
        </div>
      </div>
    </div>
  );
}
