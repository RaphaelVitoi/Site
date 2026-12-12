# Sprint 7 Bloco A — Consolidado dos censos read-only (Virtus consolida; Ars gateia no Bloco B)

Baseline: Site HEAD `eda858ce` master; raiz `.gemini` `d183860` `fix/orca-vm-sonar-gate` intocada (porcelain medido vazio no pré-voo, divergência vs "staged" da ordem registrada no ACK). Telemetria Tier 1 em `reports/orca-team-test-2026-12-08/` (2M + 5??) lida, não editada pelos executores. Run `run_66c215709e38`, tasks A1 `task_9fa8da44323b`, A2 `task_99c139200efc`, A3 `task_21ce74f80076`, A4 `task_9538e7a8d618` — 4/4 completed. Zero escrita dos executores (porcelain final de cada hop idêntico ao inicial, conferido também por mim). Este arquivo é a única escrita nova pós-Bloco A (consolidação do coordinator).

## Estimador (A5) — previsto × compromisso × real

| hop | prev_aeris | compromisso Virtus | real (dispatch→completed) | timer | anomalia |
|---|---|---|---|---|---|
| A1 órfãos × Argus | 102 [51,204] σ51 OOD=false | 102 aceito | 194s (10:42:26→10:45:40Z) | 51–204s dentro | não (194 ≤ prev+2σ=204) |
| A2 duplicatas × Argus | 102 par [51,204] σ51; 204 seq declarado | **204 seq** (divergência de cenário: terminal único rejeitou dispatch paralelo, erro exato abaixo) | 107s (10:45:50→10:47:37Z) | 102–408s dentro | não (107 ≤ prev+2σ=204 e ≤ comp+2σ=408) |
| A3 routing × Sentinela | 93 [47,186] σ47 OOD=false | 93 aceito | 187s (10:42:27→10:45:34Z) | 46–187s no limite exato | não (igualdade em prev+2σ=187 não é >); 1s acima da faixa |
| A4 bug hunt × Artifex | 102 [51,204] σ51 OOD=true (célula n=0) | 102 aceito | 211s (10:42:28→10:45:59Z) | 51–204s excedido em 7s | **sim** (211 > prev+2σ=204 e > comp+2σ=204) |

Erro exato A2: `already has an active dispatch (ctx_58d1d1565ddf for task task_9fa8da44323b)` request `73eacf0f-17ac-4930-995c-bf274912754c` — dispatch paralelo ao terminal do Argus rejeitado; A2 despachado formal após o A1 completar, sequencial sem subagente (declarado pelo Argus).

## A1 — Órfãos/entropia (Argus; cobertura: 2976 tracked, estratos A–E declarados)

| item | evidência medida | classificação proposta | sev. proposta |
|---|---|---|---|
| `scripts/ops/todoist_mcp_bridge.js` + `.mjs` (par) | basename+stem 0 refs externas em tracked (re-conferido por mim: stem `todoist_mcp_bridge` 0 hits fora de reports) | órfão provado | média-baixa |
| `scripts/maintenance/wsl_optimize.sh` | stem 0 refs em todo o tracked (re-conferido por mim). **Errata de path minha:** tabela do Argus dizia `scripts/ops/`; path real tracked é `scripts/maintenance/` — conclusão mantida | órfão provado | baixa |
| `scripts/ops/Sync-REcosystemSota.ps1` | único hit por stem é o próprio arquivo (re-conferido) | órfão provado | baixa |
| `reports/orca-team-test-2026-12-08/sprint4-f4-rederivacao.md`, `sprint4-processo-log.md`, `sprint6-processo-log.md` | 0 refs por basename/stem fora de si (2 amostras re-conferidas por mim) | órfão provado (artefato de evidência sem citação) | baixa |
| `scripts/ops/ensure-dev-backend.test.mjs` | node:test que importa script vivo consumido por `frontend/package.json` predev e `Ensure-SiteHealthy.ps1` | falso positivo (consumidor por convenção; falta wiring declarado) | baixa |
| `reports/.../s6-f1-censo-schemas-2026-12-10.md` | citações só no mailbox (fora do tracked) | falso positivo por método (artefato recém-criado) | baixa/nenhuma |

Agregados: estrato A 33/37 com consumidores = legado intencional; 140/145 scripts fora do SCRIPTS_CATALOG têm consumidores → catálogo defasado/subset (entropia baixa do catálogo, item separado p/ veredito). `data/RECORD_INDEX.json` não-versionado declara 901 paths, 1 ausente em disco (entropia baixa de índice derivado). Lixo versionado por padrão = 0/2976. Não-verificado: restante dos 2976 fora dos estratos (não grep-conferido arquivo a arquivo) e consumidores fora do tracked (agendamentos, configs não-versionadas, invocação manual). Nota de contagem: worker_done do A1 diz "8 provados/4 artefatos"; a tabela integral lista 7 arquivos provados (3 artefatos) — vale a tabela.

