---
id: registro-2026-12-21-sprint1-sprint2-security-pmev-bff
tipo: registro
escopo: Sprints 1 e 2 da avaliacao pos-merge (2026-12-21) -- build/contratos, SSRF Cloud Run, fleuma_bridge, 5 bugs PMev (Python+WASM), custo_estimado cliff, token['jwt'] e auth/rate-limit BFF
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-21T14:29:00-03:00'
atualizado_em: '2026-12-21T14:29:00-03:00'
classes:
- interno
- medido
- seguranca
- pmev
caminhos:
- Dockerfile
- ROUTES.md
- docker-compose.yml
- engine/fleuma_bridge.py
- engine/game_theory_solvers.py
- engine/pmev_falsification.py
- engine/pmev_mfg_1d.py
- engine/vitoi_perspective_engine.py
- frontend/prisma/seed.ts
- frontend/public/wasm/vitoi_equity_engine_bg.wasm
- frontend/src/app/api/sota/laya/predict/route.ts
- frontend/src/app/api/sota/laya/solve/route.test.ts
- frontend/src/app/api/sota/laya/solve/route.ts
- frontend/src/app/api/sota/laya/status/route.test.ts
- frontend/src/app/api/sota/laya/status/route.ts
- frontend/src/app/api/v1/rag/route.ts
- frontend/src/app/api/v1/telemetry/route.ts
- frontend/src/app/api/v1/voice/tts/route.test.ts
- frontend/src/app/api/v1/voice/tts/route.ts
- frontend/src/auth.ts
- frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm
- httpmesh/bridge.py
- httpmesh/clients.py
- llm/model_registry.py
- package.json
- tests/test_dockerfile_closure_runtime.py
- tests/test_sprint1_security_and_pmev.py
- tests/test_sprint2_pmev_and_registry.py
- tests/test_vitoi_perspective_engine.py
- wasm-equity/lib.rs
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 5d6293a34893ce46c7b21abbd127ab991a94edb4
  session_id: 040f6c9f-ba13-4fe1-99e4-df792598372f
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-21'
verificado:
- 'cargo test em wasm-equity (13 passed, 0 failed) e npm run wasm:build (wasm-opt OK).'
- 'npm run typecheck (0 erros) e Jest nas 4 rotas afetadas (4 suites, 13 passed, 0 erros/warnings).'
- 'pytest nas 8 suites afetadas (95 passed, 0 erros/warnings) e ruff check (All checks passed!).'
- 'node frontend/scripts/check-routes-parity.mjs (Paridade OK: 55 paginas + 37 APIs + 13 redirects + Next ^16.5.3).'
nao_verificado:
- 'docker build real do Dockerfile e docker-compose.yml nao executado nesta estacao; existencia dos paths de COPY validada via test_todo_copy_do_dockerfile_existe_no_disco.'
- 'security/mcp-server (submodulo externo) e Sprint 3 (anti-entropia reports/, MEMORY.md, HAC) ainda pendentes.'
revisoes_de_ancora:
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - Dockerfile
  parecer: 'Removidos COPY agents e task_executor.py inexistentes em HEAD e adicionado ARG PORT=8080.'
- registro: registro-2026-12-07-frontend-goldfish-o1-o6
  caminhos:
  - ROUTES.md
  parecer: 'ROUTES.md alinhado para Next.js ^16.5.3 pos-Dependabot; paridade de rotas confirmada.'
- registro: registro-2026-11-17-fase-3-backend-estrutural-sota
  caminhos:
  - docker-compose.yml
  parecer: 'frontend.build corrigido para context: . e dockerfile: frontend/Dockerfile (alinhado a cloudbuild.yaml).'
- registros:
  - handoff-2026-12-17-fleuma-casa-nod-e-pulso
  - registro-2026-12-17-fleuma-casa-nod-e-pulso
  caminhos:
  - engine/fleuma_bridge.py
  parecer: 'Hardening de allowlist: flag -o removida e executaveis com path restritos a .venv do repo ou sys.executable.'
- registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
  caminhos:
  - engine/game_theory_solvers.py
  parecer: 'node_ev do Pluribus corrigido de media uniforme para EV ponderado pela estrategia atual.'
- registro: registro-2026-12-15-s01-reconciliacao
  caminhos:
  - engine/game_theory_solvers.py
  - engine/vitoi_perspective_engine.py
  parecer: 'Corrigidos node_ev no Pluribus e formula MDF_PMev em vitoi_perspective_engine.py (nesting ChipEV).'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - engine/game_theory_solvers.py
  - engine/vitoi_perspective_engine.py
  - llm/model_registry.py
  - tests/test_vitoi_perspective_engine.py
  parecer: 'Alinhados Pluribus node_ev, MDF_PMev canonico e default as_of=date.today() em custo_estimado().'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - engine/game_theory_solvers.py
  - frontend/public/wasm/vitoi_equity_engine_bg.wasm
  - frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm
  - wasm-equity/lib.rs
  parecer: 'Corrigidos node_ev, is_combo_valid (>=338 B fail-closed), fallback de colisao e dupla penalidade de kappa; WASM recompilado.'
