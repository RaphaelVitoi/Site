---
id: registro-2026-12-20-isolamento-venv-hooks-husky
tipo: registro
escopo: "Isola UV_PROJECT_ENVIRONMENT e VIRTUAL_ENV em .husky/pre-commit e .husky/pre-push para evitar erro de interpretador errado quando disparado de shell de outro workspace"
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T13:58:00-03:00'
atualizado_em: '2026-12-20T13:58:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- .husky/pre-commit
- .husky/pre-push
- tests/test_suite_verde.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 8addae381be0e237ef402ce389ce82c96b2db6eb
  session_id: f4cfd115-d1be-4dc8-b270-b8cfc548ffff
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-12-20
verificado:
- "Causa raiz medida: shell pai exportava UV_PROJECT_ENVIRONMENT e VIRTUAL_ENV apontando para a .venv da raiz multiprojeto, fazendo uv run nos hooks do Site ignorar Site/.venv"
- "unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV adicionado apos set -e em .husky/pre-commit e .husky/pre-push"
- "Teste de regressao test_hooks_pre_commit_e_pre_push_isolam_uv_project_environment adicionado em tests/test_suite_verde.py"
nao_verificado:
- "CI remoto pos-push em RaphaelVitoi/Site"
pendencias: []
pendencias_resolvidas: []
revisoes_de_ancora:
- registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  caminhos:
  - .husky/pre-push
  - tests/test_suite_verde.py
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
  caminhos:
  - tests/test_suite_verde.py
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: handoff-2026-09-23-nucleo-mcp-curadoria-codex
  caminhos:
  - tests/test_suite_verde.py
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
  caminhos:
  - .husky/pre-push
  - tests/test_suite_verde.py
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: registro-2026-09-13-portoes-enxutos-e-horizontais
  caminhos:
  - .husky/pre-push
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills
  caminhos:
  - tests/test_suite_verde.py
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo
  caminhos:
  - .husky/pre-push
  - tests/test_suite_verde.py
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: registro-2026-09-25-fechamento-pendencia-ci-ram
  caminhos:
  - tests/test_suite_verde.py
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - .husky/pre-commit
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - .husky/pre-commit
  - .husky/pre-push
  - tests/test_suite_verde.py
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - .husky/pre-commit
  - .husky/pre-push
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: registro-2026-11-11-powershell-77-preview-e-perfil-fundido
  caminhos:
  - .husky/pre-commit
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
  caminhos:
  - .husky/pre-commit
  - .husky/pre-push
  - tests/test_suite_verde.py
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  caminhos:
  - .husky/pre-push
  - tests/test_suite_verde.py
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
- registro: agent-calibration-daily-2026-12-02
  caminhos:
  - tests/test_suite_verde.py
  parecer: "Adicao de unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV antes de uv run em .husky/pre-commit e .husky/pre-push mais teste de regressao em tests/test_suite_verde.py; ordem fail-fast, cache e contratos dos hooks preservados."
---

# Registro — Isolamento de ambiente Python nos hooks `.husky` (2026-12-20)

## Problema medido

Ao executar `git commit` ou `git push` no `Site` a partir de um shell que herda `UV_PROJECT_ENVIRONMENT=C:\Users\rapha\.gemini\.venv` (e `VIRTUAL_ENV`), o `uv run --no-sync python scripts/ops/suite_verde.py` nos hooks `.husky/pre-commit` e `.husky/pre-push` ignorava a `.venv` local do `Site` e disparava:

```text
[SUITE] interpretador errado: atual=C:\Users\rapha\.gemini\.venv\Scripts\python.exe esperado=C:\Users\rapha\.gemini\Site\.venv\Scripts\python.exe
```

## Correção

- Adicionado `unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV` imediatamente após `set -e` em `.husky/pre-commit` e `.husky/pre-push`.
- Adicionado `test_hooks_pre_commit_e_pre_push_isolam_uv_project_environment` em `tests/test_suite_verde.py`.
