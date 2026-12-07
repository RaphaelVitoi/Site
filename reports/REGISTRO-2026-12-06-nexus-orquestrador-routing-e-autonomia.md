---
id: registro-2026-12-06-nexus-orquestrador-routing-e-autonomia
tipo: registro
escopo: Site -- calibracao de roteamento Nexus, autonomia segura, bucketing/notepad
  e protecao AST/stdout
ecossistema: nexus-sota
autor: Antigravity (Gemini 4 Hydrogen)
criado_em: '2026-12-06T23:48:00-03:00'
atualizado_em: '2026-12-06T23:48:00-03:00'
commit: HEAD
classes:
- interno
- registro
- runtime
- worker
caminhos:
- .claude/agent-memory/auditor/MEMORY.md
- .claude/agent-memory/curator/MEMORY.md
- .claude/agent-memory/implementor/MEMORY.md
- .claude/agent-memory/maverick/MEMORY.md
- .claude/agent-memory/sequenciador/MEMORY.md
- .claude/agent-memory/validador/MEMORY.md
- .claude/agent-memory/verifier/MEMORY.md
- .claude/agents/architect.md
- .claude/agents/implementor.md
- .claude/agents/verifier.md
- agents/autonomy.py
- agents/context_builder.py
- agents/execution.py
- llm/orchestrator.py
- llm/routing.py
- scripts/setup/Setup-NexusProfile.ps1
- tests/test_auditoria_backend_2026_09_16.py
- tests/test_autonomy_memory_append.py
- tests/test_gemini_pool.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
verificado:
- pytest (178 passed)
- ruff check (0 errors)
nao_verificado:
- suite completa (>2500 testes) fora do escopo alterado
pendencias: []
revisoes_de_ancora:
- registro: auditoria-2026-08-30-coderabbit-resolucao-e-integridade
  caminhos:
  - .claude/agent-memory/auditor/MEMORY.md
  - .claude/agent-memory/implementor/MEMORY.md
  - .claude/agent-memory/sequenciador/MEMORY.md
  - .claude/agent-memory/validador/MEMORY.md
  - .claude/agent-memory/verifier/MEMORY.md
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: auditoria-2026-09-29-elo-de-autonomia-entre-politica-e-runtime
  caminhos:
  - agents/autonomy.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  caminhos:
  - llm/orchestrator.py
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: frente-4-2026-08-28-autoridade-de-roteamento
  caminhos:
  - llm/routing.py
  - llm/orchestrator.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: handoff-2026-08-30-auditoria-malha-agentica-e-trava-de-lfs
  caminhos:
  - .claude/agent-memory/auditor/MEMORY.md
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: handoff-2026-08-30-resolucao-coderabbit-linters-e-malha-sota
  caminhos:
  - .claude/agent-memory/auditor/MEMORY.md
  - .claude/agent-memory/implementor/MEMORY.md
  - .claude/agent-memory/sequenciador/MEMORY.md
  - .claude/agent-memory/validador/MEMORY.md
  - .claude/agent-memory/verifier/MEMORY.md
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
  caminhos:
  - agents/execution.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: handoff-2026-09-22-integracao-system1-llm-dashboard
  caminhos:
  - llm/orchestrator.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: handoff-2026-09-25-pool-rotacional-gemini-flash-lite
  caminhos:
  - tests/test_gemini_pool.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: handoff-2026-09-30-expurgo-de-modelos-obsoletos-harmonizacao-qwen-e-calibracao
  caminhos:
  - llm/orchestrator.py
  - llm/routing.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: handoff-2026-10-20-harmonizacao-tier1-gemini-38
  caminhos:
  - llm/routing.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: handoff-2026-11-14-decision1-laya-s1-s2-e-ancoras
  caminhos:
  - llm/orchestrator.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  caminhos:
  - llm/orchestrator.py
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - tests/test_gemini_pool.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: handoff-2026-12-06-code-mode-e-turbo-2-11-14
  caminhos:
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-08-29-sota-triad-mesh-integracao
  caminhos:
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-09-01-cache-por-mtime-e-fusao-do-project-context
  caminhos:
  - agents/context_builder.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-09-01-identidade-de-agente-na-arvore-canonica
  caminhos:
  - agents/context_builder.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-09-05-saneamento-nexus-ollama-e-auto-diagnostico
  caminhos:
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-09-08-auditoria-de-tipagem-e-recorte-do-fingerprint
  caminhos:
  - llm/orchestrator.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
  caminhos:
  - agents/execution.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
  caminhos:
  - tests/test_auditoria_backend_2026_09_16.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
  caminhos:
  - agents/autonomy.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
  caminhos:
  - llm/orchestrator.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-09-25-pool-rotacional-gemini-flash-lite
  caminhos:
  - tests/test_gemini_pool.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-09-30-expurgo-de-modelos-obsoletos-e-reconciliacao-de-ancoras
  caminhos:
  - llm/orchestrator.py
  - llm/routing.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-10-06-strata-moe-125b-e-dashboard-nexus
  caminhos:
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-10-10-evolucao-malha-agentica-sota-v8-gold
  caminhos:
  - agents/context_builder.py
  - agents/execution.py
  - llm/orchestrator.py
  - llm/routing.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade
  caminhos:
  - llm/orchestrator.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-10-18-saneamento-linters-sonar-e-markdownlint
  caminhos:
  - .claude/agent-memory/sequenciador/MEMORY.md
  - .claude/agent-memory/validador/MEMORY.md
  - .claude/agent-memory/verifier/MEMORY.md
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-10-19-saneamento-warnings-skills-e-memoria-agentica
  caminhos:
  - .claude/agent-memory/implementor/MEMORY.md
  - .claude/agent-memory/maverick/MEMORY.md
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-10-19-verificacao-neural-timesfm-e-evolucao-ecossistema
  caminhos:
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - llm/routing.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
  caminhos:
  - llm/routing.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-10-27-estabilizacao-completa-esteira-ci-github-actions
  caminhos:
  - tests/test_gemini_pool.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - .claude/agents/architect.md
  - .claude/agents/implementor.md
  - .claude/agents/verifier.md
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - .claude/agents/implementor.md
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-08-integracao-sota-suite-antigravity-sdk-cli-acp
  caminhos:
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-12-ollama-cloud-provider
  caminhos:
  - llm/orchestrator.py
  - llm/routing.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-12-review-sweeps-endurecimento-sota
  caminhos:
  - agents/context_builder.py
  - llm/orchestrator.py
  - tests/test_gemini_pool.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  caminhos:
  - llm/orchestrator.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
  caminhos:
  - llm/routing.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-15-malha-agentica-rotacao-hkcu-hklm
  caminhos:
  - agents/context_builder.py
  - agents/execution.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-15-saneamento-sonarlint-codeql-e-portoes
  caminhos:
  - agents/execution.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-17-auditoria-fortificacao-backend-5-fases
  caminhos:
  - llm/orchestrator.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-18-disjuntor-404-e-modelos-free-openrouter
  caminhos:
  - llm/orchestrator.py
  - llm/routing.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
  caminhos:
  - llm/routing.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - tests/test_gemini_pool.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
  caminhos:
  - .claude/agents/architect.md
  - .claude/agents/verifier.md
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-12-03-nexus-worker-read-only-cache-e-god-mode
  caminhos:
  - agents/context_builder.py
  - agents/execution.py
  - llm/orchestrator.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: registro-2026-12-05-calibracao-skills-sota
  caminhos:
  - .claude/agents/implementor.md
  - .claude/agents/verifier.md
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: validacao-2026-08-28-arquitetura-de-memoria
  caminhos:
  - agents/context_builder.py
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06: calibracao de roteamento (3.5-flash-lite/3.8-flash),
    protecao de autonomia/AST/stdout/append-memory e contexto/RL bandit. Ancora e
    invariantes preservados.'
---

# Registro 2026-12-06 - Nexus Orquestrador, Routing e Autonomia

Revisao de ancoras para as alteracoes validadas nesta sessao (178 passed, ruff limpo).
