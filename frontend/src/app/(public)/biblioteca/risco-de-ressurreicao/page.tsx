/**
 * IDENTITY: Risco de Ressurreição GOLD (Artigo Interativo)
 * PATH: src/app/biblioteca/risco-de-ressurreicao/page.tsx
 * ROLE: Artigo técnico demonstrando o custo estratégico de dar call em short stacks na bolha.
 * VERSION: v7.0 GOLD
 */

import type { Metadata } from 'next';
import ResurrectionRiskSimulator from '@/components/simulator/ResurrectionRiskSimulator';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import { ArticleShell } from '@/components/ui/layout/ArticleShell';
import { extractMarkdownToc } from '@/lib/heading-slugger';
import { SITE_CONFIG } from '@/constants/site';

export const metadata: Metadata = {
  title: 'Risco de Ressurreição',
  description: 'A métrica da Fear Equity: o custo catastrófico de dobrar um short stack na bolha ou mesa final.',
};

const content = `
# O Paradoxo da Ressurreição

No xadrez do poker de alta performance, a eliminação de um oponente não é apenas a captura de fichas; é a conquista de **Capital Estrutural**. A presença de um short stack agonizando na bolha gera uma *Zona de Pressão* que engessa os stacks medianos, permitindo que o Chip Leader opere com quase total impunidade.

O **Risco da Ressurreição** é a falha letal de ignorar essa dinâmica em favor de um call matematicamente marginal.

---

## 1. A Ilusão das Pot Odds no Vácuo

Quando um short stack com 5bb empurra all-in, as pot odds geralmente gritam "Call". Você precisa de apenas 35-40% de equidade. O erro do jogador mediano é analisar esse call como uma transação isolada.

O que o cálculo ChipEV ignora:
*   **Fear Equity:** O short stack é a sua arma contra os outros jogadores. Enquanto ele viver, os stacks medianos não podem se mover contra você.
*   **Custo de Oportunidade:** Dobrar o short stack (de 5bb para 11bb) devolve a ele a "Fold Equity". Ele deixa de ser um zumbi e volta a ser um predador com capacidade de roubar blinds e de exercer pressão reativa.

---

## 2. A Amortização da Edge e o Fator Ψ

A Perspectiva Matemática exige a inclusão do **Fator Ψ (Axioma Psicológico)**. Se a mesa estiver sob estresse emocional (Maluquice Humana), a sua *Edge Relativa* é brutalmente penalizada ao se envolver em colisões desnecessárias de alta variância.

A matemática SOTA prova que o *Fold EV* contra um short stack na bolha é ativamente positivo. A preservação do seu status de "Predador Absoluto" tem um Valuation infinitamente superior à equidade fracionária das cartas.

Teste o laboratório abaixo. Modifique o Stack do Chip Leader e perceba como a barra de "Break-Even SOTA" exige muito mais equidade real do que as pot odds ilusórias sugerem.
`;

export default function RiscoRessurreicaoPage() {
  return (
    <ArticleShell
      title="Risco de Ressurreição"
      subtitle="A métrica invisível da Fear Equity: O custo catastrófico de dobrar um short stack e destruir o equilíbrio de pressão da mesa."
      category="Valuation & Risco"
      categoryHref="/biblioteca?categoria=valuation"
      icon="fa-skull-crossbones"
      shareTitle={`Risco de Ressurreição | ${SITE_CONFIG.author}`}
      shareUrl={`${SITE_CONFIG.baseUrl}/biblioteca/risco-de-ressurreicao`}
      toc={extractMarkdownToc(content)}
      prevNext={{
        prev: {
          title: 'A Falácia das Pot Odds e a Perspectiva',
          href: '/biblioteca/falacia-das-pot-odds-e-perspectiva',
        },
      }}
    >
      <GlassPanel className="border-l-accent-amber group hover:border-l-accent-rose border-l-4 p-8 shadow-2xl transition-colors sm:p-12 lg:p-16">
        <SotaMarkdown content={content} demoteHeadings />
      </GlassPanel>

      <div className="relative z-10 w-full">
        <ResurrectionRiskSimulator />
      </div>
    </ArticleShell>
  );
}
