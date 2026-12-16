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
revisoes_de_ancora:
- registro: auditoria-cwv-lighthouse-2026-09-01
  caminhos:
  - scripts/ops/invoke_lighthouse_production_audit.ps1
  parecer: 'Compatibilidade com Set-StrictMode -Version Latest: contagem de candidatos a Chrome passou a usar @(...).Count. Nenhuma etapa do coletor, fingerprint ou criterio de certificacao TBT foi alterada.'
- registro: handoff-2026-09-08-contraste-fechado-e-o-gatilho-do-lighthouse
  caminhos:
  - reports/cwv/latest_lighthouse_production.json
  parecer: 'Artefato regenerado em 2026-12-16 por build de producao e CDP isolado, com TBT 0 ms e fingerprint atual. O achado historico sobre o gatilho do Lighthouse permanece valido: o mecanismo de validacao nao mudou, apenas o conteudo expirado foi renovado.'
- registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
  caminhos:
  - reports/cwv/latest_lighthouse_production.json
  parecer: 'Renovacao do artefato de certificacao pelo mesmo coletor e mesma cadeia de validacao. Lint e aceite de CVE registrados na epoca nao dependem do conteudo do artefato.'
- registro: registro-2026-09-04-lighthouse-certificado-e-o-certificado-que-nao-viajava
  caminhos:
  - reports/cwv/latest_lighthouse_production.json
  parecer: 'O certificado agora viaja: artefato novo com fingerprint do frontend atual, TBT 0 ms e score 0,99. A regra historica de que artefato desatualizado nao certifica foi preservada e aplicada.'
- registro: registro-2026-09-07-certificacao-tbt-e-zero-warnings-cwv
  caminhos:
  - reports/cwv/latest_lighthouse_production.json
  - scripts/ops/invoke_lighthouse_production_audit.ps1
  parecer: 'Estado zero warnings recuperado em 2026-12-16: perfil Measure ativo em 9226, TBT certificado em build de producao via CDP isolado e script ajustado apenas para StrictMode. Criterios de aprovacao intactos.'
- registro: registro-2026-09-07-promocao-do-duo-gemini-na-faixa-gratuita
  caminhos:
  - scripts/ops/invoke_lighthouse_production_audit.ps1
  parecer: 'Mudanca mecanica de compatibilidade do script; promocao de modelos e respectiva evidencia permanecem intactas.'
- registro: registro-2026-09-08-auditoria-de-tipagem-e-recorte-do-fingerprint
  caminhos:
  - reports/cwv/latest_lighthouse_production.json
  parecer: 'Recorte do fingerprint continua o mesmo; o artefato novo foi gerado com o recorte vigente e por isso o gate aprovou sem excecoes.'
- registro: registro-2026-09-08-contraste-icmev-chipev-executado
  caminhos:
  - reports/cwv/latest_lighthouse_production.json
  parecer: 'Renovacao de artefato de CWV, sem relacao com o contraste ICM-e-ICM-Pev executado. Nenhum resultado daquela auditoria foi reescrito.'
- registro: registro-2026-09-09-o-arquivo-gerado-que-expirava-o-certificado
  caminhos:
  - reports/cwv/latest_lighthouse_production.json
  parecer: 'Exatamente o caso tratado naquele registro: o arquivo gerado expirara com a mudanca do frontend. A correcao foi regerar o artefato, nao afrouxar o gate.'
- registro: registro-2026-09-19-warning-sem-backtracking
  caminhos:
  - reports/cwv/latest_lighthouse_production.json
  parecer: 'Warnings eliminados pela causa raiz medida: perfil Measure ativo e TBT certificado. Nenhum warning foi suprimido por backtracking.'
- registro: 2026-09-22-auditoria-frontend-4-itens
  caminhos:
  - reports/cwv/latest_lighthouse_production.json
  parecer: 'Quatro itens de frontend da auditoria permanecem como registrados; o artefato novo apenas descreve o estado atual do mesmo frontend.'
- registro: registro-2026-12-16-arbitragem-do-limiar-de-transbordo
  caminhos:
  - data/governance_operators.json
  parecer: 'Bloco de arbitragem do limiar 40 preservado integralmente. A versao 2.3.0 acrescenta a frente gold sem alterar limiares, numeros ou decisao anterior.'
- registro: registro-2026-12-16-backend-honesto-e-assinatura-do-manifesto
  caminhos:
  - data/governance_operators.json
  - httpmesh/bridge.py
  - tests/test_httpmesh_bridge.py
  parecer: 'Backend honesto continua agregando os backends reais. Subida passou a incluir backend do destino quando ha escalonamento; testes anteriores seguem verdes e tres novos cobrem as adicoes.'
- registro: registro-2026-12-16-barramento-autopoietico-e-revisao-de-ancoras
  caminhos:
  - httpmesh/bridge.py
  parecer: 'Rotas, contrato publico e retroalimentacao no LanceDB preservados. Warmup, destino opcional na subida e semaphore na descida sao aditivos; nenhum handler preexistente foi alterado.'
- registro: registro-2026-12-16-comentario-de-backend-coerente
  caminhos:
  - data/governance_operators.json
  - httpmesh/bridge.py
  parecer: 'Comentario coerente com o default 40 mantido. O campo concorrencia antes apenas aceito passou a ser aplicado; a medicao historica anterior a arbitragem segue rotulada como tal.'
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
