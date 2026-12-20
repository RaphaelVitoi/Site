---
id: registro-2026-12-20-helium-verificado-impacto-v2-e-matriz-fastops
tipo: registro
escopo: Promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md, reativacao v2 avaliar_impacto_sessao.py e
  matriz comparativa FastOps (Helium minimal vs 3.5-flash-lite low vs 3.8-flash low)
ecossistema: multiprojeto
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T10:25:00-03:00'
atualizado_em: '2026-12-20T10:25:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- CLAUDE.md
- .agents/skills/session-impact-evaluator/SKILL.md
- archive/nexus_v8/.claude/agent-memory/implementor/MEMORY.md
- llm/model_registry.py
- scripts/ops/avaliar_impacto_sessao.py
- tests/test_avaliar_impacto_sessao.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 78d3524e8232468b0305bfe38d1e38dc869259cb
  session_id: f027b25e-e25a-47c8-ae2f-f94b8f3c8012
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-12-20
verificado:
- 'llm/model_registry.py: gemini-4-helium promovido para VerificationStatus.VERIFICADO (Standard $1.50/$7.50, Batch/Flex $0.75/$3.75,
  Cache Read $0.075/$0.0375, thinking_level minimal/low/medium/high/xhigh, AA v5.1 Xhigh 55)'
- 'archive/nexus_v8/.claude/agent-memory/implementor/MEMORY.md: arquivamento reversivel via git mv (0 consumidores em tests/,
  scripts/, core/, engine/)'
- scripts/ops/avaliar_impacto_sessao.py (v2) + tests/test_avaliar_impacto_sessao.py + .agents/skills/session-impact-evaluator/SKILL.md
  + CLAUDE.md §9.3 sincronizados; archive/nexus_v8/scripts/ops/avaliar_impacto_sessao.py preservado
- 'ruff format --check e ruff check: 0 erros em llm/model_registry.py, scripts/ops/avaliar_impacto_sessao.py e tests/test_avaliar_impacto_sessao.py'
- 'pytest Site: 11 passed (test_model_catalog.py, test_avaliar_impacto_sessao.py, test_s1_mesh_universal.py::test_avaliar_impacto_sessao_benchmark_regime)
  e 2 passed apos correcao ISO --since (0 Erros, 0 Warnings)'
- 'pytest raiz: tests/test_limites_de_contexto.py 6 passed apos reancorar Site/CLAUDE.md (37692 -> 37727 chars)'
- 'avaliar_impacto_sessao.py --horas 24 --markdown executado ao vivo: Postura ESTAVEL, 12 commits, 88 arq (+5636/-10550),
  0 sinais graves/info, 0 pendencias abertas/vencidas'
- Matriz comparativa FastOps 3 vias verificada (Helium minimal vs 3.5-flash-lite low vs 3.8-flash low) contra llm/model_registry.py
  e benchmarks publicos Artificial Analysis / Google docs
nao_verificado:
- Indice local do MCP gemini-api-docs ainda nao contem pagina dedicada para gemini-4-helium (verificacao ancorada em OpenRouter
  / Artificial Analysis v5.1 em 2026-12-20)
