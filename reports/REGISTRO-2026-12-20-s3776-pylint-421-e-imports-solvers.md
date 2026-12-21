---
id: registro-2026-12-20-s3776-pylint-421-e-imports-solvers
tipo: registro
escopo: Refatoracoes S3776 em solver_portfolio.py e ciclo_obsolescencia.py, bump pylint>=4.2.1 (astroid 4.4.2) e harmonizacao importlib para highspy/cvc5/z3
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T23:59:00-03:00'
atualizado_em: '2026-12-20T23:59:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- engine/solver_portfolio.py
- pyproject.toml
- scripts/ops/ciclo_obsolescencia.py
- uv.lock
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 731257112bbc1459a4a184accfceb4546f5b6cb9
  session_id: d302c219-f583-464a-aaa8-6cc4d5623042
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-20'
verificado:
- 'uv lock --upgrade-package pylint + uv sync --all-groups --all-extras: pylint 4.2.1 e astroid 4.4.2 instalados; clarabel/highspy/cvc5/z3 OK'
- 'ruff check e ruff format --check: All checks passed (768 arquivos formatados)'
- 'pyright --project pyproject.toml: 0 errors, 0 warnings, 0 informations'
- 'pytest tests/test_solver_backends_parity.py tests/test_ciclo_obsolescencia.py: 15 passed (0 erros, 0 warnings)'
nao_verificado:
- 'CI remoto pos-push em RaphaelVitoi/Site'
pendencias: []
pendencias_resolvidas: []
revisoes_de_ancora:
- registros:
  - design-2026-12-06-roadmap-reestruturacao-e-paradigmas-pmev
  - registro-2026-12-12-laya-060-migracao-e-saneamento-lint
  - registro-2026-12-20-fail-closed-lp-bounds-e-s1192
  caminhos:
  - engine/solver_portfolio.py
  parecer: 'Extracao de _bound_value/_parse_lp_bound_pair reduz complexidade cognitiva de _resolve_lp_bounds (S3776) preservando fail-closed; imports dinamicos importlib.import_module para highspy, cvc5.pythonic e z3 eliminam 3 supressores e evitam falsos positivos em venvs minimos.'
- registro: registro-2026-12-20-deps-diagnosticos-submodulos-e-trilogia
  caminhos:
  - engine/solver_portfolio.py
  - scripts/ops/ciclo_obsolescencia.py
  parecer: 'Continuacao direta do saneamento SonarLint S3776 em _resolve_lp_bounds e ciclo_obsolescencia.main sem alterar comportamento ou contratos.'
- registros:
  - registro-2026-12-15-solvers-reconciliacao
  - registro-2026-12-16-integracao-total-dois-repositorios
  caminhos:
  - engine/solver_portfolio.py
  - uv.lock
  parecer: 'Bump isolado de pylint 4.2.0->4.2.1 (astroid 4.4.1->4.4.2) e refatoracoes puras de complexidade/imports opcionais em solver_portfolio.py; todos os testes de paridade permanecem verdes.'
- registro: registro-2026-12-20-ciclo-obsolescencia-lapide-e-reclassificacao
  caminhos:
  - scripts/ops/ciclo_obsolescencia.py
  parecer: 'Extracao de _build_parser, _imprimir_rotacao_memorias e _imprimir_resultado_ciclo reduz complexidade cognitiva de main() (S3776) preservando codigos de saida 0 e 2 (S3516) e saidas CLI/JSON.'
- registros:
  - auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
  - handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  - handoff-2026-10-08-auditoria-e-remediacao-backend
  - handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  - handoff-2026-11-15-translategemma-timesfm-laya-roi
  - handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  - handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  - handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  - handoff-2026-12-09-biblioteca-formato
  - plan-dependency-boundary-reconciliation-2026-09-01
  - plano-laya-integracao-s1s2-pmev-2026-09-20
  - registro-2026-09-09-remediacao-dependabot-httpx2
  - registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  - registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  - registro-2026-10-04-remediacao-dependabot-pypdf
  - registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
  - registro-2026-10-08-auditoria-e-remediacao-backend
  - registro-2026-10-13-remediacao-dependabot-e-offload-strata
  - registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  - registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  - registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  - registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
  - registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
  - registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
  - registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  - registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
  - registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  - registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
  - registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  - registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
  - registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
  - registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  - registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  - registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  - registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  - registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
  - registro-2026-11-08-elevacao-dependencias-regex-e-laya
  - registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  - registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  - registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
  - registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  - registro-2026-11-10-bump-deps-e-extra-paths-pylance
  - registro-2026-11-10-google-genai-3-1-0
  - registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
  - registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  - registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  - registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  - registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  - registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  - registro-2026-11-14-laya-pylint-e-refactors-sonar
  - registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  - registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
  - registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
  - registro-2026-11-17-elevacao-deps-google-genai-openai
  - registro-2026-11-17-fase-3-backend-estrutural-sota
  - registro-2026-11-17-saneamento-deps-lint-typecheck-build
  - registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
  - registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  - registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
  - registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  - registro-2026-12-06-fase1-modularizacao-e-deps
  - registro-2026-12-07-sonarlint-12achados-deps
  - registro-2026-12-08-google-genai-3-8-0
  - registro-2026-12-08-sonar-a11y-deps
  - registro-2026-12-09-python3153-sonar-automacoes
  - registro-2026-12-10-deps-hypothesis-tenacity
  - registro-2026-12-11-deps-bumps-guard-cp315
  - registro-2026-12-12-openai-3-68-0
  - registro-2026-12-12-reconciliacao-render-vegalite
  - registro-2026-12-13-sonarlint-deps-e-reconciliacao-ancoras
  - registro-2026-12-15-bumps2-reconciliacao
  - registro-2026-12-15-deps-md032-reconciliacao
  - registro-2026-12-17-elevacao-insumo-consumo-e-reconciliacao
  - registro-2026-12-19-remediacao-orjson-e-deps
  - validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - uv.lock
  parecer: 'Bump pontual de dev-dependency pylint 4.2.0->4.2.1 (e astroid 4.4.1->4.4.2) sem alterar nenhuma dependencia de runtime ou extras.'
---

# Registro — S3776 (`solver_portfolio` / `ciclo_obsolescencia`), `pylint 4.2.1` e Imports Opcionais

## Resumo

- `engine/solver_portfolio.py`: extraídos `_bound_value()` e `_parse_lp_bound_pair()` (`S3776` 20 → baixo) preservando validação fail-closed; `highspy`, `cvc5.pythonic` e `z3` convertidos para `importlib.import_module(...)` (alinhando com `clarabel` e `scipy.sparse`, removendo supressores e blindando contra falsos positivos em venvs mínimos).
- `scripts/ops/ciclo_obsolescencia.py`: extraídos `_build_parser()`, `_imprimir_rotacao_memorias()` e `_imprimir_resultado_ciclo()` (`S3776` 24 → baixo), mantendo exit codes `0` e `2` (`S3516`).
- `pyproject.toml` + `uv.lock`: bump `pylint>=4.2.1` (`astroid 4.4.2`) nas duas listas espelhadas (`[project.optional-dependencies]` e `[dependency-groups]`).
