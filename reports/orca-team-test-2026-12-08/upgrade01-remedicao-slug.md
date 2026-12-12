# UPGRADE01-B1 — Re-medição da rota dinâmica [slug] (Argus, somente leitura)

- Hop: dispatch ctx_dde0b5b52d9c / task_238eeb9c2936, coordinator Virtus. Freeze de abertura: 2026-12-12T14:18:11-03:00 (brief fetch), HEAD medido 8e21195b1b5e03f8677c4b08b404d73d1f517944 (o brief cita 9bc22d14 como baseline da missão; o HEAD vivo medido por mim é 8e21195b — divergência de base declarada: re-medição é contra o código vivo atual).
- Listeners (medidos, intocados por mim): início :3000 PID21228, :17042 PID18764, :8933 PID2452, :8931 PID13120; fim :3000 PID9032 (trocou durante o hop, fora desta execução — nenhuma ação minha sobre listener), demais iguais. Nenhum processo encerrado por mim.
- Universo dinâmico: o catálogo editorial declara exatamente 1 slug não-físico (`NON_PHYSICAL_ARTICLE_SLUGS`, editorial-catalog.ts:34) — falacia-das-pot-odds-e-perspectiva. Slugs só-no-DB fora do catálogo: não enumerados (não consultado o banco neste hop) — declarado.
- Método: CDP via chrome-devtools MCP tentado 3x (new_page 1x + list_pages 2x, timeouts de 60s "waiting for the browser connection") — browser vivo por HTTP (127.0.0.1:9222/json/list respondeu com páginas) mas o conector MCP não conectou; medições ao vivo abaixo são por HTTP SSR (Invoke-WebRequest) + leitura de código. Breakpoints de layout (1920/1440/390) e clique real de TOC: NÃO VERIFICADO por renderer nesta rodada (declarado por item).

## Tabela snapshot aprovado × vivo

| # | item do snapshot (fonte citada) | snapshot aprovado | vivo medido (HEAD 8e21195b, HTTP) | veredito |
|---|---|---|---|---|
| 1 | Rota falacia HTTP 200 alcançável por links (sprint7-blocoA-consolidado.md:52 R1: "200 mas ausente do sitemap"; biblioteca-correcao-run.md:76 residual "além da falacia medida") | 200 | GET /biblioteca/falacia-das-pot-odds-e-perspectiva -> 200, 101871 bytes, title "A Falácia das Pot Odds e a Perspectiva Matemática", exatamente 1 <h1> no SSR | COINCIDE |
| 2 | Ausência no sitemap por desenho (R1: sitemap.ts:12 filtra `physical`; editorial-catalog.ts:34; teste navigation-and-sitemap:87 espera a ausência) | ausente | GET /sitemap.xml -> 200, 11430 bytes, contém "falacia-das-pot-odds-e-perspectiva" = False | COINCIDE |
| 3 | Larguras da referência dinâmica @1920 (biblioteca-correcao-run.md:25-27, Sentinela+Ars pos-fix: coluna 788, prosa 623, MAIN sota-container 1600) | 788 / 623 / 1600 | NÃO MEDIDO (renderer indisponível); estrutura viva mudou: [slug]/page.tsx:75-104 agora renderiza via ArticleShell → GlassPanel p-8/sm:p-12/lg:p-16 com <details> de TOC interno (sem a grade [1fr_300px] max-w-6xl do snapshot) e commits b4831fe5 (rail 75rem/coluna 804) + c09e0e6e tocaram o arquivo depois do snapshot | DIVERGE na estrutura (mudança intencional pós-snapshot); equivalência numérica de largura NÃO VERIFICADA — lacuna declarada, não presumida |
| 4 | Âncoras/TOC da rota (snapshot integral de âncoras da Biblioteca em biblioteca-correcao-run.md:14 — 157/157 @1440 nas rotas físicas medidas; a dinâmica falacia não consta enumerada nesse sweep) | lacuna no snapshot p/ esta rota | SSR: 4 hrefs #fragmentos únicos no HTML; ids extraídos por regex = 10 no documento e os 4 fragmentos NÃO casaram ids crus, mas cada fragmento ocorre 4x no HTML bruto (payload RSC) e ids escapados = 0 no parse tentado — inconclusivo por método | NÃO VERIFICADO (método SSR não resolve alvo; clique de TOC idem não exercitado) |
| 5 | Links internos da rota funcionais | (implícito no R1 "alcançável por links (2 artigos + constante ROUTES)") | 31 hrefs internos únicos extraídos do SSR, todos com status <400 (fetch um a um, bad_internal vazio) | COINCIDE |
| 6 | Paridade de rotas (biblioteca-correcao-run.md:47: check:routes 55+39+13 verde) | 55p/39api/13r | npm run check:routes agora: "55 páginas + 37 APIs + 13 redirects + catálogo 29 artigos (28 físicos)" verde | DIVERGE no número de APIs (39→37) com paridade verde; páginas/redirects/catálogo coincidem |
| 7 | Overflow/KaTeX/console por breakpoint (H3/H3b/Ars em rotas físicas; residual :76 diz dinâmica não auditada além da falacia) | fora do snapshot p/ esta rota | NÃO VERIFICADO (CDP indisponível); ocorrências "katex" no SSR = 0 (inconclusivo: corpo pode renderizar client-side) | NÃO VERIFICADO |

## Denominadores
- Itens do snapshot efetivamente localizados e citados: 6 (3, 4 e 7 com lacuna declarada na fonte).
- Pontos vivos medidos nesta rodada: status/título/H1 (1 rota), sitemap (1), links internos (31), check:routes (4 contagens), âncoras SSR (4 fragmentos).
- Breakpoints do snapshot para ESTA rota: nenhum enumerado na fonte (o 1920 das larguras é o único ponto de layout citado) — conjunto usado declarado: 1920 (item 3, não medido por renderer), 1440/390 previstos mas não executados sem CDP.

## Divergências nomeadas (com evidência)
D1. Estrutura da página [slug] mudou pós-snapshot (ArticleShell com slot de TOC em <details> interno + rail 75rem, commits b4831fe5/c09e0e6e) — equivalência de largura 788/623/1600 não se aplica ao layout vivo; medir de novo exige renderer.
D2. Contagem de APIs 39 (snapshot) → 37 (vivo) com check:routes verde.
D3. PID do :3000 trocou durante o hop (21228→9032) sem ação minha — restart externo ao hop, registrado.

## Não-verificado explícito
Larguras/overflow/console/clique de TOC em qualquer breakpoint (CDP MCP indisponível após 3 timeouts de 60s, browser vivo por HTTP); âncoras-alvo da falacia (parse SSR inconclusivo); slugs dinâmicos só-no-DB fora do catálogo; comportamento autenticado (fora do escopo, como no snapshot).

Zero edição de produto/commit/staging por este hop (status final conferido no reply ao coordinator).
