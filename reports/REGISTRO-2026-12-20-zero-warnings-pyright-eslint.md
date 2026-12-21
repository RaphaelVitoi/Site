---
id: registro-2026-12-20-zero-warnings-pyright-eslint
tipo: registro
escopo: Zeragem dos 2 ultimos warnings pre-existentes no Site (import z3 nao usado em pmev_hypothesis_solver_bridge.py e ignore de .test-types em frontend/eslint.config.mjs)
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T18:57:00-03:00'
atualizado_em: '2026-12-20T18:57:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- engine/pmev_hypothesis_solver_bridge.py
- frontend/eslint.config.mjs
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 1d2938e7690c219befbebd27a229529f5e56430a
  session_id: d302c219-f583-464a-aaa8-6cc4d5623042
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-20'
verificado:
- 'pyright --project pyproject.toml: 0 errors, 0 warnings, 0 informations em todo o repositorio'
- 'ruff check . e ruff format --check .: All checks passed (768 arquivos formatados)'
- 'npm run lint (eslint .) e npm run typecheck: exit 0 (0 erros, 0 warnings)'
- 'tests/test_pmev_hypothesis_solver_bridge.py: 1 passed in 3.14s'
nao_verificado:
- 'CI remoto pos-push em RaphaelVitoi/Site'
pendencias: []
pendencias_resolvidas: []
---

# Registro — Zero Warnings Pyright e ESLint (`Site`)

## Resumo

- `engine/pmev_hypothesis_solver_bridge.py`: removido `import z3` ocioso em `_arith_ref()` (`from __future__ import annotations` + `if TYPE_CHECKING: import z3` já cobrem a tipagem); `pyright --project pyproject.toml` agora fecha com **0 errors, 0 warnings, 0 informations**.
- `frontend/eslint.config.mjs`: `.test-types/**` adicionado a `ignores`, alinhando ao `frontend/.gitignore`; `npm run lint` (`eslint .`) e `npm run typecheck` fecham em exit 0.
