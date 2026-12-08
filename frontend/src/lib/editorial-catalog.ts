import { ENCYCLOPEDIA_CATALOG } from '@/lib/encyclopedia-catalog';

/**
 * SSOT do acervo editorial público da Biblioteca (O3 Goldfish).
 *
 * Uma lista só: o índice (`biblioteca/page.tsx`), `ROUTES.LIBRARY` (via
 * `articlePath`) e o sitemap derivam daqui, e `check-routes-parity.mjs`
 * confere esta lista contra os diretórios físicos em
 * `src/app/(public)/biblioteca/*`. Artigo novo = 1 pasta física + 1 entrada
 * aqui (ou só a entrada, se for exclusivamente dinâmico via `[slug]` — O4).
 * O corpus interno não publicado continua em `src/content/editorialRegistry.ts`.
 */

export type ArticleItem = {
  title: string;
  slug: string;
  href?: string;
  desc?: string;
  isLab?: boolean;
  /** Termos de busca extras (topics/formatTags da enciclopédia); não renderizados. */
  searchTerms?: string[];
};

export type LibraryCategory = {
  id: string;
  title: string;
  icon: string;
  colorClass: string;
  badgeClass: string;
  articles: ArticleItem[];
};

/** Slugs sem `page.tsx` física — resolvem somente via `/biblioteca/[slug]` com conteúdo publicado. */
export const NON_PHYSICAL_ARTICLE_SLUGS = ['falacia-das-pot-odds-e-perspectiva'] as const;

const MANUAL_CATEGORIES: LibraryCategory[] = [
  {
    id: 'fundamentos',
    title: 'Fundamentos SOTA',
    icon: 'fa-book-journal-whills',
    colorClass: 'text-accent-indigo border-accent-indigo/30 shadow-[0_0_20px_rgba(99,102,241,0.15)]',
    badgeClass: 'bg-accent-indigo/15 text-accent-indigo-light border-accent-indigo/30',
    articles: [
      {
        title: 'Manifesto SOTA: Axiomas',
        slug: 'manifesto-sota-axiomas',
        desc: 'Os pilares matemáticos da cosmovisão de Raphael Vitoi.',
      },
      {
        title: 'Hierarquia da Decisão',
        slug: 'hierarquia-da-decisao',
        desc: 'Priorização lógica sob incerteza e árvores recursivas.',
      },
      {
        title: 'Estado da Arte GOLD',
        slug: 'estado-da-arte',
        desc: 'Donk bet, micro-stacks e a comparação IA vs. HRC no estado da arte do ICM pós-flop.',
      },
      {
        title: 'Protocolo Smart Sniper',
        slug: 'smart-sniper',
        desc: 'Detecção cirúrgica de assimetrias e exploração máxima.',
      },
      {
        title: 'Validação Smart Sniper',
        slug: 'validacao-smart-sniper',
        desc: 'Evidências empíricas e calibração de dados ao vivo.',
      },
      {
        title: 'De Claudico a Pluribus',
        slug: 'genealogia-dos-solvers-claudico-a-pluribus',
        desc: 'Genealogia dos solvers, continual resolving e passivo multiway do PMev.',
      },
    ],
  },
  {
    id: 'mecanica',
    title: 'Mecânica & ICM',
    icon: 'fa-gears',
    colorClass: 'text-accent-emerald border-accent-emerald/30 shadow-[0_0_20px_rgba(16,185,129,0.15)]',
    badgeClass: 'bg-accent-emerald/15 text-accent-emerald-light border-accent-emerald/30',
    articles: [
      {
        title: 'Downward Drift & Compressão',
        slug: 'downward-drift-sota',
        desc: 'A transformação dimensional de sizings pós-flop.',
        isLab: true,
      },
      {
        title: 'Geometria do Risco',
        slug: 'geometria-do-risco',
        desc: 'As cinco faces do ICM — do caos do PKO à mesa final — e a geometria de risco que governa cada uma.',
      },
      {
        title: 'Entendendo o ICM e Heurísticas',
        slug: 'entendendo-o-icm-e-suas-heuristicas',
        desc: 'Modelagem de stacks e equidade não-linear.',
      },
      {
        title: 'O ICM contra a mesa real',
        slug: 'icm-contra-a-mesa-real',
        desc: 'Quinze mil estados de torneios reais testam o ICM contra as fichas.',
        isLab: true,
      },
      {
        title: 'Heurística ICM Pós-Flop',
        slug: 'heuristica-icm-pos-flop-aula',
        desc: 'A tomada de decisão além dos solvers pré-flop.',
      },
      { title: 'Motor de Diluição', slug: 'motor-diluicao', desc: 'Diluição de equidade e preservação de torneio.' },
      {
        title: 'Teto Equidade River ICM',
        slug: 'teto-equidade-river-icm',
        desc: 'Limites assintóticos de aposta na última street.',
        isLab: true,
      },
      { title: 'Estruturas de Torneio', slug: 'estruturas-de-torneio', desc: 'Impacto dos payouts flat vs top-heavy.' },
    ],
  },
  {
    id: 'valuation',
    title: 'Valuation & Risco',
    icon: 'fa-scale-unbalanced',
    colorClass: 'text-accent-amber border-accent-amber/30 shadow-[0_0_20px_rgba(245,158,11,0.15)]',
    badgeClass: 'bg-accent-amber/15 text-accent-gold border-accent-amber/30',
    articles: [
      {
        title: 'Paradoxo da Valuation',
        slug: 'paradoxo-valuation',
        desc: 'A divergência entre valor nominal e valor real em fichas.',
      },
      {
        title: 'Axioma do EV Fold Dinâmico',
        slug: 'axioma-ev-fold-dinamico',
        desc: 'O custo de oportunidade de esperar por spots melhores.',
      },
      {
        title: 'Insolvência das Pot Odds',
        slug: 'insolvencia-das-pot-odds',
        desc: 'Por que odds atrativas destroem valor em potes multiway: RIO, profundidade de stack e o Coeficiente de Insolvência.',
      },
      {
        title: 'A Falácia das Pot Odds e a Perspectiva',
        slug: 'falacia-das-pot-odds-e-perspectiva',
        desc: 'O abismo entre o EV do Fold, a armadilha das Reverse Implied Odds e a Amortização da Edge.',
      },
      {
        title: 'Risco de Ressurreição',
        slug: 'risco-de-ressurreicao',
        desc: 'Probabilidade de sobrevida do adversário dobrado.',
      },
    ],
  },
  {
    id: 'psicologia',
    title: 'Psicologia Preditiva',
    icon: 'fa-brain',
    colorClass: 'text-accent-rose border-accent-rose/30 shadow-[0_0_20px_rgba(244,63,94,0.15)]',
    badgeClass: 'bg-accent-rose/15 text-accent-rose-light border-accent-rose/30',
    articles: [
      {
        title: 'Fator Ψ (Maluquice Humana)',
        slug: 'fator-psi-maluquice-humana',
        desc: 'Modelagem estocástica do desvio comportamental do field.',
      },
      {
        title: 'Hermenêutica do Blefe',
        slug: 'hermeneutica-blefe',
        desc: 'Interpretação semiótica de linhas narrativas na mesa.',
      },
      {
        title: 'Psicologia High Stakes',
        slug: 'psicologia-high-stakes',
        desc: 'Neurofisiologia do tilt e tomada de decisão sob pressão extrema.',
      },
    ],
  },
  {
    id: 'laboratorios',
    title: 'Laboratórios & Exegese',
    icon: 'fa-microscope',
    colorClass: 'text-accent-sky border-accent-sky/30 shadow-[0_0_20px_rgba(14,165,233,0.15)]',
    badgeClass: 'bg-accent-sky/15 text-accent-sky border-accent-sky/30',
    articles: [
      {
        title: 'Exegese da Decisão',
        slug: 'exegese-da-decisao',
        desc: 'Decomposição socrática de mãos e árvores de decisão.',
        isLab: true,
      },
      {
        title: 'A Amortização da Edge',
        slug: 'voce-aprende-poker-errado',
        desc: 'Cálculo de sobrevida e taxa de retorno composta.',
        isLab: true,
      },
      {
        title: 'Teoria da Perspectiva & PMev',
        slug: 'teoria-da-perspectiva',
        desc: 'Arcabouço formal de 6 camadas, cadeia compositiva e ledger das 12 hipóteses.',
        isLab: true,
      },
      {
        title: 'Falácia do Equilíbrio',
        slug: 'falacia-equilibrio-pedagogia',
        desc: 'Desmistificando o GTO ingênuo versus exploração real.',
      },
      {
        title: 'Laboratório ChipEV vs ICMev',
        slug: 'laboratorio-chipev-vs-icmev',
        desc: 'Comparador interativo de equidade de fichas e monetária.',
        isLab: true,
      },
      {
        title: 'Toy Games (Predator Mode)',
        slug: 'toy-games',
        desc: 'Cenários simplificados de combate puro de stacks.',
      },
      {
        title: 'Nós de Calibração (Aula 1.2)',
        slug: 'nos-de-calibragem',
        desc: 'Validação empírica dos 97 nós pareados da Aula 1.2 com o referencial visual interativo.',
        isLab: true,
      },
    ],
  },
];

