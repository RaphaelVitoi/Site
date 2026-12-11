---
id: registro-2026-12-11-openai-367-ws-lockfile
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-11T17:55:21-03:00
commit: 56539300
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-11
verificado:
  - "ws harmonizado nos manifests: varredura de 16 package.json no disco (fora node_modules) acha so raiz e frontend, ambos ^8.23.2; lock resolve ws 8.23.2; unico ^8.23.1 restante e o range transitivo do puppeteer-core@26.1.0 registrado no package-lock.json — diagnostico lê o lock, nao os manifests"
  - "openai 3.66.0 -> 3.67.0: pyproject (extras llm-sdks+all), uv.lock regenerado, venv via uv pip; test_requirements_sync 4 passed; zero imports de openai no codigo"
  - "tenacity re-verificado: google-genai 3.9.0 Requires-Dist tenacity<9.2.0; dry-runs sem mudancas — piso mantido de proposito"
  - "pos-reboot (boot 16:55:52): sessao IDE 17:12 com Python.log contendo apenas 'Active interpreter [global] .venv' — sem activation failed e sem 'Test provider in adapter is not pytest'"
  - "instancias pos-reboot medidas: Nexus :17042 health 200 (19 agentes), Chrysalis :8788 health 200 v1.0.6, dev :3000 LISTEN, CDP :9223 LISTEN; :9226 livre (perfil Measure efemero nao relancado)"
nao_verificado:
  - "diagnostico ws na IDE ate a extensao de outdated re-escanear (fonte externa ao repo; manifests e lock medidos harmonizados)"
  - "calibracao 8.3: nenhum score fornecido nesta sessao — portao segue aguardando arbitragem do Tier 0, sem evento criado"
  - "CI pos-push deste commit"
revisoes_de_ancora:
  - registro: "auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "auditoria-2026-10-08-integralidade-backend"
    caminhos:
      - "pyproject.toml"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-09-10-lint-lighthouse-e-aceite-cve"
    caminhos:
      - "pyproject.toml"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-10-24-remediacao-dependabot-e-integridade-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-11-15-translategemma-timesfm-laya-roi"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "handoff-2026-12-09-biblioteca-formato"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "plano-laya-integracao-s1s2-pmev-2026-09-20"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-09-09-remediacao-dependabot-httpx2"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-04-remediacao-dependabot-pypdf"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3"
    caminhos:
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-13-remediacao-dependabot-e-offload-strata"
    caminhos:
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-18-remediacao-dependabot-e-renovacao-axe"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota"
    caminhos:
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-08-elevacao-dependencias-regex-e-laya"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-09-elevacao-dependencias-e-fork-eigen"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-10-bump-deps-e-extra-paths-pylance"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-10-google-genai-3-1-0"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-11-elevacao-typer-types-knip-harmonizacao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-11-nota-pareamento-dev-dependency-groups"
    caminhos:
      - "pyproject.toml"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit"
    caminhos:
      - "pyproject.toml"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-14-laya-pylint-e-refactors-sonar"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-17-elevacao-deps-google-genai-openai"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-17-fase-3-backend-estrutural-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-17-fase-5-evolucao-das-forcas-sota"
    caminhos:
      - "pyproject.toml"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real"
    caminhos:
      - "pyproject.toml"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-17-saneamento-deps-lint-typecheck-build"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-11-18-saneamento-sonarlint-pyright-e-deps"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-07-sonarlint-12achados-deps"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-08-google-genai-3-8-0"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-08-sonar-a11y-deps"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-09-python3153-sonar-automacoes"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-10-deps-hypothesis-tenacity"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "registro-2026-12-11-deps-bumps-guard-cp315"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "validacao-2026-11-27-omnikernel-v1-1-ab-benchmark"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "spec-2026-12-06-code-mode-gateway"
    caminhos:
      - "pyproject.toml"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
  - registro: "plan-dependency-boundary-reconciliation-2026-09-01"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "openai>=3.66.0 -> >=3.67.0 nos extras llm-sdks e all do pyproject (latest PyPI no diagnostico pos-reboot), uv.lock regenerado (openai 3.67.0, 280 pacotes) e venv atualizado via uv pip; zero imports de openai no codigo (runtime usa REST direto) e requirements.txt corretamente sem o extra (test_requirements_sync verde). Linha do tenacity e demais pinos inalterados — teto <9.2.0 do google-genai 3.9.0 re-verificado nesta rodada; declaracoes ancoradas preservadas no restante."
---

# REGISTRO — openai 3.67.0, ws no lockfile, pós-reboot harmonizado

Duas pontas soltas pós-reboot:

1. **`ws ^8.23.1 >> att 8.23.2` persistente na IDE** — os dois manifests
   versionados já estavam em `^8.23.2` (commit `56539300`, conferido em
   disco por varredura completa: 16 `package.json`, só raiz+frontend
   declaram `ws`). O range `^8.23.1` restante vive **dentro do
   `package-lock.json`**, como range declarado pelo `puppeteer-core@26.1.0`
   (transitiva) — o resolvido é 8.23.2. A extensão de outdated lê o lock;
   não há nada editável da nossa parte sem override indevido de transitiva.
2. **`openai>=3.66.0 >> att 3.67.0`** — bump aplicado nos dois extras que
   declaram o pacote (`llm-sdks`, `all`), lock regenerado, venv atualizado.
   Zero imports no código (runtime usa REST direto); o extra é SDK opcional.

Pós-reboot, a cadeia da IDE fecha limpa: `Python.log` da sessão 17:12 tem
só a resolução do `.venv` (sem activation failed, sem test-provider), e as
instâncias voltaram sozinhas (Nexus/Chrysalis/dev saudáveis).

Evidência (comandos literais desta rodada):

```text
find_ws_manifests.py                 -> 16 package.json; 2 com ws, ambos ^8.23.2
find_ws_lock_context.py              -> puppeteer-core [dependencies] ws=^8.23.1; resolvido 8.23.2
uv lock                              -> Updated openai v3.66.0 -> v3.67.0 (280 pacotes)
uv pip install openai>=3.67.0 (venv) -> - openai==3.66.0 + openai==3.67.0
pytest test_requirements_sync        -> 4 passed
Python.log 20261211T171241           -> somente 'Active interpreter [global] .venv' (17:13:37)
health :17042 / :8788 / :3000        -> 200 / 200 / LISTEN (pos-reboot)
```
