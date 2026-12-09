/**
 * IDENTITY: O Estado da Arte do ICM (Whitepaper GOLD)
 * PATH: src/app/biblioteca/estado-da-arte/page.tsx
 * ROLE: Artigo avançado sobre tendências High Stakes, Donk Bet meta e IA.
 */

import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import JsonLd from '@/components/seo/JsonLd';
import { GtoCfrSimulator } from '@/components/simulator/GtoCfrSimulator';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SectionHeader } from '@/components/ui/layout/SectionHeader';
import ContentFooter from '@/components/ui/layout/ContentFooter';
import { ROUTES } from '@/constants/routes';
import { SITE_CONFIG } from '@/constants/site';

export const metadata = {
  title: 'O Estado da Arte do ICM GOLD',
  description:
    'Novas Fronteiras e Tendências High Stakes. Protocolo v8.0 GOLD, Efeito de Irradiação e a batalha IA vs HRC Pro.',
};

const articleSchema = {
  '@context': 'https://schema.org',
  '@type': 'TechArticle',
  headline: 'O Estado da Arte do ICM GOLD: Tendências e Tecnologias',
  description:
    'Um whitepaper sobre as brechas ofensivas encontradas pela elite do poker na passividade imposta pelo ICM.',
  author: { '@type': 'Person', name: 'Raphael Vitoi' },
};

