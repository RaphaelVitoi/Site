---
id: registro-2026-11-17-auto-configuracao-harness-devin-swe2
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-17T10:20:00-03:00'
atualizado_em: '2026-11-17T10:20:00-03:00'
classes:
- interno
- medido
- governanca
config_medida:
  congelada_em: '2026-11-17'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-17'
caminhos:
- CLAUDE.md
- data/agent_identities.json
verificado:
- JSON de config.json e agent_identities.json parseiam (node JSON.parse)
- cwv_gate 5 fases VERDE na segunda medicao (LCP 365ms, TTFB 103ms — a primeira reprovou por cold-compile do dev server; warmup resolveu)
- registry de modelos extraido dos logs cli-next e cli (mesmos IDs nas duas superficies)
- 'commit-msg hook: Assinatura com modelo=swe-2-flash condutor=devin-desktop, sha=tree do indice, identidade git passada por -c (local residual era ''Gemini 3.8 Flash'')'
nao_verificado:
- 'subagent_model efetivo: aplica-se a sessoes novas; confirmar no proximo spawn de subagent se o registry aceita swe-2-medium-lightning (doc diz que setting nao permitido e ignorado em silencio)'
- se a sessao agendada do design-system-review ainda aponta para o path do playbook — o stub-ponteiro preserva a referencia; repontar para a skill
---

# Registro — auto-configuração do harness Devin (SWE-2) — 2026-11-17

Sessão Devin Desktop (SWE-2 Flash Medium) executou auto-configuração medida do
próprio harness e migrou o playbook legado para skill. Este registro ancora as
revisões dos documentos históricos que declaram `CLAUDE.md` e
`data/agent_identities.json` como caminhos.

## O que mudou

- `%APPDATA%/devin/config.json` (user scope, fora do repo — vale para Devin
  Desktop e Devin Next): `agent.pinned_models` na escada SWE-2 e
  `agent.subagent_model=swe-2-medium-lightning`. `agent.model` deliberadamente
  não fixado.
- `.devin/skills/design-system-review/SKILL.md`: playbook migrado 1:1;
  `.devin/playbooks/design-system-review.md` virou ponteiro de path.
- `.agents/skills/devin-desktop-customizations/SKILL.md`: mapa de IDs SWE
  medidos no `model_registry` local + decisão de hooks documentada.
- `CLAUDE.md` §0: nota de registry medido (IDs `swe-2-*`/`swe-1-7-*`; não
  existe `swe-1-6` no registry) + data de revisão atualizada.
- `data/agent_identities.json`: notas de medição datadas nas duas identidades
  Devin — `nome`, `email`, `veiculo`, `modelo` e `tier` canônicos intactos.

## Registry medido (2026-11-17)

`%APPDATA%/devin/cli-next/logs/devin-next_*.log` → `model_registry`: família
SWE vigente = `swe-2-medium(-lightning)`, `swe-2-high(-lightning)`,
`swe-2-max(-lightning)`, `swe-1-7(-medium)`. `swe-2-flash`/`swe-1.6-slow`
são IDs canônicos de assinatura, não de API.
