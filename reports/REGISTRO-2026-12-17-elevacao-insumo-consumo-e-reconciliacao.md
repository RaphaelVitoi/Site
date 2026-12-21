---
id: registro-2026-12-17-elevacao-insumo-consumo-e-reconciliacao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-17T10:20:45-03:00"
atualizado_em: "2026-12-17T10:20:45-03:00"
classes:
  - interno
  - sota
  - medido
caminhos:
  - .agents/rules/decision-roi-framework.md
  - .agents/skills/montecarlo-integrado/SKILL.md
  - .claude/GOVERNANCA/COSMOVISAO.md
  - CLAUDE.md
  - PENDENCIA_COMMIT_SCHTASKS.md
  - api/v1/handlers.py
  - core/decision_roi_engine.py
  - data/credential_registry.json
  - data/engine_capabilities.json
  - docs/ARQUITETURA_PADRAO_OURO_SOTA_2026.md
  - docs/POOLS-DE-CHAVES.md
  - docs/triad/stitch_agent.md
  - engine/dream_timesfm_forecaster.py
  - engine/skills_mcp_server.py
  - engine/stitch_bridge.py
  - frontend/package.json
  - frontend/src/app/(lab)/templo/s1-cascade/layout.tsx
  - frontend/src/app/(lab)/templo/s1-cascade/page.tsx
  - frontend/src/app/(lab)/templo/s1-cascade/types.ts
  - frontend/src/app/api/sota/s1/probe/route.ts
  - llm/gemini_decisions.py
  - llm/laya_solver_adapter.py
  - package-lock.json
  - package.json
  - pyproject.toml
  - reports/REGISTRO-2026-12-16-auditoria-canonicos-cosmovisao-modus-claude.md
  - reports/REGISTRO-2026-12-16-migracao-gemini-decision-2.md
  - reports/REGISTRO-2026-12-17-elevacao-insumo-consumo-e-reconciliacao.md
  - reports/agent-calibration/daily/2026-12-16.json
  - reports/agent-calibration/daily/2026-12-17.json
  - reports/agent-calibration/daily/2026-12-17.md
  - reports/agent-calibration/daily/ritual-2330-2026-12-17.jsonl
  - reports/agent-calibration/daily/ritual-2330-2026-12-17.md
  - requirements.txt
  - scripts/cli/commands/agent_audit_routine.py
  - tests/test_api_game_theory_handlers.py
  - tests/test_engine_capability_registry.py
  - tests/test_gemini_decisions_decision2.py
  - tests/test_laya_fase5_solver_adapter.py
  - tests/test_s1_cascade_evolution.py
  - uv.lock
referencias_nao_resolviveis:
  - nucleo/rules_ssot/kernel.md
  - tests/test_sota_agentic_engine.py
verificado:
  - "uv lock --check exit 0 (285 pacotes resolvidos); uv sync --all-extras
    --all-groups e uv pip check verdes"
  - "npm install/update: 0 vulnerabilidades; @tanstack/react-virtual 3.15.0 ->
    3.15.3 no lock e node_modules"
  - "pytest -n 2 --dist loadfile nos arquivos afetados: verde com guarda SOTA 0
    erros/0 warnings"
  - "ruff check e ruff format --check limpos nos 3 arquivos Python alterados;
    pyright 0 errors/0 warnings nos 3"
  - "frontend npm run typecheck (tsc -p tsconfig.audit.json) exit 0"
  - "raiz: 56 passed (limites de contexto, nucleo compartilhado, divida
    declarada, skills hygiene, portao plugin MCP); sync_rules_ssot.py
    --verificar OK; sincronizar_nucleo.py --verificar exit 0 com 4 dividas
    declaradas de antigravity; enforce_skills_hygiene.py --check OK"
  - "markdownlint em PENDENCIA_COMMIT_SCHTASKS.md limpo (MD032 corrigido)"
  - "requirements.txt espelha os pisos de pyproject.toml (google-genai>=3.11.1,
    typer>=0.29.4); tests/test_requirements_sync.py verde"
nao_verificado:
  - "suite integral Python do Site (roda no pre-commit via suite_verde, com
    cache por arvore)"
  - "eslint global do frontend: 1 achado pre-existente em artefato gitignored
    frontend/.test-types/src/components/analytics/ErrorBoundary.d.ts (fora do
    diff); arquivos alterados limpos"
  - "suite jest completa do frontend nao executada nesta rodada; typecheck verde"
  - "chamada HTTP live de decisao nao repetida nesta rodada (mantida a medicao
    de 2026-12-16)"
  - "tests/test_sota_agentic_engine.py da raiz nao coletado (duckdb ausente na
    .venv da raiz)"
