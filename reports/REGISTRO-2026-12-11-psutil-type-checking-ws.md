---
id: registro-2026-12-11-psutil-type-checking-ws
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-11T16:33:42-03:00
commit: 8aee119f
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-11
verificado:
  - "pyright baseline reproduz os 16 erros do IDE (reportOptionalMemberAccess/reportInvalidTypeForm nas linhas 439-496/745); apos o idiom TYPE_CHECKING: 0 errors"
  - "runtime preservado: import do suite_verde carrega o psutil real, paralelismo([]) opera, guarda de interpretador OK; pytest test_suite_verde+test_suite_isolada 55 passed"
  - "tenacity NAO bumpado por restricao medida: google-genai 3.9.0 Requires-Dist tenacity<9.2.0,>=8.2.3; uv lock --dry-run --upgrade-package tenacity e google-genai resolvem sem mudancas (280 pacotes) — diagnostico uv-pypi esperado ate o upstream afrouxar (comentario no pyproject linha 83)"
  - "ws: npm ls resolve 8.23.2; range do frontend alinhado a ^8.23.2 sem churn de lockfile"
nao_verificado:
  - "re-diagnostico Pyrefly ao vivo no IDE (binario pyrefly ausente localmente; pyright zerado sobre o mesmo padrao de inferencia None)"
  - "run CI 48858939807 (watch em acompanhamento nesta sessao)"
---

# REGISTRO — psutil sob TYPE_CHECKING, ws alinhado, tenacity retido com prova

Três diagnósticos da IDE pós-reload, três naturezas distintas:

1. **Pyright/Pyrefly em `suite_verde.py` (16 erros)** — o fallback
   `psutil = None` do import opcional fazia os dois checkers inferirem
   `Module | None` e flagrarem cada uso (`virtual_memory`, `Process`,
   `NoSuchProcess`, `AccessDenied`, `wait_procs`, e `psutil.Process` em
   posição de tipo). O `None` é inalcançável: a guarda de interpretador em
   `main()` retorna antes de qualquer uso, e `psutil>=7.2.2` é dependência
   direta declarada. Correção: declarar o import sob `TYPE_CHECKING`
   (idiom padrão para módulo opcional) mantendo o try/except de runtime
   intacto. Pyright: 16 → 0 erros; comportamento idêntico.
2. **uv-pypi: tenacity desatualizado (9.2.1)** — falso positivo por
   restrição: `google-genai 3.9.0` exige `tenacity<9.2.0`. Dry-runs de
   upgrade dos dois pacotes resolvem sem mudanças; o piso
   `>=9.1.4` está documentado no próprio `pyproject.toml:83`. Nada a bumpar hoje.
3. **`ws` ^8.23.1 → 8.23.2** — o lockfile único já resolvia 8.23.2 (raiz em
   `^8.23.2`); só o range do frontend estava atrás. Alinhado sem churn.

Evidência (comandos literais desta rodada):

```text
pyright scripts/ops/suite_verde.py (antes)  -> 16 errors (reportOptionalMemberAccess x15 + reportInvalidTypeForm x1)
pyright scripts/ops/suite_verde.py (depois) -> 0 errors, 0 warnings
ruff check/format suite_verde.py            -> limpos
check_suite_verde_import.py                 -> psutil real; paralelismo([])=['-n','6']; guarda OK
pytest test_suite_verde + test_suite_isolada -> 55 passed
check_tenacity_genai.py                     -> tenacity 9.1.4; google-genai 3.9.0 Requires-Dist tenacity<9.2.0,>=8.2.3
uv lock --dry-run --upgrade-package tenacity/google-genai -> No lockfile changes (280 resolved)
npm ls ws                                   -> ws@8.23.2
```
