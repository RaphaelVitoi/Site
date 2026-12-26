---
id: handoff-2026-12-25-deps-skills-sonarlint-e-links
tipo: handoff
escopo:
  "Atualizacao de dependencias (8/9 + guarda tenacity<9.2.0), curadoria e
  fatiamento progressivo SOTA de skills/regras Antigravity, zeramento de 38
  alertas SonarLint + 14 erros Pyright (13 arquivos) e verificacao de 19+1
  ponteiros Markdown (0 quebrados)."
ecossistema: nexus-sota
autor: Gemini 4 Helium <noreply@google.com>
criado_em: "2026-12-25T21:05:00-03:00"
atualizado_em: "2026-12-25T21:05:00-03:00"
commit: HEAD
classes:
  - interno
  - medido
  - handoff
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 9a8b87de
  session_id: a97fb281-9891-4646-915a-ea5a9e08df18
  condutor: Gemini 4 Helium <noreply@google.com>
  orquestrador: Gemini 4 Neon <noreply@google.com>
  modelo: orchestrator:gemini-4-neon+gemini-4-helium
  veiculo: antigravity
  tier: "1"
  supervisao: assistida
  data_das_medicoes: "2026-12-25"
caminhos:
  - .agents/skills.json
  - .agents/skills/chrome-devtools-agent-sota/SKILL.md
  - .agents/skills/computer-use-local/SKILL.md
  - .agents/skills/data-analyst-sota/SKILL.md
  - .agents/skills/data-analyst-sota/references/mcp-toolbox-runbook.md
  - .agents/skills/exa-search-engine/SKILL.md
  - .agents/skills/google-stitch-design/SKILL.md
  - .agents/skills/key-pool-audit/SKILL.md
  - .agents/skills/mcp-toolbox-database/SKILL.md
  - .agents/skills/montecarlo-integrado/SKILL.md
  - .agents/skills/montecarlo-integrado/references/camadas-e-guardas.md
  - .agents/skills/pmev-game-theory-engine/SKILL.md
  - .agents/skills/poker-pmev-knowledge-engine/SKILL.md
  - .agents/skills/sota-delegation/SKILL.md
  - .agents/skills/sota-delegation/references/fleuma-vermelho.md
  - .agents/skills/sota-delegation/references/marionetista-overlay.md
  - .agents/skills/sota-delegation/references/orca-azul-protocolo.md
  - .agents/skills/sota-engineering-lifecycle/SKILL.md
  - .agents/skills/sota-engineering-lifecycle/references/ciclo-completo.md
  - .agents/skills/sota-server-lifecycle-warmup/SKILL.md
  - .agents/skills/sota-session-closure/SKILL.md
  - .agents/skills/sota-session-closure/references/calibracao-e-portoes.md
  - .agents/skills/sota-session-closure/references/impacto-11-eixos-e-roi.md
  - .agents/skills/timesfm-forecasting/SKILL.md
  - .agents/skills/timesfm-forecasting/references/runbook-detalhado.md
  - .claude/agents/virtus.md
  - data/agents_manifest.json
  - data/skills_registry.json
  - engine/fleuma_pulse.py
  - engine/gemma_server.py
  - engine/inference/cloud_failover.py
  - engine/inference/ollama_client.py
  - engine/inference/routing.py
  - llm/client.py
  - llm/key_pool.py
  - llm/system2_local.py
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - scripts/ops/audit_qwen35_4b_gate.py
  - scripts/ops/guard_gateway_oco.py
  - scripts/ops/orca_bridge.py
  - scripts/ops/suite_verde.py
  - scripts/ops/sync_local_skills_overlay.py
  - skills_library/cookbooks/data-timeseries-forecast.yaml
  - skills_library/domains/05-data-and-knowledge/CONTEXT.md
  - skills_library/index.json
  - tests/test_governanca_skills.py
  - tests/test_httpmesh_url_origin.py
  - tests/test_sota_deps_roi_2026_11.py
  - tools/hybrid_router/requirements.txt
  - uv.lock
  - reports/agent-calibration/feedback-ledger.jsonl
  - reports/HANDOFF-2026-12-25-deps-skills-sonarlint-e-links.md
