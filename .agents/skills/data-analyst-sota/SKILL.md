---
name: data-analyst-sota
description: "Analista de dados local-first (SQL, SQLite/FTS5, Postgres/Neon/Supabase, BigQuery, TimesFM) e runbook MCP Toolbox (toolbox.exe, tools.yaml)."
argument-hint: "[pergunta de dados ou escopo da analise]"
allowed-tools:
  - read
  - grep
  - glob
  - exec
triggers:
  - user
  - model
metadata:
  hermes:
    tags: ["data", "analyst", "dana", "sql", "bigquery", "mcp-toolbox", "visualization"]
    category: data-science
    related_skills: ["timesfm-forecasting", "poker-pmev-knowledge-engine", "shared-mcp-gateway"]
---

# Data Analyst SOTA (Local-First) & MCP Toolbox

Dado que pode ficar local, fica local (custo zero, privado, auditável).

## 1. Decisor de Rota

| Necessidade | Rota |
| :--- | :--- |
| SQLite local, FTS5, telemetria do Site | **Local** (esta skill) |
| BigQuery / GCP | Skills `bigquery-*` (`~/.copilot/skills`) + MCP Toolbox |
| Postgres / Supabase / Neon | `mcp-server-neon`, `supabase` / `supabase-write` |
| Forecasting de séries temporais | `timesfm-forecasting` (zero-shot local) |
| DANA cloud | Somente se o dado já vive na org Devin e o plano for pago |

## 2. Fontes Locais & MCP Toolbox (`:8933`)

- `mcp-toolbox-for-databases` (Gateway `:8933`): `discovery_tree.db`, `dream_history.db` e `C:\Users\rapha\.gemini\config\tools.yaml` (`@toolbox-sdk/server@>=0.26.0`, `toolbox v1.9.0+`).
  - **Regra Windows (`ERROR_INVALID_FUNCTION`):** nunca aponte `--config` (ou legado `--tools-file`) para um **diretório**. Use `--config=file.yaml`, `--configs=a.yaml,b.yaml`, `--config-folder=dir` ou `--prebuilt=postgres|bigquery`.
  - Runbook completo (STDIO `mcp_config.json`, `tools.yaml`, guardrails `--allowed-origins`/`--allowed-hosts`/`--sql-commenter`/RLS): [references/mcp-toolbox-runbook.md](./references/mcp-toolbox-runbook.md).
- `poker-pmev-knowledge-engine`: corpus Poker/PMev em SQLite FTS5.
- `memory/notepad_memory.py`, `memory_rag.py`: memória agêntica.
- `data/task_queue.db`, `reports/agent-calibration/*.jsonl`: telemetria operacional.

## 3. Disciplina de Análise & SQL

- **Métrica e período explícitos** (relativo assume UTC); definir fórmula de negócio upfront.
- **Comparação obrigatória:** período atual vs. anterior (desvio >15% é sinal).
- **SQL parametrizado** — nunca concatenar entrada do usuário; exibir sempre a query exata.

## 4. Fluxo (6 passos)

1. Classificar (lookup, agregação, join, série temporal, anomalia).
2. Selecionar fonte mais próxima do dado (SQLite > Neon > Supabase > BigQuery).
3. Redigir SQL parametrizado.
4. Executar via MCP ou `.venv/Scripts/python.exe` (`sqlite3`/`psycopg`).
5. Visualizar se pedido (matplotlib/seaborn; `timesfm-forecasting` para previsão).
6. Persistir schema/regra/caveat novo em `Site/memory/`.

## 5. Saída Padrão

`## Analise` (resumo) · `## Query` (bloco `sql` exato) · `## Numeros-chave` · `## Insights`.

## 6. Proibições

- Nunca enviar dados privados para API externa de análise sem autorização do Tier 0.
- Nunca rodar SQL destrutivo (`DROP`/`TRUNCATE`/`DELETE` sem `WHERE`).
- Nunca gerar gráfico com dados placeholder/não medidos.
