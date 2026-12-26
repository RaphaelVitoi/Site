> Referência integral sob demanda de `data-analyst-sota` (fundida de `mcp-toolbox-database` em 2026-12-25).

---
name: mcp-toolbox-database
description: "Runbook Google Cloud MCP Toolbox for Databases (toolbox.exe, tools.yaml, SQLite/Postgres/BigQuery, guardrails Windows)."
metadata:
  hermes:
    tags: ['mcp', 'toolbox', 'database', 'google', 'postgres', 'sqlite']
    category: mcp
    related_skills: ['data-analyst-sota', 'shared-mcp-gateway']
---

# Google Cloud MCP Toolbox for Databases

- **Repo:** [googleapis/mcp-toolbox](https://github.com/googleapis/mcp-toolbox) · **Pacote:** `@toolbox-sdk/server@>=0.26.0` · **Binário:** `toolbox v1.9.0+`
- **Config canônica:** `C:\Users\rapha\.gemini\config\tools.yaml`

## 1. Regra Windows (Evitar `ERROR_INVALID_FUNCTION`)

> [!CAUTION]
> Nunca aponte `--config` (ou legado `--tools-file`) para um **diretório** — no Windows o Go retorna `Incorrect function` e derruba o servidor com `EOF`.

- Arquivo único: `--config=C:\Users\rapha\.gemini\config\tools.yaml`
- Múltiplos arquivos: `--configs=file1.yaml,file2.yaml`
- Diretório: `--config-folder=C:\Users\rapha\.gemini\config\tools_dir`
- Pré-construído: `--prebuilt=postgres` ou `--prebuilt=bigquery`

## 2. Registro STDIO (`mcp_config.json`)

```json
"mcp-toolbox-for-databases": {
  "command": "C:\\Users\\rapha\\.gemini\\bin\\toolbox.exe",
  "args": [
    "--config=C:\\Users\\rapha\\.gemini\\config\\tools.yaml",
    "--allowed-origins=http://localhost,http://127.0.0.1",
    "--allowed-hosts=localhost,127.0.0.1",
    "--stdio",
    "--user-agent-metadata=antigravity"
  ]
}
```

## 3. Exemplo `tools.yaml`

```yaml
sources:
  supabase_postgres:
    type: postgres
    host: ${SUPABASE_DB_HOST:-localhost}
    port: 5432
    database: postgres
    user: ${SUPABASE_DB_USER:-postgres}
    password: ${SUPABASE_DB_PASSWORD}
    sslmode: require
    pool: { max_conns: 10, min_conns: 2 }
  local_analytics_sqlite:
    type: sqlite
    database: "C:/Users/rapha/.gemini/Site/data/telemetry.db"

tools:
  execute_telemetry_query:
    source: local_analytics_sqlite
    statement: "SELECT * FROM sessions ORDER BY timestamp DESC LIMIT :limit;"
    parameters:
      - { name: limit, type: integer, description: "Max registros" }
```

## 4. Guardrails de Segurança

1. **`--allowed-origins`:** sem curinga `*`; em dev HTTP use `http://localhost:3000`.
2. **`--allowed-hosts`:** restringir a `127.0.0.1,localhost` (anti-DNS rebinding).
3. **`--sql-commenter`:** injeta agente/modelo/task ID nos comentários SQL.
4. **Least privilege:** credenciais analíticas apenas com `SELECT` ou protegidas por RLS.