## A2 — Duplicatas (Argus sequencial; exatos exaustivos por tamanho→SHA256 em 556 arquivos; near por basename ≤300 linhas J≥0,5)

| grupo | evidência (spot Virtus ✓) | classificação proposta | sev. |
|---|---|---|---|
| E1 21 pares imagens `aulas/entendendo-o-icm.../imageN.png` == `icm-heuristics/imageN.png` (~4,8MB) | hashes iguais (image1 ✓ `d515c9d34129`); ambos referenciados | cópia intencional c/ consumidor | média-baixa |
| E2 wasm `public/wasm/...bg.wasm` == `src/lib/engine/generated/...` | ✓ `c157c655e80d` ambos | cópia intencional (build+asset) | baixa |
| E3 `compile_commands.json` raiz == `core/tensor_engine/` | hash igual declarado | cópia intencional/gerada | baixa |
| E4 2 backups settings em `.claude/.ARQUIVE/...` | hash igual declarado | cópia intencional arquivada | baixa |
| E5 4 snapshots visuais idênticos (rotas protegidas) | 0 refs basename; consumo por convenção do runner | falso positivo | baixa |
| E6 imagens `memory/image/...` x3 + x2 idênticas | 0 refs | duplicata provada + órfão provado | baixa |
| E7 `reports/curation/.../S12.txt` == `S13.txt` | ✓ `b994e3560753` ambos | duplicata provada | baixa |
| E8 pares baseline `reports/impacto-sessao-...json` ×2 pares | refs dos dois lados | cópia intencional (baseline congelado) | baixa |
| E9 `guardian.yml.lock` == `Install-QuantumDependencies.ps1` (0B) | colisão trivial de vazio; .ps1 vazio candidato órfão por si | falso positivo (+nota órfão) | baixa |
| N1 `scenarios_toygame.js` docs/epics == frontend/src/content/interativo (41 linhas ✓, hashes distintos ✓) | J=1,000 aparado; refs 4/4 | cópia provada fora do lugar | média-baixa |
| N2 `quantum_tensor_engine.pyi` raiz × core (31×29 linhas, J=0,962) | diferença real de 2 linhas | duplicata provada (stub) | média-baixa |
| N3 rotas API / N4 layouts (boilerplate) | J 0,50–0,85; endpoints/segmentos próprios | falso positivo | baixa |

Não-verificado: near sem mesmo basename ou >300 linhas; ~8 paths com erro de acesso no hash (dirs/submódulos) excluídos. Cruzamento: par todoist .js/.mjs é duplicata-órfã coberta pelo A1 (fora do método do A2 por extensões distintas).

## A3 — Routing/wiring frontend (Sentinela; 55 page.tsx, 37 route.ts, 13 redirects reais, 56 probes HTTP, sem browser/CDP)

| item | evidência (spot Virtus ✓) | sev. proposta |
|---|---|---|
| R1 `/biblioteca/falacia-das-pot-odds-e-perspectiva` 200 mas ausente do sitemap | ✓ `sitemap.ts:12` filtra `physical`; ✓ `editorial-catalog.ts:34` slug único em `NON_PHYSICAL_ARTICLE_SLUGS`; ✓ teste `navigation-and-sitemap.test.tsx:87` espera a ausência; página alcançável por links (2 artigos + constante ROUTES) | baixa (só descoberta/SEO) |
| R2 `/login` fora do sitemap sem comentário declaratório | ✓ lista `sitemap.ts:38-97` sem /login; comentários só p/ templo/dashboard (`:27-28`) | informativa |

Limpo: 0 imports não resolvidos; 0 hrefs literais quebrados (13 distintos); 0 caminhos ROUTES quebrados (24); 13 redirects de destino existente; fetches `/api` literais casam handlers (incl. canonical/rag/laya predict); 0 componentes órfãos reais (9 candidatos = testes jest). Falsos positivos descartados documentados (headers regex, redirect seguido pelo cliente fetch, divergência 37×39 de método de contagem do check:routes). Não-verificado: crawl renderizado completo, imports dinâmicos template, 3 fetches variáveis (endpoint final), XML do sitemap item a item, runtime de handlers, conteúdo autenticado.

## A4 — Bug hunt estático (Artifex; .venv do Site 3.15.3, node v26.12.1)

