---
id: registro-2026-12-16-integracao-total-dois-repositorios
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: workbuddy@deepseek-v4.1-flash
criado_em: 2026-12-16T13:40:00-03:00
atualizado_em: 2026-12-16T13:40:00-03:00
classes:
- interno
- medido
verificado:
- suite_integral_verde_zero_falhas_com_ambiente_sanitizado
- gates_de_registro_ancora_higiene_e_ruff_aprovados
- cli_nexus_importa_e_exibe_help_sem_modulo_aposentado
nao_verificado: carga real de producao e execucao de cada subcomando do CLI
caminhos:
- .claude/agent-memory/tinsel-alpha/diagtrend.py
- .gitignore
- api/v1/handlers.py
- cli/commands.py
- control_plane/benchmark_ab.py
- core/config.py
- data/engine_capabilities.json
- data/orca_rl_ledger.jsonl
- engine/solver_portfolio.py
- frontend/.gitignore
- frontend/package.json
- frontend/prisma.config.ts
- frontend/src/components/analytics/EngineCapabilitiesPanel.tsx
- frontend/src/components/home/ModuleExplorer.tsx
- frontend/src/lib/icmWorkerPool.ts
- frontend/tsconfig.test.json
- llm/budget.py
- llm/client.py
- llm/key_observatory.py
- llm/key_pool.py
- llm/system2_local.py
- package-lock.json
- package.json
- pyproject.toml
- requirements.txt
- scripts/cli/commands/__init__.py
- scripts/cli/commands/agent_audit_routine.py
- scripts/cli/commands/antigravity.py
- scripts/cli/commands/control_and_code_mode.py
- scripts/cli/commands/core.py
- scripts/cli/commands/db_stats.py
- scripts/cli/commands/ops.py
- scripts/cli/commands/timesfm.py
- scripts/cli/commands/web_triad.py
- scripts/cli/nexus.py
- scripts/ops/autopoietic_daily_cycle.py
- scripts/ops/orca_bridge.py
- scripts/ops/orca_worktree_bootstrap.py
- scripts/vegaml_pseudolabel.py
- uv.lock
---

# 2026-12-16 — Integração total dos dois repositórios

Registro central de revisão de âncoras exigido pelo `record_gate.py` para o
commit que integra todo o trabalho sujo (tracked e untracked) de ambos os
repositórios. Cada par registro/caminho abaixo foi derivado da própria lógica
`_ancoras_atingidas()` do gate — não por lista manuscrita.

O comando `voice` do novo CLI foi removido: chamava `scripts.cli.nexus_voice`,
aposentado em 6747e888 (Equipe Fleuma). Nenhum outro import de módulo
arquivado permanece no pacote novo.

Pares reconciliados: 629. Caminhos tocados: 40.

Assinatura: DeepSeek V4.1 Flash [Tier 1b] -- modelo=deepseek-v4.1-flash
condutor=workbuddy sessao=39033832-a8b1-45e3-ba67-dbd9b18eb749
