---
id: registro-2026-12-16-arbitragem-do-limiar-de-transbordo
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: workbuddy@deepseek-v4.1-flash
criado_em: 2026-12-16T14:55:00-03:00
atualizado_em: 2026-12-16T14:55:00-03:00
classes:
- interno
- medido
verificado:
- 19_testes_focados_verdes_zero_warnings
- ruff_format_check_limpo_nos_tres_arquivos_de_codigo
- json_do_manifesto_valido_versao_2_2_0
- medicao_de_limiares_0_40_70_90_em_concorrencia_40_90_140
- regressao_cobrindo_execucao_fora_de__inflight_lock
nao_verificado: producao com carga externa real — a medicao usa upstream local
  com 20 ms de latencia e 3x concorrencia em chamadas por rodada
caminhos:
- httpmesh/config.py
- httpmesh/clients.py
- tests/test_httpmesh_failover_seguro.py
- data/governance_operators.json
revisoes_de_ancora:
- registro: registro-2026-12-16-backend-honesto-e-assinatura-do-manifesto
  caminhos:
  - data/governance_operators.json
  parecer: 'Atualizacao aditiva do manifesto de componentes: versao 2.2.0, gatilho de concorrencia com default 40 arbitrado em carga e novo bloco de medicao. A correcao anterior de assinatura e de backend honesto permanece intacta; nenhum papel de operador, contrato publico ou relacao com o indice canonico foi alterado.'
---

# 2026-12-16 — Arbitragem do limiar de transbordo

O Tier 0 ratificou a arquitetura: HTTPX é o mensageiro titular; aiohttp é a
escolha de última instância para altíssima concorrência e failover; a sessão
aiohttp nasce no startup do `web.Application`; e mutações sem `Idempotency-Key`
não repetem. Faltava ligar o gatilho de concorrência por default.

## O bug encontrado na arbitragem

A primeira medição com limiar ligado era **pior** que sem ele: em 140
concorrentes, `limiar=40` dava 1989 ms e p50 582 ms contra 1125 ms e p50 321 ms
com `limiar=0`. A causa não era o limiar — era a chamada aiohttp executando
**dentro** de `_inflight_lock`. Todos os transbordos ficavam serializados no
mesmo lock que protegia o contador, trocando um gargalo por outro.

A correção decide `transbordar` sob lock e executa `_aiohttp_call` fora dele:

```python
if limite > 0:
    async with self._inflight_lock:
        transbordar = self._inflight >= limite
        if not transbordar:
            self._inflight += 1
else:
    transbordar = False
    self._inflight += 1

if transbordar:
    resp = await self._aiohttp_call(metodo, alvo, json=json, params=params)
    self.metrics.observe(resp.latencia_ms, "aiohttp-failover", erro=not resp.ok)
    return resp
```

O contador não é incrementado no ramo de transbordo, portanto não há decremento
a fazer — o `finally` só decrementa quem passou pelo HTTPX.

## Medição após a correção

Upstream `aiohttp.web` local com 20 ms, 3× concorrência em chamadas por rodada:

| Concorrência | Limiar | Total | p50 | p95 | p99 | Backends |
|---|---:|---:|---:|---:|---:|---|
| 40 | 0 | 571,6 ms | 111,0 | 349,6 | 405,2 | 120 httpx |
| 40 | 40 | 485,5 ms | 87,6 | 364,2 | 382,0 | 120 httpx |
| 90 | 0 | 468,6 ms | 139,7 | 189,7 | 195,8 | 270 httpx |
| 90 | 40 | 339,9 ms | 60,3 | 183,2 | 228,0 | 84 httpx + 186 aiohttp |
| 140 | 0 | 1545,0 ms | 499,9 | 719,2 | 738,0 | 420 httpx |
| 140 | 40 | 597,4 ms | 49,8 | 199,4 | 586,3 | 60 httpx + 360 aiohttp |

Zero erros em todas as rodadas. Em 40 concorrentes o limiar não dispara: a
carga normal continua inteiramente no HTTPX, como manda a arquitetura. Em 90
concorrentes o total cai 27% e o p50 57%; em 140, o total cai 61% e o p50 90%.
Limiares 70 e 90 em 140 concorrentes tiveram total equivalente (~597 ms), mas
p50 65/87 ms e p95 226/255 ms — piores que os 50/199 ms do limiar 40.

**Decisão:** `httpx_inflight_threshold=40` passa a ser o default. Aos 40
in-flight o pool do HTTPX (100 conexões) ainda tem folga: o transbordo ocorre
antes do `PoolTimeout`, não depois dele.

## Contrato fixado

`tests/test_httpmesh_failover_seguro.py::test_transbordo_nao_serializa_no_lock`
abre cinco transbordos simultâneos com a chamada aiohttp bloqueada. Se a chamada
voltar para dentro do lock, apenas uma entra e o teste falha por timeout. Os
seis casos do módulo passaram, junto com os 13 de bridge e governança: 19
verdes, zero warnings.

Assinatura: DeepSeek V4.1 Flash [Tier 1b] -- modelo=deepseek-v4.1-flash
condutor=workbuddy sessao=39033832-a8b1-45e3-ba67-dbd9b18eb749