verificado:
  - "Deps Python/JS: 8/9 atualizadas e sincronizadas (fastapi 0.168.5, regex 2026.12.23, types-psutil 7.2.2.20261223, types-PyYAML 6.0.12.20261223, hypothesis 6.179.0, openai 3.76.1, knip 6.58.0, vega 6.4.4); tenacity mantida >=9.1.4 por teto upstream google-genai==3.12.0 (<9.2.0). uv pip check: 243 pacotes compativeis; npm audit --audit-level=low: 0 vulnerabilidades; Jest 147/147 suites (926/926 testes)."
  - "Skills/regras Antigravity: enforce_skills_hygiene.py --check 60/60 unicas (0 YAML errors, 0 colisoes, re_enabled_plugins=[]); sync_skills_library.py --write OK (14 locais, full_library_tokens 30475 -> 16157); sync_local_skills_overlay.py OK (27 skills, gdocs em google-workspace-ops). Skills always-on est.: ~10510 -> ~5826 tok (-44.6%); Regras ativas: 17788 B -> 3460 B (-80.5%)."
  - "SonarLint + Pyright: 38 alertas SonarLint corrigidos em 13 arquivos; ruff check All checks passed; pyright --project pyproject.toml: 0 errors, 0 warnings, 0 informations (caiu de 14 erros pre-existentes para 0); pytest direcionado: 164/164 verdes (ultima rodada pos-fix: 69/69 em 4.54s)."
  - "Auditoria de 19+1 ponteiros Markdown (2026-12-22): 362 .md ativos rastreados varridos; Broken relative links: 0; Non-portable absolute URIs: 0; pendencia irma na raiz marcada resolvida em 2026-12-22."
  - "Feedback literal Tier 0 registrado em reports/agent-calibration/feedback-ledger.jsonl (sequence=119, record_hash=d4ead5bad657fe13e40704a51ed7efcf1a12a626e1acd8bf72ff6146c475f40b) e Test-AgentCalibrationLedger.ps1 valido (120 registros)."
nao_verificado:
  - "knip@6.58.0 (npm run audit:entropy) continua falhando com RangeError: Array buffer allocation failed em oxc-parser@0.162.0 sob Node v26.12.1 Windows (falha identica a baseline 6.57.0)."
  - "pip-audit reporta 1 vulnerabilidade pre-existente fora do escopo (pillow 13.0.0, CVE-2026-137940, sem versao de correcao publicada)."
  - "Persistencia do sistema tristate de sessao e antevisao/zoom-out/metacognicao nao foi reparada nesta sessao (evidencia medida no append do ledger: trilogy_state={present:true, fase:handoff, sessao_match:false, ttl_ok:false})."
  - "CI remoto pos-push nao sera consultado dentro deste fechamento antes da conclusao do push."
  - "Venv pai C:/Users/rapha/.gemini/.venv teve freehand-ai==0.1.6 desinstalado antes da limpeza de UV_PROJECT_ENVIRONMENT."
pendencias:
  - id: pend-2026-12-25-tristate-persistencia
    o_que:
      "Reparar persistencia do sistema tristate de sessao (trilogy_state
      sessao_match=false, ttl_ok=false) e dos gatilhos persistentes de
      antevisao, zoom-out e metacognicao no harness Antigravity."
    dono: Tier 1
