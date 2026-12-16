---
id: auditoria-2026-12-09-routing-wiring
tipo: auditoria
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-09T22:30:00-03:00
commit: bef8fcf1
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-09
verificado:
  - "inventario filesystem frontend/src/app (55 page.tsx, 39 route.ts(x), 21
    layout.tsx) conferido contra ROUTES.md e frontend/src/constants/routes.ts"
  - "npm run check:routes (check-routes-parity.mjs) executado, exit 0"
  - "consumidor runtime de cada uma das 39 APIs Next (grep literal +
    fetch/client-fetch)"
  - "interior das 39 rotas (proxy Nexus, proxy operador, BFF, self-contained) e
    respectivo upstream"
  - "tabela de rotas Python :17042 (api/v1/server.py create_app) cruzada com
    proxies Next"
  - "manifesto data/engine_capabilities.json (30 capacidades) cruzado com
    superficie real (rotas, arquivos, fallbacks)"
  - "grafo de imports TS runtime (382 arquivos src) e contagem de importadores
    por modulo lib"
  - "knip executado em frontend/ (1 arquivo nao usado, 2 exports nao usados)"
  - "modelos Prisma (schema.prisma, 6 modelos) cruzados com leitores/escritores
    em src e scripts"
  - "probes HTTP locais 2026-12-09: :17042/health, :8192/health (Laya),
    :11434/api/tags (Ollama), :9333/api/voice/status, :9931/health (llama.cpp),
    :8788 (Chrysalis), :3000/api/v1/health (Next)"
  - "consumidores Python de engine/*, core/*, llm/* (runtime vs somente testes)"
nao_verificado:
  - "consumidores MCP externos ao repo (gateway :8933 / nucleo compartilhado em
    ~/.gemini) das rotas Python sem proxy Next - so medido dentro do Site"
  - "comportamento em producao (Cloud Run): probes foram no host local do autor"
  - "build Next completo e suite pytest/jest integrais nao executados (auditoria
    de leitura + scripts de inventario)"
  - "plugins/*.json (consumidor nao medido nesta passada)"
supersede: null
referencias_nao_resolviveis:
  - scripts/cli/commands/ops.py
  - scripts/cli/nexus.py
---

# AUDITORIA — Routing & Wiring (consumidores × fontes × escopo)

> Solicitada em 2026-12-09: descobrir (a) ativos otimizáveis/expansíveis para
> outros consumidores, (b) se ativos e fontes alimentam quem devem, no escopo
> correto, (c) ativos/fontes ociosos e consumidores carentes de motor/fonte.
> Método: medir antes de agir (raiz §4 / HERMES §4.2
> origem→alimentação→destinatário). Nenhum arquivo do produto foi alterado;
> achados seguem a escada corrigir > melhorar > fundir > arquivar (§8.6) —
> **zero uso ≠ zero valor**.

## Sumário executivo

O miolo está saudável e é mais denso do que a média: paridade de rotas verde,
36/39 APIs com consumidor real, cadeia de telemetria completa (Quiz/Quantum →
Prisma → Predictive → SniperAdvisor), engines de simulador com provenance
honesta e fallback rotulado. Os problemas concentram-se em três bolsões:

1. **Honestidade de dados (1 P0):** `InsolvencyMatrix` renderiza `mockData` como
   medição quando está carregando/vazio — sem rótulo.
2. **Escopo bipartido sem regra declarada:** o namespace `/api/sota/*` mistura
   proxies operador/sessão com computação pública sem auth; sitemap e Header
   anunciam a área do operador a anônimo/crawler.
3. **Motores prontos sem consumidor de produto:** capacidades Python inteiras
   (DeepStack, Rebel-PBS, Claudico, perspectiva, bayesian_range) e um WASM
   browser têm endpoint/runtime, mas nenhum painel os alimenta — vivem de
   testes. São a maior oportunidade de expansão sem escrever motor novo.

| Superfície                               |     Medido |                           Alimentada |                        Órfã/ociosa |                                    Faminta |
| :--------------------------------------- | ---------: | -----------------------------------: | ---------------------------------: | -----------------------------------------: |
| Páginas `page.tsx`                       |         55 | 55 ligadas (2 dinâmicas c/ ressalva) |                                  0 |           2 rotas `[slug]` fora do sitemap |
| APIs Next                                |         39 |                                   36 |                       3 (+1 verbo) |                                          — |
| Endpoints Python `:17042`                |        ~55 |                    ~30 via proxy/BFF | ~10 sem proxy/validador de produto |                                          — |
| Capacidades (`engine_capabilities.json`) |         30 |                  ~22 com rota/painel |  3 game-theory + 1 bayesian sem UI |                2 fallback queues quebrados |
| Workers TS                               |          5 |                                    5 |                                  0 |                                          0 |
| Runtime WASM browser                     | 3 famílias |   2 (Pluribus, MonteCarlo via alias) |              1 (Equilibrium, knip) | exports perspectiva/distortion sem wrapper |
| Modelos Prisma                           |          6 |              3 (2 rw + Content read) |         3 sem leitor; 1 write-only |        `VitoiPerspectiveMetric` sem leitor |
| Arquivos `frontend/src` runtime          |        382 |  355 c/ importador ou convenção Next |                ~6 reais (+ barrel) |                                          — |

