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
---

# Disciplina de Despacho Noturno e Anúncio de Nascimento (Virtus / Orca)

Fecha estruturalmente a pendência `../pendencias/virtus/2026-12-09-despachos-noturnos-sem-tier0.md` harmonizando as regras operacionais da Virtus (`~/.orca/bots/virtus/SOUL.md` e `MEMORY.md`) com as skills `.agents/skills/fractal-delegation/SKILL.md` (§7) e `.agents/skills/marionetista/SKILL.md` (§5):

1. **Anúncio obrigatório de nascimento (pré-dispatch e pré-worktree):** todo worker disparado e toda auto-criação de worktree sob `orca/workspaces/` exige registro/anúncio prévio (coordenador, tarefa, worktree filho, sessão/id) no canal canônico do Tier 0/Tier 1.
2. **Trava de inatividade do Tier 0:** fora de janela pré-autorizada e registrada, despachos, worktrees e integrações param e achados entram em fila somente-leitura para o retorno do Tier 0.
3. **Corte imediato no encerramento/reversão:** ao fechar ou reverter uma sprint/overlay (`marionetista`), pacotes `pipeline-3` pendentes são abortados no ato sem continuidade noturna.
