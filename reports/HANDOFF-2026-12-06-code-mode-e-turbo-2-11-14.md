---
id: handoff-2026-12-06-code-mode-e-turbo-2-11-14
tipo: handoff
escopo: Site -- Implementacao completa Code Mode + Tool Retrieval (Site/code_mode, MCP cm_*, CLI nexus code-mode, Spec) e
  atualizacao/harmonizacao turbo 2.11.13 -> 2.11.14
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-12-06T05:51:30-03:00'
atualizado_em: '2026-12-06T05:51:30-03:00'
commit: HEAD
classes:
- interno
- handoff
- medido
- code-mode
- governanca
caminhos:
- .gitignore
- Dockerfile
- code_mode/__init__.py
- code_mode/benchmark.py
- code_mode/config.py
- code_mode/ecosystem_tools.py
- code_mode/file_slicing.py
- code_mode/interactions_worker.py
- code_mode/mcp_tools.py
- code_mode/registry.py
- code_mode/sandbox.py
- code_mode/service.py
- docs/designs/SPEC_CODE_MODE_GATEWAY.md
- engine/skills_mcp_server.py
- package-lock.json
- package.json
- pyproject.toml
- reports/HANDOFF-2026-12-06-code-mode-e-turbo-2-11-14.md
- reports/agent-calibration/feedback-ledger.jsonl
- scripts/cli/nexus.py
- scripts/setup/Setup-NexusProfile.ps1
- tests/code_mode/__init__.py
- tests/code_mode/test_file_slicing.py
- tests/code_mode/test_interactions_worker.py
- tests/code_mode/test_mcp_and_benchmark.py
- tests/code_mode/test_registry_and_discovery.py
- tests/code_mode/test_sandbox_security.py
- tests/fixtures/nexus_profile_template.ps1
- turbo.json
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Gemini 4 Hydrogen
  orquestrador: Gemini 4 Neon
  veiculo: antigravity
  modelo_calibracao: orchestrator:gemini-4-neon+gemini-4-hydrogen
  tier: '1'
  supervisao: assistida
  sessao: ae6618d1-4e9d-4ac3-bf15-3949ed0a3b79
  inicio_sessao: '2026-12-06T05:29:41-03:00'
  data_das_medicoes: '2026-12-06'
verificado:
- 'pytest tests/code_mode -q: 24 passed em 9.83s (0 erros, 0 warnings)'
- 'pytest tests/test_skills_library_icm.py tests/control_plane -q: 46 passed em 18.39s (0 erros, 0 warnings)'
- 'ruff check e ruff format --check em code_mode, tests/code_mode, engine/skills_mcp_server.py, scripts/cli/nexus.py: 0 erros,
  17 arquivos formatados'
- 'pyright (standard) em code_mode e engine/skills_mcp_server.py: 0 erros, 0 warnings'
- 'nexus code-mode benchmark --iterations 3: 238.545 -> 84.805 -> 2.718 tokens (-98.86% vs Convencional, -96.80% vs Retrieval-only),
  20 RPCs na sandbox win32_job_object, p50=783.52 ms, p95=834.06 ms, 100% determinismo'
- 'Smoke MCP stdio JSON-RPC (engine/skills_mcp_server.py): 15 tools expostas incluindo cm_search_tools, cm_describe_tools,
  cm_run_code, cm_slice_document'
- npm install + npx turbo --version (2.11.14) + npx turbo run lint --dry=json (TURBO_DRY_RUN=OK) + npm audit --audit-level=low
  (0 vulnerabilities)
- 'Register-AgentCalibrationFeedback.ps1 (Score=9.9, seq=110) + Test-AgentCalibrationLedger.ps1: valid (111 registros, tail
  d0ad367ce2796a6afb0a221ae7b7f5cfae418ca72b4be6fc6f0d8c98628759c9)'
