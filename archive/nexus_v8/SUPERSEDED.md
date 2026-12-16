# SUPERSEDED — Nexus v8 Legado

Arquivamento reversivel via `git mv`. Substituido por Coletivo MAVERICK + Equipe Fleuma (`llm/key_pool.py`, `llm/client.py`, `llm/key_observatory.py`).
A presenca deste arquivo exclui este diretorio da indexacao de `memory_rag.py` (`MARCADOR_SUPERADO = "SUPERSEDED.md"`).

## Renames executados (Etapa 3B-1, 2026-12-15)

Via `scripts/ops/Archive-NexusLegacy.ps1 -Phase 3B1`:
- `llm/antigravity_sdk_bridge.py` -> `archive/nexus_v8/llm/antigravity_sdk_bridge.py`
- `llm/free_router.py` -> `archive/nexus_v8/llm/free_router.py`
- `scripts/cli/commands/antigravity.py` -> `archive/nexus_v8/scripts/cli/commands/antigravity.py`

Manuais (disposicao de testes importadores):
- `tests/test_free_router_concurrency.py` -> `archive/nexus_v8/tests/test_free_router_concurrency.py`
- `tests/test_mesh_integrations.py` -> `archive/nexus_v8/tests/test_mesh_integrations.py`
- `tests/test_antigravity_sdk_bridge.py` -> `archive/nexus_v8/tests/test_antigravity_sdk_bridge.py`

## Renames executados (Etapa 3B-2, 2026-12-15)

Via `scripts/ops/Archive-NexusLegacy.ps1 -Phase 3B2` (43 moves; legado llm exceto o vivo):
- `llm/orchestrator.py` -> `archive/nexus_v8/llm/orchestrator.py`
- `llm/providers.py` -> `archive/nexus_v8/llm/providers.py`
- `llm/routing.py` -> `archive/nexus_v8/llm/routing.py`
- `llm/routing_policy.py` -> `archive/nexus_v8/llm/routing_policy.py`
- `llm/adapters.py` -> `archive/nexus_v8/llm/adapters.py`
- `llm/openrouter.py` -> `archive/nexus_v8/llm/openrouter.py`
- `llm/gemini.py` -> `archive/nexus_v8/llm/gemini.py`
- `llm/anthropic.py` -> `archive/nexus_v8/llm/anthropic.py`
- `llm/ollama_cloud.py` -> `archive/nexus_v8/llm/ollama_cloud.py`
- `llm/gemma_local.py` -> `archive/nexus_v8/llm/gemma_local.py`
- `llm/local_llama_client.py` -> `archive/nexus_v8/llm/local_llama_client.py`
- `llm/local_engine_client.py` -> `archive/nexus_v8/llm/local_engine_client.py`
- `llm/splash_client.py` -> `archive/nexus_v8/llm/splash_client.py`
- `llm/search.py` -> `archive/nexus_v8/llm/search.py`
- `llm/openrouter_pool.py` -> `archive/nexus_v8/llm/openrouter_pool.py` (shim Etapa 2)
- `llm/gemini_pool.py` -> `archive/nexus_v8/llm/gemini_pool.py` (shim Etapa 2)
- `llm/decision_pool.py` -> `archive/nexus_v8/llm/decision_pool.py` (shim Etapa 2)
- `agents/__init__.py`, `agents/autonomy.py`, `agents/context_builder.py`, `agents/dispatcher.py`, `agents/execution.py`, `agents/fallback.py`, `agents/prompts.py` -> `archive/nexus_v8/agents/...`
- `worker/__init__.py`, `worker/loop.py`, `worker/routines.py`, `worker/startup.py` -> `archive/nexus_v8/worker/...`
- `core/subagents_mesh.py` -> `archive/nexus_v8/core/subagents_mesh.py`
- `task_executor.py` -> `archive/nexus_v8/task_executor.py`
- `engine/cognitive.py` -> `archive/nexus_v8/engine/cognitive.py`
- `engine/llm_api.py` -> `archive/nexus_v8/engine/llm_api.py`
- `scripts/cli/nexus.py` -> `archive/nexus_v8/scripts/cli/nexus.py`
- `scripts/cli/nexus_voice.py` -> `archive/nexus_v8/scripts/cli/nexus_voice.py`
- `scripts/cli/commands/__init__.py`, `agent_audit_routine.py`, `control_and_code_mode.py`, `core.py`, `db_stats.py`, `ops.py`, `timesfm.py`, `web_triad.py` -> `archive/nexus_v8/scripts/cli/commands/...`
- `data/agents_manifest.json`: move revertido no envelopamento Tier1 (2026-12-16) — o manifesto e fonte viva de governanca (`scripts/routines/sync_agents_reality.ps1` e `tests/test_governanca_skills.py` leem a origem); restaurado em `data/agents_manifest.json` com as declaracoes `fleuma-dispatch` e a limpeza B.5. O fallback intentmap de `core/config.py` (sub-hop A) permanece valido para ausencia acidental.

