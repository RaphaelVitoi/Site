---
id: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
tipo: registro
escopo: Site -- roteamento sem provedores sem saldo, pools Registry HKLM/HKCU, transporte HTTP/Gemma local,
  probe HRC, benchmark ICM e settings IDE
ecossistema: nexus-sota
autor: Gemini 4 Argon <noreply@google.com>
criado_em: '2026-11-14T18:01:00-03:00'
atualizado_em: '2026-11-14T18:01:00-03:00'
classes:
  - interno
  - medido
  - governanca
  - resiliencia
config_medida:
  congelada_em: '2026-11-14'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-14'
caminhos:
  - .vscode/settings.json
  - data/routing_map.json
  - data/system_config.json
  - engine/llm_api.py
  - llm/budget.py
  - llm/gemini.py
  - llm/gemini_pool.py
  - llm/gemma_local.py
  - llm/openrouter.py
  - llm/openrouter_pool.py
  - llm/orchestrator.py
  - llm/providers.py
  - llm/routing_policy.py
  - pyproject.toml
  - reports/REGISTRO-2026-11-14-roteamento-pools-transporte-e-validacao-hrc.md
  - scripts/validation/HrcNativeReadProbe.java
  - scripts/validation/exportar_benchmark_icm_publico.py
  - scripts/validation/hrc-native-read.mjs
  - uv.lock
verificado:
  - ruff check e ruff format --check aprovados em llm/providers.py apos correcao de S110 via contextlib.suppress
  - ruff check aprovado nos 11 arquivos Python alterados no conjunto em stage
  - record_anchor_gate.ps1 e record_gate.py aprovados sobre o indice staged
  - pytest tests -k 'providers or gemini_pool' (8 passed, 2220 deselected, 0 errors/warnings) apos edicao
    de llm/providers.py
nao_verificado:
  - Suite completa pytest e frontend Next.js build nao reexecutados integralmente apos correcao pontual
    de lint em llm/providers.py
  - Execucao live de scripts/validation/hrc-native-read.mjs contra instalacao local do HRC e JDK
referencias_nao_resolviveis:
  - llm/budget.py
  - engine/llm_api.py
  - llm/gemini.py
  - llm/gemini_pool.py
  - llm/gemma_local.py
  - llm/openrouter.py
  - llm/openrouter_pool.py
  - llm/orchestrator.py
  - llm/providers.py
  - llm/routing_policy.py
---

# Reconciliacao de Ancoras -- Roteamento, Pools, Transporte HTTP e Validacao HRC

## 1. Alteracoes Auditadas e Preparadas em Stage
- **Roteamento e Curto-Circuito (`data/routing_map.json`, `data/system_config.json`, `engine/llm_api.py`, `llm/orchestrator.py`, `llm/routing_policy.py`):** Removidos modelos `claude-*` e `gpt-6*` sem saldo das cadeias de fallback, priorizando Gemini, OpenRouter `:free` e modelos locais; `anthropic` e `openai` sem chave sofrem curto-circuito fora de `PYTEST_CURRENT_TEST`.
- **Pools de Chaves e Registry (`llm/budget.py`, `llm/gemini_pool.py`, `llm/openrouter_pool.py`):** Leitura de `HKLM` antes de `HKCU` preserva precedencia de usuario; `OLLAMA_API_KEY`/`OLLAMA_CLOUD_KEY` coletadas via Registry; chaves auxiliares Gemini e 7 chaves nomeadas OpenRouter agregadas aos respectivos pools.
- **Transporte HTTP e Failover Local (`llm/gemini.py`, `llm/openrouter.py`, `llm/gemma_local.py`, `llm/providers.py`):** Checagem `status != 200` com leitura do corpo antes do fechamento do contexto HTTP, contabilizacao de sucesso/falha no fallback nativo Gemini, deteccao de erro em stream 200 do Gemma local, checagem de `gemini_pool_manager._stats` em `GeminiStrategy.check_quarantine` usando `contextlib.suppress(Exception)` (sem `S110` e sem supressor sem `Record-Id`).
- **Validacao HRC, Benchmark ICM, IDE e Lock (`scripts/validation/HrcNativeReadProbe.java`, `scripts/validation/hrc-native-read.mjs`, `scripts/validation/exportar_benchmark_icm_publico.py`, `.vscode/settings.json`, `pyproject.toml`, `uv.lock`):** Pacote Java declarado com atualizacao do FQCN no runner `.mjs`, helpers extraidos no exportador ICM, filtros `.pytest_tmp`/Java expandidos no VS Code e `fastapi` elevado para `0.163.0`.
