---
id: registro-2026-12-08-handoff-canonico
tipo: registro
escopo:
  Site -- resolucao do handoff; formato canonico da secao Handoff explicitado na
  skill do avaliador e adotado nos corpos de commit
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T13:38:58-03:00"
atualizado_em: "2026-12-08T13:38:58-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - diagnostico medido no extrator (medir_camada_avancada) -- a secao lida e o
    texto entre o cabecalho Handoff e a Assinatura; campos soltos sem cabecalho
    leem 0 itens -- os commits a0f99138/e1c5aff5 estavam nesse formato
  - formato canonico confirmado em tres fontes independentes -- teste
    test_camada_avancada_conferes_sha_handoff_e_amostragem (2 passed nesta
    sessao), commit historico b77219d4 e extracao por substring dos quatro
    campos na secao
  - skill §7 atualizada com o formato literal da secao obrigatoria
  - este commit carrega a secao Handoff canonica no corpo (verificacao pela
    reexecucao do impacto avancado apos o push)
nao_verificado:
  - reexecucao do impacto avancado apos este commit (artefatos regenerados em
    commit seguinte, lendo o HEAD ja canonico)
  - arbitragem do portao 8.3 pelo Tier 0 e ritual das 23:30 -- flags
    independentes deste residuo
revisoes_de_ancora:
  - registro: handoff-2026-09-25-governanca-pools-openrouter-e-impacto
    caminhos:
      - .agents/skills/session-impact-evaluator/SKILL.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: handoff-2026-12-01-cosmovisao-modus-operandi-skills-hygiene
    caminhos:
      - .agents/skills/session-impact-evaluator/SKILL.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: handoff-2026-12-07-tinsel-nascimento-soul-blindagens
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free
    caminhos:
      - .agents/skills/session-impact-evaluator/SKILL.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-09-25-skill-avaliacao-impacto-sessao
    caminhos:
      - .agents/skills/session-impact-evaluator/SKILL.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime
    caminhos:
      - .agents/skills/session-impact-evaluator/SKILL.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-11-03-sincronizacao-e-correcao-frontmatter-skills-sota
    caminhos:
      - .agents/skills/session-impact-evaluator/SKILL.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-11-14-evolucao-skill-impacto-sessao
    caminhos:
      - .agents/skills/session-impact-evaluator/SKILL.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-05-calibracao-skills-sota
    caminhos:
      - .agents/skills/session-impact-evaluator/SKILL.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-07-auditoria-quinzenal-integral
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-07-cosmovisao-agregacao-tinsel
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-07-identidade-tinsel-alpha-free
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-07-recomendacoes-fechamento-e-impacto-avancado
    caminhos:
      - .agents/skills/session-impact-evaluator/SKILL.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-08-criterio-skill-metacognicao
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-08-cwv-watchdog-curas
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-08-equipe-virtus-operacao-espelho
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-08-impacto-avancado
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-08-reforco-calibrado
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-08-ritual-2330-aeris
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-08-skill-fractal-delegation
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
  - registro: registro-2026-12-08-snapshot-saude-e-paralelismo
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Formato canonico da secao Handoff: explicitado na skill do avaliador
      (2026-12-08, ordem do Tier 0); clarificacao aditiva, nenhuma declaracao
      anterior invalidada."
---

# REGISTRO 2026-12-08 — Handoff resolvido na raiz

Por ordem do Tier 0 ("resolva o handoff"), a divergência foi resolvida sem tocar
no avaliador: o extrator estava certo e o formato dos meus commits estava
errado. O contrato real — provado pelo teste dedicado, pelo histórico
(`b77219d4`) e pelo código — exige a seção `Handoff:` com os quatro bullets
antes da `Assinatura:`. A skill do avaliador agora diz isso literalmente, e os
corpos de commit daqui em diante nascem nesse formato. Os commits já publicados
não são reescritos: a leitura vigente passa a ser a do HEAD canônico, medida na
reexecução seguinte.