pendencias_resolvidas: []
revisoes_de_ancora:
  - registro: "doc-2026-12-13-orca-arcabouco-registros"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "plan-dependency-boundary-reconciliation-2026-09-01"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "relatorio-fusao-cerebro-claude-quality-gate-2026-09-01"
    caminhos:
      - "data/agents_manifest.json"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "auditoria-2026-08-31-integridade-e-integracao-antigravity"
    caminhos:
      - ".agents/skills.json"
      - ".agents/skills/pmev-game-theory-engine/SKILL.md"
      - "tests/test_governanca_skills.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "auditoria-2026-09-03-disco-extensao-e-roteador-de-modelo"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "auditoria-2026-09-03-trabalho-do-gemini-3-8-flash"
    caminhos:
      - "data/agents_manifest.json"
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "auditoria-2026-09-22-paridade-config-identidade"
    caminhos:
      - ".agents/skills/google-stitch-design/SKILL.md"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento"
    caminhos:
      - ".agents/skills.json"
      - ".agents/skills/key-pool-audit/SKILL.md"
      - "data/agents_manifest.json"
      - "tests/test_governanca_skills.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "auditoria-2026-12-13-equipe-orca-e-evolucao-pmev"
    caminhos:
      - "data/agents_manifest.json"
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "auditoria-2026-12-15-fecho-sessao-duplo-repo"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-09-14-pagina-icm-contra-a-mesa-real"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-09-22-integracao-system1-llm-dashboard"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-09-22-paridade-config-identidade"
    caminhos:
      - ".agents/skills/google-stitch-design/SKILL.md"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-09-23-auditoria-frontend-backend-e-laya"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-09-23-ci-ram-e-rustfmt-staged"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-09-23-nucleo-mcp-curadoria-codex"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-09-30-expurgo-de-modelos-obsoletos-harmonizacao-qwen-e-calibracao"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-10-24-remediacao-dependabot-e-integridade-sota"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-11-14-decision1-laya-s1-s2-e-ancoras"
    caminhos:
      - "llm/system2_local.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-11-15-translategemma-timesfm-laya-roi"
    caminhos:
      - "llm/system2_local.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao"
    caminhos:
      - ".agents/skills.json"
      - ".agents/skills/key-pool-audit/SKILL.md"
      - "data/agents_manifest.json"
      - "tests/test_governanca_skills.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos:
      - "engine/gemma_server.py"
      - "tests/test_sota_deps_roi_2026_11.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos:
      - "tests/test_sota_deps_roi_2026_11.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341"
    caminhos:
      - "tests/test_sota_deps_roi_2026_11.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351"
    caminhos:
      - "llm/system2_local.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-12-01-cosmovisao-modus-operandi-skills-hygiene"
    caminhos:
      - ".agents/skills.json"
      - ".agents/skills/data-analyst-sota/SKILL.md"
      - "data/agents_manifest.json"
      - "scripts/ops/sync_local_skills_overlay.py"
      - "skills_library/domains/05-data-and-knowledge/CONTEXT.md"
      - "skills_library/index.json"
      - "tests/test_governanca_skills.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-12-05-envelope-skills-library-e-auditor-de-calibracao"
    caminhos:
      - "skills_library/domains/05-data-and-knowledge/CONTEXT.md"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-12-09-biblioteca-formato"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-12-17-fleuma-casa-nod-e-pulso"
    caminhos:
      - "engine/fleuma_pulse.py"
      - "llm/client.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "handoff-2026-12-18-fleuma-pulso-real-e-cascata"
    caminhos:
      - "llm/client.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "plano-laya-integracao-s1s2-pmev-2026-09-20"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-08-29-tres-orfaos"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-01-resolucao-de-skill-e-referencia-por-ponto-de-partida"
    caminhos:
      - "data/skills_registry.json"
      - "tests/test_governanca_skills.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-09-remediacao-dependabot-httpx2"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-13-pmev-contratos-baselines-composicao-e-skill"
    caminhos:
      - ".agents/skills/poker-pmev-knowledge-engine/SKILL.md"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-19-refatoracao-sonar-python-e-icm"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-22-skill-handoff-e-calibracao"
    caminhos:
      - ".agents/skills.json"
      - "data/agents_manifest.json"
      - "tests/test_governanca_skills.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-23-evolucao-pendencias-laya-e-tarefas"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-25-fechamento-pendencia-ci-ram"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-25-teto-de-commits-e-push-obrigatorio"
    caminhos:
      - "data/agents_manifest.json"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-09-30-expurgo-de-modelos-obsoletos-e-reconciliacao-de-ancoras"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-01-resiliencia-servidores-locais-e-triagem"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-04-http-metrics-correlation-e-worker-shutdown"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-04-remediacao-dependabot-pypdf"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-05-resolucao-de-modelo-ollama-e-schema-json"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-06-strata-moe-125b-e-dashboard-nexus"
    caminhos:
      - "data/agents_manifest.json"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-08-skill-sota-server-lifecycle-warmup"
    caminhos:
      - ".agents/skills/sota-server-lifecycle-warmup/SKILL.md"
      - "data/agents_manifest.json"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-10-evolucao-malha-agentica-sota-v8-gold"
    caminhos:
      - ".agents/skills.json"
      - "tests/test_governanca_skills.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-13-remediacao-dependabot-e-offload-strata"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-18-remediacao-dependabot-e-renovacao-axe"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-18-resolucao-sonarqube-e-saneamento-global"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-19-saneamento-linters-markdown-e-conformidade-tipagem"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-19-verificacao-neural-timesfm-e-evolucao-ecossistema"
    caminhos:
      - ".agents/skills/timesfm-forecasting/SKILL.md"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-20-harmonizacao-tier1-e-gemini-38"
    caminhos:
      - "data/agents_manifest.json"
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao"
    caminhos:
      - "tests/test_governanca_skills.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-27-resolucao-matriz-ci-e-acessibilidade-wcag"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo"
    caminhos:
      - "data/agents_manifest.json"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-03-sincronizacao-e-correcao-frontmatter-skills-sota"
    caminhos:
      - ".agents/skills.json"
      - ".agents/skills/chrome-devtools-agent-sota/SKILL.md"
      - ".agents/skills/exa-search-engine/SKILL.md"
      - ".agents/skills/google-stitch-design/SKILL.md"
      - ".agents/skills/pmev-game-theory-engine/SKILL.md"
      - ".agents/skills/poker-pmev-knowledge-engine/SKILL.md"
      - ".agents/skills/sota-server-lifecycle-warmup/SKILL.md"
      - ".agents/skills/timesfm-forecasting/SKILL.md"
      - "data/agents_manifest.json"
      - "tests/test_governanca_skills.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis"
    caminhos:
      - "data/agents_manifest.json"
      - "tests/test_governanca_skills.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning"
    caminhos:
      - "engine/gemma_server.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-08-elevacao-dependencias-regex-e-laya"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-08-integracao-sota-suite-antigravity-sdk-cli-acp"
    caminhos:
      - ".agents/skills/chrome-devtools-agent-sota/SKILL.md"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-09-elevacao-dependencias-e-fork-eigen"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-10-bump-deps-e-extra-paths-pylance"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-10-google-genai-3-1-0"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-11-elevacao-typer-types-knip-harmonizacao"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-12-arquitetura-s1-s2-llama-vulkan"
    caminhos:
      - "llm/system2_local.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-12-pool-multimodal-e-refactors-sonar"
    caminhos:
      - "llm/system2_local.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-12-review-sweeps-endurecimento-sota"
    caminhos:
      - "llm/system2_local.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-13-timeout-ollama-fila-mka"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-14-laya-pylint-e-refactors-sonar"
    caminhos:
      - "llm/system2_local.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-14-llama-cpp-b12387-router-9931"
    caminhos:
      - "llm/system2_local.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-14-stitch-skills-tsconfig-e-refatoracoes-sonar"
    caminhos:
      - "llm/system2_local.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-15-laya-0432-failover-arquitetura-s1"
    caminhos:
      - "llm/system2_local.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-17-auditoria-fortificacao-backend-5-fases"
    caminhos:
      - "engine/gemma_server.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-17-elevacao-deps-google-genai-openai"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-17-fase-3-backend-estrutural-sota"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-17-fase-4-governanca-estrutural-sota"
    caminhos:
      - "data/skills_registry.json"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-17-fase-5-evolucao-das-forcas-sota"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-17-saneamento-deps-lint-typecheck-build"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-17-suite-verde-loadfile-contra-flake-write-tree"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-18-saneamento-sonarlint-pyright-e-deps"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-21-blindagem-ascii-e-saneamento-linters"
    caminhos:
      - "engine/gemma_server.py"
      - "scripts/ops/suite_verde.py"
      - "tests/test_sota_deps_roi_2026_11.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341"
    caminhos:
      - "tests/test_sota_deps_roi_2026_11.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic"
    caminhos:
      - "scripts/ops/sync_local_skills_overlay.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa"
    caminhos:
      - "scripts/ops/suite_verde.py"
      - "tests/test_sota_deps_roi_2026_11.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-11-28-saneamento-governanca-piramide-devin-cloud"
    caminhos:
      - "data/agents_manifest.json"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-05-calibracao-skills-sota"
    caminhos:
      - ".agents/skills.json"
      - ".agents/skills/chrome-devtools-agent-sota/SKILL.md"
      - ".agents/skills/computer-use-local/SKILL.md"
      - ".agents/skills/exa-search-engine/SKILL.md"
      - ".agents/skills/google-stitch-design/SKILL.md"
      - ".agents/skills/sota-server-lifecycle-warmup/SKILL.md"
      - "data/agents_manifest.json"
      - "scripts/ops/sync_local_skills_overlay.py"
      - "skills_library/index.json"
      - "tests/test_governanca_skills.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-05-envelope-markdownlint-e-caminhos-skills-library"
    caminhos:
      - "skills_library/domains/05-data-and-knowledge/CONTEXT.md"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-06-fase1-modularizacao-e-deps"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-07-coherence-estado-arte-arquivados"
    caminhos:
      - "data/agents_manifest.json"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-07-sonarlint-12achados-deps"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-08-google-genai-3-8-0"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-08-skill-fractal-delegation"
    caminhos:
      - "data/agents_manifest.json"
      - "skills_library/index.json"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-08-sonar-a11y-deps"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-09-orca-fechamento"
    caminhos:
      - "data/agents_manifest.json"
      - "skills_library/index.json"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-09-pos-handoff-sonar-calibracao"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-09-python3153-sonar-automacoes"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-09-suite-verde-gitcommon"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-10-deps-hypothesis-tenacity"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-11-deps-bumps-guard-cp315"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-12-openai-3-68-0"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-12-reconciliacao-ancoras-montecarlo-integrado"
    caminhos:
      - ".agents/skills/montecarlo-integrado/SKILL.md"
      - "data/agents_manifest.json"
      - "skills_library/index.json"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-12-reconciliacao-arquitetura-predicao"
    caminhos:
      - ".agents/skills/montecarlo-integrado/SKILL.md"
      - ".agents/skills/timesfm-forecasting/SKILL.md"
      - "skills_library/cookbooks/data-timeseries-forecast.yaml"
      - "skills_library/index.json"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-12-reconciliacao-render-vegalite"
    caminhos:
      - ".agents/skills/montecarlo-integrado/SKILL.md"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-13-estreia-cross-harness-roi-calibracao"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-13-fio-mailbox-cross-cli-e-reasoning-max"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-13-ondas-0-3-pmev-tier15-orca"
    caminhos:
      - ".claude/agents/virtus.md"
      - "data/agents_manifest.json"
      - "scripts/ops/orca_bridge.py"
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-13-orcamento-orca-1-4-309-chat-e-github"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-13-otimizacao-harness-orca-subagentes"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-13-sonarlint-deps-e-reconciliacao-ancoras"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-13-suite-amarela-e-rl-arcabouco-orca"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-13-upgrade-equipe-orca-5-pontos"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-15-bumps2-reconciliacao"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-15-deps-md032-reconciliacao"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-15-solvers-reconciliacao"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-16-integracao-total-dois-repositorios"
    caminhos:
      - "llm/client.py"
      - "llm/key_pool.py"
      - "llm/system2_local.py"
      - "scripts/ops/orca_bridge.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-16-migracao-gemini-decision-2"
    caminhos:
      - ".agents/skills/montecarlo-integrado/SKILL.md"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-16-reconciliacao-ancoras-fleuma"
    caminhos:
      - "data/agents_manifest.json"
      - "llm/client.py"
      - "llm/key_pool.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-17-elevacao-insumo-consumo-e-reconciliacao"
    caminhos:
      - ".agents/skills/montecarlo-integrado/SKILL.md"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-17-fleuma-casa-nod-e-pulso"
    caminhos:
      - "engine/fleuma_pulse.py"
      - "llm/client.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-17-retomada-fleuma-e-arbitragem-orca"
    caminhos:
      - "llm/client.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-19-pulso-fleuma-smoke"
    caminhos:
      - "engine/fleuma_pulse.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-19-remediacao-orjson-e-deps"
    caminhos:
      - "tests/test_sota_deps_roi_2026_11.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-19-selo-de-despacho-actual-s"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-20-deps-diagnosticos-submodulos-e-trilogia"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-20-fail-closed-lp-bounds-e-s1192"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-20-helium-record-gate-deps-cwv-verde"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-20-s3776-pylint-421-e-imports-solvers"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-21-guards-precommit-sonar-deps-uv"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-21-saneamento-rules-mcps-stitch-design"
    caminhos:
      - ".agents/skills/google-stitch-design/SKILL.md"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-21-sprint4-security-ledger-hac"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-22-deps-pypdf-anthropic-e-diagnosticos"
    caminhos:
      - "scripts/ops/orca_bridge.py"
      - "tests/test_sota_deps_roi_2026_11.py"
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-22-fleuma-cadeia-e-paralelismo"
    caminhos:
      - "engine/fleuma_pulse.py"
      - "llm/client.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-22-guard-gateway-oco"
    caminhos:
      - "scripts/ops/guard_gateway_oco.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-22-nota-mailbox-terminal-only"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "relatorio-2026-12-22-sota-cockpit-fleuma-v39"
    caminhos:
      - "engine/fleuma_pulse.py"
      - "llm/client.py"
      - "llm/key_pool.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "validacao-2026-11-27-omnikernel-v1-1-ab-benchmark"
    caminhos:
      - "uv.lock"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "agent-calibration-daily-2026-12-02"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "dossie-calibracao-pos-seq107-2026-12-13"
    caminhos:
      - "scripts/ops/orca_bridge.py"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-12-blueprint-equipe-orca-predicao"
    caminhos:
      - ".agents/skills/montecarlo-integrado/SKILL.md"
      - ".agents/skills/timesfm-forecasting/SKILL.md"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
  - registro: "registro-2026-12-12-relatorio-arquitetura-predicao"
    caminhos:
      - ".agents/skills/montecarlo-integrado/SKILL.md"
      - ".agents/skills/timesfm-forecasting/SKILL.md"
      - "skills_library/cookbooks/data-timeseries-forecast.yaml"
      - "skills_library/index.json"
    parecer: "Revisado em 2026-12-25 (Gemini 4 Helium + Gemini 4 Neon): caminhos alterados por bump de dependencias (8/9 + tenacity<9.2.0), curadoria/fatiamento SOTA de skills com backups integrais em references/ ou refatoracao equivalente SonarLint/Pyright (38 SonarLint + 14->0 Pyright, ruff limpo, pytest verde). Ancora e contratos preservados."