const ENCYCLOPEDIA_BASE = '/biblioteca/enciclopedia';

export const LIBRARY_CATEGORIES: LibraryCategory[] = [
  ...MANUAL_CATEGORIES,
  {
    id: 'enciclopedia',
    title: 'Enciclopédia PMev',
    icon: 'fa-book-journal-whills',
    colorClass: 'text-accent-violet border-accent-violet/30 shadow-[0_0_20px_rgba(139,92,246,0.15)]',
    badgeClass: 'bg-accent-violet/15 text-accent-indigo-light border-accent-violet/30',
    articles: ENCYCLOPEDIA_CATALOG.filter((e) => e.group === 'enciclopedia').map((e) => ({
      title: e.shortTitle,
      slug: e.slug,
      href: `${ENCYCLOPEDIA_BASE}/${e.slug}`,
      desc: e.subtitle,
      searchTerms: [...e.topics, ...e.formatTags],
    })),
  },
  {
    id: 'tratados',
    title: 'Tratados & Provas',
    icon: 'fa-scroll',
    colorClass: 'text-accent-emerald border-accent-emerald/30 shadow-[0_0_20px_rgba(16,185,129,0.15)]',
    badgeClass: 'bg-accent-emerald/15 text-accent-emerald-light border-accent-emerald/30',
    articles: ENCYCLOPEDIA_CATALOG.filter((e) => e.group === 'tratados').map((e) => ({
      title: e.shortTitle,
      slug: e.slug,
      href: `${ENCYCLOPEDIA_BASE}/${e.slug}`,
      desc: e.subtitle,
      searchTerms: [...e.topics, ...e.formatTags],
    })),
  },
];

export const EDITORIAL_ARTICLES = MANUAL_CATEGORIES.flatMap((category) =>
  category.articles.map((article) => ({
    ...article,
    categoryId: category.id,
    physical: !(NON_PHYSICAL_ARTICLE_SLUGS as readonly string[]).includes(article.slug),
  })),
);

export type EditorialArticle = (typeof EDITORIAL_ARTICLES)[number];

export function articlePath(slug: string): string {
  return `/biblioteca/${slug}`;
}
