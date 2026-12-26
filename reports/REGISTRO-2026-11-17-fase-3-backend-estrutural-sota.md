---
id: registro-2026-11-17-fase-3-backend-estrutural-sota
tipo: registro
escopo: "Site -- Fase 3 da auditoria SOTA: backend estrutural (argv sem shell nos catalogos, estado global limitado, decomposicao de handlers, poda de dependencias para extras, revisao de compose e credenciais)"
ecossistema: nexus-sota
autor: "Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>"
criado_em: "2026-11-17T18:30:00-03:00"
atualizado_em: "2026-11-17T18:30:00-03:00"
commit: HEAD
classes:
  - interno
  - medido
  - seguranca
  - governanca
  - registro
  - dependencias
  - backend
caminhos:
  - agents/prompts.py
  - api/v1/handler_support.py
  - api/v1/handlers.py
  - api/v1/handlers_files.py
  - api/v1/handlers_game_theory.py
  - api/v1/middleware.py
  - core/config.py
  - docker-compose.yml
  - engine/llm_api.py
  - llm/budget.py
  - pyproject.toml
  - requirements.txt
  - scripts/cli/nexus.py
  - tests/test_backend_hardening.py
  - tests/test_cli_nexus.py
  - tests/test_estado_global_limitado_fase3.py
  - uv.lock
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-11-17
verificado:
  - "nexus.py: shell=True eliminado nos 2 call sites de catalogo; _comando_para_argv fail-closed (prefixos python/pwsh/node), shlex.split posix; 4 testes novos em test_cli_nexus.py (52 passed no arquivo)"
  - "Divida registrada quitada: registro-2026-08-29-shell-true-nos-catalogos declarava a conversao argv como correcao devida; noqa/Record-Id removidos junto com o shell"
  - "Estado global limitado: USUARIOS_DE_SESSAO (teto 4096 FIFO via cache_put_bounded), SYSTEM_PROMPT_CACHE (teto 64), KEY/GEMINI_MODEL_KEY/ROUTE_BLOCKLIST (purga de expirados + FIFO teto 1024), _TELEMETRY_LOCKS (tupla loop+lock com poda de loops fechados, padrao AsyncTokenBucket._lock_for_loop), KEY_BLOCKLIST sincrono de core/config.py (mesmo bound)"
  - "6 testes de regressao novos em tests/test_estado_global_limitado_fase3.py; 24 passed com test_identidade_de_usuario_2026_09_30.py"
  - "engine/llm_api.py: fallback API_SECRET_TOKEN/VITOI_AUTH_TOKEN documentado como contrato intencional do proxy Gemma :17043 (gemma_server.py valida X-Vitoi-Auth com hmac.compare_digest, bind 127.0.0.1, fail-closed); call_gemini segue exigindo api_key real -- credencial de servico nunca vira chave de provider cloud"
  - "handlers.py decomposto: handlers_game_theory.py (4 handlers PMev, 12/12 testes) e handlers_files.py (list/view + guards de traversal + parsing, 12/12 testes de servico de arquivo); INVALID_JSON_BODY e BASE_WORKSPACE_DIR promovidos a handler_support.py; re-exports 'as' preservam imports existentes; handlers.py 1963 -> 1323 linhas"
  - "pyproject.toml: 10 dependencias com ZERO imports Python medidos movidas para extras computer-use (opencv-headless, pyautogui, mss, playwright), analytics (duckdb, pyspark, scipy, matplotlib, seaborn) e embeddings (sentence-transformers); extra 'all' atualizado; requirements.txt espelhado; uv.lock regenerado (269 pacotes); test_requirements_sync 4/4"
  - "fastapi/uvicorn MANTIDOS no default: consumidos por engine/gemma_server.py (proxy :17043) e scripts de homologacao -- a suspeita 'fastapi morto vs aiohttp' nao se confirmou"
  - "Vector stores: chromadb (backend primario MemoryRAG, obrigatorio) e lancedb (backend secundario com fallback gracioso) sao arquiteturalmente distintos, nao duplicacao acidental; onnxruntime e dependencia real do ONNXMiniLM_L6_V2 do chromadb; nenhum removido"
  - "docker-compose.yml revisado: mounts ./.claude, ./queue e ./tasks.db sao funcionalmente necessarios (medido por varredura de paths); secrets ja usam docker secrets no frontend; comentario de justificativa adicionado"
  - "queue_manager.py (1235 ln) e memory_rag.py (1485 ln) avaliados e DEFERIDOS: modulos coesos de responsabilidade unica; decomposicao segura exige testes de caracterizacao previos -- registrado como divida consciente, nao esquecimento"
  - "ruff check verde em todos os arquivos tocados; pyright --project pyproject.toml executado"
nao_verificado:
  - "Imagem Docker final nao reconstruida nesta fase; a poda reflete no proximo build (uv sync --frozen instala so deps default)"
  - "Skills de computer-use que dependem dos extras nao exercitadas -- necessitam 'uv sync --extra computer-use'"
  - "Fases 4-5 do plano de auditoria seguem planejadas, nao executadas"
referencias_nao_resolviveis:
  - llm/budget.py
  - agents/autonomy.py
  - engine/llm_api.py
  - llm/providers.py
---

# Fase 3 — Backend estrutural (auditoria SOTA)

Quarta fase do plano aprovado em 2026-11-17. Escopo: fechar os pontos de
atencao de backend levantados na auditoria -- execucao shell em catalogos,
estado global sem bound, fallback de credencial, god files, poda de
dependencias e higiene de compose.

## Decisoes e evidencias

### F3.1 -- shell=True eliminado (divida quitada)