nao_verificado:
- Chamada paga em producao contra Gemini Interactions API v1beta (coberta por testes hermeticos com cliente mockado em tests/code_mode/test_interactions_worker.py)
- Execucao remota de GitHub Actions CI apos git push
revisoes_de_ancora:
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: auditoria-2026-08-31-protocolos-handoff-git-clippy-e-relatorios
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: auditoria-cwv-lighthouse-2026-09-01
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: auditoria-2026-10-08-integralidade-backend
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  caminhos:
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: frente-3-2026-08-29-guard-tri-camada
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-08-29-diagnostico-de-memoria
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-08-29-governanca-8tiers-vulnerabilidades-subagents
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-08-29-guard-corrigido-e-heranca
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-08-29-roteamento-memoria-e-guard
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-08-30-auditoria-malha-agentica-e-trava-de-lfs
  caminhos:
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-08-30-sanitizacao-linter-e-homeostase-total
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-08-31-saneamento-linters-e-estabilizacao-core-e-api
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-09-30-expurgo-de-modelos-obsoletos-harmonizacao-qwen-e-calibracao
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - package-lock.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - pyproject.toml
  - scripts/cli/nexus.py
  - scripts/setup/Setup-NexusProfile.ps1
  - tests/fixtures/nexus_profile_template.ps1
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  caminhos:
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
  caminhos:
  - package-lock.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: handoff-2026-11-29-deps-calibracao-e-hub-files
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-08-29-sota-triad-mesh-integracao
  caminhos:
  - scripts/cli/nexus.py
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-04-lighthouse-certificado-e-o-certificado-que-nao-viajava
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-05-saneamento-nexus-ollama-e-auto-diagnostico
  caminhos:
  - scripts/cli/nexus.py
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-07-padronizacao-sistemica-markdownlint
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-07-procedencia-do-timesfm-e-json-do-cli
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-08-ruff-format-e-o-ci-vermelho
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-09-actionlint-e-a-fronteira-do-submodulo
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-09-prisma-generate-e-o-typecheck-do-ci
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-09-remediacao-dependabot-httpx2
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-10-importacao-visivel-hh-hrc
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-10-publicacao-inputs-mtt
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-14-benchmark-icm-chipev-em-hand-history-e-next-env
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - package-lock.json
  - package.json
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-18-dashboard-notificacoes-e-recomendacoes-acionaveis
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-18-saneamento-token-budget-e-harmonizacao-timesfm30
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-19-warning-sem-backtracking
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: 2026-09-22-auditoria-frontend-4-itens
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-24-correcao-markup-rich-e-wrappers-cli
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-24-refino-vram-atalhos-ceo-dashboard
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-24-retificacao-hardware-gpu-amd-vulkan
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-09-30-expurgo-de-modelos-obsoletos-e-reconciliacao-de-ancoras
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-04-remediacao-dependabot-pypdf
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-06-strata-moe-125b-e-dashboard-nexus
  caminhos:
  - scripts/cli/nexus.py
  - scripts/setup/Setup-NexusProfile.ps1
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - package-lock.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-19-saneamento-sonarqube-timesfm-e-a11y
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-19-verificacao-neural-timesfm-e-evolucao-ecossistema
  caminhos:
  - scripts/cli/nexus.py
  - scripts/setup/Setup-NexusProfile.ps1
  - tests/fixtures/nexus_profile_template.ps1
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-20-saneamento-quality-gate-ascii-e-reconciliacao-de-ancoras
  caminhos:
  - scripts/cli/nexus.py
  - tests/fixtures/nexus_profile_template.ps1
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
  caminhos:
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-08-integracao-sota-suite-antigravity-sdk-cli-acp
  caminhos:
  - scripts/cli/nexus.py
  - scripts/setup/Setup-NexusProfile.ps1
  - tests/fixtures/nexus_profile_template.ps1
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-08-refinamento-sonarlint-e-code-review-triage
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-08-saneamento-code-review-triage
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-09-automacao-modelos-locais-ollama-e-subagentes
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-10-google-genai-3-1-0
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-10-lock-bundle-analyzer-16-4-6
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-12-gitignore-claude-symlinks
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-12-gitignore-history-e-extensions
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-12-review-sweeps-endurecimento-sota
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-14-llama-cpp-b12387-router-9931
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-15-harmonizacao-sota-champions-seguranca
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
  caminhos:
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-17-elevacao-deps-google-genai-openai
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-17-fase-3-backend-estrutural-sota
  caminhos:
  - pyproject.toml
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  caminhos:
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
  caminhos:
  - .gitignore
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
  caminhos:
  - package-lock.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
  caminhos:
  - engine/skills_mcp_server.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-24-seguranca-github-codeql-dependabot-knip
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
  caminhos:
  - package-lock.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-12-03-next-16-5-e-analyzer-turbopack
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-12-03-nexus-worker-read-only-cache-e-god-mode
  caminhos:
  - .gitignore
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-12-05-calibracao-skills-sota
  caminhos:
  - .gitignore
  - engine/skills_mcp_server.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: relatorio-2026-08-29-analise-integral-ecossistema-sota-v8-gold
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: relatorio-2026-08-29-impacto-quantitativo-qualitativo-sota-v8-gold
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - Dockerfile
  - engine/skills_mcp_server.py
  - pyproject.toml
  - scripts/cli/nexus.py
  - scripts/setup/Setup-NexusProfile.ps1
  - tests/fixtures/nexus_profile_template.ps1
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
- registro: plan-dependency-boundary-reconciliation-2026-09-01
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): adicao aditiva do pacote code_mode/ (4 tools cm_*
    em engine/skills_mcp_server.py, CLI nexus code-mode em scripts/cli/nexus.py + perfis PS, fecho COPY code_mode no Dockerfile),
    inclusao de code_mode em pyproject.toml, ignore de data/code_mode_telemetry.jsonl em .gitignore e atualizacao turbo 2.11.13
    -> 2.11.14. Ancoras preservadas.'
