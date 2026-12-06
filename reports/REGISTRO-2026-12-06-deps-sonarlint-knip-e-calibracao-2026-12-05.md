---
id: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
tipo: registro
escopo: Site -- bump de dependencias (fastapi, hypothesis, knip, @codemirror/state), zero SonarLint, limpeza de
  entropia e tratamento da calibracao diaria de 2026-12-05
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-12-06T00:42:42-03:00'
atualizado_em: '2026-12-06T00:42:42-03:00'
commit: HEAD
classes:
- interno
- registro
- dependencias
- qualidade
- calibracao
- governanca
caminhos:
- .agents/skills/google-stitch-design/scripts/upload_to_stitch.py
- .hermes.md
- api/v1/handlers_s1.py
- frontend/package.json
- frontend/src/app/(lab)/templo/s1-cascade/QuestionBuilder.tsx
- frontend/src/app/(lab)/templo/s1-cascade/page.tsx
- frontend/src/app/(lab)/templo/s1-cascade/types.ts
- package-lock.json
- package.json
- pyproject.toml
- reports/REGISTRO-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05.md
- reports/agent-calibration/daily/2026-12-05.json
- reports/agent-calibration/daily/2026-12-05.md
- requirements.txt
- scripts/ops/auditar_calibracao.py
- scripts/ops/sync_local_skills_overlay.py
- tests/test_s1_cascade_evolution.py
- uv.lock
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Gemini 4 Hydrogen
  orquestrador: Gemini 4 Neon
  veiculo: antigravity
  tier: '1'
  supervisao: assistida
  sessao: b1cdaec1-4e9d-4ac3-bf15-3949ed0a3b79
  data_das_medicoes: '2026-12-06'
verificado:
- 'uv lock --upgrade-package fastapi --upgrade-package hypothesis e uv sync --all-groups --all-extras: fastapi 0.165.2,
  hypothesis 6.170.29, uv pip check 254 pacotes compativeis'
- 'npm install e npm run audit:entropy (knip 6.52.0): 0 achados apos substituir @codemirror/view por @codemirror/state@^6.7.6
  e remover tipo morto InputMode'
- 'npm audit --audit-level=low: 0 vulnerabilities; npm run python:audit e pip_audit -r requirements.txt: 0 vulnerabilidades
  fora os 4 aceites documentados de chromadb'
- 'ruff check/format e pyright: 0 erros nos modulos Python de runtime/ops/testes (upload_to_stitch.py sob .agents
  excluido do ruff global passa ruff format e pyright)'
- 'eslint, tsc --build tsconfig.json e prettier --check: PASS nos arquivos frontend alterados'
- 'pytest: 147 passed (S1/auditor/governanca/calibracao) + 6 passed (../tests/test_limites_de_contexto.py) + 46
  passed (skills_library_icm/stitch_bridge)'
- 'Test-AgentCalibrationLedger.ps1 (pwsh): status valid, 110 registros, tail 2622a7eaecdfca5270c0897a1a7c06ac2fde4357531246fd56a99de1ad1f3204;
  saude_da_malha.py verde; auditar_calibracao.montar byte-a-byte identico a 2026-12-05.md (2476 chars)'
- 'cwv_gate.ps1: PASS nas 5 fases medidas (0 erros, 0 warnings)'
nao_verificado:
- npm run test (Jest) e npm run build (Next.js) -- nao executados nesta sessao
- suite_verde.py integral -- executado pelo hook pre-commit no ato do commit
revisoes_de_ancora:
- registro: plan-dependency-boundary-reconciliation-2026-09-01
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: auditoria-cwv-lighthouse-2026-09-01
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
  caminhos:
  - requirements.txt
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: auditoria-2026-10-08-integralidade-backend
  caminhos:
  - pyproject.toml
  - requirements.txt
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: auditoria-2026-11-09-governanca-contexto-memoria-routing-cosmovisao
  caminhos:
  - .hermes.md
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: auditoria-2026-12-02-documentos-canonicos
  caminhos:
  - .hermes.md
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-08-31-saneamento-linters-e-estabilizacao-core-e-api
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - package-lock.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
  caminhos:
  - frontend/package.json
  - package-lock.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-11-29-deps-calibracao-e-hub-files
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-12-01-cosmovisao-modus-operandi-skills-hygiene
  caminhos:
  - scripts/ops/sync_local_skills_overlay.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-12-01-remediacao-sonar-pyrefly-s1
  caminhos:
  - frontend/src/app/(lab)/templo/s1-cascade/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: handoff-2026-12-05-envelope-skills-library-e-auditor-de-calibracao
  caminhos:
  - reports/agent-calibration/daily/2026-12-05.md
  - scripts/ops/auditar_calibracao.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: plano-frentes-abertas-2026-09-08
  caminhos:
  - requirements.txt
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-07-padronizacao-sistemica-markdownlint
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-09-actionlint-e-a-fronteira-do-submodulo
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-09-prisma-generate-e-o-typecheck-do-ci
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-09-remediacao-dependabot-httpx2
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-10-importacao-visivel-hh-hrc
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-10-publicacao-inputs-mtt
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - requirements.txt
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: 2026-09-22-auditoria-frontend-4-itens
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-04-remediacao-dependabot-pypdf
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
  caminhos:
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - package-lock.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
  caminhos:
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-08-refinamento-sonarlint-e-code-review-triage
  caminhos:
  - frontend/package.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-08-saneamento-code-review-triage
  caminhos:
  - frontend/package.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado
  caminhos:
  - .hermes.md
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-10-google-genai-3-1-0
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-10-lock-bundle-analyzer-16-4-6
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-12-review-sweeps-endurecimento-sota
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
  caminhos:
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-17-elevacao-deps-google-genai-openai
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-17-fase-3-backend-estrutural-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  caminhos:
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
  caminhos:
  - .hermes.md
  - scripts/ops/sync_local_skills_overlay.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
  caminhos:
  - pyproject.toml
  - scripts/ops/sync_local_skills_overlay.py
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-24-seguranca-github-codeql-dependabot-knip
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
  caminhos:
  - frontend/package.json
  - package-lock.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
  caminhos:
  - .hermes.md
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
  caminhos:
  - .hermes.md
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-12-03-hermes-headroom
  caminhos:
  - .hermes.md
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-12-03-next-16-5-e-analyzer-turbopack
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-12-03-nexus-worker-read-only-cache-e-god-mode
  caminhos:
  - .hermes.md
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
  caminhos:
  - api/v1/handlers_s1.py
  - frontend/src/app/(lab)/templo/s1-cascade/QuestionBuilder.tsx
  - frontend/src/app/(lab)/templo/s1-cascade/page.tsx
  - frontend/src/app/(lab)/templo/s1-cascade/types.ts
  - pyproject.toml
  - requirements.txt
  - tests/test_s1_cascade_evolution.py
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-12-05-auditor-de-calibracao-local-e-sinal-da-tarefa
  caminhos:
  - reports/agent-calibration/daily/2026-12-05.md
  - scripts/ops/auditar_calibracao.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: registro-2026-12-05-calibracao-skills-sota
  caminhos:
  - .agents/skills/google-stitch-design/scripts/upload_to_stitch.py
  - scripts/ops/sync_local_skills_overlay.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