---

# Elevacao de insumo e consumo — Registro 2026-12-17

## Delta

- **Insumo Python (`pyproject.toml`, `requirements.txt`, `uv.lock`):** pisos
  elevados para `google-genai>=3.11.1`, `typer>=0.29.4`,
  `types-psutil>=7.2.2.20261217`, `types-PyYAML>=6.0.12.20261217`,
  `hypothesis>=6.177.1`, `schemathesis>=4.36.3`, `opentelemetry-sdk>=1.46.2`,
  `opentelemetry-exporter-otlp>=1.46.2`, `openai>=3.72.0`, `anthropic>=2.22.0`;
  `uv lock` com 18 versoes atualizadas (inclui transitivas OTel `0.67b1` ->
  `0.67b2`) e `uv sync --all-extras --all-groups` no `.venv`.
- **`tenacity` mantido em `>=9.1.4`:** `google-genai` 3.11.1 ainda exige
  `tenacity<9.2.0,>=8.2.3`; piso `>=9.2.1` tornaria a resolucao insoluvel.
  Comentario re-medido em 2026-12-17.
- **Insumo npm (`package.json`, `frontend/package.json`, `package-lock.json`):**
  `@next/bundle-analyzer@^16.5.3`, `lighthouse@13.9.0`, `turbo@2.11.17`,
  `vega@^6.4.3`, familia Next `16.5.3` (`next`, `eslint-config-next`,
  `@next/eslint-plugin-next`, `@next/swc-*`), `eslint@10.17.0`,
  `@types/react@19.3.4`, `postcss@8.5.35` nos overrides;
  `npm update @tanstack/react-virtual` 3.15.0 -> 3.15.3 (lock + `node_modules`).
  `@typescript/native` (alias `npm:typescript@^7.0.2`) e `ws@^8.23.3` ja estavam
  no topo. Majors (`mermaid` 13, `prisma` 8-rc, `next-auth` 4) nao tocados.
- **Fechamento da migracao `gemini-decision-2`:** envelope iniciado em
  2026-12-16 (registro proprio) com os fixes de tipagem (`cast("Any", client)`
  em `tests/test_gemini_decisions_decision2.py`), assinatura
  `session: aiohttp.ClientSession | None` em `api/v1/handlers.py`, reconciliacao
  da rota `agent route` com o ICM vivo (`core.skill_router`) em
  `scripts/cli/commands/agent_audit_routine.py` e correcao MD032 em
  `PENDENCIA_COMMIT_SCHTASKS.md`.
- **Lastro diario:** relatorios de calibracao diaria de 2026-12-16/17 e rituais
  23:30 incluidos no envelope.
- **Harmonizacao raiz:** metade-raiz da migracao `gemini-decision-2`
  (`CLAUDE.md`, `COSMOVISAO_MALHA_SOTA_v8_GOLD.md`, `GEMINI.md`,
  `MODUS_OPERANDI.md`, `nucleo/rules_ssot/kernel.md`,
  `decision-roi-framework.md`, `sync_rules_ssot.py`) e snapshots
  `reports/saude_mcp` de 2026-12-17.

## Verificacao

- `uv lock --check` exit 0; `uv pip check` verde.
- `pytest -n 2 --dist loadfile` nos arquivos afetados: verde (guarda SOTA 0
  erros / 0 warnings).
- `ruff check` e `ruff format --check` limpos nos 3 arquivos Python alterados;
  `pyright` 0 erros / 0 warnings nos 3.
- `frontend`: `npm run typecheck` exit 0; `npm run lint` acusa apenas 1 erro
  pre-existente em `frontend/.test-types/.../ErrorBoundary.d.ts` (diretorio
  gerado e gitignored, fora do diff).
- Raiz: 56 passed; `sync_rules_ssot.py --verificar` OK;
  `sincronizar_nucleo.py --verificar` exit 0 (4 dividas declaradas de
  antigravity); `enforce_skills_hygiene.py --check` OK.
- `markdownlint` limpo em `PENDENCIA_COMMIT_SCHTASKS.md`.

## Nao verificado

- Suite integral Python do Site: medida pelo pre-commit (`suite_verde.py`, cache
  por arvore).
- `eslint` global do frontend: achado pre-existente em artefato gerado
  gitignored.
- Suite jest completa do frontend e nova chamada HTTP live de decisao.
- `tests/test_sota_agentic_engine.py` da raiz (depende de `duckdb`, ausente na
  `.venv` da raiz).