- registro: auditoria-2026-09-24-laya-multilingual-s1
  caminhos:
  - engine/game_theory_solvers.py
  - frontend/src/app/api/sota/laya/predict/route.ts
  parecer: 'Pluribus node_ev corrigido e /api/sota/laya/predict protegido por requireOperatorSession + limite de corpo 64 KB.'
- registros:
  - auditoria-2026-09-13-rearquitetura-computacional-pmev
  - handoff-2026-09-13-rearquitetura-computacional-pmev
  - registro-2026-09-13-rearquitetura-computacional-pmev
  - registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  caminhos:
  - engine/pmev_falsification.py
  parecer: 'H9 atualizado para medir redistribuicao ICM real abs(entrant_equity - net_entry), separado do rake deterministico.'
- registros:
  - analise-2026-12-15-processo-pmev-fase7-orca
  - design-2026-12-06-roadmap-reestruturacao-e-paradigmas-pmev
  caminhos:
  - engine/pmev_mfg_1d.py
  parecer: 'prior_kappa (drift_eff) propagado para _solve_fpk_forward, restaurando acoplamento HJB-FPK.'
- registros:
  - handoff-2026-09-23-auditoria-frontend-backend-e-laya
  - handoff-2026-11-08-otimizacao-backend-e-integridade-sota
  - registro-2026-09-12-saneamento-linter-e-reconciliacao-de-ancoras
  - registro-2026-09-23-evolucao-pendencias-laya-e-tarefas
  - registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
  - registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  - registro-2026-11-08-otimizacao-backend-sonarlint-pyright-e-headings
  caminhos:
  - engine/vitoi_perspective_engine.py
  parecer: 'MDF_PMev alinhado a formula canonica Vitoi consistente com pmev_falsification.py.'
- registros:
  - registro-2026-09-08-bindings-wasm-defasados
  - registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
  caminhos:
  - frontend/public/wasm/vitoi_equity_engine_bg.wasm
  - frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm
  parecer: 'Artefatos WASM regenerados deterministicamente via npm run wasm:build apos correcoes em wasm-equity/lib.rs.'
- registros:
  - handoff-2026-09-24-laya-multilingual-s1-integracao
  - registro-2026-09-24-laya-multilingual-s1-integracao
  caminhos:
  - frontend/src/app/api/sota/laya/predict/route.ts
  parecer: 'Adicionada guarda in-handler requireOperatorSession, limite de corpo 64 KB e sanitizacao de erro 500.'
- registros:
  - handoff-2026-09-24-laya-pesos-carregados-e-microservico
  - registro-2026-09-24-laya-pesos-carregados-e-microservico
  caminhos:
  - frontend/src/app/api/sota/laya/predict/route.ts
  - frontend/src/app/api/sota/laya/solve/route.test.ts
  - frontend/src/app/api/sota/laya/solve/route.ts
  - frontend/src/app/api/sota/laya/status/route.test.ts
  - frontend/src/app/api/sota/laya/status/route.ts
  parecer: 'Rotas Laya blindadas com requireOperatorSession, limite de corpo e sanitizacao de erros/porta interna; testes Jest alinhados.'
- registro: registro-2026-10-01-laya-calibracao-timeout-resiliente-e-ui-proveniencia
  caminhos:
  - frontend/src/app/api/sota/laya/predict/route.ts
  - frontend/src/app/api/sota/laya/solve/route.ts
  parecer: 'Timeouts e fallbacks de proveniencia preservados; adicionada autenticacao de operador e limite de payload.'
- registro: registro-2026-09-25-laya-warmup-persistencia-e-timeout-s1
  caminhos:
  - frontend/src/app/api/sota/laya/predict/route.ts
  - frontend/src/app/api/sota/laya/solve/route.ts
  - frontend/src/app/api/sota/laya/status/route.ts
  parecer: 'Comportamento de warmup/timeout preservado; hardening de autenticacao e sanitizacao aplicado.'
- registro: registro-2026-11-01-elevacao-estetica-sota-otimizacao-endpoints-e-reconciliacao
  caminhos:
  - frontend/src/app/api/sota/laya/predict/route.ts
  - frontend/src/app/api/sota/laya/solve/route.ts
  - frontend/src/app/api/sota/laya/status/route.ts
  - frontend/src/app/api/v1/rag/route.ts
  parecer: 'Rotas Laya e RAG endurecidas com autenticacao, limite de payload e rate-limit por usuario.'
- registros:
  - handoff-2026-09-24-laya-gpu-homologacao-e-solver-bridge
  - registro-2026-09-24-laya-gpu-homologacao-e-solver-bridge
  caminhos:
  - frontend/src/app/api/sota/laya/solve/route.test.ts
  - frontend/src/app/api/sota/laya/solve/route.ts
  parecer: 'Contrato do solver bridge preservado; guarda de operador e limite de corpo adicionados.'
