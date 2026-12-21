---
id: registro-2026-11-15-laya-0432-failover-arquitetura-s1
tipo: registro
escopo: Site -- integracao arquitetura SOTA 4 camadas (Gemini HTTP/caching, Gemma 4/EmbeddingGemma 2 MRL, llama.cpp Vulkan :9931, laya 0.4.32 min_confidence, failover bidirecional S1 e runtime gemini-4-hydrogen)
ecossistema: nexus-sota
autor: Gemini <noreply@google.com>
criado_em: '2026-11-15T04:28:00-03:00'
atualizado_em: '2026-11-15T05:17:00-03:00'
classes:
- interno
- medido
- governanca
config_medida:
  congelada_em: '2026-11-15'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-15'
caminhos:
- data/engine_capabilities.json
- data/ollama_models.json
- data/routing_map.json
- data/system_config.json
- llm/adapters.py
- llm/gemini.py
- llm/gemini_decisions.py
- llm/laya_bridge.py
- llm/model_registry.py
- llm/routing.py
- llm/routing_policy.py
- llm/system2_local.py
- memory_rag.py
- reports/REGISTRO-2026-11-15-laya-0432-failover-arquitetura-s1.md
- scripts/ops/homologar_laya_gpu.py
- tests/test_adapters_gemini_http.py
- tests/test_gemini_decisions.py
- tests/test_lancedb_chroma_dual_rag.py
- tests/test_model_registry.py
- tests/test_system2_local.py
verificado:
  - JSON parse valido em data/system_config.json e data/routing_map.json (JSON_OK via uv run --no-sync python)
  - ruff check nos 10 modulos Python e 5 arquivos de teste alterados (0 erros apos ultimo edit)
  - pyright nos 10 modulos Python e 5 arquivos de teste alterados (0 errors, 0 warnings, 0 informations apos ultimo edit)
  - pytest em 5 suites pos-remediacao S110 (test_lancedb_chroma_dual_rag, test_chunking_rag, test_rag_id_unico, test_laya_bridge, test_model_registry) -> 86 passed in 71.75s, 0 errors, 0 warnings
  - pytest ampliado (test_declarado_e_lido, test_desambiguacao, test_model_registry) -> 51 passed in 10.67s + bateria de 19 suites -> 367 passed in 121.60s + pylint 10.00/10 nos 5 modulos llm/
  - Chamada externa ao vivo v1beta para gemini-4-hydrogen -- GET /v1beta/models/gemini-4-hydrogen HTTP 200 (inputTokenLimit=1048576, outputTokenLimit=65536, thinking=True) e call_gemini HTTP 200 retornando HYDROGEN_OK (thoughtsTokenCount=42)
  - Chamada externa ao vivo para gemini-decision-1 (POST /v1beta/decisions) via decide() e cascata decide_s1() -> engine=gemini-decision-1, is_mtt_icm=0.9782, street=preflop (0.9992) em 1452.7 ms apos gate min_confidence=0.65 sobre Laya
  - Microservico local laya-multilingual (127.0.0.1 port 8192 /health e /predict) -- cold JIT 3055.9 ms, warm steady-state 85.8 ms (timeout calibrado para 6000.0 ms em llm/laya_bridge.py)
  - Inspecao em disco dos bancos vetoriais -- data/lancedb nexus_knowledge = 14631 linhas x 384d; .claude/agent-memory/.chroma_db = 13244 linhas x 384d; data/chroma_db research_docs = 0 linhas (sem mistura 768d/512d em disco); guarda dimensional adicionada em LanceDBBackend e tabela MRL dedicada nexus_knowledge_mrl
nao_verificado:
  - Precificacao oficial publica de gemini-4-hydrogen ($1.00/$5.00 em llm/model_registry.py segue marcado como nao_verificado ate publicacao formal do card de billing Google)
  - Criacao/uso ao vivo de cachedContents com chave de faturamento paga -- medido ao vivo em 2026-11-15 que gemini-4-* (hydrogen/argon/carbon) ainda retorna HTTP 400 (Explicit caching is not supported) e as chaves atuais em Free Tier retornam HTTP 429 (TotalCachedContentStorageTokensPerModelFreeTier limit=0) em gemini-3.8-flash e gemini-3.1-pro-preview
referencias_nao_resolviveis:
  - llm/adapters.py
  - llm/gemini.py
  - llm/routing.py
  - llm/routing_policy.py
  - tests/test_adapters_gemini_http.py
  - tests/test_gemini_decisions.py
  - tests/test_model_registry.py
  - tests/test_system2_local.py
---

# Integracao SOTA 4 Camadas + `laya 0.4.32` + Failover Bidirecional S1 + Runtime `gemini-4-hydrogen`

## Mudancas Aplicadas