- registro: agent-calibration-daily-2026-12-05
  caminhos:
  - reports/agent-calibration/daily/2026-12-05.json
  - reports/agent-calibration/daily/2026-12-05.md
  - scripts/ops/auditar_calibracao.py
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): atualizacao de dependencias (fastapi>=0.165.2,
    hypothesis>=6.170.29, knip@^6.52.0, @codemirror/state@^6.7.6 removendo @codemirror/view nao importado e tipo
    morto InputMode), correcoes SonarLint/complexidade (handlers_s1.py, s1-cascade, auditar_calibracao.py, test_s1_cascade_evolution.py,
    upload_to_stitch.py, sync_local_skills_overlay.py), alinhamento de .hermes.md (6149 B) e incorporacao da calibracao
    2026-12-05.{json,md} (2/3 sessoes, dados insuficientes -- nenhuma calibracao planejada). Ancora preservada sem
    regressao.'
---

# Registro — Deps, SonarLint, Entropia Knip 6.52.0 e Calibracao 2026-12-05

## 1. Dependencias & Entropia (`knip@6.52.0`)

- `pyproject.toml`, `requirements.txt` e `uv.lock`: `fastapi>=0.165.2` e `hypothesis>=6.170.29` (grupos `[project.optional-dependencies].dev` e `[dependency-groups].dev` sincronizados).
- `package.json` e `package-lock.json`: `knip@^6.52.0`.
- `frontend/package.json` e `frontend/src/app/(lab)/templo/s1-cascade/types.ts`: substituida a dependencia direta nao importada `@codemirror/view` por `@codemirror/state@^6.7.6` (consumida em `CodeMirrorPane.tsx`) e removido o tipo exportado sem consumidor `InputMode`.

## 2. Correcoes SonarLint & Refatoracoes

- `api/v1/handlers_s1.py` (`python:S7503`, `python:S1172`): extraido `_collect_s1_packs_payload()` e despachado via `asyncio.to_thread(...)` em `handle_s1_packs(_request)`.
- `frontend/src/app/(lab)/templo/s1-cascade/page.tsx` (`typescript:S6819`) e `QuestionBuilder.tsx` (`typescript:S3358`, `S6819`, `S6772`): migracao de `role="group"` para `<fieldset>` sem estilizacao residual, mapa `CRITERIA_HINTS` no lugar de ternario aninhado e `<span>` no `<summary>`.
- `scripts/ops/auditar_calibracao.py` (`python:S3776`): decomposicao de `montar` em auxiliares coesos com invariancia byte-a-byte verificada contra `2026-12-05.md`.
- `tests/test_s1_cascade_evolution.py` (`python:S5778`, `python:S3415`): isolada a chamada que lanca excecao em `pytest.raises` e corrigida a ordem de operandos na assercao.
- `.agents/skills/google-stitch-design/scripts/upload_to_stitch.py` (`python:S1192`): constantes `_MIME_HTML`, `_MIME_MARKDOWN` e `_DOCUMENT_MIME_TYPES`.
- `scripts/ops/sync_local_skills_overlay.py` (`python:S1192`, `python:S3776`): constante `_KW_GOOGLE_DOCS` e extracao de `_load_config_plugins`, `_is_plugin_enabled` e `_collect_plugin_skills`.

## 3. Tratamento da Calibracao de 2026-12-05 (`CLAUDE.md §8.3`)

- Incorporados `reports/agent-calibration/daily/2026-12-05.json` (lastro das 23:59, schema `agent-calibration-evidence/v4`) e `reports/agent-calibration/daily/2026-12-05.md` (auditoria sincronizada ao lastro do dia).
- Portao permanece fechado no ciclo pos-`seq 107` com **2 de 3 sessoes distintas elegiveis** (`media = 9.9`, `sessoes_faltantes: 1`, `calibration_planning_permitted: false`, 0 outliers): veredito literal `dados insuficientes -- nenhuma calibracao planejada`.

## 4. Governanca & Contexto

- `.hermes.md` mantido em `6149` bytes, em conformidade exata com `../nucleo/limites_de_contexto.json`.