- registros:
  - handoff-2026-09-22-integracao-system1-llm-dashboard
  - handoff-2026-09-30-expurgo-de-modelos-obsoletos-harmonizacao-qwen-e-calibracao
  - registro-2026-09-30-expurgo-de-modelos-obsoletos-e-reconciliacao-de-ancoras
  caminhos:
  - frontend/src/app/api/v1/rag/route.ts
  parecer: 'Composicao RAG + System-1 preservada; adicionados limite de corpo (32 KB), scenarioContext (8k chars) e rate-limit 20/min por usuario.'
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - frontend/src/app/api/v1/rag/route.ts
  - llm/model_registry.py
  parecer: 'RAG endurecido e custo_estimado() atualizado para aplicar price cliff com date.today() quando as_of=None.'
- registros:
  - registro-2026-09-02-tensor-portavel-e-varredura-fora-de-python
  - registro-2026-09-04-refinamento-sota-radar-telemetria-scanner-e-mcps
  - registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  caminhos:
  - frontend/src/app/api/v1/telemetry/route.ts
  parecer: 'Adicionados limite de corpo (128 KB), limite de batch (100 itens) e append assincrono nao-bloqueante.'
- registro: registro-2026-09-19-operador-local-dev-autenticacao
  caminhos:
  - frontend/src/auth.ts
  parecer: 'Callback jwt agora assina token[jwt] HS256 com AUTH_SECRET para fechar cadeia X-User-Token -> middleware.py.'
- registros:
  - registro-2026-12-16-backend-honesto-e-assinatura-do-manifesto
  - registro-2026-12-16-barramento-autopoietico-e-revisao-de-ancoras
  - registro-2026-12-16-comentario-de-backend-coerente
  - registro-2026-12-16-padrao-ouro-quatro-limites
  caminhos:
  - httpmesh/bridge.py
  parecer: 'Validacao SSRF (_validate_outbound_url) adicionada em ascend/descend bloqueando metadata GCP, link-local, privados e esquemas nao-HTTP.'
- registro: registro-2026-12-17-sonarlint-pyrefly-npm-e-calibracao
  caminhos:
  - httpmesh/bridge.py
  - httpmesh/clients.py
  parecer: 'SSRF fechado em bridge.py e follow_redirects=False aplicado em clients.py.'
- registros:
  - registro-2026-12-16-arbitragem-do-limiar-de-transbordo
  - registro-2026-12-17-retomada-fleuma-e-arbitragem-orca
  caminhos:
  - httpmesh/clients.py
  parecer: 'follow_redirects=False em httpx.AsyncClient para impedir bypass de allowlist SSRF por redirect.'
- registros:
  - auditoria-2026-09-03-trabalho-do-gemini-3-8-flash
  - auditoria-2026-09-07-preludio-jules-astra-e-correcao-da-delegacao
  - auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  - auditoria-2026-12-13-trilogia-tier1-e-realocacao-devin-1b
  - handoff-2026-10-20-harmonizacao-tier1-gemini-38
  - handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  - handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
  - registro-2026-09-07-delegacao-gemini-flash-lite-cinco-itens
  - registro-2026-09-07-integracao-gpt6-astra-e-retirada-do-fable
  - registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
  - registro-2026-09-08-ruff-format-e-o-ci-vermelho
  - registro-2026-09-19-refatoracao-sonar-python-e-icm
  - registro-2026-11-12-governanca-identidades-e-assinaturas
  - registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
  - registro-2026-11-15-laya-0432-failover-arquitetura-s1
  - registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  - registro-2026-12-20-helium-record-gate-deps-cwv-verde
  - registro-2026-12-20-helium-verificado-impacto-v2-e-matriz-fastops
  caminhos:
  - llm/model_registry.py
  parecer: 'custo_estimado() usa date.today() quando as_of=None para aplicar price cliffs vigentes automaticamente.'
- registro: registro-2026-10-26-saneamento-tipagem-linters-e-reconciliacao-de-ancoras
  caminhos:
  - tests/test_dockerfile_closure_runtime.py
  parecer: 'Adicionado guard test_todo_copy_do_dockerfile_existe_no_disco para prevenir COPY quebrado.'
---

# Registro — Sprints 1 e 2 (Build, Segurança, PMev & BFF)

- **Sprint 1:** correção de `Dockerfile`/`docker-compose.yml`/`ROUTES.md`/`package.json`/`seed.ts`, proteção SSRF em `httpmesh/bridge.py` + `clients.py`, hardening de `fleuma_bridge.py` e 3 correções PMev Python (`MDF_PMev`, `H9`, `prior_kappa` no FPK).
- **Sprint 2:** `node_ev` ponderado em Pluribus (Python + WASM), kernel `wasm-equity/lib.rs` (`is_combo_valid >= 338 B`, remoção de dupla penalidade `kappa`, fallback de colisão), `custo_estimado()` com `date.today()` default, assinatura HS256 `token['jwt']` em `auth.ts` e endurecimento de auth/limites/rate-limit em `laya/*`, `voice/tts`, `telemetry` e `rag`.
- **Reconciliação:** âncoras históricas revisadas em lote via `record_gate.py --plano-reconciliacao`.
