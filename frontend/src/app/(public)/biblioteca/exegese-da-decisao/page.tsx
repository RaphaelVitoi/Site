/**
 * IDENTITY: Exegese da Decisão GOLD (Artigo Interativo)
 * PATH: src/app/biblioteca/exegese-da-decisao/page.tsx
 * ROLE: Artigo técnico imersivo demonstrando a desconstrução algorítmica da decisão de Poker.
 * VERSION: v7.0 GOLD
 */

import type { Metadata } from 'next';
import { GtoCfrContent } from '@/components/simulator/GtoCfrContent';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import { ArticleShell } from '@/components/ui/layout/ArticleShell';
import { extractMarkdownToc } from '@/lib/heading-slugger';
import { SITE_CONFIG } from '@/constants/site';

export const metadata: Metadata = {
  title: 'Exegese da Decisão',
  description:
    'Desconstrução da tomada de ação pela Tríade GTO/CFR: Arrependimento, Inferência Bayesiana e Modelagem Preditiva.',
};

const content = `
# A Exegese da Decisão

A tomada de decisão no poker de alta performance não é um evento instantâneo; é um **processo de exegese**. É a desconstrução estrutural e cronológica de como a mente de um Operador Soberano (ou uma IA SOTA) processa o caos do jogo antes de agir.

---

## 1. A Tríade da Resolução

Para que uma decisão atinja a Fricção Zero sob pressão severa, ela deve atravessar três camadas de validação, expostas em tempo real no nosso Laboratório Quântico abaixo:

*   **A Matriz Bayesiana (Passado/Preconceito):** Antes das cartas serem distribuídas, nós já temos um *Prior*. A Mente Bayesiana contrai o range do oponente baseando-se na textura do board e na frequência populacional.
*   **O Perfil Preditivo (O Fator Ψ):** A IA avalia a Telemetria: o oponente tem aversão ao risco? Ele superestima a vida de torneio? O Fator Ψ distorce o baseline teórico para explorar o medo humano de forma implacável.
*   **O CFR Engine (O Futuro/Arrependimento):** O *Counterfactual Regret Minimization* joga a mão contra si mesmo milhões de vezes na VRAM. Ele não busca a "vitória imediata"; ele navega pela árvore para encontrar a linha de dimensionamento (A* Pathfinding) que gerará o **menor arrependimento matemático possível**.

---

## 2. A Convergência SOTA

O amador tenta adivinhar as cartas. O solver comercial (legado) assume que o oponente é perfeito. A **Perspectiva Matemática** encontra o abismo entre os dois: ela utiliza o CFR para demarcar os limites da matemática fria, e o Perfil Preditivo para capturar a irracionalidade tática.

"A exegese da decisão é aceitar que o Call ou o Fold é apenas o sintoma final de uma cascata inegociável de probabilidades."
`;

export default function ExegeseDecisaoPage() {
  return (
    <ArticleShell
  title="Exegese da Decisão"
  subtitle="A desconstrução crônica da tomada de ação através da Tríade GTO/CFR: Arrependimento, Inferência Bayesiana e Modelagem Preditiva."
  category="Laboratórios & Exegese"
  categoryHref="/biblioteca?categoria=laboratorios"
  icon="fa-network-wired"
  shareTitle={`Exegese da Decisão | ${SITE_CONFIG.author}`}
  shareUrl={`${SITE_CONFIG.baseUrl}/biblioteca/exegese-da-decisao`}
  width="wide"
  toc={extractMarkdownToc(content)}
  prevNext={{next: { title: "A Amortização da Edge", href: "/biblioteca/voce-aprende-poker-errado" }}}
>

      
        
          <GlassPanel className="border-l-accent-emerald border-l-4 p-8 shadow-2xl lg:p-12">
            <SotaMarkdown content={content} demoteHeadings />
          </GlassPanel>

          <div className="relative z-10 w-full">
            <GtoCfrContent />
          </div>
        
      
    
</ArticleShell>
  );
}
