---
id: registro-2026-12-12-fastapi-hypothesis-atualizacao
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-12T00:04:07-03:00
commit: 21da6d7d
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
verificado:
  - "diagnosticos uv-pypi reproduzidos por medicao: fastapi>=0.167.0 (pyproject:18 + requirements.txt:11) e hypothesis>=6.173.1 (pyproject:154/265) contra latest 0.168.0/6.173.2"
  - "uv lock: Updated fastapi v0.167.0 -> v0.168.0 e hypothesis v6.173.1 -> v6.173.2; diff auditado com apenas as duas trocas de versao (zero transitivas novas)"
  - "venv via uv pip nas duas versoes; api.v1.server importa no fastapi 0.168.0; pytest test_requirements_sync + test_sota_deps_roi_2026_11 + test_cli_nexus: 68 passed"
nao_verificado:
  - "diagnosticos uv-pypi na IDE ate o re-scan pos-pull; instancia Nexus em execucao adota o fastapi novo no proximo reinicio natural"
revisoes_de_ancora:
  - registro: "spec-2026-12-06-code-mode-gateway"
    caminhos:
      - "pyproject.toml"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "plan-dependency-boundary-reconciliation-2026-09-01"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "auditoria-2026-09-08-o-que-esta-em-aberto-na-malha"
    caminhos:
      - "requirements.txt"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "auditoria-2026-10-08-integralidade-backend"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-09-10-lint-lighthouse-e-aceite-cve"
    caminhos:
      - "pyproject.toml"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-10-24-remediacao-dependabot-e-integridade-sota"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-11-15-translategemma-timesfm-laya-roi"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-12-09-biblioteca-formato"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "plano-frentes-abertas-2026-09-08"
    caminhos:
      - "requirements.txt"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "plano-laya-integracao-s1s2-pmev-2026-09-20"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-09-09-remediacao-dependabot-httpx2"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes"
    caminhos:
      - "requirements.txt"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-04-remediacao-dependabot-pypdf"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3"
    caminhos:
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-13-remediacao-dependabot-e-offload-strata"
    caminhos:
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-18-remediacao-dependabot-e-renovacao-axe"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota"
    caminhos:
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-08-elevacao-dependencias-regex-e-laya"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-09-elevacao-dependencias-e-fork-eigen"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-10-bump-deps-e-extra-paths-pylance"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-10-google-genai-3-1-0"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-11-elevacao-typer-types-knip-harmonizacao"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-11-nota-pareamento-dev-dependency-groups"
    caminhos:
      - "pyproject.toml"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit"
    caminhos:
      - "pyproject.toml"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-14-laya-pylint-e-refactors-sonar"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-17-elevacao-deps-google-genai-openai"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-17-fase-3-backend-estrutural-sota"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-17-fase-5-evolucao-das-forcas-sota"
    caminhos:
      - "pyproject.toml"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-17-saneamento-deps-lint-typecheck-build"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-18-saneamento-sonarlint-pyright-e-deps"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-07-sonarlint-12achados-deps"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-08-google-genai-3-8-0"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-08-sonar-a11y-deps"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-09-lobster-hop-s33"
    caminhos:
      - "requirements.txt"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-09-python3153-sonar-automacoes"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-10-deps-hypothesis-tenacity"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-11-deps-bumps-guard-cp315"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
  - registro: "validacao-2026-11-27-omnikernel-v1-1-ab-benchmark"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "fastapi>=0.167.0 -> >=0.168.0 (pyproject + requirements.txt espelhados) e hypothesis>=6.173.1 -> >=6.173.2 (duas declaracoes), latest PyPI nos diagnosticos uv-pypi; uv.lock regenerado com diff auditado de apenas as duas versoes (wheels), venv atualizado via uv pip e superficie FastAPI validada (api.v1.server importa; test_cli_nexus + consumidor hypothesis + requirements_sync verdes). Declaracoes ancoradas preservadas no restante."
---

# REGISTRO — fastapi 0.168.0 e hypothesis 6.173.2

Dois bumps de piso guiados pelos diagnósticos uv-pypi, com lock cirúrgico:
o diff do `uv.lock` contém exclusivamente as trocas de versão do fastapi
(0.167.0 → 0.168.0, sem novas transitivas) e do hypothesis
(6.173.1 → 6.173.2, troca de wheels), 280 pacotes resolvidos. O fastapi é
espelhado em `requirements.txt` (guarda `test_requirements_sync` verde);
o hypothesis é dev-only e corretamente ausente do mirror. Superfície
FastAPI validada por import do app (`api.v1.server`) e pela suíte do
Nexus (`test_cli_nexus`), junto do único consumidor direto de hypothesis.

Evidência (comandos literais desta rodada):

```text
uv lock                              -> Updated fastapi v0.167.0 -> v0.168.0; Updated hypothesis v6.173.1 -> v6.173.2
git diff uv.lock (versoes alteradas) -> somente 0.167.0/6.173.1 -> 0.168.0/6.173.2
uv pip install (venv)                -> - fastapi==0.167.0 + fastapi==0.168.0; - hypothesis==6.173.1 + 6.173.2
pytest requirements_sync + roi + cli_nexus -> 68 passed
```
