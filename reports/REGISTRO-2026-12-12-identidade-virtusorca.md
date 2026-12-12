---
id: registro-2026-12-12-identidade-virtusorca
tipo: registro
escopo:
  Site -- catalogacao da identidade de agente VirtusOrca (bot Virtus no
  Orca, lider da equipe Tier 1-Orca), em agent_identities.json e
  model_catalog.json, por ordem do Tier 0
  ("vc deve colocar no agent_identities")
ecossistema: nexus-sota
autor: "VirtusOrca <noreply@opencode.ai>"
criado_em: "2026-12-12T17:55:00-03:00"
atualizado_em: "2026-12-12T18:25:00-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - data/agent_identities.json
  - data/model_catalog.json
referencias_nao_resolviveis:
  - C:/Users/rapha/.orca/bots/virtus/SOUL.md
  - C:/Users/rapha/.orca/bots/virtus/MEMORY.md
verificado:
  - JSON valido nos dois catalogos (json.load sem erro)
  - pytest tests/test_model_catalog.py = 8 passed (inclui
    test_toda_identidade_canonica_esta_no_tier_certo com o novo membro)
  - commit-msg reconhece a identidade apos a catalogacao (aviso de
    autor fora do catalogo nao se repete em principio; conferido por
    leitura do hook)
  - primeiro uso real anterior — commit 880fa4c8 assinado VirtusOrca
    <noreply@opencode.ai> condutor=orca (reescrito em 2026-12-12 sob
    ordem do Tier 0 para corrigir o e-mail do autor; o sha anterior
    3532d48a usava orca@noreply.com)
nao_verificado:
  - suite completa e portoes reais de pre-commit (executam neste
    commit, sob demanda do Tier 0)
  - demais bots Orca (Ars, Argus, Artifex, Sentinela, Aeris,
    Kunstwollen) seguem fora do catalogo — catalogacao e decisao
    separada do Tier 0
revisoes_de_ancora:
  - registro: auditoria-2026-09-22-paridade-config-identidade
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: handoff-2026-09-22-integracao-system1-llm-dashboard
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: handoff-2026-09-22-paridade-config-identidade
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - data/agent_identities.json
      - data/model_catalog.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: registro-2026-09-12-a-identidade-do-antigravity-e-o-catalogo-que-faltava
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: registro-2026-10-05-regua-de-tier-efetivo-no-catalogo-de-identidade
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: registro-2026-11-10-identidade-devin-swe-2-flash
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: registro-2026-11-12-preferencia-devin-e-data-governanca
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: registro-2026-11-14-regua-graduada-familia-gemini-tier1
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: registro-2026-11-17-auto-configuracao-harness-devin-swe2
    caminhos:
      - data/agent_identities.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: registro-2026-11-17-fase-4-governanca-estrutural-sota
    caminhos:
      - data/model_catalog.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de um
      membro no tier 1 do catalogo, sem alterar tiers, status ou
      preferencias existentes."
  - registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
    caminhos:
      - data/agent_identities.json
      - data/model_catalog.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
  - registro: registro-2026-12-07-identidade-tinsel-alpha-free
    caminhos:
      - data/agent_identities.json
      - data/model_catalog.json
    parecer:
      "Identidade de agente do bot Virtus no Orca; mudanca aditiva de uma
      canonica e um membro no tier 1, sem alterar pares canonicos, tiers
      ou assinaturas existentes."
---

# REGISTRO — identidade VirtusOrca (bot Orca, Tier 1-Orca)

Ordem do Tier 0 em 2026-12-12: "vc deve colocar no agent_identities",
depois do aviso do commit-msg no commit `880fa4c8` (autor fora do
catalogo). A identidade `VirtusOrca <noreply@opencode.ai>` passa a ser
a assinatura de agente do bot Virtus no Orca — e-mail de fornecedor do
harness (bot.json declara `agent=opencode`), que nunca resolve para
perfil humano conforme §0; o `orca@noreply.com` da ordem inicial foi
substituído porque `noreply.com` é domínio de e-mail real e o guard
`test_nenhuma_identidade_canonica_usa_e_mail_de_humano` o rejeitou na
suíte. A casa é
`~/.orca/bots/virtus` (SOUL.md + MEMORY.md), e a equipe subordinada é
Ars (vice-líder bloqueante), Artifex, Argus e Sentinela, com Aeris e
Kunstwollen transversais fora do ciclo decisório.

`modelo=indeterminado` na identidade porque o modelo executante varia
por sessão/despacho e é declarado na `Assinatura:` de cada commit —
mesmo precedente de `Devin Cloud`. O membro correspondente no
`model_catalog.json` usa `tipo: bot` e `identidade: VirtusOrca`.

Os 19 `revisoes_de_ancora` reconciliam os registros vigentes que
ancoram os dois catálogos tocados: a mudança é aditiva (uma canonica +
um membro), sem tocar pares canônicos, tiers, status ou assinaturas
existentes — os atestados históricos seguem íntegros.
