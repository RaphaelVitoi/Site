---
id: registro-2026-12-13-upgrade-equipe-orca-5-pontos
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T06:30:00-03:00'
atualizado_em: '2026-12-13T06:30:00-03:00'
classes:
- codigo
- interno
- medido
verificado:
- 'ruff check e ruff format --check em scripts/ops/orca_bridge.py, scripts/ops/orca_worktree_bootstrap.py e tests/test_orca_upgrade.py: exit 0'
- 'pytest -q tests/test_orca_upgrade.py -o addopts="": 7 passed in 0.14s (SUCESSO VERDE)'
- 'python scripts/ops/orca_bridge.py memory-audit --json: status=ok, 8 bots auditados, warnings=0'
- 'python scripts/ops/orca_worktree_bootstrap.py --check --json: ok=true, dev_db_bytes=782336, dev_db_has_content=true, core_bare=false'
- 'python scripts/ops/orca_bridge.py status --json: ok=true, runtime=ready (1.4.308), open=0 em 8 bots, runs_with_open_tasks={}'
nao_verificado:
- 'dispatch vivo end-to-end contra orca_bridge.py dispatch com wait > 0 em uma sessao de trabalho real apos o commit'
- 'execucao de npm ci + uv sync dentro de um worktree novo criado pelo orca worktree create usando a receita atualizada do orca.yaml'
caminhos:
- .agents/skills/fractal-delegation/SKILL.md
- .worktreeinclude
- orca.yaml
- schemas/orca_handoff_contract.schema.json
- scripts/ops/orca_bridge.py
- scripts/ops/orca_worktree_bootstrap.py
- tests/test_orca_upgrade.py
revisoes_de_ancora:
- registro: registro-2026-12-08-canal-direto-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: adicao de fast-paths L1/L2/L3 (§6.1), RACI (§6.2) e invariante de memoria (§12) preserva integralmente o canal direto Aeris<->Tier 1.'
- registro: registro-2026-12-08-criterio-skill-metacognicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §9 e os criterios de promocao de skill nao foram alterados.'
- registro: registro-2026-12-08-emenda-e-tier1-orca
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: cadeia e substituicao entre pares do mesmo tier permanecem inalteradas.'
- registro: registro-2026-12-08-farol-guarda-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: gatilhos de guarda do Aeris seguem intactos; fast-path L1 habilita leitura direta sem alterar escalacao critica.'
- registro: registro-2026-12-08-reforco-calibrado
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §13 permanece integral; invariante de memoria em §12 apenas blinda contra re-injecao do union-merge do Orca.'
- registro: registro-2026-12-08-ritual-2330-aeris
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: ritual das 23:30 ganha teto operacional de 240 chars e auditoria automatica sem alterar a ordem ou papel do Aeris.'
- registro: registro-2026-12-08-skill-fractal-delegation
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  - .worktreeinclude
  - orca.yaml
  parecer: 'Mantido vigente: setup do orca.yaml passa a invocar orca_worktree_bootstrap.py (WAL-safe dev.db + env GIT_* isolado + UV_PROJECT_ENVIRONMENT local) mantendo exatamente a politica wait-for-setup e os segredos em .worktreeinclude.'
- registro: registro-2026-12-08-snapshot-saude-e-paralelismo
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §11 (ETA e paralelismo) segue intacto.'
- registro: registro-2026-12-12-governanca-frases-tier1
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: governanca das frases-essencia permanece inalterada em §12.'
- registro: registro-2026-12-12-kunstwollen-onboarding
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: papel preditivo e matriz de canais do Kunstwollen sao reforçados pela tabela RACI sem sobreposicao (§6.2).'
- registro: registro-2026-12-12-reconciliacao-arquitetura-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: acoplamentos de arquitetura preditiva permanecem integros.'
- registro: registro-2026-12-12-reconciliacao-upgrade-equipe
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: propagacao verificada e vice-lideranca do Ars seguem vigentes nos escopos L2/L3.'
- registro: registro-2026-12-13-disciplina-despacho-noturno-virtus
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: §7 (anuncio obrigatorio de nascimento, trava de inatividade Tier 0 e corte noturno) permanece intacto.'
- registro: registro-2026-12-12-blueprint-equipe-orca-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: blueprint da equipe Orca permanece compativel com o contrato tipado e os tres fast-paths.'
- registro: registro-2026-12-12-relatorio-arquitetura-predicao
  caminhos:
  - .agents/skills/fractal-delegation/SKILL.md
  parecer: 'Mantido vigente: relatorio de arquitetura preditiva permanece integro.'
---

# Upgrade Estrutural em 5 Pontos da Equipe Orca (`Orca v2`)

Evolução implementada sobre a topologia da Equipe Orca para viabilizar uso recorrente de alta eficiência pelo Tier 1:

1. **Ponte programática sem fricção de PTY (`scripts/ops/orca_bridge.py`):** cria e fecha automaticamente terminal efêmero próprio em `finally`, aceita payload estruturado por `--body-file -`, consulta `status` consolidado da frota e valida respostas em JSON.
2. **Fast-paths por classe de risco (`.agents/skills/fractal-delegation/SKILL.md` §6.1):** `L1` (1-hop read-only direto ao especialista), `L2` (execução focada + gate) e `L3` (pirâmide completa + `Kunstwollen` + propagação 6/6).
3. **Invariante de memória contra union-merge (`§12` + `orca_bridge.py memory-audit`):** preserva linhas `· from:` rastreadas pelo daemon do Orca `1.4.308`, impõe teto estrito de `240` chars para novas linhas em `MEMORY.md` e audita os 8 homes dos bots automaticamente.
4. **Contrato tipado + Fronteira única (`schemas/orca_handoff_contract.schema.json` + `§6.2`):** schema JSON Draft 2020-12 para envelopes `dispatchEnvelope` e retornos `handoffResponse` + matriz RACI sem sobreposição entre os 8 bots.
5. **Worktrees efêmeros determinísticos (`scripts/ops/orca_worktree_bootstrap.py` + `orca.yaml` + `.worktreeinclude`):** sanitiza as 9 variáveis `GIT_*` herdadas de hooks, fixa `UV_PROJECT_ENVIRONMENT=<wt>/.venv`, clona `frontend/prisma/dev.db` de forma atômica e WAL-safe via `sqlite3.backup()`, e audita pré-condições (`--check`).

Os supressores `# noqa: S404` / `# noqa: S603` em `scripts/ops/orca_bridge.py` e `scripts/ops/orca_worktree_bootstrap.py` cobrem exclusivamente chamadas diretas sem `shell=True` (`orca.exe`, `git`, `npm`, `uv`) com argumentos em lista explícita.
