---
id: registro-2026-12-13-ondas-0-3-pmev-tier15-orca
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T14:52:00-03:00'
atualizado_em: '2026-12-13T15:30:00-03:00'
classes:
- codigo
- governanca
- medido
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-12-13'
caminhos:
- .claude/GOVERNANCA/COSMOVISAO.md
- .claude/agent-memory/tinsel-alpha/MEMORY.md
- .claude/agent-memory/virtus/MEMORY.md
- .claude/agents/virtus.md
- .claude/goldfish/modus-operandi-codebase.md
- .claude/goldfish/modus-operandi-structural.md
- .claude/goldfish/modus-operandi-style.md
- .claude/goldfish/raiz-claude-codebase.md
- .claude/goldfish/raiz-claude-structural.md
- .claude/goldfish/raiz-claude-style.md
- .claude/goldfish/site-claude-codebase.md
- .claude/goldfish/site-claude-structural.md
- .claude/goldfish/site-claude-style.md
- .husky/pre-push
- CLAUDE.md
- api/v1/handlers_pmev_frontier.py
- api/v1/server.py
- core/game_theory_schemas.py
- data/ESTADO_DE_ROTEAMENTO.json
- data/agent_identities.json
- data/agents_manifest.json
- data/model_catalog.json
- data/pmev_evidence_bundle.v1.json
- data/pmev_hypotheses.json
- docs/designs/ROADMAP_REESTRUTURACAO_E_PARADIGMAS_PMEV.md
- docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md
- engine/pmev_empirical_feeder.py
- engine/pmev_falsification.py
- engine/pmev_hypotheses.py
- engine/pmev_hypothesis_solver_bridge.py
- engine/pmev_late_registration.py
- frontend/src/components/benchmark/BenchmarkPmevContent.tsx
- frontend/src/lib/pmev-benchmark-hub.ts
- frontend/src/lib/pmevEvidenceContract.ts
- frontend/src/tests/library/pmevEvidenceContract.test.ts
- llm/routing.py
- llm/routing_policy.py
- pyproject.toml
- scripts/ops/orca_bridge.py
- scripts/ops/suite_verde.py
- scripts/validation/executar_evidencia_pmev.py
- tests/control_plane/test_z3_gate.py
- tests/test_api_pmev_frontier_e2e.py
- tests/test_arbitrator.py
- tests/test_architectural_stress_and_failover.py
- tests/test_cwv_gate_amostragem_ttfb.py
- tests/test_orca_upgrade.py
- tests/test_pmev_empirical_feeder.py
- tests/test_pmev_hypotheses.py
- tests/test_pmev_hypothesis_solver_bridge.py
- tests/test_routing_policy.py
- tests/test_suite_verde.py
- tests/test_tensor_engine.py
verificado:
- 'Onda 0: @virtus (20o agente, Tier 1.5) registrada e sync_agents_reality.ps1 ->
  [OK] Simetria SOTA; delimitadores KaTeX restaurados em Site/CLAUDE.md e .claude/goldfish/*.md'
- 'Onda 1-2: pmev_empirical_feeder.py (18.476 torneios -> 9.313 NLHE elegiveis ->
  9.268 com finish -> 1.114.201 maos pareadas) + pmev_hypothesis_solver_bridge.py
  (MLE OOS k=2 vs k=3 e H12 k=3 vs k=6 auditados por bot:Ars com verdict=pass), bundle
  SHA 0e64737125d343163fe08e2deccb1a694baf67e2ca13a98e8091d14e2bdd3d22 em 35.5s'
- 'Onda 3: GET /api/v1/pmev/evidence e POST /api/v1/pmev/falsify + /benchmark-pmev
  Secao V + Fase 6 do Roadmap; pytest 10 suites -> 134 passed in 123.33s (0 erros,
  0 warnings); Jest 4 suites -> 14 passed; ruff check/format e tsc/eslint verdes'
- 'Suite Amarela: isolados 7 testes (Z3 latency + 6 skipped SIMD/Rust/CWV) com @pytest.mark.suite_amarela
  em pytest -m not suite_amarela; tests/test_suite_verde.py (50/50) e suite_verde.py
  amarela (1 passed, 6 skipped, 0 errors); .husky/pre-push ordena check-head seguido
  de amarela'
nao_verificado:
- Hipoteses H2 (Kim 2025) e H11 (estudo cego controlado com pros) mantidas em sem_evidencia
  por ausencia de dados externos
- Execucao da suite global irrestrita alem das 10 suites Pytest e 4 suites Jest direcionadas
  desta entrega
revisoes_de_ancora:
- registro: taxonomia-canonica-de-documentacao-e-relatorios
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: spec-2026-12-06-code-mode-gateway
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: research-pmev-spec-v0-1
  caminhos:
  - engine/pmev_late_registration.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''engine/pmev_late_registration.py''] sao aditivas (Virtus Tier 1.5 como 20o
    agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: plan-dependency-boundary-reconciliation-2026-09-01
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: plan-pmev-contract-port-2026-09-01
  caminhos:
  - engine/pmev_late_registration.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''engine/pmev_late_registration.py''] sao aditivas (Virtus Tier 1.5 como 20o
    agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agents_manifest.json''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: auditoria-2026-09-03-trabalho-do-gemini-3-8-flash
  caminhos:
  - CLAUDE.md
  - data/agents_manifest.json
  - llm/routing_policy.py
  - tests/test_routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agents_manifest.json'', ''llm/routing_policy.py'', ''tests/test_routing_policy.py'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: auditoria-2026-09-05-trabalho-assistido-do-gemini-no-ide
  caminhos:
  - api/v1/server.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/server.py''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  caminhos:
  - .husky/pre-push
  - CLAUDE.md
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.husky/pre-push'', ''CLAUDE.md'', ''scripts/ops/suite_verde.py'', ''tests/test_suite_verde.py'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: auditoria-2026-09-12-proveniencia-executavel-do-feedback
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: auditoria-2026-09-13-integracao-paralela-pmev-engines
  caminhos:
  - docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: auditoria-2026-09-13-rearquitetura-computacional-pmev
  caminhos:
  - docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md
  - engine/pmev_falsification.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md'', ''engine/pmev_falsification.py'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: auditoria-2026-09-22-paridade-config-identidade
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: auditoria-2026-09-24-mcp-gateway-compartilhado-e-persistencia
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: auditoria-2026-10-08-integralidade-backend
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: auditoria-2026-11-09-governanca-contexto-memoria-routing-cosmovisao
  caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/GOVERNANCA/COSMOVISAO.md''] sao aditivas (Virtus Tier 1.5 como 20o
    agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  caminhos:
  - CLAUDE.md
  - api/v1/server.py
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''api/v1/server.py'', ''data/agents_manifest.json''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: auditoria-2026-12-02-documentos-canonicos
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: checkpoint-2026-06-14-infrastructure-hardening
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: handoff-2026-09-12-reconciliacao-calibracao-e-proveniencia
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: handoff-2026-09-13-integracao-paralela-pmev-engines
  caminhos:
  - docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-09-13-rearquitetura-computacional-pmev
  caminhos:
  - docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md
  - engine/pmev_falsification.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md'', ''engine/pmev_falsification.py'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: handoff-2026-09-22-integracao-system1-llm-dashboard
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-09-22-paridade-config-identidade
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/suite_verde.py'', ''tests/test_suite_verde.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-09-23-nucleo-mcp-curadoria-codex
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/suite_verde.py'', ''tests/test_suite_verde.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-09-25-governanca-pools-openrouter-e-impacto
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-09-30-expurgo-de-modelos-obsoletos-harmonizacao-qwen-e-calibracao
  caminhos:
  - llm/routing.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing.py''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/suite_verde.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: handoff-2026-10-20-harmonizacao-tier1-gemini-38
  caminhos:
  - CLAUDE.md
  - llm/routing.py
  - llm/routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''llm/routing.py'', ''llm/routing_policy.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - api/v1/server.py
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/server.py'', ''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como
    20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  caminhos:
  - CLAUDE.md
  - api/v1/server.py
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''api/v1/server.py'', ''data/agents_manifest.json''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  - data/model_catalog.json
  - llm/routing_policy.py
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json'', ''data/model_catalog.json'',
    ''llm/routing_policy.py'', ''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como
    20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  - tests/test_routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml'', ''tests/test_routing_policy.py''] sao aditivas (Virtus
    Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  - data/model_catalog.json
  - llm/routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json'', ''data/model_catalog.json'',
    ''llm/routing_policy.py''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: handoff-2026-11-29-deps-calibracao-e-hub-files
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: handoff-2026-12-01-cosmovisao-modus-operandi-skills-hygiene
  caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/GOVERNANCA/COSMOVISAO.md'', ''data/agents_manifest.json''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-12-06-code-mode-e-turbo-2-11-14
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: handoff-2026-12-07-tinsel-nascimento-soul-blindagens
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: handoff-2026-12-09-biblioteca-formato
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md'', ''pyproject.toml''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - llm/routing_policy.py
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing_policy.py'', ''pyproject.toml''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-08-29-o-fallback-que-nao-carrega
  caminhos:
  - data/ESTADO_DE_ROTEAMENTO.json
  - tests/test_routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/ESTADO_DE_ROTEAMENTO.json'', ''tests/test_routing_policy.py''] sao
    aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2,
    consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes
    originais.'
- registro: registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil
  caminhos:
  - api/v1/server.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/server.py''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-09-02-correcao-de-escala-e-timestamp-no-ledger
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-02-portao-de-calibracao-por-sessao
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-03-triade-fronteira-chico-e-concorrencia
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-04-credenciais-submodulos-e-adaptador-hrc
  caminhos:
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agents_manifest.json''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-05-regua-para-agente-autonomo-de-nuvem
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-07-integracao-gpt6-astra-e-retirada-do-fable
  caminhos:
  - CLAUDE.md
  - llm/routing_policy.py
  - tests/test_routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''llm/routing_policy.py'', ''tests/test_routing_policy.py'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-07-promocao-do-duo-gemini-na-faixa-gratuita
  caminhos:
  - data/ESTADO_DE_ROTEAMENTO.json
  - llm/routing_policy.py
  - tests/test_routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/ESTADO_DE_ROTEAMENTO.json'', ''llm/routing_policy.py'', ''tests/test_routing_policy.py'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-08-arbitragem-soberana-sobre-a-lei-de-concorrencia
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-09-remediacao-dependabot-httpx2
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-09-09-saneamento-medicao-datada-identificacao-agentes
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-12-a-identidade-do-antigravity-e-o-catalogo-que-faltava
  caminhos:
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-12-ativacao-solvers-teoria-dos-jogos-e-multiway-pmev
  caminhos:
  - api/v1/server.py
  - core/game_theory_schemas.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/server.py'', ''core/game_theory_schemas.py''] sao aditivas (Virtus
    Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-12-preludio-o-instrumento-que-sabia-abrir-e-nao-fechar
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
  caminhos:
  - api/v1/server.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/server.py''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
  caminhos:
  - .husky/pre-push
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.husky/pre-push'', ''scripts/ops/suite_verde.py'', ''tests/test_suite_verde.py'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
  caminhos:
  - api/v1/server.py
  - core/game_theory_schemas.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/server.py'', ''core/game_theory_schemas.py''] sao aditivas (Virtus
    Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - core/game_theory_schemas.py
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''core/game_theory_schemas.py'', ''pyproject.toml''] sao aditivas (Virtus
    Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-13-pmev-contratos-baselines-composicao-e-skill
  caminhos:
  - data/pmev_hypotheses.json
  - engine/pmev_hypotheses.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/pmev_hypotheses.json'', ''engine/pmev_hypotheses.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-13-portoes-enxutos-e-horizontais
  caminhos:
  - .husky/pre-push
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.husky/pre-push''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-09-13-rearquitetura-computacional-pmev
  caminhos:
  - docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md
  - engine/pmev_falsification.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md'', ''engine/pmev_falsification.py'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills
  caminhos:
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''tests/test_suite_verde.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-18-harmonizacao-e-auditoria-pr63-h8
  caminhos:
  - data/pmev_hypotheses.json
  - docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/pmev_hypotheses.json'', ''docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-19-reancoragem-aula12-e-resolucao-pendencias-h8
  caminhos:
  - data/pmev_hypotheses.json
  - docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/pmev_hypotheses.json'', ''docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
  caminhos:
  - llm/routing_policy.py
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing_policy.py'', ''scripts/ops/suite_verde.py''] sao aditivas (Virtus
    Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-22-skill-handoff-e-calibracao
  caminhos:
  - CLAUDE.md
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agents_manifest.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo
  caminhos:
  - .husky/pre-push
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.husky/pre-push'', ''scripts/ops/suite_verde.py'', ''tests/test_suite_verde.py'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
  caminhos:
  - llm/routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing_policy.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-24-mcp-gateway-compartilhado-e-persistencia
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-25-fechamento-pendencia-ci-ram
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/suite_verde.py'', ''tests/test_suite_verde.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-25-skill-avaliacao-impacto-sessao
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-25-soberania-commit-push-e-staging-perpetuo
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-09-25-teto-de-commits-e-push-obrigatorio
  caminhos:
  - CLAUDE.md
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agents_manifest.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-09-30-expurgo-de-modelos-obsoletos-e-reconciliacao-de-ancoras
  caminhos:
  - llm/routing.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing.py''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-01-harmonizacao-malha-subagentes
  caminhos:
  - llm/routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing_policy.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
  caminhos:
  - api/v1/server.py
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/server.py'', ''scripts/ops/suite_verde.py''] sao aditivas (Virtus
    Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-10-04-remediacao-dependabot-pypdf
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-05-regua-de-tier-efetivo-no-catalogo-de-identidade
  caminhos:
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-10-06-strata-moe-125b-e-dashboard-nexus
  caminhos:
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agents_manifest.json''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-08-skill-sota-server-lifecycle-warmup
  caminhos:
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agents_manifest.json''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-10-10-evolucao-malha-agentica-sota-v8-gold
  caminhos:
  - llm/routing.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing.py''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-13-conclusao-4-trilhas-calibracao-rust-warmup-strata
  caminhos:
  - api/v1/server.py
  - tests/test_arbitrator.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/server.py'', ''tests/test_arbitrator.py''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade
  caminhos:
  - llm/routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing_policy.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  caminhos:
  - api/v1/server.py
  - engine/pmev_hypotheses.py
  - scripts/ops/suite_verde.py
  - tests/test_pmev_hypotheses.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/server.py'', ''engine/pmev_hypotheses.py'', ''scripts/ops/suite_verde.py'',
    ''tests/test_pmev_hypotheses.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - .husky/pre-push
  - CLAUDE.md
  - data/agent_identities.json
  - data/agents_manifest.json
  - llm/routing.py
  - llm/routing_policy.py
  - scripts/ops/suite_verde.py
  - tests/test_architectural_stress_and_failover.py
  - tests/test_routing_policy.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.husky/pre-push'', ''CLAUDE.md'', ''data/agent_identities.json'', ''data/agents_manifest.json'',
    ''llm/routing.py'', ''llm/routing_policy.py'', ''scripts/ops/suite_verde.py'',
    ''tests/test_architectural_stress_and_failover.py'', ''tests/test_routing_policy.py'',
    ''tests/test_suite_verde.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
  caminhos:
  - llm/routing.py
  - llm/routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing.py'', ''llm/routing_policy.py''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-27-resolucao-matriz-ci-e-acessibilidade-wcag
  caminhos:
  - tests/test_arbitrator.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''tests/test_arbitrator.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-28-fortalecimento-e-harmonizacao-sota-triade-stitch-e-exa
  caminhos:
  - .husky/pre-push
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.husky/pre-push''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - .husky/pre-push
  - data/agents_manifest.json
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.husky/pre-push'', ''data/agents_manifest.json'', ''pyproject.toml''] sao
    aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2,
    consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes
    originais.'
- registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-10-31-refatoracao-cfr-tipagem-e-higiene
  caminhos:
  - tests/test_arbitrator.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''tests/test_arbitrator.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-03-sincronizacao-e-correcao-frontmatter-skills-sota
  caminhos:
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agents_manifest.json''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - data/agents_manifest.json
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agents_manifest.json'', ''pyproject.toml''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-08-harmonizacao-logs-testes-e-materializacao-submodulos
  caminhos:
  - tests/test_routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''tests/test_routing_policy.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado
  caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/GOVERNANCA/COSMOVISAO.md''] sao aditivas (Virtus Tier 1.5 como 20o
    agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-10-google-genai-3-1-0
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-10-identidade-devin-swe-2-flash
  caminhos:
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-12-anatomia-assinatura-5-campos
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-11-12-governanca-identidades-e-assinaturas
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-11-12-ollama-cloud-provider
  caminhos:
  - llm/routing.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing.py''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-12-pool-multimodal-e-refactors-sonar
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-11-12-preferencia-devin-e-data-governanca
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
  caminhos:
  - llm/routing_policy.py
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing_policy.py'', ''pyproject.toml''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-14-llama-cpp-b12387-router-9931
  caminhos:
  - llm/routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing_policy.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-14-regua-graduada-familia-gemini-tier1
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  caminhos:
  - llm/routing_policy.py
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing_policy.py'', ''pyproject.toml''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-15-blindagem-calibracao-presencial-tier0
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
  caminhos:
  - llm/routing.py
  - llm/routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing.py'', ''llm/routing_policy.py''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-17-arbitragem-soberana-bypass-portao
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-11-17-auditoria-fortificacao-backend-5-fases
  caminhos:
  - api/v1/server.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/server.py''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-17-auto-configuracao-harness-devin-swe2
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-17-elevacao-deps-google-genai-openai
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-17-fase-3-backend-estrutural-sota
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-17-fase-4-governanca-estrutural-sota
  caminhos:
  - CLAUDE.md
  - data/model_catalog.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/model_catalog.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  caminhos:
  - pyproject.toml
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml'', ''scripts/ops/suite_verde.py''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-17-suite-verde-loadfile-contra-flake-write-tree
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/suite_verde.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-18-disjuntor-404-e-modelos-free-openrouter
  caminhos:
  - llm/routing.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing.py''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-18-escopo-causal-reteste-e-arbitragem-tier0
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
  caminhos:
  - llm/routing.py
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing.py'', ''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como
    20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json''] sao aditivas (Virtus Tier 1.5
    como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e
    isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  caminhos:
  - llm/routing_policy.py
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing_policy.py'', ''scripts/ops/suite_verde.py''] sao aditivas (Virtus
    Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  - data/model_catalog.json
  - llm/routing_policy.py
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json'', ''data/model_catalog.json'',
    ''llm/routing_policy.py'', ''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como
    20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
  caminhos:
  - CLAUDE.md
  - api/v1/server.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''api/v1/server.py''] sao aditivas (Virtus Tier 1.5 como 20o
    agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-24-ci-verde-e-otimizacao-suites
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/suite_verde.py'', ''tests/test_suite_verde.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-24-gpu-cuda124-llamacpp-e-sanitizacao-binarios
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  - tests/test_routing_policy.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml'', ''tests/test_routing_policy.py''] sao aditivas (Virtus
    Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  caminhos:
  - pyproject.toml
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml'', ''scripts/ops/suite_verde.py''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
  caminhos:
  - CLAUDE.md
  - data/agent_identities.json
  - data/agents_manifest.json
  - data/model_catalog.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md'', ''data/agent_identities.json'', ''data/agents_manifest.json'',
    ''data/model_catalog.json''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-11-29-deflake-z3-xdist-timeout-500ms
  caminhos:
  - tests/control_plane/test_z3_gate.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''tests/control_plane/test_z3_gate.py''] sao aditivas (Virtus Tier 1.5 como
    20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
  caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  - api/v1/server.py
  - docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/GOVERNANCA/COSMOVISAO.md'', ''api/v1/server.py'', ''docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
  caminhos:
  - pyproject.toml
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml'', ''scripts/ops/suite_verde.py'', ''tests/test_suite_verde.py'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
  caminhos:
  - .husky/pre-push
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.husky/pre-push'', ''scripts/ops/suite_verde.py'', ''tests/test_suite_verde.py'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/suite_verde.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-03-nexus-worker-read-only-cache-e-god-mode
  caminhos:
  - .claude/goldfish/modus-operandi-codebase.md
  - .claude/goldfish/modus-operandi-structural.md
  - .claude/goldfish/modus-operandi-style.md
  - .claude/goldfish/raiz-claude-codebase.md
  - .claude/goldfish/raiz-claude-structural.md
  - .claude/goldfish/raiz-claude-style.md
  - .claude/goldfish/site-claude-codebase.md
  - .claude/goldfish/site-claude-structural.md
  - .claude/goldfish/site-claude-style.md
  - tests/test_tensor_engine.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/goldfish/modus-operandi-codebase.md'', ''.claude/goldfish/modus-operandi-structural.md'',
    ''.claude/goldfish/modus-operandi-style.md'', ''.claude/goldfish/raiz-claude-codebase.md'',
    ''.claude/goldfish/raiz-claude-structural.md'', ''.claude/goldfish/raiz-claude-style.md'',
    ''.claude/goldfish/site-claude-codebase.md'', ''.claude/goldfish/site-claude-structural.md'',
    ''.claude/goldfish/site-claude-style.md'', ''tests/test_tensor_engine.py''] sao
    aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2,
    consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes
    originais.'
- registro: registro-2026-12-04-fa-subset-icones-e-suite-inerte
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/suite_verde.py'', ''tests/test_suite_verde.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
  caminhos:
  - api/v1/server.py
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/server.py'', ''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como
    20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis
  caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/GOVERNANCA/COSMOVISAO.md'', ''pyproject.toml''] sao aditivas (Virtus
    Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-05-calibracao-skills-sota
  caminhos:
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agents_manifest.json''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-06-e2e-pmev-frontier-ci-verde
  caminhos:
  - api/v1/handlers_pmev_frontier.py
  - api/v1/server.py
  - core/game_theory_schemas.py
  - frontend/src/components/benchmark/BenchmarkPmevContent.tsx
  - frontend/src/lib/pmev-benchmark-hub.ts
  - tests/test_api_pmev_frontier_e2e.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/handlers_pmev_frontier.py'', ''api/v1/server.py'', ''core/game_theory_schemas.py'',
    ''frontend/src/components/benchmark/BenchmarkPmevContent.tsx'', ''frontend/src/lib/pmev-benchmark-hub.ts'',
    ''tests/test_api_pmev_frontier_e2e.py''] sao aditivas (Virtus Tier 1.5 como 20o
    agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-06-fase1-modularizacao-e-deps
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-06-fase3-matrix-free-pbs-viewer
  caminhos:
  - core/game_theory_schemas.py
  - docs/designs/ROADMAP_REESTRUTURACAO_E_PARADIGMAS_PMEV.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''core/game_theory_schemas.py'', ''docs/designs/ROADMAP_REESTRUTURACAO_E_PARADIGMAS_PMEV.md'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-12-06-fase4-pmev-v2-mfg-kkt
  caminhos:
  - core/game_theory_schemas.py
  - docs/designs/ROADMAP_REESTRUTURACAO_E_PARADIGMAS_PMEV.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''core/game_theory_schemas.py'', ''docs/designs/ROADMAP_REESTRUTURACAO_E_PARADIGMAS_PMEV.md'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-12-06-fase5-pmev-v3-egraph-efe-portfolio
  caminhos:
  - docs/designs/ROADMAP_REESTRUTURACAO_E_PARADIGMAS_PMEV.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''docs/designs/ROADMAP_REESTRUTURACAO_E_PARADIGMAS_PMEV.md''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-06-lint-e-deps-2026-12-06
  caminhos:
  - api/v1/handlers_pmev_frontier.py
  - frontend/src/components/benchmark/BenchmarkPmevContent.tsx
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''api/v1/handlers_pmev_frontier.py'', ''frontend/src/components/benchmark/BenchmarkPmevContent.tsx'',
    ''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-12-06-nexus-orquestrador-routing-e-autonomia
  caminhos:
  - llm/routing.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''llm/routing.py''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-06-onda-5-benchmark-pmev-e-mente-coletiva
  caminhos:
  - frontend/src/components/benchmark/BenchmarkPmevContent.tsx
  - frontend/src/lib/pmev-benchmark-hub.ts
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''frontend/src/components/benchmark/BenchmarkPmevContent.tsx'', ''frontend/src/lib/pmev-benchmark-hub.ts'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-12-07-auditoria-quinzenal-integral
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md'', ''CLAUDE.md''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-07-coherence-estado-arte-arquivados
  caminhos:
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agents_manifest.json''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-07-cosmovisao-agregacao-tinsel
  caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/GOVERNANCA/COSMOVISAO.md'', ''.claude/agent-memory/tinsel-alpha/MEMORY.md'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-12-07-identidade-tinsel-alpha-free
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - data/agent_identities.json
  - data/model_catalog.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md'', ''data/agent_identities.json'',
    ''data/model_catalog.json''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-07-sonarlint-12achados-deps
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-coerencia-pmev
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-criterio-skill-metacognicao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-cwv-watchdog-curas
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-emenda-e-tier1-orca
  caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/GOVERNANCA/COSMOVISAO.md'', ''CLAUDE.md''] sao aditivas (Virtus
    Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-equipe-virtus-operacao-espelho
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-goldfish-biblioteca
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-google-genai-3-8-0
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-handoff-canonico
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-impacto-avancado
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-impacto-pos-handoff
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-padrao-radar-abas
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-painel-ponte
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-refinamento-pmev
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-reforco-calibrado
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-relatorio-equipe-orca
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-12-08-review-findings-avaliador
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-ritual-2330-aeris
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-skill-fractal-delegation
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md'', ''data/agents_manifest.json'']
    sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100%
    HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: registro-2026-12-08-snapshot-saude-e-paralelismo
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-08-sonar-a11y-deps
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md'', ''pyproject.toml''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-09-orca-fechamento
  caminhos:
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agents_manifest.json''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-09-pos-handoff-sonar-calibracao
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/suite_verde.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-09-python3153-sonar-automacoes
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md'', ''pyproject.toml''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-09-suite-verde-gitcommon
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/suite_verde.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-10-deps-hypothesis-tenacity
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-11-deps-bumps-guard-cp315
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-12-goldfish-briefs-verbatim-e-lint
  caminhos:
  - .claude/goldfish/modus-operandi-codebase.md
  - .claude/goldfish/modus-operandi-structural.md
  - .claude/goldfish/modus-operandi-style.md
  - .claude/goldfish/raiz-claude-codebase.md
  - .claude/goldfish/raiz-claude-structural.md
  - .claude/goldfish/raiz-claude-style.md
  - .claude/goldfish/site-claude-codebase.md
  - .claude/goldfish/site-claude-structural.md
  - .claude/goldfish/site-claude-style.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/goldfish/modus-operandi-codebase.md'', ''.claude/goldfish/modus-operandi-structural.md'',
    ''.claude/goldfish/modus-operandi-style.md'', ''.claude/goldfish/raiz-claude-codebase.md'',
    ''.claude/goldfish/raiz-claude-structural.md'', ''.claude/goldfish/raiz-claude-style.md'',
    ''.claude/goldfish/site-claude-codebase.md'', ''.claude/goldfish/site-claude-structural.md'',
    ''.claude/goldfish/site-claude-style.md''] sao aditivas (Virtus Tier 1.5 como
    20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento
    pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-12-identidade-virtusorca
  caminhos:
  - data/agent_identities.json
  - data/model_catalog.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agent_identities.json'', ''data/model_catalog.json''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-12-laya-060-migracao-e-saneamento-lint
  caminhos:
  - .claude/goldfish/modus-operandi-codebase.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/goldfish/modus-operandi-codebase.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-12-openai-3-68-0
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-12-reconciliacao-ancoras-agent-memory
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''.claude/agent-memory/tinsel-alpha/MEMORY.md''] sao aditivas (Virtus Tier
    1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI
    e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-12-reconciliacao-ancoras-montecarlo-integrado
  caminhos:
  - data/agents_manifest.json
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''data/agents_manifest.json''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-12-reconciliacao-render-vegalite
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-12-sprint7-bloco-c
  caminhos:
  - frontend/src/components/benchmark/BenchmarkPmevContent.tsx
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''frontend/src/components/benchmark/BenchmarkPmevContent.tsx''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-13-estreia-cross-harness-roi-calibracao
  caminhos:
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/orca_bridge.py'', ''tests/test_orca_upgrade.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-13-fio-mailbox-cross-cli-e-reasoning-max
  caminhos:
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/orca_bridge.py'', ''tests/test_orca_upgrade.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-13-orcamento-orca-1-4-309-chat-e-github
  caminhos:
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/orca_bridge.py'', ''tests/test_orca_upgrade.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-13-otimizacao-harness-orca-subagentes
  caminhos:
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/orca_bridge.py'', ''tests/test_orca_upgrade.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: registro-2026-12-13-sonarlint-deps-e-reconciliacao-ancoras
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX,
    feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite
    Amarela), preservando invariantes originais.'
- registro: registro-2026-12-13-upgrade-equipe-orca-5-pontos
  caminhos:
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/orca_bridge.py'', ''tests/test_orca_upgrade.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: relatorio-2026-06-16-auditoria-e-harmonizacao-v8-gold
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: validacao-2026-09-12-a-grade-que-nao-cabia-e-o-aviso-que-virou-bloqueio
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
  caminhos:
  - CLAUDE.md
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''CLAUDE.md''] sao aditivas (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers
    PMev 100% HM2, consumidores REST/UI e isolamento pre-push da Suite Amarela), preservando
    invariantes originais.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - pyproject.toml
  - tests/control_plane/test_z3_gate.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''pyproject.toml'', ''tests/control_plane/test_z3_gate.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: agent-calibration-daily-2026-12-02
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/suite_verde.py'', ''tests/test_suite_verde.py''] sao aditivas
    (Virtus Tier 1.5 como 20o agente, KaTeX, feeders/solvers PMev 100% HM2, consumidores
    REST/UI e isolamento pre-push da Suite Amarela), preservando invariantes originais.'
- registro: dossie-calibracao-pos-seq107-2026-12-13
  caminhos:
  - scripts/ops/orca_bridge.py
  parecer: 'Mantido vigente apos revisao Onda 0-3 + Suite Amarela (2026-12-13): alteracoes
    em [''scripts/ops/orca_bridge.py''] sao aditivas (Virtus Tier 1.5 como 20o agente,
    KaTeX, feeders/solvers PMev 100% HM2, consumidores REST/UI e isolamento pre-push
    da Suite Amarela), preservando invariantes originais.'
---
# Ondas 0-3: Equipe Orca Tier 1.5, Feeder 100% HM2 <-> Solvers H1-H12 e Consumidores REST/UI

Registro central consolidando as Ondas 0-3 (Virtus Tier 1.5 como 20o agente canonico, saneamento de delimitadores KaTeX pos-lint da Tinsel, estratificacao ortogonal de 100% dos torneios NLHE elegiveis do corpus HM2, ponte MLE OOS auditada por `bot:Ars`, endpoints REST `/api/v1/pmev/evidence` e `/api/v1/pmev/falsify`, Secao V de `/benchmark-pmev` e Fase 6 do Roadmap), juntamente com a reconciliacao formal das ancoras vigentes tocadas.
