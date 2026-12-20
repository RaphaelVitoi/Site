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
revisoes_de_ancora:
- registros:
  - design-2026-12-06-roadmap-reestruturacao-e-paradigmas-pmev
  - registro-2026-12-12-laya-060-migracao-e-saneamento-lint
  - registro-2026-12-16-integracao-total-dois-repositorios
  caminhos:
  - engine/solver_portfolio.py
  parecer: 'Endurecimento fail-closed em _resolve_lp_bounds(): aceita pares (tuple, list) de tamanho 2, rejeita entradas invalidas ou contagem divergente de n_var com ValueError explicito, mantendo pyright 0/0/0.'
- registro: registro-2026-12-20-deps-diagnosticos-submodulos-e-trilogia
  caminhos:
  - engine/solver_portfolio.py
  - scripts/ops/suite_verde.py
  parecer: 'Complemento direto ao commit 1d2938e7: restaura fail-closed em _resolve_lp_bounds() e extrai _SUBMODULOS_FALLBACK para zerar SonarLint S1192 sem alterar comportamento.'
- registro: registro-2026-12-15-solvers-reconciliacao
  caminhos:
  - engine/solver_portfolio.py
  - tests/test_solver_backends_parity.py
  parecer: 'Novo teste test_resolve_lp_bounds_fail_closed_and_accepts_list_pairs cobre lista de listas, entrada malformada e contagem divergente de bounds (8/8 passed).'
- registros:
  - agent-calibration-daily-2026-12-02
  - auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  - handoff-2026-09-23-ci-ram-e-rustfmt-staged
  - handoff-2026-09-23-nucleo-mcp-curadoria-codex
  - handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade
  - registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
  - registro-2026-09-19-refatoracao-sonar-python-e-icm
  - registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo
  - registro-2026-09-25-fechamento-pendencia-ci-ram
  - registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
  - registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  - registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  - registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  - registro-2026-11-17-suite-verde-loadfile-contra-flake-write-tree
  - registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  - registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  - registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
  - registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint
  - registro-2026-12-09-pos-handoff-sonar-calibracao
  - registro-2026-12-09-suite-verde-gitcommon
  - registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Extracao pura da constante _SUBMODULOS_FALLBACK = ("skills", "core/vendor/eigen") elimina duplicacao S1192 em _caminhos_submodulos() mantendo comportamento identico (test_suite_verde.py verde).'
---

# Registro — Fail-Closed em `_resolve_lp_bounds` e S1192 em `suite_verde.py`

## Resumo

- `engine/solver_portfolio.py`: `_resolve_lp_bounds()` agora aceita pares `(tuple, list)` de comprimento 2 e falha explicitamente com `ValueError` em entradas inválidas ou contagem divergente de `n_var`.
- `tests/test_solver_backends_parity.py`: adicionado `test_resolve_lp_bounds_fail_closed_and_accepts_list_pairs` (sem `# type: ignore`).
- `scripts/ops/suite_verde.py`: extraída constante `_SUBMODULOS_FALLBACK` eliminando duplicação literal `S1192` de `"core/vendor/eigen"` em `_caminhos_submodulos()`.
