---
id: registro-2026-12-10-sonarling-deps-pos-routing
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-10T00:41:07-03:00
commit: c3704c84
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-10
verificado:
  - "diagnosticos SonarLint da rodada de routing corrigidos na raiz (16 achados em arquivos da rodada + gemma S4782 + suite_verde S1192)"
  - "bumps verificados por lock e instalacao: google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36, lighthouse 13.8.0, ws 8.23.2"
  - "jest 899/899, typecheck e eslint limpos, paridade 55+37+13 verde"
  - "pytest dos tocados: chrysalis 21, laya_bridge 24 com contrato 0.6, requirements_sync 4, cli_nexus no trio 69"
  - "suite_verde ensure verde registrada para a arvore desta rodada"
nao_verificado:
  - "diagnosticos residuais no IDE (SonarLint roda no host; medicao depende da proxima abertura)"
  - "uv sync --all-extras completo neste venv (onnxruntime sem wheel cp315; lockfile resolve e instalacao pontual dos bumps foi feita)"
  - "CI remoto do push"
---


# REGISTRO — Diagnósticos SonarLint pós-push e bumps de dependências

Pós-push de `c3704c84`, o IDE reportou 16 achados SonarLint (todos em
arquivos da rodada de routing, exceto `templo/gemma` S4782 e
`suite_verde.py` S1192, pré-existentes) e 6 pacotes desatualizados.
Correções por classe: supressão `noqa` enxuta (S7632), extração de
helpers (S3776 em lifecycle/dbScenarioMapper/quiz), `String.raw` e
optional chain no script de paridade, `z.number()` v4 sem params
depreciados, ternário aninhado extraído (S3358), `<output aria-live>`
no lugar de `role="status"` (S6819), labels irmãos com `htmlFor`
(S6772), `.at(-1)` (S7755), `<=` (S1940), `tuple()` no lugar de
`list()` durante mutação (S7504), constante `_NO_XDIST` (S1192) e
remoção do `| undefined` redundante sob `exactOptionalPropertyTypes`
(S4782). Deps: pisos bumpados em `pyproject.toml` **e** `requirements.txt`
(guarda `test_requirements_sync`), teto do tenacity liberado após o
google-genai 3.9, `uv lock` resolvido (280 pacotes) e instalação pontual
no venv (sync completo barrado pelo wheel cp315 do onnxruntime,
limitação conhecida do ambiente); npm com 0 vulnerabilidades.
Contrato do laya elevado a 0.6 com o teste de versão atualizado;
`test_cli_nexus` exibiu 1 flake de estado compartilhado na primeira
corrida do trio e passou isolado e na repetição (69/69).

Evidência (comandos literais desta rodada):

```text
node frontend/scripts/check-routes-parity.mjs  -> Paridade OK 55+37+13, EXIT 0
npm --workspace frontend run test               -> 144 suites, 899 testes, EXIT 0
npm run typecheck / npm run lint (frontend)     -> EXIT 0 / EXIT 0
pytest chrysalis+lifecycle+cli_nexus (trio)     -> 69 passed, EXIT 0
pytest laya_bridge                              -> 24 passed (contrato 0.6.0), EXIT 0
pytest requirements_sync                        -> 4 passed, EXIT 0
suite_verde.py ensure                           -> verde registrada p/ a arvore, EXIT 0
uv lock                                         -> Resolved 280, genai 3.9.0/laya 0.6.0/pylint 4.2.0/hypothesis .36
npm install                                     -> audited 1298, 0 vulnerabilities, EXIT 0
ruff check/format (arquivos Python tocados)     -> limpos, EXIT 0
```
