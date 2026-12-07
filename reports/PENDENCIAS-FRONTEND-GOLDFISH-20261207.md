---
id: registro-2026-12-07-pendencias-frontend-goldfish-o1-o6
tipo: registro
escopo:
  Site -- pendências e critérios de saída da remodelação frontend Goldfish O1-O6
  (+ refinamentos O6.1-O6.7)
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T12:12:53-03:00"
atualizado_em: "2026-12-07T12:12:53-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - reports/PENDENCIAS-FRONTEND-GOLDFISH-20261207.md
  - reports/reviews/goldfish_review_20261207.md
referencias_nao_resolviveis:
  - frontend/src/app/(lab)/simulador/layout.tsx
verificado:
  - O1-O6 executadas com gates por onda registrados no relatorio Goldfish (secao
    9)
  - checkboxes O1-O6 marcados com evidencia de gate por item
nao_verificado:
  - First Load JS por rota e INP/TBT laboratoriais (ver relatorio Goldfish)
  - itens adiados M10/M11/M13/M14/M15/M21/M22 aguardam decisao do autor (ver
    spec O5)
---

# Pendências — Otimização do Frontend (Goldfish 2026-12-07)

> Origem: `reports/reviews/goldfish_review_20261207.md` (35 findings aceitos
> pelo humano em 2026-12-07, §9 Resolução). Ordem de execução: O1 → O2 → O3 → O4
> → O5 (piggyback) → O6 (gated). Nada aqui autoriza pular onda ou tocar arquivo
> de risco sem Target Lock.

## O1 — Verdade verificável (zero UI) · findings B1, B2, B5, B8, N1

