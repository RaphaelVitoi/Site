# UPGRADE01-B1′ / PRE23-B1 — Re-medição numérica do [slug] vivo (Argus)

- Hop: dispatch ctx_c9b83ba98921 (task_10958affe7cc, run run_d931b218058f), coordinator Virtus. Medição: 2026-12-12T16:23:16 a 16:25:57-03:00 (janela brief→última medição; wall dispatch→reply declarado no fechamento).
- HEAD início/fim: e73b9ba3fe3c4e94320284ebcad0616cd2ab73ae (inalterado; avança dos 58f5b7b8/9e09c271 citados em hops anteriores por commits do Tier 1 — árvore limpa no início e no fim).
- Listeners início/fim idênticos: :3000 PID9032, :17042 PID18764, :8933 PID18868, :8931 PID13120 (Get-NetTCPConnection -State Listen por porta). Nenhum encerrado/subido por mim; browser só via Playwright MCP contexto isolado argus-pre23-b1 (aba fechada ao fim).
- Método (o sondado no PRE23-INTAKE msg_97587cacf36d): browser_tabs new isolatedContext -> browser_resize por breakpoint -> browser_evaluate (métricas + cliques). Rota única do universo dinâmico do catálogo: /biblioteca/falacia-das-pot-odds-e-perspectiva (NON_PHYSICAL_ARTICLE_SLUGS, editorial-catalog.ts:34 — slugs só-no-DB fora do catálogo não enumerados: não-verificado).

## Tabela snapshot aprovado × vivo

Snapshot aprovado = upgrade01-remedicao-slug.md (B1 anterior, SSR) + biblioteca-correcao-run.md:14,25-28 (Sentinela/Ars) + sprint7-blocoA-consolidado.md:52 (R1).

| item (fonte) | snapshot aprovado | vivo medido (método) | veredito |
|---|---|---|---|
| Status/título/H1 da rota (R1 consolidado:52 "200"; B1 upgrade01 item1: 200/101871B/título/1×H1) | 200, título "A Falácia das Pot Odds e a Perspectiva Matemática", H1=1 | Playwright 1920/390/1440: navegou, title idêntico, h1count=1 nos 3 breakpoints | COINCIDE |
| MAIN sota-container @1920 (correcao-run:27 "MAIN sota-container 1600") | 1600px | main.sota-container rect = 1600px @1920 (seletor corrigido; o main externo do layout mede 1920) | COINCIDE (número) |
| Coluna/prosa da grade antiga @1920 (correcao-run:25-27: coluna 788, prosa 623, grade [1fr_300px] max-w-6xl linha80 antiga) | 788 / 623 | Estrutura viva distinta: sem grade — painel único .glass-panel = 1471px @1920 (1312@1440, 342@390), primeiro <p> longo do documento = 767@1920 / 768@1440 / 342@390; p dentro do painel (metadado) = 280px | DIVERGE estrutural (mudança intencional pós-snapshot: ArticleShell+details, rail 75rem commits b4831fe5/c09e0e6e); números de coluna/prosa do snapshot NÃO se aplicam ao layout vivo — não comparáveis por seletor, declarados |
| Overflow horizontal por breakpoint | H3/Ars nas rotas físicas (correcao-run:14,20-22 thresholds); p/ esta rota: fora do snapshot | docW=innerWidth nos 3 (1920/1920, 390/390, 1440/1440), overflow=false; katex=0 elementos nesta rota | COINCIDE no critério (sem overflow); KaTeX não aplicável a esta rota (0 elementos) |
| TOC âncoras/cliques (snapshot H1/B1: 4 fragmentos #o-piso..., #extensão..., #reverse..., #a-amortização...; alvos não resolvidos por SSR na B1) | não-verificado na B1 | @1920 cliques individuais 1-4: details aberto via summary, cada clique → hash correta, alvo H2 existe, scroll avançou (0→1405→1433→2009→2314), targetTop final 265/542/237/237 (todos visíveis); broken=0/4 nos 3 breakpoints (getElementById presente) | COINCIDE/fortalece (alvos existem e respondem; na B1 era inconclusivo) |
| Cliques em 390/1440 (subconjunto declarado: fragmentos 1 e 4) | — | 390: frag1 hash ok existe scrollAfter=1631 top=288; frag4 hash ok existe mas top=1698 (fora da viewport aos 500ms — smooth-scroll não concluído na janela de medição); 1440: frag1 top=265 ok, frag4 top=1118 idem limitação de janela | PARCIAL: existência+hash ok nos 2; destino-no-viewport do frag4 não confirmado na janela de 500ms nos 2 breakpoints menores |
| Console (§B3 storage) | erro de storage só na aba CDP criada da H1 | Playwright isolado @1920: browser_console_messages error → Total 2 msgs, Errors 0, Warnings 0 (0 retornadas no nível error) | DIVERGE do sintoma CDP (ausente aqui) — consistente com a leitura B3 de artefato de contexto, não de produto |
| Sitemap (R1) | falacia ausente por desenho | (medido na B1 por HTTP: ausente; não re-medido aqui p/ não duplicar — HTTP 200 da rota reconfirmado pelo goto do Playwright) | COINCIDE (herdado da B1, sem nova medição) |
| Autenticado | fora de escopo no snapshot | sessão do contexto isolado = "null" em /api/auth/session → anônimo | NÃO VERIFICADO autenticado (sem credencial nova, por desenho) |

## Denominadores
- Breakpoints medidos: 3/3 (1920, 390, 1440). Itens por breakpoint: docW/innerWidth, MAIN sota-container (só @1920 re-medido com seletor corrigido), painel/prosa, H1, âncoras quebradas, console (@1920), cliques (4/4 @1920; 2/4 subconjunto declarado @390 e @1440).
- Universo dinâmico do catálogo: 1 slug (falacia) — 1/1 medido.

## Não-verificado explícito
Largura do trilho TOC como aside (não existe mais aside: TOC é <details> dentro do painel — detailsW medido 1338@1920 / 273@390 / 1179@1440, summaryW=186 constante); scroll completo do frag4 em 390/1440 (janela 500ms); autenticado; slugs só-no-DB; console nos breakpoints 390/1440 (console lido só na visita @1920, cumulativo da sessão).

Zero edição de produto/commit/staging (escrita única: este artefato). Status final limpo exceto este arquivo novo.
