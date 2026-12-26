---
name: exa-search-engine
description: "Runbook Exa MCP (mcp.exa.ai) e ExaClient: busca semantica, advanced search, web fetch e Exa Agent."
metadata:
  hermes:
    tags: ['exa', 'search', 'engine', 'web']
    category: research
    related_skills: ['data-analyst-sota']
triggers:
  - user
---

# Exa MCP — Busca Semântica, Fetch & Agent

- **MCP remoto (SSE):** `https://mcp.exa.ai/mcp?tools=web_search_exa,web_fetch_exa,web_search_advanced_exa,agent_run`
- **API REST:** `https://api.exa.ai` · **Rate limit:** `10 QPS` · **Team:** `Raphael Vitoi's Personal` (`cmsxf2xch006ejw04uvohyrb8`)
- **Módulo / Sync:** [`engine/exa_bridge.py`](../../../engine/exa_bridge.py) · [`scripts/ops/sync_exa_report.py`](../../../scripts/ops/sync_exa_report.py) → `reports/integrations/EXA_REPORT.md`
- **Segurança:** `EXA_API_KEY` somente em `HKCU:\Environment\EXA_API_KEY` (nunca versionada). Headers SSE obrigatórios: `Accept: application/json, text/event-stream` e `x-api-key: ${EXA_API_KEY}`.

## 1. Ferramentas Canônicas

| Tool | Uso |
| :--- | :--- |
| `web_search_exa` | Busca neural semântica em linguagem natural (retorna texto limpo + destaques). |
| `web_search_advanced_exa` | Controle por `includeDomains`/`excludeDomains`, `category` (`pdf`, `news`, `people`, `github`), datas, sumário. |
| `web_fetch_exa` | Extração de URLs em Markdown limpo (sem boilerplate HTML). |
| `agent_run` | Pesquisa autônoma multi-etapa com `output_schema` JSON e limite de custo (`max_cost_dollars`). |

## 2. Ponte Python (`ExaClient`)

```python
from engine.exa_bridge import ExaClient

client = ExaClient()

# 1. Busca semântica natural
res = client.search(query="Calculo de ICM em torneios PKO", num_results=3)

# 2. Busca avançada em PDFs/arXiv
adv = client.search_advanced(
    query="Game Theory Equilibrium Multiway Push Fold Algorithms",
    category="pdf",
    include_domains=["arxiv.org"],
    num_results=5,
    enable_summary=True,
    enable_highlights=True,
)

# 3. Extração limpa
pages = client.fetch(urls=["https://arxiv.org/abs/2105.00000"], max_characters=4000)

# 4. Exa Agent com schema e polling
run = client.run_agent(
    query="Mapear pesquisadores focados em IA para Teoria dos Jogos e Poker",
    effort="medium",
    output_schema={
        "type": "object",
        "properties": {"entities": {"type": "array", "items": {"type": "object"}}},
        "required": ["entities"],
    },
    max_cost_dollars=1.0,
)
done = client.poll_agent_run(run.run_id, poll_interval=4.0)
print(done.structured_output)
```

Sync relatório: `python scripts/ops/sync_exa_report.py --write`.
