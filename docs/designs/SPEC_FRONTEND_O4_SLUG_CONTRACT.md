---
title: "O4 — Contrato único dos [slug] de conteúdo (Goldfish)"
tipo: design
status: implemented (2026-12-07; gates no relatório Goldfish §9, execução O4)
owner: site-governance
updated_at: 2026-12-07
id: design-2026-12-07-frontend-o4-slug-contract
escopo:
  Site -- contrato unico server-side dos slugs dinamicos de conteudo (loader por
  secao, matriz de estados)
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07"
verificado:
  - medicao Prisma somente-leitura registrada (13 Content, 9 publicados, 4
    rascunhos)
  - smoke renderizado -- slug vivo 200 com H1 unico e namespace cruzado 404
  - Jest do loader e das suites de conteudo verdes
nao_verificado:
  - banco de producao (medicao sobre o dev.db local)
  - limpeza de duplicatas sombreadas e da tabela Lesson (sem escrita nesta onda)
source:
  reports/reviews/goldfish_review_20261207.md (Fase 4, Onda O4) + medição Prisma
  2026-12-07
---

# O4 — Contrato `[slug]`: medir, depois unificar

## Medição (2026-12-07, somente leitura sobre `frontend/prisma/dev.db`)

Tabela `Content`: **13 linhas, 9 publicadas, 4 rascunhos**.

| slug                                | categoria  | publicado | alcançável via                                 | nota                                           |
| :---------------------------------- | :--------- | :-------- | :--------------------------------------------- | :--------------------------------------------- |
| falacia-das-pot-odds-e-perspectiva  | biblioteca | sim       | **`/biblioteca/[slug]` (único dinâmico vivo)** | ligado pelo índice (catálogo `physical:false`) |
| entendendo-o-icm-e-suas-heuristicas | biblioteca | sim       | física sombreia                                | duplicata DB × página física                   |
| hermeneutica-blefe                  | biblioteca | sim       | física sombreia                                | idem                                           |
| motor-diluicao                      | biblioteca | sim       | física sombreia                                | idem                                           |
| paradoxo-valuation                  | biblioteca | sim       | física sombreia                                | idem                                           |
| estado-da-arte                      | artigos    | sim       | física sombreia                                | idem                                           |
| smart-sniper                        | artigos    | sim       | física sombreia                                | idem                                           |
| validacao-smart-sniper              | artigos    | sim       | física sombreia                                | idem                                           |
| leitura-icm                         | aulas      | sim       | física sombreia (`/aulas/leitura-icm`)         | idem                                           |
| a-matematica-do-vies                | biblioteca | não       | —                                              | rascunho                                       |
| amortizacao-da-edge                 | biblioteca | não       | —                                              | rascunho                                       |
| aula-1-2                            | aulas      | não       | —                                              | rascunho                                       |
| aula-icm                            | aulas      | não       | —                                              | rascunho (slug também é origem de redirect)    |

`Lesson`: 3 linhas, nenhum leitor nas rotas atuais (dual-write do
`seed_lesson.py`, que também sincroniza `Content` com `isPublished=1`).

Conclusão: **não é o caso "publicado = 0 → deletar"** da Fase 4, porque um
artigo publicado e linkado vive só pelo canal dinâmico. Mas 8 dos 9 publicados
são duplicatas mortas sombreadas pelas físicas — o canal dinâmico hoje sustenta
exatamente 1 artigo, o que muda o tamanho certo da solução: **um contrato server
único e mínimo**, não uma plataforma CMS.

## Estado atual (três implementações do mesmo dado)

- `aulas/[slug]`: server, `prisma.content.findFirst({slug, isPublished})`,
  `catch → null → notFound()` (erro de banco vira 404).
- `biblioteca/[slug]`: server busca e entrega a `DynamicArticleClient`
  (`'use client'` + SWR refazendo fetch para `/api/v1/content/[slug]` — dupla
  via, hidratação do artigo inteiro, estados 401/403/loading próprios do
  client).
- `api/v1/content/[slug]`: único consumidor é o client acima.

## Decisão: contrato único server-side

- **D1 — Loader único** `src/lib/content-article.ts`:
  `getPublishedContent(section, slug)` com namespace por seção via `category`
  (`aulas → ['aulas']`; `biblioteca → ['biblioteca','artigos']`, conferido
  contra os dados medidos). Extração de TOC (`extractTableOfContents`) mora no
  loader, com teste.
- **D2 — Matriz de estados explícita:** publicado → renderiza; ausente **ou**
  não publicado → `notFound()`; **erro de banco propaga** (error boundary,
  HTTP 500) — nunca rotulado como inexistente. Isto corrige a regra 5 do
  `ROUTES.md` na prática.
- **D3 — `biblioteca/[slug]` vira server puro** sobre o `ArticleShell` (mesma
  grade/aside do client atual, `demoteHeadings`, narração como ilha). Estados de
  loading/401/403 do SWR desaparecem por construção; some o segundo fetch.
- **D4 — Deletar as peças exclusivas do caminho client:**
  `DynamicArticleClient.tsx`, `GET /api/v1/content/[slug]` e o teste
  `dynamic-article-status.test.tsx` (cobria estados do client que deixam de
  existir; substituído por testes do loader). Ajuste do comentário em
  `SotaMarkdown` que citava a API.
- **D5 — Sitemap continua só-físicas** (decisão O3 mantida): o slug dinâmico
  publicado é descoberto pelo índice; gerar sitemap com query ao banco no build
  acoplaria o build a um DB disponível, sem pedido do produto.
- **D6 — Sem escrita no banco nesta onda.** As 8 duplicatas sombreadas e a
  tabela `Lesson` ficam como resíduo registrado (limpeza de dados é decisão de
  produto/dados própria, não desta onda de código); o namespace por categoria
  impede que um slug de biblioteca renderize em `/aulas/*` e vice-versa.

## Fronteira (Target Lock)

- Criar: `src/lib/content-article.ts`,
  `src/tests/content/content-article.test.ts`, esta spec.
- Modificar: `(public)/aulas/[slug]/page.tsx`,
  `(public)/biblioteca/[slug]/page.tsx`, `SotaMarkdown.tsx` (comentário),
  `ROUTES.md` (API removida, contagem 39, regra 5 pelo contrato real).
- Deletar: `biblioteca/[slug]/DynamicArticleClient.tsx`,
  `api/v1/content/[slug]/route.ts`,
  `src/tests/library/dynamic-article-status.test.tsx`.
- Proibido: escrever no banco, schema/migrations, `editorialRegistry`/corpus
  interno, páginas físicas e seus conteúdos.

## Critérios de saída / gates

1. Medição publicada registrada nesta spec (13/9/4 + tabela).
2. `check:routes` verde com 39 APIs; build exit 0 (as duas seções `[slug]`
   compilam; `/biblioteca/falacia-das-pot-odds-e-perspectiva` segue ƒ dinâmica).
3. Jest: loader (TOC + namespace) e suítes de conteúdo/sitemap verdes.
4. Grep: zero referência a `DynamicArticleClient` ou `/api/v1/content` em `src/`
   (exceto histórico em docs).
5. Smoke renderizado: HTTP 200 em
   `/biblioteca/falacia-das-pot-odds-e-perspectiva` com exatamente 1 `<h1>`;
   slug inexistente → 404.
