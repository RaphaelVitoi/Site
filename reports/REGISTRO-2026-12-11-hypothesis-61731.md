---
id: registro-2026-12-11-hypothesis-61731
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-11T18:10:11-03:00
commit: b14d7243
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-11
verificado:
  - "diagnostico uv-pypi reproduzido por medicao: pisos em >=6.173.0 (linhas 154/265), lock e venv em 6.173.0, latest PyPI 6.173.1"
  - "uv lock: Updated hypothesis v6.173.0 -> v6.173.1; diff de 148 linhas com zero linhas fora do bloco hypothesis (wheels)"
  - "venv via uv pip: hypothesis 6.173.1 instalada, imports given/settings/strategies OK"
  - "pytest test_sota_deps_roi_2026_11 (consumidor direto unico) + test_requirements_sync: 20 passed"
nao_verificado:
  - "suite completa pos-bump (prova: hook pre-commit deste commit + CI pos-push)"
revisoes_de_ancora:
  - registro: "spec-2026-12-06-code-mode-gateway"
    caminhos:
      - "pyproject.toml"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "plan-dependency-boundary-reconciliation-2026-09-01"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "auditoria-2026-10-08-integralidade-backend"
    caminhos:
      - "pyproject.toml"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "handoff-2026-09-10-lint-lighthouse-e-aceite-cve"
    caminhos:
      - "pyproject.toml"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "handoff-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "handoff-2026-10-24-remediacao-dependabot-e-integridade-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "handoff-2026-11-15-translategemma-timesfm-laya-roi"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "handoff-2026-12-09-biblioteca-formato"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "plano-laya-integracao-s1s2-pmev-2026-09-20"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-09-09-remediacao-dependabot-httpx2"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-04-remediacao-dependabot-pypdf"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3"
    caminhos:
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-13-remediacao-dependabot-e-offload-strata"
    caminhos:
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-18-remediacao-dependabot-e-renovacao-axe"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota"
    caminhos:
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-08-elevacao-dependencias-regex-e-laya"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-09-elevacao-dependencias-e-fork-eigen"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-10-bump-deps-e-extra-paths-pylance"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-10-google-genai-3-1-0"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-11-elevacao-typer-types-knip-harmonizacao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-11-nota-pareamento-dev-dependency-groups"
    caminhos:
      - "pyproject.toml"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit"
    caminhos:
      - "pyproject.toml"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-14-laya-pylint-e-refactors-sonar"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-17-elevacao-deps-google-genai-openai"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-17-fase-3-backend-estrutural-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-17-fase-5-evolucao-das-forcas-sota"
    caminhos:
      - "pyproject.toml"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real"
    caminhos:
      - "pyproject.toml"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-17-saneamento-deps-lint-typecheck-build"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-11-18-saneamento-sonarlint-pyright-e-deps"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-12-07-sonarlint-12achados-deps"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-12-08-google-genai-3-8-0"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-12-08-sonar-a11y-deps"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-12-09-python3153-sonar-automacoes"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-12-10-deps-hypothesis-tenacity"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "registro-2026-12-11-deps-bumps-guard-cp315"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
  - registro: "validacao-2026-11-27-omnikernel-v1-1-ab-benchmark"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "hypothesis>=6.173.0 -> >=6.173.1 nas duas declaracoes do pyproject (diagnostico uv-pypi pos-reboot: latest 6.173.1), uv.lock regenerado (troca pura de wheels do hypothesis, 280 pacotes) e venv atualizado via uv pip; consumidor direto unico (test_sota_deps_roi_2026_11) e test_requirements_sync verdes (20 passed). Demais pinos e declaracoes ancoradas inalterados (tenacity segue retido pelo teto do google-genai)."
---

# REGISTRO — hypothesis 6.173.1

Diagnóstico uv-pypi pós-reboot: hypothesis desatualizado (latest 6.173.1)
contra pisos `>=6.173.0` nas linhas 154 e 265 do `pyproject.toml`, com lock
e venv em 6.173.0. Bump de patch aplicado aos dois pisos, lock regenerado
(280 pacotes; o diff de 148 linhas é a troca completa de wheels/Sources do
hypothesis, sem tocar nenhum outro pacote) e venv atualizado. O único
consumidor direto no código de teste é `test_sota_deps_roi_2026_11.py`
(usa `given`/`settings`/`strategies`), verde com o bump junto do
`test_requirements_sync` (hypothesis é dev-only, fora do mirror).

Evidência (comandos literais desta rodada):

```text
pyproject linhas 154/265 (antes)     -> hypothesis>=6.173.0 (x2); venv+lock 6.173.0
uv lock                              -> Updated hypothesis v6.173.0 -> v6.173.1
diff uv.lock auditado                -> zero linhas fora de hypothesis/6.173.x
uv pip install hypothesis>=6.173.1   -> - 6.173.0 + 6.173.1
pytest test_sota_deps_roi_2026_11 + test_requirements_sync -> 20 passed
```
