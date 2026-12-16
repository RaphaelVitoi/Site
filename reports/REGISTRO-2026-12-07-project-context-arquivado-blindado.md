---
id: registro-2026-12-07-project-context-arquivado-blindado
tipo: registro
escopo:
  Site -- arquivamento e blindagem de consumo do project-context congelado em
  2026-11-26 e transferência dos consumidores ativos para o CLAUDE.md vigente,
  por ordem do Tier 0
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T13:07:07-03:00"
atualizado_em: "2026-12-07T13:07:07-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - .claude/.ARQUIVE/contexto-2026-11-26/project-context.md
  - .claude/.ARQUIVE/contexto-2026-11-26/README.md
  - .claude/.ARQUIVE/SUPERSEDED.md
  - engine/cognitive.py
  - agents/context_builder.py
  - memory_rag.py
verificado:
  - git log de .claude/project-context.md (ultimo toque 2026-11-26, 3215dcd5)
    comparado ao CLAUDE.md (rev. ate 2026-12-05)
  - grep de consumidores em *.py do Site (tres achados antes da transferencia;
    zero leituras do caminho arquivado depois)
  - Test-Path do caminho vivo False apos git mv para
    .claude/.ARQUIVE/contexto-2026-11-26/
  - pytest focado tests/test_backend_hardening.py e tests/test_agents_sota.py
    (65 passed)
  - sync_rules_ssot --verificar zero drift na raiz apos recompilacao do soul
    (14254 B)
  - casas canonicas confirmadas no disco (docs/research/pmev,
    FUNDAMENTOS_SOTA.md, llm/routing_policy.py ROTAS, nucleo_compartilhado.json)
nao_verificado:
  - suite completa e portoes reais de pre-commit (executam no commit, sob
    demanda do Tier 0)
  - COHERENCE_MANIFEST camada 3 ainda nomeia o caminho arquivado como contexto
    dos agentes (residuo de indexacao; sem edicao nesta ordem)
  - fatias de truncamento 6000/20000 chars agora cortam o CLAUDE.md (mesmo
    mecanismo; redesenho fora do escopo)
  - engine/cognitive.py sem teste dedicado localizado (cobertura indireta via
    imports dos testes focados)
revisoes_de_ancora:
  - registro: auditoria-2026-09-01-integridade-pos-fusao
    caminhos:
    - engine/cognitive.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
    caminhos:
    - memory_rag.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: auditoria-2026-12-02-documentos-canonicos
    caminhos:
    - .claude/.ARQUIVE/SUPERSEDED.md
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos:
    - memory_rag.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
    - memory_rag.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: plano-laya-integracao-s1s2-pmev-2026-09-20
    caminhos:
    - engine/cognitive.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-09-01-cache-por-mtime-e-fusao-do-project-context
    caminhos:
    - agents/context_builder.py
    - engine/cognitive.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-09-01-identidade-de-agente-na-arvore-canonica
    caminhos:
    - agents/context_builder.py
    - engine/cognitive.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
    caminhos:
    - memory_rag.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-10-10-evolucao-malha-agentica-sota-v8-gold
    caminhos:
    - agents/context_builder.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
    - memory_rag.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-11-12-review-sweeps-endurecimento-sota
    caminhos:
    - agents/context_builder.py
    - memory_rag.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
    caminhos:
    - memory_rag.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-11-15-malha-agentica-rotacao-hkcu-hklm
    caminhos:
    - agents/context_builder.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
    - memory_rag.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
    caminhos:
    - engine/cognitive.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-12-03-nexus-worker-read-only-cache-e-god-mode
    caminhos:
    - agents/context_builder.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-12-06-fase1-modularizacao-e-deps
    caminhos:
    - memory_rag.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
    - memory_rag.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
  - registro: registro-2026-12-06-nexus-orquestrador-routing-e-autonomia
    caminhos:
    - agents/context_builder.py
    parecer: "Transferencia de fonte de contexto do project-context arquivado para o CLAUDE.md vigente (blindagem por ordem do Tier 0, 2026-12-07); mesmo mecanismo de truncamento e contratos preservados; testes focados verdes (65)."
referencias_nao_resolviveis:
  - agents/context_builder.py
  - engine/cognitive.py
  - llm/routing_policy.py
  - nucleo/nucleo_compartilhado.json
---

# REGISTRO 2026-12-07 — project-context arquivado e blindado