## 1. Routing de páginas — paridade real, cobertura do portão fraca

- `check:routes` **exit 0**: 55 páginas + 39 APIs + 13 redirects + catálogo 29
  artigos (28 físicos) + Next `^16.5.0`. `ROUTES.md` ≡ filesystem ≡
  `frontend/src/constants/routes.ts` nos conjuntos.
- **Nenhuma página estática órfã de navegação.** Header/Footer/sitemap/índices
  ligam todas; `/dashboard*` corretamente fora do sitemap.
- **Ressalva dinâmica:** `/aulas/[slug]` e `/biblioteca/[slug]` leem Prisma
  (`frontend/src/lib/content-article.ts`, loader único O4), mas o sitemap só
  enumera as constantes físicas. Conteúdo publicado no BD fora do catálogo =
  alcançável só por URL e invisível ao crawler. O slug catalogado não-físico
  `falacia-das-pot-odds-e-perspectiva` é linkado pelo índice mas excluído do
  sitemap pelo filtro `physical` (`frontend/src/app/sitemap.ts:12`).
- **Constantes-mortas em `routes.ts`:** `ROUTES.O_AUTOR` (alias de `/quem-sou`,
  zero usos) e ~26/29 `ROUTES.LIBRARY.*` sem uso direto — a SSOT real é
  `frontend/src/lib/editorial-catalog.ts`; o restante é paridade formal sem
  wiring.
- **Portão subdimensionado:** `check-routes-parity.mjs` usa `includes()`
  (substring) — não verifica contagens declaradas, entradas-fantasma,
  `permanent`, Header/Footer/sitemap e nem registra `proxy.ts`. O mapa omite o
  gate real (auth+CSP) e as convenções extras (`sitemap.ts`, `manifest.ts`,
  `opengraph-image.tsx`, `not-found/error/global-error`).

## 2. Escopo de páginas/APIs — três regimes, um nome só

| Regime            | Páginas                         | APIs                                                                                                                                           | Guarda                                                   |
| :---------------- | :------------------------------ | :--------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------- |
| Público editorial | `(public)` 41                   | `og`, `health`                                                                                                                                 | nenhuma (intencional)                                    |
| Público lab       | `(lab)` `/simulador/*`, `/quiz` | `bayesian-range`, `counterfactual`, `icm-transitions`, `pmev-pdf`, `laya/*`, `voice/*`                                                         | nenhuma/rate-limit — **apesar do grupo se chamar "lab"** |
| Sessão            | —                               | proxies Nexus (`canonical`, `pluribus`, `s1/*`, `timesfm`, `logs`), `gemma`, `rag`, `search`, `predictive`, `telemetry`, `engine-capabilities` | `auth()`/token na rota                                   |
| Operador          | `/templo*`, `/dashboard*`       | `vitoi/*`, `key-pools`, `nexus-mesh`, `chrysalis`                                                                                              | `proxy.ts` (sessão+e-mail) + `requireOperatorSession`    |

Desvios medidos:

1. **API mais larga que a UI:** `/templo/laya` é operador na página, mas
   `/api/sota/laya/*` não tem auth (grep `auth|getToken|session` = 0) e repassa
   ao serviço local `:8192`. Idem computação pública em `bayesian-range`
   (matemática inline na rota, sem zod), `counterfactual`, `icm-transitions`,
   `pmev-pdf`, `voice/tts` — irmão do namespace `/sota` com sessão (`canonical`
   etc.). Não é vazamento de dado, é **regra de escopo não declarada**: ou o
   namespace é público-computacional ou é sessão; hoje é os dois por acidente
   histórico.
2. **Sitemap anuncia área do operador:** `/templo`+5 com priority 0,75
   (`sitemap.ts:28-33,99`) → crawler recebe redirect-login. `/dashboard*` está
   fora — inconsistência interna do mesmo arquivo.
3. **Header/Footer a anônimo:** menu "Inteligência" (`Header.tsx:142-167`) e
   links do Footer expõem `/templo*` e `/dashboard*` sempre visíveis, sem checar
   sessão/operador (o `useSession` do Header só gateia o poll do Gemma).
   Resultado: bounce para `/login?motivo=restrito`.
4. **`proxy.ts` matcher redundante:** os padrões específicos
   (`/dashboard/:path*` etc.) já estão cobertos pelo primeiro. Inócuo, mas
   sugere as duas épocas sem limpeza.
5. **Manifesto de engines exposto sem o gate que a rota impõe:** o import
   estático de `data/engine_capabilities.json`
   (`frontend/src/lib/engineCapabilities.ts`, 30 capacidades com
   `source_lineage`, `api_routes` e endpoints internos `127.0.0.1:9931/*`) vai
   para o JS do browser via
   `PluribusMultiwayPanel`/`CfrRegretPanel`/`engineExecutionGateway` —
   independente de sessão. Paralelamente, a rota autenticada
   `/api/v1/engine-capabilities` e o painel no `(user)/dashboard` aceitam
   **qualquer sessão**, não operador (ao contrário de `predictive`). Dois
   canais, dois escopos, o mesmo dado.