Manuais (disposicao de testes importadores, 45):
- `tests/test_adapters_anthropic_http.py`, `test_adapters_gemini_http.py`, `test_agents_sota.py`, `test_architectural_stress_and_failover.py`, `test_auditoria_backend_2026_09_16.py`, `test_auditoria_backend_remediation_2026_10.py`, `test_auditoria_fortificacao_5_fases.py`, `test_autonomy_memory_append.py`, `test_autonomy_scope_adapters.py`, `test_backend_hardening.py`, `test_cli_nexus.py`, `test_clippy_and_handoff.py`, `test_dashboard_notifications.py`, `test_decision_pool.py`, `test_decision_roi_engine.py`, `test_dream_rsi_consumidores.py`, `test_dream_rsi_integration.py`, `test_frente4_autoridade_de_roteamento.py`, `test_gemini_decisions.py`, `test_gemini_pool.py`, `test_gemma4_mesh_integration.py`, `test_gpt6_astra.py`, `test_guard_memoria.py`, `test_laya_s1_routing.py`, `test_llm_layer_sota.py`, `test_llm_ollama_integracao_real.py`, `test_mcp_addon_routing.py`, `test_model_registry.py`, `test_monitor_luna_regressions.py`, `test_nexus_voice.py`, `test_ollama_cloud.py`, `test_onda1b_runtime_and_routines.py`, `test_openrouter_pools.py`, `test_orca_upgrade.py`, `test_roteamento_especialidade.py`, `test_roteamento_perfil.py`, `test_routing_policy.py`, `test_skills_library_icm.py`, `test_subagents_mesh.py`, `test_system2_local.py`, `test_task_dispatch_contract.py`, `test_task_routing.py`, `test_timesfm_agent_calibration.py`, `test_vram_vulkan.py`, `test_worker_startup_shutdown.py` -> `archive/nexus_v8/tests/...` (mesmo nome)

Permanecem vivos (fechamento parcial declarado): `llm/budget.py`, `llm/system2_local.py`, `llm/media_pool.py` (micro-hop media_pool e o proximo; `llm/translategemma.py` vivo e intocado); `tests/test_translategemma.py` atualizado (imports do bridge/nexus removidos); demais sobreviventes listados na submissao do hop.

## Bancada arquivada junto (Etapa 3B-2, pacote B item f)

- `scripts/ops/avaliar_impacto_sessao.py` -> `archive/nexus_v8/scripts/ops/avaliar_impacto_sessao.py`
- `scripts/routines/audit_monthly_modus_operandi_and_routing.py` -> `archive/nexus_v8/scripts/routines/audit_monthly_modus_operandi_and_routing.py`
- `scripts/maintenance/sota_integrity_test.py` -> `archive/nexus_v8/scripts/maintenance/sota_integrity_test.py`

Mantidos vivos com destino nomeado (sem edicao neste hop): `scripts/vegaml_pseudolabel.py` (importa apenas engine.timesfm_engine, vivo) e `reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado.py` (importa engine.timesfm_engine + llm.laya_bridge/vegaml_bridge, vivos; seu uso de llm.gemini e llm.gemini_decisions via destino do item c/tabela B).
