---
id: registro-2026-12-16-comentario-de-backend-coerente
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: workbuddy@deepseek-v4.1-flash
criado_em: 2026-12-16T15:05:00-03:00
atualizado_em: 2026-12-16T15:05:00-03:00
classes:
- interno
verificado:
- json_do_manifesto_valido
- ruff_format_check_limpo
- 19_testes_focados_verdes_no_commit_anterior
nao_verificado: nenhuma mudanca de comportamento — apenas comentario e rotulo de medicao historica
caminhos:
- httpmesh/bridge.py
- data/governance_operators.json
---

# 2026-12-16 — Comentário de backend coerente

A arbitragem do limiar mudou o default de `0` para `40`. Dois textos
continuavam descrevendo o default antigo:

- `httpmesh/bridge.py`: o comentário sobre observabilidade dizia que rotular
  sempre como `aiohttp-failover` esconderia o HTTPX "quando o limiar está
  desligado (default 0)". Agora diz que o HTTPX é titular **abaixo** de 40 e o
  transbordo acontece **acima** dele.
- `data/governance_operators.json`: a medição de 60 alvos com `httpx:60` passou
  a se chamar `descida_com_limiar_desligado` e declarar que é anterior à
  arbitragem. Os números originais foram preservados — registro histórico não
  se reescreve.

Nenhuma linha executável mudou. Assinatura: DeepSeek V4.1 Flash [Tier 1b] --
modelo=deepseek-v4.1-flash condutor=workbuddy
sessao=39033832-a8b1-45e3-ba67-dbd9b18eb749
