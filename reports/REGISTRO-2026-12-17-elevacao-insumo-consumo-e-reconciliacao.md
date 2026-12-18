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
revisoes_de_ancora:
  - registro: "plan-dependency-boundary-reconciliation-2026-09-01"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "handoff-2026-10-08-auditoria-e-remediacao-backend"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "handoff-2026-10-24-remediacao-dependabot-e-integridade-sota"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "handoff-2026-11-15-translategemma-timesfm-laya-roi"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "handoff-2026-12-09-biblioteca-formato"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "plano-laya-integracao-s1s2-pmev-2026-09-20"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-09-09-remediacao-dependabot-httpx2"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-04-remediacao-dependabot-pypdf"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-08-auditoria-e-remediacao-backend"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-13-remediacao-dependabot-e-offload-strata"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-18-remediacao-dependabot-e-renovacao-axe"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-08-elevacao-dependencias-regex-e-laya"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-09-elevacao-dependencias-e-fork-eigen"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-10-bump-deps-e-extra-paths-pylance"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-10-google-genai-3-1-0"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-11-elevacao-typer-types-knip-harmonizacao"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-14-laya-pylint-e-refactors-sonar"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-17-elevacao-deps-google-genai-openai"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-17-fase-3-backend-estrutural-sota"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-17-saneamento-deps-lint-typecheck-build"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-18-saneamento-sonarlint-pyright-e-deps"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-06-fase1-modularizacao-e-deps"
    caminhos: ["scripts/cli/commands/agent_audit_routine.py", "uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-07-sonarlint-12achados-deps"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-08-google-genai-3-8-0"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-08-sonar-a11y-deps"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-09-python3153-sonar-automacoes"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-10-deps-hypothesis-tenacity"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-11-deps-bumps-guard-cp315"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-12-openai-3-68-0"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-12-reconciliacao-render-vegalite"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-13-sonarlint-deps-e-reconciliacao-ancoras"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-15-bumps2-reconciliacao"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-15-deps-md032-reconciliacao"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-15-solvers-reconciliacao"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-16-integracao-total-dois-repositorios"
    caminhos: ["scripts/cli/commands/agent_audit_routine.py", "uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "validacao-2026-11-27-omnikernel-v1-1-ab-benchmark"
    caminhos: ["uv.lock"]
    parecer:
      "Revisao de 2026-12-17 (envelope do Tier 0): elevacao de insumo/consumo
      (pins Python e npm com uv.lock e package-lock) e reconciliacao de rotas
      ICM; o achado historico permanece ancorado nos mesmos caminhos, sem
      invalidacao."
  - registro: "registro-2026-12-17-elevacao-insumo-consumo-e-reconciliacao"
    caminhos:
      - reports/agent-calibration/daily/2026-12-17.md
      - reports/agent-calibration/daily/ritual-2330-2026-12-17.jsonl
      - reports/agent-calibration/daily/ritual-2330-2026-12-17.md
    parecer:
      "Revisao de 2026-12-18: as tres saidas diarias de 17/12 foram regravadas
      pelo ritual 2330 (marcos 5, artefatos 35, anomalias zeradas e referencia
      de ultima auditoria corrigida para 2026-12-16); o achado historico segue
      valido nos mesmos caminhos."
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
