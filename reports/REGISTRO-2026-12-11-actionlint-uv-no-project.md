---
id: registro-2026-12-11-actionlint-uv-no-project
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-11T16:15:49-03:00
commit: a1a062e3
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-11
verificado:
  - "run 48855066225: frontend integral verde (WCAG incluso); job Security Headers rodou e falhou no actionlint com exit 2 antes de lintar"
  - "causa no log do job: 'No interpreter found for Python 3.15.3' — uv run sem flags resolve o pin .python-version do projeto na raiz do runner"
  - "actionlint local com os flags corrigidos (--no-project --python 3.12): exit 0, sem achados nos 3 workflows"
  - "segundo uv run cerimonial do mesmo job corrigido preventivamente com os mesmos flags"
nao_verificado:
  - "shellcheck dentro do actionlint no runner ubuntu (local Windows nao tem shellcheck): prova definitiva e a run pos-push"
  - "demais passos do job Security apos o actionlint (submodules/uv setup ja verdes na run anterior)"
---

# REGISTRO — uv run --no-project no job Security (actionlint destravado)

Com o frontend verde, o job `Security Headers & Architecture Quality Gate`
executou pela primeira vez em muito tempo — e falhou no primeiro passo
útil sem medir nada: `uv run --with actionlint-py actionlint ...` resolve
o projeto a partir da raiz (`.python-version` = 3.15.3, CPython lançado em
2026-12-08) e o uv do runner não tem esse interpretador
(`No interpreter found for Python 3.15.3`, exit 2). O lint não precisa do
ambiente do projeto: os dois `uv run` do job (actionlint e o eco
cerimonial) passam a usar `--no-project --python 3.12`, combinando com o
`setup-python` 3.12 do próprio job. Os jobs de pytest seguem intactos
(com `--python` da matriz e ambiente do projeto, como deve ser).

Evidência (comandos literais desta rodada):

```text
gh run 48855066225 (watch)                 -> Frontend todos ✓; Security ✗ exit 2 no Actionlint
log do job 150233406159                    -> 'No interpreter found for Python 3.15.3' apos listar os 3 workflows
uv run --no-project --python 3.12 --with actionlint-py actionlint <3 workflows>
                                           -> Installed 1 package; EXIT 0 (sem achados)
```