- CI remoto pos-push nos dois repositorios
pendencias: []
pendencias_resolvidas: []
revisoes_de_ancora:
- registro: auditoria-2026-09-03-trabalho-do-gemini-3-8-flash
  caminhos:
  - CLAUDE.md
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: auditoria-2026-09-07-preludio-jules-astra-e-correcao-da-delegacao
  caminhos:
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  caminhos:
  - CLAUDE.md
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: auditoria-2026-09-12-proveniencia-executavel-do-feedback
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: auditoria-2026-09-22-paridade-config-identidade
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: auditoria-2026-09-24-mcp-gateway-compartilhado-e-persistencia
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: auditoria-2026-10-08-integralidade-backend
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: auditoria-2026-12-02-documentos-canonicos
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: auditoria-2026-12-13-trilogia-tier1-e-realocacao-devin-1b
  caminhos:
  - CLAUDE.md
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: checkpoint-2026-06-14-infrastructure-hardening
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-09-12-reconciliacao-calibracao-e-proveniencia
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-09-22-integracao-system1-llm-dashboard
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-09-22-paridade-config-identidade
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-09-25-governanca-pools-openrouter-e-impacto
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  - CLAUDE.md
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-10-20-harmonizacao-tier1-gemini-38
  caminhos:
  - CLAUDE.md
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-11-14-evolucao-skill-impacto-e-calibracao
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - CLAUDE.md
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
  caminhos:
  - CLAUDE.md
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-12-01-cosmovisao-modus-operandi-skills-hygiene
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-12-09-biblioteca-formato
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: handoff-2026-12-17-fleuma-casa-nod-e-pulso
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-02-correcao-de-escala-e-timestamp-no-ledger
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-02-portao-de-calibracao-por-sessao
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-03-triade-fronteira-chico-e-concorrencia
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-05-regua-para-agente-autonomo-de-nuvem
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-07-delegacao-gemini-flash-lite-cinco-itens
  caminhos:
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-07-integracao-gpt6-astra-e-retirada-do-fable
  caminhos:
  - CLAUDE.md
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
  caminhos:
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-08-arbitragem-soberana-sobre-a-lei-de-concorrencia
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-08-ruff-format-e-o-ci-vermelho
  caminhos:
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-09-saneamento-medicao-datada-identificacao-agentes
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-12-preludio-o-instrumento-que-sabia-abrir-e-nao-fechar
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
  caminhos:
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-22-skill-handoff-e-calibracao
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-24-mcp-gateway-compartilhado-e-persistencia
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  - CLAUDE.md
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-25-skill-avaliacao-impacto-sessao
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  - CLAUDE.md
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-25-soberania-commit-push-e-staging-perpetuo
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-09-25-teto-de-commits-e-push-obrigatorio
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - CLAUDE.md
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-03-sincronizacao-e-correcao-frontmatter-skills-sota
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-12-anatomia-assinatura-5-campos
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-12-governanca-identidades-e-assinaturas
  caminhos:
  - CLAUDE.md
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-12-pool-multimodal-e-refactors-sonar
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-12-preferencia-devin-e-data-governanca
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
  caminhos:
  - CLAUDE.md
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-14-evolucao-skill-impacto-sessao
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-14-regua-graduada-familia-gemini-tier1
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-15-blindagem-calibracao-presencial-tier0
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
  caminhos:
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-17-arbitragem-soberana-bypass-portao
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-17-auto-configuracao-harness-devin-swe2
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-17-fase-4-governanca-estrutural-sota
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  caminhos:
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-05-calibracao-skills-sota
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-07-recomendacoes-fechamento-e-impacto-avancado
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-07-sonarlint-12achados-deps
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-08-emenda-e-tier1-orca
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-08-handoff-canonico
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-08-relatorio-equipe-orca
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-08-review-findings-avaliador
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-08-sonar-s1940-bundle-analyzer-16-5-1
  caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-13-devin-tier1b-e-trilogia-fronteira
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-13-trilogia-sessao-e-calibracao-seq114
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-13-trilogia-tier1-denso-e-refinamentos
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-15-deps-md032-reconciliacao
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-16-auditoria-canonicos-cosmovisao-modus-claude
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-16-claude-coletivos
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-16-claude-piramide-tier7
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-16-claude-refino-entropia
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-16-migracao-gemini-decision-2
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-16-reconciliacao-ancoras-fleuma
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-17-elevacao-insumo-consumo-e-reconciliacao
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-17-fleuma-casa-nod-e-pulso
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-17-retomada-fleuma-e-arbitragem-orca
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: registro-2026-12-20-helium-record-gate-deps-cwv-verde
  caminhos:
  - CLAUDE.md
  - llm/model_registry.py
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: relatorio-2026-06-16-auditoria-e-harmonizacao-v8-gold
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: validacao-2026-09-12-a-grade-que-nao-cabia-e-o-aviso-que-virou-bloqueio
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
- registro: taxonomia-canonica-de-documentacao-e-relatorios
  caminhos:
  - CLAUDE.md
  parecer: Caminho ancora alterado de forma aditiva em 2026-12-20 (promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md,
    reativacao v2 avaliar_impacto_sessao.py e matriz FastOps); contratos preservados e verificados.
---

# Registro Oficial — Gemini 4 Helium Verificado, Avaliador de Impacto v2 e Matriz FastOps (3 vias)

**Veredito:** `gemini-4-helium` promovido para `VERIFICADO`, memória legada de `@implementor` arquivada reversivelmente, `avaliar_impacto_sessao.py` (v2) reativado e validado ao vivo, e estratégia FastOps em 3 vias formalizada com aprovação do Tier 0. **Trilogia Tier 1:** `Prelúdio ✓ | Interlúdio ✓ | Handoff ✓`.

---

## 1. Matriz Comparativa FastOps (3 vias)

| Dimensão | `gemini-3.5-flash-lite` (`low`) | `gemini-3.8-flash` (`low`) | `gemini-4-helium` (`minimal`) |
| :--- | :--- | :--- | :--- |
| **Default no Registry** | `low` (`llm/model_registry.py`) | `high` (selecionável em `low`) | `high` (suporta `minimal`..`xhigh`) |
| **Preço Standard (1M in / out)** | **$0.30 / $2.50** | $0.75 / $3.75 até `2026-12-31` (**$1.50 / $7.50 em `2027-01-01`**) | $1.50 / $7.50 |
| **Preço Batch/Flex (1M in / out)** | **$0.15 / $1.25** | $0.375 / $1.875 → $0.75 / $3.75 (cliff) | $0.75 / $3.75 |
| **Cache Read / Prefix Mínimo** | Sem cache implícito listado | Cache implícito (mín. `4096` tok) | Cache Read $0.075 Std / $0.0375 Batch (mín. `4096` tok) |
| **Velocidade / Latência** | **~329–350 tok/s** (picos >400 tok/s) | **TTFT ~3,22 s** em `low` (vs 8,30 s `medium` e >17,70 s `high`) | ~251–262 tok/s; sub-10s leve / mediana 0,8 min multi-step `minimal` |
| **Inteligência / Benchmarks** | SWE-Bench Pro `54.2%`, GPQA `83.8%` | **AA Intelligence Index `52`** em `low` (~58% mais barato/tarefa vs `high`: $0.24 vs $0.58) | AA v5.1 Xhigh `55` (vs Hydrogen `54.0`); >40% menos tokens de saída vs Hydrogen |
| **Estado / Pool API** | `stateless`; **2.000 RPD** medidos (`120/120` ok) | `stateful` (`thought_signature`) | `stateful` (`thought_signature`); sem RPD free equivalente no pool |
| **Veredito `+ROI`** | **Manter** na borda de alto volume/PAYG | **Melhor `+ROI` PAYG intermediário até `2026-12-31`** | **Vence em `FLAT_FEE` (Antigravity) e substitui `3.8-flash` em `2027-01-01`** |

