---
id: relatorio-2026-12-22-sota-cockpit-fleuma-v39
tipo: relatorio
escopo:
  Envelope SOTA da sessao 2026-12-22 -- pulso fluido da Equipe Fleuma (V39),
  pool multi-projeto/conta unica e evolucao do painel de credenciais do SOTA
  Agentic Cockpit (nano + promptly).
ecossistema: nexus-sota
autor: Tinsel Alpha Free <noreply@opencode.ai>
criado_em: "2026-12-22T22:55:00-03:00"
atualizado_em: "2026-12-22T22:55:00-03:00"
commit: HEAD
classes:
  - interno
  - medido
  - governanca
caminhos:
  - engine/fleuma_pulse.py
  - llm/client.py
  - llm/key_pool.py
  - tests/test_fleuma_fluido.py
  - tests/test_unified_key_pool_and_client.py
  - C:/Users/rapha/.gemini/extensions/sota-chrome-cockpit/python-backend/sota_key_health.py
  - C:/Users/rapha/.gemini/extensions/sota-chrome-cockpit/python-backend/orchestrator-ui/keys.js
verificado:
  - "Pulso fluido vivo: 2 chamadas HTTP no fork, SUCESSO em 7,52-7,54 s, P0 = 31.913 chars, sticky a35fb5d8 nas duas fases, finish STOP."
  - "Cache implicito: 82,0% (8.849/10.789) em chamadas identicas; 0,0% quando contents[0] muda, mesmo com generationConfig bit-a-bit identico -- responseSchema refutado."
  - "Pool: multi-projeto por GEMINI_PROJECT_MAP, conta OpenRouter unica, 400 API_KEY_INVALID seletivo, cooldown de conta em 402/429, promocao simetrica Gemini e spillover OpenRouter T1-T4."
  - "Cockpit: backend reiniciado 2x sem anomalia (ultimo pid 21956, listener 3 s, stderr vazio); categorias N:M com exclusividade de tier (0 chaves em 2 tiers); cota OpenRouter de conta (50; 32 vivas, 0 revogadas)."
  - "Gate C do Site: ruff limpo; focados 60/60; suite completa 1988 passed, 119 skipped, 0 failed (481,09 s); record_gate APROVADO."
  - "Auditoria OpenRouter (GET /api/v1/key, zero inferencia): 32/32 chaves HTTP 200, free tier, limit_remaining=None."
nao_verificado:
  - "Integracao completa do cockpit nano+promptly nesta janela: o painel de credenciais foi evolvido, mas o restante do sistema agentico do cockpit nao foi auditado nesta sessao."
  - "As 4 chaves de gemini2-491810 continuam fora do ambiente/Registro/.env/registry; sem elas nao ha mapa de projeto a registrar."
  - "O flake test_avaliar_impacto_sessao_le_artefatos_reais e instavel sob carga (1 falha, 2 passes)."
