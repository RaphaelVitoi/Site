---
id: auditoria-2026-12-02-governanca-referencias-e-reconciliacao-de-ancoras
tipo: auditoria
escopo: "Site -- documentos de referencia e governanca; revisao de ancoras dos registros historicos"
autor: "DeepSeek V4.1 Flash Free <noreply@deepseek.com>"
criado_em: "2026-12-02T08:11:48-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - auditoria
caminhos: []
verificado:
  - "Leitura integral de CLAUDE.md, .hermes.md, AGENTS.md, governance/KERNEL.md, governance/environment.md, governance/autonomy.yaml, docs/INDEX.md, docs/GOVERNANCA_PIRAMIDAL_SOTA.md, docs/document_manifest.json e dos arquivos de .claude/GOVERNANCA listados no corpo."
  - "Indice de registros por scripts/ops/record_index.py -- 799 registros, 731 VIGENTE, 42 SUSPEITO, 26 OBSOLETO e 33 sem frontmatter."
  - "Cruzamento das ancoras -- 70 registros VIGENTE declaram caminho tocado por este commit; os 5 registros OBSOLETO ancorados nos tres ponteiros nao bloqueiam."
  - "Conferencia de que os 20 caminhos de docs/document_manifest.json existem no disco."
  - "Conferencia dos tetos -- CLAUDE.md 29.634 B, AGENTS.md 1.915 B, .hermes.md 7.894 B."
  - "Conferencia das tags Ollama contra data/ollama_models.json e do cabecalho de cinco colunas da matriz em docs/GOVERNANCA_PIRAMIDAL_SOTA.md."
  - "Conferencia do MODUS_OPERANDI apos a inclusao de OpenCode no §1.5 -- na raiz multiprojeto, sync_rules_ssot.py --verificar OK e a suite de regras SSOT aprovada (5 testes)."
nao_verificado:
  - "Merito historico de cada um dos 70 registros ancorados; a revisao e de ancora, nao de conteudo."
  - "Runtime de governance/autonomy.yaml, decidido por KERNEL.md como nao aplicado; nenhum teste de comportamento foi executado."
  - "MCPs, pools de chaves, calibracao e suites fora do escopo documental desta auditoria."
