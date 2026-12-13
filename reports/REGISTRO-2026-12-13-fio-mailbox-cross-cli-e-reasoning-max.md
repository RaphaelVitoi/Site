---
id: registro-2026-12-13-fio-mailbox-cross-cli-e-reasoning-max
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T07:15:00-03:00'
atualizado_em: '2026-12-13T07:15:00-03:00'
classes:
- codigo
- governanca
- medido
verificado:
- 'agent-model-catalog.db validado e 8 bots atualizados no teto real via orca_bridge.py apply-fleet-models --profile optimized (6 em max, Sentinela xhigh, Argus high)'
- 'ruff check, ruff format --check, pytest -q tests/test_orca_upgrade.py, memory-audit --json, harness-audit --json e mailbox --dry-run aprovados'
nao_verificado:
- 'troca de mensagens cross-CLI ao vivo contra bot:Fio roteando para devin/claude/codex em turno real apos o commit'
caminhos:
- .agents/skills/fractal-delegation/SKILL.md
- schemas/orca_handoff_contract.schema.json
- scripts/ops/orca_bridge.py
- tests/test_orca_upgrade.py
revisoes_de_ancora:
- registro: registro-2026-12-08-canal-direto-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: barramento §6.4 preserva o canal direto Aeris<->Tier 1 e aplica anti-loop cross-CLI.'
- registro: registro-2026-12-08-criterio-skill-metacognicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §9 inalterado.'
- registro: registro-2026-12-08-emenda-e-tier1-orca
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: substituicao no mesmo tier e autoridade seguem intactas.'
- registro: registro-2026-12-08-farol-guarda-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: gatilhos de guarda do Aeris preservados.'
- registro: registro-2026-12-08-reforco-calibrado
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §13 inalterado.'
- registro: registro-2026-12-08-ritual-2330-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: coleta 23:30 do Aeris (agora em deepseek-v4.1-flash-free max) preservada.'
- registro: registro-2026-12-08-skill-fractal-delegation
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §6.4 formaliza barramento cross-CLI via Fio com as 3 travas e pool OpenRouter advisory.'
- registro: registro-2026-12-08-snapshot-saude-e-paralelismo
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §11 inalterado.'
- registro: registro-2026-12-12-governanca-frases-tier1
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: governanca das frases-essencia intacta.'
- registro: registro-2026-12-12-kunstwollen-onboarding
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: papel preditivo do Kunstwollen compativel com §6.4.'
- registro: registro-2026-12-12-reconciliacao-arquitetura-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: acoplamentos preditivos nao alterados.'
- registro: registro-2026-12-12-reconciliacao-upgrade-equipe
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: gate de fechamento e vice-lideranca do Ars mantidos.'
- registro: registro-2026-12-12-blueprint-equipe-orca-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: blueprint compativel com o barramento §6.4.'
- registro: registro-2026-12-12-relatorio-arquitetura-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: relatorio compativel com os tetos reais de reasoning.'
- registro: registro-2026-12-13-disciplina-despacho-noturno-virtus
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: trava noturna e anuncio de nascimento em §7 preservados.'
- registro: registro-2026-12-13-upgrade-equipe-orca-5-pontos
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - schemas/orca_handoff_contract.schema.json
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente: campos opcionais cross-CLI adicionados ao contrato v1.0 de forma retrocompativel.'
- registro: registro-2026-12-13-otimizacao-harness-orca-subagentes
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente: FLEET_MODEL_PROFILES calibrado ao teto real de reasoning medido no catalogo.'
---

# Reasoning Máximo Real e Barramento Cross-CLI via Mailbox Fio

1. **Reasoning no teto real do catálogo (`agent-model-catalog.db`):** `Virtus`, `Artifex`, `Kunstwollen`, `Ars`, `Fio` e `Aeris` elevados para `max`; `Sentinela` em `xhigh` (`nemotron-3.5-super-vl-free`) e `Argus` em `high` (`hy4-flash-free`), corrigindo os antigos `low`/`medium` no-ops.
2. **Trava 1 — Anti-loop (`orca_bridge.py` + `schemas/orca_handoff_contract.schema.json`):** todo envelope cross-CLI exige `request_id`, `origin_conductor` e `hop_count < max_hops` (`3` em `L1/L2`, `5` em `L3`).
3. **Trava 2 — Um executor por worktree (`worktree-leases.json`):** leitores em paralelo são livres (`read_only=True`); escritores concorrentes no mesmo worktree bloqueiam com orientação para `orca worktree create` + `orca_worktree_bootstrap.py`.
4. **Trava 3 — Contrato único (`dispatch_via_fio_mailbox` + `§6.4`):** condutores `agy`, `claude`, `devin`, `copilot`, `codex` e `hermes` operam sobre a mesma malha `Fio` e devolvem veredito no schema unificado; pools `:free` (OpenRouter/externos) atuam como segunda camada advisory/fallback.
