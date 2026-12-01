---
id: registro-2026-12-01-deps-s1-vegaml-auditoria-sonar
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen [Tier 1] -- sessao d69cb557-beae-459b-83a6-ae1c5cc50d24
criado_em: '2026-12-01T04:40:00-03:00'
atualizado_em: '2026-12-01T04:40:00-03:00'
commit: HEAD
title: Registro - upgrade deps SOTA, remediacao auditoria S1/Vegaml/TimesFM e SonarLint frontend
type: registro
status: active
owner: gemini-4-hydrogen
updated_at: '2026-12-01'
verificado:
- 'uv sync --all-groups --all-extras --inexact --no-install-project: 10 deps atualizadas/harmonizadas
  (pandas 3.1.2, regex 2026.11.30, edge-tts 7.4.2, laya 0.5.10, vegaml 0.20.5, pylint 4.1.5, cmake 4.5.1,
  hypothesis 6.170.27, openai 3.61.0, anthropic 2.15.0)'
- 'ruff check + ruff format --check nos 15 arquivos Python tocados/criados: 0 erros'
- 'pyright nos 14 modulos/scripts/testes Python editados/criados: 0 errors, 0 warnings, 0 informations'
- 'pytest em 9 suites focadas (test_vegaml_bridge, test_gemini_decisions, test_laya_bridge, test_s1_probe_and_pipeline,
  test_engine_capability_registry, test_declarado_e_lido, test_sota_deps_roi_2026_11, test_dream_rsi_consumidores,
  test_dream_rsi_integration): 149 passed in 79.51s'
- 'tsc.cmd -p frontend/tsconfig.json --noEmit: exit 0'
- 'eslint.cmd nos 3 TSX modificados (s1-cascade, dashboard/files, UniversalDocumentViewer): 0 erros, 0
  warnings'
- 'Vitest focado (files|UniversalDocumentViewer|s1): 2 suites, 15 passed'
- 'scripts/ops/record_anchor_gate.ps1: APROVADO em stage'
- 'npm audit fix + npm audit --audit-level=moderate: cross-spawn 7.0.6 -> 7.1.2 (GHSA-ghv9-86vm-4v8m critico)
  e glob 14.0.4 -> 14.0.7 (GHSA-qxr8-q827-836c); 0 vulnerabilities; package-lock.json sem alteracoes em
  package.json e 15 testes Vitest verdes'
- 'npm run typecheck (tsc --build tsconfig.json) + tsc -p frontend/tsconfig.test.json --noEmit: exit 0
  apos inclusao de src/**/*.json (TS6307) e decomposicao final S3776 em s1-cascade/page.tsx e UniversalDocumentViewer.tsx'
nao_verificado:
- Chamadas de rede live ao endpoint Gemini Decision-1 no momento do fechamento (coberto hermeticamente
  por mocks em test_s1_probe_and_pipeline.py e test_gemini_decisions.py)
- Execucao local de vegaml-0.8b Qwen3-0.8B real com pesos em disco no fechamento final (testes de cascata/failover/calibration
  validados via fixtures hermeticamente)
- Servidor Next.js :3000 e suite Playwright E2E completa serao avaliados pelo portao cwv_gate.ps1 ou registrados
  caso indisponiveis localmente
revisoes_de_ancora:
- registro: plan-dependency-boundary-reconciliation-2026-09-01
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
  caminhos:
  - requirements.txt
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): sincronizado via uv lock/pip-compile com
    os novos pisos. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros,
    tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: auditoria-2026-09-24-laya-multilingual-s1
  caminhos:
  - data/engine_capabilities.json
  - engine/dream_timesfm_forecaster.py
  - llm/laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade; adicao de trajectory_uncertainty (noul) em _DREAM_S1_QUESTIONS
    e respect_circuit=True em s1_signal_for_node(); adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: auditoria-2026-10-08-integralidade-backend
  caminhos:
  - api/v1/handlers.py
  - pyproject.toml
  - requirements.txt
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; bump SOTA de 9 deps (pandas 3.1.2, regex 2026.11.30,
    edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0, anthropic
    2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com os novos
    pisos. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint
    0 erros, 15 testes Vitest verdes).'