Os dois call sites de catalogo (`_executar_categoria_scripts` e
`_executar_bloco_operacoes`) executavam strings de JSON versionado com
`shell=True`. O registro-2026-08-29-shell-true-nos-catalogos ja declarava a
conversao argv como correcao devida -- esta fase a executa. `_comando_para_argv`
resolve os prefixos python/pwsh/node para binarios absolutos (mesma politica do
resolver anterior), faz `shlex.split(posix=True)` -- convencao ja usada em
`agents/autonomy.py` -- e devolve `None` (fail-closed) para qualquer comando
fora do formato: um comando novo no catalogo nao escapa para shell por
omissao. Os catalogos consumidos (`SCRIPTS_CATALOG.json` e
`SYSTEM_OPERATIONS_MANIFEST.json`) contem apenas comandos argv simples; os
comandos com `$ProjectRoot`/`$(Get-Date)` pertencem a
`scripts/maintenance/skillmaster_config.json`, consumidor distinto, fora de
escopo.

### F3.2 -- estado global com bound

| Mapa | Antes | Depois |
|---|---|---|
| `USUARIOS_DE_SESSAO` | crescimento eterno por cliente_id | teto 4096, FIFO via `cache_put_bounded` |
| `SYSTEM_PROMPT_CACHE` | um prompt compilado por agent_name novo, eterno | teto 64, FIFO no caminho de escrita |
| `KEY/GEMINI_MODEL_KEY/ROUTE_BLOCKLIST` | expirados so saiam se reconsultados | purga de expirados + FIFO teto 1024 sob o telemetry lock |
| `_TELEMETRY_LOCKS` | uma entrada eterna por `asyncio.run` (lock sem dono) | tupla `(loop, lock)` com poda de loops fechados -- mesmo desenho de `AsyncTokenBucket._lock_for_loop` |
| `core/config.KEY_BLOCKLIST` (sync, engine/llm_api) | sem bound | mesmo teto/purga do irmao async |

`cache_put_bounded` em `llm/budget.py` centraliza a politica FIFO para os
proximos mapas. Os dois circuit-breakers (sync em `core/config.py`, async em
`llm/budget.py`) atendem subsistemas distintos (`engine/llm_api.py` vs
`llm/providers.py`); convergir as assinaturas ficou fora do escopo -- o bound,
que era o defeito medido, foi aplicado nos dois.

### F3.3 -- credencial do proxy Gemma: contrato, nao defeito

`engine/llm_api.py` usava `API_SECRET_TOKEN`/`VITOI_AUTH_TOKEN` como bearer do
proxy local `:17043`. Verificacao: `engine/gemma_server.py` valida
`X-Vitoi-Auth` contra `API_SECRET_TOKEN` com `hmac.compare_digest`, bind em
127.0.0.1, fail-closed (503 sem token). O uso e o contrato desenhado do proxy
loopback -- nao e fallback de credencial de servico para provider cloud.
`call_gemini` ja endurecido exige `api_key` real do Gemini. Nenhuma mudanca de
comportamento; comentario de contrato adicionado no call site.

### F3.4 -- decomposicao de handlers.py

Duas extracoes coesas, ambas com re-exports `as` (convencao do arquivo) para
preservar `server.py` e testes:

- `handlers_game_theory.py` (282 ln): pluribus/deepstack/rebel-pbs/claudico --
  12/12 testes.
- `handlers_files.py` (427 ln): listagem, visualizacao/download, parsing por
  tipo e toda a familia de guards de traversal (`_is_sensitive_path`,
  `_is_file_access_allowed`) -- 12/12 testes de servico de arquivo.

`INVALID_JSON_BODY` e `BASE_WORKSPACE_DIR` subiram para `handler_support.py`
(lar neutro, sem ciclo). `BASE_WORKSPACE_DIR` passou a ser resolvido via modulo
em tempo de chamada para que monkeypatch de teste continue efetivo -- o alvo
do patch em `test_backend_hardening.py` foi atualizado para o lar canonico.

`queue_manager.py` (1235 ln) e `memory_rag.py` (1485 ln) foram avaliados e
**deferidos conscientemente**: sao modulos coesos de responsabilidade unica
(fila SQLite / RAG multi-backend). Uma decomposicao segura exige antes testes
de caracterizacao -- divida registrada, nao esquecida.

### F3.5 -- poda de dependencias

Varredura de imports Python em todo o repositorio (excluindo `.venv`,
`node_modules`, locks e docs): 10 dependencias default tinham **zero** imports.
Foram movidas para extras novos, sem nenhuma remocao do ecossistema:

- `computer-use`: opencv-python-headless, pyautogui, mss, playwright
  (vivem para as skills de computer-use sobre o venv)
- `analytics`: duckdb, pyspark, scipy, matplotlib, seaborn
- `embeddings`: sentence-transformers (RAG vigente usa ONNXMiniLM + Ollama)

`all` cobre os novos extras; `requirements.txt` espelha so o default (guarda
`test_requirements_sync` verde); `uv.lock` regenerado. O Dockerfile
(`uv sync --frozen --no-dev`) passa a produzir imagem menor no proximo build.

**Mantidos por evidencia, nao por inercia:** fastapi/uvicorn (gemma_server
:17043 + homologacao laya), onnxruntime (ONNXMiniLM do chromadb), lancedb
(backend secundario do RAG com fallback), torch/timesfm/sklearn/numba/pandas
(imports lazy reais em engine/api/tools).

### F3.6 -- compose revisado sem alteracao

`.claude` inteiro e necessario (agent-memory do RAG, agents/, GOVERNANCA/,
secrets/auth_secret.txt -- medido por varredura de paths); `./queue` e
`./tasks.db` sao locais reais do queue_manager/task_executor; secrets do
frontend ja usam docker `secrets:`. Comentario de justificativa adicionado ao
mount para a proxima auditoria.