6. **Física global vazando entre público e lab:** `SotaGlobalSyncProvider` está
   corretamente só no `(lab)` via `SiteShell`, mas **5 layouts públicos** o
   duplicam localmente (embeds O2) compartilhando a chave `sota-physics-v1` do
   `localStorage` — artigo público e simulador de laboratório leem/escrevem a
   mesma física; e componentes do lab estão embedados em ≥12 páginas públicas
   (`DownwardDriftSimulator`, `GtoCfrSimulator`, `EquityCalculator`,
   `PostFlopPanel`…), alguns exigindo o provider e outros degradando sem ele.

## 3. APIs Next (39) — 36 alimentadas, 3 órfãs, 1 verbo órfão

Naturezas: 9 PROXY-Nexus (POST-only, sessão), 8 PROXY-OP (operador), restante
BFF (transforma upstream) ou SELF (computa local com lib TS).

| Rota                                                                                                                | Consumidor real                                                                                  | Veredito                                                                    |
| :------------------------------------------------------------------------------------------------------------------ | :----------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------- |
| `/api/og`                                                                                                           | **zero referências** em `frontend/`; substituída por `frontend/src/app/opengraph-image.tsx`      | 🚫 órfã — arquivar (FE-16 já fez o mesmo com Supabase no proxy)             |
| `/api/sota/laya` (bare)                                                                                             | grep exato = **0 hits**; consumidores usam `/laya/predict                                        | solve                                                                       | status` | 🚫 órfã — arquivar ou fundir na sub-rota |
| `/api/v1/health`                                                                                                    | só testes + probe externo (`scripts/ops/extension_audit.py` bate no Python `/health`, não neste) | ⚠️ test-only — manter só se o probe CI o consumir; senão arquivar           |
| `/api/sota/chrysalis` POST `validate-plan`                                                                          | painel só faz GET (poll 30s)                                                                     | ⚠️ verbo órfão — o engine Python está pronto; falta o painel publicar plano |
| `frontend/src/lib/laya.ts:386 speculativeSolve` + `engineExecutionGateway.ts:147` (via API-direta sem instanciador) | só `laya.test.ts`                                                                                | ⚠️ vias mortas dentro de arquivos vivos                                     |
| demais 34                                                                                                           | ≥1 consumidor runtime cada                                                                       | ✅                                                                          |

Fan-in quente (merece atenção, não correção): `canonical` (3 componentes, 7
call-sites), `predictive` (SWR no MasterSimulator + painel em 2 páginas),
`telemetry`/`logs` (singletons globais), polling 15–30s de `gemma` no Header de
toda página logada, `nexus-mesh` 15s, `chrysalis` 30s.

## 4. Backend Python `:17042` — metade proxied, duplicações de borda

`api/v1/server.py:create_app` registra ~55 endpoints (aiohttp). Cruzamento com
os proxies Next:

- **Proxied (produto):** canonical×10 (allowlist num proxy só — bom desenho),
  pluribus, pmev-heatmap, timesfm, s1×4, chrysalis×2, keys/observatory, files×6,
  tasks (`/add`,`/status`,`/task-result`), engine-capabilities,
  predictive-profile, db-summary (SSR do dashboard, fora de rota API).
- **Sem proxy Next, sem painel (consumidor só teste/MCP externo):**
  `game-theory/deepstack/resolve`, `game-theory/rebel/pbs/evaluate`,
  `game-theory/claudico/translate-action`,
  `v1/perspective{,/tree,/import-solver}`, `v1/translate`, `state`, `buckets`,
  `resources`, `system-status`, `lab/tournaments`, `metrics`. Declarado como
  limitation: consumidores via gateway MCP `:8933`/núcleo da raiz não foram
  medidos nesta passada.
- **Duplicações de borda (dois donos, um capaz):**
  - _Busca:_ Next `/api/v1/search` faz scraping Bing próprio; Python tem
    `/api/web-search` (`handle_web_search`). Um dos dois é órfão de produto.
  - _Perspectiva:_ Python `perspective*` (3 endpoints) vs TS
    `frontend/src/lib/perspectiva.ts` (17 importadores, dono real da UI). Python
    idle.
  - _Bayesian:_ rota Next `/api/sota/bayesian-range` traz a fórmula inline;
    `frontend/src/lib/bayesianRangeEngine.ts` e `engine/bayesian_range.py` são
    cópias paralelas da mesma matemática (admitido em
    `frontend/src/lib/aula12Evidence.ts:7`).
  - _RAG:_ Next `/api/v1/rag` tenta Nexus `/ask-oracle` → OpenRouter → Gemini
    direto; Python tem `/rag/query` + `/ingest` (só o CLI
    `scripts/cli/commands/ops.py:102` usa `/ingest`). Três caminhos de LLM, um
    dono por camada no máximo — declarar qual é o canônico.

