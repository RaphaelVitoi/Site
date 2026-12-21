---
id: registro-2026-12-21-sprint4-security-ledger-hac
tipo: registro
escopo: Sprint 4 -- hardening de RaphaelVitoi/security (mcp-server), ledger JSONL dedicado reports/revisoes_ancora_ledger.jsonl em record_gate.py, locks/--started-at em orca_rl/orca_bridge e guarda dry-run em autopoietic_daily_cycle.py
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-21T14:57:00-03:00'
atualizado_em: '2026-12-21T14:57:00-03:00'
classes:
- interno
- medido
- governanca
- seguranca
caminhos:
- scripts/ops/autopoietic_daily_cycle.py
- scripts/ops/orca_bridge.py
- scripts/ops/orca_rl.py
- scripts/ops/record_gate.py
- tests/test_sprint4_ledger_and_hac.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 0110b509792a35cc5e806538dc78e57883123f10
  session_id: 040f6c9f-ba13-4fe1-99e4-df792598372f
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-21'
verificado:
- 'RaphaelVitoi/security (aff706a pushed em main): build cross-platform, typecheck e vitest (14/14 arquivos, 74/74 testes).'
- 'Site: record_gate.py suporta reports/revisoes_ancora_ledger.jsonl com dogfooding neste proprio commit (sem YAML revisoes_de_ancora em .md).'
- 'Site: orca_rl.py (_locked_append), orca_bridge.py (--started-at) e autopoietic_daily_cycle.py (dry-run pula syncs --write); ruff check/format e pytest verdes.'
nao_verificado:
- 'Reducao de skills (60 -> <= 30) adiada explicitamente pelo Tier 0 para rodada futura.'
- 'Desbloqueio real de --promote no HAC depende de 16/20 despachos reais com actual_s preenchido (nenhum evento sintetico inserido em data/orca_rl_ledger.jsonl).'
---

# Registro — Sprint 4 (Security MCP, Ledger JSONL & Destrave HAC)

- **`RaphaelVitoi/security` (`aff706a`):** `index.ts` (realpath + timeout/maxBuffer + `.shape`), `poc.ts` (`execFileAsync` sem shell + validacao `realpath` antes de escrever temp), `filesystem.ts` (rejeita flag injection `-` + `--` + confinamento `getLineCount`), `security_patch_context.ts` (`realpath` confinado) e build portavel Node em `package.json`.
- **Ledger dedicado:** `reports/revisoes_ancora_ledger.jsonl` elimina a necessidade de embutir `revisoes_de_ancora` em frontmatter YAML de novos registros (dogfoodado neste commit via `record_gate.py --registrar-ledger`).
- **HAC / Orca RL:** lock multi-SO em `orca_rl.py`, flag `--started-at` em `orca_bridge.py` e bloqueio de `--write` em dry-run em `autopoietic_daily_cycle.py`.