Ordem do Tier 0 ("desleixo meu, com certeza; precisamos readequar o indexamento
de governança"): comparar o snapshot congelado com o `CLAUDE.md` vigente,
agregar o que faltar, arquivar e blindar o `project-context.md`, e transferir os
consumidores ativos para o `CLAUDE.md`.

## Comparação bloco a bloco (agregação ao CLAUDE.md = nenhuma)

| bloco do snapshot (2026-11-26)                                                  | `CLAUDE.md` vigente / casa canônica                                                                                                          | decisão                                 |
| :------------------------------------------------------------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------- |
| §1 visão, domínio, cosmovisão                                                   | `CLAUDE.md` §0 + `.claude/GOVERNANCA/COSMOVISAO.md`                                                                                          | nada agregar                            |
| §2 núcleo PMev (ΔRP, Bounty Offset, RIO `x^{2+f}`, Table Draw, Colapso de Edge) | `docs/research/pmev/` (5 specs) + raiz `FUNDAMENTOS_SOTA.md`                                                                                 | nada — governança não é spec matemática |
| §3 arquitetura e paridade full-stack                                            | código (`core/schemas.py` ↔ `frontend/src/lib/schemas.ts`, workers Rust/WASM) + `CLAUDE.md` §§0–3                                            | nada                                    |
| §4 hardware e aceleração local                                                  | `nucleo/nucleo_compartilhado.json` (substrato medido; RX 570 Vulkan)                                                                         | nada                                    |
| §5 pirâmide de 8 tiers **enumerada em prosa**; Devin/Hermes como Tier 2         | `CLAUDE.md` §0 (rev. 2026-12-05) remete ao inventário em `data/model_catalog.json` e veda enumeração em prosa; M.O. §1.5 nega tier a harness | divergente e superado — nada agregar    |
| §6.1 fontes únicas de roteamento                                                | `CLAUDE.md` §3 (tabela equivalente)                                                                                                          | nada                                    |
| §6.2 precedência LOCAL>GRATUITA>FLAT_FEE; Anthropic/OpenAI Pro ativas           | `CLAUDE.md` §3.2 — FLAT_FEE no topo (Google AI Studio Pro + Devin Desktop SWE-2); demais marcadas `cota_por_assinatura=False`                | divergente e superado — nada agregar    |
| §6.3 tabela ROTAS por classe                                                    | `llm/routing_policy.py` (`ROTAS`, linha 172) é a fonte executável                                                                            | nada                                    |
| §7 cadeia de verificabilidade e TimesFM                                         | `docs/architecture/ENGINE_CAPABILITY_INTEGRATION_PLAN.md` + contratos em `engine/`; declaração em `CLAUDE.md` §5                             | nada                                    |
| §8 mandatos soberanos e invariantes                                             | distribuído em `CLAUDE.md` §§0–6                                                                                                             | nada                                    |
| §9 linhagem evolutiva                                                           | valor histórico preservado no arquivo arquivado                                                                                              | arquivar                                |

## Blindagem executada

- `git mv .claude/project-context.md .claude/.ARQUIVE/contexto-2026-11-26/project-context.md`
  (padrão `contexto-2026-09-22/`), com `README.md` do snapshot e linha nova em
  `.claude/.ARQUIVE/SUPERSEDED.md`. Caminho vivo inexistente (`Test-Path` =
  False): nenhuma leitura residual por acidente de caminho.
- Consumidores transferidos para `CLAUDE.md` (raiz do Site), mesmo mecanismo de
  truncamento de antes: `engine/cognitive.py:192` (6.000 chars),
  `agents/context_builder.py:686` (20.000 chars) e `memory_rag.py:701` (fallback
  lexical, primeiros 2.000 chars). No mesmo literal do fallback, o segundo alvo
  `.claude/GLOBAL_INSTRUCTIONS.md` não existia no disco (morto); corrigido para
  o vivo `.claude/GOVERNANCA/GLOBAL_INSTRUCTIONS.md`.
- O pré-voo compilado do condutor OpenCode parou de listar o snapshot e passou a
  declarar o arquivamento e a blindagem (tail recompilado).

## Resíduo conhecido (fora desta ordem)

`COHERENCE_MANIFEST.md` (camada 3) ainda descreve o `project-context.md` como
contexto vivo dos 19 agentes. Não editado aqui: é a próxima readequação de
indexação, aguardando ordem própria.
