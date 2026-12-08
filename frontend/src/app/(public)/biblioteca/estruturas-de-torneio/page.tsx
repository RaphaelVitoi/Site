/**
 * IDENTITY: Estruturas de Torneio GOLD
 * PATH: src/app/biblioteca/estruturas-de-torneio/page.tsx
 * ROLE: Artigo técnico classificando estruturas de premiação.
 * VERSION: v7.0 GOLD
 */

import type { Metadata } from 'next';
import Link from 'next/link';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import { ROUTES } from '@/constants/routes';
import { ArticleShell } from '@/components/ui/layout/ArticleShell';
import { extractMarkdownToc } from '@/lib/heading-slugger';
import { SITE_CONFIG } from '@/constants/site';

export const metadata: Metadata = {
  title: 'Arquétipos de Estruturas de Torneio',
  description: 'Framework de classificação e resposta mecânica perante curvas de premiação assimétricas.',
};

const content = String.raw`
# 📊 Classificação de Estruturas de Prêmios (Framework VITOI)

O entendimento estrutural das premiações ajuda a organizar adaptações de ICM, desde que a curva completa e o estado da mesa estejam declarados. Os templates abaixo são didáticos: não substituem a leitura do vetor de payouts nem a análise do confronto efetivo.

---

## 1. O Princípio do Denominador Correto

O percentual do 1º lugar deve ser calculado sobre o **Prize Pool Total** do torneio, não sobre a soma parcial dos prêmios in-the-money (ITM). Ele é um sinal inicial, não a classificação completa da estrutura.

$$ \%_{1st} = \frac{Prêmio_{1st}}{TOTAL\_POOL} $$

---

## 2. Templates operacionais

### A. TOP-HEAVY (▲)
- **Sinal inicial:** 1º lugar $\geq$ 25% do pool total.
- **Leitura necessária:** confirmar se a concentração dos primeiros saltos e o restante da curva sustentam a classificação.
- **Limite:** BF e pressão ICM devem ser calculados por confronto; não são propriedades fixas do rótulo.

### B. FLAT (▬)
- **Sinal inicial:** 1º lugar $\leq$ 18% do pool total.
- **Leitura necessária:** avaliar distribuição efetiva de posições e ITM.
- **Limite:** a curva flat não transforma um MTT em ChipEV puro; continua sendo necessário medir ICM no spot.

### C. HÍBRIDA (◆)
- **Sinal inicial:** 1º lugar entre 18% e 24%.
- **Método:** analisar a inclinação de todos os payjumps; o percentual do primeiro isolado não fecha a classe.

### D. PKO (💥)
- **Status:** fora do escopo do template Vanilla inicial.
- **Motivo:** bounties exigem modelo próprio e regras documentadas da sala; não devem ser reduzidos à curva estática de payouts.

### E. SATÉLITE (🎫)
- **Status:** fora do escopo do template Vanilla inicial.
- **Motivo:** a utilidade de ticket exige modelo terminal separado e não deve ser tratada pelo mesmo contrato de MTT.

---

## 3. Referência interna (Aula 1.2)

Dados declarados do cenário didático:

- **Total Players:** 126
- **Total Pool:** $1260
- **1st Prize:** $237.34 (18.8%)
- **Leitura:** 18,8% é um limiar operacional entre flat e híbrida; a classificação depende do vetor integral e de sua fonte.

**Impacto Paramétrico no Contexto (Mesa Final):**

| Hero (Def) | BF vs BTN | RP vs BTN |
| :--- | :--- | :--- |
| **BB** | 1.15x | 12.9% |
| **BTN** | 1.27x | 21.4% |

---
*Fonte: registro interno de estruturas, 2026. O cenário não certifica médias de salas ou validação externa.*
`;

export default function EstruturasDeTorneioPage() {
  return (
    <ArticleShell
  title="Arquétipos Estruturais"
  subtitle="O framework de classificação e resposta mecânica perante curvas de premiação assimétricas."
  category="Mecânica & ICM"
  categoryHref="/biblioteca?categoria=mecanica"
  icon="fa-chart-pie"
  shareTitle={`Arquétipos Estruturais | ${SITE_CONFIG.author}`}
  shareUrl={`${SITE_CONFIG.baseUrl}/biblioteca/estruturas-de-torneio`}
  width="reading"
  toc={extractMarkdownToc(content)}
  prevNext={{prev: { title: "Teto Equidade River ICM", href: "/biblioteca/teto-equidade-river-icm" }}}
>

      
        
          <GlassPanel className="border-l-accent-indigo group hover:border-l-accent-cyan border-l-4 p-8 shadow-2xl transition-colors lg:p-12">
            <SotaMarkdown content={content} demoteHeadings />
          </GlassPanel>

          <GlassPanel className="border-accent-indigo/30 flex flex-col items-start justify-between gap-4 p-6 sm:flex-row sm:items-center">
            <div>
              <span className="text-accent-indigo-light block font-mono text-[10px] font-bold uppercase">
                Aprofundar na Enciclopédia PMev (SSOT)
              </span>
              <h2 className="m-0 mt-1 text-base font-black tracking-tight text-white uppercase">
                Modelagem Formal de Satélites &amp; Torneios PKO
              </h2>
              <p className="text-text-muted m-0 mt-1 text-sm">
                Estude a álgebra matricial de premiações flat em Satélites (Arco 09) e Bounties Progressivos (Arco 03).
              </p>
            </div>
            <div className="flex flex-wrap gap-2">
              <Link
                href={`${ROUTES.ENCICLOPEDIA}/arco-09-satelites-epstein-zin-e-renyi`}
                className="border-accent-indigo/40 bg-accent-indigo-surface hover:bg-accent-indigo-surface-active inline-flex items-center gap-2 rounded-full border px-4 py-2 text-xs font-black tracking-widest text-white uppercase transition-colors"
              >
                <i className="fa-solid fa-book-journal-whills text-xs" aria-hidden="true" />
                <span>Satélites (Arco 09)</span>
              </Link>
              <Link
                href={`${ROUTES.ENCICLOPEDIA}/arco-03-pko-pmev-hjb-e-bregman`}
                className="inline-flex items-center gap-2 rounded-full border border-white/15 bg-white/5 px-4 py-2 text-xs font-black tracking-widest text-white uppercase transition-colors hover:bg-white/10"
              >
                <i className="fa-solid fa-scroll text-xs" aria-hidden="true" />
                <span>PKO (Arco 03)</span>
              </Link>
            </div>
          </GlassPanel>
        
      
    
</ArticleShell>
  );
}
