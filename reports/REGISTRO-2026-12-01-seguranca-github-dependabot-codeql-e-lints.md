---
id: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
tipo: registro
escopo: Site -- remediacao CodeQL py/path-injection (#35-#40), Dependabot npm/ws/minimatch (#340/#342/#343), deps anthropic/knip e saneamento
  lint/tipagem
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-12-01T19:50:00-03:00'
atualizado_em: '2026-12-01T19:50:00-03:00'
commit: HEAD
classes:
- interno
- registro
- seguranca
- dependencias
- saneamento
caminhos:
- api/v1/handlers_files.py
- frontend/package.json
- frontend/src/app/(user)/dashboard/files/page.tsx
- package-lock.json
- package.json
- pyproject.toml
- reports/REGISTRO-2026-12-01-seguranca-github-dependabot-codeql-e-lints.md
- tests/test_files_ecosystem_api.py
- tests/test_laya_bridge.py
- tests/test_record_index.py
- uv.lock
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Gemini 4 Hydrogen
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-01'
verificado:
- 'npm run check:fast (ruff check ., pyright --project pyproject.toml, eslint ., tsc --build tsconfig.json): 0 erros, 0 warnings.'
- 'ruff format --check nos 4 arquivos Python alterados: 4 files already formatted.'
- 'uv pip check (254 pacotes), pip_audit -r requirements.txt e pip_audit .venv (5 aceites chromadb): 0 vulnerabilidades.'
- 'npm audit --audit-level=low (Site e raiz multiprojeto) e npm ls ws minimatch knip: 0 vulnerabilidades (ws@8.23.1, minimatch@11.0.10, knip@6.50.0).'
- 'npm run test (frontend Jest): 120 passed, 120 total (776 tests passed).'
- 'pytest focado (test_files_ecosystem_api, test_servico_de_arquivo_2026_09_30, test_backend_hardening, test_fronteira_produto_operador): 82 passed
  in 19.66s; test_requirements_sync: 4 passed; test_laya_bridge + test_record_index (selecao + full): passes.'
- 'npm run sota:audit (cwv_gate.ps1 em http://localhost:3000): 0 erros, 0 warnings nas 5 fases (LCP 424.74ms, TTFB 125.48ms, CLS 9.31e-5, TBT
  32.496ms, AXE 0, CVE 0, SRI VERIFIED).'
nao_verificado:
- 'Fechamento remoto dos alertas GitHub Dependabot (#340, #342, #343) e CodeQL (#35-#40) apos git push para origin/master.'
referencias_nao_resolviveis:
- .agents/skills/tsconfig.json
revisoes_de_ancora:
- registro: plan-dependency-boundary-reconciliation-2026-09-01
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: auditoria-cwv-lighthouse-2026-09-01
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): estreitamento assert fm is not None e descarte _ em tests/test_record_index.py (pyright
    0 erros). Ancora e invariantes preservados.'
- registro: auditoria-2026-10-08-integralidade-backend
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: handoff-2026-09-22-integracao-system1-llm-dashboard
  caminhos:
  - tests/test_laya_bridge.py
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anotacao de retorno LayaPrediction em _pred_com_answers (pyright 0 erros); estreitamento
    assert fm is not None e descarte _ em tests/test_record_index.py (pyright 0 erros). Ancora e invariantes preservados.'
- registro: handoff-2026-09-24-laya-multilingual-s1-integracao
  caminhos:
  - tests/test_laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anotacao de retorno LayaPrediction em _pred_com_answers (pyright 0 erros). Ancora e invariantes
    preservados.'
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - package-lock.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - tests/test_laya_bridge.py
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs); anotacao
    de retorno LayaPrediction em _pred_com_answers (pyright 0 erros). Ancora e invariantes preservados.'
- registro: handoff-2026-11-14-decision1-laya-s1-s2-e-ancoras
  caminhos:
  - tests/test_laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anotacao de retorno LayaPrediction em _pred_com_answers (pyright 0 erros). Ancora e invariantes
    preservados.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - frontend/package.json
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs); classe
    canonica Tailwind bg-white/3 em frontend/src/app/(user)/dashboard/files/page.tsx. Ancora e invariantes preservados.'
- registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
  caminhos:
  - tests/test_laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anotacao de retorno LayaPrediction em _pred_com_answers (pyright 0 erros). Ancora e invariantes
    preservados.'
- registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
  caminhos:
  - frontend/package.json
  - package-lock.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: handoff-2026-11-28-dashboard-files-ecossistema-cloud
  caminhos:
  - api/v1/handlers_files.py
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - tests/test_files_ecosystem_api.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): saneamento CodeQL py/path-injection (#35-#40) em api/v1/handlers_files.py com regressao
    CRUD/traversal em tests/test_files_ecosystem_api.py; classe canonica Tailwind bg-white/3 em frontend/src/app/(user)/dashboard/files/page.tsx.
    Ancora e invariantes preservados.'
- registro: handoff-2026-11-29-deps-calibracao-e-hub-files
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - pyproject.toml
  - tests/test_laya_bridge.py
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); anotacao de retorno LayaPrediction em _pred_com_answers (pyright 0 erros). Ancora e invariantes preservados.'
- registro: registro-2026-09-01-resolucao-de-skill-e-referencia-por-ponto-de-partida
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): estreitamento assert fm is not None e descarte _ em tests/test_record_index.py (pyright
    0 erros). Ancora e invariantes preservados.'
- registro: registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-09-05-fechamento-do-ciclo-de-calibracao
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): estreitamento assert fm is not None e descarte _ em tests/test_record_index.py (pyright
    0 erros). Ancora e invariantes preservados.'
- registro: registro-2026-09-07-padronizacao-sistemica-markdownlint
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-09-08-alternancia-de-extensoes-no-portao-de-registro
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): estreitamento assert fm is not None e descarte _ em tests/test_record_index.py (pyright
    0 erros). Ancora e invariantes preservados.'
- registro: registro-2026-09-08-ruff-format-e-o-ci-vermelho
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): estreitamento assert fm is not None e descarte _ em tests/test_record_index.py (pyright
    0 erros). Ancora e invariantes preservados.'
- registro: registro-2026-09-09-actionlint-e-a-fronteira-do-submodulo
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-09-09-prisma-generate-e-o-typecheck-do-ci
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-09-09-remediacao-dependabot-httpx2
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-09-10-importacao-visivel-hh-hrc
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-09-10-publicacao-inputs-mtt
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): estreitamento assert fm is not None e descarte _ em tests/test_record_index.py (pyright
    0 erros). Ancora e invariantes preservados.'
- registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-09-13-g2-so-bloqueia-registro-vigente
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): estreitamento assert fm is not None e descarte _ em tests/test_record_index.py (pyright
    0 erros). Ancora e invariantes preservados.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): estreitamento assert fm is not None e descarte _ em tests/test_record_index.py (pyright
    0 erros). Ancora e invariantes preservados.'
- registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-09-19-operador-local-dev-autenticacao
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): classe canonica Tailwind bg-white/3 em frontend/src/app/(user)/dashboard/files/page.tsx.
    Ancora e invariantes preservados.'
- registro: registro-2026-09-19-universal-document-viewer-e-seguranca-csp-pdf
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): classe canonica Tailwind bg-white/3 em frontend/src/app/(user)/dashboard/files/page.tsx.
    Ancora e invariantes preservados.'
- registro: 2026-09-22-auditoria-frontend-4-itens
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
  caminhos:
  - tests/test_laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anotacao de retorno LayaPrediction em _pred_com_answers (pyright 0 erros). Ancora e invariantes
    preservados.'
- registro: registro-2026-09-24-laya-multilingual-s1-integracao
  caminhos:
  - tests/test_laya_bridge.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anotacao de retorno LayaPrediction em _pred_com_answers (pyright 0 erros). Ancora e invariantes
    preservados.'
- registro: registro-2026-10-04-remediacao-dependabot-pypdf
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
  caminhos:
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - package-lock.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): classe canonica Tailwind bg-white/3 em frontend/src/app/(user)/dashboard/files/page.tsx.
    Ancora e invariantes preservados.'
- registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - tests/test_laya_bridge.py
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs); anotacao
    de retorno LayaPrediction em _pred_com_answers (pyright 0 erros). Ancora e invariantes preservados.'
- registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
  caminhos:
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-08-refinamento-sonarlint-e-code-review-triage
  caminhos:
  - frontend/package.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-11-08-saneamento-code-review-triage
  caminhos:
  - frontend/package.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-10-google-genai-3-1-0
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-10-lock-bundle-analyzer-16-4-6
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-12-review-sweeps-endurecimento-sota
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-11-13-avisos-do-portao-e-saude-da-malha
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): estreitamento assert fm is not None e descarte _ em tests/test_record_index.py (pyright
    0 erros). Ancora e invariantes preservados.'
- registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
  caminhos:
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-17-auditoria-fortificacao-backend-5-fases
  caminhos:
  - api/v1/handlers_files.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): saneamento CodeQL py/path-injection (#35-#40) em api/v1/handlers_files.py com regressao
    CRUD/traversal em tests/test_files_ecosystem_api.py. Ancora e invariantes preservados.'
- registro: registro-2026-11-17-elevacao-deps-google-genai-openai
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-11-17-fase-3-backend-estrutural-sota
  caminhos:
  - api/v1/handlers_files.py
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); saneamento CodeQL py/path-injection (#35-#40) em api/v1/handlers_files.py com regressao CRUD/traversal em tests/test_files_ecosystem_api.py.
    Ancora e invariantes preservados.'
- registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  caminhos:
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
  caminhos:
  - frontend/package.json
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - package-lock.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs); classe
    canonica Tailwind bg-white/3 em frontend/src/app/(user)/dashboard/files/page.tsx. Ancora e invariantes preservados.'
- registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): classe canonica Tailwind bg-white/3 em frontend/src/app/(user)/dashboard/files/page.tsx.
    Ancora e invariantes preservados.'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - frontend/package.json
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs); classe
    canonica Tailwind bg-white/3 em frontend/src/app/(user)/dashboard/files/page.tsx. Ancora e invariantes preservados.'
- registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: registro-2026-11-24-seguranca-github-codeql-dependabot-knip
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs). Ancora e invariantes preservados.'
- registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
  caminhos:
  - frontend/package.json
  - package-lock.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
  caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat); knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json (npm audit 0 CVEs). Ancora
    e invariantes preservados.'
- registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
  caminhos:
  - api/v1/handlers_files.py
  - frontend/package.json
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - package-lock.json
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): knip ^6.50.0, overrides ws ^8.23.1 e minimatch ^11.0.10 harmonizados com package-lock.json
    (npm audit 0 CVEs); saneamento CodeQL py/path-injection (#35-#40) em api/v1/handlers_files.py com regressao CRUD/traversal em tests/test_files_ecosystem_api.py;
    classe canonica Tailwind bg-white/3 em frontend/src/app/(user)/dashboard/files/page.tsx. Ancora e invariantes preservados.'
- registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
- registro: validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): estreitamento assert fm is not None e descarte _ em tests/test_record_index.py (pyright
    0 erros). Ancora e invariantes preservados.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-01 (Gemini 4 Hydrogen): anthropic>=2.16.0 em pyproject.toml ([llm-sdks]/[all]) e uv.lock (v2.15.0 -> v2.16.0,
    uv pip check 254 compat). Ancora e invariantes preservados.'
---

# Registro — Remediacao GitHub/Dependabot/CodeQL, Dependencias e Saneamento

1. **Dependencias:** `ws` harmonizado em `^8.23.1` (raiz multiprojeto e `overrides` de `Site`/`frontend`), `minimatch` elevado para `^11.0.10` (`#340`/`#342`/`GHSA-hqmv-qgp3-jx75`), `knip` elevado para `^6.50.0` e `anthropic` elevado para `>=2.16.0` (`uv.lock` atualizado).
2. **Seguranca CodeQL (`#35`–`#40`, `py/path-injection`):** em `api/v1/handlers_files.py`, removida a checagem `file_path.is_dir()` em `_is_sensitive_path`, invertida a ordem de `_is_file_access_allowed` (fronteira primeiro, sensibilidade depois) e reescrito `_resolve_write_target` via `_match_safe_root_path` (`os.path.normpath` + prefixo direto + `os.path.realpath` + `is_relative_to`), com regressao CRUD/traversal em `tests/test_files_ecosystem_api.py`.
3. **Saneamento:** estreitamento `assert fm is not None` e descarte `_` em `tests/test_record_index.py`, retorno `LayaPrediction` em `tests/test_laya_bridge.py`, classe canonica `bg-white/3` em `frontend/src/app/(user)/dashboard/files/page.tsx` e remocao do `tsconfig.json` orfao em `.agents/skills/tsconfig.json`.