---

# Handoff — 2026-12-25 (Deps, Curadoria SOTA de Skills, 38 SonarLint + 14 Pyright e Ponteiros Markdown)

## Avaliacao Quantitativa (11 Eixos — `avaliar_impacto_sessao.py`, pre-commit)

| Eixo | Valor | Proveniencia |
| :--- | :--- | :--- |
| Entregas Git (12h) | 0 commits, 0 arq (+0/-0), dirty=60 (pre-commit desta sessao) | `[Git]` |
| Branch / HEAD | `master` @ `9a8b87de` | `[Git]` |
| Saude da Malha | 0 graves, 1 info (portao de calibracao aberto) | `[Medido]` |
| Pendencias Corpus | 1 aberta (`pend-2026-12-22-medio-experimento`), 0 vencidas | `[Medido]` |
| Calibracao / Ledger | 120 registros (seq 119, nota 9.5, tail `d4ead5ba...`) | `[Medido]` |
| TimesFM Forecast | `PROJECTION_ACTIVE` | `[Medido]` |
| CWV / A11y | LCP 241.51 ms · CLS 0.0019 · TTFB 85.75 ms · AXE 0/1 | `[Medido]` |
| Suite Verde (anterior) | `ef7806fd` (`2026-12-24T10:25:19-03:00`) | `[Medido]` |
| Identidades Canonicas | 26 | `[Medido]` |
| Memoria Local | diario=8 md, agent-memory=10 md | `[Medido]` |

