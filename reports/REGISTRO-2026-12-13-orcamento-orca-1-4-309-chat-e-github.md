---
id: registro-2026-12-13-orcamento-orca-1-4-309-chat-e-github
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T07:35:00-03:00'
atualizado_em: '2026-12-13T07:35:00-03:00'
classes:
- codigo
- governanca
- medido
verificado:
- 'Orca 1.4.309 validado: huynhhuy1401.agent-inspector desabilitado (7 plugins ativos); worktreeBaseRef fixado em Site (origin/master) e .gemini (origin/main); automacao CI falhou — Site reativada sob contrato v2 read-only'
- 'ruff check, ruff format --check, pytest -q tests/test_orca_upgrade.py, memory-audit --json, harness-audit --json, chat-send --dry-run e watch-pr --dry-run aprovados'
nao_verificado:
- 'disparo vivo de orca_bridge.py chat-send e orca_bridge.py watch-pr em sessao real apos o commit'
- 'remocao opcional de scripts.setup no repo .gemini e ajuste read_config_from.claude do Devin no host'
caminhos:
- .agents/skills/fractal-delegation/SKILL.md
- scripts/ops/orca_bridge.py
- tests/test_orca_upgrade.py
revisoes_de_ancora:
- registro: registro-2026-12-08-canal-direto-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: canal direto Aeris<->Tier 1 preservado junto ao transporte chat-send em §6.5.'
- registro: registro-2026-12-08-criterio-skill-metacognicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §9 permanece intacto.'
- registro: registro-2026-12-08-emenda-e-tier1-orca
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: substituicao no mesmo tier e autoridade seguem inalteradas.'
- registro: registro-2026-12-08-farol-guarda-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: gatilhos de guarda do Aeris seguem ativos.'
- registro: registro-2026-12-08-reforco-calibrado
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §13 inalterado.'
- registro: registro-2026-12-08-ritual-2330-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: coleta 23:30 do Aeris segue ativa e compativel com §6.5.'
- registro: registro-2026-12-08-skill-fractal-delegation
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §6.5 incorpora primitivas do Orca 1.4.309 (agent send/wait/read e watch-pr).'
- registro: registro-2026-12-08-snapshot-saude-e-paralelismo
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §11 compativel com wait event-driven do chat-send.'
- registro: registro-2026-12-12-governanca-frases-tier1
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: governanca das frases-essencia intacta.'
- registro: registro-2026-12-12-kunstwollen-onboarding
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: papel preditivo do Kunstwollen compativel com conector GitHub e §6.5.'
- registro: registro-2026-12-12-reconciliacao-arquitetura-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: acoplamentos preditivos intactos.'
- registro: registro-2026-12-12-reconciliacao-upgrade-equipe
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: gate de fechamento e vice-lideranca do Ars inalterados.'
- registro: registro-2026-12-12-blueprint-equipe-orca-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: blueprint compativel com o transporte chat-send.'
- registro: registro-2026-12-12-relatorio-arquitetura-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: relatorio permanece integro.'
- registro: registro-2026-12-13-disciplina-despacho-noturno-virtus
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: trava noturna e anuncio previo em §7 preservados.'
- registro: registro-2026-12-13-upgrade-equipe-orca-5-pontos
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente: ponte orca_bridge.py recebe suporte nativo a BOM UTF-8, agent send/wait/read e watch-pr mantendo retrocompatibilidade.'
- registro: registro-2026-12-13-otimizacao-harness-orca-subagentes
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente: harness-audit ampliado com app_version, hook_notes e repos do 1.4.309.'
- registro: registro-2026-12-13-fio-mailbox-cross-cli-e-reasoning-max
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente: chat-send compartilha a mesma trava de escrita por worktree e contrato JSON unico do barramento Fio.'
---

# Análise e Otimização Pós-Update Orca 1.4.309

1. **Higiene pós-update:** plugin `huynhhuy1401.agent-inspector` (reativado no update `1.4.309`) desabilitado mantendo `7` plugins em execução; base refs fixadas em `Site` (`origin/master`) e raiz `.gemini` (`origin/main`).
2. **Automação GitHub:** `CI falhou — Site` reativada para `Fio` em modo 100% read-only alinhado ao contrato `orca_handoff_contract.schema.json`.
3. **Transporte Zero-PTY & Watch PR (`scripts/ops/orca_bridge.py`):** `_run_orca()` trata UTF-8 BOM do CLI `1.4.309`; `chat-send` envia direto via `orca agent send/wait/read` sem abrir terminal efêmero; `watch-pr` embrulha `orca automations watch-pr` em modo read-only; `harness-audit` passa a registrar `app_version`, `hook_notes` e `repos` com detector de sobreposição `setup` × `orca.yaml`.
