---
id: registro-2026-12-16-padrao-ouro-quatro-limites
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: workbuddy@deepseek-v4.1-flash
criado_em: 2026-12-16T15:32:00-03:00
atualizado_em: 2026-12-16T15:32:00-03:00
classes:
- interno
- medido
verificado:
- 22_testes_focados_verdes_zero_warnings
- gate_cwv_verde_com_perfil_measure_9226_e_zero_warnings
- tbt_0_ms_certificado_por_lighthouse_cdp_em_build_de_producao
- rust_core_compilado_e_importavel_no_venv_com_quatro_testes_verdes
- barramento_persistente_em_17042_com_governanca_e_lancedb_aquecido
- ruff_format_limpo_e_json_do_manifesto_valido_2_3_0
nao_verificado: carga externa real de producao nos Tier 0 e Tier 1; o escalonamento da subida foi medido contra upstream local, nao contra um servico externo
caminhos:
- httpmesh/bridge.py
- httpmesh/lancedb_store.py
- data/governance_operators.json
- tests/test_httpmesh_bridge.py
- scripts/ops/invoke_lighthouse_production_audit.ps1
- reports/cwv/latest_lighthouse_production.json
---

# 2026-12-16 — Padrão ouro nos quatro limites declarados

Os quatro limites apontados na análise anterior foram fechados por causa raiz,
não por supressão.

1. **Measure.** O perfil efêmero `:9226` foi ativado com
   `Launch-ChromeSOTA.ps1 -Perfil Measure -SemAbas`. O gate passou a reportar
   `[CDP] Active runtime connection on 9226`, sem fallback para `:9223`.
2. **TBT.** O script `invoke_lighthouse_production_audit.ps1` falhava sob
   `Set-StrictMode -Version Latest` ao chamar `.Count` num escalar
   (`$candidateChromePaths`). Corrigido para `@($candidateChromePaths).Count`.
   Com o script funcional, o artefato foi regenerado em build de produção com
   Chrome isolado via CDP `:9230`: TBT 0 ms, LCP 319,96 ms, TTFB 136,18 ms,
   CLS 0,0019, score 0,99, fingerprint atual. O gate CWV fechou com zero erros
   e zero warnings.
3. **Rust.** `scripts/build-nexus-core-rust.ps1` compilou o crate com
   `--release --features python` apontando para o `.venv` e instalou o `.pyd`
   em `site-packages`. `RUST_CORE_AVAILABLE=True`;
   `tests/test_arbitrator.py` 4/4 verdes, sem skips.
4. **Barramento, subida, descida e semáforo.** O backend foi recarregado em
   `127.0.0.1:17042` — a porta 3000 continua sendo o frontend Next.js.
   `GovernanceStore.warmup()` abre a tabela no startup junto com os pools;
   `/governance/ascend` aceita `destino` e realmente escala o sinal comprimido
   pelo gateway, com `Idempotency-Key` derivada do próprio sinal;
   `/governance/descend` aplica `concorrencia` com `asyncio.Semaphore` e
   declara a concorrência efetiva na resposta.

Medição no barramento persistente, com upstream local de 20 ms:

| Operação | Resultado |
|---|---|
| Ascend com destino | 145,3 ms → 47,7 ms → 41,6 ms; `httpx+lancedb`, 202 no destino |
| Descend 3 alvos, conc 3 | 68,5 ms, 3/3, `httpx` |
| Descend 140 alvos, conc 50 | 314,2 ms, 140/140, `aiohttp-failover+httpx` |
| Descend 140 alvos, conc 5 | 917,3 ms, 140/140, `httpx` |
| Gateway | 286 observações, 233 `httpx` + 53 `aiohttp`, p50 31,4 ms, 0% erros |

Assinatura: DeepSeek V4.1 Flash [Tier 1b] -- modelo=deepseek-v4.1-flash
condutor=workbuddy sessao=39033832-a8b1-45e3-ba67-dbd9b18eb749
