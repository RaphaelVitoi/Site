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
