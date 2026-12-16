---
id: registro-2026-12-07-coherence-estado-arte-arquivados
tipo: registro
escopo:
  Site -- arquivamento e blindagem do COHERENCE_MANIFEST e do ESTADO_ARTE
  superados, retarget do guard de governanca para a LIDERANCA e correcao dos
  ponteiros vivos para o CLAUDE.md, por ordem do Tier 0
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T13:12:19-03:00"
atualizado_em: "2026-12-07T13:12:19-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - .claude/.ARQUIVE/COHERENCE_MANIFEST-20261109.md
  - .claude/.ARQUIVE/ESTADO_ARTE_APRENDIZADO_GENERATIVO-20261030.md
  - .claude/.ARQUIVE/SUPERSEDED.md
  - engine/cognitive.py
  - tests/test_governanca_kernel_ponteiro.py
  - .claude/GOVERNANCA/GLOBAL_INSTRUCTIONS.md
  - GEMINI.md
  - data/agents_manifest.json
  - .claude/agents/organizador.md
verificado:
  - comparacao de COHERENCE_MANIFEST (2026-11-09) e ESTADO_ARTE (declarado
    2026-03-12, frontmatter 2026-10-30) contra CLAUDE.md §0/§9 e LIDERANCA
    (2026-11-17)
  - grep de consumidores em *.py do Site (engine/cognitive.py injetava ambos nos
    prompts; entradas removidas)
  - git mv dos dois documentos para .claude/.ARQUIVE com sufixo de data e linhas
    no SUPERSEDED.md; Test-Path dos caminhos vivos False
  - ponteiros vivos corrigidos para o CLAUDE.md (GLOBAL_INSTRUCTIONS, GEMINI.md,
    INDEX_CLAUDE, CEREBRO, README, PONTEIROS, HYBRID_BRAIN, HOLOGRAPHIC_ROUTING)
  - fonte do agente organizador corrigida em data/agents_manifest.json e
    regenerada via sync_agents_reality.ps1 (diff de 1 linha)
  - pytest focado test_governanca_kernel_ponteiro, test_backend_hardening e
    test_agents_sota (83 passed)
  - LIDERANCA conferida contra data/model_catalog.json (familia Laguna vigente
    no Tier 2; documento mantido sem edicao)
nao_verificado:
  - suite completa e portoes reais de pre-commit (executam no commit, sob
    demanda do Tier 0)
  - mencoes historicas ao project-context em COSMOVISAO,
    ARQUITETURA/DISTRIBUTION_MATRIX e ARQUITETURA/CHICO_PERSONA (documentos de
    historia; sem edicao nesta ordem)
  - entradas restantes do docs_to_read de engine/cognitive.py (MANUAL_WORKFLOW,
    INDEX_MESTRE, DEPLOY, INVENTARIO) nao auditadas de divergencia nesta
    operacao
revisoes_de_ancora:
  - registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
    caminhos:
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: auditoria-2026-09-03-trabalho-do-gemini-3-8-flash
    caminhos:
    - GEMINI.md
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: auditoria-2026-11-09-governanca-contexto-memoria-routing-cosmovisao
    caminhos:
    - .claude/ARQUITETURA/HOLOGRAPHIC_ROUTING_PROTOCOL.md
    - .claude/ARQUITETURA/HYBRID_BRAIN_ARCHITECTURE.md
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
    caminhos:
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: auditoria-2026-12-02-documentos-canonicos
    caminhos:
    - .claude/INDEX_CLAUDE.md
    - .claude/PONTEIROS.md
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
    caminhos:
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: handoff-2026-12-01-cosmovisao-modus-operandi-skills-hygiene
    caminhos:
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
    caminhos:
    - .claude/GOVERNANCA/GLOBAL_INSTRUCTIONS.md
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-09-03-saneamento-regras-instrucoes-e-contexto-sota-v8-gold
    caminhos:
    - .claude/GOVERNANCA/GLOBAL_INSTRUCTIONS.md
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-09-07-padronizacao-sistemica-markdownlint
    caminhos:
    - GEMINI.md
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic
    caminhos:
    - .claude/GOVERNANCA/GLOBAL_INSTRUCTIONS.md
    - GEMINI.md
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-09-18-saneamento-token-budget-e-harmonizacao-timesfm30
    caminhos:
    - GEMINI.md
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
    caminhos:
    - GEMINI.md
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-09-22-skill-handoff-e-calibracao
    caminhos:
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-09-25-teto-de-commits-e-push-obrigatorio
    caminhos:
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-10-06-strata-moe-125b-e-dashboard-nexus
    caminhos:
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-10-08-skill-sota-server-lifecycle-warmup
    caminhos:
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
    caminhos:
    - .claude/agents/organizador.md
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-10-31-indexacao-ssot-gemini-protocolo-chico
    caminhos:
    - GEMINI.md
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-11-03-sincronizacao-e-correcao-frontmatter-skills-sota
    caminhos:
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado
    caminhos:
    - .claude/ARQUITETURA/HOLOGRAPHIC_ROUTING_PROTOCOL.md
    - .claude/ARQUITETURA/HYBRID_BRAIN_ARCHITECTURE.md
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
    caminhos:
    - GEMINI.md
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
    - .claude/CEREBRO.md
    - .claude/INDEX_CLAUDE.md
    - .claude/PONTEIROS.md
    - .claude/README.md
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
  - registro: registro-2026-12-05-calibracao-skills-sota
    caminhos:
    - data/agents_manifest.json
    parecer: "Segunda leva de readequacao do indexamento de governanca (ordem do Tier 0, 2026-12-07): COHERENCE_MANIFEST e ESTADO_ARTE arquivados e removidos da injecao de contexto; ponteiros vivos corrigidos para o CLAUDE.md; guard retargetado para a LIDERANCA; testes focados verdes (83)."
