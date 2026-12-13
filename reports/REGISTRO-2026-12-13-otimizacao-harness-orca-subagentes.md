---
id: registro-2026-12-13-otimizacao-harness-orca-subagentes
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T07:00:00-03:00'
atualizado_em: '2026-12-13T07:00:00-03:00'
classes:
- codigo
- governanca
- medido
verificado:
- 'opencode debug agents e debug config validados em virtus, tinsel e .gemini (7 agentes sem duplicata, TINSEL.md isolado)'
- '8 bots atualizados via orca bot set e confirmados em profile-state.db (?mode=ro)'
- 'orca plugin disable em 6 plugins redundantes (13 -> 7 running); orca bot tools rm reduziu MCPs proprios de 47 -> 27 (0 context7 duplicado)'
- 'limpeza segura liberou 69,92 MB (residuo Hermes da Virtus e Crashpad reports)'
- 'ruff check, ruff format --check, pytest -q tests/test_orca_upgrade.py, memory-audit --json e harness-audit --json aprovados com 0 warnings'
nao_verificado:
- '5 ajustes exclusivos da UI do Orca mantidos para aplicacao manual do Tier 0 sem escrita direta em SQLite vivo'
caminhos:
- .agents/skills/fractal-delegation/SKILL.md
- scripts/ops/orca_bridge.py
- tests/test_orca_upgrade.py
revisoes_de_ancora:
- registro: registro-2026-12-08-canal-direto-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §6.3 disciplina subagentes intra-sessao sem alterar o canal direto Aeris<->Tier 1.'
- registro: registro-2026-12-08-criterio-skill-metacognicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §9 permanece intacto.'
- registro: registro-2026-12-08-emenda-e-tier1-orca
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: cadeia e substituicao entre pares do mesmo tier seguem inalteradas.'
- registro: registro-2026-12-08-farol-guarda-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: gatilhos de guarda e coleta 23:30 do Aeris (com teto 0-1 subagente) preservados.'
- registro: registro-2026-12-08-reforco-calibrado
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §13 inalterado.'
- registro: registro-2026-12-08-ritual-2330-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: ritual das 23:30 e teto 240 chars preservados.'
- registro: registro-2026-12-08-skill-fractal-delegation
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §6.3 adiciona orcamento de subagentes (teto 4/bot, profundidade 1, max 2 bots em fan-out simultaneo).'
- registro: registro-2026-12-08-snapshot-saude-e-paralelismo
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §11 permanece inalterado.'
- registro: registro-2026-12-12-governanca-frases-tier1
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: governanca das frases-essencia permanece integra.'
- registro: registro-2026-12-12-kunstwollen-onboarding
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: papel preditivo do Kunstwollen reforcado pelo limite explicitado de subagentes Explore.'
- registro: registro-2026-12-12-reconciliacao-arquitetura-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: acoplamentos de predicao nao alterados.'
- registro: registro-2026-12-12-reconciliacao-upgrade-equipe
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: regras de fechamento e vice-lideranca do Ars seguem inalteradas.'
- registro: registro-2026-12-12-blueprint-equipe-orca-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: blueprint compativel com orcamento de subagentes.'
- registro: registro-2026-12-12-relatorio-arquitetura-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: relatorio compativel com a configuracao otimizada do OpenCode/Orca.'
- registro: registro-2026-12-13-disciplina-despacho-noturno-virtus
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: anuncio previo de nascimento e trava noturna preservados em §7.'
- registro: registro-2026-12-13-upgrade-equipe-orca-5-pontos
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente: ponte orca_bridge.py estendida com harness-audit e apply-fleet-models preservando dispatch, status, memory-audit e schema handoff.'
---

# Otimização Holística do Harness Orca + OpenCode (8 Bots × Teto de 4 Subagentes)

1. **Isolamento de identidade e contexto (`opencode.json`):** removida a injeção global de `TINSEL.md` (`14.454 B`) e movida estritamente para `C:\Users\rapha\.orca\bots\tinsel\opencode.json` e `C:\Users\rapha\.gemini\opencode.json`; `tool_output` reduzido para `600 linhas / 24576 B`, `compaction` com `background=true` e `keep=12000`, `location_idle_timeout=15 minutes`, `watcher.ignore` ampliado e subagentes padrão (`explore`/`general`/`compaction`/`summary`/`title`) tipados com modelos free e teto de `steps`.
2. **Especialização multi-modelo free:** distribuídos `muse-ember-1.1-free`, `deepseek-v4.1-flash-free`, `nemotron-3.5-super-vl-free`, `nemotron-3.5-lightning-free` e `hy4-flash-free` via `orca bot set`, além do perfil de contingência `fallback-no-promo` em `scripts/ops/orca_bridge.py`.
3. **Poda de plugins, MCPs e lixo seguro:** plugins em execução reduzidos de `13` para `7`; MCPs próprios podados de `47` para `27` (zero `context7` duplicado); removidos o arquivo residual de Hermes no home da `Virtus` e os relatórios antigos de `Crashpad` (`69,92 MB` livres).
4. **Orçamento de subagentes (`<=4`):** gravado nos 8 `SOUL.md`, em `fractal-delegation` §6.3 e verificado automaticamente por `python scripts/ops/orca_bridge.py harness-audit --json`.
