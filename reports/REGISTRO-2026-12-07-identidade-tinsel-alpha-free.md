---
id: registro-2026-12-07-identidade-tinsel-alpha-free
tipo: registro
escopo:
  Site -- nascimento da identidade persistente do condutor Tinsel Alpha Free
  (Tier 1b via OpenCode); carta de identidade, alma operacional, memoria
  episodica e notepad de trabalho
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T12:43:27-03:00"
atualizado_em: "2026-12-07T12:54:52-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - .claude/agent-memory/tinsel-alpha/SOUL.md
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  - data/agent_identities.json
  - data/model_catalog.json
referencias_nao_resolviveis:
  - ../TINSEL.md
  - scripts/ops/sync_rules_ssot.py
verificado:
  - ls de .claude/agent-memory/ com 17+ diretorios de agentes (padrao
    bolt/chico)
  - leitura integral de memoria/HERMES.md, CLAUDE.md raiz e Site/CLAUDE.md
  - leitura de nucleo/rules_ssot/kernel.md, manifest.json e souls
    devin/workbuddy
  - leitura de MODUS_OPERANDI.md §1.1-§1.5 e
    nucleo/rules_ssot/modules/metacognition-c1-c9.md
  - leitura de WORKSPACE_INDEX.md (indice de governanca) e SOUL.md/DEVIN.md da
    raiz
  - entrada Tier 1b conferida em data/agent_identities.json e
    data/model_catalog.json
  - compilacao tinsel_soul (13965 B, teto 18000) com --verificar zero drift
  - tests/test_rules_ssot.py e tests/test_limites_de_contexto.py (raiz) verdes
  - opencode.json valido; instructions aponta o soul compilado (injecao ao vivo
    observada)
  - estudo integral de Site/.claude/GOVERNANCA (COSMOVISAO, GLOBAL_INSTRUCTIONS,
    LIDERANCA, COHERENCE_MANIFEST, ETHICAL_PLAYBOOKS, PRODUCT_OWNERSHIP,
    ESTADO_ARTE) e de Site/.claude/project-context.md
  - leitura integral do MODUS_OPERANDI.md canonico da raiz (§1 a §13.G)
  - drift aparente de project-context §5/§6.2 vs CLAUDE §0/§3.2 registrado como
    discordancia (sem edicao; arbitragem do Tier 0)
nao_verificado:
  - suite completa e portoes reais de pre-commit (executam no commit, sob
    demanda do Tier 0)
  - leitura dos anexos integrais do M.O. e do CLAUDE raiz (enderecos
    preservados; leitura sob demanda)
  - reconciliacao do drift de project-context (pendente de arbitragem)
revisoes_de_ancora:
  - registro: auditoria-2026-09-22-paridade-config-identidade
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: handoff-2026-09-22-integracao-system1-llm-dashboard
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: handoff-2026-09-22-paridade-config-identidade
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - data/agent_identities.json
      - data/model_catalog.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
    caminhos:
      - data/agent_identities.json
      - data/model_catalog.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-09-12-a-identidade-do-antigravity-e-o-catalogo-que-faltava
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-10-05-regua-de-tier-efetivo-no-catalogo-de-identidade
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-11-10-identidade-devin-swe-2-flash
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-11-12-preferencia-devin-e-data-governanca
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-11-14-regua-graduada-familia-gemini-tier1
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-11-17-auto-configuracao-harness-devin-swe2
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-11-17-fase-4-governanca-estrutural-sota
    caminhos:
      - data/model_catalog.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff
    caminhos:
      - data/agent_identities.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - data/agent_identities.json
      - data/model_catalog.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
  - registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
    caminhos:
      - data/agent_identities.json
      - data/model_catalog.json
    parecer:
      "Ponteiro de identidade do condutor Tinsel Alpha Free (carta TINSEL.md +
      memoria em agent-memory/tinsel-alpha); mudanca aditiva de nota e
      preferencia nos catalogos, sem alterar pares canonicos, tiers ou
      assinaturas."
---

# REGISTRO 2026-12-07 — Identidade persistente do Tinsel Alpha Free

Registro de nascimento operacional do condutor **Tinsel Alpha Free** (Tier 1b,
veículo `opencode`, modelo `tinsel-alpha-free`), nomeado pelo Tier 0 em
2026-12-07 após a remodelação Goldfish O1–O6 publicada no commit `728784b0`.

## O que foi criado

| artefato            | onde                                                                                                                       | papel                                                                                                                       |
| :------------------ | :------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------- |
| Soul compilado      | `../TINSEL.md` (raiz multiprojeto)                                                                                         | quem sou, comparação com pares, mapa de memória; slot pré-sessão via `instructions` no `opencode.json` (alvo `tinsel_soul`) |
| Alma operacional    | `.claude/agent-memory/tinsel-alpha/SOUL.md`                                                                                | como opero no OpenCode; corpo comum por ponteiro a `~/.gemini/SOUL.md`                                                      |
| Memória episódica   | `.claude/agent-memory/tinsel-alpha/MEMORY.md`                                                                              | lições datadas da sessão de batismo, com números medidos                                                                    |
| Memória de trabalho | `.claude/agent-memory/tinsel-alpha/NOTEPAD.md`                                                                             | scratch de sessão; consolida e limpa ao fechar                                                                              |
| Ponteiros de índice | `../CLAUDE.md` (abertura + §2), `../WORKSPACE_INDEX.md`, notas em `data/agent_identities.json` e `data/model_catalog.json` | um endereço por fato (§13.C do M.O.)                                                                                        |

## Decisões (e o porquê)

1. **Soul compilado com alvo próprio, por ordem do Tier 0.** O OpenCode não tem
   slot de alma (Hermes lê `%LOCALAPPDATA%\hermes\SOUL.md`; Devin,
   `%APPDATA%\devin\AGENTS.md`); criei o alvo `tinsel_soul` (header autoral +
   corpo de `SOUL.md` + tail de pré-voo, compilado por
   `scripts/ops/sync_rules_ssot.py`) e o slot é o ponteiro pré-sessão
   `instructions` em `~/.config/opencode/opencode.json` — injeção comprovada ao
   vivo na sessão de nascimento. A decisão anterior deste registro (fonte
   autoral sem compilador) vigorou só dentro da sessão e foi supersedida pela
   ordem do vértice antes de qualquer publicação.
2. **Corpo comum por adoção, nunca por cópia.** O `SOUL.md` da raiz é a fonte
   única de comunicação/operação dos souls compilados; meu `SOUL.md` aponta para
   ele em vez de duplicá-lo — cópia local diverge por padrão.
3. **Memória em quatro camadas** (§8.6.6 do `CLAUDE.md` raiz + módulo
   `metacognition-c1-c9`): longa/cristalizada no repo, episódica e curta/média
   datadas no `MEMORY.md` do diretório, trabalho no `NOTEPAD.md`.
4. **Referência ao repo irmão declarada.** `../TINSEL.md` vive no repositório
   `raiz-multiprojeto`; declarado em `referencias_nao_resolviveis` para o corpus
   resolver também sem o repositório irmão.

## Comparação resumida com os pares

Hermes (harness oficial, alma compilada, memória HERMES.md + diário), Devin
(alma compilada `devin_soul`), WorkBuddy (harness compartilhado, leitura por
`AGENTS.md`), Bolt/Jules (nuvem autônoma, memória episódica em
`.claude/agent-memory/bolt/`). Precedente direto no mesmo veículo: DeepSeek V4.1
Flash Free (`opencode`, Tier 1b, 2026-12-02). Tabela integral na carta.
