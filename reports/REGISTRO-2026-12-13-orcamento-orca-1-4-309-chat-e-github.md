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
---

# Análise e Otimização Pós-Update Orca 1.4.309

1. **Higiene pós-update:** plugin `huynhhuy1401.agent-inspector` (reativado no update `1.4.309`) desabilitado mantendo `7` plugins em execução; base refs fixadas em `Site` (`origin/master`) e raiz `.gemini` (`origin/main`).
2. **Automação GitHub:** `CI falhou — Site` reativada para `Fio` em modo 100% read-only alinhado ao contrato `orca_handoff_contract.schema.json`.
3. **Transporte Zero-PTY & Watch PR (`scripts/ops/orca_bridge.py`):** `_run_orca()` trata UTF-8 BOM do CLI `1.4.309`; `chat-send` envia direto via `orca agent send/wait/read` sem abrir terminal efêmero; `watch-pr` embrulha `orca automations watch-pr` em modo read-only; `harness-audit` passa a registrar `app_version`, `hook_notes` e `repos` com detector de sobreposição `setup` × `orca.yaml`.
