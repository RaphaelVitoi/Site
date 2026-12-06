---
id: registro-2026-12-06-e2e-pmev-frontier-ci-verde
tipo: registro
escopo: Site -- Integracao E2E dos 5 motores PMev v2/v3 + WASM nas rotas API/UI, carimbo engine_capabilities.json
  (2026-12-06) e correcao CI GitHub Actions
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-12-06T17:09:00-03:00'
atualizado_em: '2026-12-06T17:30:00-03:00'
commit: HEAD
classes:
- interno
- registro
- medido
- arquitetura
- governanca
- ci
caminhos:
- api/v1/handlers.py
- api/v1/handlers_pmev_frontier.py
- api/v1/middleware.py
- api/v1/server.py
- core/game_theory_schemas.py
- data/engine_capabilities.json
- engine/pmev_egraph.py
- frontend/src/app/api/sota/canonical/route.test.ts
- frontend/src/app/api/sota/canonical/route.ts
- frontend/src/components/benchmark/BenchmarkPmevContent.tsx
- frontend/src/components/simulator/CanonicalLabContent.tsx
- frontend/src/components/simulator/FrontierPmevLabPanel.tsx
- frontend/src/lib/pmev-benchmark-hub.ts
- frontend/src/tests/library/pmevBenchmarkHub.test.ts
- reports/REGISTRO-2026-12-06-e2e-pmev-frontier-ci-verde.md
- tests/test_api_pmev_frontier_e2e.py
- tests/test_engine_capability_registry.py
- tests/test_fronteira_produto_operador.py
- tests/test_model_catalog.py
- tests/test_solver_portfolio.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Gemini 4 Hydrogen
  veiculo: antigravity
  tier: '1'
  supervisao: assistida
  data_das_medicoes: '2026-12-06'
verificado:
- 'Ruff check, ruff format --check e pyright sobre os 9 arquivos Python tocados: 0 erros e 0 warnings.'
- 'Pytest E2E e regressao (tests/test_api_pmev_frontier_e2e.py + 5 suites): 33 passed in 11.77s (0 erros,
  0 warnings), incluindo TestServer HTTP real e fix Set changed size during iteration em engine/pmev_egraph.py.'
- 'Frontend: npx tsc --noEmit (0), npx eslint nos 7 arquivos tocados (0) e Jest 5 suites / 32 passed (frontend/src/app/api/sota/canonical/route.test.ts,
  frontend/src/tests/library/pmevBenchmarkHub.test.ts, frontend/src/tests/library/pmevBenchmark.test.ts,
  frontend/src/tests/simulator/canonicalTheoryEngine.test.ts, frontend/src/tests/simulator/matrixFreeEquilibriumWasmParity.test.ts).'
