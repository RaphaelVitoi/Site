---
id: registro-2026-12-13-suite-amarela-e-rl-arcabouco-orca
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T12:50:00-03:00'
atualizado_em: '2026-12-13T12:50:00-03:00'
classes:
- codigo
- governanca
- ci
- medido
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-12-13'
caminhos:
- .agents/skills/fractal-delegation/SKILL.md
- .agents/skills/marionetista/SKILL.md
- data/orca_rl_ledger.jsonl
- docs/orca-arcabouco-registros.md
- docs/orca-team-links.md
- reports/AUDITORIA-2026-12-13-equipe-orca-e-evolucao-pmev.md
- reports/HANDOFF-2026-12-13-ondas-0-3-suite-amarela-orca-rl.md
- reports/agent-calibration/feedback-ledger.jsonl
- schemas/orca_handoff_contract.schema.json
- scripts/ops/orca_bridge.py
- scripts/ops/orca_rl.py
- tests/test_orca_rl.py
verificado:
- Suite Amarela isolada fora da Suite Verde (-m "not suite_amarela") e executada em
  serie no .husky/pre-push apos check-head; validada no push 46bcbe68 em 25.0s (1
  passed, 6 skipped esperados Rust/SIMD/Measure, 0 erros, 0 warnings, selo verde c1b89941
  preservado)
- 'tests/test_suite_verde.py: 50 passed in 2.65s cobrindo exclusao, serialidade da
  Suite Amarela e ordem do .husky/pre-push'
- 'RL persistente personalizado (orca_rl.py + data/orca_rl_ledger.jsonl com 5 eventos
  reais de 2026-12-13), devolutorio no contrato JSON e Arcabouco sob demanda propagados
  aos 8 bots (memory-audit --clean-caches: status=ok, warnings=0)'
nao_verificado:
- Carga concorrente H-KW-01..03 e compilacao local de nexus_core_rust / quantum_tensor_engine
  (6 testes skipped da Suite Amarela permanecem declarados como nao executados)
- Nova rodada RL/devolutorio/skills/relatorios ainda nao commitada/pushed aguardando
  ordem expressa do Tier 0
revisoes_de_ancora:
- registro: auditoria-2026-09-01-retrospectiva-prioridade-sessao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: auditoria-2026-09-02-curadoria-mcp-e-processos-residuais
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: auditoria-2026-09-02-retrospectiva-e-observacao-de-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: auditoria-2026-09-08-massa-de-fichas-fonte-nao-unica-e-desvio-de-foco
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: auditoria-2026-09-12-a-tarefa-que-ficou-em-aberto-e-a-memoria-de-curto-prazo
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: auditoria-2026-09-12-proveniencia-executavel-do-feedback
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: auditoria-2026-09-17-calibracao-do-padrao-linear-reativo
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: auditoria-2026-09-23-calibracao-terra-e-gate-cwv
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: auditoria-2026-09-25-calibracao-global-s1s2-proatividade-sistemica
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: auditoria-2026-10-13-calibracao-global-enxuta-gates-e-sincronizacao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: auditoria-2026-11-14-calibracao-zoom-out-e-meta-agencia
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-01-prioridade-pmev-continuacao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-02-curadoria-mcp-quarentena-e-roteamento-lazy
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-03-guarda-de-governanca-camada-anthropic-e-cobertura-cve
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-03-procedencia-de-solve-e-portao-de-reprodutibilidade
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-04-pmev-credenciais-e-submodulos
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-04-refinamento-sota-radar-telemetria-e-mcps-google
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-05-fechamento-do-ciclo-e-regua-do-jules
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-07-integracao-astra-e-calibracao-de-procedimento
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-07-orquestrador-free-tier-e-calibracao-9-0
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-10-raiz-versionada-e-o-portao-que-media-outra-pagina
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-12-reconciliacao-calibracao-e-proveniencia
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-14-estruturas-canonicas-e-estados-coerentes-de-hh
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-14-outliers-assinatura-e-leitura-do-relatorio-terra
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-17-interceptacao-da-reincidencia-e-uniao-da-evidencia
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-22-integracao-system1-llm-dashboard
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-23-auditoria-frontend-backend-e-laya
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-09-23-nucleo-mcp-curadoria-codex
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-10-20-harmonizacao-tier1-gemini-38
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-11-14-curadoria-nucleo-sandbox-e-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-11-14-evolucao-skill-impacto-e-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-11-28-dashboard-files-ecossistema-cloud
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-11-29-deps-calibracao-e-hub-files
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-12-01-fechamento-calibracao-root-mcp-gateway
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: handoff-2026-12-06-code-mode-e-turbo-2-11-14
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-02-adapters-ligado-ao-caminho-real-anthropic
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-02-correcao-de-escala-e-timestamp-no-ledger
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-03-nota-10-e-outlier-de-aceleracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-04-nota-9-5-e-analise-paralela-de-nos
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-05-saneamento-nexus-ollama-e-auto-diagnostico
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-08-o-padrao-de-desvio-de-foco
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-10-feedback-9-5-multimodal-sota
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-11-fechamento-automatico-do-dia-10-e-o-outlier-sem-sessao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-11-teoria-sota-e-saneamento-multimodal
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-12-preludio-o-instrumento-que-sabia-abrir-e-nao-fechar
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-17-spot-aula12-filtragem-e-indiferenca-nash
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-24-laya-multilingual-s1-integracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-09-25-teto-de-commits-e-push-obrigatorio
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-10-13-conclusao-4-trilhas-calibracao-rust-warmup-strata
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-11-15-blindagem-calibracao-presencial-tier0
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-11-15-calibracao-presencial-gemini4-c1-c8
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-12-06-fase5-pmev-v3-egraph-efe-portfolio
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-12-08-canal-direto-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
- registro: registro-2026-12-08-criterio-skill-metacognicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
- registro: registro-2026-12-08-emenda-e-tier1-orca
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - docs/orca-team-links.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md'', ''docs/orca-team-links.md'']
    sao aditivas e preservam todos os contratos anteriores.'
