---
id: registro-2026-12-07-restart-rebuild-auditoria-logs
tipo: registro
escopo:
  Site -- restart completo dos dois servidores por ordem do Tier 0 (build
  primeiro via -CleanBuild), monitoramento de logs/console, correcoes de raiz no
  worker ICM e no sink de log do frontend, reaquecimento e revalidacao integral
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T23:58:21-03:00"
atualizado_em: "2026-12-07T23:58:21-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/components/simulator/workers/icm.worker.ts
  - scripts/ops/ensure-dev-frontend.mjs
  - reports/agent-calibration/daily/2026-12-07.json
  - reports/agent-calibration/daily/2026-12-07.md
verificado:
  - rebuild limpo verde (tsc dos workers + next build sem warnings) apos fix do
    seed
  - backend :17042 e frontend :3000 religados como instancia unica canonica;
    sonda saudavel
  - header Permissions-Policy sem interest-cohort servido ao vivo (fecha o
    nao_verificado do registro anterior)
  - console limpo (zero error/warning, hidratacao ok, badge de devtools vazio)
    em /, /simulador, /biblioteca e /aulas; backend sem linhas de erro desde o
    restart (17+ requisicoes completadas)
  - reaquecimento completo -- todas as rotas-chave 200 (templo 307 esperado),
    52-104ms na segunda volta; backend /ping 11ms
  - sink de log do frontend funcional apos o fix (dev-frontend.log capturando
    Ready e linhas GET)
  - visual desktop 5/5 e mobile 6/6 na instancia religada; jest montecarlo
    22/22; typecheck verde
nao_verificado:
  - padrao historico [CHRYSALIS] HTTP 401 em GET /v1/apps (718x no log
    acumulado) -- credencial ausente neste ambiente, fora do escopo desta
    rodada; zero ocorrencias desde o restart
  - worker-api (stack completa API+worker) nao religado -- dividia a :17042 com
    o main.py canonico; se o worker residente for desejado em dev local, e
    decisao do Tier 0 via core/runtime.py
  - suite jest completa (alvos tocados rodaram; o pre-commit cobre o restante)
revisoes_de_ancora:
  - registro: handoff-2026-09-15-monte-carlo-icm-worker-pool-e-transicoes
    caminhos:
      - frontend/src/components/simulator/workers/icm.worker.ts
    parecer:
      "Restart com rebuild e auditoria de logs (ordem do Tier 0, 2026-12-07):
      fix de seed no worker ICM sob exactOptionalPropertyTypes e spawn direto do
      Next no ensure-dev-frontend (sink de log funcional); rebuild, visual e
      jest verdes."
  - registro: registro-2026-09-09-mtt-contexto-completo-hh-hrc
    caminhos:
      - frontend/src/components/simulator/workers/icm.worker.ts
    parecer:
      "Restart com rebuild e auditoria de logs (ordem do Tier 0, 2026-12-07):
      fix de seed no worker ICM sob exactOptionalPropertyTypes e spawn direto do
      Next no ensure-dev-frontend (sink de log funcional); rebuild, visual e
      jest verdes."
  - registro: registro-2026-09-18-harmonizacao-icm-worker-webpage
    caminhos:
      - frontend/src/components/simulator/workers/icm.worker.ts
    parecer:
      "Restart com rebuild e auditoria de logs (ordem do Tier 0, 2026-12-07):
      fix de seed no worker ICM sob exactOptionalPropertyTypes e spawn direto do
      Next no ensure-dev-frontend (sink de log funcional); rebuild, visual e
      jest verdes."
  - registro: registro-2026-09-18-refinamento-sota-montecarlo-icm
    caminhos:
      - frontend/src/components/simulator/workers/icm.worker.ts
    parecer:
      "Restart com rebuild e auditoria de logs (ordem do Tier 0, 2026-12-07):
      fix de seed no worker ICM sob exactOptionalPropertyTypes e spawn direto do
      Next no ensure-dev-frontend (sink de log funcional); rebuild, visual e
      jest verdes."
  - registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
    caminhos:
      - frontend/src/components/simulator/workers/icm.worker.ts
    parecer:
      "Restart com rebuild e auditoria de logs (ordem do Tier 0, 2026-12-07):
      fix de seed no worker ICM sob exactOptionalPropertyTypes e spawn direto do
      Next no ensure-dev-frontend (sink de log funcional); rebuild, visual e
      jest verdes."
  - registro: registro-2026-11-03-lifecycle-warmup-ensure-dev-frontend
    caminhos:
      - scripts/ops/ensure-dev-frontend.mjs
    parecer:
      "Restart com rebuild e auditoria de logs (ordem do Tier 0, 2026-12-07):
      fix de seed no worker ICM sob exactOptionalPropertyTypes e spawn direto do
      Next no ensure-dev-frontend (sink de log funcional); rebuild, visual e
      jest verdes."
  - registro: registro-2026-11-08-refinamento-sonarlint-e-code-review-triage
    caminhos:
      - scripts/ops/ensure-dev-frontend.mjs
    parecer:
      "Restart com rebuild e auditoria de logs (ordem do Tier 0, 2026-12-07):
      fix de seed no worker ICM sob exactOptionalPropertyTypes e spawn direto do
      Next no ensure-dev-frontend (sink de log funcional); rebuild, visual e
      jest verdes."
  - registro: registro-2026-11-08-saneamento-code-review-triage
    caminhos:
      - scripts/ops/ensure-dev-frontend.mjs
    parecer:
      "Restart com rebuild e auditoria de logs (ordem do Tier 0, 2026-12-07):
      fix de seed no worker ICM sob exactOptionalPropertyTypes e spawn direto do
      Next no ensure-dev-frontend (sink de log funcional); rebuild, visual e
      jest verdes."
