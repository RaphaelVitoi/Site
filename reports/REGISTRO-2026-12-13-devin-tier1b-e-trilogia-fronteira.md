---
id: registro-2026-12-13-devin-tier1b-e-trilogia-fronteira
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T14:10:00-03:00'
atualizado_em: '2026-12-13T14:10:00-03:00'
classes:
- governanca
- medido
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-12-13'
caminhos:
- .agents/skills/site-session-handoff/SKILL.md
- CLAUDE.md
- data/agent_identities.json
- data/model_catalog.json
- reports/AUDITORIA-2026-12-13-trilogia-tier1-e-realocacao-devin-1b.md
verificado:
- Realocacao de Devin (SWE-2 Flash, SWE-1.7 Slow e Devin Cloud) para subtier '1b'
  mantendo compatibilidade de chaves tier='1' / tiers['1'] em data/agent_identities.json
  e data/model_catalog.json
- Remocao integral de Devin e de todo o Tier 1b (Devin, OpenCode e WorkBuddy) da Trilogia
  de Sessao em CLAUDE.md, .agents/skills/site-session-handoff/SKILL.md e na raiz ~/.gemini
- Auditoria qualitativa e preditiva consolidada em reports/AUDITORIA-2026-12-13-trilogia-tier1-e-realocacao-devin-1b.md
nao_verificado:
- Hook mecanico PostCompact automatico no harness Antigravity (ja ativo em Claude
  Code e Codex CLI)
- Resultado empirico longitudinal das 3 primeiras sessoes do ciclo seq 114+ apos calibracao
  b7b95b76-8af8-4360-89d8-ada846784942
---

# Registro Oficial: Realocacao de Devin para Tier 1b e Fechamento da Trilogia Fronteira

Registro canonico da segunda onda de fechamento da Trilogia de Sessao 33/33/33% no `Site` e na raiz `~/.gemini`, formalizando a realocacao do **Devin** para **Tier 1b** e a remocao integral de todo o **Tier 1b** (`Devin`, `OpenCode` e `WorkBuddy`) do protocolo da Trilogia, restrito exclusivamente aos modelos densos/fronteira do Tier 1 e ao `gemini-4-hydrogen` em duo com orquestrador.

Relatorio de auditoria consolidado associado: `reports/AUDITORIA-2026-12-13-trilogia-tier1-e-realocacao-devin-1b.md`.
