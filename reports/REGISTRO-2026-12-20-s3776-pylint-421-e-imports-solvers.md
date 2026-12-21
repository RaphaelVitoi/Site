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
---

# Registro — S3776 (`solver_portfolio` / `ciclo_obsolescencia`), `pylint 4.2.1` e Imports Opcionais

## Resumo

- `engine/solver_portfolio.py`: extraídos `_bound_value()` e `_parse_lp_bound_pair()` (`S3776` 20 → baixo) preservando validação fail-closed; `highspy`, `cvc5.pythonic` e `z3` convertidos para `importlib.import_module(...)` (alinhando com `clarabel` e `scipy.sparse`, removendo supressores e blindando contra falsos positivos em venvs mínimos).
- `scripts/ops/ciclo_obsolescencia.py`: extraídos `_build_parser()`, `_imprimir_rotacao_memorias()` e `_imprimir_resultado_ciclo()` (`S3776` 24 → baixo), mantendo exit codes `0` e `2` (`S3516`).
- `pyproject.toml` + `uv.lock`: bump `pylint>=4.2.1` (`astroid 4.4.2`) nas duas listas espelhadas (`[project.optional-dependencies]` e `[dependency-groups]`).
