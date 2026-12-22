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
  /** Deep link para o laboratório do simulador; habilita o CTA "Testar no Simulador". */
  relatedLabHref?: string;
  /** Rótulo acessível do CTA (o texto visível é fixo e compacto). */
  relatedLabLabel?: string;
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
        desc: 'Os axiomas fundadores da cosmovisão matemática de Raphael Vitoi.',
      },
      {
        title: 'Hierarquia da Decisão',
        slug: 'hierarquia-da-decisao',
        desc: 'Como decidir sob incerteza: precedência lógica, árvores recursivas e o custo de cada nó.',
      },
      {
        title: 'Estado da Arte GOLD',
        slug: 'estado-da-arte',
        desc: 'Donk bet, micro-stacks e o confronto entre IA e HRC na fronteira do ICM pós-flop.',
      },
      {
        title: 'Protocolo Smart Sniper',
        slug: 'smart-sniper',
        desc: 'Gestão de carreira e seleção cirúrgica de spots: eficiência matemática em lugar de volume.',
      },
      {
        title: 'Validação Smart Sniper',
        slug: 'validacao-smart-sniper',
        desc: 'Simulações de alta fidelidade que validam o Protocolo Smart Sniper em dados reais.',
      },
      {
        title: 'De Claudico a Pluribus',
        slug: 'genealogia-dos-solvers-claudico-a-pluribus',
        desc: 'De Claudico a Pluribus: solvers, continual resolving e o passivo multiway que a PMev formaliza.',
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
        desc: 'Como os sizings se comprimem pós-flop quando o risco futuro entra na conta.',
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
        desc: 'Stacks, payouts e equidade não-linear: a mecânica essencial do ICM, sem atalhos.',
      },
      {
        title: 'O ICM contra a mesa real',
        slug: 'icm-contra-a-mesa-real',
        desc: 'Quinze mil estados de torneios reais testam o ICM contra as fichas.',
        isLab: true,
        relatedLabHref: '/simulador?cenario=icmev-puro',
        relatedLabLabel: 'Abrir o ICMev puro no Simulador Mestre',
      },
      {
        title: 'Heurística ICM Pós-Flop',
        slug: 'heuristica-icm-pos-flop-aula',
        desc: 'Decidir depois do flop além do mapa pré-flop: heurísticas de ICM em mesas reais.',
      },
      {
        title: 'Motor de Diluição',
        slug: 'motor-diluicao',
        desc: 'Diluição de equidade entre streets e a preservação do valor de torneio.',
      },
      {
        title: 'Teto Equidade River ICM',
        slug: 'teto-equidade-river-icm',
        desc: 'O teto de equidade no river sob ICM: limites assintóticos da última aposta.',
        isLab: true,
        relatedLabHref: '/simulador?cenario=agonia',
        relatedLabLabel: 'Explorar colapso do MDF no Simulador Mestre',
      },
      {
        title: 'Estruturas de Torneio',
        slug: 'estruturas-de-torneio',
        desc: 'Payouts flat versus top-heavy: como a curva de prêmios reescreve cada decisão.',
      },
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
        desc: 'Valor nominal versus valor real: quando o número de fichas mente sobre o prêmio.',
      },
      {
        title: 'Axioma do EV Fold Dinâmico',
        slug: 'axioma-ev-fold-dinamico',
        desc: 'O custo de oportunidade do fold: esperar pelo spot certo também custa.',
      },
      {
        title: 'Insolvência das Pot Odds',
        slug: 'insolvencia-das-pot-odds',
        desc: 'Por que odds atrativas destroem valor em potes multiway: RIO, profundidade de stack e o Coeficiente de Insolvência.',
      },
      {
        title: 'A Falácia das Pot Odds e a Perspectiva',
        slug: 'falacia-das-pot-odds-e-perspectiva',
        desc: 'EV do fold, reverse implied odds e a amortização da edge: o abismo entre odds atrativas e valor real.',
      },
      {
        title: 'Risco de Ressurreição',
        slug: 'risco-de-ressurreicao',
        desc: 'A probabilidade de o adversário dobrado sobreviver — e de punir quem o deixou vivo.',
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
        desc: 'Um modelo estocástico para o desvio comportamental do field: quando o erro vira variável.',
      },
      {
        title: 'Hermenêutica do Blefe',
        slug: 'hermeneutica-blefe',
        desc: 'Ler linhas como texto: semiótica das narrativas que cada jogador conta à mesa.',
      },
      {
        title: 'Psicologia High Stakes',
        slug: 'psicologia-high-stakes',
        desc: 'A neurofisiologia do tilt e a decisão sob pressão extrema nos torneios high stakes.',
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
        desc: 'Decomposição socrática de mãos ao vivo e das árvores de decisão que as sustentam.',
        isLab: true,
      },
      {
        title: 'A Amortização da Edge',
        slug: 'voce-aprende-poker-errado',
        desc: 'Sobrevida, variância e retorno composto: a matemática de durar no torneio.',
        isLab: true,
      },
      {
        title: 'Teoria da Perspectiva & PMev',
        slug: 'teoria-da-perspectiva',
        desc: 'Seis camadas formais, uma cadeia compositiva e o ledger das doze hipóteses da PMev.',
        isLab: true,
        relatedLabHref: '/simulador?cenario=paradoxo',
        relatedLabLabel: 'Testar o Paradoxo da Valuation no Simulador Mestre',
      },
      {
        title: 'Falácia do Equilíbrio',
        slug: 'falacia-equilibrio-pedagogia',
        desc: 'O GTO ingênuo versus a exploração real: onde o equilíbrio de livro falha na mesa.',
      },
      {
        title: 'Laboratório ChipEV vs ICMev',
        slug: 'laboratorio-chipev-vs-icmev',
        desc: 'Comparador interativo: a mesma mão em equidade de fichas e em equidade monetária.',
        isLab: true,
        relatedLabHref: '/simulador?cenario=chipev',
        relatedLabLabel: 'Comparar ChipEV vs ICMev no Simulador Mestre',
      },
      {
        title: 'Toy Games (Predator Mode)',
        slug: 'toy-games',
        desc: 'Toy games em modo predador: cenários mínimos onde só restam stacks, ICM e EV.',
      },
      {
        title: 'Nós de Calibração (Aula 1.2)',
        slug: 'nos-de-calibragem',
        desc: 'Validação empírica dos 97 nós pareados da Aula 1.2, com referencial visual interativo.',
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
      relatedLabHref: e.relatedLabHref,
      relatedLabLabel: e.relatedLabLabel,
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
      relatedLabHref: e.relatedLabHref,
      relatedLabLabel: e.relatedLabLabel,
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

export function articlePath(slug: string): string {
  return `/biblioteca/${slug}`;
}