## Resumo das 4 Frentes

1. **Dependencias (8/9 atualizadas + harmonizacao):**
   - Python: `fastapi>=0.168.5`, `regex>=2026.12.23`, `types-psutil>=7.2.2.20261223`, `types-PyYAML>=6.0.12.20261223`, `hypothesis>=6.179.0`, `openai>=3.76.1`; `tools/hybrid_router/requirements.txt` alinhado (`fastapi>=0.168.5`, `google-genai>=3.12.0`).
   - JS: `knip ^6.58.0`, `vega ^6.4.4`.
   - `tenacity` mantida em `>=9.1.4` por teto upstream `google-genai==3.12.0` (`<9.2.0`); guarda adicionada em `tests/test_sota_deps_roi_2026_11.py`.
2. **Curadoria SOTA de Skills e Regras Antigravity (zero perda):**
   - `.continue/skills` (16 skills, `136.730 B`) arquivada em `config/skills_archive/continue-skills-2026-12-25`.
   - Plugins `base44` e `obsidian` desabilitados; `deep-review` mantido ativo; `gdocs` protegido contra reversao em `skills_denylist.json` e `nucleo_compartilhado.json` e integrado ao overlay (`google-workspace-ops`) + `poker-pmev-knowledge-engine`.
   - Sub-skills podadas reversivelmente: 15 de `scientific-literature` + `stitch/slide-decks` e `stitch/visual-boards`.
   - Fusoes: `verification-before-completion` → `test-driven-development`; `mcp-toolbox-database` → `.agents/skills/data-analyst-sota/references/mcp-toolbox-runbook.md`.
   - Fatiamento progressivo (`references/*.md` integrais) em 10 skills pesadas + compressao de `description:` YAML em 24 autorais e 7 `stitch` + arquivamento reversivel das 2 regras `google-cloud-developer` (`remote-env-auth.md`, `google-cloud-discovery.md`).
   - Resultado: `88 → 60` skills ativas; Regras `17.788 B → 3.460 B` (`-80,5%`); Skills always-on est. `~10.510 → ~5.826 tok` (`-44,6%`); `full_library_tokens` `30.475 → 16.157 tok`.
