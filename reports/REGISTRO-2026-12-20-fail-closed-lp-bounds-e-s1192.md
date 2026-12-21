---
id: registro-2026-12-20-fail-closed-lp-bounds-e-s1192
tipo: registro
escopo: Validacao fail-closed em _resolve_lp_bounds (engine/solver_portfolio.py) e constante _SUBMODULOS_FALLBACK (S1192 em scripts/ops/suite_verde.py)
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T19:12:00-03:00'
atualizado_em: '2026-12-20T19:12:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- engine/solver_portfolio.py
- scripts/ops/suite_verde.py
- tests/test_solver_backends_parity.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 116ae569b45bd05b3e2b9614e654c36fce7fabeb
  session_id: d302c219-f583-464a-aaa8-6cc4d5623042
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-20'
verificado:
- 'pyright --project pyproject.toml: 0 errors, 0 warnings, 0 informations'
- 'ruff check e ruff format --check nos 3 arquivos alterados: All checks passed'
- 'pytest tests/test_solver_backends_parity.py tests/test_suite_verde.py: 64 passed in 3.49s (0 erros, 0 warnings)'
nao_verificado:
- 'CI remoto pos-push em RaphaelVitoi/Site'
pendencias: []
pendencias_resolvidas: []
---

# Registro — Fail-Closed em `_resolve_lp_bounds` e S1192 em `suite_verde.py`

## Resumo

- `engine/solver_portfolio.py`: `_resolve_lp_bounds()` agora aceita pares `(tuple, list)` de comprimento 2 e falha explicitamente com `ValueError` em entradas inválidas ou contagem divergente de `n_var`.
- `tests/test_solver_backends_parity.py`: adicionado `test_resolve_lp_bounds_fail_closed_and_accepts_list_pairs` (sem `# type: ignore`).
- `scripts/ops/suite_verde.py`: extraída constante `_SUBMODULOS_FALLBACK` eliminando duplicação literal `S1192` de `"core/vendor/eigen"` em `_caminhos_submodulos()`.