export default function EstadoDaArtePage() {
  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden">
      <JsonLd data={articleSchema} />

      <ContentPageHeader
        title="Estado da Arte GOLD"
        subtitle="Protocolo v8.0 GOLD: Novas Fronteiras e Tendências High Stakes. A evolução do organismo estratégico."
        category="Fundamentos SOTA"
        categoryHref="/biblioteca?categoria=fundamentos"
        icon="fa-shuttle-space"
      />

      <SectionHeader
        step="01"
        label="Evolução"
        title="O Organismo em Mutação"
        description="Como a elite mundial está encontrando brechas ofensivas na passividade imposta pelo ICM."
      />
      <div className="mx-auto w-full max-w-[75rem] px-4 pb-12">
        <GlassPanel className="p-8 sm:p-12 lg:p-16">
          <div className="prose prose-invert prose-lg text-text-muted font-body mx-auto max-w-[50.25rem]">
            <p>
              Ao observarmos as tendências mais recentes dos circuitos High Roller (Triton, SHRB) e a evolução
              exponencial das IAs em 2026, identificamos dinâmicas que refinam o entendimento sobre o ICM Pós-Flop. Não
              se trata apenas de saber &quot;trancar&quot; o jogo para garantir payjumps, mas de entender como a elite
              está <strong className="text-text-bright">encontrando agressão na passividade</strong>.
            </p>
          </div>
        </GlassPanel>
      </div>

      <SectionHeader
        step="02"
        label="Meta Game"
        title="O Ataque Defensivo (Donk Bet)"
        description="Explorando a passividade forçada com lideranças minúsculas para roubar iniciativa."
      />
      <div className="mx-auto w-full max-w-[75rem] px-4 pb-12">
        <GlassPanel className="p-8 sm:p-12 lg:p-16">
          <div className="prose prose-invert prose-lg text-text-muted font-body mx-auto max-w-[50.25rem]">
            <p>
              Sob pressão de ICM, o agressor (IP) está frequentemente &quot;algemado&quot; pelo Risk Premium, forçado a
              dar check-back com mãos médias para realizar equidade gratuitamente. O Big Blind explora essa inércia com{' '}
              <strong className="text-text-bright">Donk Bets de 10% a 20% do pote</strong>.
            </p>

            <div className="bg-accent-emerald/10 border-accent-emerald my-10 rounded-r-2xl border-l-4 p-8">
              <h3 className="text-accent-emerald font-heading mt-0 mb-4 text-lg font-bold italic">A Falha na Matriz</h3>
              <p className="text-text-main m-0 text-sm leading-relaxed">
                Em ChipEV, a resposta padrão seria o raise. No ICMev, crescer o pote para punir uma aposta pequena é um{' '}
                <strong className="text-text-bright">erro matemático grave</strong> para o stack maior. O BB rouba a
                iniciativa com impunidade técnica, transformando mãos marginais em calls lucrativos.
              </p>
            </div>
          </div>
        </GlassPanel>
      </div>

      <SectionHeader
        step="03"
        label="Irradiação"
        title="A Física dos Micro-Stacks"
        description="Como uma única stack agonizante impõe lei marcial em toda a mesa."
      />
      <div className="mx-auto w-full max-w-[75rem] px-4 pb-12">
        <GlassPanel className="p-8 sm:p-12 lg:p-16">
          <div className="prose prose-invert prose-lg text-text-muted font-body mx-auto max-w-[50.25rem]">
            <p>
              A presença de um jogador com menos de 5bb cria um{' '}
              <strong className="text-text-bright">campo de força</strong> que altera a matemática de todos os outros
              confrontos. O custo de cair antes desse &quot;morto-vivo&quot; é desproporcional em relação ao prêmio em
              jogo.
            </p>
            <p>
              O acordo silencioso de passividade entre os stacks médios torna-se{' '}
              <strong className="text-accent-rose font-black uppercase [text-shadow:0_0_14px_rgba(244,62,96,0.55)]">
                lei marcial
              </strong>
              . Qualquer desvio dessa norma é suicídio em EV.
            </p>
          </div>
        </GlassPanel>
      </div>

      <SectionHeader
        step="04"
        label="Tecnologia"
        title="IA vs Precision Engine"
        description="O trade-off entre a velocidade das Redes Neurais e a transparência do e-Nash tradicional."
      />
      <div className="mx-auto w-full max-w-[75rem] px-4 pb-24">
        <GtoCfrSimulator />

        <GlassPanel className="mt-12 p-8 sm:p-12 lg:p-16">
          <div className="prose prose-invert prose-lg text-text-muted font-body mx-auto max-w-[50.25rem]">
            <div className="my-10 overflow-x-auto">
              <table className="bg-bg-elevated/20 w-full border-collapse overflow-hidden rounded-2xl text-left">
                <thead>
                  <tr className="text-text-bright border-b border-white/5 bg-white/5 font-mono text-[0.65rem] tracking-[0.15em] uppercase">
                    <th className="px-6 py-4">Critério</th>
                    <th className="px-6 py-4">Solvers de IA</th>
                    <th className="px-6 py-4">HRC Pro (Nash)</th>
                  </tr>
                </thead>
                <tbody className="text-text-muted font-body text-sm">
                  <tr className="border-b border-white/5 transition-colors hover:bg-white/5">
                    <td className="text-text-main px-6 py-4 font-bold">Velocidade</td>
                    <td className="text-accent-emerald px-6 py-4 font-mono">Instantânea</td>
                    <td className="text-accent-rose px-6 py-4 font-mono">Iterativa</td>
                  </tr>
                  <tr className="border-b border-white/5 transition-colors hover:bg-white/5">
                    <td className="text-text-main px-6 py-4 font-bold">Bunching Effect</td>
                    <td className="text-text-dim px-6 py-4">Estimado</td>
                    <td className="text-accent-emerald px-6 py-4 font-mono font-bold">Preciso</td>
                  </tr>
                  <tr className="transition-colors hover:bg-white/5">
                    <td className="text-text-main px-6 py-4 font-bold">Uso Ideal</td>
                    <td className="text-accent-indigo-light px-6 py-4">Heurísticas Rápidas</td>
                    <td className="text-accent-emerald px-6 py-4 font-mono font-bold [text-shadow:0_0_14px_rgba(18,181,121,0.55)]">
                      Estudo Cirúrgico
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </GlassPanel>
      </div>

      <ContentFooter
        shareTitle={`O Estado da Arte do ICM GOLD | ${SITE_CONFIG.author}`}
        shareUrl={`${SITE_CONFIG.baseUrl}${ROUTES.LIBRARY.ESTADO_DA_ARTE}`}
        backLinkHref={ROUTES.BIBLIOTECA}
        backLinkText="Voltar para Biblioteca"
      />
    </div>
  );
}
