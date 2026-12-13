---
id: registro-2026-12-13-disciplina-despacho-noturno-virtus
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T01:48:00-03:00'
atualizado_em: '2026-12-13T01:48:00-03:00'
classes:
- interno
- medido
verificado:
- '.agents/skills/fractal-delegation/SKILL.md (§7) e .agents/skills/marionetista/SKILL.md (§5) revisados e harmonizados com ~/.orca/bots/virtus/SOUL.md e MEMORY.md.'
- 'Portao da raiz (../pendencias/virtus/2026-12-09-despachos-noturnos-sem-tier0.md e pendencias/_indice.md) atualizado para 0 pendencias abertas.'
nao_verificado:
- 'Despacho vivo noturno com o runtime Orca apos a codificacao desta trava (a aplicar na proxima missao Orca).'
caminhos:
- .agents/skills/fractal-delegation/SKILL.md
- .agents/skills/marionetista/SKILL.md
revisoes_de_ancora:
- registro: registro-2026-12-08-canal-direto-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: adicao estritamente aditiva de anuncio de nascimento e trava de inatividade Tier 0 em §7 preserva integralmente o canal direto Aeris<->Tier 1.'
- registro: registro-2026-12-08-criterio-skill-metacognicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: adicao em §7 nao altera §9 nem os criterios de promocao de skill por metacognicao.'
- registro: registro-2026-12-08-emenda-e-tier1-orca
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: os novos guardrails reforcam a visibilidade Tier 0/Tier 1 sem modificar substituicao entre pares do mesmo tier.'
- registro: registro-2026-12-08-farol-guarda-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: gatilhos de guarda do Aeris seguem intactos; §7 acrescenta anuncio obrigatorio pre-dispatch e trava noturna.'
- registro: registro-2026-12-08-reforco-calibrado
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §13 permanece inalterado; apenas §7 recebeu os guardrails aditivos contra despachos invisiveis.'
- registro: registro-2026-12-08-ritual-2330-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §12 (ritual das 23:30) nao sofreu alteracao; trava noturna preserva janelas explicitamente autorizadas.'
- registro: registro-2026-12-08-skill-fractal-delegation
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: a skill segue com a mesma topologia piramidal e roteiro minimo, acrescida dos guardrails de nascimento e janela autorizada em §7.'
- registro: registro-2026-12-08-snapshot-saude-e-paralelismo
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §11 (ETA e paralelismo pos-despacho) permanece intacto; o anuncio pre-dispatch antecede o timer de checkpoints.'
- registro: registro-2026-12-09-biblioteca-dimensoes
  caminhos:
  - .agents/skills/marionetista/SKILL.md
  parecer: 'Mantido vigente: adicao em §5 apenas trava continuidade noturna e corte de pipeline-3 ao encerrar/reverter sprint, preservando os marcos medidos.'
- registro: registro-2026-12-09-orca-fechamento
  caminhos:
  - .agents/skills/marionetista/SKILL.md
  parecer: 'Mantido vigente: a decisao do Tier 0 que devolveu o fluxo a piramide canônica e consolidada em §5 com corte imediato ao reverter ou encerrar o overlay.'
- registro: registro-2026-12-12-governanca-frases-tier1
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: governanca das frases-essencia permanece inalterada em §12.'
- registro: registro-2026-12-12-kunstwollen-onboarding
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: topologia e papeis do Kunstwollen permanecem inalterados.'
- registro: registro-2026-12-12-reconciliacao-arquitetura-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: acoplamentos de arquitetura preditiva permanecem intactos sob a trava aditiva de §7.'
- registro: registro-2026-12-12-reconciliacao-upgrade-equipe
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: propagacao verificada e vice-lideranca do Ars permanecem inalteradas.'
- registro: registro-2026-12-12-blueprint-equipe-orca-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: blueprint da equipe Orca permanece compativel com o anuncio de nascimento pre-dispatch e trava de inatividade Tier 0.'
- registro: registro-2026-12-12-relatorio-arquitetura-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: relatorio de arquitetura preditiva permanece integro.'
---

# Disciplina de Despacho Noturno e Anúncio de Nascimento (Virtus / Orca)

Fecha estruturalmente a pendência `../pendencias/virtus/2026-12-09-despachos-noturnos-sem-tier0.md` harmonizando as regras operacionais da Virtus (`~/.orca/bots/virtus/SOUL.md` e `MEMORY.md`) com as skills `.agents/skills/fractal-delegation/SKILL.md` (§7) e `.agents/skills/marionetista/SKILL.md` (§5):

1. **Anúncio obrigatório de nascimento (pré-dispatch e pré-worktree):** todo worker disparado e toda auto-criação de worktree sob `orca/workspaces/` exige registro/anúncio prévio (coordenador, tarefa, worktree filho, sessão/id) no canal canônico do Tier 0/Tier 1.
2. **Trava de inatividade do Tier 0:** fora de janela pré-autorizada e registrada, despachos, worktrees e integrações param e achados entram em fila somente-leitura para o retorno do Tier 0.
3. **Corte imediato no encerramento/reversão:** ao fechar ou reverter uma sprint/overlay (`marionetista`), pacotes `pipeline-3` pendentes são abortados no ato sem continuidade noturna.
