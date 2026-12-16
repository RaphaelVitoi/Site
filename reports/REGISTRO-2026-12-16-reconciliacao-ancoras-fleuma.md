---
id: registro-2026-12-16-reconciliacao-ancoras-fleuma
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: '2026-12-16T01:01:14-03:00'
atualizado_em: '2026-12-16T02:13:44-03:00'
classes:
- interno
- medido
verificado:
- record_gate reexecutado apos a reconciliacao sobre o stage do lote Fleuma item:42; suites do lote 48 passed (unified/etapa3/governanca-agents/translategemma/core_coverage) + 11 passed (governanca_skills pos-restauracao do manifesto) e ruff limpo nos 12 arquivos do lote
nao_verificado:
- push e CI remotos nao executados (aguardam ordem Tier0 explicita); suite integral suite_verde sobre arvore limpa fica para o pre-push
caminhos:
- .agents/skills/fleuma-dispatch/SKILL.md
- .claude/GOVERNANCA/COSMOVISAO.md
- .claude/agent-memory/tinsel-alpha/diagtrend.py
- .claude/agents/chico.md
- .claude/agents/fleuma/acies.md
- .claude/agents/fleuma/cauter.md
- .claude/agents/fleuma/cinis.md
- .claude/agents/fleuma/crux.md
- .claude/agents/fleuma/phlegma.md
- .claude/agents/fleuma/scintilla.md
- .claude/agents/maverick.md
- CLAUDE.md
- RELATORIO_IMPACTO_SESSAO_2026-10-22.md
- api/v1/handlers.py
- archive/nexus_v8/SUPERSEDED.md
- archive/nexus_v8/agents/__init__.py
- archive/nexus_v8/agents/autonomy.py
- archive/nexus_v8/agents/context_builder.py
- archive/nexus_v8/agents/dispatcher.py
- archive/nexus_v8/agents/execution.py
- archive/nexus_v8/agents/fallback.py
- archive/nexus_v8/agents/prompts.py
- archive/nexus_v8/core/subagents_mesh.py
- archive/nexus_v8/engine/cognitive.py
- archive/nexus_v8/engine/llm_api.py
- archive/nexus_v8/llm/adapters.py
- archive/nexus_v8/llm/anthropic.py
- archive/nexus_v8/llm/antigravity_sdk_bridge.py
- archive/nexus_v8/llm/decision_pool.py
- archive/nexus_v8/llm/free_router.py
- archive/nexus_v8/llm/gemini.py
- archive/nexus_v8/llm/gemini_pool.py
- archive/nexus_v8/llm/gemma_local.py
- archive/nexus_v8/llm/local_engine_client.py
- archive/nexus_v8/llm/local_llama_client.py
- archive/nexus_v8/llm/ollama_cloud.py
- archive/nexus_v8/llm/openrouter.py
- archive/nexus_v8/llm/openrouter_pool.py
- archive/nexus_v8/llm/orchestrator.py
- archive/nexus_v8/llm/providers.py
- archive/nexus_v8/llm/routing.py
- archive/nexus_v8/llm/routing_policy.py
- archive/nexus_v8/llm/search.py
- archive/nexus_v8/llm/splash_client.py
- archive/nexus_v8/scripts/cli/commands/__init__.py
- archive/nexus_v8/scripts/cli/commands/agent_audit_routine.py
- archive/nexus_v8/scripts/cli/commands/antigravity.py
- archive/nexus_v8/scripts/cli/commands/control_and_code_mode.py
- archive/nexus_v8/scripts/cli/commands/core.py
- archive/nexus_v8/scripts/cli/commands/db_stats.py
- archive/nexus_v8/scripts/cli/commands/ops.py
- archive/nexus_v8/scripts/cli/commands/timesfm.py
- archive/nexus_v8/scripts/cli/commands/web_triad.py
- archive/nexus_v8/scripts/cli/nexus.py
- archive/nexus_v8/scripts/cli/nexus_voice.py
- archive/nexus_v8/scripts/maintenance/sota_integrity_test.py
- archive/nexus_v8/scripts/ops/avaliar_impacto_sessao.py
- archive/nexus_v8/scripts/routines/audit_monthly_modus_operandi_and_routing.py
- archive/nexus_v8/task_executor.py
- archive/nexus_v8/tests/test_adapters_anthropic_http.py
- archive/nexus_v8/tests/test_adapters_gemini_http.py
- archive/nexus_v8/tests/test_agents_sota.py
- archive/nexus_v8/tests/test_antigravity_sdk_bridge.py
- archive/nexus_v8/tests/test_architectural_stress_and_failover.py
- archive/nexus_v8/tests/test_audit_monthly_routine.py
- archive/nexus_v8/tests/test_auditoria_backend_2026_09_16.py
- archive/nexus_v8/tests/test_auditoria_backend_remediation_2026_10.py
- archive/nexus_v8/tests/test_auditoria_fortificacao_5_fases.py
- archive/nexus_v8/tests/test_autonomy_memory_append.py
- archive/nexus_v8/tests/test_autonomy_scope_adapters.py
- archive/nexus_v8/tests/test_backend_hardening.py
- archive/nexus_v8/tests/test_cli_nexus.py
- archive/nexus_v8/tests/test_cli_nexus_sonar.py
- archive/nexus_v8/tests/test_clippy_and_handoff.py
- archive/nexus_v8/tests/test_dashboard_notifications.py
- archive/nexus_v8/tests/test_decision_pool.py
- archive/nexus_v8/tests/test_decision_roi_engine.py
- archive/nexus_v8/tests/test_dream_rsi_consumidores.py
- archive/nexus_v8/tests/test_dream_rsi_integration.py
- archive/nexus_v8/tests/test_free_router_concurrency.py
- archive/nexus_v8/tests/test_frente4_autoridade_de_roteamento.py
- archive/nexus_v8/tests/test_gemini_decisions.py
- archive/nexus_v8/tests/test_gemini_pool.py
- archive/nexus_v8/tests/test_gemma4_mesh_integration.py
- archive/nexus_v8/tests/test_gpt6_astra.py
- archive/nexus_v8/tests/test_guard_memoria.py
- archive/nexus_v8/tests/test_laya_s1_routing.py
- archive/nexus_v8/tests/test_llm_layer_sota.py
- archive/nexus_v8/tests/test_llm_ollama_integracao_real.py
- archive/nexus_v8/tests/test_mcp_addon_routing.py
- archive/nexus_v8/tests/test_mesh_integrations.py
- archive/nexus_v8/tests/test_model_registry.py
- archive/nexus_v8/tests/test_monitor_luna_regressions.py
- archive/nexus_v8/tests/test_nexus_voice.py
- archive/nexus_v8/tests/test_ollama_cloud.py
- archive/nexus_v8/tests/test_onda1b_runtime_and_routines.py
- archive/nexus_v8/tests/test_openrouter_pools.py
- archive/nexus_v8/tests/test_orca_upgrade.py
- archive/nexus_v8/tests/test_roteamento_especialidade.py
- archive/nexus_v8/tests/test_roteamento_perfil.py
- archive/nexus_v8/tests/test_routing_policy.py
- archive/nexus_v8/tests/test_session_impact_evaluator.py
- archive/nexus_v8/tests/test_skills_library_icm.py
- archive/nexus_v8/tests/test_subagents_mesh.py
- archive/nexus_v8/tests/test_system2_local.py
- archive/nexus_v8/tests/test_task_dispatch_contract.py
- archive/nexus_v8/tests/test_task_routing.py
- archive/nexus_v8/tests/test_timesfm_agent_calibration.py
- archive/nexus_v8/tests/test_vram_vulkan.py
- archive/nexus_v8/tests/test_worker_startup_shutdown.py
- archive/nexus_v8/worker/__init__.py
- archive/nexus_v8/worker/loop.py
- archive/nexus_v8/worker/routines.py
- archive/nexus_v8/worker/startup.py
- cli/commands.py
- control_plane/benchmark_ab.py
- core/config.py
- core/runtime.py
- data/DECLARADO_E_NAO_LIDO.json
- data/ESTADO_DA_MEMORIA_DE_TRABALHO.json
- data/INDICE_CANONICO_GOVERNANCA.json
- data/SYSTEM_OPERATIONS_MANIFEST.json
- data/agents_manifest.json
- data/model_catalog.json
- engine/__init__.py
- engine/pmev_pipeline.py
- llm/__init__.py
- llm/budget.py
- llm/client.py
- llm/decision_pool.py
- llm/gemini_decisions.py
- llm/gemini_pool.py
- llm/key_observatory.py
- llm/key_pool.py
- llm/media_pool.py
- llm/openrouter_pool.py
- main.py
- memory_rag.py
- pyproject.toml
- reports/AUDITORIA-2026-08-27-dashboard-comandos-vazios.md
- reports/AUDITORIA-2026-08-31-integridade-e-integracao-antigravity.md
- reports/AUDITORIA-2026-08-31-protocolos-handoff-git-clippy-e-relatorios.md
- reports/AUDITORIA-2026-09-01-formatacao-ruff-e-ancoras.md
- reports/AUDITORIA-2026-09-01-integridade-pos-fusao.md
- reports/AUDITORIA-2026-09-03-disco-extensao-e-roteador-de-modelo.md
- reports/AUDITORIA-2026-09-05-trabalho-assistido-do-gemini-no-ide.md
- reports/AUDITORIA-2026-09-07-preludio-jules-astra-e-correcao-da-delegacao.md
- reports/AUDITORIA-2026-09-08-o-que-esta-em-aberto-na-malha.md
- reports/AUDITORIA-2026-09-10-passe-de-lint-e-reconciliacao-de-ancoras.md
- reports/AUDITORIA-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media.md
- reports/AUDITORIA-2026-09-13-integracao-paralela-pmev-engines.md
- reports/AUDITORIA-2026-09-16-backend-padrao-ouro.md
- reports/AUDITORIA-2026-09-23-calibracao-terra-e-gate-cwv.md
- reports/AUDITORIA-2026-09-29-elo-de-autonomia-entre-politica-e-runtime.md
- reports/AUDITORIA-2026-10-08-integralidade-backend.md
- reports/AUDITORIA-2026-11-09-governanca-contexto-memoria-routing-cosmovisao.md
- reports/AUDITORIA-2026-11-09-malha-agentica.md
- reports/AUDITORIA-2026-11-09-verificacao-continuada.md
- reports/AUDITORIA-2026-11-12-arquitetura-system1.md
- reports/AUDITORIA-2026-11-15-translategemma-timesfm-laya-roi.md
- reports/AUDITORIA-2026-11-18-pools-chaves-observatorio-e-roteamento.md
- reports/AUDITORIA-2026-12-02-governanca-referencias-e-reconciliacao-de-ancoras.md
- reports/AUDITORIA-2026-12-07-lint-staged-e-raiz.md
- reports/AUDITORIA-2026-12-09-routing-wiring.md
- reports/DOSSIE-2026-11-13-nao-vigentes.md
- reports/FRENTE-3-2026-08-29-guard-tri-camada.md
- reports/FRENTE-4-2026-08-28-autoridade-de-roteamento.md
- reports/HANDOFF-2026-08-27-governanca-e-portoes.md
- reports/HANDOFF-2026-08-28-auditorias-e-preludio.md
- reports/HANDOFF-2026-08-29-auditoria-integridade-repositorio.md
- reports/HANDOFF-2026-08-29-diagnostico-de-memoria.md
- reports/HANDOFF-2026-08-29-quatro-pendencias-e-o-que-elas-eram.md
- reports/HANDOFF-2026-08-29-roteamento-memoria-e-guard.md
- reports/HANDOFF-2026-08-30-sanitizacao-linter-e-homeostase-total.md
- reports/HANDOFF-2026-08-30-status-malha-agentica-e-routing.md
- reports/HANDOFF-2026-08-31-auditoria-sota-e-tipagem-genai.md
- reports/HANDOFF-2026-08-31-saneamento-linters-e-estabilizacao-core-e-api.md
- reports/HANDOFF-2026-09-03-guarda-de-governanca-camada-anthropic-e-cobertura-cve.md
- reports/HANDOFF-2026-09-07-orquestrador-free-tier-e-calibracao-9-0.md
- reports/HANDOFF-2026-09-25-governanca-pools-openrouter-e-impacto.md
- reports/HANDOFF-2026-09-25-modelos-locais-saneamento-e-homeostase.md
- reports/HANDOFF-2026-09-27-autopoiese-mcp-e-higiene-anti-entropica.md
- reports/HANDOFF-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor.md
- reports/HANDOFF-2026-09-30-expurgo-de-modelos-obsoletos-harmonizacao-qwen-e-calibracao.md
- reports/HANDOFF-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade.md
- reports/HANDOFF-2026-10-08-auditoria-e-remediacao-backend.md
- reports/HANDOFF-2026-10-18-harmonizacao-malha-agentica-e-painel-nexus.md
- reports/HANDOFF-2026-10-24-auditoria-sota-gemma-health-check-e-estabilidade.md
- reports/HANDOFF-2026-10-28-encerramento-e-polimento-sota-triade-montecarlo.md
- reports/HANDOFF-2026-11-10-model-line-consolidation.md
- reports/HANDOFF-2026-11-13-aposentadoria-strata-e-fecho-de-sessao.md
- reports/HANDOFF-2026-11-14-decision1-laya-s1-s2-e-ancoras.md
- reports/HANDOFF-2026-11-14-evolucao-skill-impacto-e-calibracao.md
- reports/HANDOFF-2026-11-15-translategemma-timesfm-laya-roi.md
- reports/HANDOFF-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao.md
- reports/HANDOFF-2026-11-18-observatorio-chaves-roteamento-e-calibracao.md
- reports/HANDOFF-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao.md
- reports/HANDOFF-2026-11-24-laya-053-regex-20261123-schemathesis-4341.md
- reports/HANDOFF-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351.md
- reports/HANDOFF-2026-12-01-cosmovisao-modus-operandi-skills-hygiene.md
- reports/HANDOFF-2026-12-07-tinsel-nascimento-soul-blindagens.md
- reports/HANDOFF-2026-12-09-routing-wiring.md
- reports/PLANO-2B-CURADORIA-ESTRUTURAL.md
- reports/PLANO-FRENTES-ABERTAS-2026-09-08.md
- reports/PLANO-laya-integracao-s1s2-pmev-2026-09-20.md
- reports/POSTULADO-002-roi-sem-peso-de-sensibilidade.md
- reports/REGISTRO-2026-08-29-a-fila-que-roda.md
- reports/REGISTRO-2026-08-29-o-fallback-que-nao-carrega.md
- reports/REGISTRO-2026-08-29-shell-true-nos-catalogos.md
- reports/REGISTRO-2026-08-29-sota-triad-mesh-integracao.md
- reports/REGISTRO-2026-09-01-ancora-de-merge-e-instrucao-indexada.md
- reports/REGISTRO-2026-09-01-fronteira-http-e-portao-independente-de-perfil.md
- reports/REGISTRO-2026-09-01-identidade-de-agente-na-arvore-canonica.md
- reports/REGISTRO-2026-09-01-merge-da-fusao-e-autonomia-de-portao.md
- reports/REGISTRO-2026-09-02-adapters-ligado-ao-caminho-real-anthropic.md
- reports/REGISTRO-2026-09-04-sanear-worker-loop-e-desambiguacao-lsp.md
- reports/REGISTRO-2026-09-05-saneamento-nexus-ollama-e-auto-diagnostico.md
- reports/REGISTRO-2026-09-07-delegacao-gemini-flash-lite-cinco-itens.md
- reports/REGISTRO-2026-09-07-orquestrador-api-keys-free-e-pmev.md
- reports/REGISTRO-2026-09-07-procedencia-do-timesfm-e-json-do-cli.md
- reports/REGISTRO-2026-09-07-promocao-do-duo-gemini-na-faixa-gratuita.md
- reports/REGISTRO-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem.md
- reports/REGISTRO-2026-09-08-auditoria-de-tipagem-e-recorte-do-fingerprint.md
- reports/REGISTRO-2026-09-11-auditoria-da-campanha-de-lint-em-31-testes.md
- reports/REGISTRO-2026-09-13-curadoria-drive-poker-e-pmev.md
- reports/REGISTRO-2026-09-16-blindagem-ascii-e-cli-nativa-do-motor.md
- reports/REGISTRO-2026-09-16-preludio-saneamento-pos-crise-de-quota.md
- reports/REGISTRO-2026-09-17-integracao-dream-rsi-e-timesfm-autopoiese.md
- reports/REGISTRO-2026-09-18-dashboard-notificacoes-e-recomendacoes-acionaveis.md
- reports/REGISTRO-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar.md
- reports/REGISTRO-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada.md
- reports/REGISTRO-2026-09-19-warning-sem-backtracking.md
- reports/REGISTRO-2026-09-24-blindagem-ascii-e-harmonizacao-scripts.md
- reports/REGISTRO-2026-09-24-refino-vram-atalhos-ceo-dashboard.md
- reports/REGISTRO-2026-09-24-retificacao-hardware-gpu-amd-vulkan.md
- reports/REGISTRO-2026-09-25-POOL-ROTACIONAL-GEMINI-FLASH-LITE.md
- reports/REGISTRO-2026-09-25-modelos-locais-llama-g9v3-ling3.md
- reports/REGISTRO-2026-09-25-pools-de-chaves-openrouter-multi-tier.md
- reports/REGISTRO-2026-09-25-skill-avaliacao-impacto-sessao.md
- reports/REGISTRO-2026-09-29-saneamento-lint-e-calibracao.md
- reports/REGISTRO-2026-09-30-auditoria-backend-e-correcao-dos-portoes.md
- reports/REGISTRO-2026-10-01-evolucao-e-harmonizacao-sota-backend-e-frontend.md
- reports/REGISTRO-2026-10-01-harmonizacao-e-evolucao-notepad-memory-sota.md
- reports/REGISTRO-2026-10-01-harmonizacao-malha-subagentes.md
- reports/REGISTRO-2026-10-04-http-metrics-correlation-e-worker-shutdown.md
- reports/REGISTRO-2026-10-10-evolucao-malha-agentica-sota-v8-gold.md
- reports/REGISTRO-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade.md
- reports/REGISTRO-2026-10-14-saneamento-tipagem-config-ide-e-dependencias.md
- reports/REGISTRO-2026-10-18-resolucao-sonarqube-e-saneamento-global.md
- reports/REGISTRO-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime.md
- reports/REGISTRO-2026-10-19-refinamento-sota-frontend-header-layout-e-surface.md
- reports/REGISTRO-2026-10-19-saneamento-linters-markdown-e-conformidade-tipagem.md
- reports/REGISTRO-2026-10-19-saneamento-sonarqube-timesfm-e-a11y.md
- reports/REGISTRO-2026-10-24-resolucao-health-check-gemma-e-estabilidade-dev.md
- reports/REGISTRO-2026-10-27-estabilizacao-completa-esteira-ci-github-actions.md
- reports/REGISTRO-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules.md
- reports/REGISTRO-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning.md
- reports/REGISTRO-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject.md
- reports/REGISTRO-2026-11-08-elevacao-dependencias-regex-e-laya.md
- reports/REGISTRO-2026-11-09-automacao-modelos-locais-ollama-e-subagentes.md
- reports/REGISTRO-2026-11-11-correcao-actionlint-sc2086-chrome-extensions-ci.md
- reports/REGISTRO-2026-11-11-revisao-ancoras-routing-policy-datas.md
- reports/REGISTRO-2026-11-12-arquitetura-s1-s2-llama-vulkan.md
- reports/REGISTRO-2026-11-12-ollama-cloud-provider.md
- reports/REGISTRO-2026-11-12-pendencia-key-pools-resolvida.md
- reports/REGISTRO-2026-11-12-pools-chaves-reposicao-e-doc-consolidada.md
- reports/REGISTRO-2026-11-12-s1-achados-remediacao.md
- reports/REGISTRO-2026-11-13-obsoleto-auditado-e-aviso-com-atencao.md
- reports/REGISTRO-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro.md
- reports/REGISTRO-2026-11-14-encerramento-ollama-cloud-credits.md
- reports/REGISTRO-2026-11-14-evolucao-skill-impacto-sessao.md
- reports/REGISTRO-2026-11-14-laya-pylint-e-refactors-sonar.md
- reports/REGISTRO-2026-11-14-llama-cpp-b12387-router-9931.md
- reports/REGISTRO-2026-11-14-roteamento-pools-transporte-e-validacao-hrc.md
- reports/REGISTRO-2026-11-14-stitch-skills-tsconfig-e-refatoracoes-sonar.md
- reports/REGISTRO-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci.md
- reports/REGISTRO-2026-11-15-harmonizacao-sota-champions-seguranca.md
- reports/REGISTRO-2026-11-15-laya-0432-failover-arquitetura-s1.md
- reports/REGISTRO-2026-11-15-malha-agentica-rotacao-hkcu-hklm.md
- reports/REGISTRO-2026-11-15-saneamento-sonarlint-codeql-e-portoes.md
- reports/REGISTRO-2026-11-17-auditoria-fortificacao-backend-5-fases.md
- reports/REGISTRO-2026-11-17-fase-3-backend-estrutural-sota.md
- reports/REGISTRO-2026-11-17-fase-4-governanca-estrutural-sota.md
- reports/REGISTRO-2026-11-17-fase-5-evolucao-das-forcas-sota.md
- reports/REGISTRO-2026-11-18-disjuntor-404-e-modelos-free-openrouter.md
- reports/REGISTRO-2026-11-18-saneamento-sonarlint-pyright-e-deps.md
- reports/REGISTRO-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff.md
- reports/REGISTRO-2026-11-24-laya-053-regex-20261123-schemathesis-4341.md
- reports/REGISTRO-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic.md
- reports/REGISTRO-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa.md
- reports/REGISTRO-2026-12-02-isolamento-chroma-no-xdist.md
- reports/REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode.md
- reports/REGISTRO-2026-12-05-calibracao-skills-sota.md
- reports/REGISTRO-2026-12-06-fase1-modularizacao-e-deps.md
- reports/REGISTRO-2026-12-07-claude-otimizacao-classes-relogio-substrato.md
- reports/REGISTRO-2026-12-07-coherence-estado-arte-arquivados.md
- reports/REGISTRO-2026-12-07-project-context-arquivado-blindado.md
- reports/REGISTRO-2026-12-07-recomendacoes-fechamento-e-impacto-avancado.md
- reports/REGISTRO-2026-12-08-sonar-s1940-bundle-analyzer-16-5-1.md
- reports/REGISTRO-2026-12-15-memtrend-reconciliacao.md
- reports/REGISTRO-2026-12-16-reconciliacao-ancoras-fleuma.md
- reports/RELATORIO-2026-08-29-impacto-quantitativo-qualitativo-sota-v8-gold.md
- reports/VALIDACAO-2026-08-28-arquitetura-de-memoria.md
- reports/VALIDACAO-2026-09-16-correcao-dos-achados-do-backend.md
- reports/audits/AUDITORIA_MENSAL_MODUS_OPERANDI_ROUTING_2026_08.md
- reports/audits/AUDITORIA_MENSAL_MODUS_OPERANDI_ROUTING_2026_10.md
- reports/orca-team-test-2026-12-08/arcabouco-oficial-2026-12-12/INDICE.md
- reports/orca-team-test-2026-12-08/relatorio-arquitetura-predicao-2026-12-12.md
- reports/reviews/goldfish_review_20261113.md
- reports/threat-modeling/pmev-site.tc.json
- scripts/ops/Archive-NexusLegacy.ps1
- tests/conftest.py
- tests/test_autonomia_politica_declarada.py
- tests/test_core_coverage.py
- tests/test_desambiguacao.py
- tests/test_engine_importacao_preguicosa.py
- tests/test_etapa3_consumers_migration.py
- tests/test_governanca_agents.py
- tests/test_quality_gate_contract.py
- tests/test_record_index.py
- tests/test_s1_mesh_universal.py
- tests/test_suite_isolada.py
- tests/test_translategemma.py
- tests/test_unified_key_pool_and_client.py
- utils/event_loop.py
referencias_nao_resolviveis:
- agents/__init__.py
- agents/autonomy.py
- agents/context_builder.py
- agents/dispatcher.py
- agents/execution.py
- agents/fallback.py
- agents/prompts.py
- core/subagents_mesh.py
- engine/cognitive.py
- engine/llm_api.py
- llm/adapters.py
- llm/anthropic.py
- llm/antigravity_sdk_bridge.py
- llm/decision_pool.py
- llm/free_router.py
- llm/gemini.py
- llm/gemini_pool.py
- llm/gemma_local.py
- llm/local_engine_client.py
- llm/local_llama_client.py
- llm/ollama_cloud.py
- llm/openrouter.py
- llm/openrouter_pool.py
- llm/orchestrator.py
- llm/providers.py
- llm/routing.py
- llm/routing_policy.py
- llm/search.py
- llm/splash_client.py
- scripts/cli/commands/__init__.py
- scripts/cli/commands/agent_audit_routine.py
- scripts/cli/commands/antigravity.py
- scripts/cli/commands/control_and_code_mode.py
- scripts/cli/commands/core.py
- scripts/cli/commands/db_stats.py
- scripts/cli/commands/ops.py
- scripts/cli/commands/timesfm.py
- scripts/cli/commands/web_triad.py
- scripts/cli/nexus.py
- scripts/cli/nexus_voice.py
- scripts/maintenance/sota_integrity_test.py
- scripts/ops/avaliar_impacto_sessao.py
- scripts/routines/audit_monthly_modus_operandi_and_routing.py
- task_executor.py
- tests/test_adapters_anthropic_http.py
- tests/test_adapters_gemini_http.py
- tests/test_agents_sota.py
- tests/test_antigravity_sdk_bridge.py
- tests/test_architectural_stress_and_failover.py
- tests/test_audit_monthly_routine.py
- tests/test_auditoria_backend_2026_09_16.py
- tests/test_auditoria_backend_remediation_2026_10.py
- tests/test_auditoria_fortificacao_5_fases.py
- tests/test_autonomy_memory_append.py
- tests/test_autonomy_scope_adapters.py
- tests/test_backend_hardening.py
- tests/test_cli_nexus.py
- tests/test_cli_nexus_sonar.py
- tests/test_clippy_and_handoff.py
- tests/test_dashboard_notifications.py
- tests/test_decision_pool.py
- tests/test_decision_roi_engine.py
- tests/test_dream_rsi_consumidores.py
- tests/test_dream_rsi_integration.py
- tests/test_free_router_concurrency.py
- tests/test_frente4_autoridade_de_roteamento.py
- tests/test_gemini_decisions.py
- tests/test_gemini_pool.py
- tests/test_gemma4_mesh_integration.py
- tests/test_gpt6_astra.py
- tests/test_guard_memoria.py
- tests/test_laya_s1_routing.py
- tests/test_llm_layer_sota.py
- tests/test_llm_ollama_integracao_real.py
- tests/test_mcp_addon_routing.py
- tests/test_mesh_integrations.py
- tests/test_model_registry.py
- tests/test_monitor_luna_regressions.py
- tests/test_nexus_voice.py
- tests/test_ollama_cloud.py
- tests/test_onda1b_runtime_and_routines.py
- tests/test_openrouter_pools.py
- tests/test_orca_upgrade.py
- tests/test_roteamento_especialidade.py
- tests/test_roteamento_perfil.py
- tests/test_routing_policy.py
- tests/test_session_impact_evaluator.py
- tests/test_skills_library_icm.py
- tests/test_subagents_mesh.py
- tests/test_system2_local.py
- tests/test_task_dispatch_contract.py
- tests/test_task_routing.py
- tests/test_timesfm_agent_calibration.py
- tests/test_vram_vulkan.py
- tests/test_worker_startup_shutdown.py
- worker/__init__.py
- worker/loop.py
- worker/routines.py
- worker/startup.py
revisoes_de_ancora:
- registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
  caminhos:
  - memory_rag.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''memory_rag.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: auditoria-2026-09-12-proveniencia-executavel-do-feedback
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: auditoria-2026-09-13-rearquitetura-computacional-pmev
  caminhos:
  - engine/pmev_pipeline.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) engine/pmev_pipeline.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: auditoria-2026-09-22-paridade-config-identidade
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: auditoria-2026-11-09-governanca-contexto-memoria-routing-cosmovisao
  caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''.claude/GOVERNANCA/COSMOVISAO.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: auditoria-2026-12-02-documentos-canonicos
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: auditoria-2026-12-13-equipe-orca-e-evolucao-pmev
  caminhos:
  - data/agents_manifest.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) data/agents_manifest.json alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: auditoria-2026-12-13-trilogia-tier1-e-realocacao-devin-1b
  caminhos:
  - CLAUDE.md
  - data/model_catalog.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) CLAUDE.md, data/model_catalog.json alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: auditoria-2026-12-15-fecho-sessao-duplo-repo
  caminhos:
  - memory_rag.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''memory_rag.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) memory_rag.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: checkpoint-2026-06-14-infrastructure-hardening
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: handoff-2026-09-09-ci-verde-e-as-seis-causas
  caminhos:
  - reports/PLANO-FRENTES-ABERTAS-2026-09-08.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/PLANO-FRENTES-ABERTAS-2026-09-08.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: handoff-2026-09-09-verde-nos-dois-portoes
  caminhos:
  - reports/PLANO-FRENTES-ABERTAS-2026-09-08.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/PLANO-FRENTES-ABERTAS-2026-09-08.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: handoff-2026-09-12-reconciliacao-calibracao-e-proveniencia
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: handoff-2026-09-13-integracao-paralela-pmev-engines
  caminhos:
  - reports/AUDITORIA-2026-09-13-integracao-paralela-pmev-engines.md
  - reports/REGISTRO-2026-09-13-curadoria-drive-poker-e-pmev.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/AUDITORIA-2026-09-13-integracao-paralela-pmev-engines.md, reports/REGISTRO-2026-09-13-curadoria-drive-poker-e-pmev.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: handoff-2026-09-13-rearquitetura-computacional-pmev
  caminhos:
  - engine/pmev_pipeline.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''engine/pmev_pipeline.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) engine/pmev_pipeline.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: handoff-2026-09-22-paridade-config-identidade
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: handoff-2026-09-23-sincronia-editor-calibracao-e-gate
  caminhos:
  - reports/AUDITORIA-2026-09-23-calibracao-terra-e-gate-cwv.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/AUDITORIA-2026-09-23-calibracao-terra-e-gate-cwv.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: handoff-2026-09-25-pool-rotacional-gemini-flash-lite
  caminhos:
  - reports/REGISTRO-2026-09-25-POOL-ROTACIONAL-GEMINI-FLASH-LITE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/REGISTRO-2026-09-25-POOL-ROTACIONAL-GEMINI-FLASH-LITE.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: handoff-2026-10-20-harmonizacao-tier1-gemini-38
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - api/v1/handlers.py
  - memory_rag.py
  - tests/test_translategemma.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''api/v1/handlers.py'', ''memory_rag.py'', ''tests/test_translategemma.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - CLAUDE.md
  - memory_rag.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'', ''memory_rag.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-08-29-tres-orfaos
  caminhos:
  - llm/budget.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''llm/budget.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-01-cobertura-nao-executada-declarada
  caminhos:
  - tests/conftest.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''tests/conftest.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) tests/conftest.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''api/v1/handlers.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-02-portao-de-calibracao-por-sessao
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-05-regua-para-agente-autonomo-de-nuvem
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-07-integracao-gpt6-astra-e-retirada-do-fable
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-07-orquestrador-api-keys-free-e-pmev
  caminhos:
  - engine/pmev_pipeline.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''engine/pmev_pipeline.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-07-procedencia-do-timesfm-e-json-do-cli
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''api/v1/handlers.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-08-arbitragem-soberana-sobre-a-lei-de-concorrencia
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-08-auditoria-de-tipagem-e-recorte-do-fingerprint
  caminhos:
  - api/v1/handlers.py
  - engine/pmev_pipeline.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''api/v1/handlers.py'', ''engine/pmev_pipeline.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-09-appkey-lida-por-string-e-a-fronteira-de-autoridade
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''api/v1/handlers.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-09-saneamento-medicao-datada-identificacao-agentes
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-09-upgrade-pwsh-e-harmonizacao
  caminhos:
  - reports/PLANO-FRENTES-ABERTAS-2026-09-08.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/PLANO-FRENTES-ABERTAS-2026-09-08.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
  caminhos:
  - api/v1/handlers.py
  - engine/__init__.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''api/v1/handlers.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) engine/__init__.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''api/v1/handlers.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-13-pmev-contratos-baselines-composicao-e-skill
  caminhos:
  - engine/pmev_pipeline.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''engine/pmev_pipeline.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) engine/pmev_pipeline.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-13-rearquitetura-computacional-pmev
  caminhos:
  - engine/pmev_pipeline.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) engine/pmev_pipeline.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-13-verificacoes-drive-aula12-hh-e-privacidade
  caminhos:
  - reports/REGISTRO-2026-09-13-curadoria-drive-poker-e-pmev.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/REGISTRO-2026-09-13-curadoria-drive-poker-e-pmev.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-18-harmonizacao-e-auditoria-pr63-h8
  caminhos:
  - engine/__init__.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) engine/__init__.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
  caminhos:
  - api/v1/handlers.py
  - memory_rag.py
  - tests/test_core_coverage.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''api/v1/handlers.py'', ''memory_rag.py'', ''tests/test_core_coverage.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-25-pools-de-chaves-openrouter-multi-tier
  caminhos:
  - llm/budget.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''llm/budget.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-09-25-teto-de-commits-e-push-obrigatorio
  caminhos:
  - reports/HANDOFF-2026-09-25-governanca-pools-openrouter-e-impacto.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/HANDOFF-2026-09-25-governanca-pools-openrouter-e-impacto.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-10-05-regua-de-tier-efetivo-no-catalogo-de-identidade
  caminhos:
  - reports/HANDOFF-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/HANDOFF-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-10-05-resolucao-de-modelo-ollama-e-schema-json
  caminhos:
  - reports/REGISTRO-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/REGISTRO-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - reports/AUDITORIA-2026-10-08-integralidade-backend.md
  - reports/HANDOFF-2026-10-08-auditoria-e-remediacao-backend.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/AUDITORIA-2026-10-08-integralidade-backend.md, reports/HANDOFF-2026-10-08-auditoria-e-remediacao-backend.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-10-09-auditoria-governanca-e-remediacao-sota-v8-gold
  caminhos:
  - reports/AUDITORIA-2026-10-08-integralidade-backend.md
  - reports/HANDOFF-2026-10-08-auditoria-e-remediacao-backend.md
  - reports/VALIDACAO-2026-08-28-arquitetura-de-memoria.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/AUDITORIA-2026-10-08-integralidade-backend.md, reports/HANDOFF-2026-10-08-auditoria-e-remediacao-backend.md, reports/VALIDACAO-2026-08-28-arquitetura-de-memoria.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - CLAUDE.md
  - cli/commands.py
  - data/agents_manifest.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'', ''cli/commands.py'', ''data/agents_manifest.json'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
  caminhos:
  - RELATORIO_IMPACTO_SESSAO_2026-10-22.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) RELATORIO_IMPACTO_SESSAO_2026-10-22.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-10-26-saneamento-tipagem-linters-e-reconciliacao-de-ancoras
  caminhos:
  - tests/test_autonomia_politica_declarada.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) tests/test_autonomia_politica_declarada.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - .claude/agents/chico.md
  - .claude/agents/maverick.md
  - data/agents_manifest.json
  - reports/HANDOFF-2026-10-28-encerramento-e-polimento-sota-triade-montecarlo.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''.claude/agents/chico.md'', ''.claude/agents/maverick.md'', ''data/agents_manifest.json'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) .claude/agents/maverick.md, reports/HANDOFF-2026-10-28-encerramento-e-polimento-sota-triade-montecarlo.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-01-saneamento-ascii-e-higiene-testes-timesfm
  caminhos:
  - tests/conftest.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''tests/conftest.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) tests/conftest.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-03-sincronizacao-e-correcao-frontmatter-skills-sota
  caminhos:
  - data/agents_manifest.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''data/agents_manifest.json'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - llm/budget.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''llm/budget.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-07-otimizacao-ux-portao-registro-e-congelamento-medicoes
  caminhos:
  - reports/REGISTRO-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/REGISTRO-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
  caminhos:
  - reports/REGISTRO-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/REGISTRO-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-08-saneamento-ancoras-historicas-e-congelamento-medicoes
  caminhos:
  - reports/REGISTRO-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/REGISTRO-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado
  caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  - reports/AUDITORIA-2026-11-09-governanca-contexto-memoria-routing-cosmovisao.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''.claude/GOVERNANCA/COSMOVISAO.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/AUDITORIA-2026-11-09-governanca-contexto-memoria-routing-cosmovisao.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-12-anatomia-assinatura-5-campos
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-12-governanca-identidades-e-assinaturas
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-12-pool-multimodal-e-refactors-sonar
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-12-preferencia-devin-e-data-governanca
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-12-review-sweeps-endurecimento-sota
  caminhos:
  - llm/budget.py
  - memory_rag.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''llm/budget.py'', ''memory_rag.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-13-avisos-do-portao-e-saude-da-malha
  caminhos:
  - reports/HANDOFF-2026-08-30-status-malha-agentica-e-routing.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/HANDOFF-2026-08-30-status-malha-agentica-e-routing.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-14-regua-graduada-familia-gemini-tier1
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  caminhos:
  - llm/budget.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''llm/budget.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-15-blindagem-calibracao-presencial-tier0
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
  caminhos:
  - memory_rag.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''memory_rag.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-17-arbitragem-soberana-bypass-portao
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-17-auto-configuracao-harness-devin-swe2
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-17-correcao-vazamento-telemtria-teste-s1
  caminhos:
  - tests/test_s1_mesh_universal.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) tests/test_s1_mesh_universal.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
  caminhos:
  - reports/threat-modeling/pmev-site.tc.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/threat-modeling/pmev-site.tc.json alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-17-reconciliacao-23-avisos-commits-historicos
  caminhos:
  - reports/AUDITORIA-2026-09-08-o-que-esta-em-aberto-na-malha.md
  - reports/PLANO-FRENTES-ABERTAS-2026-09-08.md
  - reports/PLANO-laya-integracao-s1s2-pmev-2026-09-20.md
  - reports/REGISTRO-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/AUDITORIA-2026-09-08-o-que-esta-em-aberto-na-malha.md, reports/PLANO-FRENTES-ABERTAS-2026-09-08.md, reports/PLANO-laya-integracao-s1s2-pmev-2026-09-20.md, reports/REGISTRO-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  caminhos:
  - api/v1/handlers.py
  - cli/commands.py
  - llm/key_observatory.py
  - main.py
  - tests/test_translategemma.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) api/v1/handlers.py, cli/commands.py, llm/key_observatory.py, main.py, tests/test_translategemma.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
  caminhos:
  - CLAUDE.md
  - data/agents_manifest.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'', ''data/agents_manifest.json'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
  caminhos:
  - tests/conftest.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''tests/conftest.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) tests/conftest.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-07-coherence-estado-arte-arquivados
  caminhos:
  - data/agents_manifest.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''data/agents_manifest.json'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-07-cosmovisao-agregacao-tinsel
  caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''.claude/GOVERNANCA/COSMOVISAO.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) .claude/GOVERNANCA/COSMOVISAO.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-07-identidade-tinsel-alpha-free
  caminhos:
  - data/model_catalog.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) data/model_catalog.json alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-07-project-context-arquivado-blindado
  caminhos:
  - memory_rag.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''memory_rag.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-08-emenda-e-tier1-orca
  caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''.claude/GOVERNANCA/COSMOVISAO.md'', ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) .claude/GOVERNANCA/COSMOVISAO.md, CLAUDE.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-08-relatorio-equipe-orca
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) CLAUDE.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-08-review-findings-avaliador
  caminhos:
  - reports/REGISTRO-2026-12-07-recomendacoes-fechamento-e-impacto-avancado.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) reports/REGISTRO-2026-12-07-recomendacoes-fechamento-e-impacto-avancado.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-08-skill-fractal-delegation
  caminhos:
  - .claude/agents/chico.md
  - data/agents_manifest.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''.claude/agents/chico.md'', ''data/agents_manifest.json'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) .claude/agents/chico.md, data/agents_manifest.json alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-09-orca-fechamento
  caminhos:
  - .claude/agents/chico.md
  - data/agents_manifest.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''.claude/agents/chico.md'', ''data/agents_manifest.json'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) .claude/agents/chico.md, data/agents_manifest.json alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-12-conftest-isolamento-git-hook
  caminhos:
  - tests/conftest.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''tests/conftest.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) tests/conftest.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-12-identidade-virtusorca
  caminhos:
  - data/model_catalog.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) data/model_catalog.json alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-12-reconciliacao-ancoras-montecarlo-integrado
  caminhos:
  - data/agents_manifest.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) data/agents_manifest.json alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-13-devin-tier1b-e-trilogia-fronteira
  caminhos:
  - CLAUDE.md
  - data/model_catalog.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) CLAUDE.md, data/model_catalog.json alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  - CLAUDE.md
  - data/agents_manifest.json
  - data/model_catalog.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) .claude/GOVERNANCA/COSMOVISAO.md, CLAUDE.md, data/agents_manifest.json, data/model_catalog.json alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-13-trilogia-sessao-e-calibracao-seq114
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) CLAUDE.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-13-trilogia-tier1-denso-e-refinamentos
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) CLAUDE.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-15-capabilities-probe-reconciliacao
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''api/v1/handlers.py'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) api/v1/handlers.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-15-deps-md032-reconciliacao
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote. | Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) CLAUDE.md alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: registro-2026-12-15-memtrend-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/diagtrend.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) .claude/agent-memory/tinsel-alpha/diagtrend.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: relatorio-2026-06-16-auditoria-e-harmonizacao-v8-gold
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - data/agents_manifest.json
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''data/agents_manifest.json'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: validacao-2026-09-12-a-grade-que-nao-cabia-e-o-aviso-que-virou-bloqueio
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
  caminhos:
  - CLAUDE.md
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) ''CLAUDE.md'' alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - control_plane/benchmark_ab.py
  parecer: 'Revisao append-only de 2026-12-16 no envelopamento Tier1 do lote Fleuma (item:42): caminho(s) control_plane/benchmark_ab.py alterado(s) no lote (consumidores migrados para llm.client/llm.key_pool nas Etapas E2/E3A); achado historico revalidado contra o diff do lote.'
---
# Reconciliacao de ancoras — lote Fleuma (item:42)

Reconciliacao append-only dos registros historicos cujas ancoras e citacoes foram
tocadas pelo lote Fleuma (Etapas 0-3, aposentadoria reversivel Nexus para
`archive/nexus_v8/` e migracao de consumidores para `llm/client.py`/`llm/key_pool.py`),
envelopado pelo Tier1 em 2026-12-16.

## Metodo

- Classe ancora: parecer por registro em `revisoes_de_ancora`, sem reescrever o
  achado historico; caminhos movidos tem destino em `archive/nexus_v8/SUPERSEDED.md`.
- Classe citacao: declaracao `referencias_nao_resolviveis` acrescentada ao
  frontmatter dos documentos prescritivos que citavam caminhos movidos — declaracao
  do autor, nenhum corpo de documento historico foi reescrito.
- `data/agents_manifest.json` foi restaurado a origem no envelopamento (fonte viva
  de governanca lida por `scripts/routines/sync_agents_reality.ps1` e pela guarda de
  skills); o move consta revertido no SUPERSEDED.

## Resultado

Contagens de erros do portao antes/depois ficam no envelope da sessao Tier1
(atendimento a Virtus, item:42). Push aguarda ordem explicita do Tier0.