revisoes_de_ancora:
  - registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
    caminhos: [api/v1/server.py]
    parecer: callback Chrysalis nao chama exception() em task cancelada. Contrato publico preservado; registro mantido valido.
  - registro: handoff-2026-09-08-forense-fechada-e-o-sentinela-em-vigilia
    caminhos: [tests/test_sentinela_delecoes.py]
    parecer: leitor do JSONL do sentinela tolera BOM. Contrato publico preservado; registro mantido valido.
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos: [api/v1/server.py]
    parecer: callback Chrysalis nao chama exception() em task cancelada. Contrato publico preservado; registro mantido valido.
  - registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
    caminhos: [api/v1/server.py]
    parecer: callback Chrysalis nao chama exception() em task cancelada. Contrato publico preservado; registro mantido valido.
  - registro: handoff-2026-12-17-fleuma-casa-nod-e-pulso
    caminhos: [engine/fleuma_pulse.py, llm/client.py, tests/test_fleuma_bridge.py, tests/test_fleuma_pulse.py, tests/test_unified_key_pool_and_client.py]
    parecer: evolucao V39 do pulso fluido e do pool multi-projeto; testes atualizados para o pulso fluido e o pool multi-projeto. Contrato publico preservado; registro mantido valido.
  - registro: handoff-2026-12-18-fleuma-pulso-real-e-cascata
    caminhos: [llm/client.py, tests/test_fleuma_bridge.py, tests/test_unified_key_pool_and_client.py]
    parecer: evolucao V39 do pulso fluido e do pool multi-projeto; testes atualizados para o pulso fluido e o pool multi-projeto. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil
    caminhos: [api/v1/server.py]
    parecer: callback Chrysalis nao chama exception() em task cancelada. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-09-08-forense-das-delecoes-e-o-sentinela
    caminhos: [tests/test_sentinela_delecoes.py]
    parecer: leitor do JSONL do sentinela tolera BOM. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-09-09-o-guard-media-o-interpretador-e-nao-o-sistema
    caminhos: [tests/test_sentinela_delecoes.py]
    parecer: leitor do JSONL do sentinela tolera BOM. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
    caminhos: [api/v1/server.py]
    parecer: callback Chrysalis nao chama exception() em task cancelada. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
    caminhos: [api/v1/server.py]
    parecer: callback Chrysalis nao chama exception() em task cancelada. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
    caminhos: [api/v1/server.py]
    parecer: callback Chrysalis nao chama exception() em task cancelada. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-10-13-conclusao-4-trilhas-calibracao-rust-warmup-strata
    caminhos: [api/v1/server.py]
    parecer: callback Chrysalis nao chama exception() em task cancelada. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos: [api/v1/server.py]
    parecer: callback Chrysalis nao chama exception() em task cancelada. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-11-17-auditoria-fortificacao-backend-5-fases
    caminhos: [api/v1/server.py]
    parecer: callback Chrysalis nao chama exception() em task cancelada. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-12-13-ondas-0-3-pmev-tier15-orca
    caminhos: [api/v1/server.py]
    parecer: callback Chrysalis nao chama exception() em task cancelada. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-12-16-barramento-autopoietico-e-revisao-de-ancoras
    caminhos: [api/v1/server.py]
    parecer: callback Chrysalis nao chama exception() em task cancelada. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-12-16-integracao-total-dois-repositorios
    caminhos: [llm/client.py, llm/key_pool.py]
    parecer: evolucao V39 do pulso fluido e do pool multi-projeto. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-12-16-reconciliacao-ancoras-fleuma
    caminhos: [llm/client.py, llm/key_pool.py, tests/test_unified_key_pool_and_client.py]
    parecer: evolucao V39 do pulso fluido e do pool multi-projeto; testes atualizados para o pulso fluido e o pool multi-projeto. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-12-17-fleuma-casa-nod-e-pulso
    caminhos: [engine/fleuma_pulse.py, llm/client.py, tests/test_fleuma_bridge.py, tests/test_fleuma_pulse.py, tests/test_unified_key_pool_and_client.py]
    parecer: evolucao V39 do pulso fluido e do pool multi-projeto; testes atualizados para o pulso fluido e o pool multi-projeto. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-12-17-retomada-fleuma-e-arbitragem-orca
    caminhos: [llm/client.py]
    parecer: evolucao V39 do pulso fluido e do pool multi-projeto. Contrato publico preservado; registro mantido valido.
  - registro: registro-2026-12-19-pulso-fleuma-smoke
    caminhos: [engine/fleuma_pulse.py]
    parecer: evolucao V39 do pulso fluido e do pool multi-projeto. Contrato publico preservado; registro mantido valido.
pendencias:
  - id: pend-2026-12-22-publicar-sujo
    o_que: Publicar o conjunto pendente do Site com record_gate verde.
    dono: Tier 0
  - id: pend-2026-12-22-medio-experimento
    o_que: Rodada limpa em MEDIUM e decisao sobre manter MEDIUM nos 6 papeis.
    dono: Tier 0
pendencias_resolvidas: []
---

# SOTA Agentic Cockpit + Fleuma V39 -- relatorio oficial (2026-12-22)

## 1. Sumario executivo

A sessao fechou tres frentes com medicao viva: o pulso fluido da Equipe Fleuma
(V39), o pool de credenciais multi-projeto/conta unica e o painel de credenciais
do SOTA Agentic Cockpit. O resultado estrutural e a reducao do pulso de 6 para 2
chamadas HTTP (1 na via seca) com barreira fisica deterministica, e a
reconciliacao do estado de credenciais com uma unica verdade por dominio de
cota.

## 2. Arquitetura tecnica

### 2.1 Pulso fluido (Sistole -> Barreira -> Diastole)

- **Ancora P0 imutavel** em `systemInstruction`: canone das 6 lentes + Target
  Lock em ordem lexicografica. Nenhum campo volatil (objetivo, prova, orcamento,
  timestamp) entra no prefixo.
