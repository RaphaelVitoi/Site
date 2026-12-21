---

id: registro-2026-11-18-disjuntor-404-e-modelos-free-openrouter
tipo: registro
escopo:
  "Site -- Disjuntor HTTP 404, troca de modelos :free OpenRouter e reconciliacao
  de 4 avisos SUSPEITO"
ecossistema: nexus-sota
autor: "Gemini 4 Hydrogen <noreply@google.com>"
criado_em: "2026-11-18T08:22:00-03:00"
atualizado_em: "2026-11-18T08:22:00-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - registro
  - llm
  - roteamento
caminhos:
  - core/config.py
  - core/subagents_mesh.py
  - data/routing_map.json
  - data/system_config.json
  - engine/llm_api.py
  - llm/free_router.py
  - llm/orchestrator.py
  - llm/providers.py
  - llm/routing.py
  - reports/HANDOFF-2026-09-02-curadoria-mcp-quarentena-e-roteamento-lazy.md
  - reports/HANDOFF-2026-10-20-elevacao-tier1-argon-haiku55-e-reconciliacao.md
  - reports/REGISTRO-2026-09-24-blindagem-ascii-e-harmonizacao-scripts.md
  - reports/REGISTRO-2026-10-20-elevacao-tier1-gemini-argon-claude-5-5-e-gpt-6-0.md
  - reports/REGISTRO-2026-11-18-disjuntor-404-e-modelos-free-openrouter.md
  - tests/test_mesh_integrations.py
  - tests/test_openrouter_pools.py
  - tests/test_task_routing.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: "3.15.3"
  so: Windows
  condutor: "Gemini 4 Hydrogen"
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-11-18
verificado:
  - "ruff format, ruff check e pyright aprovados (0 erros, 0 warnings) nos 9
    arquivos Python modificados"
  - "pytest tests/test_openrouter_pools.py tests/test_task_routing.py
    tests/test_routing_policy.py aprovado (74/74 em 0.70s)"
  - "Smoke test ao vivo OpenRouter aprovado (6/6 modelos :free com HTTP 200 e
    call_llm_api @chico end-to-end OK)"
  - "4 avisos SUSPEITO reconciliados com SHAs reais de nascimento (git log
    --diff-filter=A -m)"
nao_verificado:
  - "suite_verde.py e cwv_gate.ps1 serao executados integralmente pelo hook
    .husky/pre-commit no ato do commit"
referencias_nao_resolviveis:
  - core/subagents_mesh.py
  - engine/llm_api.py
  - llm/free_router.py
  - llm/orchestrator.py
  - llm/providers.py
  - llm/routing.py
  - tests/test_openrouter_pools.py
  - tests/test_task_routing.py
---

# REGISTRO -- Disjuntor HTTP 404, Modelos :free Ativos OpenRouter e Reconciliacao

Registro formal das melhorias de roteamento OpenRouter e reconciliacao historica
em 2026-11-18.

## Alteracoes Consolidadas

- `llm/providers.py`: cooldown imediato da rota em `HTTP 404` /
  `no longer available` (sem queimar 5 chaves).
- `llm/routing.py` e `engine/llm_api.py`: resolucao explicita de `:free` para
  `openrouter` antes das heuristicas locais (`gemma`/`ling`).
- `data/system_config.json`, `data/routing_map.json`, `core/config.py`,
  `core/subagents_mesh.py`, `llm/free_router.py`, `llm/orchestrator.py`:
  substituicao dos 4 `:free` descontinuados pelos 6 modelos `:free` validados ao
  vivo.
- `tests/test_openrouter_pools.py` e `tests/test_task_routing.py`: cobertura de
  regressao para HTTP 404 e prefixos ativos.
- Reconciliacao de 4 avisos `SUSPEITO` em registros historicos com SHAs reais de
  nascimento.