- registro: registro-2026-12-08-farol-guarda-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
- registro: registro-2026-12-08-reforco-calibrado
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
- registro: registro-2026-12-08-ritual-2330-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
- registro: registro-2026-12-08-skill-fractal-delegation
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
- registro: registro-2026-12-08-snapshot-saude-e-paralelismo
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
- registro: registro-2026-12-09-biblioteca-dimensoes
  caminhos:
  - .agents/skills/marionetista/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/marionetista/SKILL.md''] sao aditivas e preservam
    todos os contratos anteriores.'
- registro: registro-2026-12-09-orca-fechamento
  caminhos:
  - .agents/skills/marionetista/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/marionetista/SKILL.md''] sao aditivas e preservam
    todos os contratos anteriores.'
- registro: registro-2026-12-09-pos-handoff-sonar-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: registro-2026-12-12-governanca-frases-tier1
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
- registro: registro-2026-12-12-kunstwollen-onboarding
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
- registro: registro-2026-12-12-reconciliacao-arquitetura-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
- registro: registro-2026-12-12-reconciliacao-upgrade-equipe
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
- registro: registro-2026-12-13-disciplina-despacho-noturno-virtus
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - .agents/skills/marionetista/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md'', ''.agents/skills/marionetista/SKILL.md'']
    sao aditivas e preservam todos os contratos anteriores.'
- registro: registro-2026-12-13-estreia-cross-harness-roi-calibracao
  caminhos:
  - scripts/ops/orca_bridge.py
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''scripts/ops/orca_bridge.py''] sao aditivas e preservam todos
    os contratos anteriores.'
- registro: registro-2026-12-13-fio-mailbox-cross-cli-e-reasoning-max
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - schemas/orca_handoff_contract.schema.json
  - scripts/ops/orca_bridge.py
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md'', ''schemas/orca_handoff_contract.schema.json'',
    ''scripts/ops/orca_bridge.py''] sao aditivas e preservam todos os contratos anteriores.'
- registro: registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  caminhos:
  - scripts/ops/orca_bridge.py
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''scripts/ops/orca_bridge.py''] sao aditivas e preservam todos
    os contratos anteriores.'
- registro: registro-2026-12-13-orcamento-orca-1-4-309-chat-e-github
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - scripts/ops/orca_bridge.py
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md'', ''scripts/ops/orca_bridge.py'']
    sao aditivas e preservam todos os contratos anteriores.'
- registro: registro-2026-12-13-otimizacao-harness-orca-subagentes
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - scripts/ops/orca_bridge.py
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md'', ''scripts/ops/orca_bridge.py'']
    sao aditivas e preservam todos os contratos anteriores.'
- registro: registro-2026-12-13-upgrade-equipe-orca-5-pontos
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - schemas/orca_handoff_contract.schema.json
  - scripts/ops/orca_bridge.py
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md'', ''schemas/orca_handoff_contract.schema.json'',
    ''scripts/ops/orca_bridge.py''] sao aditivas e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-09-02
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-11-14
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-11-15
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-11-16
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-11-17
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-11-21
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-11-24
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-11-25
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-11-26
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-11-27
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-11-28
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-12-01
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-12-02
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-12-05
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-12-06
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-12-07
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-12-08
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-12-09
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-12-10
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-12-11
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: agent-calibration-daily-2026-12-12
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl''] sao aditivas
    e preservam todos os contratos anteriores.'
- registro: dossie-calibracao-pos-seq107-2026-12-13
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  - scripts/ops/orca_bridge.py
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''reports/agent-calibration/feedback-ledger.jsonl'', ''scripts/ops/orca_bridge.py'']
    sao aditivas e preservam todos os contratos anteriores.'
