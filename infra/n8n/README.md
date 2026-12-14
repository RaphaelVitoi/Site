# Chico SOTA Mesh -- Integracao n8n Cloud (`trueicm.app.n8n.cloud`)

Guia operacional da malha n8n conectada ao ecossistema `RaphaelVitoi/Site`.

## Configuracao na estacao Windows (HKCU + HKLM)

Grave as variaveis nao-secretas e segredos usando `scripts/ops/Set-EcosystemCredential.ps1` (nunca versione valores reais):

```powershell
pwsh scripts/ops/Set-EcosystemCredential.ps1 -Name N8N_API_BASE -Value "https://trueicm.app.n8n.cloud"
pwsh scripts/ops/Set-EcosystemCredential.ps1 -Name N8N_WEBHOOK_BASE -Value "https://trueicm.app.n8n.cloud/webhook"
pwsh scripts/ops/Set-EcosystemCredential.ps1 -Name N8N_DEFAULT_WEBHOOK_PATH -Value "chico-mesh-events"
pwsh scripts/ops/Set-EcosystemCredential.ps1 -Name N8N_MCP_URL -Value "https://trueicm.app.n8n.cloud/mcp-server/http"
# Segredos (informados via prompt seguro / cofre):
pwsh scripts/ops/Set-EcosystemCredential.ps1 -Name N8N_API_KEY
pwsh scripts/ops/Set-EcosystemCredential.ps1 -Name N8N_MCP_TOKEN
pwsh scripts/ops/Set-EcosystemCredential.ps1 -Name N8N_WEBHOOK_SECRET
```

## Contrato JSON do Webhook (`POST /webhook/chico-mesh-events`)

Todos os despachos (`agents/execution.py`, `core/subagents_mesh.py`, `scripts/ops/saude_da_malha.py`, `scripts/ops/autopoietic_daily_cycle.py`) enviam payload JSON padronizado:

```json
{
  "timestamp": "2026-12-14T10:30:00+00:00",
  "source": "chico_sota_mesh",
  "event_type": "custom_agent_task_completed | custom_agent_task_failed | subagent_mission_completed | mesh_health_alert | autopoietic_daily_cycle",
  "severity": "info | warning | critical",
  "task_id": "TASK-123",
  "agent": "@implementor",
  "summary": "Resumo objetivo do evento",
  "workflow_duration_ms": 420
}
```

Quando `N8N_WEBHOOK_SECRET` estiver definido, `N8NBridge` envia o header `X-Chico-Webhook-Secret`.

## Ativos Provisionados no Projeto n8n Cloud (`I8avQumq23Tqoyhy`)

- **Pasta de Workflows:** `Chico SOTA Mesh` (`pxyK2jachElN1Zap`)
- **Data Tables:**
  - `mesh_telemetry_events` (`a5CHpyquSaddNBuz`) -- eventos de ciclo de vida de tarefas, subagentes, alertas de saude e ciclo diario
  - `mesh_workflow_errors` (`XtFaiAVmx1lzq7YR`) -- falhas capturadas pelo Error Workflow compartilhado
  - `trueicm_research_digests` (`3hNTz4Etx7ckztJG`) -- digests executivos gerados pelo pipeline de pesquisa TrueICM/PMev
- **Workflows Publicados:**
  - `Chico Mesh Error Handler` (`o9YLPFOdDqHKC21t`) -- https://trueicm.app.n8n.cloud/workflow/o9YLPFOdDqHKC21t
  - `Chico Mesh Telemetry & Alerts Hub` (`1UbOEJlaZW2fisaj`) -- https://trueicm.app.n8n.cloud/workflow/1UbOEJlaZW2fisaj (endpoint `POST https://trueicm.app.n8n.cloud/webhook/chico-mesh-events`)
  - `TrueICM Research Pipeline (Gateway Credits)` (`s1fQRf9boGeykm81`) -- https://trueicm.app.n8n.cloud/workflow/s1fQRf9boGeykm81 (usa Brave Search + Google Gemini via n8n Gateway Credits)
- **Skill de Projeto (MCP):** `chico-mesh-trueicm-ops` (`skill_XPKhMtPh97fUw1jA`)
- **Fonte GitHub de Skills Sincronizadas:** `RaphaelVitoi/Site / .agents/skills` (`01a27427-2888-73ba-8cf8-0eb51f7ab3de`) -- 10 skills com veredito `pass` importadas (`data-analyst-sota`, `exa-search-engine`, `fractal-delegation`, `marionetista`, `montecarlo-integrado`, `pmev-game-theory-engine`, `session-impact-evaluator`, `site-session-handoff`, `sota-quality-gate`, `timesfm-forecasting`)
- **Agente (Rascunho Validado):** `Chico TrueICM Ops Agent` (`6aqysPXJ9MiORbIL`) -- https://trueicm.app.n8n.cloud/projects/I8avQumq23Tqoyhy/agents/6aqysPXJ9MiORbIL (tools e skill validados sem erros; pendente apenas selecao da credencial LLM no painel para publicar)
