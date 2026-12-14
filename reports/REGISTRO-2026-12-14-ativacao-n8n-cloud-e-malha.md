---
id: registro-2026-12-14-ativacao-n8n-cloud-e-malha
tipo: registro
escopo: Site -- ativacao da instancia n8n Cloud (trueicm.app.n8n.cloud), evolucao de N8NBridge, fallback N8N_DEFAULT_WEBHOOK_PATH, despacho de falhas/alertas/ciclo e telemetria da malha
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-12-14T02:45:00-08:00'
atualizado_em: '2026-12-14T02:45:00-08:00'
classes:
- interno
- medido
- governanca
config_medida:
  congelada_em: '2026-12-14'
  raiz: /home/antigravity/RaphaelVitoi/Site
  branch: feat/n8n-cloud-mesh-activation
  data: '2026-12-14'
caminhos:
- agents/execution.py
- api/v1/handlers.py
- core/mesh_integrations.py
- core/subagents_mesh.py
- data/credential_registry.json
- infra/.env.example
- infra/n8n/README.md
- scripts/ops/autopoietic_daily_cycle.py
- scripts/ops/get_dashboard_telemetry.py
- scripts/ops/saude_da_malha.py
- tests/test_mesh_integrations.py
- tests/test_saude_da_malha.py
- reports/REGISTRO-2026-12-14-ativacao-n8n-cloud-e-malha.md
revisoes_de_ancora:
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado contra o diff -- contratos de TranslateGemma, TimesFM, Laya e rate_limiter em handle_get_system_status preservados integralmente; adicionada apenas chave opcional mesh_integrations.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - scripts/ops/autopoietic_daily_cycle.py
  parecer: 'Revisado contra o diff -- fluxo serial de execute_autopoietic_cycle e sumario ROI preservados; adicionado somente _dispatch_cycle_to_n8n nao-bloqueante ao final do ciclo.'
- registro: handoff-2026-12-05-envelope-skills-library-e-auditor-de-calibracao
  caminhos:
  - scripts/ops/saude_da_malha.py
  - tests/test_saude_da_malha.py
  parecer: 'Revisado contra o diff -- coletar() e testes originais de sinais da malha preservados intactos; adicionado somente canal opt-in notificar_n8n e dois testes dedicados.'
- registro: registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado contra o diff -- fronteira HTTP e contrato /system-status preservados com retrocompatibilidade estrita da chave rate_limiter.'
- registro: registro-2026-09-07-procedencia-do-timesfm-e-json-do-cli
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado contra o diff -- handlers de TimesFM e procedencia de respostas preservados sem alteracao.'
- registro: registro-2026-09-08-auditoria-de-tipagem-e-recorte-do-fingerprint
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado contra o diff -- tipagem, lint e validacoes dos handlers HTTP preservados integralmente.'
- registro: registro-2026-09-09-appkey-lida-por-string-e-a-fronteira-de-autoridade
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado contra o diff -- fronteira de autoridade e middlewares HTTP mantidos sem alteracao.'
- registro: registro-2026-09-14-saneamento-linters-pmev-e-engines
  caminhos:
  - scripts/ops/get_dashboard_telemetry.py
  parecer: 'Revisado contra o diff -- conformidade ruff e contagem de tarefas preservadas; adicionada apenas chave mesh_integrations via _collect_mesh_integrations_safe.'
- registro: registro-2026-11-13-avisos-do-portao-e-saude-da-malha
  caminhos:
  - scripts/ops/saude_da_malha.py
  - tests/test_saude_da_malha.py
  parecer: 'Revisado contra o diff -- regra de silencio nunca vale como saude e tolerancia de atraso de 1 dia preservadas integralmente em coletar().'
- registro: registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
  caminhos:
  - scripts/ops/autopoietic_daily_cycle.py
  parecer: 'Revisado contra o diff -- integracao Jules/Stitch/ControlPlane em autopoietic_daily_cycle preservada sem regressao.'
- registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
  caminhos:
  - core/subagents_mesh.py
  - scripts/ops/get_dashboard_telemetry.py
  parecer: 'Revisado contra o diff -- complexidade e conformidade lint preservadas em ambos os modulos.'
- registro: registro-2026-11-14-llama-cpp-b12387-router-9931
  caminhos:
  - core/subagents_mesh.py
  - scripts/ops/get_dashboard_telemetry.py
  parecer: 'Revisado contra o diff -- roteamento local :9931 e fallback :8080 preservados integralmente.'
- registro: registro-2026-11-15-malha-agentica-rotacao-hkcu-hklm
  caminhos:
  - agents/execution.py
  - core/mesh_integrations.py
  - core/subagents_mesh.py
  - infra/.env.example
  - tests/test_mesh_integrations.py
  parecer: 'Revisado contra o diff -- ServiceKeyRing HKCU/HKLM, guardas SSRF e testes anteriores preservados; estendidos com health/list_workflows/webhook_secret e fallback N8N_DEFAULT_WEBHOOK_PATH.'
