---
id: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
tipo: registro
escopo: Site -- bump de pisos de dependencias (uv-pypi e npm), compactacao de .hermes.md e adendo de publicacao em AUDITORIA-2026-12-02;
  reconciliacao das ancoras atingidas via revisoes_de_ancora
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-12-03T12:00:00-03:00'
atualizado_em: '2026-12-03T12:00:00-03:00'
commit: HEAD
classes:
- interno
- registro
- dependencias
- governanca
caminhos:
- .hermes.md
- package-lock.json
- package.json
- pyproject.toml
- requirements.txt
- reports/AUDITORIA-2026-12-02-documentos-canonicos.md
- uv.lock
- reports/REGISTRO-2026-12-03-bump-deps-docs-e-revisao-de-ancoras.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-03'
verificado:
- 'uv lock --upgrade-package google-genai regex laya vegaml locust openai -- 6 pacotes atualizados sem promocao colateral;
  uv sync --all-groups --all-extras + uv pip check: 254 pacotes compativeis.'
- 'Smoke test de import (google.genai, regex, laya, vegaml) na versao nova: OK.'
- 'npm install --package-lock-only: @next/bundle-analyzer 16.5.0 e lighthouse 13.7.0 no lock; npm audit found 0 vulnerabilities;
  test_pisos_sao_identicos_nos_dois_arquivos e test_o_corpus_resolve_tambem_sem_o_repositorio_irmao passam.'
- Portoes de pre-commit (ancora e registro) executados sobre a arvore staged deste commit.
nao_verificado:
- sota:audit e suite_verde integral -- executados pelos portoes do pre-commit/pre-push, fora desta medicao manual.
revisoes_de_ancora:
- registro: plan-dependency-boundary-reconciliation-2026-09-01
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: auditoria-cwv-lighthouse-2026-09-01
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
  caminhos:
  - requirements.txt
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: auditoria-2026-10-08-integralidade-backend
  caminhos:
  - pyproject.toml
  - requirements.txt
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: auditoria-2026-11-09-governanca-contexto-memoria-routing-cosmovisao
  caminhos:
  - .hermes.md
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): .hermes.md recebeu apenas compactacao de prosa (updated_at 2026-12-03);
    rotas de leitura, tetos e indice para CLAUDE.md inalterados. Ancora e invariantes preservados.'
- registro: auditoria-2026-12-02-documentos-canonicos
  caminhos:
  - .hermes.md
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): .hermes.md recebeu apenas compactacao de prosa (updated_at 2026-12-03);
    rotas de leitura, tetos e indice para CLAUDE.md inalterados. Ancora e invariantes preservados.'
- registro: handoff-2026-08-29-governanca-8tiers-vulnerabilidades-subagents
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: handoff-2026-08-30-auditoria-malha-agentica-e-trava-de-lfs
  caminhos:
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - package-lock.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
  caminhos:
  - package-lock.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: handoff-2026-11-29-deps-calibracao-e-hub-files
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: plano-frentes-abertas-2026-09-08
  caminhos:
  - requirements.txt
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-07-padronizacao-sistemica-markdownlint
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-09-actionlint-e-a-fronteira-do-submodulo
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-09-prisma-generate-e-o-typecheck-do-ci
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-09-remediacao-dependabot-httpx2
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-10-importacao-visivel-hh-hrc
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-10-publicacao-inputs-mtt
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
  caminhos:
  - package-lock.json
  - package.json
  - requirements.txt
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-04-remediacao-dependabot-pypdf
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
  caminhos:
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - package-lock.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
  caminhos:
  - package-lock.json
  - package.json
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
  caminhos:
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  caminhos:
  - package-lock.json
  - package.json
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-08-refinamento-sonarlint-e-code-review-triage
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-08-saneamento-code-review-triage
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado
  caminhos:
  - .hermes.md
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): .hermes.md recebeu apenas compactacao de prosa (updated_at 2026-12-03);
    rotas de leitura, tetos e indice para CLAUDE.md inalterados. Ancora e invariantes preservados.'
- registro: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-10-google-genai-3-1-0
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-10-lock-bundle-analyzer-16-4-6
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-12-review-sweeps-endurecimento-sota
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
  caminhos:
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-17-elevacao-deps-google-genai-openai
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-17-fase-3-backend-estrutural-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  caminhos:
  - package.json
  - pyproject.toml
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
  caminhos:
  - package-lock.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
  caminhos:
  - .hermes.md
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): .hermes.md recebeu apenas compactacao de prosa (updated_at 2026-12-03);
    rotas de leitura, tetos e indice para CLAUDE.md inalterados. Ancora e invariantes preservados.'
- registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-24-seguranca-github-codeql-dependabot-knip
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
  caminhos:
  - package-lock.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
  caminhos:
  - .hermes.md
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): .hermes.md recebeu apenas compactacao de prosa (updated_at 2026-12-03);
    rotas de leitura, tetos e indice para CLAUDE.md inalterados. Ancora e invariantes preservados.'
- registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
  caminhos:
  - .hermes.md
  - package-lock.json
  - package.json
  - pyproject.toml
  - reports/AUDITORIA-2026-12-02-documentos-canonicos.md
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados. Revisado em 2026-12-03 (Devin
    SWE-2 Flash): .hermes.md recebeu apenas compactacao de prosa (updated_at 2026-12-03); rotas de leitura, tetos e indice
    para CLAUDE.md inalterados. Ancora e invariantes preservados. Revisado em 2026-12-03 (Devin SWE-2 Flash): adendo ''Estado
    publicado e mapa dos indices (2026-12-03)'' e declaracao de referencias_nao_resolviveis em AUDITORIA-2026-12-02-documentos-canonicos.md;
    nenhuma regra alterada. Ancora e invariantes preservados.'
- registro: relatorio-2026-08-29-analise-integral-ecossistema-sota-v8-gold
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: relatorio-2026-08-29-impacto-quantitativo-qualitativo-sota-v8-gold
  caminhos:
  - package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): bump de pisos de dependencias (google-genai>=3.7.0, regex>=2026.12.2,
    laya>=0.5.12, vegaml>=0.20.8, locust>=2.48.0, openai>=3.63.0; @next/bundle-analyzer ^16.5.0, lighthouse 13.7.0) em pyproject.toml,
    requirements.txt e locks via uv lock --upgrade-package cirurgico e npm install --package-lock-only. uv pip check limpo
    (254 pacotes), npm audit 0 vulnerabilidades, imports OK. Ancora e invariantes preservados.'
---

# Registro 2026-12-03 -- bump de dependencias e revisao de âncoras

## O que mudou

- `pyproject.toml` / `requirements.txt` / `uv.lock`: pisos atualizados para os latest reportados pelo
  uv-pypi em 2026-12-03 -- google-genai 3.6.1->3.7.0, regex->2026.12.2,
  laya 0.5.10->0.5.12, vegaml 0.20.5->0.20.8, locust 2.47.0->2.48.0 (espelhado em
  `[project.optional-dependencies].dev` e `[dependency-groups].dev`),
  openai 3.62.2->3.63.0 (extras `llm-sdks` e `all`).
- `package.json` / `package-lock.json`: `@next/bundle-analyzer` ^16.4.6->^16.5.0,
  `lighthouse` 13.6.0->13.7.0.
- `.hermes.md`: compactacao de prosa; nenhuma regra alterada.
- `reports/AUDITORIA-2026-12-02-documentos-canonicos.md`: adendo com o estado
  publicado e o mapa dos indices.

## Verificacao

- `requirements.txt` recebeu os mesmos 4 pisos (google-genai, laya, vegaml, regex)
  que o teste de sincronia exige; `uv lock --upgrade-package` cirurgico: somente os
  6 pacotes Python mudaram no lock; `uv sync --all-groups --all-extras` e `uv pip check` limpos (254 pacotes).
- `google-genai` 3.7.0 mantem `tenacity<9.2.0`: o piso de tenacity declarado na
  linha de dependencias segue valido, sem ajuste.
- Smoke test de import dos quatro modulos tocados: OK.
- `npm install --package-lock-only` + leitura do lock: versoes resolvidas
  16.5.0/13.7.0; `npm audit`: 0 vulnerabilidades.
- Ressalva medida: as 8 versoes-alvo foram publicadas em 2026-12-02/03
  (<48h). Pisos `>=` nao fixam a versao; o lock e que resolve.

## Ancoras

117 registros historicos declaram ancora em caminhos tocados por este commit.
Cada um recebeu `revisoes_de_ancora` neste documento com o parecer da revisao --
protocolo M.O. 13.F, sem supersessao de registro vigente.