## 5. Engines & simuladores — manifesto bom, 2 fallbacks quebrados

`data/engine_capabilities.json` (30 capacidades, atualizado 2026-12-06) é
importado por `frontend/src/lib/engineCapabilities.ts` e exposto em
`/api/v1/engine-capabilities` (2 painéis). Cruzamento manifesto × realidade:

| Grupo                                                                                                                                                                                                                                                                                  | Estado medido                                                                                                                                                                                                                                                                                    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ICM/Perspectiva (TS `useQuantumEngine` 732 linhas, 12 importadores; workers insolvency/icm/cfr/equity/nashDistortion — **5/5 alimentados**)                                                                                                                                            | ✅ núcleo do simulador                                                                                                                                                                                                                                                                           |
| Pluribus multiway (TS + WASM Rust + Python via gateway com envelope de provenance e fallback declarado)                                                                                                                                                                                | ✅ expandir: é o padrão a copiar                                                                                                                                                                                                                                                                 |
| Canonical/MFG/KKT/E-graph/portfolio (Python, via rota única `/api/sota/canonical`)                                                                                                                                                                                                     | ✅ painéis CanonicalLab/Frontier/Benchmark os consomem; fallback local TS rotulado (`local-fallback`) quando `:17042` cai                                                                                                                                                                        |
| **DeepStack, Rebel-PBS, Claudico**                                                                                                                                                                                                                                                     | 🚫 endpoint Python vivo, **zero proxy, zero painel** — motores ociosos de produto                                                                                                                                                                                                                |
| **Equilibrium WASM browser** (`frontend/src/lib/equilibriumWasmRuntime.browser.ts`)                                                                                                                                                                                                    | 🚫 knip: único arquivo não usado; `.node` só em teste de paridade. O painel usa o TS puro `matrixFreeEquilibrium`                                                                                                                                                                                |
| Monte Carlo WASM (`.browser/.node`)                                                                                                                                                                                                                                                    | ✅ browser alimentado via alias `#monte-carlo-wasm-runtime` (`frontend/package.json:7`) no fallback single-thread do `monteCarloParallelPool`; pool principal usa `equity.worker`                                                                                                                |
| Exports Rust sem wrapper TS (`calculate_perspectiva_*`, `solve_icm_distortion_*`, `solve_insolvency_matrix`)                                                                                                                                                                           | 🚫 exportados em `wasm-equity` com **zero consumidores** em `frontend/src` — TS (`perspectiva`, `nashSolver`, insolvency-processor) faz o mesmo trabalho                                                                                                                                         |
| Artefatos WASM órfãos                                                                                                                                                                                                                                                                  | 🚫 `engine/pmev_wasm/pkg/*.wasm` e `frontend/public/wasm/nexus_core_rust.*` sem nenhum import (gitignored, sem `src` Rust rastreado); `frontend/src/lib/engine/lib.rs` (17 KB) é cópia stray ignorada, não é fonte do build; `quantum_tensor_engine.pyd` só via dyn-import opcional com fallback |
| Colisão de nome `nashSolver`                                                                                                                                                                                                                                                           | ⚠️ `frontend/src/lib/nashSolver.ts` (`NashSolver.solve`, worker+profiler) × `frontend/src/components/simulator/solver/nashSolver.ts` (`solveIcmDistortion`, quantum/radar/dashboard) — capacidades distintas, mesmo nome                                                                         |
| `pbsContract.ts`                                                                                                                                                                                                                                                                       | ⚠️ runtime-zero, 1 teste                                                                                                                                                                                                                                                                         |
| PMev research (`engine/pmev_{composition,hypotheses,falsification,controlled_experiments,late_registration,postflop_matrix,harness_icm}.py`)                                                                                                                                           | ⚠️ test-only (exceto `composition` via `pmev_pipeline`). **Não é lixo**: é a base falsificável de evidência — registrar como research engine, não deletar                                                                                                                                        |
| `hand_evaluator`, `math_rio`, `r_statistical_bridge`, `sota_voice_client`, `sota_binary_matcher`, `sota_metadata_pool`, `antigravity_sdk_bridge`, `core/causal_graph.py`, `core/autopoiesis_engine.py`, `engine/dashboard_notifications.py`, `engine/solver_importers/hrc_evidence.py` | ⚠️ test-only ou singleton; nenhum painel/API de produto (contagem precisa de import: prod=0)                                                                                                                                                                                                     |
| `archive/auditoria-routing-2026-12-09/python/core/agent_clustering.py`                                                                                                                                                                                                                 | 🚫 **único módulo core/engine/llm/utils com zero refs em todo o repo** (runtime e testes)                                                                                                                                                                                                        |
| Fallbacks do manifesto                                                                                                                                                                                                                                                                 | ⚠️ 2 quebrados: `timesfm-forecast → analytic-linear-forecast` e `system2-local-ollama → gemini-3.5-flash-lite` não são `engine_id`s (o 1º vive como fallback TS no CfrRegretPanel; o 2º é modelo, não capacidade)                                                                                |
| `tools/hybrid_router` (FastAPI `:8000`, `/v1/router/analyze` + `/v1/chat/generate`)                                                                                                                                                                                                    | 🚫 **DOWN no probe** (HTTP 000); consumidores no repo = só testes. Router LLM paralelo ao Nexus `:17042` + `llm/orchestrator` — terceiro dono do mesmo roteamento. Fundir ou arquivar como serviço standalone declarado                                                                          |