- registro: registro-2026-12-05-auditor-de-calibracao-local-e-sinal-da-tarefa
  caminhos:
  - scripts/ops/saude_da_malha.py
  - tests/test_saude_da_malha.py
  parecer: 'Revisado contra o diff -- deteccao por XML do agendador e testes de tarefa registrada preservados integralmente.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - scripts/ops/autopoietic_daily_cycle.py
  parecer: 'Revisado contra o diff -- sem impacto no ciclo de benchmark ou etapas de validacao do ciclo diario.'
- registro: registro-2026-09-04-refinamento-sota-radar-telemetria-scanner-e-mcps
  caminhos:
  - scripts/ops/autopoietic_daily_cycle.py
  parecer: 'Revisado contra o diff -- radar de telemetria e fluxo principal de autopoietic_daily_cycle preservados; adicionado apenas pulso opt-in nao-bloqueante _dispatch_cycle_to_n8n ao final do ciclo.'
- registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado contra o diff -- handlers canonicos de teoria dos jogos e convergencia CFR intactos; alteracao restrita a chave opcional mesh_integrations em handle_get_system_status.'
- registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado contra o diff -- contrato de capacidades e paridade de engines preservados; apenas exposicao aditiva de mesh_integrations em /system-status.'
- registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
  caminhos:
  - scripts/ops/get_dashboard_telemetry.py
  - scripts/ops/saude_da_malha.py
  parecer: 'Revisado contra o diff -- conformidade Sonar/Ruff e contratos de telemetria e saude preservados; adicionados apenas _collect_mesh_integrations_safe e canal opt-in notificar_n8n.'
- registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado contra o diff -- blindagem Pure ASCII e harmonizacao dos handlers preservados integralmente.'
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - scripts/ops/autopoietic_daily_cycle.py
  parecer: 'Revisado contra o diff -- identidades e roteamento Tier 1 no ciclo autopoietico preservados sem alteracao.'
verificado:
- Validacao JSON de data/credential_registry.json sem erros
- Ruff check e ruff format --check limpos nos 9 modulos Python alterados (All checks passed!)
- Suite pytest direcionada (tests/test_mesh_integrations.py, tests/test_saude_da_malha.py, tests/test_subagents_mesh.py, tests/test_autopoiesis_and_context.py, tests/test_dashboard_telemetry_contagem.py, tests/test_credential_registry_ssot.py) aprovada com 55 passed e 1 skipped (PowerShell ausente no host Linux)
- Validacao Windows local no worktree -- record_gate.py e record_anchor_gate.ps1 aprovados; pytest em test_autopoiesis_and_context.py e test_credential_registry_ssot.py (13 passed, incluindo test_powershell_scripts_parse_without_syntax_errors) e 68 passed nas suites de malha/handlers/telemetria/triad
- Provisionamento e teste E2E ao vivo em trueicm.app.n8n.cloud -- 3 Data Tables, 3 Workflows publicados (webhook HTTP 200 com linha id=1 em mesh_telemetry_events e execucao Gateway Credits Brave+Gemini em trueicm_research_digests), 1 Skill local + 10 Skills sincronizadas do GitHub e 1 Agente draft validado sem erros estruturais
nao_verificado:
- Publicacao live do Chico TrueICM Ops Agent (6aqysPXJ9MiORbIL) -- pendente apenas selecao/cadastro de credencial LLM pessoal no painel do n8n Cloud
---

# Registro de Ativacao da Malha n8n Cloud e Eliminacao de Subutilizacao

- **Ponte n8n (`core/mesh_integrations.py`):** adiciona `default_webhook_path()`, `mcp_url()`, `webhook_secret()` (`X-Chico-Webhook-Secret`), `health_base()`, `check_health()`, `list_workflows()` e metadados n8n em `get_mesh_capability_snapshot()`.
- **Ciclo de vida e observabilidade (`agents/execution.py`, `core/subagents_mesh.py`, `scripts/ops/saude_da_malha.py`, `scripts/ops/autopoietic_daily_cycle.py`, `scripts/ops/get_dashboard_telemetry.py`, `api/v1/handlers.py`):** corrige o codigo morto de `N8N_DEFAULT_WEBHOOK_PATH`, adiciona despacho de falhas criticas (`custom_agent_task_failed`), canal de alerta `notificar_n8n`, pulso do ciclo autopoietico e exposicao em `/system-status` e telemetria do dashboard.
- **Governanca e infraestrutura (`data/credential_registry.json`, `infra/.env.example`, `infra/n8n/README.md`):** cataloga as variaveis n8n Cloud e documenta os ativos reais provisionados em `trueicm.app.n8n.cloud` sem expor segredos.
