/**
 * IDENTITY: Toy Games GOLD (Predator Mode)
 * PATH: src/app/biblioteca/toy-games/page.tsx
 * ROLE: Artigo técnico demonstrando abstrações matemáticas GTO (Polaridade, Nuts Advantage).
 * VERSION: v7.0 GOLD
 */

import type { Metadata } from 'next';
import Link from 'next/link';
import PostFlopPanel from '@/components/simulator/panels/PostFlopPanel';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import { ROUTES } from '@/constants/routes';
import { ArticleShell } from '@/components/ui/layout/ArticleShell';
import { extractMarkdownToc } from '@/lib/heading-slugger';
import { SITE_CONFIG } from '@/constants/site';
import ToyGamesLab from '@/content/interativo/toy_games_page';

export const metadata: Metadata = {
  title: 'Toy Games (Predator Mode)',
  description: 'Abstrações laboratoriais GTO e ICM: Polarização, Teto de RP, Negação de Perspectiva e Fold Estrutural.',
};

const content = String.raw`
# Laboratório Toy Games (Paradigma VITOI)

No **Paradigma VITOI**, reduzimos a complexidade sistêmica a **Toy Games** — abstrações cirúrgicas que expõem as invariâncias matemáticas do equilíbrio. Aqui, o foco não é apenas GTO, mas a exploração das assimetrias de risco e o colapso das defesas sob pressão de ICM.

---

## 1. Conceitos Centrais de Raphael Vitoi

### A. Teto do RP (RP Ceiling)
O limite mecânico de defesa imposto pelo Risk Premium. Não é binário (como a "Death Zone" em 40%) - é gradual e já opera em níveis baixos como 6%. O defensor (OOP) defende até onde o RP permite, e não pelo MDF clássico. No "Teto", qualquer desvio adicional de defesa pioraria seu EV monetário, permitindo que o agressor expanda blefes impunemente.

### B. Vantagem de Risco (Risk Advantage)
Em um confronto direcional entre agressor (A) e defensor (D), a assimetria é expressa como $\Delta RP_{A\to D} = RP_{defensor} - RP_{agressor}$. Quando o resultado é positivo, o agressor possui o menor RP e, portanto, a **Vantagem de Risco** naquele confronto. A unidade é ponto percentual (p.p.) da diferença entre os RPs dentro da leitura ICMev/RP do spot.

Essa diferença não é um conversor linear de agressividade. Ela informa a direção e a gravidade relativa da pressão; estrutura de payouts, stacks efetivos, pote, posição, ranges e jogadores remanescentes determinam a transformação concreta em frequência e sizing. A Vantagem de Risco pertence ao jogador com menor RP, não a um rótulo fixo como “Hero”.

### C. Negação de Perspectiva
O CL não briga por fichas; briga por **Perspectiva Matemática**. Ele aposta para negar perspectiva alheia, mantendo rivais "algemados" pela pressão de sobrevivência.

### D. Especulação Assimétrica
O Mid-stack entra no pote não por *pot odds*, mas por **implied odds de ICM**. Investe pouco, absorve agressividade obrigatória do CL, e realiza equity passivamente. Se acerta, sua Perspectiva explode, enquanto o CL sofre pouco dano relativo.

### E. Fold Estrutural (A Falácia do "Overfold")
Em um toy game de ICM severo, uma frequência de fold muito alta contra o CL pode ser coerente com o spot e não um erro automático. "Overfold" é um vício de linguagem herdado do ChipEV quando ignora a utilidade não linear do torneio. O termo técnico correto é **Fold Estrutural**; a frequência concreta depende do cenário e deve ser calculada, não presumida como regra universal.

---

## 2. Estrutura dos Toy Games (Âncora Aula 1)

**Cenário Base:**
- **Board:** 22223 (Polarização Absoluta)
- **Range IP:** AA, QQ, JJ (18 combos)
- **Range OOP:** KK (6 combos - bluffcatcher puro)
- **Pote:** 100 | **Aposta:** 100 (Pot-size all-in)

### Parte I - IP RP=3% fixo, OOP RP progressivo (0% → 24%)
1. **TG1 (ChipEV):** IP 6v+3b, OOP call 50% (MDF perfeito).
2. **TG2 (OOP RP=6%):** IP bluffs aumentam para 4.2 combos. OOP folda levemente mais.
3. **TG3 (OOP RP=9%):** IP bluffs aumentam para 5 combos. OOP atinge o **Teto** e defende no limite que ele impõe. IP explora bluffando mais.
4. **TG4 (OOP RP=18%):** IP 6v vs 8b (desequilíbrio total). OOP mantém o mesmo Teto de defesa.

### Parte II - OOP RP=3% fixo, IP RP progressivo (9% → 21%)
1. **TG5 (IP RP=9%):** IP bluffs levemente acima do ChipEV. OOP com RP baixo paga **MENOS**.
2. **TG6 (IP RP=18%):** IP mantém range bluff-heavy. OOP folda cada vez mais.
3. **TG7 (IP RP=21%):** OOP chega a ~80% de fold contra o mesmo range do IP.

**Mecanismo:** Dobrar o IP (agressor) aumenta a stack dele e reduz a pressão ICM da mesa inteira, beneficiando todos os outros jogadores. O custo de "dar fichas" ao nêmesis supera o EV de capturar o blefe.
`;

