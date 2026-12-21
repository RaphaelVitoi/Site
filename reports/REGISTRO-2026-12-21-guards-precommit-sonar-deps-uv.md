---
id: registro-2026-12-21-guards-precommit-sonar-deps-uv
tipo: registro
escopo: Liga guards LaTeX e Ruff no .husky/pre-commit, corrige SonarLint S3776/S1075,
  eleva fastapi/pyarrow em pyproject.toml/uv.lock e inclui memoria tinsel-alpha autorizada
  pelo Tier 0
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-21T13:22:00-03:00'
atualizado_em: '2026-12-21T13:22:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- .claude/agent-memory/tinsel-alpha/MEMORY.md
- .claude/agent-memory/tinsel-alpha/NOTEPAD.md
- .husky/pre-commit
- pyproject.toml
- requirements.txt
- scripts/maintenance/update_profiles.py
- scripts/ops/check_latex_integridade.py
- uv.lock
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 1d060b8c7ceea302ed427b3231fafa73113c4059
  session_id: abbd8855-61b3-4aea-9f74-bf5bf8e083bf
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-21'
verificado:
- 'Guards #2b (check_latex_integridade.py em .md staged) e #2c (ruff check em .py
  staged) adicionados a .husky/pre-commit; sintaxe validada via Git sh -n (exit 0).'
- SonarLint python:S3776 resolvido em scripts/ops/check_latex_integridade.py (main
  refatorada com _coletar_arquivos, _verificar_caminhos e _verificar_stage).
- SonarLint python:S1075 resolvido em scripts/maintenance/update_profiles.py (paths
  parametrizados via Path/argparse e variaveis WSL_ROOT_HOME/WSL_USER_HOME).
- fastapi>=0.168.4 e pyarrow>=27.0.0 resolvidos em pyproject.toml/uv.lock e sincronizados
  no .venv (extras all, pmev, control-plane restaurados; legacy-chroma omitido).
- ruff check . (All checks passed!), pytest tests/test_check_latex_integridade.py
  (9 passed), check_latex_integridade.py ([LATEX] integro.) e update_profiles.py --help
  (exit 0).
nao_verificado:
- CI remoto pos-push em RaphaelVitoi/Site
pendencias: []
pendencias_resolvidas: []
revisoes_de_ancora:
- registros:
  - registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
  - registro-2026-12-07-cosmovisao-agregacao-tinsel
  - registro-2026-12-08-coerencia-pmev
  - registro-2026-12-08-criterio-skill-metacognicao
  - registro-2026-12-08-cwv-watchdog-curas
  - registro-2026-12-08-equipe-virtus-operacao-espelho
  - registro-2026-12-08-goldfish-biblioteca
  - registro-2026-12-08-handoff-canonico
  - registro-2026-12-08-impacto-avancado
  - registro-2026-12-08-impacto-pos-handoff
  - registro-2026-12-08-padrao-radar-abas
  - registro-2026-12-08-painel-ponte
  - registro-2026-12-08-refinamento-pmev
  - registro-2026-12-08-reforco-calibrado
  - registro-2026-12-08-review-findings-avaliador
  - registro-2026-12-08-ritual-2330-aeris
  - registro-2026-12-08-skill-fractal-delegation
  - registro-2026-12-08-snapshot-saude-e-paralelismo
  - registro-2026-12-12-reconciliacao-ancoras-agent-memory
  - registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  - registro-2026-12-15-equipe-reconciliacao
  - registro-2026-12-15-feeder-reconciliacao
  - registro-2026-12-15-formato-reconciliacao
  - registro-2026-12-15-links-reconciliacao
  - registro-2026-12-15-memtrend-reconciliacao
  - registro-2026-12-15-runbook-executado-reconciliacao
  - registro-2026-12-15-s01-reconciliacao
  - registro-2026-12-15-sintese-reconciliacao
  - registro-2026-12-19-destilacao-memoria-tinsel
  - registro-2026-12-20-auditoria-orca-sincronia-nucleo-e-higiene-skills
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: memoria tracked de sessao de tinsel-alpha (MEMORY.md e NOTEPAD.md) comitada
    por autorizacao explicita do Tier 0 sem quebrar ancoras historicas.
- registros:
  - handoff-2026-12-07-tinsel-nascimento-soul-blindagens
  - registro-2026-12-07-auditoria-quinzenal-integral
  - registro-2026-12-07-identidade-tinsel-alpha-free
  - registro-2026-12-15-harness-ancoras-tinsel
  - registro-2026-12-16-auditoria-integral-quinzenal
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  parecer: memoria tracked de sessao de tinsel-alpha (MEMORY.md e NOTEPAD.md) comitada
    por autorizacao explicita do Tier 0 sem quebrar ancoras historicas.
- registro: handoff-2026-12-09-biblioteca-formato
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  - uv.lock
  parecer: uv.lock reflete os bumps validados fastapi>=0.168.4 e pyarrow>=27.0.0,
    mantendo tenacity>=9.1.4 pelo teto upstream <9.2.0 de google-genai 3.12.0; memoria
    tracked de sessao de tinsel-alpha (MEMORY.md e NOTEPAD.md) comitada por autorizacao
    explicita do Tier 0 sem quebrar ancoras historicas.
