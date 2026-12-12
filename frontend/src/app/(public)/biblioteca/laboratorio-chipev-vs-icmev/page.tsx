/**
 * IDENTITY: Laboratório ChipEV vs ICMev (Artigo Interativo SOTA v8.0 GOLD)
 * PATH: src/app/(public)/biblioteca/laboratorio-chipev-vs-icmev/page.tsx
 * ROLE: Artigo técnico demonstrando a diferença prática entre valor esperado de fichas e valor esperado monetário.
 * VERSION: v8.0 GOLD
 */

'use client';

import dynamic from 'next/dynamic';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import { SITE_CONFIG } from '@/constants/site';
import { ArticleShell } from '@/components/ui/layout/ArticleShell';
import { extractMarkdownToc } from '@/lib/heading-slugger';

const EquityCalculator = dynamic(() => import('@/components/simulator/panels/EquityCalculator'), { ssr: false });

const content = `
# Laboratório: ChipEV vs ICMev

A transição do **ChipEV** (Expected Value em Fichas) para o **ICMev** (Independent Chip Model Expected Value) é o rito de passagem para o poker de alta performance. Ignorar essa assimetria é aceitar a ruína a longo prazo em torneios.

---

## 1. A Ilusão da Proporcionalidade (ChipEV)

No início de um torneio (ou em Cash Games), as fichas têm um valor linear. Se você dobra o seu stack, você dobra a sua equidade no jogo. O modelo **ChipEV** assume que 10% das fichas do torneio equivalem a 10% da premiação.

A falácia dessa métrica em estágios avançados (Mesa Final, Bolha) é letal. O ChipEV ignora a estrutura de *payouts* e o fato de que a última ficha que você possui (sua "vida" no torneio) vale infinitamente mais do que a primeira ficha que você ganha do oponente.

---

## 2. A Gravidade do ICM (Malmuth-Harville)

O **ICMev** não mede fichas; ele mede o **Valuation Real ($)** do seu stack com base na probabilidade matemática de você terminar em cada posição premiada.

**Os Axiomas do ICM:**
1. Fichas ganhas valem *menos* do que fichas perdidas (Risco Premium).
2. O Chip Leader sofre menos pressão (Bubble Factor menor) e, portanto, pode agredir ranges mais amplos.
3. Stacks médios (Mid-stacks) são reféns da sobrevivência, não podendo colidir entre si sem destruir o próprio *valuation* em favor do Chip Leader ou do Short Stack.

---

## 3. O Laboratório de Distorção

Utilize a Calculadora Malmuth-Harville abaixo. Modifique a estrutura de premiação e os stacks dos jogadores. Observe a coluna **Delta**: ela revela o abismo entre o que as suas fichas representam (Prop. %) e o seu verdadeiro valor financeiro (ICM Eq %).
`;

export default function ChipEvVsIcmEvPage() {
  return (
    <ArticleShell
      title="Laboratório ChipEV vs ICMev"
      subtitle="A distinção fundamental entre acumular plástico (fichas) e proteger patrimônio (valuation) na mesa final."
      category="Laboratórios & Exegese"
      categoryHref="/biblioteca?categoria=laboratorios"
      icon="fa-scale-unbalanced"
      shareTitle={`Laboratório ChipEV vs ICMev | ${SITE_CONFIG.author}`}
      shareUrl={`${SITE_CONFIG.baseUrl}/biblioteca/laboratorio-chipev-vs-icmev`}
      backLinkText="Voltar para Biblioteca"
      toc={extractMarkdownToc(content)}
      prevNext={{
        prev: { title: 'Falácia do Equilíbrio', href: '/biblioteca/falacia-equilibrio-pedagogia' },
        next: { title: 'Toy Games (Predator Mode)', href: '/biblioteca/toy-games' },
      }}
    >
      <GlassPanel className="border-l-accent-indigo group hover:border-l-accent-emerald border-l-4 p-8 shadow-2xl transition-colors sm:p-12 lg:p-16">
        <SotaMarkdown content={content} demoteHeadings />
      </GlassPanel>

      <div className="relative z-10 w-full">
        <EquityCalculator />
      </div>
    </ArticleShell>
  );
}
