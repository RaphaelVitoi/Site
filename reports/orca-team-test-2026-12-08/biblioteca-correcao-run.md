# Biblioteca — Correção pós-Fatias Goldfish (run consolidado Virtus)

Missao: handoff Tier 0 via Tinsel Tier 1b `msg_a71a13b48134` + adendo B4 `msg_4990d73fc163`.
Repo `C:\Users\rapha\.gemini\Site`, HEAD `ab53053c` (Fatia 4). **Sem commit/push** (ordem Tier 0 pendente).
Listeners ao longo da missao (reconferidos em cada salto): `:3000` PID15224, `:17042` PID17764, `:8933` PID22920, `:8931` PID16992 — nenhum encerrado/reiniciado.

## Inventario (H1 Argus, somente leitura) → correcao → evidencia

Cadeia de saltos (despacho → reply final): H1 Argus `msg_e188707af199`→`msg_d57e7071c52f` (checkpoint `msg_a23881a536f4`) · H2 Artifex `msg_3b217374a1a8`→`msg_2540b244013a` (checkpoint `msg_a2b309e23183`) · H3 Sentinela `msg_3994680ad70d`→`msg_881c63c75dca` + correcao B4 `msg_7f32e8de7d42` (checkpoint `msg_34796e0879ea`) · H2b Artifex `msg_9060f6fff61a`→`msg_ff96725bd87c` + confrontacao `msg_fd398d57b30f` (checkpoint `msg_94904d00d333`) · H3b Sentinela `msg_0c0f77ed634e`→`msg_ea85cb5d04c1` (checkpoint `msg_3e235d3ef2b0`) · H4 Ars `msg_7f379264c2f5`→`msg_d4739751e093` (checkpoint `msg_3e192f0d8168`).