- registros:
  - registro-2026-12-08-sonar-a11y-deps
  - registro-2026-12-09-python3153-sonar-automacoes
  - registro-2026-12-15-solvers-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - uv.lock
  parecer: uv.lock reflete os bumps validados fastapi>=0.168.4 e pyarrow>=27.0.0,
    mantendo tenacity>=9.1.4 pelo teto upstream <9.2.0 de google-genai 3.12.0; memoria
    tracked de sessao de tinsel-alpha (MEMORY.md e NOTEPAD.md) comitada por autorizacao
    explicita do Tier 0 sem quebrar ancoras historicas.
- registro: registro-2026-12-13-sonarlint-deps-e-reconciliacao-ancoras
  caminhos:
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  - uv.lock
  parecer: uv.lock reflete os bumps validados fastapi>=0.168.4 e pyarrow>=27.0.0,
    mantendo tenacity>=9.1.4 pelo teto upstream <9.2.0 de google-genai 3.12.0; memoria
    tracked de sessao de tinsel-alpha (MEMORY.md e NOTEPAD.md) comitada por autorizacao
    explicita do Tier 0 sem quebrar ancoras historicas.
- registros:
  - registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  - registro-2026-11-11-powershell-77-preview-e-perfil-fundido
  - registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
  - registro-2026-12-20-isolamento-venv-hooks-husky
  caminhos:
  - .husky/pre-commit
  parecer: '.husky/pre-commit apenas adicionou os guards fail-fast #2b (check_latex_integridade.py)
    e #2c (ruff check em .py staged), preservando isolamento de venv e portoes existentes.'
- registros:
  - registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  - registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - .husky/pre-commit
  - uv.lock
  parecer: '.husky/pre-commit apenas adicionou os guards fail-fast #2b (check_latex_integridade.py)
    e #2c (ruff check em .py staged), preservando isolamento de venv e portoes existentes;
    uv.lock reflete os bumps validados fastapi>=0.168.4 e pyarrow>=27.0.0, mantendo
    tenacity>=9.1.4 pelo teto upstream <9.2.0 de google-genai 3.12.0.'
- registros:
  - auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
  - handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  - handoff-2026-10-08-auditoria-e-remediacao-backend
  - handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  - handoff-2026-11-15-translategemma-timesfm-laya-roi
  - handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  - handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  - handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  - plan-dependency-boundary-reconciliation-2026-09-01
  - plano-laya-integracao-s1s2-pmev-2026-09-20
  - registro-2026-09-09-remediacao-dependabot-httpx2
  - registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  - registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  - registro-2026-10-04-remediacao-dependabot-pypdf
  - registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
  - registro-2026-10-08-auditoria-e-remediacao-backend
  - registro-2026-10-13-remediacao-dependabot-e-offload-strata
  - registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  - registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  - registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
  - registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
  - registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
  - registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  - registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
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
  - registro-2026-12-10-deps-hypothesis-tenacity
  - registro-2026-12-11-deps-bumps-guard-cp315
  - registro-2026-12-12-openai-3-68-0
  - registro-2026-12-12-reconciliacao-render-vegalite
  - registro-2026-12-15-bumps2-reconciliacao
  - registro-2026-12-15-deps-md032-reconciliacao
  - registro-2026-12-16-integracao-total-dois-repositorios
  - registro-2026-12-17-elevacao-insumo-consumo-e-reconciliacao
  - registro-2026-12-19-remediacao-orjson-e-deps
  - registro-2026-12-20-s3776-pylint-421-e-imports-solvers
  - validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - uv.lock
  parecer: uv.lock reflete os bumps validados fastapi>=0.168.4 e pyarrow>=27.0.0,
    mantendo tenacity>=9.1.4 pelo teto upstream <9.2.0 de google-genai 3.12.0.
---

# Guards LaTeX/Ruff no pre-commit, correções SonarLint e bumps `uv` (2026-12-21)

Registro de reconciliação de âncoras para o commit de endurecimento do `.husky/pre-commit`,
refatorações `python:S3776`/`python:S1075`, elevação de `fastapi>=0.168.4` e `pyarrow>=27.0.0`
(com `tenacity>=9.1.4` mantido devido ao teto upstream `tenacity<9.2.0` de `google-genai 3.12.0`)
e inclusão autorizada pelo Tier 0 da memória tracked de `tinsel-alpha`.

## Evidências

- `Git\bin\sh.exe -n .husky/pre-commit` → `exit 0`
- `ruff check .` → `All checks passed!`
- `pytest tests/test_check_latex_integridade.py -q` → `9 passed in 0.61s`
- `check_latex_integridade.py` → `[LATEX] integro.`
- `scripts/maintenance/update_profiles.py --help` → `exit 0`
- `revisoes_de_ancora`: 117 registros reconciliados em grupos por conjunto exato de caminhos.