3. **38 Alertas SonarLint + 14 Erros Pyright (13 arquivos):**
   - Corrigidos em `engine/fleuma_pulse.py`, `engine/gemma_server.py`, `engine/inference/{cloud_failover,ollama_client,routing}.py`, `llm/{client,key_pool,system2_local}.py`, `scripts/ops/{audit_qwen35_4b_gate,guard_gateway_oco,orca_bridge,suite_verde}.py` e `tests/test_httpmesh_url_origin.py`.
   - `pyright --project pyproject.toml`: `0 errors, 0 warnings, 0 informations`.
   - `ruff check`: `All checks passed!`.
4. **Verificacao de 19+1 Ponteiros Markdown (anotacoes 2026-12-22):**
   - Varredura de `362` `.md` ativos rastreados: `Broken relative links: 0`, `Non-portable absolute URIs: 0`. Todos os 19 itens + pendencia irma na raiz ja resolvidos ou superados; nenhuma edicao adicional necessaria.

## Contrato Handoff Tipado (`claimed-once` — 4 Baldes)

- **Estado:** `ready` (proximo condutor pode assumir `pend-2026-12-25-tristate-persistencia`).
- **Completed:** 8/9 deps + Lockfiles + teste guarda; curadoria SOTA de skills/regras + `gdocs` protegido; 38 SonarLint + 14→0 Pyright; verificacao 362 `.md`; feedback `9.5` gravado (`seq 119`).
- **In Progress:** nenhuma edicao de codigo aberta nesta sessao.
- **Blocked / Failed:** `knip@6.58.0` sob Node `v26.12.1` Windows (`RangeError` em `oxc-parser@0.162.0`); `pillow 13.0.0` `CVE-2026-137940` sem fix; `freehand-ai==0.1.6` removido do venv pai antes da limpeza de `UV_PROJECT_ENVIRONMENT`.
- **Key Decisions:** `tenacity` retida `<9.2.0`; `deep-review` e `gdocs` ativos por decisao Tier 0; `base44`/`obsidian` desabilitados e `remote-env-auth.md`/`google-cloud-discovery.md` arquivadas reversivelmente; `S107` resolvido com `Unpack[GeminiCallOptions]` retrocompativel.