Espelhos TS↔Python de equity/ICM (4 engines TS + Rust `wasm-equity`) são
**duplicação deliberada com corpus de paridade**
(`data/engine_parity_scenarios.json`, testado) — manter; o custo já é pago pelo
portão. O espelho sem portão é o Bayesian (acima).

## 6. Fontes de dados — uma cadeia exemplar, três órfãs

- ✅ **Telemetria ponta-a-ponta:** `QuizEngine` + `useQuantumEngine` + error
  boundaries → `telemetry-client` (singleton) → `POST /api/v1/telemetry` →
  Prisma `TelemetryEvent` → `/api/v1/predictive` (perfil só-operador, resto
  `null` declarado, FE-03) + `templo/analytics` → `DashboardSOTA`/
  `TelemetryCharts`. É o modelo de wiring honesto do projeto.
- 🚫 **Prisma: 3 modelos sem leitor runtime** — `IcmScenario`, `IcmQuiz`,
  `Lesson` (cenários/quiz reais vivem em constantes TS: `solver/types`,
  `frontend/src/app/(lab)/quiz/page.tsx` com perguntas hardcoded). Schema legado
  carregando peso morto; ou o simulador lê do BD, ou o modelo sai do schema.
- 🚫 **`VitoiPerspectiveMetric` write-only:** escrita em
  `frontend/src/app/api/v1/telemetry/route.ts:108` e seedada por
  `scripts/seed_telemetry.py`; **nenhum leitor**. Fonte sem consumidor — o
  PerspectivePanel/analytics poderia exibi-la.
- ⚠️ **Quiz hardcoded na página** (perguntas inline em
  `frontend/src/app/(lab)/quiz/page.tsx`): funciona e telemetra, mas não passa
  pelo catálogo editorial/Prisma como aulas o fazem — expansão natural é
  catalogar.
- ⚠️ **`data/hm2` (8,7 GiB; parquet 714 MiB):** README declara mineração de
  tendências, calibração κ (WASM `apply_kappa_mutation` recebe κ do slider da
  UI, nunca do dataset) e benchmarks. **Nenhum consumidor runtime** (`hm2` só
  aparece como exclusão no scanner de arquivos). Fonte histórica latente de alto
  valor, ociosa como alimentação.
- ✅ LanceDB/Chroma (`memory_rag.py` híbrido) têm consumidor real
  (`/ask-oracle`, `core/runtime.get_rag`); `data/lancedb` 759 MiB é estado vivo.
- ⚠️ **Dashboard SSR duplica o feed preditivo:**
  `frontend/src/app/(user)/dashboard/page.tsx` busca
  `/predictive-profile`+`/db-summary` direto no Python (correto no resultado,
  pois a página é operador-only), mas ignora a rota `/api/v1/predictive` e
  repete o mapa ASCII→UTF-8 já existente nela. Dois parsers da mesma fonte
  divergirão em silêncio.

## 7. Consumidores famintos (painel sem alimentação viva)

| Consumidor                                                               | Fonte esperada                                                                                | Estado medido 2026-12-09                                                                     | Classe                                                        |
| :----------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------- | :------------------------------------------------------------ |
| `InsolvencyMatrix.tsx:34-74`                                             | `streetMetrics` do `usePmLensCalculations`                                                    | vazio/loading → **`mockData` (85/30…15/75) desenhado como medição**, sem rótulo              | 🔴 desonesto — corrigir já                                    |
| `ChrysalisLiveEnginePanel` (dashboard)                                   | serviço `:8788` via `/api/sota/chrysalis`                                                     | **`:8788` DOWN no probe** (HTTP 000); resto da malha UP                                      | 🟠 faminto real agora                                         |
| Monte Carlo widget                                                       | workers WASM                                                                                  | falha total → `DEMO_FALLBACK` equity 0,5 **rotulado** "Molde demonstrativo"                  | 🟡 honesto; melhorar p/ erro explícito                        |
| Canonical/Frontier panels                                                | Python `:17042`                                                                               | UP no probe; quando cai, `local-fallback` TS rotulado com provenance                         | 🟡 honesto, resiliência boa                                   |
| Templo Laya                                                              | `:8192` (start manual via `Start-LayaService.ps1`)                                            | UP, `weights_ready`, mas **p95 = 23,7s** (16 requests)                                       | 🟠 faminto de warmup/latência                                 |
| Dashboard (zeros)                                                        | `:17042/db-summary`                                                                           | UP; offline → `available:false` + zeros (risco de ler 0 como medido)                         | 🟡 melhorar rótulo                                            |
| PKO (`PkoDevControl`, `NashPanel`)                                       | modelo PKO **inexistente**                                                                    | invisível em prod via `featureFlags` fail-closed                                             | ✅ faminto intencional e honesto — padrão a copiar            |
| `[slug]` dinâmicos                                                       | Prisma Content                                                                                | publicado fora do catálogo = fora do sitemap                                                 | 🟡 melhorar sitemap via BD                                    |
| `PredictiveProfilePanel` (embed público em `fator-psi-maluquice-humana`) | `/api/v1/predictive` (perfil global só-operador)                                              | `if (!profile) return null` — painel **em branco** p/ anônimo/não-operador na página pública | 🟠 faminto por desenho; declarar estado vazio em vez de sumir |
| Gemma relay (templo/gemma, Header poll)                                  | serviço `:17043` iniciado fora do runtime (`scripts/cli/commands/ops.py`, não `core/runtime`) | degrada silencioso se o processo não subiu; ciclo de vida sem dono no boot                   | 🟡 acoplar warmup ao startup como o Laya                      |