export default function ToyGamesPage() {
  return (
    <ArticleShell
      title="Toy Games (Predator Mode)"
      subtitle="A abstração laboratorial das dinâmicas GTO: Polarização, Vantagem de Nuts e Isolamento de Ranges."
      category="Laboratórios & Exegese"
      categoryHref="/biblioteca?categoria=laboratorios"
      icon="fa-microscope"
      shareTitle={`Toy Games (Predator Mode) | ${SITE_CONFIG.author}`}
      shareUrl={`${SITE_CONFIG.baseUrl}/biblioteca/toy-games`}
      toc={extractMarkdownToc(content)}
      prevNext={{
        prev: { title: 'Laboratório ChipEV vs ICMev', href: '/biblioteca/laboratorio-chipev-vs-icmev' },
        next: { title: 'Nós de Calibração (Aula 1.2)', href: '/biblioteca/nos-de-calibragem' },
      }}
    >
      <GlassPanel className="border-l-accent-indigo group hover:border-l-accent-rose border-l-4 p-8 shadow-2xl transition-colors sm:p-12 lg:p-16">
        <SotaMarkdown content={content} demoteHeadings />
      </GlassPanel>

      {/* Laboratório interativo: cenários-extremo com Risk Premiums declarados.
          O modelo de deslocamento é didático-linear (declarado no palco);
          o cálculo de equilíbrio real está no Laboratório Canônico abaixo. */}
      <ToyGamesLab />

      <GlassPanel className="border-accent-indigo/30 flex flex-col items-start justify-between gap-4 p-6 sm:flex-row sm:items-center">
        <div>
          <h2 className="m-0 text-base font-black tracking-tight text-white uppercase">
            Testar ao vivo no Laboratório Canônico
          </h2>
          <p className="text-text-muted m-0 mt-1 text-sm">
            Simule AKQ, Clairvoyance [0, 1], Janda MDF e a matriz comparativa 13×13 ChipEV vs PMev.
          </p>
        </div>
        <Link
          href={ROUTES.SIMULADOR_CANONICO}
          className="border-accent-indigo/40 bg-accent-indigo-surface hover:bg-accent-indigo-surface-active inline-flex shrink-0 items-center gap-2 rounded-full border px-5 py-2.5 text-xs font-black tracking-widest text-white uppercase transition-colors"
        >
          <i className="fa-solid fa-flask-vial text-xs" aria-hidden="true" />
          <span>Abrir Lab Canônico</span>
        </Link>
      </GlassPanel>

      <div className="relative z-10 w-full">
        <PostFlopPanel scenarioId="toy_game_iso" activePlayers={2} heroIsIp={true} />
      </div>
    </ArticleShell>
  );
}
