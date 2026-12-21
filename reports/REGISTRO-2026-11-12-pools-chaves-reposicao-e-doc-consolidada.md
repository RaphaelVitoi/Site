---
id: registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada
tipo: registro
escopo: Site -- reposicao validada das pools de chaves (Gemini 5, Decision 3, OpenRouter 21+3 dedicadas) em HKCU+HKLM, registro dos engine_id gemini-key-pool/openrouter-key-pool, correcao de isolamento do fixture openrouter e documentacao consolidada CLAUDE.md + docs/POOLS-DE-CHAVES.md
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-12T12:30:00-03:00'
atualizado_em: '2026-11-12T12:30:00-03:00'
classes:
  - interno
  - medido
  - governanca
config_medida:
  congelada_em: '2026-11-12'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-12'
caminhos:
  - CLAUDE.md
  - data/engine_capabilities.json
  - docs/POOLS-DE-CHAVES.md
  - reports/REGISTRO-2026-11-12-pools-chaves-reposicao-e-doc-consolidada.md
  - scripts/ops/Set-OpenRouterKeyPools.ps1
  - tests/test_openrouter_pools.py
pendencias_resolvidas: []
verificado:
  - 'Pool Gemini: 5/5 chaves GEMINI_API_KEY_1..5 validadas HTTP 200 em /v1beta/models; aliases GEMINI_FLASH_KEY_* e fallback GEMINI_API_KEY espelhados em HKCU+HKLM'
  - 'Pool Decision: 3/3 chaves DECISION_API_1..3 validadas HTTP 200; decide_s1 live via gemini-decision-1 respondeu choice generate_screen conf 0.993 em 1.57s'
  - 'Pool OpenRouter: 21/21 chaves de tier validadas HTTP 200 em /api/v1/auth/key + 3/3 dedicadas (ANTIGRAVITY/DEVIN/HERMES); managers recarregam {1:4, 2:7, 3:5, 4:5} apos renumeracao'
  - 'Incidente: OPENROUTER_TIER1_KEY_2 provisao original retornou HTTP 401 User not found; removida do Registro e indices renumerados para TIER1_KEY_1..4 contiguos'
  - 'test_openrouter_pools.py: fixture passou a isolar Registro real e os.environ (patch de _read_windows_registry_openrouter + limpeza de vars OPENROUTER_* excedentes); 7/7 testes verdes'
  - 'engine_capabilities.json: +2 engine_id (gemini-key-pool, openrouter-key-pool); JSON parseia e test_engine_capability_registry 4/4 verdes'
  - 'docs/POOLS-DE-CHAVES.md: inventario consolidado com fingerprints sha8 por pool (salts canonicos), zero segredos em claro'
nao_verificado:
  - 'Pools Anthropic e OpenAI: nao provisionadas (pend-2026-11-10-key-pools-api permanece aberta para esses providers)'
  - 'Chaves coladas em chat durante o provisionamento: rotacao no AI Studio/OpenRouter fica a cargo do operador'
  - 'Validacao de quota/throughput real por chave: apenas autenticacao (HTTP 200) foi medida; throughput depende de uso'
  - 'Suite pytest completa e gates de commit: executados pelo hook pre-commit deste commit'
referencias_nao_resolviveis:
  - llm/decision_pool.py
  - llm/gemini_pool.py
  - tests/test_openrouter_pools.py
---

# Reposicao de pools de chaves e documentacao consolidada (2026-11-12)

## O que foi feito

- **Pool Gemini repovoada:** `GEMINI_API_KEY_1..5` + aliases
  `GEMINI_FLASH_KEY_1..5` + `GEMINI_API_KEY` (fallback=k1) em HKCU e HKLM.
  Consumida por `llm/gemini_pool.py` (gemini-3.5-flash-lite).
- **Pool Decision registrada:** `DECISION_API_1..3` em HKCU e HKLM.
  Consumida por `llm/decision_pool.py` na cascata System-1.
- **Pool OpenRouter repovoada:** `OPENROUTER_TIER1_KEY_1..4`,
  `TIER2_KEY_1..7`, `TIER3_KEY_1..5`, `TIER4_KEY_1..5` (21 chaves) +
  `OPENROUTER_{ANTIGRAVITY,DEVIN,HERMES}_KEY` dedicadas +
  `OPENROUTER_API_KEY` legado (=TIER1_KEY_1) + `WEBHOOK_OPENROUTER_SECRET`.
- **Configuracao GCP/OAuth:** `GCP_PROJECT_ID`, `GCP_PROJECT_NUMBER`,
  `GOOGLE_CLOUD_PROJECT_NUMBER`, `GCP_ACCOUNT_EMAIL`,
  `GOOGLE_OAUTH_CLIENT_ID`, `GOOGLE_OAUTH_CLIENT_SECRET` em HKCU+HKLM.
- **Correcao de teste:** `tests/test_openrouter_pools.py` fixture
  `mock_env_pools` isolada do Registro real e de vars `OPENROUTER_*`
  excedentes no `os.environ` (o provisionamento tornou o teste dependente
  de ambiente); nenhuma asserção enfraquecida.
- **Documentacao:** `CLAUDE.md` secao de credenciais reescrita com as
  contagens reais; `scripts/ops/Set-OpenRouterKeyPools.ps1` cabecalho
  atualizado; novo `docs/POOLS-DE-CHAVES.md` consolidado com fingerprints
  sha8 por pool e resultado de validacao live.
- **Registro de engines:** `gemini-key-pool` e `openrouter-key-pool`
  adicionados a `data/engine_capabilities.json` (aditivo).

## Incidente e correcao

`OPENROUTER_TIER1_KEY_2` da provisao original (TIER1b) retornou
`HTTP 401 {"error":"User not found."}` em `/api/v1/auth/key` - invalida no
provedor. Removida do Registro; indices renumerados para
`TIER1_KEY_1..4` contiguos. As 4 restantes validadas HTTP 200.

## Reconciliacao de ancoras

50 registros vigentes ancorados nos caminhos tocados receberam
`revisoes_de_ancora` individual com parecer de revisao aditiva.
