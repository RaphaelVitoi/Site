---
id: registro-2026-12-11-deps-bumps-guard-cp315
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: "Tinsel Alpha Free [Tier 1] -- modelo=tinsel-alpha-free condutor=opencode"
criado_em: 2026-12-11T10:01:22-03:00
atualizado_em: 2026-12-11T10:01:22-03:00
classes: [interno, medido]
verificado:
  - "bumps resolvidos no uv.lock e instalados na .venv: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0; espelhos dev (extra+grupo), computer-use/all e llm-sdks/all harmonizados"
  - "tenacity mantido em 9.1.4: google-genai 3.9.0 (latest PyPI medido em 2026-12-11) declara Requires-Dist tenacity<9.2.0,>=8.2.3"
  - "guard python_version < '3.15' no chromadb do extra legacy-chroma; uv sync --all-groups --all-extras concluido no venv CPython 3.15.3 (onnxruntime 1.32.0 nao publica wheel cp315; lock universal mantem chromadb 1.5.9 para <=3.14)"
  - "requirements.txt sincronizado com [project.dependencies] (fastapi/regex); tests/test_requirements_sync.py 4 passed"
  - "ruff 0.17.7 check . limpo; pytest -n 2 tests/test_gemma_server_sota.py 8 passed sob fastapi 0.167.0 e starlette 1.10.0"
  - "uv pip check: todos os pacotes instalados compativeis com o lock (238 conferidos)"
  - "orjson 3.13.0 sem correcao publicada (latest PyPI; faixas OSV terminam em last_affected 3.13.0): PYSEC-2026-4403 a 4406 aceitos em data/python_cve_acceptances.json com alcance medido"
  - "loads sobre entrada nao autenticada migrados de orjson para o json da stdlib: api/v1/middleware.py (header e payload JWT) e api/v1/handler_support.py (corpo de requisicao); testes de hardening, claims opcionais e files ecosystem verdes (60 passed)"
nao_verificado:
  - "suite integral nao pre-executada nesta sessao: roda no pre-commit deste commit via suite_verde (cache por arvore de conteudo)"
  - "browsers do playwright 1.66.0 nao baixados (playwright install pendente para uso); pacote importado e medido, lancamento de browser nao exercitado"
  - "CI/remoto pos-push nao verificado nesta sessao"
config_medida:
  congelada_em: "2026-12-11"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  python_da_suite: "3.15.3"
caminhos:
  - pyproject.toml
  - uv.lock
  - requirements.txt