- registro: registro-2026-12-12-blueprint-equipe-orca-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
- registro: registro-2026-12-12-relatorio-arquitetura-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente apos adicao RL/Devolutorio/Arcabouco/Relatorios (2026-12-13):
    alteracoes em [''.agents/skills/fractal-delegation/SKILL.md''] sao aditivas e
    preservam todos os contratos anteriores.'
---
# Registro Oficial: Suite Amarela no Pre-Push, RL Persistente e Arcabouco Orca

## 1. Suite Amarela (Isolamento Pos-Suite Verde no `.husky/pre-push`)

1. **Motivacao:** evitar reruns completos da Suite Verde (`-n 6 --dist loadfile`) por sensibilidade a jitter paralelo de CPU no teste acoplado de latencia Z3 ou pelos 6 testes condicionais a binarios Rust/SIMD nao compilados e perfil Chrome Measure `:9226`.
2. **Testes migrados para `@pytest.mark.suite_amarela` (7 testes):**
   - `tests/control_plane/test_z3_gate.py::test_z3_gate_coupled_solve_latency_p95_under_50ms` (executado e aprovado em serie)
   - `tests/test_arbitrator.py::test_rust_core_available` (`skipped`: `nexus_core_rust` nao compilado)
   - `tests/test_arbitrator.py::test_nexus_core_rust_direct_execution` (`skipped`: `nexus_core_rust` nao compilado)
   - `tests/test_cwv_gate_amostragem_ttfb.py::test_mediana_e_exata_e_todas_as_amostras_sao_publicadas` (`skipped`: perfil `:9226` ausente)
   - `tests/test_tensor_engine.py::test_perspective_simd_isometry` (`skipped`: `quantum_tensor_engine` nao compilado)
   - `tests/test_tensor_engine.py::test_icm_distortion_simd_isometry` (`skipped`: `quantum_tensor_engine` nao compilado)
   - `tests/test_tensor_engine.py::test_avx512_wide_lane_isometry` (`skipped`: `quantum_tensor_engine` nao compilado)
3. **Contrato CI implementado em `pyproject.toml`, `scripts/ops/suite_verde.py` e `.husky/pre-push`:**
   - Suite Verde exclui `-m "not suite_amarela"` por padrao em `rodar_suite` e `rodar_bucket_core`, selando `.git/sota-suite-verde` no `pre-commit` (`70.68%` cobertura, `0` erros, `0` skipped no commit `46bcbe68`).
   - `.husky/pre-push` executa `git lfs pre-push "$@"`, `suite_verde.py check-head` e em seguida `suite_verde.py amarela` em serie (`-p no:xdist --no-cov -m suite_amarela`, cache em `buckets.amarela`); falha da Suite Amarela nao apaga `.git/sota-suite-verde`.

## 2. Sistema de RL Persistente, Devolutorio e Arcabouco Sob Demanda (Equipe Orca Tier 1.5)

1. **Aprendizado por Reforco Persistente (`scripts/ops/orca_rl.py` + `data/orca_rl_ledger.jsonl`):**
   - Pesos personalizados por papel somando `1.0` (`Ars`, `Sentinela`, `Argus`, `Artifex`, `Kunstwollen`, `Aeris`, `Virtus`, `Fio` -> pasta `tinsel`), recompensa proporcional `[-1.0, +1.0]`, EMA (`alpha=0.30`) e escalonamento automatico (`3x` -> `Virtus`, `6x` -> `Tier 1 23:30`), agnostico ao `origin_conductor` em comando.
   - Semeado exclusivamente com os `5` eventos reais medidos em `2026-12-13` e espelhado para `C:\Users\rapha\.orca\bots\*\memory\rl-profile.md` nos `8` bots via `orca_bridge.py rl-sync`.
2. **Devolutorio Obrigatorio e Fix de Parser (`schemas/orca_handoff_contract.schema.json` + `scripts/ops/orca_bridge.py`):**
   - Adicionado `$defs.devolutorio` (`aprendizado`, `ajuste_sugerido`, `propagacao_memoria`, `gatilhos_arcabouco`), corrigido `_FENCED_JSON_RE` (`\{.*?\}`) para suportar JSON aninhado e expostos `rl-record`, `rl-status`, `rl-sync`, `registry-query` e `--require-devolutorio`.
3. **Arcabouco Oficial Sob Demanda & Skills:**
   - Oficializado `docs/orca-arcabouco-registros.md` (carregado apenas sob arbitragem, demanda, palavra-chave ou pesquisa), propagado aos `8` bots em `C:\Users\rapha\.orca\bots\*` (`SOUL.md`, `arcabouco-orca.md`, `rl-profile.md`, linha `<= 240` chars em `MEMORY.md` preservando `· from:`), e atualizadas `fractal-delegation`, `marionetista` e `orchestration`.
