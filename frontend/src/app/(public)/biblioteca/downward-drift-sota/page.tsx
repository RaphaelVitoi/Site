/**
 * IDENTITY: O Downward Drift no ICM GOLD
 * PATH: src/app/biblioteca/downward-drift-sota/page.tsx
 * ROLE: Artigo técnico sobre a compressão de sizings em situações de pressão monetária.
 * VERSION: v7.0 GOLD
 */

import type { Metadata } from 'next';
import ContentFooter from '@/components/ui/layout/ContentFooter';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { DownwardDriftSimulator } from '@/components/simulator/DownwardDriftSimulator';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import { ROUTES } from '@/constants/routes';
import { SITE_CONFIG } from '@/constants/site';

export const metadata: Metadata = {
  title: 'Downward Drift no ICM',
  description:
    'Entenda a compressão mecânica de sizings em Mesas Finais e como a gravidade do prêmio altera a agressão.',
};

const content = `
# Downward Drift: A Gravidade do Dinheiro

O **Downward Drift** é o fenômeno onde a árvore de decisão inteira de um jogador "escorrega" para baixo em termos de agressividade e tamanho de aposta conforme a pressão do ICM aumenta.

---

## 1. A Escala Gravitacional

Em situações sem ICM (ChipEV), as overbets e apostas grandes (75%+) são comuns para maximizar o valor. Sob ICM pesado:
*   A overbet desaparece.
*   O sizing de 75% torna-se 33%.
*   O sizing de 33% torna-se check.

Esta compressão não é medo; é a matemática otimizando a preservação do valuation.

---

## 2. A Ilusão do Passivo

Um observador amador olhará para uma Mesa Final de High Stakes e dirá que os jogadores estão "jogando tight" ou "passivos". Na verdade, eles estão operando sob o **Downward Drift**. Quando cada ficha perdida vale 2x mais do que cada ficha ganha, a agressão seletiva e o controle de pote tornam-se as ferramentas de elite.

---

## 3. Explorando a Gravidade

O Operador Soberano identifica quando o oponente está sofrendo um Downward Drift mais severo do que o necessário (medo irracional). Nesses spots, o blefe pequeno (small bluff) tem uma eficiência de 100%, pois o oponente está matematicamente — e emocionalmente — proibido de colidir.

---

## 4. Evidência Empírica e Falsificabilidade Experimental (Aula 1.2)

Em 2026-09-18, o laboratório de pesquisa do ecossistema executou a medição reprodutível da hipótese **H8 (Downward Drift de Sizings)** contra os nós pareados GTO Wizard (ChipEV) × HRC (IcmEV) da Aula 1.2 (\`data/aula12_pairs.json\`):

* **Nós de Aposta Livre (Flop $K\\diamondsuit J\\clubsuit T\\spadesuit$):** A convenção de fração do pote é preservada com erro máximo de apenas $0{,}40$ p.p. Sob pressão de ICM, o solver não apenas amplia a frequência de check, mas desloca apostas de grande porte para sizings menores (leads de 25% do pote).
* **Nós de Aumento (Raise Nodes):** Onde já houve aposta adversária, a dinâmica é governada pela proteção de equidade e polarização, exigindo separação estrita da geometria do pote.
* **Critério Científico de Refutabilidade:** A análise de sensibilidade por bootstrap ($N=2.000$) comprovou que a compressão depende criticamente da liberdade de ação e do SPR residual, consolidando o Downward Drift não como um viés empírico arbitrário, mas como uma consequência direta da preservação não-linear de valuation.

"O Downward Drift é a gravidade do payout moldando a arquitetura da aposta."
`;

export default function DownwardDriftPage() {
  return (
    <div className="bg-bg-base text-text-bright min-h-screen pb-24">
      <ContentPageHeader
        title="Downward Drift"
        subtitle="Entenda a compressão mecânica de sizings em Mesas Finais e como a gravidade do prêmio altera a agressão."
        category="Mecânica & ICM" categoryHref="/biblioteca?categoria=mecanica"
        icon="fa-arrow-down-wide-short"
      />

      <div className="sota-container py-12 md:py-24">
        <div className="mx-auto max-w-4xl">
          <GlassPanel className="border-l-accent-indigo border-l-4 p-8 lg:p-12">
            <SotaMarkdown content={content} demoteHeadings />
          </GlassPanel>
          <div className="mt-16">
            <DownwardDriftSimulator />
          </div>
        </div>
      </div>

      <ContentFooter
        shareTitle={`Downward Drift | ${SITE_CONFIG.author}`}
        shareUrl={`${SITE_CONFIG.baseUrl}${ROUTES.LIBRARY.DOWNWARD_DRIFT}`}
        backLinkHref={ROUTES.BIBLIOTECA}
        backLinkText="Voltar para Biblioteca"
      />
    </div>
  );
}
