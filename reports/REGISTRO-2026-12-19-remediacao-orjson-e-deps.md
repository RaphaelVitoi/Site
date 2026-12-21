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
