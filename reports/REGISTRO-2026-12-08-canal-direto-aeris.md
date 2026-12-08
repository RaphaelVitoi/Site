---
id: registro-2026-12-08-canal-direto-aeris
tipo: registro
escopo:
  Site -- canal direto Aeris-Tier 1 codificado na skill fractal-delegation
  (coleta, digest e alertas sem transitar pela Virtus) e consolidacao final do
  artefato Farol anexada ao versionamento
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T12:25:42-03:00"
atualizado_em: "2026-12-08T12:25:42-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - reports/orca-team-test-2026-12-08/farol-run.md
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - canal direto Aeris-Tier 1 provado por ping de canal -- reply direto do Aeris
    ao mailbox canonico em 26s (msg_01ee3b1e5848) sem transitar pela Virtus
  - Virtus confirmou por reply (msg_e4726ed457ed) o registro do canal direto e a
    desoneracao da sua fila
  - SOUL e MEMORY do Aeris atualizados na casa dele (reports ao Tier 1 direto;
    copias informativas a Virtus quando operante)
nao_verificado:
  - comportamento do canal sob travamento real da lider (o desenho cobre; o
    evento nao ocorreu)
revisoes_de_ancora:
  - registro: registro-2026-12-08-criterio-skill-metacognicao
    caminhos:
    - .agents/skills/fractal-delegation/SKILL.md
    parecer: "Canal direto Aeris-Tier 1 codificado na secao 12 da skill (coleta/digest/alertas sem transitar pela Virtus) e consolidacao Farol anexada (2026-12-08); acrescimos, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-emenda-e-tier1-orca
    caminhos:
    - .agents/skills/fractal-delegation/SKILL.md
    parecer: "Canal direto Aeris-Tier 1 codificado na secao 12 da skill (coleta/digest/alertas sem transitar pela Virtus) e consolidacao Farol anexada (2026-12-08); acrescimos, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-farol-guarda-aeris
    caminhos:
    - .agents/skills/fractal-delegation/SKILL.md
    - reports/orca-team-test-2026-12-08/farol-run.md
    parecer: "Canal direto Aeris-Tier 1 codificado na secao 12 da skill (coleta/digest/alertas sem transitar pela Virtus) e consolidacao Farol anexada (2026-12-08); acrescimos, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-ritual-2330-aeris
    caminhos:
    - .agents/skills/fractal-delegation/SKILL.md
    parecer: "Canal direto Aeris-Tier 1 codificado na secao 12 da skill (coleta/digest/alertas sem transitar pela Virtus) e consolidacao Farol anexada (2026-12-08); acrescimos, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-skill-fractal-delegation
    caminhos:
    - .agents/skills/fractal-delegation/SKILL.md
    parecer: "Canal direto Aeris-Tier 1 codificado na secao 12 da skill (coleta/digest/alertas sem transitar pela Virtus) e consolidacao Farol anexada (2026-12-08); acrescimos, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-snapshot-saude-e-paralelismo
    caminhos:
    - .agents/skills/fractal-delegation/SKILL.md
    parecer: "Canal direto Aeris-Tier 1 codificado na secao 12 da skill (coleta/digest/alertas sem transitar pela Virtus) e consolidacao Farol anexada (2026-12-08); acrescimos, nenhuma declaracao anterior invalidada."
---

# REGISTRO 2026-12-08 — Canal direto Aeris↔Tier 1

Correção do Tier 0 à topologia do gatilho de guarda: se o alerta do Aeris
transitasse pela Virtus, falharia exatamente no cenário para o qual existe — a
líder travada. O canal Aeris↔Tier 1 é direto por desenho: coleta das 23:30,
digest sob demanda e alertas de travamento/degradação/anomalia chegam ao
terminal-mailbox canônico do Tier 1 sem transitar por ela (cópia informativa
quando operante), o que também desonera a fila da líder. A skill
`fractal-delegation` (§12) registra a regra; a alma e a memória do Aeris foram
alinhadas; e o ping de canal provou o caminho em 26 segundos, com confirmações
recebidas dos dois bots por reply.

Este commit também anexa a consolidação final do `farol-run.md` (apêndice de
métodos da cadeia) que a líder gravou após o versionamento anterior do artefato.