Probes vivos (host do autor, 2026-12-09 ~22:24 -03:00): `:17042` UP (19 agentes,
107 tarefas), `:8192` UP, Ollama `:11434` UP (20 modelos), voice `:9333` UP (9
chaves em serviço), llama.cpp `:9931` UP, Next `:3000/api/v1/health` UP (backend
17 ms), **`:8788` DOWN**, **hybrid_router `:8000` DOWN** (HTTP 000 em
`:8000/:8080/:8190`).

## 8. Ativos ociosos (inventário corrigido pelos falsos-positivos)

Falsos-positivos descartados por medição: convenções Next (`proxy`, `error`,
`manifest`, `sitemap`, `opengraph-image`, workers via `new Worker(new URL…)`) e
scripts-entrypoint (zero imports por desenho). Knip confirma: **1 arquivo**

- 2 exports não usados em todo o frontend — wiring TS é apertado.

Ociosos reais, por degrau da escada:

- **Arquivar (com ponteiro):** `/api/og`, `/api/sota/laya` bare,
  `frontend/src/lib/equilibriumWasmRuntime.browser.ts`,
  `archive/auditoria-routing-2026-12-09/python/core/agent_clustering.py`,
  `engine/avatars/{compare_endpoints,query_current,test_non_stream}.py`,
  `snippets/` (shell de 1 arquivo), `queue/` (2 arquivos untracked, **não**
  ignorado — risco de commit acidental; adicionar ao `.gitignore`), grupo
  `scripts/routines/vitoi_*` (superado por `scripts/cli/nexus.py`).
- **Fundir:** `toy_games_page.tsx` (446 linhas interativas, zero imports; a
  página viva `/biblioteca/toy-games` monta `PostFlopPanel` e ignora o lab) →
  montar o componente na página e aposentar a duplicata; Bayesian
  TS×Py×rota-inline → uma fonte; `docker-compose.yml` raiz × `infra/` → um
  autoritativo; benchmark JSONs → manifesto único.
- **Melhorar (manter, dar consumidor ou rótulo):** `.node` WASM runtimes
  (harness de paridade — rotular no knip), `pbsContract`, `pmev_*` research,
  `hand_evaluator/math_rio/r_bridge/sota_voice_client` (registrar dono ou
  arquivar com teste), barrel
  `archive/auditoria-routing-2026-12-09/frontend/lib-index.ts` (entry do knip
  com zero importadores runtime — mascara contagens; remover do entry ou
  deletar).
- **Corrigir configuração:** `tools.yaml` está vazio (`sources:{},tools:{}`) —
  esqueleto MCP Toolbox sem fonte; `scripts/SCRIPTS_CATALOG.json` stale
  (2026-08-24, parcial vs ~170 scripts) — regenerar ou arquivar como ponteiro;
  comentário invertido em `core/config.py:45` ("cadeias reais em
  routing_map.json" — quem vence é `system_config.model_routing`, §3 do
  CLAUDE.md e `test_desambiguacao.py`); `ROUTES.md` sem `proxy.ts`.
- **Não tocar (falso-órfão):** os 7 `data/*.json` com zero runtime são
  declarações lidas por testes de governança (`DECLARADO_E_NAO_LIDO`,
  `ESTADO_DE_ROTEAMENTO`, `model_catalog`, …) — deletar quebra o portão que
  detecta exatamente este tipo de poda. `build/`, `temp/` são gitignored.

## 9. Oportunidades de expansão — ordenadas (impacto ÷ raio)

1. **Montar `toy_games_page` em `/biblioteca/toy-games`** (componente pronto,
   página viva no lugar; raio: 1 página). Maior ROI do inventário.
2. **Expor DeepStack/Rebel/Claudico** via `/api/sota/canonical` (proxy já existe
   p/ 10 solvers; adicionar 3 paths + 1 painel no Frontier lab). Motores
   prontos, custo é só borda.
