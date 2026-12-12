---
title: "O3 — Catálogo único + template de artigo no frontend (Goldfish)"
tipo: design
status: implemented (2026-12-07; gates no relatório Goldfish §9, execução O3)
owner: site-governance
updated_at: 2026-12-07
id: design-2026-12-07-frontend-o3-catalog-template
escopo:
  Site -- catalogo editorial unico e template de artigo (SSOT, H1 unico,
  larguras tokenizadas)
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07"
verificado:
  - paridade estendida verde (catalogo 29 artigos, 28 fisicos)
  - build exit 0 e Jest de conteudo/sitemap 23/23
  - H1 unico medido no HTML renderizado (paradoxo-valuation com 1 h1)
nao_verificado:
  - migracao das paginas fisicas bespoke (decisao de modelo na O4)
  - contraste renderizado fora das rotas cobertas pelo gate de qualidade
source:
  reports/reviews/goldfish_review_20261207.md (Fase 4, Onda O3) +
  SPEC_FRONTEND_O2_SHELL_SEGMENTS.md
---

# O3 — Catálogo único + template de artigo

## Problema (medido)

Três listas manuais descrevem o mesmo acervo e já divergem:

1. `LIBRARY_CATEGORIES` hardcoded em `biblioteca/page.tsx` (títulos, descrições,
   categorias, `isLab`);
2. `ROUTES.LIBRARY` em `constants/routes.ts` (paths consumidos por
   sitemap/Header/artigos);
3. o filesystem (28 `page.tsx` físicas em `biblioteca/*`), mais
   `ENCYCLOPEDIA_CATALOG` à parte.

Drift visível: `falacia-das-pot-odds-e-perspectiva` existe nas listas 1–2 sem
página física (só resolve se houver conteúdo Prisma publicado) e hoje entra no
sitemap mesmo assim. `editorialRegistry.ts` (corpus interno não publicado) é um
quarto conceito — **não** é o catálogo público e fica fora desta onda, apenas
consumindo `ROUTES.LIBRARY` como já faz.

No eixo de template: `ContentPageHeader` emite `<h1>` e o `#` inicial do
Markdown renderiza outro `<h1>` via `SotaMarkdown` — H1 duplicado em 22/28
artigos (Blocker B7). Larguras de leitura alternam `max-w-4xl`/`max-w-5xl` sem
token (N2). `seed_lesson.py` mora dentro do App Router (N3).

## Decisões

- **D1 — SSOT do acervo público editorial = `src/lib/editorial-catalog.ts`.**
  Novo módulo de dados (puro, client+server): categorias manuais hoje em
  `biblioteca/page.tsx` migradas verbatim, categorias Enciclopédia/Tratados
  derivadas de `ENCYCLOPEDIA_CATALOG` como já fazem, e lista plana
  `EDITORIAL_ARTICLES` com `physical: boolean` (exatamente um `false`: o slug
  só-dinâmico). O índice da biblioteca importa daqui — `LIBRARY_CATEGORIES`
  local é deletado.
- **D2 — `constants/routes.ts` deriva da lista.** `ROUTES.LIBRARY` mantém chaves
  e tipo literal atuais (consumidores e `editorialRegistry` intactos), mas os
  valores passam por `articlePath(slug)` sobre os slugs do catálogo. O sitemap
  passa a derivar de `EDITORIAL_ARTICLES` filtrando `physical` — slug sem página
  sai do sitemap até haver conteúdo (corrige o 404 anunciado em SEO).
- **D3 — Paridade cobre o catálogo.** `check-routes-parity.mjs` estendido: slugs
  do catálogo == slugs de `ROUTES.LIBRARY` == diretórios físicos de artigos em
  `biblioteca/*` (excluídos `[slug]` e `enciclopedia/`), com o conjunto
  não-físico declarado no catálogo como única exceção permitida.
- **D4 — H1 único via `SotaMarkdown demoteHeadings`.** Nova prop opcional:
  quando ativa, todo `h1` do Markdown renderiza como `h2` (`HeadingWithCopy`
  nível 2). Aplicada nos 24 call sites físicos `content={content}`, no template
  dinâmico e na Enciclopédia — todos sob `ContentPageHeader` (o H1 único).
  Default `false` preserva os demais usos.
- **D5 — `ArticleShell` nasce no template dinâmico.** Componente server
  (`components/ui/layout/ArticleShell.tsx`): root + `ContentPageHeader` +
  `<main>` do container + `ContentFooter` opcional. Adotado por
  `DynamicArticleClient` (que remove seu `ScrollToTop` duplicado — o `SiteShell`
  já o monta). Enciclopédia mantém template próprio (prev/next, callouts) com
  `demoteHeadings`. **Não** migrar as 28 físicas bespoke nesta onda: a Fase 4
  manda decidir o modelo `[slug]` (O4) antes de unificar conteúdo — reescrever
  28 páginas antes dessa decisão seria investir no modelo errado. Headers
  bespoke ficam como dívida registrada para a O4.
- **D6 — Larguras de leitura tokenizadas.** `--reading-width: 64rem` no
  `:root` + classe `.reading-col` em `globals.css`; aplicada ao container da
  Enciclopédia (hoje `max-w-5xl` avulso). Físicas bespoke alinham na O4.
- **D7 — Layouts "triviais" reclassificados, não deletados.** Inspeção: todos os
  layouts passthrough examinados (`quiz`, `templo/gemma`, `dashboard/files`,
  `smart-sniper`, e por padrão os demais) emparelham com páginas `'use client'`
  — são a única casa possível do `metadata` exportado. Colapsar sem extrair o
  conteúdo client quebraria o metadata. Ficam como exceção documentada; a
  extração da página client é trabalho piggyback (O5), não desta onda.
- **D8 — `seed_lesson.py` sai do router.** Move para
  `frontend/scripts/seed_lesson.py`; `__pycache__` sob `app/` removido. Nenhuma
  referência externa ao path antigo (grep).

## Fronteira (Target Lock)

- Criar: `src/lib/editorial-catalog.ts`,
  `components/ui/layout/ArticleShell.tsx`, esta spec.
- Modificar: `biblioteca/page.tsx` (import), `constants/routes.ts` (derivação),
  `app/sitemap.ts`, `scripts/check-routes-parity.mjs`, `SotaMarkdown.tsx`
  (prop), 24 páginas físicas (prop), `DynamicArticleClient.tsx` (shell+prop),
  `enciclopedia/[slug]/page.tsx` (prop+token), `globals.css` (token+classe),
  `ROUTES.md` (nota do script).
- Mover: `aulas/[slug]/seed_lesson.py` → `frontend/scripts/seed_lesson.py`.
- Proibido: conteúdo dos artigos (texto/markdown), `editorialRegistry.ts` e seu
  corpus, queries `[slug]` (O4), valores de token existentes.

## Critérios de saída / gates

1. `check:routes` verde incluindo catálogo↔constants↔filesystem.
2. Build exit 0; Jest de conteúdo/editorial (`editorial-registry`,
   `editorial-theory-boundaries`, `navigation-and-sitemap`) verde.
3. `test:quality` (axe) sem regressão no escopo coberto; CWV home sem regressão
   vs O2.
4. Grep: zero `<SotaMarkdown content={content} />` sem `demoteHeadings` sob
   `ContentPageHeader`; zero `.py` sob `src/app/`.
