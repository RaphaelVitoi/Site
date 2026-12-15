---
name: sota-server-lifecycle-warmup
description:
  "Orquestra build Turbopack, higienizacao de porta 3000 e warmup do Site
  (17042/3000). NAO carregar antes de rodar sonda rapida de saude; para Gateway
  MCP 8933/8931 use shared-mcp-gateway."
metadata:
  hermes:
    tags: ["server", "lifecycle", "warmup", "sota"]
    category: devops
    related_skills: ["sota-quality-gate"]
---

# SKILL: SOTA Server Lifecycle & Warmup (`Site`)

> **Escopo estrito:** Backend Aiohttp (`17042`) e Frontend Next.js 16 (`3000`)
> do `Site`. Para Gateway MCP (`8933`) e Playwright (`8931`), use
> `shared-mcp-gateway`.

## 1. Comando Unico Idempotente (Probe -> Clean -> Start)

Execute o script canonico
[`Ensure-SiteHealthy.ps1`](../../../scripts/ops/Ensure-SiteHealthy.ps1) — ele
sonda `:17042/ping` e `:3000/api/auth/session` antes de tocar em qualquer
processo:

```powershell
# Sonda rapida read-only (sai 0 se saudavel, 1 se caido):
pwsh -NoProfile -File scripts/ops/Ensure-SiteHealthy.ps1 -ProbeOnly

# Auto-cura idempotente (nao faz nada se ambos estiverem saudaveis):
pwsh -NoProfile -File scripts/ops/Ensure-SiteHealthy.ps1

# Rebuild de workers/Turbopack + reinicio limpo da porta 3000:
pwsh -NoProfile -File scripts/ops/Ensure-SiteHealthy.ps1 -CleanBuild
```

## 2. Matriz de Portas & Invariantes

| Servico              |  Porta  | Script Subjacente                     | Contrato de Saude                                          |
| :------------------- | :-----: | :------------------------------------ | :--------------------------------------------------------- |
| **Backend Aiohttp**  | `17042` | `scripts/ops/ensure-dev-backend.mjs`  | `GET http://127.0.0.1:17042/ping` -> `{"status":"PONG"}`   |
| **Frontend Next.js** | `3000`  | `scripts/ops/ensure-dev-frontend.mjs` | `GET http://localhost:3000/api/auth/session` -> HTTP `200` |
| **Playwright QA**    | `3100`  | `playwright.quality.config.ts`        | Porta isolada da suite E2E                                 |

- Nunca encadear `&&` no PowerShell 5.1; use `-CleanBuild` para recompilar
  `tsconfig.worker.json` + Next.js antes de subir.
- **Referências TS sempre buildadas no warmup:** rode `tsc -b tsconfig.json`
  (build mode cobre worker+test+main) antes de declarar o frontend saudável —
  mirrors/IDE (TypeHealth) cobram as saídas declaradas das referências e
  reportam TS6305 quando faltam. Coerência obrigatória: `tsBuildInfoFile` dentro
  do `outDir` limpo pelo Next (`.next/`) ou fora dele junto de saídas fora dele;
  buildinfo órfão gera "up to date" falso com saídas ausentes (medido
  2026-12-15: 374 TS6305).
- Se `:17042` e `:3000` ja retornarem OK na sonda, **PARE imediatamente** sem
  reiniciar.