| item | evidência | sev. proposta |
|---|---|---|
| Limpos: ruff 0.17.7 `--no-cache .` exit 0; eslint 10.15.0 exit 0 (erro exato da 1ª tentativa `-f unix` exit 2 declarado; rerun padrão exit 0, nada instalado) | comandos declarados | — |
| B1 pyright 1.1.414: `scripts/utils/ingest_rag.py:6-7` reportMissingImports `chromadb` ×2 (1 causa) | ✓ linhas 5–10 try/except ImportError + `sys.exit(1)` conferidas por mim; dep opcional não instalada | baixa |
| B2 tsc 7.0.2 `npm run typecheck` exit 1: 5× `exactOptionalPropertyTypes` — `MasterSimulatorLoader.tsx(33,11)`, `gemma/page.tsx(553,26)`, `gemma/page.tsx(683,19)`, `benchmark-pmev/page.tsx(62,8)`, `dbScenarioMapper.ts(140,3)` | ✓ re-rodado por mim: exit 1, exatamente essas 5 | média agrupada (gate typecheck vermelho; runtime não evidenciado) |

Não-verificado: types de `tests/` fora do include do pyright; runtime dos achados (estático apenas); suites fora das 4 ferramentas.

## Pedido ao gate (Bloco B)

Veredito por item sobre: (1) cada achado A1/A2/A3/A4 acima — **corrigir agora / backlog nomeado / falso positivo documentado**; (2) itens de entropia de índice/catálogo (SCRIPTS_CATALOG defasado, RECORD_INDEX 1 ausente); (3) escopo do Bloco C (somente itens aprovados). Nenhuma correção executada neste bloco; sem commit/push.

## Veredito Bloco B do Ars (append pós-gate, hop S7-B1 real 81s vs prev/comp 64s, timer 45–102s dentro, sem anomalia)

- **A1:** órfãos provados (par todoist, wsl_optimize.sh — path `scripts/maintenance/` e errata aceitos —, Sync-REcosystemSota.ps1, 3 artefatos reports) = **BACKLOG nomeado** (não deletar neste bloco sem checagem de consumidores fora do tracked: agendador/invocação manual; deleção só após essa checagem, hop próprio). `ensure-dev-backend.test.mjs` e `s6-f1-censo` = **falso positivo documentado**. Entropias SCRIPTS_CATALOG/RECORD_INDEX = **backlog** (regenerar/assumir subset declarado).
- **A2:** E1 (21 pares, ~4,8MB) = **backlog nomeado** (dedupe exige migrar consumidores; intencional hoje). E2/E3/E4/E8 = FP documentado (intencional/gerada/baseline). E5 = FP (runner). E6 + E7 (hash `b994e356` conferido no rerun do Ars) = backlog p/ remoção após checagem fora-tracked (E7 só com decisão de curadoria). E9 = FP (colisão 0B) + nota do `.ps1` vazio p/ backlog de órfãos. N1 (41 linhas conferem) = backlog médio-baixo (dedupe p/ fonte única). N2 = backlog (sincronizar stubs). N3/N4 = FP documentado.
- **A3:** R1 = **backlog nomeado de produto** (decidir incluir slug dinâmico ou manter exclusão declarada; não corrigir por impulso). R2 = backlog trivial (comentário declarando exclusão intencional). Restante limpo aceito como medido.
- **A4:** ruff/eslint limpos registrados. B1 = backlog nomeado (dep opcional c/ guarda). **B2 tsc ×5 = CORRIGIR AGORA** (único item; Ars re-rodou typecheck = exit 1, exatamente os 5 sítios).
- **Escopo do Bloco C definido pelo veredito:** (1) B2 tsc 5 sítios — aceite: typecheck exit 0 + jest/eslint dirigidos verdes, zero mudança de runtime além dos tipos; (2) R2 comentário no sitemap; (3) deleções de órfãos/duplicatas aprovadas **após** checagem fora-tracked (par todoist, wsl, Sync, E6, .ps1 vazio E9), cada uma com lista de consumidores consultada; (4) N1/N2 dedupes; (5) regenerar RECORD_INDEX + declarar papel do SCRIPTS_CATALOG. Fora do Bloco C: dedupe estrutural E1, decisão de produto R1, B1, todos os FP documentados.

## Bloco C — Execução e revalidação (append do coordinator)

Estimador do Bloco C (prev/comp/real): B1 64/64/81s sem anomalia | C1 99/99/83s sem anomalia | C2 107/107/80s sem anomalia | C3 99/99/110s sem anomalia (escopo encolhido N1, condicionante declarada) | C4 102/102/424s (10:56:03→11:03:07Z) **ANOMALIA prev+2σ e comp+2σ** (264s) por 160s — timer excedido; fila 14s, execução ~410s coincidindo com a invocação pyright de projeto declarada no item 8 (causa não isolada por medição separada) | C5 64/64/52s (11:03:43→11:04:35Z) dentro do timer 45–102s, sem anomalia (4s abaixo da faixa empírica [56,81]).