1. `llm/gemini.py` e `llm/adapters.py` (Camadas 2-4 Gemini HTTP, Thinking e Explicit Caching):
   - Corrigiu bug em `call_gemini` que omitia `_model=model` ao chamar `_build_gemini_payload`, fazendo `model_str` ficar vazio (injetando `temperature=0.2` legada e omitindo `thinkingConfig`).
   - Expandiu `_normalize_gemini_model`, `_is_gemini_3x` e `_is_thinking_capable` para cobrir `gemini-4` (`argon`, `carbon`, `hydrogen`), `3.1` e `pro-latest`.
   - Validou `thinking_level` (`minimal`, `low`, `medium`, `high`) rejeitando niveis especulativos (`xhigh`, `max`) e bloqueando `minimal` em `gemini-4-carbon`, `gemini-4-argon` e `gemini-4-hydrogen`.
   - Adicionou encaminhamento de `cached_content` / `cachedContent` para `payload["cachedContent"]` tanto em `GoogleGenAIAdapter.build_http` quanto em `_build_gemini_payload`.
2. `memory_rag.py` e `data/ollama_models.json` (Camada 0 RAG MRL local e isolamento dimensional):
   - Catalogou `embeddinggemma-2:270m` (`0.28 GB`), `embeddinggemma-2:440m` (`0.62 GB`), `embeddinggemma-2:740m` (`1.2 GB`), `functiongemma:270m` (`0.28 GB`) e `translategemma:4b` (`3.07 GB`) em `data/ollama_models.json`.
   - Adicionou `VALID_MRL_DIMS = (768, 512, 256, 128)`, `truncate_and_l2_normalize` e `embed_with_ollama_mrl` via `OLLAMA_API_BASE` (`:11434/api/embed`) com fallback automatico para `nomic-embed-text`.
   - Adicionou `LANCEDB_MRL_TABLE_NAME = "nexus_knowledge_mrl"`, parametro `vector_dim` / `table_name` e guarda `_validate_vector_dim` em `LanceDBBackend`, isolando o indice legado 384d (14.631 linhas) de vetores MRL 512d.
3. `llm/system2_local.py` (Roteador `llama.cpp` Vulkan `:9931`):
   - Alinhou referencia para `llama.cpp` `b12387` e registrou aliases vivos (`gemma4:12b-qat`, `gpt-oss:20b`, `minicpm5:1b`, `ling:3b`) em `_LLAMA_ROUTER_ALIASES`.
4. `llm/laya_bridge.py`, `llm/gemini_decisions.py`, `scripts/ops/homologar_laya_gpu.py` e `data/engine_capabilities.json` (Camada 1 S1 + failover bidirecional):
   - Fixou revisao `0.4.32` de `convaiinnovations/laya-multilingual`, parametrizou `vega="auto"`, `min_confidence` e `allow_cpu_failover` e calibrou `_DEFAULT_SERVICE_TIMEOUT_MS = 6000.0` para cobrir cold JIT em CPU.
   - Fechou o contrato ponta-a-ponta de `min_confidence` entre `PredictRequest` (`/predict` em `:8192`), `_build_remote_predict_body`, `laya_predict_remote` e `laya_multilingual_failover`.
   - Conectou `decide_s1` em cascata bidirecional `gemini-decision-1 <-> laya-multilingual` e adicionou cobertura unitaria em `tests/test_adapters_gemini_http.py`, `tests/test_lancedb_chroma_dual_rag.py`, `tests/test_system2_local.py` e `tests/test_gemini_decisions.py`.
5. `llm/model_registry.py`, `llm/routing_policy.py`, `llm/routing.py`, `data/system_config.json` e `tests/test_model_registry.py` (Fechamento runtime de `gemini-4-hydrogen` e alinhamento com Gemma / Decision-1 / Laya):
   - Registrou `"gemini-4-hydrogen"` em `MODELOS` (`llm/model_registry.py`) com `AdapterType.GOOGLE`, `cota_por_assinatura=True`, `context_window_in=1_048_576`, `max_output_tokens=65_536`, `thinking_level="high"`, `thought_signature_mode="stateful"`, mantendo `VerificationStatus.NAO_VERIFICADO` apenas para precificacao nao publicada enquanto metadata e `generateContent` foram validados ao vivo.
   - Declarou constante `GEMINI_4_HYDROGEN = "gemini-4-hydrogen"` em `llm/routing_policy.py` preservando a tabela canonica `ROTAS` (Tier 0), com leitor unitario em `tests/test_model_registry.py` (`test_declarado_e_lido`), e adicionou `PREFIX_GEMINI_4 = "gemini-4"` + pontuacao/custo relativo em `llm/routing.py` (`_score_local_preference`, `_score_standard_preference`, `_custo_relativo`).
   - Adicionou `"gemini-4-hydrogen"` em `data/system_config.json` (`model_health_gate.protect_models` e `model_routing.deep_thinking`, `coding`, `general_purpose`) e em `data/routing_map.json` (`deep_thinking`), mantendo paridade (`test_desambiguacao`) e preservando S1 (`laya-multilingual` :8192 <-> `gemini-decision-1`) e S2 local (`gemma4:*` via `:17043` / `:11434` / `:9931`).