- registro: auditoria-2026-10-08-integralidade-frontend
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): extracao de ViewerFindBar reduzindo S3776
    para <=15 e preservando contrato de busca/visualizacao. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - data/engine_capabilities.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade; bump SOTA de 9 deps (pandas 3.1.2, regex 2026.11.30,
    edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0, anthropic
    2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5
    e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros,
    tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
  caminhos:
  - api/v1/handlers.py
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; extracao de ViewerFindBar reduzindo S3776
    para <=15 e preservando contrato de busca/visualizacao. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: handoff-2026-09-22-integracao-system1-llm-dashboard
  caminhos:
  - api/v1/handlers.py
  - llm/laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: handoff-2026-09-24-laya-gpu-homologacao-e-solver-bridge
  caminhos:
  - data/engine_capabilities.json
  - llm/laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade; adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: handoff-2026-09-24-laya-multilingual-s1-integracao
  caminhos:
  - data/engine_capabilities.json
  - engine/dream_timesfm_forecaster.py
  - llm/laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade; adicao de trajectory_uncertainty (noul) em _DREAM_S1_QUESTIONS
    e respect_circuit=True em s1_signal_for_node(); adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - api/v1/handlers.py
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; bump SOTA de 9 deps (pandas 3.1.2, regex 2026.11.30,
    edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0, anthropic
    2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com os novos
    pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e portoes
    preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes
    Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit fix (cross-spawn
    7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c moderado;
    0 vulnerabilidades).'
- registro: handoff-2026-10-08-remediacao-e-evolucao-frontend
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): extracao de ViewerFindBar reduzindo S3776
    para <=15 e preservando contrato de busca/visualizacao. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: handoff-2026-11-14-decision1-laya-s1-s2-e-ancoras
  caminhos:
  - llm/gemini_decisions.py
  - llm/laya_bridge.py
  - tests/test_gemini_decisions.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): correcao P0 de bypass multimodal direto
    para nuvem, escalonamento completo Laya->Vegaml->Nuvem e reuso sem dupla inferencia; adicao de parametro
    opcional respect_circuit=None em laya_predict_remote mantendo assinatura retrocompativel; expansao
    de testes hermeticos cobrindo bypass multimodal, failover sem dupla inferencia e escalonamento S1.
    Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint
    0 erros, 15 testes Vitest verdes).'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - api/v1/handlers.py
  - engine/dream_timesfm_forecaster.py
  - llm/gemini_decisions.py
  - llm/laya_bridge.py
  - pyproject.toml
  - tests/test_gemini_decisions.py
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; adicao de trajectory_uncertainty (noul) em
    _DREAM_S1_QUESTIONS e respect_circuit=True em s1_signal_for_node(); correcao P0 de bypass multimodal
    direto para nuvem, escalonamento completo Laya->Vegaml->Nuvem e reuso sem dupla inferencia; adicao
    de parametro opcional respect_circuit=None em laya_predict_remote mantendo assinatura retrocompativel;
    bump SOTA de 9 deps (pandas 3.1.2, regex 2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake
    4.5.1, hypothesis 6.170.27, openai 3.61.0, anthropic 2.15.0) e promocao explicita de vegaml==0.20.5;
    expansao de testes hermeticos cobrindo bypass multimodal, failover sem dupla inferencia e escalonamento
    S1; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e portoes preservados
    (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): refatoracao acessivel de DialogBackdrop
    (<button type=''button''>) sanando Sonar S6847/S1082 sem alterar fluxos; bump SOTA de 9 deps (pandas
    3.1.2, regex 2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27,
    openai 3.61.0, anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile
    com os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos
    e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - llm/laya_bridge.py
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel; bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes). Lock npm atualizado: remediacao de
    CVE em package-lock.json via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico
    e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades).'
- registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - llm/laya_bridge.py
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel; bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
  caminhos:
  - data/engine_capabilities.json
  - llm/gemini_decisions.py
  - llm/laya_bridge.py
  - tests/test_gemini_decisions.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade; correcao P0 de bypass multimodal direto para nuvem,
    escalonamento completo Laya->Vegaml->Nuvem e reuso sem dupla inferencia; adicao de parametro opcional
    respect_circuit=None em laya_predict_remote mantendo assinatura retrocompativel; expansao de testes
    hermeticos cobrindo bypass multimodal, failover sem dupla inferencia e escalonamento S1. Contratos
    e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: handoff-2026-11-28-dashboard-files-ecossistema-cloud
  caminhos:
  - api/v1/handlers.py
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; refatoracao acessivel de DialogBackdrop (<button
    type=''button''>) sanando Sonar S6847/S1082 sem alterar fluxos; extracao de ViewerFindBar reduzindo
    S3776 para <=15 e preservando contrato de busca/visualizacao. Contratos e portoes preservados (149
    pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: handoff-2026-11-29-deps-calibracao-e-hub-files
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: plano-frentes-abertas-2026-09-08
  caminhos:
  - requirements.txt
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): sincronizado via uv lock/pip-compile com
    os novos pisos. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros,
    tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - data/engine_capabilities.json
  - engine/dream_timesfm_forecaster.py
  - llm/laya_bridge.py
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade; adicao de trajectory_uncertainty (noul) em _DREAM_S1_QUESTIONS
    e respect_circuit=True em s1_signal_for_node(); adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel; bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-07-procedencia-do-timesfm-e-json-do-cli
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-08-auditoria-de-tipagem-e-recorte-do-fingerprint
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-09-appkey-lida-por-string-e-a-fronteira-de-autoridade
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-09-remediacao-dependabot-httpx2
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
  caminhos:
  - api/v1/handlers.py
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade. Contratos e portoes preservados (149 pytest focados
    verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
  caminhos:
  - requirements.txt
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): sincronizado via uv lock/pip-compile com
    os novos pisos. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros,
    tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades).'
- registro: registro-2026-09-17-integracao-dream-rsi-e-timesfm-autopoiese
  caminhos:
  - engine/dream_timesfm_forecaster.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): adicao de trajectory_uncertainty (noul)
    em _DREAM_S1_QUESTIONS e respect_circuit=True em s1_signal_for_node(). Contratos e portoes preservados
    (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-18-saneamento-token-budget-e-harmonizacao-timesfm30
  caminhos:
  - engine/dream_timesfm_forecaster.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): adicao de trajectory_uncertainty (noul)
    em _DREAM_S1_QUESTIONS e respect_circuit=True em s1_signal_for_node(). Contratos e portoes preservados
    (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-19-loopback-e-visualizador-pdf-chrome
  caminhos:
  - api/v1/handlers.py
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; extracao de ViewerFindBar reduzindo S3776
    para <=15 e preservando contrato de busca/visualizacao. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-19-operador-local-dev-autenticacao
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): refatoracao acessivel de DialogBackdrop
    (<button type=''button''>) sanando Sonar S6847/S1082 sem alterar fluxos. Contratos e portoes preservados
    (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-19-universal-document-viewer-e-seguranca-csp-pdf
  caminhos:
  - api/v1/handlers.py
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; refatoracao acessivel de DialogBackdrop (<button
    type=''button''>) sanando Sonar S6847/S1082 sem alterar fluxos; extracao de ViewerFindBar reduzindo
    S3776 para <=15 e preservando contrato de busca/visualizacao. Contratos e portoes preservados (149
    pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-23-evolucao-pendencias-laya-e-tarefas
  caminhos:
  - llm/laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
  caminhos:
  - api/v1/handlers.py
  - llm/laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-24-harmonizacao-arquitetura-hibrida-vulkan-pytorch
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade. Contratos e portoes preservados (149 pytest focados
    verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-24-laya-gpu-homologacao-e-solver-bridge
  caminhos:
  - data/engine_capabilities.json
  - llm/laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade; adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-09-24-laya-multilingual-s1-integracao
  caminhos:
  - data/engine_capabilities.json
  - engine/dream_timesfm_forecaster.py
  - llm/laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade; adicao de trajectory_uncertainty (noul) em _DREAM_S1_QUESTIONS
    e respect_circuit=True em s1_signal_for_node(); adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-04-remediacao-dependabot-pypdf
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
  caminhos:
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-08-auditoria-e-evolucao-frontend
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): extracao de ViewerFindBar reduzindo S3776
    para <=15 e preservando contrato de busca/visualizacao. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - api/v1/handlers.py
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; bump SOTA de 9 deps (pandas 3.1.2, regex 2026.11.30,
    edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0, anthropic
    2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com os novos
    pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e portoes
    preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes
    Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit fix (cross-spawn
    7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c moderado;
    0 vulnerabilidades).'
- registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
  caminhos:
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes). Lock npm atualizado: remediacao de
    CVE em package-lock.json via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico
    e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades).'
- registro: registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade
  caminhos:
  - llm/laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): refatoracao acessivel de DialogBackdrop
    (<button type=''button''>) sanando Sonar S6847/S1082 sem alterar fluxos. Contratos e portoes preservados
    (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-19-saneamento-sonarqube-timesfm-e-a11y
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-19-verificacao-neural-timesfm-e-evolucao-ecossistema
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  caminhos:
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes). Lock npm atualizado: remediacao de
    CVE em package-lock.json via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico
    e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades).'
- registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  caminhos:
  - pyproject.toml
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes). Lock npm atualizado: remediacao de
    CVE em package-lock.json via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico
    e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  caminhos:
  - pyproject.toml
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes). Lock npm atualizado: remediacao de
    CVE em package-lock.json via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico
    e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - pyproject.toml
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes). Lock npm atualizado: remediacao de
    CVE em package-lock.json via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico
    e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-08-saneamento-pure-ascii-timesfm-e-handlers
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-10-google-genai-3-1-0
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
  caminhos:
  - data/engine_capabilities.json
  - llm/gemini_decisions.py
  - tests/test_gemini_decisions.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade; correcao P0 de bypass multimodal direto para nuvem,
    escalonamento completo Laya->Vegaml->Nuvem e reuso sem dupla inferencia; expansao de testes hermeticos
    cobrindo bypass multimodal, failover sem dupla inferencia e escalonamento S1. Contratos e portoes
    preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes
    Vitest verdes).'
- registro: registro-2026-11-12-pool-multimodal-e-refactors-sonar
  caminhos:
  - data/engine_capabilities.json
  - llm/gemini_decisions.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade; correcao P0 de bypass multimodal direto para nuvem,
    escalonamento completo Laya->Vegaml->Nuvem e reuso sem dupla inferencia. Contratos e portoes preservados
    (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade. Contratos e portoes preservados (149 pytest focados
    verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-12-review-sweeps-endurecimento-sota
  caminhos:
  - llm/gemini_decisions.py
  - tests/test_gemini_decisions.py
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): correcao P0 de bypass multimodal direto
    para nuvem, escalonamento completo Laya->Vegaml->Nuvem e reuso sem dupla inferencia; expansao de testes
    hermeticos cobrindo bypass multimodal, failover sem dupla inferencia e escalonamento S1. Contratos
    e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  caminhos:
  - pyproject.toml
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes). Lock npm atualizado: remediacao de
    CVE em package-lock.json via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico
    e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - llm/gemini_decisions.py
  - llm/laya_bridge.py
  - pyproject.toml
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): correcao P0 de bypass multimodal direto
    para nuvem, escalonamento completo Laya->Vegaml->Nuvem e reuso sem dupla inferencia; adicao de parametro
    opcional respect_circuit=None em laya_predict_remote mantendo assinatura retrocompativel; bump SOTA
    de 9 deps (pandas 3.1.2, regex 2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1,
    hypothesis 6.170.27, openai 3.61.0, anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile
    harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e portoes preservados (149
    pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).
    Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit fix (cross-spawn 7.0.6 ->
    7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c moderado;
    0 vulnerabilidades).'
- registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-14-llama-cpp-b12387-router-9931
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade. Contratos e portoes preservados (149 pytest focados
    verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-14-refino-laya-tracker-e-furb110
  caminhos:
  - llm/laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-14-stitch-skills-tsconfig-e-refatoracoes-sonar
  caminhos:
  - llm/laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
  caminhos:
  - data/engine_capabilities.json
  - llm/gemini_decisions.py
  - llm/laya_bridge.py
  - tests/test_gemini_decisions.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): atualizacao de laya-package=0.5.10, gemini-decisions-s1-cascade
    e registro aditivo de vegaml-08b/vegaml-cascade; correcao P0 de bypass multimodal direto para nuvem,
    escalonamento completo Laya->Vegaml->Nuvem e reuso sem dupla inferencia; adicao de parametro opcional
    respect_circuit=None em laya_predict_remote mantendo assinatura retrocompativel; expansao de testes
    hermeticos cobrindo bypass multimodal, failover sem dupla inferencia e escalonamento S1. Contratos
    e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-11-17-auditoria-fortificacao-backend-5-fases
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-17-elevacao-deps-google-genai-openai
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-11-17-fase-3-backend-estrutural-sota
  caminhos:
  - api/v1/handlers.py
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; bump SOTA de 9 deps (pandas 3.1.2, regex 2026.11.30,
    edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0, anthropic
    2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com os novos
    pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e portoes
    preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes
    Vitest verdes).'
- registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
  caminhos:
  - pyproject.toml
  - requirements.txt
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros,
    tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  - frontend/tsconfig.test.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): refatoracao acessivel de DialogBackdrop
    (<button type=''button''>) sanando Sonar S6847/S1082 sem alterar fluxos; extracao de ViewerFindBar
    reduzindo S3776 para <=15 e preservando contrato de busca/visualizacao; bump SOTA de 9 deps (pandas
    3.1.2, regex 2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27,
    openai 3.61.0, anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile
    com os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos
    e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades). Adicao de src/**/*.json em frontend/tsconfig.test.json sanando TS6307
    sem regressao em typecheck.'
- registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  caminhos:
  - api/v1/handlers.py
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - llm/gemini_decisions.py
  - tests/test_gemini_decisions.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; refatoracao acessivel de DialogBackdrop (<button
    type=''button''>) sanando Sonar S6847/S1082 sem alterar fluxos; correcao P0 de bypass multimodal direto
    para nuvem, escalonamento completo Laya->Vegaml->Nuvem e reuso sem dupla inferencia; expansao de testes
    hermeticos cobrindo bypass multimodal, failover sem dupla inferencia e escalonamento S1. Contratos
    e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): refatoracao acessivel de DialogBackdrop
    (<button type=''button''>) sanando Sonar S6847/S1082 sem alterar fluxos; bump SOTA de 9 deps (pandas
    3.1.2, regex 2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27,
    openai 3.61.0, anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile
    com os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos
    e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - llm/laya_bridge.py
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel; bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes). Lock npm atualizado: remediacao de
    CVE em package-lock.json via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico
    e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
  caminhos:
  - api/v1/handlers.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP. Contratos e portoes preservados (149 pytest
    focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - llm/laya_bridge.py
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): adicao de parametro opcional respect_circuit=None
    em laya_predict_remote mantendo assinatura retrocompativel; bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml
    0.20.5 e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright
    0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).'
- registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit
    fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c
    moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  - pyproject.toml
  - uv.lock
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): extracao de ViewerFindBar reduzindo S3776
    para <=15 e preservando contrato de busca/visualizacao; bump SOTA de 9 deps (pandas 3.1.2, regex 2026.11.30,
    edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0, anthropic
    2.15.0) e promocao explicita de vegaml==0.20.5; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5
    e demais upgrades. Contratos e portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros,
    tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes). Lock npm atualizado: remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades).'
- registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
  caminhos:
  - api/v1/handlers.py
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): preservacao do dict completo criteria em
    _s1_probe_schema_desc sem alterar rotas/contratos HTTP; refatoracao acessivel de DialogBackdrop (<button
    type=''button''>) sanando Sonar S6847/S1082 sem alterar fluxos; extracao de ViewerFindBar reduzindo
    S3776 para <=15 e preservando contrato de busca/visualizacao. Contratos e portoes preservados (149
    pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros, 15 testes Vitest verdes).
    Lock npm atualizado: remediacao de CVE em package-lock.json via npm audit fix (cross-spawn 7.0.6 ->
    7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7 para GHSA-qxr8-q827-836c moderado;
    0 vulnerabilidades).'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): bump SOTA de 9 deps (pandas 3.1.2, regex
    2026.11.30, edge-tts 7.4.2, laya 0.5.10, pylint 4.1.5, cmake 4.5.1, hypothesis 6.170.27, openai 3.61.0,
    anthropic 2.15.0) e promocao explicita de vegaml==0.20.5; sincronizado via uv lock/pip-compile com
    os novos pisos; lockfile harmonizado com laya 0.5.10, vegaml 0.20.5 e demais upgrades. Contratos e
    portoes preservados (149 pytest focados verdes, ruff/pyright 0 erros, tsc --noEmit/eslint 0 erros,
    15 testes Vitest verdes).'
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: auditoria-cwv-lighthouse-2026-09-01
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-09-10-importacao-visivel-hh-hrc
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-09-10-publicacao-inputs-mtt
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-11-10-lock-bundle-analyzer-16-4-6
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
- registro: registro-2026-11-24-seguranca-github-codeql-dependabot-knip
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen / Neon): remediacao de CVE em package-lock.json
    via npm audit fix (cross-spawn 7.0.6 -> 7.1.2 para GHSA-ghv9-86vm-4v8m critico e glob 14.0.4 -> 14.0.7
    para GHSA-qxr8-q827-836c moderado; 0 vulnerabilidades). Contratos, integridade SHA-512 e suite Vitest
    focada (15 testes) preservados.'
---

# Registro — Upgrade de Deps SOTA, Remediação S1/Vegaml/TimesFM e SonarLint Frontend

## Resumo Executivo

1. **Dependências SOTA (Fase 0):** elevação e sincronização em `pyproject.toml`, `requirements.txt` e `uv.lock` de `pandas` (`3.1.2`), `regex` (`2026.11.30`), `edge-tts` (`7.4.2`), `laya` (`0.5.10`), `vegaml` (`0.20.5` promovido explicitamente), `pylint` (`4.1.5`), `cmake` (`4.5.1`), `hypothesis` (`6.170.27`), `openai` (`3.61.0`) e `anthropic` (`2.15.0`).
2. **Remediação da Auditoria Devin SWE 2.0 (Fases 1–4):**
   - `llm/gemini_decisions.py`: corrigido bypass multimodal P0 (envia mídia direto ao `gemini-decision-1` sem stringificar para o classificador textual), corrigida escalação `laya -> vegaml -> nuvem` em `_avaliar_predicao_laya_ou_escalonar` (`missing`, `band_qids` mesmo sem chave de nuvem e `min_confidence`), e eliminado re-eval duplicado em `_failover_para_laya_apos_erro_nuvem` via `_avaliar_vegaml_com_candidato` (`vegaml_existente`).
   - `llm/vegaml_bridge.py`: corrigido erro `pyright` L318 (`load_review_bands`), conectado `_load_cascade_tier` (`quantize`/`threads`) ao `Cascade`, adicionado `_observe: bool = True` evitando dupla observação no `Monitor`, ajustado `engine_id=model_used` em `vegaml_provenia` e atualizada docstring para entrada textual/estruturada.
   - `llm/laya_bridge.py` & `engine/dream_timesfm_forecaster.py`: adicionado `respect_circuit: bool | None = None` em `laya_predict_remote`; adicionado `trajectory_uncertainty` (`noul`) em `_DREAM_S1_QUESTIONS` com `respect_circuit=True` em `s1_signal_for_node()`.
   - `api/v1/handlers.py`, `scripts/laya_teacher_canary.py`, `scripts/vegaml_pseudolabel.py`: preservado dicionário completo `criteria` em `_schema_desc` / `_s1_probe_schema_desc`; IDs determinísticos `f"{pack}-{state_hash}"`, backoff de 429 (`retry_after`) e saneamento `ruff`/`pyright`.
   - `frontend/src/constants/s1-question-packs.json`, `data/vegaml_pseudo_*.jsonl`, `data/engine_capabilities.json`: renomeado `compliance_risk -> hero_action` no pack `poker`, corrigido typo no pack `support`, deduplicados IDs nos JSONLs (`61`, `47`, `39` únicos), arquivada calibração degradada em `data/archive/vegaml_calibration_20261129_n40_degraded.json` (gitignored), e adicionadas capacidades `vegaml-08b` e `vegaml-cascade` com `laya-package=0.5.10`.
   - `scripts/timesfm_spike.py` & `scripts/vegaml_finetune_local.py`: zerados erros de `pyright`.
