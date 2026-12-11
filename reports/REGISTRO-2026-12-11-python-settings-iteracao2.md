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
revisoes_de_ancora:
  - registro: "auditoria-cwv-lighthouse-2026-09-01"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "auditoria-2026-09-22-paridade-config-identidade"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "handoff-2026-09-22-paridade-config-identidade"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "handoff-2026-09-23-nucleo-mcp-curadoria-codex"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "handoff-2026-09-23-sincronia-editor-calibracao-e-gate"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "handoff-2026-11-10-boot-persistente-mesh-mcp-e-cockpit"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "handoff-2026-11-14-decision1-laya-s1-s2-e-ancoras"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-09-04-otimizacao-settings-seguranca-e-io"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-09-07-padronizacao-sistemica-markdownlint"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-09-09-configuracoes-ide-e-calibracao-diaria"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-09-11-teoria-sota-e-saneamento-multimodal"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-09-12-saneamento-linter-e-reconciliacao-de-ancoras"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-10-18-resolucao-sonarqube-e-saneamento-global"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-10-19-saneamento-linters-markdown-e-conformidade-tipagem"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-10-19-saneamento-warnings-skills-e-memoria-agentica"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-10-20-saneamento-quality-gate-ascii-e-reconciliacao-de-ancoras"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-10-31-refatoracao-cfr-tipagem-e-higiene"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-11-08-integracao-sota-suite-antigravity-sdk-cli-acp"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-11-10-bump-deps-e-extra-paths-pylance"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-11-12-review-sweeps-endurecimento-sota"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-11-14-stitch-skills-tsconfig-e-refatoracoes-sonar"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-11-15-clangd-vscode-compile-commands"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-11-15-start-vulkan-daemon-e-license-plaintext"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
  - registro: "registro-2026-11-17-saneamento-deps-lint-typecheck-build"
    caminhos:
      - ".vscode/settings.json"
    parecer: "Iteracao 2 do endurecimento do settings para a extensao ms-python no Antigravity IDE: chaves testing explicitas que o update() dereferencia (unittestArgs=[], promptToConfigure=false, debugPort=3000, autoTestDiscoverOnSavePattern) alem de pytestPath/pytestArgs, git.enabled=true explicito (instrucao do CodeRabbit; git model confirmado ativo no log pos-reload) e unittestEnabled=false (suite do projeto e pytest-only; provider ambiguo pytest+unittest gerava 'Test provider in adapter is not pytest'). Ativacao pos-reload comprovada no log 16:12:42 (packages checker + interpretador .venv resolvidos); runtime Python inalterado. Demais declaracoes ancoradas preservadas."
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