### [B1] LOTE 1 — Ancora TOC quebra por divergencia de slug (MEDIA)
- Causa: `heading-slugger.ts:48-55` extraia do markdown cru removendo todo `_` (linha 53 antiga), divergindo do `rehype-slug` sobre o texto renderizado (`SotaMarkdown.tsx:382`, via `TableOfContents.tsx:42`; extrator em `encyclopedia.ts:92-106`). 15 ancoras quebradas em 12 rotas (manifesto `#...evfold--0` vs id real `...ev_fold--0`; arco-03 `\chi...` cru vs KaTeX).
- Correcao (Artifex H2): `heading-slugger.ts:24-42` novo `stripHeadingFormatting` (spans `$$...$$`/`$...$` verbatim; fora deles remove `` ` * ~ `` e underscore so em borda de palavra) + uso em `:71`. Nenhum id renderizado alterado.
- Evidencia: pre-fix 15 quebradas/12 rotas (script do Artifex) → pos-fix 0/12 e 0/47 rotas do sitemap; Sentinela independente: 157/157 anchors resolvem (1440), spots mobile manifesto 18/18 e arco-03 11/11, regressao toy-games 18/18 e geometria 12/12. Teste novo `heading-slugger.test.ts` (7 casos reais; pre-fix 6 failed/1 passed → 7 passed; re-rodado pela Virtus e pelo Ars: 7/7). Spots proprios do Ars: 51 links / 0 quebrados em 4 rotas.
- **Veredito Ars: APROVADO** (sweep integral segue apoiado em H3/H3b; spots independentes dele reduzem o residuo).

### [B2] LOTE 2 — KaTeX cortado em 390px sem container rolavel (MEDIA so mobile)
- Causa: `SotaMarkdown.tsx:379` so dava `overflow-x-auto` a `.katex-display`; manifesto/arco-03 renderizam 0 `.katex-display` (equacoes `.katex` inline; manifesto widths 540/589 right 597/646 em 390px; cadeia ate raiz `overflow-x-hidden` so clipava).
- Correcao (Artifex H2, 1 linha): somar a `.katex` `inline-block, max-w-full, overflow-x-auto, overflow-y-hidden, pb-0.5` em variantes paralelas; `.katex-display` intacto. Nenhuma wrapper de pagina.
- Evidencia: 390px pos-fix manifesto docW=390 overRight=0 (maior right 333); arco-03 docW=390, 78 `.katex`, longa capada rolavel `scrollWidth 508/clientWidth 289`; 1440 docW=1440 overRight=0. Sentinela H3: **BLOQUEADO literal** apenas no criterio `scrollable assentado` (scrollWidth>clientWidth+1): manifesto 1 e arco-03 27 elementos delta<=2, zero >10, zero >50, zero capados.
- **Arbitragem do Ars (threshold que passa a reger B2):** rejeita literal delta>1. (i) docW<=innerWidth e todo `.katex` com `right<=innerWidth+2px`; (ii) delta<=2px = arredondamento, passa; (iii) delta>2 so passa se capada-rolavel de verdade (overflow-x auto + scrollLeft movel + dentro da viewport). Re-medicao assentada dele diverge do spot H3b (que contou 78/78 delta<=2): arco-03 = 76 delta<=2 + 2 capadas-rolaveis delta=142 (431/289) e delta=219 (508/289), `right=341<=390`, scrollLeft movel 0→120 nas duas — o mecanismo projetado do fix, nao transbordamento. Manifesto 3 deltas 0,2,1.
- **Veredito Ars: APROVADO sob o threshold arbitrado**, escopo manifesto/arco-03 a 390px + manifesto 1440px. Criterio futuro de bloqueio: qualquer `.katex` right>392 a 390px, ou delta>2 com overflow visible/hidden ou scrollLeft imóvel.

### [B4] LOTE 3 — Trilho de leitura estreito como mobile em 1920 (adendo Tier 0/Tier 1)
- Inventario (Sentinela, reproduz Tier 0 x528/w500): manifesto `width=reading` (`page.tsx:107`) MAIN `max-w-4xl` w896, grade 500/300 gap64, painel 500, prosa efetiva 370 — ALTA (47% da referencia 788, deficit 418px); toy-games `width=wide` (`page.tsx:83`) painel 628/prosa 527 — MODERADA; arco-03 layout proprio nao-shell prosa 939 — controle sem defeito. Causa: `ArticleShell.tsx:74` reading `max-w-4xl`, `:76` wide `max-w-5xl`, `:96` grade `[1fr_300px] gap-16`. Referencia dinamica `[slug]/page.tsx:80` grade `max-w-6xl` = coluna 788px.
- Correcao (Artifex H2b, so `ArticleShell.tsx:72-83`): com TOC → `max-w-[75rem]` (1200px; grade 1168 = coluna 804 + gap 64 + aside 300); sem TOC reading/wide/full byte-identicos; nenhuma pagina tocada.
- Evidencia pos-fix independente (Sentinela H3b + Ars): manifesto 1920 grade [804,300] painel 804 prosa 674 docW1920 (1440 identico em larguras); toy 804/703; arco-03 inalterado 939; 390 baseline exato (358/276, TOC none). Dinamica pos-fix conferida pelos dois: coluna 788, prosa 623, MAIN sota-container 1600 (ramo hasToc nao a alterou).
- **Arbitragem do Ars (alvo):** e a COLUNA DA GRADE de referencia (788px, faixa 788±32, com texto md>=623 sem overflow), nao o texto efetivo. 804 (+16) e 674/703 passam; texto maior que o da referencia por padding menor e aceito. Pre-fix dele conferido item a item com a Sentinela; divergencia de medicao do MAIN externo dele registrada (vale x512/w896 do shell, medido por ela).
- **Veredito Ars: APROVADO.** Residuo nomeado: prosa < coluna pelos paddings de pagina (manifesto `lg:p-16`, toy `p-8`) — aceito por superar a prosa 623 da referencia.

### [B3] Storage — sem correcao (residual nao-verificado aceito pelo Ars)
Erro `Access to storage is not allowed from this context` so na aba CDP criada no H1 (pageId11), 0 na aba pre-existente localhost, storage sincrono ok; sem stack/arquivo. Nao reproduzido em contexto de produto em H2/H3/H3b/H4. Nenhuma edicao de storage em qualquer salto. **Nao corrigido** — reabre so com reproducao em contexto de produto.

## Arquivos alterados (working tree, sem commit)
| arquivo | mudanca |
|---|---|
| `frontend/src/lib/heading-slugger.ts` | helper `stripHeadingFormatting` :24-42 + uso :71 (Lote 1) |
| `frontend/src/components/ui/layout/SotaMarkdown.tsx` | 1 linha :379, `.katex` rolavel (Lote 2) |
| `frontend/src/components/ui/layout/ArticleShell.tsx` | :72-83 trilho com TOC `max-w-[75rem]` (Lote 3) |
| `frontend/src/tests/content/heading-slugger.test.ts` | NOVO, 7 casos reais de B1 |
| `reports/orca-team-test-2026-12-08/biblioteca-correcao-run.md` | este artefato |

diffstat tracked: 3 files, 30 insertions, 9 deletions (+ teste novo untracked). Porcelain final = exatamente esses caminhos (HEAD `ab53053c`). Untracked concorrente `frontend/.width-check.mjs` visto as 19:55:41 por um ator transiente: medido pela Virtus como ausente em re-medicao (Test-Path False) — encerrado por medicao, sem toque.

## Validacoes (comandos exatos e resultados)
- `npm run build` (frontend): **BUILD_EXIT=0** x2 — variante nova `max-w-[75rem]`/`[&_.katex]:...` emitida no CSS fresco (ultimo CSS producao 20:03:47, posterior ao mtime do ArticleShell 20:03:00).
- `npm run check:routes` (frontend): **Paridade OK: 55 paginas + 39 APIs + 13 redirects + catalogo 29 artigos (28 fisicos) + Next ^16.5.0** (H2, H2b, H3, H3b).
- Jest dirigido `--runInBand` (8 arquivos H1 + `heading-slugger.test.ts`): **9 suites / 45 tests passed** (H2, H3, H3b); eslint nos arquivos tocados exit 0; jest `heading-slugger` isolado re-rodado pela Virtus e pelo Ars: 7/7.
- Guard de classes: `.venv\Scripts\python.exe -m pytest tests/test_classes_de_cor_nao_emitidas.py` (raiz Site): **2 passed** apos cada build fresco (le o CSS compilado).
- NAO re-executados pelo Ars no gate (aceitos como citados, residuo 8): build, check:routes, jest completo, eslint, guard pytest. Ele re-mediu: 3 diffs + teste, jest slugger, netstat integral, spots Playwright proprios (ancoras/larguras/.katex) em manifesto/arco-03/toy-games/dinamica.

## Vereditos
- Sentinela H3: L1 APROVADO; L2 BLOQUEADO literal (definicao), overflow/TOC/H1/console/rede aprovados nos escopos medidos.
- Sentinela H3b: L3 APROVADO no escopo exato (com residuos de padding nomeados).
- **Ars H4 (final): L1 APROVADO · L2 APROVADO sob threshold arbitrado · L3 APROVADO sob alvo=coluna · B3 residual nao-verificado aceito.** Nada aprova commit/push (ordem Tier 0 fora desta missao) nem os residuos abaixo.

## ETA real x estimado por salto
| salto | ETA declarado (checkpoint) | real medido (carimbos) |
|---|---|---|
| Virtus inicial | total 28±5 (H1 7±2, H2 10±4, H3 5±2, H4 6±2) | revisado a 46±11 e ~60±15 no caminho |
| H1 Argus | 25±10 | **4m19s** (19:46:26→19:50:44; checkpoint de abertura <1min antes, sem carimbo) |
| H2 Artifex | 45±15 | intervalo medido ~4min (repro 19:51:55→reply); total desde o despacho NAO VERIFICADO (sem carimbo de recebimento) |
| H3 Sentinela | 14-20±3 | **5m26s** total c/ B4 (19:56:51→20:02:18); bloco original 3m53s |
| H2b Artifex | 25±10 | **2m42s** (20:01:31→20:04:13) |
| H3b Sentinela | 10-15±3 | **1m28s** (20:04:48→20:06:17) |
| H4 Ars | 25±10 | **2m13s** (20:09:56→20:12:09) |

Calibracao registrada (sem punicao): todas as ETAs nominais superestimaram 3-10x — servidores/HMR ja quentes e varreduras medidas duram 1-5min; multiplicar escopo nominal nao ancora. Proximas: ancorar em duracao medida de salto analogo (reforco calibrado §13).

## Residuais nomeados (abertos, nao suavizados)
1. `[B3]` storage nao-verificado aceito (so reproducao em produto reabre).
2. `prevNext` em runtime no trilho com TOC (1168px estrutural por leitura; largura nao medida em rota real).
3. Ramo sem-TOC do ArticleShell: classes provadas intactas por diff; sweep visual completo nao refeito.
4. Comportamento autenticado: nenhum login exercitado nesta cadeia.
5. Sweep integral de ancoras (12 rotas) e de KaTeX 390px fora manifesto/arco-03: apoiado em H3/H3b + spots do Ars (4 rotas), nao re-varrido integralmente pelo gate.
6. Rota dinamica `[slug]` alem da falacia medida (corpo/outras nao auditados; fora de escopo).
7. Embeds do simulador nao exercitados (fora de escopo); pipeline de aulas/DB usa o mesmo extrator (`heading-slugger.ts:51-52`) e nao foi varrido ao vivo.
8. Prosa efetiva < coluna por padding de pagina (manifesto 674, toy 703) — aceito sob arbitragem do Ars, registrado.
9. Build/check:routes/jest-completo/eslint/guard nao re-executados pelo Ars (verdes citados por H2/H2b/H3/H3b).
10. Headings com underscore de enfase desbalanceado/codigo inline inexistentes no corpus medido (47 rotas sem quebra); quebra visual multilinha do KaTeX nao inspecionada por screenshot dedicado.