revisoes_de_ancora:
  - registro: "auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "auditoria-2026-09-08-o-que-esta-em-aberto-na-malha"
    caminhos:
      - "requirements.txt"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "auditoria-2026-10-08-integralidade-backend"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-09-10-lint-lighthouse-e-aceite-cve"
    caminhos:
      - "data/python_cve_acceptances.json"
      - "pyproject.toml"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-09-19-documentos-loopback-sonar-e-download"
    caminhos:
      - "api/v1/middleware.py"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-10-24-remediacao-dependabot-e-integridade-sota"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-11-15-translategemma-timesfm-laya-roi"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos:
      - "api/v1/handler_support.py"
      - "api/v1/middleware.py"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-11-29-deps-calibracao-e-hub-files"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-12-06-code-mode-e-turbo-2-11-14"
    caminhos:
      - "pyproject.toml"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "handoff-2026-12-09-biblioteca-formato"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "plano-frentes-abertas-2026-09-08"
    caminhos:
      - "requirements.txt"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "plano-laya-integracao-s1s2-pmev-2026-09-20"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil"
    caminhos:
      - "api/v1/middleware.py"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-09-08-a-fase-3-passa-a-ver-python"
    caminhos:
      - "data/python_cve_acceptances.json"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-09-09-appkey-lida-por-string-e-a-fronteira-de-autoridade"
    caminhos:
      - "api/v1/middleware.py"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-09-09-remediacao-dependabot-httpx2"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades"
    caminhos:
      - "api/v1/middleware.py"
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines"
    caminhos:
      - "api/v1/middleware.py"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes"
    caminhos:
      - "requirements.txt"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-09-19-loopback-e-visualizador-pdf-chrome"
    caminhos:
      - "api/v1/middleware.py"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-09-19-refatoracao-sonar-python-e-icm"
    caminhos:
      - "api/v1/middleware.py"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-04-http-metrics-correlation-e-worker-shutdown"
    caminhos:
      - "api/v1/handler_support.py"
      - "api/v1/middleware.py"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-04-remediacao-dependabot-pypdf"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3"
    caminhos:
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-13-conclusao-4-trilhas-calibracao-rust-warmup-strata"
    caminhos:
      - "api/v1/middleware.py"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-13-remediacao-dependabot-e-offload-strata"
    caminhos:
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade"
    caminhos:
      - "api/v1/middleware.py"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-18-remediacao-dependabot-e-renovacao-axe"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota"
    caminhos:
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias"
    caminhos:
      - "pyproject.toml"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-08-elevacao-dependencias-regex-e-laya"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-08-integracao-sota-triade-stitch-exa-jules"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-09-elevacao-dependencias-e-fork-eigen"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-10-bump-deps-e-extra-paths-pylance"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-10-google-genai-3-1-0"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-11-elevacao-typer-types-knip-harmonizacao"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-11-nota-pareamento-dev-dependency-groups"
    caminhos:
      - "pyproject.toml"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit"
    caminhos:
      - "pyproject.toml"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-14-laya-pylint-e-refactors-sonar"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-17-auditoria-fortificacao-backend-5-fases"
    caminhos:
      - "api/v1/handler_support.py"
      - "api/v1/middleware.py"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-17-elevacao-deps-google-genai-openai"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-17-fase-3-backend-estrutural-sota"
    caminhos:
      - "api/v1/handler_support.py"
      - "api/v1/middleware.py"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-17-fase-5-evolucao-das-forcas-sota"
    caminhos:
      - "pyproject.toml"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-17-saneamento-deps-lint-typecheck-build"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-18-elevacao-deps-google-genai-regex-turbo"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-18-saneamento-sonarlint-pyright-e-deps"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-19-auditoria-evolucao-frontend-sota"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-21-blindagem-ascii-e-saneamento-linters"
    caminhos:
      - "api/v1/handler_support.py"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos:
      - "api/v1/handler_support.py"
      - "api/v1/middleware.py"
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-01-calibracao-seq107-otel-java-filter"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-04-s1-cascade-evolucao-4-pilares"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-06-e2e-pmev-frontier-ci-verde"
    caminhos:
      - "api/v1/middleware.py"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-06-fase1-modularizacao-e-deps"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-06-lint-e-deps-2026-12-06"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-07-sonarlint-12achados-deps"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-08-google-genai-3-8-0"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-08-sonar-a11y-deps"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-09-lobster-hop-s33"
    caminhos:
      - "requirements.txt"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-09-python3153-sonar-automacoes"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "registro-2026-12-10-deps-hypothesis-tenacity"
    caminhos:
      - "pyproject.toml"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "validacao-2026-11-27-omnikernel-v1-1-ab-benchmark"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "spec-2026-12-06-code-mode-gateway"
    caminhos:
      - "pyproject.toml"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
  - registro: "plan-dependency-boundary-reconciliation-2026-09-01"
    caminhos:
      - "pyproject.toml"
      - "requirements.txt"
      - "uv.lock"
    parecer: "Ancora revisada nos bumps de 2026-12-11: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0, com pisos sincronizados pyproject/requirements e lock re-resolvido; tenacity mantido em 9.1.4 (google-genai 3.9.0 exige <9.2.0) e guard cp315 no chromadb do legacy-chroma. As afirmacoes datadas deste registro seguem verdadeiras nos pontos e datas em que as afirmou."
---

# Registro — bumps de dependencias de 2026-12-11, guard cp315 e sincronia do requirements.txt

## O que mudou

Sete pisos elevados em `pyproject.toml` com lock re-resolvido e pacotes instalados na `.venv`:

| dependencia | antes (lock) | agora | onde declara |
|---|---|---|---|
| fastapi | 0.166.0 | 0.167.0 | `[project.dependencies]` + `requirements.txt` |
| regex | 2026.12.8 | 2026.12.10 | `[project.dependencies]` + `requirements.txt` |
| ruff | 0.17.6 | 0.17.7 | extra `dev` e grupo `dev` (espelhos identicos) |
| pytest-xdist | 3.8.0 | 3.9.0 | extra `dev` e grupo `dev` |
| hypothesis | 6.170.40 | 6.173.0 | extra `dev` e grupo `dev` |
| playwright | 1.65.3 | 1.66.0 | extras `computer-use` e `all` |
| anthropic | 2.19.0 | 2.20.0 | extras `llm-sdks` e `all` |

O `ws` nao mudou: o override `^8.23.2` em `package.json` e o lock npm ja estavam em 8.23.2.

## Tenacity: bloqueio upstream medido

O diagnostico `tenacity is outdated (9.2.1)` nao foi aplicado: o `google-genai` 3.9.0,
ultima versao no PyPI em 2026-12-11, declara `Requires-Dist: tenacity<9.2.0,>=8.2.3`.
Elevar o piso para `>=9.2.1` tornaria a resolucao insoluvel; o piso `>=9.1.4` fica, com
o comentario datado no `pyproject.toml`. O diagnostico persiste por desenho ate o
upstream afrouxar o teto.

## Guard cp315 do legacy-chroma

O `chromadb` 1.5.9 (ultima versao no PyPI) exige `onnxruntime>=1.14.1` sem marcador e
o `onnxruntime` 1.32.0 nao publica wheel cp315 (tags cp311-cp314). Sem o guard, qualquer
`uv sync --all-extras` em CPython 3.15 falhava na instalacao. O extra `legacy-chroma`
recebeu o mesmo marcador `python_version < '3.15'` ja usado na dependencia direta.
Em 3.15 o extra nao instala nada; em <=3.14 nada muda e o lock universal mantem o
chromadb 1.5.9. Com o guard, o sync completo passou a concluir no venv 3.15.3.

## requirements.txt

O `requirements.txt` espelha apenas `[project.dependencies]` (fonte canonica:
`pyproject.toml`). Os bumps de runtime (`fastapi`, `regex`) foram espelhados nele no
mesmo commit; `tenacity` permanece `>=9.1.4` nos dois arquivos.

## orjson: CVE sem correcao, aceites registrados e loads migrados

O `sota:audit` mediu quatro advisories novas sobre o orjson 3.13.0 (ultima versao no
PyPI, sem correcao publicada): PYSEC-2026-4403 (colisao de hash de chaves em loads,
com substituicao de campo), PYSEC-2026-4404 e PYSEC-2026-4406 (heap overflow em
dumps) e PYSEC-2026-4405 (use-after-free com memoryview liberada). Resposta em duas
frentes: (1) os loads sobre entrada nao autenticada migraram para o `json` da stdlib
— `api/v1/middleware.py` (header e payload JWT) e `api/v1/handler_support.py` (corpo
de requisicao); (2) o resíduo interno sob orjson foi aceito em
`data/python_cve_acceptances.json` com vetor, alcance medido, consumo real e
autoridade — aceite que expira quando a correcao for publicada. O portao continua
contando as CVEs; nada foi suprimido.

## Artefatos versionados neste commit

- `reports/agent-calibration/daily/ritual-2330-2026-12-10.jsonl` e `.md` (ritual das 23:30)
- `reports/agent-calibration/daily/2026-12-10.json` e `.md` (calibracao diaria das 23:59)

## Validacao

Executada e medida nesta sessao: `uv lock --check`; `uv pip check` (238 pacotes);
`uv sync --all-groups --all-extras` concluido; smoke de imports com `TestClient` do
FastAPI 0.167.0; `ruff check .` limpo na 0.17.7; `tests/test_requirements_sync.py`
4 passed; `tests/test_gemma_server_sota.py` 8 passed com `-n 2` (pytest-xdist 3.9.0);
testes de hardening/claims/files ecosystem 60 passed apos a migracao para a stdlib;
`pip-audit -r requirements.txt` com as quatro CVEs do orjson aceitas e nenhuma outra
aberta. Nao executado: suite integral (roda no pre-commit via suite_verde) e download
dos browsers do playwright 1.66.0.