3. **Ligar `equilibriumWasmRuntime.browser`** no FrontierPmevLabPanel como
   runtime opt-in WASM (paridade TS↔WASM já testada no `.node`) — ou arquivar.
4. **Leitor para `VitoiPerspectiveMetric`** (analytics/perspective já telemetram
   escrita; falta a leitura) e **sitemap via Prisma** p/ slugs publicados fora
   do catálogo.
5. **Pipeline hm2→κ:** job offline que calibra `apply_kappa_mutation` dos
   parquets e publica o κ no manifesto de capacidades — transforma 8,7 GiB
   parados em fonte declarada. Raio maior; fazer depois dos itens 1–4.
6. **Chrysalis POST validate-plan:** painel já consome GET; publicar plano é o
   outro verbo do engine que já está no ar (quando `:8788` sobe).
7. **Unificar parsers do dashboard** na rota `/api/v1/predictive` (apagar a
   duplicata SSR) e **declarar a regra do namespace `/api/sota/*`**
   (público-computacional vs sessão) num lugar só (ROUTES.md + proxy).

## 10. Verificações

**Rodaram:** pré-voo de governança (HERMES §1–§7, CLAUDE raiz, CLAUDE do Site
§0/§2/§3/§8); inventário executável próprio (scripts em TEMP: `audit_wiring.py`,
`audit_api2.py`, `audit_pybackend.py`, `audit_engines.py`,
`audit_capabilities.py`, `audit_cap2.py` — json em `audit_wiring.json`);
`check:routes` exit 0; `knip` em frontend/; greps de consumidores/implantes;
probes HTTP locais (6 portas + saúde do Next). Leitura direta dos arquivos
críticos (`proxy.ts`, `nexus-proxy.ts`, `operator-gateway.ts`,
`api-contract.ts`, `server.py`, `frontend/src/app/api/v1/predictive/route.ts`,
`frontend/src/app/(user)/dashboard/page.tsx`, `InsolvencyMatrix.tsx`, manifesto
de capacidades, `schema.prisma`).

**Não rodaram:** build Next, suítes jest/pytest, Lighthouse/CWV (portão de 5
fases fora do escopo desta auditoria); consumidores MCP fora do repo (gateway
`:8933`, núcleo `~/.gemini`) — rotas Python "sem proxy" podem ter consumidor lá;
comportamento de produção Cloud Run; `plugins/*.json`.

**Hipóteses refutadas por medição:** "pages órfãs" (0 estáticas); "workers
ociosos" (5/5 instanciados); "diretórios legados mortos" (`control_plane`,
`conductor`, `code_mode`, `monitoring` são backbone vivo via
`main.py`/`task_executor`); "exports TS espalhados" (knip = 1 arquivo).

## 11. Correções aplicadas (2026-12-09, pós-aprovação do Tier 0)

Todas as recomendações aprovadas foram implementadas como evolução integrada com
prosa de uso/motivo/benefício/coerência no próprio artefato TDD (teste vermelho
→ verde por pacote), sem commit (regra §1.0 — árvore em staging para ordem do
Tier 0):

1. **Honestidade:** `InsolvencyMatrix` sem `mockData` (estados vazia/ calculando
   declarados); `PredictiveProfilePanel` declara sem-sessão/sem-modelo em vez de
   sumir; Monte Carlo DEMO já era rotulado.
2. **Escopo:** sitemap sem `/templo*`; Header/Footer só anunciam o operador com
   sessão; `/api/sota/laya/*` no proxy de operador; `engine-capabilities`
   operador-only na rota; tiers declarados no `ROUTES.md` (público /
   público-computacional / sessão / operador) + gate `proxy.ts` documentado;
   bayesian com fórmula única na lib + zod (400 em vez de NaN).
3. **Arquivados com ponteiro** (`archive/auditoria-routing-2026-12-09/`):
   `/api/og`, `/api/sota/laya` bare, barrel
   `archive/auditoria-routing-2026-12-09/frontend/lib-index.ts`,
   `archive/auditoria-routing-2026-12-09/python/core/agent_clustering.py`, 3
   scripts de avatars, 4 rotinas `vitoi_*`, `snippets/`; artefatos WASM sem
   fonte movidos p/ TEMP do operador; `queue/` no `.gitignore`; excisões mortas
   provadas por knip/grep (bloco axioma de `dynamicFoldEquityEngine`, wrapper
   homônimo em `icmEngine`, `GeneralTelemetrySchema`/alias em `schemas.ts`, 3
   re-exports e o tipo `EditorialArticle`) — motivo no README do arquivo.
4. **Integrações:** Toy Games interativo montado no artigo (section/h2 +
   disclaimer de modelo didático-linear); Matrix-Free com runtime WASM opt-in
   sob demanda; DeepStack/Rebel-PBS/Claudico na allowlist canonical
   - seções no Frontier (fallback local PBS/harmônico rotulado);
     `speculativeSolve` corrigido (chaves do contrato real + unwrap do envelope)
     e integrado ao Templo Laya (prévia especulativa → liquidação), heurística
     Laya unificada na lib; formulário `validate-plan` no painel Chrysalis (+
     testes dos dois painéis antes sem cobertura).
