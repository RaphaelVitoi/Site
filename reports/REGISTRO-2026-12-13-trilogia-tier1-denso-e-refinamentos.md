---
id: registro-2026-12-13-trilogia-tier1-denso-e-refinamentos
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T13:55:00-03:00'
atualizado_em: '2026-12-13T13:55:00-03:00'
classes:
- governanca
- medido
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-12-13'
caminhos:
- .agents/skills/fractal-delegation/SKILL.md
- .agents/skills/site-session-handoff/SKILL.md
- CLAUDE.md
- docs/orca-arcabouco-registros.md
verificado:
- Restricao estrita da Trilogia de Sessao ao Tier 1 denso/fronteira e Hydrogen em
  duo; removida das 8 SOUL.md da Equipe Orca (0 matches), fractal-delegation, docs/orca-arcabouco-registros.md,
  Fast Ops Tier 1 e Hydrogen solo
- Aplicados os 4 refinamentos cirurgicos (disparo duplo 0.33*W_eff ou >=8 calls, sigma/x_w
  apenas com n>=3, silencio <=2 calls + Checkpoint em disco, hook PostCompact em ~/.claude/settings.json
  e ~/.codex/hooks.json)
- Raiz ~/.gemini publicada em 66d0ff5 (sync_rules_ssot + sincronizar_nucleo ok, 124
  passed in 5.56s); orca_bridge memory-audit -> 0 warnings
nao_verificado:
- Janelas runtime dinamicas fora de llm/model_registry.py (Devin / OpenCode / WorkBuddy)
  seguem formula proporcional floor(0.33 * W_eff) e floor(0.66 * W_eff)
---
# Registro Oficial: Trilogia Restrita ao Tier 1 Denso/Duo e 4 Refinamentos

## 1. Escopo Estrito (Decisão Soberana Tier 0)

- **Incluídos:** modelos densos/high-reasoning de fronteira do Tier 1 (`gemini-4-argon`, `gemini-4-carbon`, `gemini-4-neon`, `claude-opus-5.5`, `claude-sonnet-5.5`, `gpt-6.0-sol`, `gpt-6.0-terra`, `gpt-6-astra`, condutores `Devin` / `Tier 1b`) e `gemini-4-hydrogen` **apenas quando operando em duo com orquestrador**.
- **Explicitamente excluídos:** Fast Operations Tier 1 (`gpt-6.0-luna`, `gemini-3.8-flash`, `gemini-3.5-flash-lite`, `claude-haiku-5.5`), `gemini-4-hydrogen` operando **solo**, `Tier 1.5` (Equipe Orca — mantidos apenas RL Persistente, Devolutório e Arcabouço sob Demanda), `Tier 2` e `Tier 3`.

## 2. Os 4 Refinamentos Cirúrgicos Verificados

1. Disparo duplo do Interlúdio (`floor(0.33 * W_eff)` ou proxy `>= 8` tool calls / mudança de fase).
2. Honestidade estatística no Prelúdio ($\sigma/\bar{x}_w$ restrito a séries com `n >= 3` citando fonte primária; senão `prior qualitativo (n < 3)`).
3. Silêncio em tarefas atômicas (`<= 2` tool calls) e persistência de Checkpoint em disco em sessões longas.
4. Hook determinístico `PostCompact` (`C:/Users/rapha/.gemini/scripts/ops/hook_trilogy_post_compact.py`) publicado no commit `66d0ff5` da raiz.