- **C1 (Artifex, verificado por mim):** 6 arquivos, `npm run typecheck` exit 0 re-rodado pela Virtus; diff só anotações `| undefined` (`MasterSimulatorLoader.tsx`, `MasterSimulator.tsx`, `gemma/page.tsx` tipos, `BenchmarkPmevContent.tsx`, `solver/types.ts`) + 1 comentário `sitemap.ts:29` (R2). Zero runtime por inspeção do diff; eslint dirigido e jest `navigation-and-sitemap + gemmaDictationCleanup` (14 passed) declarados pelo executor.
- **C2 (Argus, read-only):** candidatos (a) par todoist, (b) wsl_optimize.sh, (c) Sync-REcosystemSota.ps1, (d) 5 PNGs E6, (e) `.ps1` 0B = **LIBERADOS nas fontes consultadas** (schtasks 0 hits, ignored 0, nomes em arquivos-raiz de `.gemini` 0, Startup 0); superfícies serviços/Windows, registro Run, IDE/navegador e WSL **declaradas não-verificadas** (resíduo nomeado). N1/N2 **bloqueados p/ deleção simples**: consumidores nomeados dos dois lados (spot-checks da Virtus batem: `main.js:2`, `editorialRegistry.ts:99`, imports dos stubs nas linhas citadas).
- **C3 (Artifex, conferido por mim):** 10 deleções como ` D` sem staging/commit (paths exatos no porcelain; PNGs resolvidos por listagem+SHA256, grupos `43C944D9…` e `75596340…`); N2 sincronizado (`core/quantum_tensor_engine.pyi` +2 linhas raiz→core, diff conferido; hash final idêntico nos dois `.pyi` `7430971A…`, re-medido pela Virtus e pela Sentinela); `RECORD_INDEX.json` regenerado (`.venv record_index.py --rebuild` exit 0; `gerado_em 2026-12-12T07:55:09-03:00`, `commit_do_head eda858ce`, entrada stale ausente como campo arquivo — conferidos); `SCRIPTS_CATALOG.json` **inalterado** (diff vazio conferido). **Desvio nomeado do coordinator:** N1 **não** dedupado (fator medido novo do C2 supersede a premissa do escopo; deleção quebraria um dos dois lados consumidores) — vai ao re-gate como desvio fundamentado, não executado por impulso.
- **Papel do SCRIPTS_CATALOG (declaração do item 5, sem mudar estrutura):** catálogo **subset-declarado curado**, não censo exaustivo de scripts; estar fora dele não prova orfandade (140/145 fora do catálogo têm consumidores medidos no A1). Registro derivado `data/RECORD_INDEX.json` segue regenerável via `scripts/ops/record_index.py --rebuild` (arquivo ignorado/não-versionado).
- **C4 (Sentinela, revalidação independente):** itens 1–7 PASS (typecheck exit 0 re-medido; eslint dirigido exit 0; jest 2 suites/14 passed; diff confinado — `SCRIPTS_CATALOG` ausente do porcelain, N1 `git diff HEAD` vazio conferido também pela Virtus; deleções sem referência viva tracked fora de reports por grep dela; stub hash idêntico; RECORD_INDEX conferido). Item 8 **PASS com resíduo declarado**: pyright dirigido ao stub core = 0 errors exit 0 (nenhum erro novo do stub), mas a invocação de projeto da Sentinela (raiz do Site) retornou 53230 errors com o par chromadb presente + ocorrências fora do include — a contagem exata 2 do A4 não foi reproduzida sob invocação diversa; resíduo é de reprodutibilidade de invocação, não do stub. Regressão zero nos itens 1–7 medidos.

## Re-gate C5 do Ars (append pós-veredito; hop real 52s vs prev/comp 64s)

- **C1 APROVADO** (rerun typecheck do Ars exit 0; diff por amostragem confere só tipos + comentário). **Deleções D10 APROVADAS no escopo working-tree** (porcelain do Ars lista exatamente os 10 liberados no C2; deleção/commit final só sob ordem do Tier 0, restauração via git se consumidor externo aparecer; resíduo não-verificado serviços/registro Run/IDE/navegador/WSL mantido nomeado). **N2 APROVADO** (hash `7430971A…` idêntico medido pelo Ars). **RECORD_INDEX APROVADO**. **Desvio N1 APROVADO** (não dedupado; dedupe exige migração de consumidor em hop próprio — backlog mantido). **Item 8 APROVADO COM RESÍDUO** (contagem exata de projeto do pyright segue não-verificada fora da invocação dirigida). Métricas/anomalia do C4 não julgaram o mérito do diff.
- Estado final: diff em working tree sem commit/push (M7 + D10 + `??` deste consolidado; telemetria Tier 1 inicial intocada; `RECORD_INDEX.json` ignorado regenerado). Listeners conferidos de pé com os mesmos PIDs do pré-voo.
