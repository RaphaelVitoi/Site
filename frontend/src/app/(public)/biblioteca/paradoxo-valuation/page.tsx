/**
 * IDENTITY: Paradoxo da Valuation GOLD (Artigo Interativo)
 * PATH: src/app/biblioteca/paradoxo-valuation/page.tsx
 * ROLE: Artigo técnico expondo a não linearidade das fichas e o risco assimétrico em torneios.
 * VERSION: v7.0 GOLD
 */

import type { Metadata } from 'next';
import EquityCalculator from '@/components/simulator/panels/EquityCalculator';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import { ArticleShell } from '@/components/ui/layout/ArticleShell';
import { extractMarkdownToc } from '@/lib/heading-slugger';
import { SITE_CONFIG } from '@/constants/site';

export const metadata: Metadata = {
  title: 'Paradoxo da Valuation',
  description: 'A matemática do risco assimétrico: por que fichas ganhas valem menos que fichas perdidas em ICM.',
};

const content = `
# O Paradoxo da Valuation

No xadrez financeiro do poker de torneio, a intuição humana é sistematicamente traída por um princípio matemático brutal: **O Paradoxo da Valuation**. Fichas não possuem valor linear. A ficha que você ganha vale significativamente menos do que a ficha que você perde.

---

## 1. A Geometria da Assimetria

Em Cash Games, a equação é pura (ChipEV = $EV). Se você arrisca $100 para ganhar $100 em um flip de 50%, seu EV é rigorosamente neutro.

Em Torneios (MTTs), o modelo de *Independent Chip Model* (ICM) destrói essa linearidade. Dobrar suas fichas **nunca** dobra o seu *valuation* (patrimônio em dinheiro real), mas perder suas fichas aniquila 100% da sua equity instantaneamente.

Isso cria o conceito fundamental de **Risk Premium (Prêmio de Risco)**: um pedágio invisível cobrado sobre a sua equidade de vitória apenas pelo privilégio de colocar seu torneio em risco.

---

## 2. A Ilusão da Agressão Justificada

O Paradoxo pune implacavelmente os agressores não calibrados. Quando você possui um stack dominante, a sua agressão exerce um *Fear Equity* massivo contra os stacks médios, forçando-os a um *Fold* estrutural.

No entanto, se você colide contra outro Big Stack sem uma margem de segurança colossal, o *Risk Premium* reverte contra você. A matemática exige uma equidade avassaladora para justificar o call, criando um cenário onde foldar mãos como *AK* ou *QQ* pré-flop deixa de ser uma falha de coragem e passa a ser uma necessidade de sobrevivência.

---

## 3. O Laboratório de Valuation

Observe o calculador ICM abaixo. Ao modificar a estrutura de prêmios ou os stacks dos jogadores, note como a **ICM Eq (%)** diverge violentamente da sua proporção bruta de fichas (**Prop. %**). A coluna **Delta** é a materialização exata do Paradoxo da Valuation.
`;

export default function ParadoxoValuationPage() {
  return (
    <ArticleShell
  title="Paradoxo da Valuation"
  subtitle="A matemática do risco assimétrico: Por que fichas ganhas valem menos que fichas perdidas."
  category="Valuation & Risco"
  categoryHref="/biblioteca?categoria=valuation"
  icon="fa-scale-unbalanced"
  shareTitle={`Paradoxo da Valuation | ${SITE_CONFIG.author}`}
  shareUrl={`${SITE_CONFIG.baseUrl}/biblioteca/paradoxo-valuation`}
  width="wide"
  toc={extractMarkdownToc(content)}
  prevNext={{next: { title: "Axioma do EV Fold Dinâmico", href: "/biblioteca/axioma-ev-fold-dinamico" }}}
>

      
        
          <GlassPanel className="border-l-accent-amber group hover:border-l-accent-rose border-l-4 p-8 shadow-2xl transition-colors lg:p-12">
            <SotaMarkdown content={content} demoteHeadings />
          </GlassPanel>

          <div className="relative z-10 w-full">
            <EquityCalculator />
          </div>
        
      
    
</ArticleShell>
  );
}
