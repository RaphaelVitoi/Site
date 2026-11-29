---
title: "SCRIPTS E COMANDOS DASHBOARD"
type: operational
status: active
owner: site-governance
updated_at: 2026-11-29
---

# SCRIPTS E COMANDOS DASHBOARD

> **Ponteiro verificado em 2026-11-29.** Este arquivo substitui a tabela curada
> de 2026-03-28, que divergia do repositorio (15 scripts inexistentes listados
> como OK). Fontes vivas:
>
> - Comandos `nexus-*` e painel do CEO:
>   [`../../docs/SCRIPTS_E_COMANDOS_DASHBOARD.md`](../../docs/SCRIPTS_E_COMANDOS_DASHBOARD.md)
>   (gerado por `scripts/routines/invoke_scripts_dashboard.ps1` — nao editar a
>   mao; rode `nexus-scripts-refresh`).
> - Jobs agendados do skillmaster:
>   `../../scripts/maintenance/skillmaster_config.json`.
> - Perfis e comandos do shell: `nexus.ps1`, `do.ps1`, `dashboard.ps1` na raiz.

Legenda semantica: [VERDE]=operacao estavel | [CIANO]=infra/core |
[AMARELO]=manutencao | [MAGENTA]=analise/utilidade | [VERMELHO]=acao
destrutiva/sensivel.

## 1) Comandos Principais (verificados)

| Cor        | Comando                               | Funcao                               | Backend                                         |
| ---------- | ------------------------------------- | ------------------------------------ | ----------------------------------------------- |
| [VERDE]    | `nexus "<tarefa>"`                    | Enfileira tarefa para o orquestrador | `task_executor.py db-add`                       |
| [CIANO]    | `nexus-status`                        | Fila, orcamento e status             | `task_executor.py`                              |
| [VERDE]    | `nexus-list`                          | Lista tarefas recentes               | `task_executor.py db-get`                       |
| [AMARELO]  | `nexus-keys`                          | Audita pools de chaves               | `task_executor.py check-keys`                   |
| [VERDE]    | `nexus-watchdog`                      | Taxa de falhas e metricas            | `task_executor.py watchdog`                     |
| [VERDE]    | `start-worker [-Force] [-Background]` | Worker + API local                   | `scripts/ops/` (ver SSOT de lifecycle)          |
| [VERMELHO] | `stop-worker`                         | Para worker com seguranca            | `.nexus_worker.pid`                             |
| [AMARELO]  | `nexus-backup-full`                   | Backup total                         | `scripts/utils/invoke_full_backup.ps1`          |
| [CIANO]    | `nexus-scripts-refresh`               | Regenera dashboard vivo              | `scripts/routines/invoke_scripts_dashboard.ps1` |

Para a lista completa de comandos `nexus-*`/`sota-*`/`ask`, consultar o
dashboard vivo em `docs/` — este arquivo nao a duplica.

## 2) Scripts Operacionais Ativos (verificados em 2026-11-29)

| Cor       | Categoria   | Script                                                                                   | Uso atual                                                               |
| --------- | ----------- | ---------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| [CIANO]   | Core        | `do.ps1`                                                                                 | Membrana principal (audit/setup/schedule/checkdb)                       |
| [CIANO]   | Core        | `nexus.ps1`                                                                              | Perfil de comandos nexus-*                                              |
| [CIANO]   | Core        | `dashboard.ps1`                                                                          | Painel interativo                                                       |
| [CIANO]   | Core        | `task_executor.py`                                                                       | Worker, API local, fila e roteamento                                    |
| [CIANO]   | Core        | `memory_rag.py`                                                                          | Ingestao/consulta da memoria vetorial                                   |
| [CIANO]   | Setup       | `scripts/setup/Setup-NexusProfile.ps1`                                                   | Instala comandos nexus-* no profile                                     |
| [CIANO]   | Setup       | `scripts/setup/compile_tensor_engine.ps1`                                                | Compilacao do tensor engine                                             |
| [CIANO]   | Routine     | `scripts/routines/invoke_scripts_dashboard.ps1`                                          | Gerador do dashboard vivo                                               |
| [CIANO]   | Routine     | `scripts/routines/invoke_sota_audit.ps1`                                                 | Auditoria SOTA sob demanda                                              |
| [CIANO]   | Routine     | `scripts/routines/Invoke-MonthlyAudit.ps1`                                               | Auditoria mensal                                                        |
| [CIANO]   | Routine     | `scripts/routines/audit_monthly_modus_operandi_and_routing.py`                           | Auditoria de modus operandi e roteamento                                |
| [CIANO]   | Routine     | `scripts/routines/sync_agents_reality.ps1`                                               | Sincronia de agentes/contexto                                           |
| [AMARELO] | Maintenance | `scripts/maintenance/invoke_db_integrity_check.ps1`                                      | Integridade de banco com relatorio                                      |
| [AMARELO] | Maintenance | `scripts/maintenance/skillmaster_config.json`                                            | Jobs agendados do skillmaster (db-purge, rag-ingest, sentinela, treino) |
| [MAGENTA] | Utility     | `scripts/utils/network_diagnostic.py`                                                    | Diagnostico de conectividade de APIs                                    |
| [MAGENTA] | Utility     | `scripts/utils/invoke_full_backup.ps1`                                                   | Backup ZIP absoluto do projeto                                          |
| [MAGENTA] | Utility     | `scripts/utils/convert_docx_to_markdown.py`, `extract_docx_media.py`, `read_any_docx.py` | Pipeline documental                                                     |
| [VERDE]   | Ops         | `scripts/ops/Invoke-SotaServerLifecycle.ps1`                                             | Orquestra ciclo de vida dos servidores SOTA                             |
| [VERDE]   | Ops         | `scripts/ops/suite_verde.py`, `suite_isolada.py`                                         | Suites de verificacao                                                   |
| [VERDE]   | Ops         | `scripts/ops/saude_da_malha.py`                                                          | Saude da malha de agentes                                               |

## 3) Removidos / Legado (nao usar)

Os seguintes caminhos existiam na tabela de 2026-03-28 e **nao existem** no
repositorio atual — nao invocar:

- `scripts/routines/invoke_daily_backup.ps1`, `invoke_weekly_audit.ps1`,
  `invoke_weekly_report.ps1`, `invoke_db_vacuum.ps1`,
  `Invoke-ContextAssembler.ps1`, `sync_consciousness.ps1`
- `scripts/maintenance/cleanup.ps1`, `backup_config.ps1`,
  `run_cleanup_sota.ps1`, `run_skillmaster_cron.ps1`,
  `run_maverick_sentinel.ps1`, `run_organizador_maintenance.ps1`
- `scripts/utils/safeguard_system.ps1`, `run_maverick_sentinel.ps1`
- `scripts/ops/start_frontend.ps1`, `start_worker.ps1`
- `scripts/setup/Schedule-MaintenanceTasks.ps1`, `Set-AgentEnvironment.ps1`
- `scripts/_legacy/*` (curadoria antiga; destinos tambem ausentes)

Substitutos vivos: jobs agendados em `skillmaster_config.json`, auditorias em
`scripts/routines/` e `scripts/ops/`, lifecycle em
`Invoke-SotaServerLifecycle.ps1`.

## 4) Operacao Rapida

```powershell
nexus-keys
nexus-scripts-refresh
nexus-scripts
```
