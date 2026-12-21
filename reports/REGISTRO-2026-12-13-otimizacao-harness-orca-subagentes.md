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
---

# Otimização Holística do Harness Orca + OpenCode (8 Bots × Teto de 4 Subagentes)

1. **Isolamento de identidade e contexto (`opencode.json`):** removida a injeção global de `TINSEL.md` (`14.454 B`) e movida estritamente para `C:\Users\rapha\.orca\bots\tinsel\opencode.json` e `C:\Users\rapha\.gemini\opencode.json`; `tool_output` reduzido para `600 linhas / 24576 B`, `compaction` com `background=true` e `keep=12000`, `location_idle_timeout=15 minutes`, `watcher.ignore` ampliado e subagentes padrão (`explore`/`general`/`compaction`/`summary`/`title`) tipados com modelos free e teto de `steps`.
2. **Especialização multi-modelo free:** distribuídos `muse-ember-1.1-free`, `deepseek-v4.1-flash-free`, `nemotron-3.5-super-vl-free`, `nemotron-3.5-lightning-free` e `hy4-flash-free` via `orca bot set`, além do perfil de contingência `fallback-no-promo` em `scripts/ops/orca_bridge.py`.
3. **Poda de plugins, MCPs e lixo seguro:** plugins em execução reduzidos de `13` para `7`; MCPs próprios podados de `47` para `27` (zero `context7` duplicado); removidos o arquivo residual de Hermes no home da `Virtus` e os relatórios antigos de `Crashpad` (`69,92 MB` livres).
4. **Orçamento de subagentes (`<=4`):** gravado nos 8 `SOUL.md`, em `fractal-delegation` §6.3 e verificado automaticamente por `python scripts/ops/orca_bridge.py harness-audit --json`.
