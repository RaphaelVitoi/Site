---
id: registro-2026-12-20-deps-diagnosticos-submodulos-e-trilogia
tipo: registro
escopo: Bump rimraf/vega-embed, saneamento Pyrefly/Pyright/SonarLint/markdownlint, leitura dinamica de .gitmodules em suite_verde.py e HEAD composto em hook_trilogy_post_compact.py
ecossistema: ambos
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T18:43:00-03:00'
atualizado_em: '2026-12-20T18:43:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- package.json
- package-lock.json
- engine/solver_portfolio.py
- patch/patch_otimizacao_homeostase_ecossistema_2026_12_19.md
- scripts/ops/fleuma_pulse.py
- scripts/ops/record_gate.py
- scripts/ops/ciclo_obsolescencia.py
- scripts/ops/suite_verde.py
- tests/test_ciclo_obsolescencia.py
- tests/test_suite_verde.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: eed8ceb1bd3403c2c1309fffdb0ea485294456da
  session_id: d302c219-f583-464a-aaa8-6cc4d5623042
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-20'
verificado:
- 'npm install: rimraf 6.1.6 e vega-embed 8.0.0 instalados (0 vulnerabilidades reportadas)'
- 'npm run typecheck e eslint src --max-warnings=0: exit 0'
- 'markdownlint patch/patch_otimizacao_homeostase_ecossistema_2026_12_19.md: exit 0'
- 'ruff check e ruff format --check nos 7 arquivos Python alterados no Site: All checks passed'
- 'pyright nos 5 modulos alterados (solver_portfolio, ciclo_obsolescencia, record_gate, suite_verde, fleuma_pulse): 0 errors, 0 warnings'
- 'pytest direcionado no Site: 154 passed (0 erros, 0 warnings) + revalidacao pos-ajuste de tipo: 70 passed'
- 'Root ../scripts/ops/hook_trilogy_post_compact.py: HEAD composto raiz@<sha>+site@<sha> e --repo-cwd (22 passed, ruff ok)'
nao_verificado:
- 'frontend/.test-types/src/components/analytics/ErrorBoundary.d.ts (pre-existente e gitignored) ainda falha se eslint . for rodado sem ignorar .test-types'
- 'Warning pre-existente em engine/pmev_hypothesis_solver_bridge.py:1046 (z3 unused import)'
- 'Sondas futuras de latencia de cauda do canario MCP (playwright/chrome-devtools/exa) e fiacao automatica de --fase no hook PostCompact fora do versionado'
pendencias: []
pendencias_resolvidas: []
---

# Registro — Deps, Diagnósticos Estáticos, Submódulos e Trilogia Composta

## Resumo

1. **Dependências npm (`Site`):** `rimraf` `6.1.5` -> `6.1.6` e `vega-embed` `^7.5.0` -> `^8.0.0` (`npm install`, 0 vulnerabilidades).
2. **Saneamento estático zero-supressores (`Site`):**
   - `engine/solver_portfolio.py`: `importlib.import_module` para `clarabel` e `scipy.sparse`, narrowing limpo em `_resolve_lp_bounds`, `val_a`/`val_c: Any` no caminho `z3`, remoção de `bool()`/`int()` redundantes.
   - `patch/patch_otimizacao_homeostase_ecossistema_2026_12_19.md`: correções `MD031` e `MD032`.
   - `scripts/ops/fleuma_pulse.py`: `Iterator[None]` -> `Generator[None]` em `_stdio_utf8()`.
   - `scripts/ops/record_gate.py`: `Mapping[str, str | None] | None` covariante e helpers puros para reduzir complexidade cognitiva (`S3776`).
   - `scripts/ops/ciclo_obsolescencia.py`: helpers puros (`S3776`) e tratamento de `--hoje` inválido (`S3516`).
   - `scripts/ops/suite_verde.py` + `tests/test_suite_verde.py`: `_caminhos_submodulos()` lendo `.gitmodules` (cobrindo `core/vendor/eigen` além de `skills/*`), `S6659`, `_passo_flag_paralelismo` (`S3776`) e teste de regressão.
   - `tests/test_ciclo_obsolescencia.py`: `assert co.RETENCAO_OBSOLETO_DIAS == 7` (remove conflito entre `SIM300` e `S3415` e import não usado de `pytest`).
3. **Checkpoint composto (`raiz`):** `../scripts/ops/hook_trilogy_post_compact.py` agora registra `raiz@<sha>+site@<sha>` por padrão e aceita `--repo-cwd` para isolar um repositório único (com testes em `../tests/test_hook_trilogy_post_compact.py`).