---

# Handoff — Code Mode + Tool Retrieval (`cm_*`) & `turbo@2.11.14` (2026-12-06)

## 1. Resumo Executivo e Decisoes Arquiteturais

1. **Code Mode + Tool Retrieval (`Site/code_mode/`):** Implementado o padrao completo de descoberta sob demanda + execucao isolada em Python, traduzido para o ecossistema Antigravity/Gateway `:8933` sem proliferacao de processos:
   - **Via A (MCP Gateway `cm_*`):** Em vez de subir um servidor `fastmcp` separado, os 4 endpoints (`cm_search_tools`, `cm_describe_tools`, `cm_run_code`, `cm_slice_document`) foram fundidos ao servidor `icm-skills-router` (`engine/skills_mcp_server.py`), ja compartilhado na porta `127.0.0.1:8933`.
   - **Sandbox 3 Camadas (`CodeModeSandbox`):** AST Policy Gate (`audit_python_ast`) + processo `-I -B` direto de `sys.base_prefix` (contornando o trampoline `uv` que falhava com `os error 1816` sob `ActiveProcessLimit=1`) com ambiente sem credenciais e Win32 Job Object (`ProcessMemoryLimit=256 MB`, `ActiveProcessLimit=1`, `KILL_ON_JOB_CLOSE`) + Broker RPC loopback `127.0.0.1:0` autenticado (`X-CodeMode-Token`) com gate HMAC-SHA256 vinculado ao payload exato para ferramentas `mutating=True`.
   - **Via B (`InteractionsCodeModeWorker`):** Worker para Gemini Interactions API (`v1beta`, `google-genai 3.7.0`) com `tool_search` (`server` e `client`), `defer_loading=True`, `short_description`, guarda de Prompt Caching (`defer_threshold=20`) e pinning automatico de ferramentas citadas no System Prompt.
   - **File Slicing (`file_slicing.py`):** Fatiamento seletivo de PDF (`toc`/`pages`), XLSX (`toc`/`range`) e texto/JSONL com contenção em `allowed_doc_roots` e `visual_warning` explicito quando ha imagens ou graficos embutidos.
2. **Atualizacao `turbo` (`2.11.13` -> `2.11.14`):** Atualizado em `package.json` e `package-lock.json`, `prisma generate` verificado (`v7.10.1`), `turbo.json` harmonizado com `$schema: https://turborepo.dev/schema.json` e `globalDependencies: [".env", "tsconfig.json"]`, validado com `npx turbo run lint --dry=json` (`TURBO_DRY_RUN=OK`) e `npm audit` (`0 vulnerabilities`).
3. **Higiene & Governanca:** `data/code_mode_telemetry.jsonl` adicionado ao `.gitignore`; spec arquitetural registrada em `docs/designs/SPEC_CODE_MODE_GATEWAY.md`.

---

## 2. Painel de Avaliacao de Impacto da Sessao (`avaliar_impacto_sessao.py`)