revisoes_de_ancora:
  - registro: "agent-calibration-daily-2026-11-21"
    caminhos: ["AGENTS.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara AGENTS.md, reports/agent-calibration/daily/2026-11-21.json, reports/agent-calibration/daily/2026-11-21.md, reports/agent-calibration/feedback-ledger.jsonl; este commit toca AGENTS.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "auditoria-2026-09-03-trabalho-do-gemini-3-8-flash"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, GEMINI.md, data/agents_manifest.json, data/ollama_models.json, data/routing_map.json, data/system_config.json, engine/gemma_server.py, llm/model_registry.py, llm/routing_policy.py, scripts/ops/New-AgentCalibrationDailyEvidence.ps1, scripts/ops/Register-AgentCalibrationFeedback.ps1, scripts/utils/invoke_full_backup.ps1, tests/test_gemma_server_sota.py, tests/test_routing_policy.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §3, §7, §9; nao encontrados: §6.4, §8.3. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "auditoria-2026-09-07-preludio-jules-astra-e-correcao-da-delegacao"
    caminhos: ["AGENTS.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara AGENTS.md, llm/model_registry.py, tests/test_gpt6_astra.py, tests/test_model_registry.py; este commit toca AGENTS.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §3, §4, §5, §7, §9, §10; nao encontrados: §6.1, §6.2, §6.4, §8.3, §10.2, §10.3.2, §10.6. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .github/workflows/sota-ci.yml, .husky/pre-push, CLAUDE.md, llm/model_registry.py, patches/skills/README.md, reports/AUDITORIA-2026-09-12-proveniencia-executavel-do-feedback.md, reports/HANDOFF-2026-09-11-o-alvo-declarado-e-o-objeto-que-o-github-ainda-serve.md, reports/HANDOFF-2026-09-12-reconciliacao-calibracao-e-proveniencia.md, reports/agent-calibration/feedback-ledger.jsonl, reports/agent-calibration/outlier-evidence-ledger.jsonl, scripts/ops/AgentCalibrationProvenance.ps1, scripts/ops/record_gate.py, scripts/ops/suite_verde.py, tests/test_agent_calibration_provenance.py, tests/test_backend_hardening.py, tests/test_patches_skills.py, tests/test_record_index.py, tests/test_suite_verde.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §1, §3, §4, §7; nao encontrados: §2.4, §3.1, §6.1, §6.2, §8.3, §9.2, §10.1, §10.3, §10.6. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "auditoria-2026-09-12-proveniencia-executavel-do-feedback"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, reports/agent-calibration/feedback-ledger.jsonl, scripts/ops/AgentCalibrationProvenance.ps1, scripts/ops/New-AgentCalibrationDailyEvidence.ps1, scripts/ops/Record-AgentCalibration.ps1, scripts/ops/Register-AgentCalibrationFeedback.ps1, tests/test_agent_calibration_feedback.py, tests/test_agent_calibration_provenance.py, tests/test_calibracao_fechamento_do_ciclo.py, tests/test_calibracao_portao_por_sessao.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "auditoria-2026-09-22-paridade-config-identidade"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .agents/skills/google-jules-cloud/SKILL.md, .agents/skills/google-stitch-design/SKILL.md, .vscode/extensions.json, .vscode/settings.json, CLAUDE.md, data/agent_identities.json, database/lab_manager.py, reports/integrations/JULES_REPORT.md, scripts/ops/sync_jules_report.py, tests/test_sync_jules_redacao.py, tests/test_vscode_editor_config.py; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "auditoria-2026-09-24-mcp-gateway-compartilhado-e-persistencia"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, nucleo/nucleo_compartilhado.json, scripts/ops/Repair-SharedMcpGateway.ps1, scripts/ops/Start-SharedMcpGateway.ps1, scripts/ops/sincronizar_nucleo.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "auditoria-2026-11-09-governanca-contexto-memoria-routing-cosmovisao"
    caminhos: [".hermes.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/ARQUITETURA/HOLOGRAPHIC_ROUTING_PROTOCOL.md, .claude/ARQUITETURA/HYBRID_BRAIN_ARCHITECTURE.md, .claude/GOVERNANCA/COHERENCE_MANIFEST.md, .claude/GOVERNANCA/COSMOVISAO.md, .claude/project-context.md, .hermes.md, memory/notepad_active.md, memory/project/project_site_identity.md, reports/AUDITORIA-2026-11-09-governanca-contexto-memoria-routing-cosmovisao.md, task_log.md; este commit toca .hermes.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento"
    caminhos: ["CLAUDE.md", "docs/INDEX.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .agents/skills.json, .agents/skills/key-pool-audit/SKILL.md, .agents/skills/key-pool-audit/scripts/Audit-KeyPools.ps1, .agents/skills/key-pool-audit/scripts/render_key_audit.py, .claude/agents/securitychief.md, CLAUDE.md, api/v1/handlers.py, api/v1/server.py, cli/commands.py, data/agents_manifest.json, database/queue_manager.py, do.ps1, docs/INDEX.md, docs/POOLS-DE-CHAVES.md, docs/SCRIPTS_E_COMANDOS_DASHBOARD.md, engine/llm_api.py, frontend/src/app/(user)/dashboard/page.tsx, frontend/src/app/api/sota/key-pools/route.ts, frontend/src/app/api/sota/nexus-mesh/route.ts, frontend/src/components/analytics/NexusKeyPoolsPanel.test.tsx, frontend/src/components/analytics/NexusKeyPoolsPanel.tsx, llm/budget.py, llm/key_observatory.py, llm/ollama_cloud.py, llm/openrouter_pool.py, llm/orchestrator.py, llm/providers.py, reports/AUDITORIA-2026-11-18-pools-chaves-observatorio-e-roteamento.md, reports/HANDOFF-2026-11-18-observatorio-chaves-roteamento-e-calibracao.md, reports/agent-calibration/feedback-ledger.jsonl, scripts/ops/Set-OpenRouterKeyPools.ps1, scripts/setup/Setup-NexusProfile.ps1, tests/test_governanca_skills.py, tests/test_openrouter_pools.py; este commit toca CLAUDE.md, docs/INDEX.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; correcao da tabela Markdown do indice (pipes duplicados), sem alterar o destino dos links. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "checkpoint-2026-06-14-infrastructure-hardening"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, MODUS_OPERANDI.md; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-09-12-reconciliacao-calibracao-e-proveniencia"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, reports/AUDITORIA-2026-09-12-proveniencia-executavel-do-feedback.md, reports/agent-calibration/feedback-ledger.jsonl, reports/agent-calibration/outlier-evidence-ledger.jsonl, scripts/ops/AgentCalibrationProvenance.ps1, scripts/ops/New-AgentCalibrationDailyEvidence.ps1, scripts/ops/Record-AgentCalibration.ps1, scripts/ops/Register-AgentCalibrationFeedback.ps1, tests/test_agent_calibration_feedback.py, tests/test_agent_calibration_provenance.py, tests/test_calibracao_fechamento_do_ciclo.py, tests/test_calibracao_portao_por_sessao.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-09-22-integracao-system1-llm-dashboard"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, api/v1/handlers.py, data/agent_identities.json, database/queue_manager.py, engine/gemma_server.py, engine/llm_api.py, frontend/src/app/(user)/dashboard/page.tsx, frontend/src/app/api/v1/rag/route.test.ts, frontend/src/app/api/v1/rag/route.ts, frontend/src/app/api/vitoi/tasks/result/route.ts, frontend/src/app/api/vitoi/tasks/route.ts, frontend/src/components/analytics/NexusOperationsPanel.test.tsx, frontend/src/components/analytics/NexusOperationsPanel.tsx, frontend/src/lib/server/operator-gateway.test.ts, frontend/src/lib/server/operator-gateway.ts, llm/anthropic.py, llm/free_router.py, llm/gemini.py, llm/gemma_local.py, llm/laya_bridge.py, llm/openrouter.py, llm/orchestrator.py, reports/HANDOFF-2026-09-22-integracao-system1-llm-dashboard.md, reports/agent-calibration/feedback-ledger.jsonl, scripts/ops/AgentCalibrationProvenance.ps1, scripts/ops/Invoke-AgentCalibrationQuantitativeSupport.ps1, tests/test_agent_calibration_provenance.py, tests/test_backend_hardening.py, tests/test_free_router_concurrency.py, tests/test_laya_bridge.py, tests/test_laya_s1_routing.py, tests/test_record_index.py, tests/test_timesfm_agent_calibration.py; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-09-22-paridade-config-identidade"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .agents/skills/google-jules-cloud/SKILL.md, .agents/skills/google-stitch-design/SKILL.md, .vscode/extensions.json, .vscode/settings.json, CLAUDE.md, data/agent_identities.json, reports/AUDITORIA-2026-09-22-paridade-config-identidade.md, reports/HANDOFF-2026-09-22-paridade-config-identidade.md, reports/integrations/JULES_REPORT.md, scripts/ops/sync_jules_report.py; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-09-25-governanca-pools-openrouter-e-impacto"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .agents/skills/session-impact-evaluator/SKILL.md, .agents/skills/site-session-handoff/SKILL.md, CLAUDE.md, reports/HANDOFF-2026-09-25-governanca-pools-openrouter-e-impacto.md, scripts/ops/avaliar_impacto_sessao.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, data/agent_identities.json, frontend/src/app/globals.css, frontend/src/components/ui/layout/ShareButtons.tsx, reports/AUDITORIA-2026-09-29-elo-de-autonomia-entre-politica-e-runtime.md, reports/HANDOFF-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor.md, scripts/ops/AgentCalibrationProvenance.ps1, tests/matriz_frontend.py, tests/test_classes_de_cor_nao_emitidas.py, tests/test_contraste_superficie.py, tests/test_ordem_headings.py, tests/test_paleta_paralela_contraste.py; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. Citacoes medidas -- no Site: §3, §7. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-10-20-harmonizacao-tier1-gemini-38"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, llm/adapters.py, llm/free_router.py, llm/model_registry.py, llm/routing.py, llm/routing_policy.py, reports/REGISTRO-2026-10-20-elevacao-tier1-gemini-argon-claude-5-5-e-gpt-6-0.md, reports/agent-calibration/feedback-ledger.jsonl; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, data/agent_identities.json, reports/HANDOFF-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao.md, reports/agent-calibration/feedback-ledger.jsonl, tests/test_worker_startup_shutdown.py, worker/loop.py; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao"
    caminhos: ["CLAUDE.md", "docs/INDEX.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .agents/skills.json, .agents/skills/key-pool-audit/SKILL.md, .agents/skills/key-pool-audit/scripts/Audit-KeyPools.ps1, .agents/skills/key-pool-audit/scripts/render_key_audit.py, .claude/agents/securitychief.md, CLAUDE.md, api/v1/handlers.py, api/v1/server.py, cli/commands.py, data/agents_manifest.json, database/queue_manager.py, do.ps1, docs/INDEX.md, docs/POOLS-DE-CHAVES.md, docs/SCRIPTS_E_COMANDOS_DASHBOARD.md, engine/llm_api.py, frontend/src/app/(user)/dashboard/page.tsx, frontend/src/app/api/sota/key-pools/route.ts, frontend/src/app/api/sota/nexus-mesh/route.ts, frontend/src/components/analytics/NexusKeyPoolsPanel.test.tsx, frontend/src/components/analytics/NexusKeyPoolsPanel.tsx, llm/budget.py, llm/key_observatory.py, llm/ollama_cloud.py, llm/openrouter_pool.py, llm/orchestrator.py, llm/providers.py, reports/AUDITORIA-2026-11-18-pools-chaves-observatorio-e-roteamento.md, reports/HANDOFF-2026-11-18-observatorio-chaves-roteamento-e-calibracao.md, reports/agent-calibration/feedback-ledger.jsonl, scripts/ops/Set-OpenRouterKeyPools.ps1, scripts/setup/Setup-NexusProfile.ps1, tests/test_governanca_skills.py, tests/test_openrouter_pools.py; este commit toca CLAUDE.md, docs/INDEX.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; correcao da tabela Markdown do indice (pipes duplicados), sem alterar o destino dos links. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos: ["CLAUDE.md", "data/agent_identities.json", "data/model_catalog.json", "docs/GOVERNANCA_PIRAMIDAL_SOTA.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .agents/skills/google-jules-cloud/SKILL.md, .claude/agent-memory/bolt/MEMORY.md, .claude/project-context.md, CLAUDE.md, api/v1/handler_support.py, api/v1/middleware.py, core/runtime.py, data/agent_identities.json, data/model_catalog.json, data/routing_map.json, data/system_config.json, database/queue_manager.py, docs/GOVERNANCA_PIRAMIDAL_SOTA.md, engine/canonical_poker_theory.py, engine/gemma_server.py, frontend/knip.json, frontend/package.json, frontend/src/app/(user)/dashboard/files/page.tsx, llm/adapters.py, llm/model_registry.py, llm/routing_policy.py, main.py, memory_rag.py, package-lock.json, package.json, pyproject.toml, reports/HANDOFF-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao.md, reports/REGISTRO-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao.md, reports/agent-calibration/daily/2026-11-20.json, reports/agent-calibration/feedback-ledger.jsonl, requirements.txt, scripts/ops/AgentCalibrationProvenance.ps1, scripts/ops/autopoietic_daily_cycle.py, tests/test_adapters_gemini_http.py, tests/test_agent_calibration_provenance.py, tests/test_gemini_pool.py, tests/test_model_registry.py, tests/test_sota_deps_roi_2026_11.py, tools/hybrid_router/app.py, utils/event_loop.py, uv.lock; este commit toca CLAUDE.md, data/agent_identities.json, data/model_catalog.json, docs/GOVERNANCA_PIRAMIDAL_SOTA.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes; correcao de formatacao da matriz piramidal e da tag Ollama medida, sem remover secao. Citacoes medidas -- no Site: §0, §1, §2; nao encontrados: §4.5. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos: ["AGENTS.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/agent-memory/chico/MEMORY.md, AGENTS.md, llm/laya_bridge.py, pyproject.toml, reports/HANDOFF-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101.md, reports/REGISTRO-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101.md, reports/agent-calibration/daily/2026-11-21.json, reports/agent-calibration/daily/2026-11-21.md, requirements.txt, scripts/routines/vitoi_watcher.py, tests/test_sota_deps_roi_2026_11.py, uv.lock; este commit toca AGENTS.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- nao encontrados: §8.3. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351"
    caminhos: ["CLAUDE.md", "data/agent_identities.json", "data/model_catalog.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/project-context.md, .github/copilot-instructions.md, .vscode/settings.json, CLAUDE.md, Site.code-workspace, core/subagents_mesh.py, data/agent_identities.json, data/engine_capabilities.json, data/model_catalog.json, data/ollama_models.json, docs/ARQUITETURA_PADRAO_OURO_SOTA_2026.md, engine/sota_triad_mesh.py, engine/stitch_bridge.py, llm/adapters.py, llm/antigravity_sdk_bridge.py, llm/gemini.py, llm/gemini_decisions.py, llm/laya_bridge.py, llm/local_llama_client.py, llm/model_registry.py, llm/ollama_cloud.py, llm/routing_policy.py, llm/system2_local.py, llm/translategemma.py, reports/HANDOFF-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351.md, reports/agent-calibration/daily/2026-11-25.json, reports/agent-calibration/daily/2026-11-25.md, reports/agent-calibration/feedback-ledger.jsonl, scripts/ops/AgentCalibrationProvenance.ps1, tests/test_adapters_gemini_http.py, tests/test_agent_calibration_provenance.py, tests/test_antigravity_sdk_bridge.py, tests/test_gemini_decisions.py, tests/test_hook_commit_msg.py, tests/test_laya_bridge.py, tests/test_model_registry.py, tests/test_stitch_bridge.py, tests/test_subagents_mesh.py, tests/test_system2_local.py; este commit toca CLAUDE.md, data/agent_identities.json, data/model_catalog.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-01-ancora-de-merge-e-instrucao-indexada"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/GOVERNANCA/GLOBAL_INSTRUCTIONS.md, CLAUDE.md, scripts/ops/record_gate.py, tests/test_record_gate_merge.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §1.1, §7; nao encontrados: §1.2. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-02-correcao-de-escala-e-timestamp-no-ledger"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, reports/agent-calibration/feedback-ledger.jsonl, scripts/ops/New-AgentCalibrationDailyEvidence.ps1, scripts/ops/Record-AgentCalibrationCorrection.ps1, scripts/ops/Test-AgentCalibrationLedger.ps1; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §7; nao encontrados: §8.3. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-02-portao-de-calibracao-por-sessao"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/agent-memory/chico/HANDOFF_LATEST.md, CLAUDE.md, reports/agent-calibration/README.md, scripts/ops/New-AgentCalibrationDailyEvidence.ps1, scripts/ops/Register-AgentCalibrationDailyTask.ps1, scripts/ops/Register-AgentCalibrationFeedback.ps1, tests/test_calibracao_portao_por_sessao.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-03-triade-fronteira-chico-e-concorrencia"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §1, §2, §3, §4, §7; nao encontrados: §1.4. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-05-regua-para-agente-autonomo-de-nuvem"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §3, §5, §7, §9, §10; nao encontrados: §10.1, §10.2, §10.5, §10.6. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-07-integracao-gpt6-astra-e-retirada-do-fable"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, llm/adapters.py, llm/anthropic.py, llm/model_registry.py, llm/routing_policy.py, tests/test_gpt6_astra.py, tests/test_model_registry.py, tests/test_routing_policy.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §3, §4; nao encontrados: §6.5, §8.2. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-08-arbitragem-soberana-sobre-a-lei-de-concorrencia"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §2, §3, §4, §5, §7; nao encontrados: §3.1. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-09-saneamento-medicao-datada-identificacao-agentes"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-12-a-identidade-do-antigravity-e-o-catalogo-que-faltava"
    caminhos: ["data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .husky/commit-msg, data/agent_identities.json, tests/test_hook_commit_msg.py; este commit toca data/agent_identities.json. Natureza da mudanca: acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. Citacoes medidas -- no Site: §7. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-12-preludio-o-instrumento-que-sabia-abrir-e-nao-fechar"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .gitmodules, CLAUDE.md, patches/skills/README.md, reports/agent-calibration/daily/2026-09-11.json, reports/agent-calibration/daily/2026-09-12.json, reports/agent-calibration/feedback-ledger.jsonl, reports/agent-calibration/outlier-evidence-ledger.jsonl, scripts/ops/Record-AgentCalibrationOutlier.ps1, scripts/ops/Register-AgentCalibrationDailyTask.ps1, scripts/ops/Register-AgentCalibrationFeedback.ps1, scripts/ops/Write-AgentCalibrationDailyEvidence.ps1, scripts/ops/agent_tool_error_index.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §4, §9; nao encontrados: §1.2, §2.3, §2.4, §8.3, §9.1, §10.5. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .husky/commit-msg, CLAUDE.md, data/agent_identities.json, engine/clippy_clipboard.py, frontend/package.json, frontend/src/components/ui/layout/SotaMarkdown.tsx, package-lock.json, package.json, scripts/cli/nexus.py, tests/test_clippy_and_handoff.py, tests/test_hook_commit_msg.py, tests/test_utils_sota.py, utils/text.py; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. Citacoes medidas -- no Site: §7; nao encontrados: §8.2, §8.3. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/ARQUITETURA/ARCHITECTURAL_INVARIANTS.md, .claude/GOVERNANCA/GLOBAL_INSTRUCTIONS.md, .claude/agent-memory/chico/HANDOFF_LATEST.md, CLAUDE.md, GEMINI.md, do.ps1, engine/clippy_clipboard.py, scripts/cli/nexus.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-18-saneamento-token-budget-e-harmonizacao-timesfm30"
    caminhos: ["AGENTS.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara AGENTS.md, GEMINI.md, engine/dream_timesfm_forecaster.py, engine/timesfm_engine.py, reports/REGISTRO-2026-09-18-saneamento-token-budget-e-harmonizacao-timesfm30.md, scripts/cli/nexus.py, tests/test_dream_rsi_integration.py, tests/test_timesfm_engine.py; este commit toca AGENTS.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-22-skill-handoff-e-calibracao"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .agents/skills.json, .agents/skills/site-session-handoff/SKILL.md, CLAUDE.md, data/agents_manifest.json, scripts/ops/Register-AgentCalibrationFeedback.ps1, tests/test_agent_calibration_feedback.py, tests/test_governanca_skills.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- nao encontrados: §8.3. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-24-mcp-gateway-compartilhado-e-persistencia"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, reports/AUDITORIA-2026-09-24-mcp-gateway-compartilhado-e-persistencia.md; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .agents/skills/session-impact-evaluator/SKILL.md, .agents/skills/site-session-handoff/SKILL.md, CLAUDE.md, reports/REGISTRO-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free.md, scripts/ops/avaliar_impacto_sessao.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-25-skill-avaliacao-impacto-sessao"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .agents/skills/session-impact-evaluator/SKILL.md, .agents/skills/site-session-handoff/SKILL.md, CLAUDE.md, reports/REGISTRO-2026-09-25-skill-avaliacao-impacto-sessao.md, scripts/ops/avaliar_impacto_sessao.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-25-soberania-commit-push-e-staging-perpetuo"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/DEPLOY/MODUS_OPERANDI.md, .claude/agent-memory/chico/MEMORY.md, CLAUDE.md, reports/REGISTRO-2026-09-25-soberania-commit-push-e-staging-perpetuo.md; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-25-teto-de-commits-e-push-obrigatorio"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/agents/auditor.md, .claude/agents/chico.md, CLAUDE.md, data/agents_manifest.json, reports/HANDOFF-2026-09-25-governanca-pools-openrouter-e-impacto.md, reports/REGISTRO-2026-09-25-teto-de-commits-e-push-obrigatorio.md, reports/agent-calibration/feedback-ledger.jsonl; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-10-05-regua-de-tier-efetivo-no-catalogo-de-identidade"
    caminhos: ["data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .husky/commit-msg, data/agent_identities.json, reports/HANDOFF-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor.md, reports/REGISTRO-2026-09-12-a-identidade-do-antigravity-e-o-catalogo-que-faltava.md, reports/REGISTRO-2026-10-05-regua-de-tier-efetivo-no-catalogo-de-identidade.md, tests/test_hook_commit_msg.py; este commit toca data/agent_identities.json. Natureza da mudanca: acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-10-18-resolucao-sonarqube-e-saneamento-global"
    caminhos: ["docs/GOVERNANCA_PIRAMIDAL_SOTA.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .clangd, .claude/RUNTIME_KEYS_ROUTING_STATUS.md, .claude/project-context.md, .markdownlint-cli2.jsonc, .markdownlint.json, .markdownlintignore, .vscode/settings.json, agents/fallback.py, agents/prompts.py, api/v1/server.py, core/autopoiesis_engine.py, core/canonical_theory_schemas.py, core/mcp_routing.py, core/quantum_tensor_engine.pyi, core/subagents_mesh.py, core/tensor_engine/src/quantum_kernel.cpp, data/a11y_manual_review_baselines.json, docs/GOVERNANCA_PIRAMIDAL_SOTA.md, docs/epics/aula-icm-rp/style-overrides.css, engine/icm_matrix.py, engine/jules_bridge.py, engine/pmev_hypotheses.py, engine/solver_importers/hrc_pro.py, engine/sota_web_browse.py, engine/stitch_bridge.py, frontend/prisma/seed-content.ts, frontend/prisma/seed-scenarios.ts, frontend/src/app/(lab)/templo/gemma/page.tsx, frontend/src/app/(public)/page.tsx, frontend/src/app/(public)/quem-sou/page.tsx, frontend/src/app/(user)/dashboard/files/page.tsx, frontend/src/app/api/og/route.tsx, frontend/src/app/api/v1/telemetry/route.ts, frontend/src/app/globals.css, frontend/src/app/opengraph-image.tsx, frontend/src/components/pmev/benchmark/benchmark.module.css, frontend/src/components/simulator/GemmaAnalysisPanel.tsx, frontend/src/components/simulator/PmevRangeViewer.tsx, frontend/src/components/simulator/ReferencialAula12.tsx, frontend/src/components/simulator/panels/PredictiveProfilePanel.tsx, frontend/src/components/simulator/panels/TournamentTableImport.tsx, frontend/src/components/simulator/panels/lib.rs, frontend/src/components/simulator/ui/GravitationalScannerPanel.tsx, frontend/src/components/simulator/ui/MasterTableVisualizer.tsx, frontend/src/components/simulator/ui/MonteCarloConvergenceWidget.tsx, frontend/src/components/simulator/ui/RiskGauge.tsx, frontend/src/components/simulator/useGemmaStream.ts, frontend/src/components/ui/layout/SotaMarkdown.tsx, frontend/src/content/interativo/toy_games_page.tsx, frontend/src/lib/engineExecutionGateway.ts, frontend/src/lib/icmWorkerPool.ts, frontend/src/lib/logger.ts, frontend/src/lib/monteCarloParallelPool.ts, frontend/src/lib/montecarlo.ts, frontend/src/lib/server/limited-body.ts, memory_rag.py, quantum_tensor_engine.pyi, reports/REGISTRO-2026-10-18-resolucao-sonarqube-e-saneamento-global.md, reports/RELATORIO_ARQUITETURA_SUITES_ESPECIALIZADAS_NAVEGADORES_v8_GOLD.md, reports/RELATORIO_AUDITORIA_VULNERABILIDADES_DEPENDABOT_v8_GOLD.md, reports/agent-calibration/daily/2026-10-18.json, reports/audits/AUDITORIA_MENSAL_MODUS_OPERANDI_ROUTING_2026_10.md, reports/curation/pmev-2026-09-09/checks.json, reports/curation/pmev-2026-09-09/verify.py, scripts/gen_favicon.mjs, scripts/maintenance/audit_infrastructure_pillars.py, scripts/ops/figma_dev_mode_bridge.mjs, scripts/ops/get_dashboard_telemetry.py, scripts/ops/lighthouse_cwv_audit.mjs, scripts/ops/record_index.py, scripts/ops/sentinela_delecoes.ps1, scripts/ops/suite_isolada.py, scripts/ops/suite_verde.py, scripts/ops/sync_jules_report.py, scripts/ops/sync_stitch_report.py, scripts/routines/audit_monthly_modus_operandi_and_routing.py, tests/test_jules_bridge.py, tests/test_pmev_aula12_evidence.py, tests/test_pmev_composition.py, tests/test_pmev_controlled_experiments.py, tests/test_pmev_hypotheses.py, tests/test_pmev_scenario.py, tests/test_sota_triad_mesh.py, tests/test_sota_web_browse.py, utils/web_search.py; este commit toca docs/GOVERNANCA_PIRAMIDAL_SOTA.md. Natureza da mudanca: correcao de formatacao da matriz piramidal e da tag Ollama medida, sem remover secao. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-10-20-harmonizacao-tier1-e-gemini-38"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .husky/pre-commit, .husky/pre-push, CLAUDE.md, README.md, cli/commands.py, core/agent_clustering.py, data/agent_identities.json, data/agents_manifest.json, data/routing_map.json, data/system_config.json, do.ps1, docs/ARQUITETURA_PADRAO_OURO_SOTA_2026.md, engine/clippy_clipboard.py, engine/llm_api.py, engine/sota_web_browse.py, frontend/src/app/api/v1/rag/route.ts, llm/adapters.py, llm/free_router.py, llm/model_registry.py, llm/routing.py, llm/routing_policy.py, reports/HANDOFF-2026-10-20-elevacao-tier1-argon-haiku55-e-reconciliacao.md, reports/agent-calibration/feedback-ledger.jsonl, scripts/ops/autopoietic_daily_cycle.py, scripts/ops/suite_verde.py, scripts/routines/audit_monthly_modus_operandi_and_routing.py, tests/test_adapters_gemini_http.py, tests/test_architectural_stress_and_failover.py, tests/test_backend_hardening.py, tests/test_free_router_concurrency.py, tests/test_gpt6_astra.py, tests/test_laya_s1_routing.py, tests/test_llm_layer_sota.py, tests/test_model_registry.py, tests/test_roteamento_especialidade.py, tests/test_routing_policy.py, tests/test_suite_verde.py, tests/test_task_routing.py, tools/hybrid_router/README.md, tools/hybrid_router/app.py, tools/hybrid_router/compose.yaml, tools/tools.yaml; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado"
    caminhos: [".hermes.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/ARQUITETURA/HOLOGRAPHIC_ROUTING_PROTOCOL.md, .claude/ARQUITETURA/HYBRID_BRAIN_ARCHITECTURE.md, .claude/GOVERNANCA/COHERENCE_MANIFEST.md, .claude/GOVERNANCA/COSMOVISAO.md, .claude/project-context.md, .hermes.md, memory/notepad_active.md, memory/project/project_site_identity.md, reports/AUDITORIA-2026-11-09-governanca-contexto-memoria-routing-cosmovisao.md, reports/REGISTRO-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado.md, task_log.md; este commit toca .hermes.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-10-identidade-devin-swe-2-flash"
    caminhos: ["data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara data/agent_identities.json; este commit toca data/agent_identities.json. Natureza da mudanca: acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. Citacoes medidas -- no Site: §0. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-12-anatomia-assinatura-5-campos"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .husky/commit-msg, CLAUDE.md, reports/REGISTRO-2026-11-12-anatomia-assinatura-5-campos.md; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-12-governanca-identidades-e-assinaturas"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .husky/commit-msg, CLAUDE.md, llm/model_registry.py, reports/REGISTRO-2026-11-12-governanca-identidades-e-assinaturas.md, tests/test_gpt6_astra.py, tests/test_hook_commit_msg.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-12-pool-multimodal-e-refactors-sonar"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, data/engine_capabilities.json, docs/POOLS-DE-CHAVES.md, llm/gemini_decisions.py, llm/media_pool.py, llm/system2_local.py, reports/REGISTRO-2026-11-12-pool-multimodal-e-refactors-sonar.md, tests/test_media_pool.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §4. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, data/engine_capabilities.json, docs/POOLS-DE-CHAVES.md, reports/REGISTRO-2026-11-12-pools-chaves-reposicao-e-doc-consolidada.md, scripts/ops/Set-OpenRouterKeyPools.ps1, tests/test_openrouter_pools.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-12-preferencia-devin-e-data-governanca"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, data/agent_identities.json, reports/HANDOFF-2026-11-12-governanca-identidades-assinaturas.md, reports/REGISTRO-2026-11-12-preferencia-devin-e-data-governanca.md; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/project-context.md, CLAUDE.md, data/agent_identities.json, data/routing_map.json, data/system_config.json, llm/adapters.py, llm/model_registry.py, scripts/ops/AgentCalibrationProvenance.ps1, scripts/ops/autopoietic_daily_cycle.py, tests/test_model_registry.py; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/project-context.md, CLAUDE.md, data/agent_identities.json; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-14-regua-graduada-familia-gemini-tier1"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/project-context.md, CLAUDE.md, data/agent_identities.json; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-15-blindagem-calibracao-presencial-tier0"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .agents/skills/site-session-handoff/SKILL.md, CLAUDE.md, memory/feedback/feedback_20261115_calibracao_presencial_tier0.md, reports/REGISTRO-2026-11-15-blindagem-calibracao-presencial-tier0.md, reports/agent-calibration/daily/2026-11-15.json, reports/agent-calibration/feedback-ledger.jsonl, scripts/ops/New-AgentCalibrationDailyEvidence.ps1, scripts/ops/Record-AgentCalibration.ps1, scripts/ops/Write-AgentCalibrationDailyEvidence.ps1, tests/test_calibracao_fechamento_do_ciclo.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-17-arbitragem-soberana-bypass-portao"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, reports/REGISTRO-2026-11-17-arbitragem-soberana-bypass-portao.md; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §1. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-17-auto-configuracao-harness-devin-swe2"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, data/agent_identities.json; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. Citacoes medidas -- no Site: §0. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-17-fase-4-governanca-estrutural-sota"
    caminhos: ["CLAUDE.md", "data/model_catalog.json", "docs/GOVERNANCA_PIRAMIDAL_SOTA.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/GOVERNANCA/LIDERANCA_GOVERNANCE_RAPHAEL_MAVERICK_CHICO.md, .claude/MATEMATICA/BIBLIA_TECNICA.md, .claude/MATEMATICA/BIBLIA_TECNICA_SOTA_v6_2.md, .claude/MATEMATICA/VITOI_PARADIGM_MANIFESTO_v7.md, CLAUDE.md, data/model_catalog.json, data/skills_registry.json, docs/GOVERNANCA_PIRAMIDAL_SOTA.md, tests/test_model_catalog.py; este commit toca CLAUDE.md, data/model_catalog.json, docs/GOVERNANCA_PIRAMIDAL_SOTA.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes; correcao de formatacao da matriz piramidal e da tag Ollama medida, sem remover secao. Citacoes medidas -- no Site: §0. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-17-saneamento-deps-lint-typecheck-build"
    caminhos: ["docs/GOVERNANCA_PIRAMIDAL_SOTA.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .vscode/settings.json, docs/GOVERNANCA_PIRAMIDAL_SOTA.md, engine/pmev_operators.py, frontend/src/app/(lab)/simulador/loading.tsx, frontend/src/components/simulator/ui/ToolContent.tsx, memory/feedback/feedback_20261115_calibracao_arvore_zoomout_selo_gemini4.md, pyproject.toml, requirements.txt, tests/test_estado_global_limitado_fase3.py, uv.lock; este commit toca docs/GOVERNANCA_PIRAMIDAL_SOTA.md. Natureza da mudanca: correcao de formatacao da matriz piramidal e da tag Ollama medida, sem remover secao. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-18-escopo-causal-reteste-e-arbitragem-tier0"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, memory/feedback/feedback_20261118_arbitragem_tier0_e_escopo_de_reteste.md, reports/REGISTRO-2026-11-18-escopo-causal-reteste-e-arbitragem-tier0.md; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff"
    caminhos: ["CLAUDE.md", "data/agent_identities.json"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, data/agent_identities.json, reports/HANDOFF-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao.md, reports/REGISTRO-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff.md, reports/agent-calibration/feedback-ledger.jsonl, tests/test_worker_startup_shutdown.py, worker/loop.py; este commit toca CLAUDE.md, data/agent_identities.json. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos: ["CLAUDE.md", "data/agent_identities.json", "data/model_catalog.json", "docs/GOVERNANCA_PIRAMIDAL_SOTA.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .agents/skills/google-jules-cloud/SKILL.md, .claude/agent-memory/bolt/MEMORY.md, .claude/project-context.md, CLAUDE.md, api/v1/handler_support.py, api/v1/middleware.py, core/runtime.py, data/agent_identities.json, data/model_catalog.json, data/routing_map.json, data/system_config.json, database/queue_manager.py, docs/GOVERNANCA_PIRAMIDAL_SOTA.md, engine/canonical_poker_theory.py, engine/gemma_server.py, frontend/knip.json, frontend/package.json, frontend/src/app/(user)/dashboard/files/page.tsx, llm/adapters.py, llm/model_registry.py, llm/routing_policy.py, main.py, memory_rag.py, package-lock.json, package.json, pyproject.toml, reports/HANDOFF-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao.md, reports/REGISTRO-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao.md, reports/agent-calibration/daily/2026-11-20.json, reports/agent-calibration/feedback-ledger.jsonl, requirements.txt, scripts/ops/AgentCalibrationProvenance.ps1, scripts/ops/autopoietic_daily_cycle.py, tests/test_adapters_gemini_http.py, tests/test_agent_calibration_provenance.py, tests/test_gemini_pool.py, tests/test_model_registry.py, tests/test_sota_deps_roi_2026_11.py, tools/hybrid_router/app.py, utils/event_loop.py, uv.lock; este commit toca CLAUDE.md, data/agent_identities.json, data/model_catalog.json, docs/GOVERNANCA_PIRAMIDAL_SOTA.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes; correcao de formatacao da matriz piramidal e da tag Ollama medida, sem remover secao. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos: ["AGENTS.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/agent-memory/chico/MEMORY.md, AGENTS.md, llm/laya_bridge.py, pyproject.toml, reports/HANDOFF-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101.md, reports/REGISTRO-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101.md, reports/agent-calibration/daily/2026-11-21.json, reports/agent-calibration/daily/2026-11-21.md, reports/agent-calibration/feedback-ledger.jsonl, requirements.txt, scripts/routines/vitoi_watcher.py, tests/test_sota_deps_roi_2026_11.py, uv.lock; este commit toca AGENTS.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-22-icm-rules-ssot-e-roi-s1"
    caminhos: [".hermes.md", "CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .agents/rules/coding-and-metacog.md, .agents/rules/decision-roi-framework.md, .agents/skills/key-pool-audit/scripts/Audit-KeyPools.ps1, .agents/skills/key-pool-audit/scripts/render_key_audit.py, .agents/skills/types/skill-targets.d.ts, .agents/skills/types/stubs-remotion/examples/ScreenSlide.d.ts, .agents/skills/types/stubs-remotion/screens.d.json.ts, .agents/skills/types/stubs-rn/src/theme.d.ts, .claude/.ARQUIVE/frontend-src-app-GEMINI-legacy-20261122.md, .claude/agent-memory/chico/MEMORY.md, .claude/settings.json, .devin/rules/swe2-operating-model.md, .hermes.md, CLAUDE.md, api/v1/handlers.py, api/v1/server.py, cli/commands.py, core/decision_roi_engine.py, core/skill_router.py, data/INDICE_CANONICO_GOVERNANCA.json, data/credential_registry.json, docs/POOLS-DE-CHAVES.md, docs/governanca/CLAUDE_ANEXO_PLUGINS_E_HISTORICO.md, engine/cognitive.py, engine/skills_mcp_server.py, llm/key_observatory.py, reports/REGISTRO-2026-11-22-icm-rules-ssot-e-roi-s1.md, scripts/ops/Set-EcosystemCredential.ps1, scripts/ops/hook_icm_skill_injector.py, scripts/ops/sync_local_skills_overlay.py, scripts/ops/sync_skills_library.py, skills_library/CONTEXT.md, skills_library/IDENTITY.md, skills_library/cookbooks/cloud-agent-delegation.yaml, skills_library/cookbooks/cookbook.schema.json, skills_library/cookbooks/credential-pool-harmonization.yaml, skills_library/cookbooks/data-timeseries-forecast.yaml, skills_library/cookbooks/pmev-model-verification.yaml, skills_library/cookbooks/session-closure-handoff.yaml, skills_library/cookbooks/sota-release-quality-gate.yaml, skills_library/cookbooks/ui-design-to-cwv-verification.yaml, skills_library/domains/01-pmev-and-quant/CONTEXT.md, skills_library/domains/02-engineering-and-quality/CONTEXT.md, skills_library/domains/03-runtime-and-credentials/CONTEXT.md, skills_library/domains/04-browser-and-ui-design/CONTEXT.md, skills_library/domains/05-data-and-knowledge/CONTEXT.md, skills_library/domains/06-cloud-and-devin-ops/CONTEXT.md, skills_library/domains/07-governance-and-handoff/CONTEXT.md, skills_library/index.json, tests/test_credential_registry_ssot.py, tests/test_decision_roi_engine.py, tests/test_skills_library_icm.py, utils/env_loader.py; este commit toca .hermes.md, CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-24-gpu-cuda124-llamacpp-e-sanitizacao-binarios"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, engine/llama_cpp/start_vulkan_daemon.ps1, reports/REGISTRO-2026-11-24-gpu-cuda124-llamacpp-e-sanitizacao-binarios.md, scripts/ops/Start-LlamaVulkan.ps1, scripts/ops/Start-LlamaVulkanEngine.ps1, scripts/ops/Start-LocalLlama.ps1, scripts/start_model.ps1; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-28-saneamento-governanca-piramide-devin-cloud"
    caminhos: [".hermes.md", "AGENTS.md", "CLAUDE.md", "data/agent_identities.json", "data/model_catalog.json", "docs/GOVERNANCA_PIRAMIDAL_SOTA.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .hermes.md, AGENTS.md, CLAUDE.md, GEMINI.md, data/agent_identities.json, data/agents_manifest.json, data/model_catalog.json, data/routing_map.json, data/system_config.json, docs/GOVERNANCA_PIRAMIDAL_SOTA.md, docs/architecture/ROUTING_MATRIX.md, scripts/ops/AgentCalibrationProvenance.ps1, tests/test_agent_calibration_provenance.py; este commit toca .hermes.md, AGENTS.md, CLAUDE.md, data/agent_identities.json, data/model_catalog.json, docs/GOVERNANCA_PIRAMIDAL_SOTA.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra; acrescimo aditivo da identidade DeepSeek V4.1 Flash Free (Tier 1b) ao catalogo, sem remover nem renumerar entradas existentes; correcao de formatacao da matriz piramidal e da tag Ollama medida, sem remover secao. Citacoes medidas -- no Site: §0, §4; nao encontrados: §8.3. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar"
    caminhos: ["docs/GOVERNANCA_PIRAMIDAL_SOTA.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .claude/.ARQUIVE/settings-backups-2026-09/settings.local.json.bak-20260903-155747, .claude/.ARQUIVE/settings-backups-2026-09/settings.local.json.bak-20260903-160223, .claude/ARQUITETURA/SOTA_REFERENCE_ARCHITECTURE.md, .claude/ARQUITETURA/SYSTEM_ROUTING_MAP.md, .claude/CEREBRO.md, .claude/DEPLOY/DEPLOY.md, .claude/DEPLOY/SCRIPTS_E_COMANDOS_DASHBOARD.md, .claude/GOVERNANCA/COSMOVISAO.md, .claude/GOVERNANCA/ETHICAL_PLAYBOOKS.md, .claude/GOVERNANCA/PRODUCT_OWNERSHIP.md, .claude/INDEX_CLAUDE.md, .claude/PONTEIROS.md, .claude/README.md, .claude/RUNTIME_KEYS_ROUTING_STATUS.md, .claude/agents/architect.md, .claude/agents/auditor.md, .claude/agents/bibliotecario.md, .claude/agents/chico.md, .claude/agents/curator.md, .claude/agents/pesquisador.md, .claude/agents/securitychief.md, .claude/agents/sequenciador.md, .claude/agents/skillmaster.md, .claude/agents/verifier.md, api/v1/handlers.py, api/v1/handlers_files.py, api/v1/server.py, docs/GOVERNANCA_PIRAMIDAL_SOTA.md, docs/architecture/SYSTEM_MAP.md, docs/audits/2026-06-11_SOTA_MTT_Vanilla_Purification_Audit.md, docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md, frontend/package.json, frontend/src/app/(user)/dashboard/files/page.tsx, frontend/src/app/api/vitoi/files/create/route.ts, frontend/src/app/api/vitoi/files/delete/route.ts, frontend/src/app/api/vitoi/files/mkdir/route.ts, frontend/src/app/api/vitoi/files/save/route.ts, frontend/src/app/globals.css, frontend/src/components/files/CodeMirrorPane.tsx, frontend/src/components/files/UniversalDocumentViewer.test.tsx, frontend/src/components/files/UniversalDocumentViewer.tsx, frontend/src/styles/fontawesome/fa-regular-400.woff2, frontend/src/styles/fontawesome/fa-solid-900.woff2, frontend/src/styles/fontawesome/fontawesome-subset.css, frontend/src/styles/fontawesome/manifest.json, frontend/src/tests/files-dashboard-explorer.test.tsx, package-lock.json, reports/REGISTRO-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar.md; este commit toca docs/GOVERNANCA_PIRAMIDAL_SOTA.md. Natureza da mudanca: correcao de formatacao da matriz piramidal e da tag Ollama medida, sem remover secao. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "relatorio-2026-06-16-auditoria-e-harmonizacao-v8-gold"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, MODUS_OPERANDI.md; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "taxonomia-canonica-de-documentacao-e-relatorios"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara CLAUDE.md, docs/, reports/, scripts/ops/record_gate.py, scripts/ops/record_index.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "validacao-2026-09-12-a-grade-que-nao-cabia-e-o-aviso-que-virou-bloqueio"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .husky/commit-msg, CLAUDE.md, frontend/src/components/simulator/panels/BayesianBeliefPanel.tsx, tests/test_hook_commit_msg.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. O registro nao cita secao numerada. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa"
    caminhos: ["CLAUDE.md"]
    parecer: "Ancora reconferida em 2026-12-02. O registro declara .husky/commit-msg, CLAUDE.md, scripts/ops/record_gate.py, tests/test_hook_commit_msg.py, tests/test_record_index.py; este commit toca CLAUDE.md. Natureza da mudanca: revisao dos ponteiros e caminhos de governanca do Site (correcao de referencia, caminho de artefato e teto editorial), sem remover regra. Citacoes medidas -- no Site: §7; nao encontrados: §1.1.1, §3.1, §8.2, §9.2. As secoes nao encontradas sao citacao historica do registro, nao endereco vivo; nao foram renumeradas nem reescritas. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
referencias_nao_resolviveis:
  - agents/autonomy.py
---

# AUDITORIA — documentos de referência e governança do `Site`

**Data:** 2026-12-02 · **Escopo:** `Site/` · **Autor:** DeepSeek V4.1 Flash Free
(Tier 1b, condutor `opencode`) · **Natureza:** leitura e correção documental;
nenhuma alteração de runtime.

## 1. Método e limites

Foram lidos integralmente os documentos que governam o projeto antes dos demais:
`CLAUDE.md`, `.hermes.md`, `AGENTS.md`, `governance/KERNEL.md`,
`governance/environment.md`, `governance/autonomy.yaml`, `docs/INDEX.md`,
`docs/GOVERNANCA_PIRAMIDAL_SOTA.md`, `docs/document_manifest.json` e os arquivos
de `.claude/GOVERNANCA/` (`COSMOVISAO.md`, `GLOBAL_INSTRUCTIONS.md`,
`COHERENCE_MANIFEST.md`, `ETHICAL_PLAYBOOKS.md`,
`LIDERANCA_GOVERNANCE_RAPHAEL_MAVERICK_CHICO.md`, `PRODUCT_OWNERSHIP.md`).

Limites de autoridade respeitados: `.claude/GOVERNANCA/` e `governance/` são
read-only; `nucleo/`, `kernel.md`, adaptadores gerados, `vscode`, `antigravity*`
e `.codex` não foram tocados. A notação `+` foi aplicada pontualmente em
2026-12-02 e **não** é tratada aqui como regra permanente; ausência de `+` não
é achado.

## 2. Achados

### F1 — `governance/autonomy.yaml` ainda define 4 Tiers com semântica antiga (alto)

As linhas 58-62 do YAML declaram `tier_1: primary_orchestrator`,
`tier_2: elevated_agents` e `tier_3: partial_agents`. O `CLAUDE.md` §0 define
**8 Tiers**, com Tier 1 = Coletivo `CHICO`, Tier 3 = Frota Especialista e
Tier 0 = Raphael Vitoi. O `governance/KERNEL.md` registra que a redefinição de
Tiers "não sobrevive" e que o arquivo é documento de intenção, não instrumento
de execução. Ainda assim, o bloco `tiers:` permanece como segunda semântica
legível por humano e agente. **Não editado** (`governance/` é read-only).

### F2 — `governance/environment.md` promete fallback que o runtime não executa (médio)

A linha 57 afirma que, se `governance/autonomy.yaml` estiver ausente, inválido
ou ilegível, o runtime "must fall back to strict-safe mode with denial by
default". O `KERNEL.md` §3 mediu o contrário: `agents/autonomy.py` não importa
YAML, não menciona `autonomy.yaml` e o modo efetivo vem de
`system_state.autonomy_mode` em `queue/tasks.db`. O contrato descreve uma
intenção, não o comportamento. **Não editado**.

### F3 — `COHERENCE_MANIFEST.md` conta 4 consultivos e lista 5 (baixo)

O título da seção diz "CONSULTIVOS PARALELOS (4 agentes)", mas a seção lista
`@curator`, `@validador`, `@securitychief`, `@bibliotecario` e `@gemma4` — cinco.
A linha de assinatura soma "7 Linear + 5 Consultivos + 2 Super-Agentes +
4 Operacionais + 1 Entrada = 19", coerente com cinco, não com quatro. A linha
271 ainda diz "qualquer um dos 16". **Não editado** (`.claude/GOVERNANCA/` é
read-only).

### F4 — `GLOBAL_INSTRUCTIONS.md` não referencia `MODUS_OPERANDI.md` (médio)

Medido: nenhuma ocorrência de `MODUS_OPERANDI` no arquivo. Ele lista
`CLAUDE.md`, `../CLAUDE.md`, `data/*`, `llm/*` e `memoria`, mas não o modus
operandi canônico. Como o arquivo é injetado nos prompts do backend, a ausência
impede que o runtime seja lembrado de agir em referência ao M.O. **Não
editado** (`.claude/GOVERNANCA/` é read-only).

### F5 — `docs/GOVERNANCA_PIRAMIDAL_SOTA.md` coloca Hermes Agent no subgraph T2 (médio)

O diagrama Mermaid declara `subgraph T2["TIER 2: SUPERAGENTES..."]` e inclui
`HERMES["Hermes Agent (harness-condutor...)"]` dentro dele. O `.hermes.md` e o
`MODUS_OPERANDI.md` §1.5 dizem que **nenhum harness tem tier**; o modelo
roteado por ele ocupa o tier natural com sufixo `b`. A legenda explica a
doutrina, mas a posição no diagrama a contradiz visualmente. **Não editado**:
mover o nó exige redesenho do diagrama, não correção textual.

### F6 — Tabela do `docs/INDEX.md` quebrada por `||` (baixo, corrigido)

As 15 linhas da tabela "Referências existentes" começavam com `||`, o que
produz uma coluna vazia e impede a renderização como tabela de duas colunas.
Corrigido para um único `|` em todas as 15 linhas.

### F7 — Linha da matriz piramidal quebrada por `< | think | >` (médio, corrigido)

A linha do Tier 4 em `docs/GOVERNANCA_PIRAMIDAL_SOTA.md` continha
`<                                  | think                                                                                     | >`
dentro de uma célula. Os pipes internos dividiam a linha em 9 células, contra
as 5 colunas do cabeçalho. Corrigido para `` `<think>` ``.

### F8 — Tag Qwen divergente do catálogo medido (baixo, corrigido)

O diagrama dizia `qwen2.5-coder:7b-q5`; `data/ollama_models.json` mede
`qwen2.5-coder:7b-instruct-q5_K_M` (linhas 99 e 115). A linha 58 também dizia
`qwen 1.5b/0.5b`; o catálogo mede `qwen2.5-coder:1.5b` e
`qwen2.5-coder:0.5b`. Corrigido no diagrama.

### F9 — Caminhos do `docs/document_manifest.json` (informativo)

Os 20 caminhos declarados existem no disco, incluindo
`.claude/ARQUITETURA/SOTA_REFERENCE_ARCHITECTURE.md`,
`.claude/DEPLOY/MANUAL_WORKFLOW_AGENTES.md` e
`.claude/RUNTIME_KEYS_ROUTING_STATUS.md`. Nenhuma referência morta.

### F10 — Ordem de autoridade do `KERNEL.md` e do `INDEX.md` (informativo)

O `KERNEL.md` lista `CLAUDE.md` como autoridade nº 1, `environment.md` como nº 2,
`autonomy.yaml` como nº 3 (com a ressalva de que não é aplicado),
`REPOSITORY_RULES.md` como nº 4 e o `INDEX.md` como mapa, não ordem. O
`docs/INDEX.md` confirma a mesma ordem e chama o `KERNEL.md` de ponteiro. Não há
dual-authority.

### F11 — Tetos editoriais (informativo)

Medido: `CLAUDE.md` 29.634 B (teto 46.000 B), `AGENTS.md` 1.915 B (teto
2.500 B), `.hermes.md` 7.894 B (teto 8.000 B). Todos dentro do limite.

### F12 — Catálogo de identidades e catálogo de modelos sem o condutor desta sessão (médio, corrigido)

`data/agent_identities.json` não continha `OpenCode` nem
`DeepSeek V4.1 Flash Free`; `data/model_catalog.json` também não. O `CLAUDE.md`
§0 determina que autor fora do catálogo seja catalogado no mesmo commit. A
identidade foi acrescentada com `tier` numérico `1` (o schema exige dígitos) e a
subdivisão operacional `1b` registrada na nota, conforme decisão do Tier 0 nesta
data; o membro correspondente foi acrescentado ao Tier 1 de
`data/model_catalog.json` como `condutor`. O `MODUS_OPERANDI.md` §1.1 já citava
`OpenCode` como superfície compartilhada; neste mesmo dia, §1.5 passou a listá-lo
no conjunto oficial de harnesses e §1.4 passou a citar
`deepseek-v4.1-flash-free` entre os modelos de registro obrigatório, por decisão
do Tier 0.

## 3. Correções aplicadas

| Arquivo | Correção | Fundamento |
| :-- | :-- | :-- |
| `docs/INDEX.md` | 15 linhas `\|\|` -> `\|` | Tabela Markdown válida |
| `docs/GOVERNANCA_PIRAMIDAL_SOTA.md` | `<think>` em vez de pipes | 5 colunas preservadas |
| `docs/GOVERNANCA_PIRAMIDAL_SOTA.md` | tag Qwen medida | `data/ollama_models.json` |
| `data/agent_identities.json` | identidade `DeepSeek V4.1 Flash Free` | autoria auditável, Tier 1b |
| `data/model_catalog.json` | membro `DeepSeek V4.1 Flash Free` no Tier 1 | `tests/test_model_catalog.py` |

Nada em `governance/`, `.claude/GOVERNANCA/`, `nucleo/`, adaptadores gerados,
`vscode` ou `antigravity*` foi alterado.

## 4. Reconciliação de âncoras — 70 registros

O índice mediu **799 registros**: 731 VIGENTE, 42 SUSPEITO, 26 OBSOLETO e 33 sem
frontmatter. Desses, **70 VIGENTE** declaram ao menos um caminho tocado por este
commit: os três ponteiros de governança (`CLAUDE.md`, `AGENTS.md`, `.hermes.md`),
os dois catálogos (`data/agent_identities.json`, `data/model_catalog.json`) e os
dois documentos corrigidos (`docs/INDEX.md`, `docs/GOVERNANCA_PIRAMIDAL_SOTA.md`).

Os cinco registros OBSOLETO que ancoram nos três ponteiros não bloqueiam e não
recebem revisão:

- `handoff-2026-08-29-governanca-8tiers-vulnerabilidades-subagents`
- `handoff-2026-08-30-auditoria-malha-agentica-e-trava-de-lfs`
- `registro-2026-08-29-governanca-piramidal-sota`
- `relatorio-2026-08-29-analise-integral-ecossistema-sota-v8-gold`
- `relatorio-2026-08-29-impacto-quantitativo-qualitativo-sota-v8-gold`

Cada um dos 70 recebeu uma entrada `revisoes_de_ancora` no frontmatter deste
relatório, com o `id` existente, somente os caminhos efetivamente tocados e um
parecer que distingue:

1. registro sem seção numerada — a mudança é notacional e de caminho;
2. registro com seção vigente no `Site`, na raiz ou no `MODUS_OPERANDI` — a
   regra citada permanece;
3. registro com seção que não existe mais — a citação é histórica, não é
   endereço vivo, e o registro não foi reescrito.

A revisão é **de âncora, não de mérito**. Nenhum registro histórico foi
reescrito, renumerado ou promovido a norma. As seções não encontradas ficam
registradas como dívida documental, não como falha do commit.

## 5. Declaração de verificações

**Rodadas nesta auditoria:** leitura integral dos documentos acima; contagem do
índice de registros; cruzamento das 70 âncoras; conferência dos 20 caminhos do
`document_manifest.json`; conferência dos três tetos editoriais; validação das
correções contra `data/ollama_models.json` e contra o cabeçalho da matriz;
validação de `data/agent_identities.json` e `data/model_catalog.json` contra os
guards da suíte; conferência do `MODUS_OPERANDI.md` §1.1/§1.5 após a inclusão de
`OpenCode`, com `sync_rules_ssot.py --verificar` OK na raiz multiprojeto e 5
testes da suíte de regras SSOT aprovados.

**Não rodadas por esta auditoria:** suíte completa (quem a executa é o
`pre-commit` deste commit, não a auditoria); testes de runtime de MCP, pools,
calibração e autonomia; `sincronizar_nucleo.py`; MCPs ao vivo. Verificação não
executada não é aprovação.

**Pendências deixadas abertas:** F1 (4 Tiers no YAML), F2 (fallback prometido),
F3 (contagem de consultivos), F4 (MODUS ausente no `GLOBAL_INSTRUCTIONS`) e F5
(Hermes no T2). Todas exigem dono — `.claude/GOVERNANCA`, `governance/` ou
Tier 0 — e não foram resolvidas por este commit.