3. **Frontend — achados SonarLint e TS6307 sanados:**
   - `frontend/tsconfig.test.json`: adicionado `src/**/*.json` ao `include` sanando `TS6307` em `s1-question-packs.json`.
   - `frontend/src/app/(lab)/templo/s1-cascade/page.tsx`: removida sobrescrita de tipo `unknown` (`S6571`), extraídos helpers (`formatScalar`, `normalizeTypedRecord`, `normalizeRawScalar`, `cascadeStepClass`, `CELL_TONE_CLASS`, `renderEngineBadge`, `formatProbeError`) reduzindo complexidade cognitiva de 28 -> 25 -> `<= 15` (`S3776`, incluindo decomposição de `normalizeTypedRecord`), sanados `S6551`, `S3358`, `S6582` e `S6772`.
   - `frontend/src/app/(user)/dashboard/files/page.tsx`: substituído handler em `<div>` de `DialogBackdrop` por `<button type="button" aria-label="Fechar diálogo" tabIndex={-1} ... />` (`S6847` / `S1082`).
   - `frontend/src/components/files/UniversalDocumentViewer.tsx`: extraídos `ViewerFindBar`, helpers puros (`computeViewerFileFlags`), `useViewerFind` e `useViewerEditing` reduzindo complexidade cognitiva (`S3776`) de 17 para `<= 15`.
4. **Arquivos adicionais incluídos no commit por ordem explícita do Tier 0:**
   - `reports/agent-calibration/daily/2026-11-29.json`, `reports/agent-calibration/daily/2026-11-30.json` e `tests/test_s1_probe_and_pipeline.py`.


5. **Segurança npm (`package-lock.json` apenas):** `npm audit fix` elevou `cross-spawn` (`7.0.6 -> 7.1.2`, crítico `GHSA-ghv9-86vm-4v8m`) e `glob` (`14.0.4 -> 14.0.7`, moderado `GHSA-qxr8-q827-836c`) com `0` vulnerabilidades no `npm audit` e `15` testes Vitest focados verdes.

## Portões Executados Antes do Commit

- `ruff check` + `ruff format --check` (15 arquivos Python): limpo.
- `pyright` (14 módulos/scripts/testes Python modificados/criados): `0 errors, 0 warnings, 0 informations` (observado pre-existente em `tests/test_laya_bridge.py` L374-376 não modificado).
- `pytest` (9 suítes): `149 passed in 79.51s`.
- `tsc --noEmit`, `eslint` (3 arquivos `.tsx`) e `Vitest` (15 testes em 2 suítes): todos verdes.
