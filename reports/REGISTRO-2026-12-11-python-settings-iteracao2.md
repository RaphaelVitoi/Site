---
id: registro-2026-12-11-python-settings-iteracao2
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-11T16:28:22-03:00
commit: 41cbc9e7
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-11
verificado:
  - "reload pos-iteracao-2 (16:12:42): sem activation failed; packages checker rodou com o .venv (3.15.3, envType Venv) e 'Active interpreter [global]' resolveu Site/.venv; terminal ativou o ambiente via Activate.ps1"
  - "cadeia completa medida: workspace=Site (workspaceStorage), trust herdado do pai .gemini (sem restricted mode), vscode.git ativou e o CodeRabbit registrou gitStateChangeListener sem erros na sessao pos-reload"
  - "settings.json JSON valido (298 chaves) com o bloco python.testing explicito completo e git.enabled=true"
nao_verificado:
  - "mensagem 'Test provider in adapter is not pytest' apos unittestEnabled=false: requer novo reload do usuario (a chave foi aplicada apos a prova de ativacao)"
  - "CI remoto dos pushes"
---

# REGISTRO — Settings anti-corrida da extensão Python (iteração 2)

A iteração 1 (`python.testing.pytestPath`, commit `41cbc9e7`) moveu o crash
de `untildify(undefined)` para `testing.pytestArgs.map` de `undefined`:
o construtor de `PythonSettings` só aplica os defaults quando
`this.testing` é falsy, e um objeto parcial truthy (corrida de
inicialização do fork Antigravity pós-boot, config de defaults ainda não
registrada) perde todas as chaves não declaradas. A iteração 2 declara
explicitamente todas as chaves que o update() dereferencia
(`unittestArgs`, `promptToConfigure`, `debugPort`,
`autoTestDiscoverOnSavePattern`), `git.enabled: true` (o CodeRabbit pedia
Git habilitado nas configurações do workspace; o `vscode.git` ativava mas
o modelo não aparecia) e `unittestEnabled: false` (a suíte é pytest-only;
os dois providers habilitados geravam "Test provider in adapter is not
pytest"). Prova: no reload seguinte, ativação completa com o `.venv`
resolvido e terminal ativando o ambiente sozinho; CodeRabbit com o modelo
Git ativo e zero erros.

Evidência (comandos literais desta rodada):

```text
Python.log 20261211T160908 (pre-iteracao2) -> activation failed untildify (12:36:03) -> map (16:09:21)
Python.log pos-reload iteracao2 (16:12:42) -> packages checker .venv 3.15.3 + Active interpreter [global]; sem activation failed
CodeRabbit.log output_logging_20261211T161235 -> 1 linha INFO gitStateChangeListener; zero ERROR
workspaceStorage/fcdb20a6/workspace.json   -> folder=file:///c%3A/Users/rapha/.gemini/Site
content.trust.model.key (state.vscdb)      -> .gemini trusted=true (Site herda); sem restricted mode
settings.json pos-iteracao2                -> JSON OK 298 chaves
```