- data/engine_capabilities.json atualizado para updated_at=2026-12-06 com rotas /api/v1/* e /api/sota/canonical
  nos 5 motores de fronteira.
- 'CI Frontend Fix (2026-12-06T17:30): removida linha duplicada em ProvenanceBadge de frontend/src/components/simulator/CanonicalLabContent.tsx;
  npm exec --workspace frontend -- next typegen, npm run typecheck (exit 0), eslint (exit 0) e Jest 2 suites / 8 passed verificados.'
nao_verificado:
- Execucao pos-push do workflow remoto SOTA v8.0 GOLD CI/CD Pipeline no GitHub Actions (acompanhada apos
  commit).
revisoes_de_ancora:
- registro: design-2026-12-06-roadmap-reestruturacao-e-paradigmas-pmev
  caminhos:
  - engine/pmev_egraph.py
  - tests/test_solver_portfolio.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: auditoria-2026-09-24-laya-multilingual-s1
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: auditoria-2026-10-08-integralidade-backend
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  caminhos:
  - api/v1/handlers.py
  - api/v1/server.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - data/engine_capabilities.json
  - tests/test_engine_capability_registry.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
  caminhos:
  - api/v1/handlers.py
  - api/v1/middleware.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: handoff-2026-09-22-integracao-system1-llm-dashboard
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: handoff-2026-09-24-laya-gpu-homologacao-e-solver-bridge
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: handoff-2026-09-24-laya-multilingual-s1-integracao
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - api/v1/handlers.py
  - api/v1/server.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  caminhos:
  - api/v1/handlers.py
  - api/v1/server.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: handoff-2026-11-28-dashboard-files-ecossistema-cloud
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: handoff-2026-12-01-remediacao-sonar-pyrefly-s1
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil
  caminhos:
  - api/v1/handlers.py
  - api/v1/server.py
  - api/v1/middleware.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-07-procedencia-do-timesfm-e-json-do-cli
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-08-auditoria-de-tipagem-e-recorte-do-fingerprint
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-09-appkey-lida-por-string-e-a-fronteira-de-autoridade
  caminhos:
  - api/v1/handlers.py
  - api/v1/middleware.py
  - tests/test_fronteira_produto_operador.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
  caminhos:
  - api/v1/handlers.py
  - api/v1/server.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
  caminhos:
  - api/v1/handlers.py
  - api/v1/server.py
  - core/game_theory_schemas.py
  - data/engine_capabilities.json
  - tests/test_engine_capability_registry.py
  - api/v1/middleware.py
  - tests/test_fronteira_produto_operador.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - core/game_theory_schemas.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
  caminhos:
  - tests/test_engine_capability_registry.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-19-loopback-e-visualizador-pdf-chrome
  caminhos:
  - api/v1/handlers.py
  - api/v1/middleware.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-19-universal-document-viewer-e-seguranca-csp-pdf
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-24-harmonizacao-arquitetura-hibrida-vulkan-pytorch
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-24-laya-gpu-homologacao-e-solver-bridge
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-09-24-laya-multilingual-s1-integracao
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
  caminhos:
  - api/v1/handlers.py
  - api/v1/server.py
  - api/v1/middleware.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-10-13-conclusao-4-trilhas-calibracao-rust-warmup-strata
  caminhos:
  - api/v1/server.py
  - api/v1/middleware.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  caminhos:
  - api/v1/server.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-10-19-saneamento-sonarqube-timesfm-e-a11y
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-10-19-verificacao-neural-timesfm-e-evolucao-ecossistema
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-11-08-saneamento-pure-ascii-timesfm-e-handlers
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-11-12-pool-multimodal-e-refactors-sonar
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-11-14-llama-cpp-b12387-router-9931
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-11-17-auditoria-fortificacao-backend-5-fases
  caminhos:
  - api/v1/handlers.py
  - api/v1/server.py
  - api/v1/middleware.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-11-17-fase-3-backend-estrutural-sota
  caminhos:
  - api/v1/handlers.py
  - api/v1/middleware.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-11-17-fase-4-governanca-estrutural-sota
  caminhos:
  - tests/test_model_catalog.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  caminhos:
  - api/v1/handlers.py
  - tests/test_model_catalog.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
  caminhos:
  - api/v1/handlers.py
  - api/v1/server.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
  caminhos:
  - api/v1/handlers.py
  - api/v1/server.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
  caminhos:
  - api/v1/handlers.py
  - api/v1/server.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-12-06-fase3-matrix-free-pbs-viewer
  caminhos:
  - core/game_theory_schemas.py
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-12-06-fase4-pmev-v2-mfg-kkt
  caminhos:
  - core/game_theory_schemas.py
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-12-06-fase5-pmev-v3-egraph-efe-portfolio
  caminhos:
  - data/engine_capabilities.json
  - engine/pmev_egraph.py
  - tests/test_solver_portfolio.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-12-06-onda-5-benchmark-pmev-e-mente-coletiva
  caminhos:
  - frontend/src/components/benchmark/BenchmarkPmevContent.tsx
  - frontend/src/lib/pmev-benchmark-hub.ts
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
  caminhos:
  - frontend/src/app/api/sota/canonical/route.ts
  - frontend/src/components/simulator/CanonicalLabContent.tsx
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): contratos existentes preservados;
    adicionados handlers REST PMev v2/v3, extensao proxy /api/sota/canonical, abas/secoes em CanonicalLabContent
    e BenchmarkPmevContent, updated_at=2026-12-06 em engine_capabilities.json, correcao rebuild() em pmev_egraph.py
    e guarda CI em test_model_catalog/test_solver_portfolio.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - api/v1/middleware.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): fail-closed mantido em api/v1/middleware.py;
    declaradas as 5 novas rotas puras /api/v1/* de fronteira PMev v2/v3 em POLITICA_ROTAS_DE_PRODUTO (POST)
    e validadas em tests/test_fronteira_produto_operador.py.'
- registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  caminhos:
  - api/v1/middleware.py
  - tests/test_fronteira_produto_operador.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): fail-closed mantido em api/v1/middleware.py;
    declaradas as 5 novas rotas puras /api/v1/* de fronteira PMev v2/v3 em POLITICA_ROTAS_DE_PRODUTO (POST)
    e validadas em tests/test_fronteira_produto_operador.py.'
- registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
  caminhos:
  - api/v1/middleware.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): fail-closed mantido em api/v1/middleware.py;
    declaradas as 5 novas rotas puras /api/v1/* de fronteira PMev v2/v3 em POLITICA_ROTAS_DE_PRODUTO (POST)
    e validadas em tests/test_fronteira_produto_operador.py.'
- registro: registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade
  caminhos:
  - api/v1/middleware.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): fail-closed mantido em api/v1/middleware.py;
    declaradas as 5 novas rotas puras /api/v1/* de fronteira PMev v2/v3 em POLITICA_ROTAS_DE_PRODUTO (POST)
    e validadas em tests/test_fronteira_produto_operador.py.'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - api/v1/middleware.py
  parecer: 'Revisado em 2026-12-06 (Integracao E2E PMev Frontier + CI Verde): fail-closed mantido em api/v1/middleware.py;
    declaradas as 5 novas rotas puras /api/v1/* de fronteira PMev v2/v3 em POLITICA_ROTAS_DE_PRODUTO (POST)
    e validadas em tests/test_fronteira_produto_operador.py.'
---
# Registro M.O. 13.F — Integracao E2E PMev Frontier (v2/v3 + WASM), `engine_capabilities.json` & CI Verde

## 1. Resumo das Entregas

- **Backend HTTP & Schemas (`core/game_theory_schemas.py`, `api/v1/handlers_pmev_frontier.py`, `api/v1/server.py`):** Expostos 5 handlers tipados (`/api/v1/game-theory/matrix-free/solve`, `/api/v1/pmev/mfg-1d/solve`, `/api/v1/pmev/kkt-implicit/calibrate`, `/api/v1/pmev/egraph/optimize`, `GET/POST /api/v1/pmev/solver-portfolio/probe`) com proveniencia SSOT.
- **Bug real capturado pelo E2E (`engine/pmev_egraph.py`):** Corrigido `RuntimeError: Set changed size during iteration` em `EGraph.rebuild()` via snapshot `list(self._classes[root])`.
- **Governanca (`data/engine_capabilities.json`):** `updated_at` elevado de `2026-11-05` para `2026-12-06` e paridade `api_routes`/`consumer_paths` preenchida para os 5 motores.
- **Frontend (`/api/sota/canonical`, `/simulador/canonico`, `/benchmark-pmev`):** Proxy Next.js estendido para os 5 solvers, aba `Motores PMev v2/v3 & WASM` (`FrontierPmevLabPanel.tsx`) adicionada ao Laboratorio Canonico e Secao IV SSOT + sonda HiGHS adicionada ao Benchmark Publico PMev.
- **Correcao CI GitHub Actions (run `47682194373`):** `tests/test_model_catalog.py` protege leitura de `../nucleo/rules_ssot/souls/workbuddy_header.md` em checkouts isolados; `tests/test_solver_portfolio.py` diferencia nucleo obrigatorio (`pyproject.toml`) de extras opcionais (`duckdb`, `polars`, etc.).
