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
---

# Reasoning Máximo Real e Barramento Cross-CLI via Mailbox Fio

1. **Reasoning no teto real do catálogo (`agent-model-catalog.db`):** `Virtus`, `Artifex`, `Kunstwollen`, `Ars`, `Fio` e `Aeris` elevados para `max`; `Sentinela` em `xhigh` (`nemotron-3.5-super-vl-free`) e `Argus` em `high` (`hy4-flash-free`), corrigindo os antigos `low`/`medium` no-ops.
2. **Trava 1 — Anti-loop (`orca_bridge.py` + `schemas/orca_handoff_contract.schema.json`):** todo envelope cross-CLI exige `request_id`, `origin_conductor` e `hop_count < max_hops` (`3` em `L1/L2`, `5` em `L3`).
3. **Trava 2 — Um executor por worktree (`worktree-leases.json`):** leitores em paralelo são livres (`read_only=True`); escritores concorrentes no mesmo worktree bloqueiam com orientação para `orca worktree create` + `orca_worktree_bootstrap.py`.
4. **Trava 3 — Contrato único (`dispatch_via_fio_mailbox` + `§6.4`):** condutores `agy`, `claude`, `devin`, `copilot`, `codex` e `hermes` operam sobre a mesma malha `Fio` e devolvem veredito no schema unificado; pools `:free` (OpenRouter/externos) atuam como segunda camada advisory/fallback.
