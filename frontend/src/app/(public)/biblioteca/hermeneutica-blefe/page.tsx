/**
 * IDENTITY: Hermenêutica do Blefe GOLD (Artigo Interativo)
 * PATH: src/app/biblioteca/hermeneutica-blefe/page.tsx
 * ROLE: Artigo técnico sobre a desconstrução semântica e bayesiana do blefe.
 * VERSION: v7.0 GOLD
 */

import type { Metadata } from 'next';
import BayesianBeliefPanel from '@/components/simulator/panels/BayesianBeliefPanel';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import { ArticleShell } from '@/components/ui/layout/ArticleShell';
import { extractMarkdownToc } from '@/lib/heading-slugger';
import { SITE_CONFIG } from '@/constants/site';

export const metadata: Metadata = {
  title: 'A Hermenêutica do Blefe',
  description:
    'Desconstrução bayesiana da agressão ilegítima e exploração sistemática da entropia cognitiva do oponente.',
};

const content = `
# A Hermenêutica do Blefe

O blefe no poker de alta performance não é um ato de intuição isolada ou coragem descabida; é a **injeção proposital de entropia** no modelo mental do oponente. A Hermenêutica do Blefe trata da arte de interpretar e forjar narrativas que distorçam a Atualização Bayesiana da mesa.

---

## 1. A Semântica da Agressão Ilegítima

Todo bet conta uma história. A agressão ilegítima (blefe) é bem-sucedida quando a sua "história" é matematicamente indistinguível da agressão por valor. O GTO prescreve frequências exatas para tornar o oponente indiferente, mas a **Perspectiva Matemática** exige que você encontre falhas de interpretação (hermenêutica) no oponente.

Se o seu oponente superestima a sua taxa de blefe (Alta *P(Bluff)* no Prior dele), a utilidade intrínseca do seu blefe cai a zero, mas o valor extraído pelas suas mãos de valor (Nuts) explode exponencialmente.

---

## 2. Contração Bayesiana e o "Fator Ψ"

O ser humano não processa o teorema de Bayes com precisão natural. Quando submetido à pressão do ICM, a mente do oponente sofre um "drift" interpretativo: o medo da eliminação (Fator Ψ) altera o limiar de aceitação do blefe.

Interaja com o laboratório bayesiano abaixo. Ajuste a probabilidade percebida de blefe (*Likelihood*) e observe como a densidade de probabilidade (a Crença) do oponente se altera brutalmente após uma agressão no River. O blefe de elite ataca diretamente essa margem de erro perceptiva.
`;

export default function HermeneuticaBlefePage() {
  return (
    <ArticleShell
  title="A Hermenêutica do Blefe"
  subtitle="A desconstrução bayesiana da agressão ilegítima e a exploração sistemática da entropia cognitiva do oponente."
  category="Psicologia Preditiva"
  categoryHref="/biblioteca?categoria=psicologia"
  icon="fa-masks-theater"
  shareTitle={`A Hermenêutica do Blefe | ${SITE_CONFIG.author}`}
  shareUrl={`${SITE_CONFIG.baseUrl}/biblioteca/hermeneutica-blefe`}
  width="wide"
  toc={extractMarkdownToc(content)}
  prevNext={{prev: { title: "Fator Ψ (Maluquice Humana)", href: "/biblioteca/fator-psi-maluquice-humana" }, next: { title: "Psicologia High Stakes", href: "/biblioteca/psicologia-high-stakes" }}}
>

      
        
          <GlassPanel className="border-l-accent-rose group hover:border-l-accent-indigo border-l-4 p-8 shadow-2xl transition-colors lg:p-12">
            <SotaMarkdown content={content} demoteHeadings />
          </GlassPanel>

          <div className="relative z-10 w-full">
            <BayesianBeliefPanel initialRange="20.5%" label="Agressor (River Jam)" />
          </div>
        
      
    
</ArticleShell>
  );
}