---

# REGISTRO 2026-12-07 — Restart com rebuild, auditoria de logs e correcoes de raiz

Ordem do Tier 0: reiniciar backend e frontend (build primeiro), religar
monitorando logs, higienizar/hidratar, polir residuo, reaquecer, medir e
validar. Executado via `Ensure-SiteHealthy.ps1 -CleanBuild` (skill
`sota-server-lifecycle-warmup`), com medicao de listeners antes de cada
encerramento.

## Padrao estranho nº 1 — duas stacks API na mesma porta

A sonda inicial encontrou `/ping` saudavel, mas havia **dois** servidores
aiohttp dividindo a `:17042` por `reuse_address`: o `main.py` canonico do dev
(API-only) e um `task_executor.py worker-api` (stack completa
API+worker+watchdog via `core/runtime.py`). Cada um com seu QueueManager;
requisicoes distribuidas ao acaso entre eles. Encerradas as duas cadeias e
religado apenas o `main.py` canonico (instancia unica medida apos o restart). O
worker-api nao foi religado de proposito -- duplica a API; ver `nao_verificado`.

## Padrao estranho nº 2 — build de workers quebrado (corrigido)

O `-CleanBuild` falhou na primeira passada: `icm.worker.ts` passava
`seed: undefined` explicito para `MonteCarloConfig` sob
`exactOptionalPropertyTypes` do `tsconfig.worker.json` (o typecheck de auditoria
nao acusa porque nao tem a flag). Correcao na raiz com semantica identica
(semente omitida ja sorteava uma): spread condicional no call site. Jest do
Monte Carlo 22/22 verde.

## Padrao estranho nº 3 — sink de log do frontend morto (corrigido)

`site-dev-logs/dev-frontend.log` nao recebia uma linha do Next desde novembro
(so prompts de Ctrl-C do cmd). Reproduzido em miniatura: qualquer camada
`cmd.exe` no caminho detached do Windows (fd via stdio, redirecao como argumento
ou launcher .cmd) perde os handles de saida. Correcao: `ensure-dev-frontend.mjs`
passa a spawnar o binario do Next direto via node -- mesmo padrao de fds que o
backend python ja usa com sucesso. Apos o fix, o log capturou Ready + linhas GET
imediatamente. Efeito colateral assumido e documentado no codigo: o hook
`predev` do npm (ensure-dev-backend) nao roda neste caminho; os chamadores do
lifecycle sobem o backend antes do frontend.

## Monitoramento pos-restart

- Backend: restart limpo as 23:52:26 no log; zero linhas ERROR/WARN/ Traceback
  desde entao. Historico acumulado (133 mil linhas, 261 starts): dominio de
  `[CHRYSALIS] Erro HTTP 401 em GET /v1/apps` (718x -- credencial ausente neste
  ambiente, nao desta rodada) e recusas AUTH `token_ausente` em `/rag/query` e
  `/ingest` (comportamento correto de auth diante de probes sem token).
- Frontend: console das rotas /, /simulador, /biblioteca e /aulas sem nenhum
  error/warning; hidratacao limpa; badge de devtools vazio -- o header
  `Permissions-Policy` corrigido na rodada anterior esta servido ao vivo (sem
  `interest-cohort`), fechando item nao_verificado anterior.
- Reaquecimento: 11 rotas em duas voltas, tudo 200 (templo 307), segunda volta
  entre 52-104ms; `/ping` do backend em 11ms. Visual desktop 5/5 e mobile 6/6 na
  instancia religada.
