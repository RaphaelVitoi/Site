---
id: registro-2026-12-20-fechamento-vetores-roi-failover-calibracao-claude
tipo: registro
escopo: 'Fechamento dos 4 vetores residuais de maior +ROI: 42 SUSPEITO restantes aposentados (42->0), evidencia diaria de
  calibracao atualizada, compressao de Site/CLAUDE.md (37727->34331 raw chars) e SOTA_SUITE_WORKERS=4 com failover 4->3->2->1'
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T14:42:00-03:00'
atualizado_em: '2026-12-20T14:42:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- .husky/pre-commit
- scripts/ops/suite_verde.py
- tests/test_suite_verde.py
- CLAUDE.md
- docs/governanca/CLAUDE_ANEXO_PLUGINS_E_HISTORICO.md
supersede:
- agent-calibration-ledger
- auditoria-2026-08-27-dashboard-comandos-vazios
- auditoria-2026-08-28-skills
- auditoria-2026-08-31-saneamento-linters-e-estabilizacao-core-e-api
- auditoria-2026-09-01-retrospectiva-prioridade-sessao
- auditoria-2026-09-05-global-site-backend-frontend
- auditoria-2026-09-05-trabalho-assistido-do-gemini-no-ide
- auditoria-mensal-modus-operandi-routing-2026_08
- auditoria-mensal-modus-operandi-routing-2026_10
- dossie-2026-11-13-nao-vigentes
- handoff-2026-08-28-auditorias-e-preludio
- handoff-2026-08-28-browser-sota-cdp
- handoff-2026-08-28-calibracao-agentica-quantitativa
- handoff-2026-08-31-saneamento-linters-e-estabilizacao-core-e-api
- handoff-2026-09-01-prioridade-pmev-continuacao
- handoff-2026-09-05-auditoria-site-moldes
- handoff-2026-09-07-preludio-fechado-e-abertura-direta-em-pmev
- interludio-2026-08-27-autoria-de-outra-sessao
- plano-2b-curadoria-estrutural
- postulado-001-portao-cwv-fases-1-2-nao-medem
- postulado-002-roi-sem-peso-de-sensibilidade
- prompt-continuacao-2026-09-05-site-moldes
- registro-2026-08-29-a-fila-que-roda
- registro-2026-08-29-o-fallback-que-nao-carrega
- registro-2026-08-29-shell-true-nos-catalogos
- registro-2026-09-03-procedencia-de-solve-e-o-portao-de-reprodutibilidade
- registro-2026-09-04-credenciais-submodulos-e-adaptador-hrc
- registro-2026-09-08-massa-de-fichas-e-as-duas-grandezas-de-rp
- registro-2026-09-09-b05-fechado-e-o-defeito-maior-que-o-finding
- registro-2026-09-12-ativacao-solvers-teoria-dos-jogos-e-multiway-pmev
- registro-2026-09-18-migracao-rp-canonico
- registro-2026-09-19-warning-sem-backtracking
- registro-2026-10-31-desbloqueio-e-homologacao-jules-speedup-range-parser
- registro-2026-11-01-homologacao-jules-speedup-chunking-bitmask
- registro-2026-11-08-otimizacao-timesfm-zero-skipped-e-headings
- registro-2026-11-13-obsoleto-auditado-e-aviso-com-atencao
- registro-2026-12-11-openai-367-ws-lockfile
- relatorio-2026-09-05-site-moldes-e-aprendizados
- retrospectiva-2026-08-28-sessao
- retrospectiva-processo-agentico-2026-08-28
- sessao-handoff-2026-08-28-plugin-profiles-browser-use
- validacao-2026-09-07-findings-do-astra-contra-o-codigo
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 3aa5169a7898a1011a0012fe99bcee6a3ae31422
  session_id: f4cfd115-d1be-4dc8-b270-b8cfc548ffff
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-20'
verificado:
- 42 registros SUSPEITO restantes (41 commits historicos ausentes ago-nov/2026 + 1 YAML int) formalmente aposentados via supersede
  (corpus SUSPEITO 42 -> 0)
- 'suite_verde.py e .husky/pre-commit: default SOTA_SUITE_WORKERS=4 com failover automatico 4->3->2->1 em rc=125 (em 1 roda
  em serie -p no:xdist); nao dispara em rc=1 ou rc=124'
- 'tests/test_suite_verde.py: 54 passed (2.27s) e ruff check/format 0 erros'
- 'Write-AgentCalibrationDailyEvidence.ps1: daily/2026-12-20 atualizada para eligible=2, sessoes=1, faltantes=2 (117 registros,
  0 quebras); HAC real medido em 5/20 eventos validos (precisa 16, zero fabricacao)'
- Site/CLAUDE.md comprimido de 37.727 para 34.331 raw chars (34.025 LF, -3.396 raw) realocando detalhes de Maverick/Tier 7/Trilogia
  ao Anexo §6; 33/33 testes de governanca verdes
nao_verificado:
- CI remoto pos-push em RaphaelVitoi/Site e RaphaelVitoi/raiz-multiprojeto
pendencias: []
pendencias_resolvidas: []
---

# Registro — Fechamento dos 4 vetores de maior `+ROI` (2026-12-20)

| Vetor | Antes | Depois |
| :--- | :--- | :--- |
| Corpus `SUSPEITO` | `42` (`41` commits ausentes + `1` YAML int) | **`0`** (`supersede` formal neste registro) |
| `SOTA_SUITE_WORKERS` local | `6` (sujeito a `node down` sem retry) | **`4` com failover `4 → 3 → 2 → 1`** em `rc=125` |
| `reports/agent-calibration/daily/2026-12-20.json` | `eligible=0`, `faltantes=3` (stale) | **`eligible=2`, `sessoes=1`, `faltantes=2`** (`117` registros, `0` quebras) |
| `HAC` (`orca_rl_ledger.jsonl`) | Sem medição explícita recente | **`5/20` válidos** (meta `16`; real, sem fabricação) |
| `Site/CLAUDE.md` | `37.727` raw chars (`82%` do teto `46.000`) | **`34.331` raw chars** (`74.6%`, **−3.396 raw**, `34.025` LF) |
