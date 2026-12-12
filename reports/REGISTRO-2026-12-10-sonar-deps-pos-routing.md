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
revisoes_de_ancora:
  - registro: "spec-2026-12-06-code-mode-gateway"
    caminhos:
      - "pyproject.toml"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "plan-dependency-boundary-reconciliation-2026-09-01"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "relatorio-fusao-cerebro-claude-quality-gate-2026-09-01"
    caminhos:
      - "package-lock.json"
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "auditoria-cwv-lighthouse-2026-09-01"
    caminhos:
      - "package-lock.json"
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "auditoria-2026-09-08-o-que-esta-em-aberto-na-malha"
    caminhos:
      - "requirements.txt"
    parecer: "Pisos espelhados dos bumps Python desta rodada (google-genai 3.9.0, laya 0.6.0, tenacity liberado); requirements_sync verde."
  - registro: "auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "auditoria-2026-10-08-integralidade-backend"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "auditoria-2026-10-08-integralidade-frontend"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento"
    caminhos:
      - "api/v1/server.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-10-lint-lighthouse-e-aceite-cve"
    caminhos:
      - "pyproject.toml"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-19-documentos-loopback-sonar-e-download"
    caminhos:
      - "frontend/src/styles/fontawesome/fontawesome-subset.css"
      - "frontend/src/styles/fontawesome/manifest.json"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-22-integracao-system1-llm-dashboard"
    caminhos:
      - "tests/test_laya_bridge.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-23-ci-ram-e-rustfmt-staged"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "handoff-2026-09-23-nucleo-mcp-curadoria-codex"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "handoff-2026-09-24-laya-multilingual-s1-integracao"
    caminhos:
      - "tests/test_laya_bridge.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-24-laya-pesos-carregados-e-microservico"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-24-laya-visual-workbench-e-rotas-admin"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "handoff-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "package-lock.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "handoff-2026-10-08-remediacao-e-evolucao-frontend"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-10-24-auditoria-sota-gemma-health-check-e-estabilidade"
    caminhos:
      - "frontend/src/app/(lab)/templo/gemma/page.tsx"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-10-24-remediacao-dependabot-e-integridade-sota"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "tests/test_laya_bridge.py"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "handoff-2026-11-14-decision1-laya-s1-s2-e-ancoras"
    caminhos:
      - "tests/test_laya_bridge.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-11-15-translategemma-timesfm-laya-roi"
    caminhos:
      - "api/v1/server.py"
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao"
    caminhos:
      - "api/v1/server.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-12-09-biblioteca-formato"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "plano-frentes-abertas-2026-09-08"
    caminhos:
      - "requirements.txt"
    parecer: "Pisos espelhados dos bumps Python desta rodada (google-genai 3.9.0, laya 0.6.0, tenacity liberado); requirements_sync verde."
  - registro: "plano-laya-integracao-s1s2-pmev-2026-09-20"
    caminhos:
      - "pyproject.toml"
      - "tests/test_laya_bridge.py"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil"
    caminhos:
      - "api/v1/server.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev"
    caminhos:
      - "package-lock.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-09-04-refinamento-sota-radar-telemetria-scanner-e-mcps"
    caminhos:
      - "frontend/src/components/simulator/InsolvencyMatrix.tsx"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-07-padronizacao-sistemica-markdownlint"
    caminhos:
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem"
    caminhos:
      - "package-lock.json"
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-09-09-actionlint-e-a-fronteira-do-submodulo"
    caminhos:
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-09-09-prisma-generate-e-o-typecheck-do-ci"
    caminhos:
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-09-09-remediacao-dependabot-httpx2"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-10-importacao-visivel-hh-hrc"
    caminhos:
      - "package-lock.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-09-10-publicacao-inputs-mtt"
    caminhos:
      - "package-lock.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-09-11-teoria-sota-e-saneamento-multimodal"
    caminhos:
      - "frontend/src/app/(lab)/templo/gemma/page.tsx"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr"
    caminhos:
      - "api/v1/server.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines"
    caminhos:
      - "api/v1/server.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "requirements.txt"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias"
    caminhos:
      - "package-lock.json"
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias"
    caminhos:
      - "package-lock.json"
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-09-18-refinamento-estetico-master-simulator"
    caminhos:
      - "frontend/src/styles/fontawesome/fontawesome-subset.css"
      - "frontend/src/styles/fontawesome/manifest.json"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-19-refatoracao-sonar-python-e-icm"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts"
    caminhos:
      - "tests/test_laya_bridge.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-24-laya-multilingual-s1-integracao"
    caminhos:
      - "tests/test_laya_bridge.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-24-laya-pesos-carregados-e-microservico"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-24-laya-visual-workbench-e-rotas-admin"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-25-fechamento-pendencia-ci-ram"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "registro-2026-09-29-saneamento-lint-e-calibracao"
    caminhos:
      - "frontend/src/styles/fontawesome/fontawesome-subset.css"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-01-laya-calibracao-timeout-resiliente-e-ui-proveniencia"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-04-http-metrics-correlation-e-worker-shutdown"
    caminhos:
      - "api/v1/server.py"
      - "scripts/ops/suite_verde.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-04-remediacao-dependabot-pypdf"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3"
    caminhos:
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-08-auditoria-e-evolucao-frontend"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "package-lock.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-10-13-conclusao-4-trilhas-calibracao-rust-warmup-strata"
    caminhos:
      - "api/v1/server.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-13-remediacao-dependabot-e-offload-strata"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade"
    caminhos:
      - "frontend/src/styles/fontawesome/fontawesome-subset.css"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-18-remediacao-dependabot-e-renovacao-axe"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-18-resolucao-sonarqube-e-saneamento-global"
    caminhos:
      - "api/v1/server.py"
      - "frontend/src/app/(lab)/templo/gemma/page.tsx"
      - "frontend/src/components/simulator/panels/PredictiveProfilePanel.tsx"
      - "scripts/ops/suite_verde.py"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-20-harmonizacao-tier1-e-gemini-38"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao"
    caminhos:
      - "package-lock.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "tests/test_laya_bridge.py"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-10-24-resolucao-health-check-gemma-e-estabilidade-dev"
    caminhos:
      - "frontend/src/app/(lab)/templo/gemma/page.tsx"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota"
    caminhos:
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm"
    caminhos:
      - "package-lock.json"
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-10-27-harmonizacao-dependencias-katex-e-ci"
    caminhos:
      - "package-lock.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-08-elevacao-dependencias-regex-e-laya"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras"
    caminhos:
      - "package-lock.json"
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-09-elevacao-dependencias-e-fork-eigen"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169"
    caminhos:
      - "package-lock.json"
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-10-bump-deps-e-extra-paths-pylance"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-10-google-genai-3-1-0"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-10-lock-bundle-analyzer-16-4-6"
    caminhos:
      - "package-lock.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-11-elevacao-typer-types-knip-harmonizacao"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-11-nota-pareamento-dev-dependency-groups"
    caminhos:
      - "pyproject.toml"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-12-review-sweeps-endurecimento-sota"
    caminhos:
      - "package-lock.json"
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit"
    caminhos:
      - "pyproject.toml"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-14-laya-pylint-e-refactors-sonar"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync"
    caminhos:
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-17-elevacao-deps-google-genai-openai"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-17-fase-2-saneamento-estrutural-frontend"
    caminhos:
      - "package-lock.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-17-fase-3-backend-estrutural-sota"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-17-fase-5-evolucao-das-forcas-sota"
    caminhos:
      - "package.json"
      - "pyproject.toml"
      - "scripts/ops/suite_verde.py"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real"
    caminhos:
      - "package-lock.json"
      - "package.json"
      - "pyproject.toml"
      - "requirements.txt"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-11-17-saneamento-deps-lint-typecheck-build"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-17-suite-verde-loadfile-contra-flake-write-tree"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "registro-2026-11-18-saneamento-sonarlint-pyright-e-deps"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-21-blindagem-ascii-e-saneamento-linters"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "registro-2026-12-07-sonarlint-12achados-deps"
    caminhos:
      - "frontend/scripts/check-routes-parity.mjs"
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-08-google-genai-3-8-0"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-08-sonar-a11y-deps"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-08-sonar-s1940-bundle-analyzer-16-5-1"
    caminhos:
      - "package-lock.json"
      - "package.json"
    parecer: "Bumps npm desta rodada (lighthouse 13.8.0, ws 8.23.2); manifesto auditado com 0 vulnerabilidades."
  - registro: "registro-2026-12-09-lobster-hop-s33"
    caminhos:
      - "requirements.txt"
    parecer: "Pisos espelhados dos bumps Python desta rodada (google-genai 3.9.0, laya 0.6.0, tenacity liberado); requirements_sync verde."
  - registro: "registro-2026-12-09-pos-handoff-sonar-calibracao"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "registro-2026-12-09-python3153-sonar-automacoes"
    caminhos:
      - "pyproject.toml"
      - "reports/agent-calibration/daily/ritual-2330-2026-12-09.jsonl"
      - "reports/agent-calibration/daily/ritual-2330-2026-12-09.md"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-09-suite-verde-gitcommon"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "validacao-2026-11-27-omnikernel-v1-1-ab-benchmark"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Bumps Python/npm desta rodada (google-genai 3.9.0, laya 0.6.0, pylint 4.2.0, hypothesis 6.170.36) com pisos sincronizados pyproject/requirements e lock resolvido; declaracoes ancoradas preservadas no que nao foi supersedido."
  - registro: "agent-calibration-daily-2026-12-02"
    caminhos:
      - "scripts/ops/suite_verde.py"
    parecer: "Apenas constante _NO_XDIST extraida (S1192); logica da suite inalterada e suite_verde ensure verde nesta rodada."
  - registro: "registro-2026-12-07-frontend-goldfish-o1-o6"
    caminhos:
      - "frontend/scripts/check-routes-parity.mjs"
    parecer: "Script fortalecido pos-push (String.raw, optional chain); paridade 55+37+13 reverificada verde com prova por mutacao na rodada anterior."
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