## Feedback Literal do Tier 0 & Sinal Estrutural

> "Mais um 9.5 pois vejo que o sistema tristate de session e a persistencia do sistema de antevisao, zoomout e metacognição continua a falhar. Além disso, boa e eficiente sessão."

- **Evidencia medida no ledger:** `trilogy_state = {"present": true, "fase": "handoff", "sessao_match": false, "ttl_ok": false}`. A falha de persistencia do estado tristate apontada pelo Tier 0 e real e foi aberta como `pend-2026-12-25-tristate-persistencia`.

## Evidencia de Comandos (`evidence_CommandOutput`)

- `uv pip check`: `Checked 243 packages in 26ms — All installed packages are compatible`
- `npm audit --audit-level=low`: `found 0 vulnerabilities`
- `npm run test` (Jest): `Test Suites: 147 passed, 147 total; Tests: 926 passed, 926 total`
- `enforce_skills_hygiene.py --check`: `total_non_builtin_entries: 60`, `unique_non_builtin_skills: 60`, `yaml_errors: []`, `re_enabled_plugins: []`
- `sync_skills_library.py --write`: `OK: local_skill_count=14, full_library_tokens=16157`
- `ruff check` (13 arquivos): `All checks passed!`
- `pyright --project pyproject.toml`: `0 errors, 0 warnings, 0 informations`
- `pytest` (afetados): `164/164 passed` (ultima rodada: `69 passed in 4.54s`)
- `Test-AgentCalibrationLedger.ps1`: `{"status":"valid","records":120,"tail_hash":"d4ead5bad657fe13e40704a51ed7efcf1a12a626e1acd8bf72ff6146c475f40b"}`
