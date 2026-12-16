---
id: registro-2026-12-16-backend-honesto-e-assinatura-do-manifesto
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: workbuddy@deepseek-v4.1-flash
criado_em: 2026-12-16T14:05:00-03:00
atualizado_em: 2026-12-16T14:05:00-03:00
classes:
- interno
- medido
verificado:
- 18_testes_do_modulo_verdes
- ruff_format_limpo
- json_do_manifesto_valido
- medicao_pos_integracao_com_80_chamadas_e_limiar_5
nao_verificado: producao com carga real e limiar de transbordo calibrado
caminhos:
- httpmesh/bridge.py
- data/governance_operators.json
- tests/test_httpmesh_bridge.py
revisoes_de_ancora:
- registro: registro-2026-12-16-barramento-autopoietico-e-revisao-de-ancoras
  caminhos:
  - httpmesh/bridge.py
  parecer: 'O campo backend da descida deixou de ser rotulo fixo aiohttp-failover e passou a agregar os backends reais devolvidos pelo gateway (httpx, httpx-retry, aiohttp-failover). A ponte aditiva, as rotas e o loop de retroalimentacao no LanceDB permanecem identicos; apenas a observabilidade foi corrigida. O achado historico sobre o barramento segue valido.'
---

# 2026-12-16 — Backend honesto e assinatura do manifesto

Dois achados da análise do ecossistema atualizado:

1. `httpmesh/bridge.py` devolvia `"backend": "aiohttp-failover"` de forma
   fixa na descida. A medição com `httpx_inflight_threshold=0` (default)
   registrou `httpx:60` no gateway — o payload não descrevia o que aconteceu.
   Agora o campo agrega os backends reais das respostas.
2. `data/governance_operators.json` declarava `modelo=hy4-flash`. A telemetria
   da sessão (`39033832-...`) registra `deepseek-v4.1-flash-sg` desde 11:20;
   a assinatura foi corrigida para `deepseek-v4.1-flash`.

O manifesto também passou a registrar a medição pós-integração: subida fria
1544 ms / aquecida 3,1 ms; descida com limiar 5 em 160 chamadas produziu
121 `httpx` e 39 `aiohttp-failover`, p50 5,98 ms, p99 13,3 ms, zero erros.

O teste `test_descend_expandir_e_retroalimentar` foi fortalecido: passou a
exigir que o backend retornado corresponda ao backend simulado do gateway.

Assinatura: DeepSeek V4.1 Flash [Tier 1b] -- modelo=deepseek-v4.1-flash
condutor=workbuddy sessao=39033832-a8b1-45e3-ba67-dbd9b18eb749