5. **Fontes ligadas:** `Lesson` alimenta `/aulas/[slug]` como fallback
   declarado; quiz funde Prisma `IcmQuiz` + fixture (banco primeiro, offline
   degrada); `IcmScenario` publicado entra no Atlas do simulador (mapper
   falha-fechado por linha); `VitoiPerspectiveMetric` ganha leitor no analytics
   (era write-only); `PmevBenchmarkStudy` sincronizado ao schema Prisma (drift
   DB≠schema, `prisma validate`/`generate` ok) e lido na página do benchmark;
   parser preditivo único em `frontend/src/lib/server/predictive-profile.ts`
   (rota + dashboard).
6. **hm2→κ:** `scripts/validation/calibrar_kappa_hm2.py` mede 60.000 mãos de
   torneio (VPIP 24,43%, agressão 0,4932) e deriva κ=0,8068 com baseline
   declarada como premissa no JSON (`data/kappa_calibration.json`);
   `frontend/src/lib/kappaCalibration.ts` alimenta os toggles "Calibrar κ via
   hm2" em PmLens/Perspective com resumo de proveniência.
7. **Acessórios de governança:** `tools.yaml` populado e validado ao vivo no
   binário Toolbox (1 source, 3 tools SELECT, initialize MCP ok);
   `SCRIPTS_CATALOG.json` regenerado por gerador persistente
   (`scripts/ops/atualizar_catalogo_scripts.py`, cobertura 18/160 com nota
   honesta); selos de status nos 17 motores test-only/pesquisa (uso-zero ≠
   valor-zero com motivo nomeado por módulo); comentário invertido de
   `core/config.py` corrigido; `docker-compose.yml` raiz declara a fronteira com
   a stack `infra/`; `hybrid_router` reconfirmado descontinuado com probe (DOWN
   :8000) no README; `check-routes-parity.mjs` fortalecido (token exato, reverso
   anti-fantasma, contagens, permanentes) e provado por mutação controlada com
   restore byte-exato; ícone `fa-chart-area` incorporado ao subset FontAwesome
   pelo gerador oficial.

**Validação da rodada (2026-12-09, pós-restart medido):** Jest frontend
**899/899** (144 suites, incl. ~15 suites novas); pytest escopado **169 passed**
(catálogo CLI, desambiguação, engines selados, PMev); `tsc --build` limpo;
ESLint frontend limpo; `ruff check` limpo nos 20 arquivos Python tocados; `knip`
**exit 0 sem achados**; `check:routes` verde (55+37+13); `prisma validate` ok;
probes: `:17042` UP, `:8192` UP, Next `:3000/api/v1/health` UP (backend
reachable), **`:8788` Chrysalis segue DOWN** (serviço fora do ciclo de vida do
runtime — painel degrada para o validador local da rota). Não rodou: build Next
de produção e o portão CWV de 5 fases (`scripts/ops/cwv_gate.ps1`) — ficam para
o commit autorizado, pois incidem sobre a árvore inteira, não sobre este escopo.

## 12. Chrysalis :8788 ligado ao runtime (2026-12-09, aprovação expressa)

O serviço externo AGPL (Bun/Hono, npm global) deixou de depender de start
manual, sem tocar uma linha do código dele (fronteira HTTP-only preservada):

- `engine/chrysalis_lifecycle.py`: `ensure_chrysalis_service()` idempotente —
  porta servindo ⇒ nada spawna; loopback-only (base remota/HTTPS nunca dispara
  spawn); cooldown anti-spam de 60s; spawn idêntico ao PS1 (`pwsh` oculto,
  `--lan false`), pronto em até 10s; toda falha vira dict OFFLINE com motivo
  nomeado, nunca exceção. Desligável com `CHRYSALIS_AUTOSTART=false`
  (ambiente/HKCU).
- Ligação dupla: kickoff fire-and-forget no startup do Nexus
  (`start_api_server`) + lazy no `get_health()` do bridge (retry único).
- **Saúde em duas camadas** (medido ao vivo no binário 1.0.6): `GET /v1/health`
  é público e sustenta ONLINE degradado declarado; `GET /v1/apps` exige conta
  (401) — o bridge sondava só ele e declarava OFFLINE um serviço vivo. Com
  `CHRYSALIS_API_TOKEN` (env/registro, nunca o arquivo de credencial do
  serviço), o header `Authorization: Bearer` destrava a contagem real de apps.

Validação: `tests/test_chrysalis_lifecycle.py` (novo) + bridge — **21 passed**,
ruff limpo; E2E real em processo fresco: ensure spawnou o binário
(`started: true`), segunda chamada idempotente (`already-serving`), health
ONLINE degradado com motivo explícito, `validate-plan` (modo plan) com
revision/undo_id reais; `create_app` smoke com rotas registradas. Serviço **no
ar** ao fim da rodada — a instância Nexus em execução só assume o kickoff no
próximo restart natural (processo do autor não foi tocado).