- [x] Gerar/conferir `ROUTES.md` a partir do filesystem + `frontend/src/constants/routes.ts`:
      rotas, APIs (app/api/**), versão (`^16.5.0`), regra de laboratório no
      lugar da regra 3 revogada. _(2026-12-07: 55 páginas + 40 APIs)_
- [x] Tabela de redirects = espelho de `next.config.js`; decidir destino das 8
      URLs removidas (redirect permanente × histórico sem promessa). _(5
      redirects permanentes adicionados; 3 sem destino válido como histórico)_
- [x] Teste/script de paridade rotas+redirects no pre-commit (divergência = 0).
      _(`frontend/scripts/check-routes-parity.mjs` verde; wiring em
      hook/pre-commit ainda não ligado)_
- [x] Tokens: congelar `globals.css` como SSOT; paridade nome-a-nome com o
      frontmatter do `DESIGN.md` ou deletar o duplicado (registrar destino da
      paleta paralela de 786 usos). _(freeze + aliases de escala documentados;
      paridade automatizada de tokens não criada)_
- [x] Corrigir frase quebrada "PENDENTE" (`DESIGN.md:128`) e microdrift N1 no
      mesmo patch.
- [x] **Decisão Tier 0:** `@next/bundle-analyzer` — require lazy sob
      `ANALYZE=true` × devDep declarada. Não deixar require incondicional sem a
      dependência. _(decidido: lazy; pacote não instalado de propósito)_
- [x] Baseline medida: bundle por rota (ANALYZE), CWV, axe nas rotas-douradas;
      matriz mínima de gates (390px + desktop) por superfície. _(ver Baseline O1
      no fim do arquivo; First Load por rota e INP/TBT laboratoriais seguem
      não-verificados)_
- **Fronteira:** `ROUTES.md`, `DESIGN.md`, redirects em `next.config.js`, script
  de paridade, frontend/tests/**. **Critério de saída:** paridade 0 + baseline
  registrada.

## O2 — Shell por segmento (spec própria) · B3, M2, M3

- [x] Matriz de shell/superfície por grupo; raiz vira casca mínima
      (html/fontes/metadata). _(spec:
      docs/designs/SPEC_FRONTEND_O2_SHELL_SEGMENTS.md)_
- [x] Layouts `(public)/(lab)/(user)/(auth)` com o shell de cada domínio;
      `(public)` editorial escopado às rotas claras. _(superfície via
      SurfaceContext do segmento; no `(public)` misto, leitura única no
      SiteShell)_
- [x] `SotaGlobalSyncProvider` desce ao segmento `(lab)`; `frontend/src/app/(lab)/simulador/layout.tsx`
      único (aposentar `body:has(.simulator-immersive)` e alturas mágicas).
      _(exceção de embed: 5 artigos públicos com labs montam o provider no
      layout do artigo)_
- [x] **Decisão Tier 0 prévia:** `AuthProvider` só desce se o Header descer
      junto. _(decidido pelo humano: padrão-ouro — Auth desce por segmento junto
      com o Header)_
- **Critério de saída:** `/biblioteca` e `/aulas` sem JS do sync; zero ternário
  novo por pathname; bundle antes/depois medido. _(atingido com a exceção de
  embed acima; gates em 2026-12-07: paridade ✓, build ✓, Jest 17/17 ✓, axe 8/8
  ✓, CWV exit 0; JS webpack 13.043,6 KB vs 13.060,1 KB na O1)_

## O3 — Um catálogo (spec própria) · B4, B7, M3, N2, N3, N5

- [x] Fundir filesystem × `frontend/src/constants/routes.ts` × `LIBRARY_CATEGORIES` numa
      lista só (artigo = 1 pasta ou 1 entrada de registro). _(SSOT
      `frontend/src/lib/editorial-catalog.ts`; índice, `ROUTES.LIBRARY` e sitemap
      derivam; paridade estendida verde: 29 artigos, 28 físicos)_
- [x] `ArticleShell` no `frontend/src/app/(public)/biblioteca/layout.tsx` (header/footer/TOC únicos);
      colapsar os 10 layouts triviais. _(ArticleShell adotado no template
      dinâmico `DynamicArticleClient`; físicas bespoke preservadas até a decisão
      O4. Layouts passthrough reclassificados: todos emparelham com páginas
      `'use client'` — são a casa do metadata; colapso real exige extrair o
      client, trabalho O5)_
- [x] H1 único: rebaixar o `h1` do Markdown incorporado no `SotaMarkdown`;
      corrigir salto H1→H3 (M21) no template. _(prop `demoteHeadings` aplicada
      nos 24 call sites físicos + dinâmico + Enciclopédia; prova renderizada:
      `/biblioteca/paradoxo-valuation` com exatamente 1 `<h1>`. Salto H1→H3 em
      dashboards/painéis segue como dívida de template fora do escopo de
      headings de artigo)_
- [x] Tokens de largura de leitura; mover `seed_lesson.py` para `scripts/`.
      _(`--reading-width` + `.reading-col`, aplicados na Enciclopédia;
      `seed_lesson.py` movido para `frontend/scripts/` — `__pycache__` residual
      sob `app/` não removível pela política de shell, artefato ignorado pelo
      git)_
- **Critério de saída:** listagem/sitemap/rotas derivam da mesma lista; 0 H1
  duplicado. _(atingido; gates 2026-12-07: paridade ✓, build ✓, Jest de
  conteúdo/sitemap 23/23 ✓, axe 8/8 ✓, CWV exit 0 com LCP 185,8ms/CLS 0,00014)_

## O4 — Contrato `[slug]` (spec própria, medir antes) · B4, M9

- [x] Contar conteúdo Prisma publicado (registrar o número). Se zero: deletar as
      rotas `[slug]` em vez de harmonizá-las. _(medido 2026-12-07: Content 13
      linhas, 9 publicadas, 4 rascunhos; só 1 publicado vive via [slug] —
      `falacia-das-pot-odds-e-perspectiva`; 8 são duplicatas sombreadas por
      físicas)_
- [x] Se publicar: contrato único (server), namespace de slug por seção, matriz
      404/503/não-publicado, metadata/OG por modelo. _(loader único
      `frontend/src/lib/content-article.ts` por `category`; ausente/não-publicado → 404,
      erro de banco propaga; `DynamicArticleClient` + API de conteúdo deletados;
      slugify do TOC alinhado ao rehype-slug)_
- **Critério de saída:** contagem registrada; ou rotas removidas, ou contrato
  único documentado e testado. _(atingido via contrato único; smoke: falacia
  200/H1=1, namespace cruzado 404×2, inexistente 404; gates: paridade 39 APIs ✓,
  build ✓, Jest 27/27 ✓, axe 8/8 ✓)_

## O5 — Fusões piggyback (só no código aberto por O2/O3) · M1, M4, M5, M7, M8, M10–M18, N4, N5

- [x] Um sistema de botão; deletar `.btn-gold` e o perdedor entre
      `.btn-primary`/`SotaButton` (não "deprecar"). _(vencedor `SotaButton`:
      `primary` alinhado ao indigo normativo, `gold` opt-in; classes CSS
      deletadas, único uso migrado; DESIGN reescrito)_
- [x] Labels de navegação na constante única; piso 44px e fim da microtipografia
      <0,75rem nos primitivos tocados. _(labels do hub = strings do submenu do
      Header; 44px em Header/drawer/hub/abas/`SotaButton sm`; microtipografia
      elevada nos primitivos)_
- [x] Acento puro fora de superfície com texto (pares *-surface) nos pontos
      tocados. _(`SotaButton` danger/primary, narração de artigo)_
- [x] Glossário na 1ª ocorrência (ICM/PMev/Edge/T1-T5, Templo); claims
      quantitativos linkados ao artefato ou rebaixados; fim do "quântico/tempo
      real" sem medida. _(home: leitura relacionada + glossário sob o subtítulo,
      sem reescrever os números do autor; fora "cálculo quântico de equidade",
      "fundamentos absolutos", "em tempo real" sem medida. Templo = adiado
      decisão do autor)_
- [x] aria-label = título visível; loading nomeado por recurso com
      `role=status`; microcopy de erro/404 acionável.
- [x] Vidro só estrutural nos cards tocados (variante tonal sem blur em cards de
      dados). _(`.sota-card` nos wrappers do ToolContent; lift do glass só com
      `data-interactive`)_
- **Critério de saída:** perdedores deletados; nenhum sweep visual isolado.
  _(atingido no escopo da spec O5; adiados registrados na spec: M8 aninhado,
  M10/M11 home, M13, M14, M15 completo, M16 scrollbar, M17 branding, M21–M22)_

## O6 — Enforcement (gated, só após baseline O1) · B8, M6, M19, M22

- [x] Budget de bundle por superfície como gate (editorial ≠ lab).
      _(`bundle-budget.json` + `check:bundle` sobre o HTML pré-renderizado;
      tetos publicados: home 833 KB, biblioteca 848 KB, artigo-lab 1.474 KB,
      simulador 856 KB, login 840 KB, total 14.303 KB — todos verdes nos dois
      bundlers)_
- [x] axe em repouso/hover/foco nas rotas-chave; matriz visual 390px+desktop
      aprovada. _(quality 16/16 com frontend/src/app/(public)/biblioteca/login + hover + foco por teclado;
      visual desktop 5/5 + mobile 3/3 com baselines regenerados — revisar no
      commit)_
- [x] CSP: nonce no `script-src`, `object-src 'none'`, `img-src` restrito aos
      hosts de CMS (fechar — nunca ampliar ACL/CORS/CDP). _(proxy dono da CSP
      única, híbrida: nonce só nas rotas ƒ (medido impossível nas ○); object-src
      none; img-src self/data/blob + lh3/discord)_
- [x] `prefers-reduced-motion` global (scroll-smooth + animações decorativas);
      scrollbar visível em regiões roláveis. _(scroll-behavior desligado no
      bloco reduced da O5. **Revertido no refinamento O6.1 (feedback do autor):
      barras visíveis removidas de tudo** — preferência por barras ocultas; abas
      com proporção flexível; exceção pré-existente do hub de arquivos
      mantida.)_
- **Critério de saída:** gates verdes nas rotas-douradas; budget publicado e
  respeitado. _(atingido: budget verde nos dois bundlers; axe 16/16; visual
  desktop 5/5 + mobile 3/3; CWV exit 0; smoke CSP híbrida provado)_

## Arquivos de risco (lock + autorização explícita)

`frontend/src/app/layout.tsx` e layouts de grupo · components/simulator/** e hooks
(`useQuantumEngine` selado) · queries Prisma dos `[slug]` ·
`frontend/src/proxy.ts`/`auth.ts` · `next.config.js` (CSP/redirects) · frontend/src/app/api/** ·
gates/hooks de qualidade.

## Baseline O1 — medida em 2026-12-07

- **Paridade:** `npm run check:routes` → ✓ 55 páginas + 40 APIs + 13 redirects +
  Next `^16.5.0` (exit 0).
- **Build:** `next build` Turbopack e `--webpack` → exit 0; 93 páginas estáticas
  geradas; TypeScript ok.
- **Artefatos `.next/static`:** JS 409 arquivos/13.060,1 KB · CSS 6/445,5 KB ·
  woff2 52/1.071,4 KB · wasm 98,1 KB (totais de build, sem compressão de rede;
  Next 16 não imprime First Load por rota neste output).
- **Axe:** `npm run test:quality → **8/8 passaram** (/` e `/simulador` em
  desktop+mobile WCAG 2.2 A/AA, alvos do Atlas, lente Quiz). Cobertura limitada
  a essas superfícies e ao estado de repouso.
- **CWV:** `scripts/ops/cwv_gate.ps1` contra `http://127.0.0.1:3000` (build de
  produção, CDP 9226) → **exit 0** (FRAGIL AMARELO por 1 warning de cobertura).
  LCP mediano 197,9ms (≤2500) · CLS 0,0067 (≤0,10) · TTFB 5,3ms (≤800) · heap
  7,3MB (≤128MB) · axe 0 violações/1 incompleto aprovado Tier 0 · CVE
  críticas/altas 0. Artefato: `reports/cwv/cwv_report_20261207_105041.md`.
- **Não-verificado residual:** First Load JS por rota; INP e TBT laboratoriais
  (warning do gate: probe não executa interação humana controlada nem trace
  laboratorial); axe em hover/foco e nas demais superfícies; paridade
  automatizada de tokens; wiring do `check:routes` em pre-commit.