### Síntese de Decisão Aprovada (Tier 0)
1. **Manter `gemini-3.5-flash-lite` (`minimal`/`low`)** como camada econômica de borda e alto volume (`PAYG`/pool de chaves): triagem S1, parsing JSON, RAG, tradução, voz, autocomplete, health-check e pseudo-labeling. `gemini-4-helium` em `minimal` custa **5× mais na entrada e 3× mais na saída** sem ganho proporcional de economia em single-turn curto.
2. **Manter `gemini-3.8-flash` (`low`)** como faixa intermediária `PAYG` até **`2026-12-31`**: entrega AA Index `52` com TTFT `~3,22 s` e preço promocional `$0.75/$3.75` (~58% abaixo de `high` por tarefa).
3. **Executar migração planejada `gemini-3.8-flash → gemini-4-helium` em `2027-01-01`**: com o *price cliff* do `3.8-flash` para `$1.50/$7.50`, ambos empatam em tabela e o Helium passa a entregar maior geração cognitiva, `minimal`..`xhigh` e `20%–30%` menor custo real em menos turnos. Sob assinatura (`Faixa.FLAT_FEE`, Antigravity), Helium já é preferencial para FastOpps agênticas e execução no Orchestrator.

---

## 2. Entregas Consolidadas nesta Rodada

- **`llm/model_registry.py`:** `gemini-4-helium` promovido de `NAO_VERIFICADO` para `VERIFICADO`; validador de `thinking_level='xhigh'` e nota `google.gemini_4_verified_2026_11` atualizados (com `minimal` anotado para Helium).
- **Arquivamento reversível:** `.claude/agent-memory/implementor/MEMORY.md` movido via `git mv` para `archive/nexus_v8/.claude/agent-memory/implementor/MEMORY.md` (zero consumidores ativos; diretório vazio removido).
- **`scripts/ops/avaliar_impacto_sessao.py` (v2):** reativado em versão modular livre de imports mortos do legado Nexus v8 (arquivo histórico preservado em `archive/nexus_v8/scripts/ops/avaliar_impacto_sessao.py` para `tests/test_s1_mesh_universal.py`). Bug real corrigido na execução ao vivo: `--since` migrado de hora fracionária (`24.0 hours ago`) para timestamp ISO.
- **Testes e governança:** `tests/test_avaliar_impacto_sessao.py`, `.agents/skills/session-impact-evaluator/SKILL.md`, `CLAUDE.md` (§9.3) e âncora de tamanho na raiz (`../nucleo/limites_de_contexto.json`: `37692 → 37727` chars).

---

## 3. Tabela Viva do Avaliador v2 (`avaliar_impacto_sessao.py --horas 24 --markdown`)

_Gerado em 2026-12-20T13:15:19+00:00 (janela Git: 24h), postura **ESTAVEL**._

| Eixo | Valor | Proveniencia |
| :--- | :--- | :--- |
| Entregas Git (24h) | 12 commits, 88 arq (+5636/-10550), dirty=6 | `[Git]` |
| Branch / HEAD | `master` @ `78d3524e` | `[Git]` |
| Saude da Malha | 0 graves, 0 info | `[Medido]` |
| Pendencias Corpus | 0 abertas, 0 vencidas (delta: n/d) | `[Medido]` |
| Calibracao / Ledger | 117 registros (seq 116, nota 10); daily=2026-12-20, faltam=3 | `[Medido]` |
| TimesFM Forecast | INSUFFICIENT_HISTORY | `[Medido]` |
| CWV / A11y | LCP 249.564999999478 ms \| CLS 0.00192282491658593 \| TTFB 84.644999999553 ms \| AXE 0/1 | `[Medido]` |
| Suite Verde | `f5ea37ac (2026-12-20T10:02:53-03:00)` | `[Medido]` |
| Identidades Canonicas | 25 | `[Medido]` |
| Memoria Local | diario=8 md, agent-memory=25 md | `[Medido]` |

---

## 4. Ressalvas Declaradas

- O índice local do MCP `gemini-api-docs` ainda não possui página dedicada para `gemini-4-helium`; a verificação tarifária/benchmark ancora em OpenRouter e Artificial Analysis v5.1 (`2026-12-20`).
- CI remoto pós-push nos dois repositórios permanece não verificado neste registro pré-push.