- **Sistole**: uma chamada JSON com V1 Phlegma, V2 Scintilla, V3 Acies, V4
  Cauter e V6 candidata, sob `SCHEMA_PHLEGMA_UNIFICADO`, `maxOutputTokens`
  constante e `thinkingLevel` constante.
- **Barreira fisica local (0 LLM)**: Target Lock, aplicacao atomica, AST de
  assinaturas, guarda anti-enfraquecimento de testes e prova por `argv`.
- **Diastole**: via seca deterministica (0 chamadas) ou bifurcacao limpa a
  partir de P0 (1 chamada), sem historico nem `thoughtSignature` do Cauter
  ("quem corta nao pontua").
- **Reparo**: continuacao multi-turn da Sistole com `thoughtSignature`, apenas
  no Gemini; em aborto/rollback o fechamento e deterministico.

### 2.2 Pool de credenciais

- `project_id` por chave: mapa `GEMINI_PROJECT_MAP` (variavel ou `sha8:<hex>`)
  com fallback ao projeto default; conta OpenRouter unica em
  `openrouter:default`.
- Circuit breaker por chave/modelo/projeto: 401/403 e 400 `API_KEY_INVALID`
  revogam; 402 bloqueia 1800 s; 429 bloqueia chave e modelo (60 s; 45 s no
  Decision) e, quando e cota de projeto/conta, o dominio inteiro.
- Promocao simetrica Gemini (flash-lite <-> decision <-> fallback) e spillover
  OpenRouter T1-T4, com dedicadas fora do automatico.

### 2.3 Painel de credenciais (cockpit)

- Backend `sota_key_health.py` serve `/api/voice/keys`; front `keys.js/.css` em
  `orchestrator-ui`, servidos pelo orquestrador em `127.0.0.1:9333`.
- Modelo N:M: `categorias: list[str]` derivadas de todos os pools/variaveis do
  `sha8`, com exclusividade entre tiers OpenRouter.
- `dominio` de cota por chave (projeto GCP, conta OpenRouter, Ollama); estados
  `revogada` (vazada/excluida) separado de `suspeita` (transitoria); cota
  OpenRouter no nivel da conta, nunca multiplicada por chave.

## 3. Protocolo de handoff

1. **Antes de editar**: `git status --short` e `git diff HEAD --stat`; preservar
   as correcoes V39 ja aplicadas.
2. **Fleuma**: pulso fluido e o default (`run_pulse(mode="fluid")`); o legado
   (`mode="legacy"`) existe para os testes de 6 nos. `record_gate.py` antes de
   publicar; `git commit/push` so com ordem do Tier 0.
3. **Cockpit**: caminho vivo e
   `~/.gemini/extensions/sota-chrome-cockpit/python-backend/` (fora do git);
   editar ali, validar com `py_compile` + `node --check`, e reiniciar o
   orquestrador para o backend vigorar (o front e estatico, recarrega sozinho).
4. **Credenciais**: nunca imprimir segredo; so `sha8` e sufixo mascarado. Nao
   alterar HKCU/HKLM/.env sem ordem.

## 4. Marcos

- V39 do pulso fluido: Sistole/Diastole, P0, prefix-forking, fechamento
  deterministico.
- Correcao do `sticky_key` (duplo hash de sha8) e unificacao de schema/teto.
- Pool multi-projeto, conta OpenRouter unica e revogacao seletiva de 400.
- Painel do cockpit com categorias N:M, dominio de cota e KPIs por escopo.
- Gate C verde do Site e `record_gate` APROVADO.

## 5. Desafios

- O cache na troca de fase nao se materializou (0%) apesar de P0 identico; a
  hipotese aberta e o prefixo de `contents[0]`.
- Dois processos do orquestrador no boot (launcher WMI) exigiam parada de ambos.
- O flake do avaliador de impacto sob carga.
- A fronteira entre o que e "ativo" e o que e "integrado" nas chaves.

## 6. Aprendizados

- Medir o que o transporte faz antes de culpar o mensageiro: o truncamento vinha
  do orcamento de tokens (CoT incluso) e do proprio pulso, nao do aiohttp.
- Cache implicito e oportunista: chamadas identicas o provam; variacao de turno
  o anula.
- Saude local do pool nao e quota do servidor; projeto compartilhado nao se fura
  rotacionando chave.
- Nomenclatura e organizacao: o mesmo conjunto rotativo pode ser lido por pools
  ou por aneis operacionais, desde que os totais nao somem duas vezes.