| Metrica de Impacto | Valor Medido | Status / Observacao |
| :--- | :--- | :--- |
| **Entregas Git (12.0h)** | **4 commits anteriores / 122 arq.** | +10628/-1974 linhas, branch `master` (este handoff consolida o 5o bloco) |
| **CWV, A11y & Seguranca** | **LCP 440.6ms / CLS 0.0000** | TBT 32.5ms, axe=0, npm audit=0 CVEs |
| **Economia de Tokens MCP (S1)** | **-40.56%** | Poda S1 em regime (32 tools, overhead 465.7 us) |
| **Economia Code Mode (Benchmark 3-Bracos)** | **-98.86% vs Conv. / -96.80% vs Retrieval** | `238.545` -> `84.805` -> `2.718` tokens (`20` RPCs em `win32_job_object`, `p95=834.06 ms`) |
| **Ingress Fast-Path S1** | **0.0793 ms** (79.3 us) | Triagem O(1) de tarefas sem compilar grafo |
| **Passivo de Pendencias** | **1 abertas** (0 vencidas) | `mcp-nucleos-divergentes` (Tier 0) |
| **Integridade do Ledger** | **111 registros** (tail: `d0ad367c`) | Feedback `9.9/10` (`seq=110`), cadeia SHA-256 valida |
| **Resolucao de Tarefas SQLite** | **100.0%** (0/0) | `pending=0 / failed=0` |
| **Saude da Malha** | **SAUDAVEL** (0 alertas graves) | `saude_da_malha.py` nominal |
| **Pools OpenRouter Multi-Tier** | **32 chaves** (32 ativas, score: 80.0) | T1: 5 \| T2: 10 \| T3: 5 \| T4: 12 (0 bloq / 0 rev) |
| **Eficiencia Economica & Infra** | **21 locais / 22 identidades** | Tier 1=21, Tier 2=1; Cotas Pro Tier 1 (`Faixa.FLAT_FEE`) |
| **Memoria Agentica Local** | **63 notas** (site: 53) | diario do Hermes na raiz multiprojeto atualizado |

### Diagnostico Qualitativo por Eixo

| Eixo Avaliado | Nivel | Evidencia Medida |
| :--- | :--- | :--- |
| `entrega_git` | **OTIMO (apos commit)** | Tree staged explicito e limpo, validado pelos portoes `.husky/pre-commit` e `suite_verde.py`. |
| `qualidade_cwv` | **OTIMO** | SOTA GOLD aprovado (LCP 440.6ms, CLS 0.0000, 0 axe, 0 CVE em `npm audit`). |
| `governanca_malha` | **ESTAVEL** | 1 pendencia aberta dentro do prazo; malha sem alertas graves. |
| `calibracao_timesfm` | **ESTAVEL** | Acumulado 2 sessoes elegiveis (lastro 2026-12-05); TimesFM `INSUFFICIENT_HISTORY` (2/4). |
| `infra_mcp_pools` | **OTIMO** | Fila 100.0% resolvida; poda MCP -40.56%; Code Mode -98.86%; pools OpenRouter 32/32 ativos. |
| `memoria_dreaming` | **ATUALIZADO** | Entrada datada gravada no diario da raiz multiprojeto e commitada na raiz. |

---

## 3. Bloco Estruturado Claimed-Once (Deliverables)

- **Completed:**
  - `Site/code_mode/*` (10 modulos Python tipados, 0 erros Pyright/Ruff, 24/24 testes verdes)
  - `Site/engine/skills_mcp_server.py` (4 tools `cm_*` ativas via Gateway `:8933`)
  - `Site/scripts/cli/nexus.py` (`nexus code-mode {status,search,benchmark}`)
  - `Site/docs/designs/SPEC_CODE_MODE_GATEWAY.md`
  - `Site/package.json`, `Site/package-lock.json`, `Site/turbo.json` (`turbo@2.11.14`, `0 vulnerabilities`)
  - `Site/reports/agent-calibration/feedback-ledger.jsonl` (`seq=110`, score `9.9`, `tail_hash=d0ad367c...`)
- **In Progress:** Nenhum item aberto nesta entrega.
- **Blocked / Failed:** Nenhuma falha; apenas 2 superficies explicitamente fora do escopo offline/local (chamada paga live à Interactions API e CI remoto GitHub Actions).
- **Key Decisions:**
  - Fusao de `cm_*` no `icm-skills-router` existente em vez de criar novo servidor MCP.
  - Sandbox Windows usa CPython direto de `sys.base_prefix` para compatibilizar `ActiveProcessLimit=1` com ambientes `uv`.
  - Licao de calibracao (`9.9/10`): toda entrega final nao-trivial ao Tier 0 deve incluir explicacao didatica por camadas e metricas quantitativas + qualitativas profissionais.