referencias_nao_resolviveis:
  - engine/cognitive.py
---

# REGISTRO 2026-12-07 — COHERENCE e ESTADO_ARTE arquivados e blindados

Mesmo processo aplicado ao `project-context.md` (registro irmão desta data),
agora sobre as outras divergências que a leitura integral expôs. Ordem do Tier
0: ler, comparar e fazer o mesmo processo.

## Comparação e decisão por documento

| documento                                                                                                                                                      | divergência medida                                                                                                                                                                                                                                                                                                      | decisão                                                                                                                                                                                                       |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `COHERENCE_MANIFEST.md` (2026-11-09)                                                                                                                           | Camada 3 aponta o `project-context.md` arquivado como contexto vivo; camada 2 remete a tabela de pipeline que o `GLOBAL_INSTRUCTIONS.md` vigente não tem; autoridade `Raphael > @maverick/CHICO > 16` e numeração de fases incoerente (FASE 04 vs FASE 3) contra `CLAUDE.md` §0 e a `LIDERANCA` reescrita em 2026-11-17 | arquivar (superado pela LIDERANCA + `CLAUDE.md` §0); remover do `docs_to_read` do `engine/cognitive.py` (a LIDERANCA já é injetada); retargetar o guard `test_governanca_kernel_ponteiro.py` para a LIDERANCA |
| `ESTADO_ARTE_APRENDIZADO_GENERATIVO.md` (declarado 2026-03-12)                                                                                                 | Declara 14 agentes (hoje 19); roadmap com prazos vencidos; cita o `project-context.md` como camada viva. A doutrina viva mora na COSMOVISAO (§X), no Índice E do M.O. §3.1 e na memória por agente                                                                                                                      | arquivar como declaração histórica; remover do `docs_to_read`                                                                                                                                                 |
| `GLOBAL_INSTRUCTIONS.md` (runtime)                                                                                                                             | Linha de contexto apontava o caminho arquivado                                                                                                                                                                                                                                                                          | manter vivo; ponteiro corrigido para o `CLAUDE.md`                                                                                                                                                            |
| `LIDERANCA…MD` (2026-11-17)                                                                                                                                    | “Família Laguna” confere no `data/model_catalog.json` (Tier 2, via Hermes); o próprio texto declara `CLAUDE.md` §0 como fonte da hierarquia                                                                                                                                                                             | manter sem edição                                                                                                                                                                                             |
| Ponteiros vivos (`GEMINI.md`, `INDEX_CLAUDE.md`, `CEREBRO.md`, `README.md`, `PONTEIROS.md`, `HYBRID_BRAIN_ARCHITECTURE.md`, `HOLOGRAPHIC_ROUTING_PROTOCOL.md`) | apontavam o caminho extinto como fonte vigente                                                                                                                                                                                                                                                                          | corrigidos para o `CLAUDE.md` (raiz do Site)                                                                                                                                                                  |
| Agente `@organizador`                                                                                                                                          | `data/agents_manifest.json` mandava manter o arquivo arquivado “impecável para o RAG”                                                                                                                                                                                                                                   | fonte corrigida + regeneração (1 linha)                                                                                                                                                                       |

## Blindagem

Dois `git mv` para `.claude/.ARQUIVE/` com sufixo de data (padrão do legado
`frontend-src-app-GEMINI-legacy`), duas linhas novas no `SUPERSEDED.md`, e as
duas entradas removidas do `docs_to_read` de `engine/cognitive.py` — nenhum
prompt de agente volta a receber os textos superados, e o guard volta a proteger
documento vivo (a LIDERANCA), nunca arquivo morto.
