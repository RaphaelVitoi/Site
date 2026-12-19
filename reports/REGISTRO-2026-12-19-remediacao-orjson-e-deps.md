---
id: registro-2026-12-19-remediacao-orjson-e-deps
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-19T07:32:02-03:00"
atualizado_em: "2026-12-19T07:32:02-03:00"
classes:
  - interno
  - medido
verificado:
  - "pip_audit -r requirements.txt e pip_audit do venv: No known vulnerabilities found"
  - "42 testes direcionados verdes (sota deps ROI, requirements sync, queue ACID, LanceDB/Chroma RAG, Onda 1C); ruff check e ruff format --check limpos nos 4 arquivos Python tocados"
nao_verificado:
  - "suite integral Python do Site: executada no pre-commit via suite_verde.py; o selo por arvore sera emitido pelo proprio hook"
  - "CI remoto pos-push nao observado nesta sessao; push conferido por igualdade HEAD local == origin"
config_medida:
  congelada_em: "2026-12-19"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: "3.15.3"
  so: Windows
caminhos:
  - data/python_cve_acceptances.json
  - database/queue_manager.py
  - frontend/package.json
  - memory/rag/embeddings.py
  - memory_rag.py
  - package-lock.json
  - package.json
  - pyproject.toml
  - reports/REGISTRO-2026-12-19-remediacao-orjson-e-deps.md
  - requirements.txt
  - tests/test_sota_deps_roi_2026_11.py
  - uv.lock
revisoes_de_ancora:
  - registro: "plan-dependency-boundary-reconciliation-2026-09-01"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "auditoria-2026-09-08-o-que-esta-em-aberto-na-malha"
    caminhos:
      - memory_rag.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento"
    caminhos:
      - database/queue_manager.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "auditoria-2026-12-15-fecho-sessao-duplo-repo"
    caminhos:
      - memory_rag.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "handoff-2026-09-10-lint-lighthouse-e-aceite-cve"
    caminhos:
      - data/python_cve_acceptances.json
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "handoff-2026-09-22-integracao-system1-llm-dashboard"
    caminhos:
      - database/queue_manager.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "handoff-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "handoff-2026-10-24-remediacao-dependabot-e-integridade-sota"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "handoff-2026-11-15-translategemma-timesfm-laya-roi"
    caminhos:
      - memory_rag.py
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao"
    caminhos:
      - database/queue_manager.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos:
      - database/queue_manager.py
      - memory_rag.py
      - tests/test_sota_deps_roi_2026_11.py
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos:
      - tests/test_sota_deps_roi_2026_11.py
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341"
    caminhos:
      - tests/test_sota_deps_roi_2026_11.py
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "handoff-2026-12-09-biblioteca-formato"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "plano-laya-integracao-s1s2-pmev-2026-09-20"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-09-08-a-fase-3-passa-a-ver-python"
    caminhos:
      - data/python_cve_acceptances.json
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-09-09-remediacao-dependabot-httpx2"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts"
    caminhos:
      - database/queue_manager.py
      - memory_rag.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-04-remediacao-dependabot-pypdf"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-13-remediacao-dependabot-e-offload-strata"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-18-remediacao-dependabot-e-renovacao-axe"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-18-resolucao-sonarqube-e-saneamento-global"
    caminhos:
      - memory_rag.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-08-elevacao-dependencias-regex-e-laya"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-09-elevacao-dependencias-e-fork-eigen"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-10-bump-deps-e-extra-paths-pylance"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-10-google-genai-3-1-0"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-11-elevacao-typer-types-knip-harmonizacao"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-12-review-sweeps-endurecimento-sota"
    caminhos:
      - memory_rag.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-14-laya-pylint-e-refactors-sonar"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-15-laya-0432-failover-arquitetura-s1"
    caminhos:
      - memory_rag.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-17-auditoria-fortificacao-backend-5-fases"
    caminhos:
      - database/queue_manager.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-17-elevacao-deps-google-genai-openai"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-17-fase-3-backend-estrutural-sota"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-17-saneamento-deps-lint-typecheck-build"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-18-saneamento-sonarlint-pyright-e-deps"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-21-blindagem-ascii-e-saneamento-linters"
    caminhos:
      - tests/test_sota_deps_roi_2026_11.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341"
    caminhos:
      - tests/test_sota_deps_roi_2026_11.py
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa"
    caminhos:
      - tests/test_sota_deps_roi_2026_11.py
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-06-fase1-modularizacao-e-deps"
    caminhos:
      - memory/rag/embeddings.py
      - memory_rag.py
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-07-project-context-arquivado-blindado"
    caminhos:
      - memory_rag.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-07-sonarlint-12achados-deps"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-08-google-genai-3-8-0"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-08-sonar-a11y-deps"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-09-python3153-sonar-automacoes"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-10-deps-hypothesis-tenacity"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-11-deps-bumps-guard-cp315"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-12-openai-3-68-0"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-12-reconciliacao-render-vegalite"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-13-sonarlint-deps-e-reconciliacao-ancoras"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-15-bumps2-reconciliacao"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-15-deps-md032-reconciliacao"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-15-solvers-reconciliacao"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-16-integracao-total-dois-repositorios"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-16-reconciliacao-ancoras-fleuma"
    caminhos:
      - memory_rag.py
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "registro-2026-12-17-elevacao-insumo-consumo-e-reconciliacao"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
  - registro: "validacao-2026-11-27-omnikernel-v1-1-ab-benchmark"
    caminhos:
      - uv.lock
    parecer: "Revisao de 2026-12-19: remocao do orjson 3.13.0 vulneravel do runtime declarado, com migracao do JSON restante para a stdlib (database/queue_manager.py, memory_rag.py, memory/rag/embeddings.py) e consolidacao dos bumps de dependencia pendentes (google-genai, regex, mcp, playwright, openai, anthropic, lighthouse, ws). O conteudo historico do registro segue valido no restante."
---

# Registro 2026-12-19 -- remocao do orjson 3.13.0 vulneravel e consolidacao de deps

Remove as quatro advisories PYSEC-2026-4403/4404/4405/4406 do orjson 3.13.0 do runtime declarado.
Os tres pontos restantes de orjson (`database/queue_manager.py`, `memory_rag.py` e
`memory/rag/embeddings.py`) passam a usar `json` da stdlib; o aceite `orjson-3-13-0-sem-correcao-20261211`
sai de `data/python_cve_acceptances.json` por ficar obsoleto.

Consolida tambem os bumps pendentes de google-genai, regex, mcp, playwright, openai, anthropic,
lighthouse e ws, com `uv.lock` e `package-lock.json` re-resolvidos e venvs sincronizados.

Este registro declara `revisoes_de_ancora` para os 91 registros ativos que declaram
`caminhos` intersectando os arquivos tocados; cada revisao cobre apenas os caminhos efetivamente
alterados neste commit.
