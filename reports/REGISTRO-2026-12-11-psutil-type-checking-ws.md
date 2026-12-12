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
revisoes_de_ancora:
  - registro: "auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "handoff-2026-09-23-ci-ram-e-rustfmt-staged"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "handoff-2026-09-23-nucleo-mcp-curadoria-codex"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "handoff-2026-10-24-remediacao-dependabot-e-integridade-sota"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-09-10-importacao-visivel-hh-hrc"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-09-10-publicacao-inputs-mtt"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-09-19-refatoracao-sonar-python-e-icm"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "2026-09-22-auditoria-frontend-4-itens"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "registro-2026-09-25-fechamento-pendencia-ci-ram"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "registro-2026-10-04-http-metrics-correlation-e-worker-shutdown"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-10-13-remediacao-dependabot-e-offload-strata"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-10-18-resolucao-sonarqube-e-saneamento-global"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "registro-2026-10-20-harmonizacao-tier1-e-gemini-38"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-10-27-harmonizacao-dependencias-katex-e-ci"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-11-17-fase-2-saneamento-estrutural-frontend"
    caminhos:
      - "frontend/package.json"
    parecer: "Range do ws alinhado ^8.23.1 -> ^8.23.2 no frontend/package.json (mesmo valor ja resolvido no lockfile unico e no package.json raiz); nenhum churn de lock."
  - registro: "registro-2026-11-17-fase-5-evolucao-das-forcas-sota"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "registro-2026-11-17-suite-verde-loadfile-contra-flake-write-tree"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "registro-2026-11-21-blindagem-ascii-e-saneamento-linters"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "registro-2026-12-09-pos-handoff-sonar-calibracao"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "registro-2026-12-09-suite-verde-gitcommon"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
  - registro: "agent-calibration-daily-2026-12-02"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Import do psutil declarado sob TYPE_CHECKING (runtime inalterado: try/except com fallback None para a guarda de interpretador do main(), que precede qualquer uso): elimina a inferencia NoneType dos type-checkers (Pyright reportOptionalMemberAccess/reportInvalidTypeForm e Pyrefly missing-attribute, 16 erros nas linhas 439-496/745) sem mudar comportamento — psutil e dependencia direta declarada no pyproject."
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
