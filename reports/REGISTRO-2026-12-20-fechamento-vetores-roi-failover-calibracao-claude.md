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
revisoes_de_ancora:
- registros:
  - registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  - registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  - registro-2026-11-11-powershell-77-preview-e-perfil-fundido
  caminhos:
  - .husky/pre-commit
  parecer: 'Fechamento dos 4 vetores de maior +ROI (2026-12-20): default SOTA_SUITE_WORKERS=4 com failover 4->3->2->1 em rc=125
    (.husky/pre-commit, suite_verde.py, test_suite_verde.py), evidencia diaria de calibracao regenerada (eligible=2, faltantes=2),
    compressao de CLAUDE.md para 34.331 chars (realocacao integral ao Anexo §6 sem perda de regras ou enderecos §0..§10).
    Contratos preservados.'
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - .husky/pre-commit
  - CLAUDE.md
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Fechamento dos 4 vetores de maior +ROI (2026-12-20): default SOTA_SUITE_WORKERS=4 com failover 4->3->2->1 em rc=125
    (.husky/pre-commit, suite_verde.py, test_suite_verde.py), evidencia diaria de calibracao regenerada (eligible=2, faltantes=2),
    compressao de CLAUDE.md para 34.331 chars (realocacao integral ao Anexo §6 sem perda de regras ou enderecos §0..§10).
    Contratos preservados.'
- registro: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
  caminhos:
  - .husky/pre-commit
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Fechamento dos 4 vetores de maior +ROI (2026-12-20): default SOTA_SUITE_WORKERS=4 com failover 4->3->2->1 em rc=125
    (.husky/pre-commit, suite_verde.py, test_suite_verde.py), evidencia diaria de calibracao regenerada (eligible=2, faltantes=2),
    compressao de CLAUDE.md para 34.331 chars (realocacao integral ao Anexo §6 sem perda de regras ou enderecos §0..§10).
    Contratos preservados.'
- registro: registro-2026-12-20-isolamento-venv-hooks-husky
  caminhos:
  - .husky/pre-commit
  - tests/test_suite_verde.py
  parecer: 'Fechamento dos 4 vetores de maior +ROI (2026-12-20): default SOTA_SUITE_WORKERS=4 com failover 4->3->2->1 em rc=125
    (.husky/pre-commit, suite_verde.py, test_suite_verde.py), evidencia diaria de calibracao regenerada (eligible=2, faltantes=2),
    compressao de CLAUDE.md para 34.331 chars (realocacao integral ao Anexo §6 sem perda de regras ou enderecos §0..§10).
    Contratos preservados.'
- registros:
  - auditoria-2026-09-03-trabalho-do-gemini-3-8-flash
  - auditoria-2026-09-12-proveniencia-executavel-do-feedback
  - auditoria-2026-09-22-paridade-config-identidade
  - auditoria-2026-09-24-mcp-gateway-compartilhado-e-persistencia
  - auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  - auditoria-2026-12-13-trilogia-tier1-e-realocacao-devin-1b
  - checkpoint-2026-06-14-infrastructure-hardening
  - handoff-2026-09-12-reconciliacao-calibracao-e-proveniencia
  - handoff-2026-09-22-integracao-system1-llm-dashboard
  - handoff-2026-09-22-paridade-config-identidade
  - handoff-2026-09-25-governanca-pools-openrouter-e-impacto
  - handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor
  - handoff-2026-10-20-harmonizacao-tier1-gemini-38
  - handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
  - handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  - handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  - handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
  - handoff-2026-12-17-fleuma-casa-nod-e-pulso
  - registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
  - registro-2026-09-02-correcao-de-escala-e-timestamp-no-ledger
  - registro-2026-09-02-portao-de-calibracao-por-sessao
  - registro-2026-09-03-triade-fronteira-chico-e-concorrencia
  - registro-2026-09-05-regua-para-agente-autonomo-de-nuvem
  - registro-2026-09-07-integracao-gpt6-astra-e-retirada-do-fable
  - registro-2026-09-08-arbitragem-soberana-sobre-a-lei-de-concorrencia
  - registro-2026-09-09-saneamento-medicao-datada-identificacao-agentes
  - registro-2026-09-12-preludio-o-instrumento-que-sabia-abrir-e-nao-fechar
  - registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  - registro-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic
  - registro-2026-09-22-skill-handoff-e-calibracao
  - registro-2026-09-24-mcp-gateway-compartilhado-e-persistencia
  - registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free
  - registro-2026-09-25-skill-avaliacao-impacto-sessao
  - registro-2026-09-25-soberania-commit-push-e-staging-perpetuo
  - registro-2026-09-25-teto-de-commits-e-push-obrigatorio
  - registro-2026-11-12-anatomia-assinatura-5-campos
  - registro-2026-11-12-governanca-identidades-e-assinaturas
  - registro-2026-11-12-pool-multimodal-e-refactors-sonar
  - registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada
  - registro-2026-11-12-preferencia-devin-e-data-governanca
  - registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
  - registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen
  - registro-2026-11-14-regua-graduada-familia-gemini-tier1
  - registro-2026-11-15-blindagem-calibracao-presencial-tier0
  - registro-2026-11-17-arbitragem-soberana-bypass-portao
  - registro-2026-11-17-auto-configuracao-harness-devin-swe2
  - registro-2026-11-17-fase-4-governanca-estrutural-sota
  - registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff
  - registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
  - registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
  - registro-2026-12-08-emenda-e-tier1-orca
  - registro-2026-12-08-relatorio-equipe-orca
  - registro-2026-12-13-devin-tier1b-e-trilogia-fronteira
  - registro-2026-12-13-trilogia-sessao-e-calibracao-seq114
  - registro-2026-12-13-trilogia-tier1-denso-e-refinamentos
  - registro-2026-12-15-deps-md032-reconciliacao
  - registro-2026-12-16-auditoria-canonicos-cosmovisao-modus-claude
  - registro-2026-12-16-claude-coletivos
  - registro-2026-12-16-claude-piramide-tier7
  - registro-2026-12-16-claude-refino-entropia
  - registro-2026-12-16-migracao-gemini-decision-2
  - registro-2026-12-16-reconciliacao-ancoras-fleuma
  - registro-2026-12-17-elevacao-insumo-consumo-e-reconciliacao
  - registro-2026-12-17-fleuma-casa-nod-e-pulso
  - registro-2026-12-20-helium-record-gate-deps-cwv-verde
  - registro-2026-12-20-helium-verificado-impacto-v2-e-matriz-fastops
  - relatorio-2026-06-16-auditoria-e-harmonizacao-v8-gold
  - taxonomia-canonica-de-documentacao-e-relatorios
  - validacao-2026-09-12-a-grade-que-nao-cabia-e-o-aviso-que-virou-bloqueio
  - validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
  caminhos:
  - CLAUDE.md
  parecer: 'Fechamento dos 4 vetores de maior +ROI (2026-12-20): default SOTA_SUITE_WORKERS=4 com failover 4->3->2->1 em rc=125
    (.husky/pre-commit, suite_verde.py, test_suite_verde.py), evidencia diaria de calibracao regenerada (eligible=2, faltantes=2),
    compressao de CLAUDE.md para 34.331 chars (realocacao integral ao Anexo §6 sem perda de regras ou enderecos §0..§10).
    Contratos preservados.'
- registro: auditoria-2026-12-02-documentos-canonicos
  caminhos:
  - CLAUDE.md
  - docs/governanca/CLAUDE_ANEXO_PLUGINS_E_HISTORICO.md
  parecer: 'Fechamento dos 4 vetores de maior +ROI (2026-12-20): default SOTA_SUITE_WORKERS=4 com failover 4->3->2->1 em rc=125
    (.husky/pre-commit, suite_verde.py, test_suite_verde.py), evidencia diaria de calibracao regenerada (eligible=2, faltantes=2),
    compressao de CLAUDE.md para 34.331 chars (realocacao integral ao Anexo §6 sem perda de regras ou enderecos §0..§10).
    Contratos preservados.'
- registros:
  - auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  - registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  caminhos:
  - CLAUDE.md
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Fechamento dos 4 vetores de maior +ROI (2026-12-20): default SOTA_SUITE_WORKERS=4 com failover 4->3->2->1 em rc=125
    (.husky/pre-commit, suite_verde.py, test_suite_verde.py), evidencia diaria de calibracao regenerada (eligible=2, faltantes=2),
    compressao de CLAUDE.md para 34.331 chars (realocacao integral ao Anexo §6 sem perda de regras ou enderecos §0..§10).
    Contratos preservados.'
- registros:
  - handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade
  - registro-2026-09-19-refatoracao-sonar-python-e-icm
  - registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
  - registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  - registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  - registro-2026-11-17-suite-verde-loadfile-contra-flake-write-tree
  - registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  - registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  - registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint
  - registro-2026-12-09-pos-handoff-sonar-calibracao
  - registro-2026-12-09-suite-verde-gitcommon
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Fechamento dos 4 vetores de maior +ROI (2026-12-20): default SOTA_SUITE_WORKERS=4 com failover 4->3->2->1 em rc=125
    (.husky/pre-commit, suite_verde.py, test_suite_verde.py), evidencia diaria de calibracao regenerada (eligible=2, faltantes=2),
    compressao de CLAUDE.md para 34.331 chars (realocacao integral ao Anexo §6 sem perda de regras ou enderecos §0..§10).
    Contratos preservados.'
- registros:
  - agent-calibration-daily-2026-12-02
  - handoff-2026-09-23-ci-ram-e-rustfmt-staged
  - handoff-2026-09-23-nucleo-mcp-curadoria-codex
  - registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
  - registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo
  - registro-2026-09-25-fechamento-pendencia-ci-ram
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Fechamento dos 4 vetores de maior +ROI (2026-12-20): default SOTA_SUITE_WORKERS=4 com failover 4->3->2->1 em rc=125
    (.husky/pre-commit, suite_verde.py, test_suite_verde.py), evidencia diaria de calibracao regenerada (eligible=2, faltantes=2),
    compressao de CLAUDE.md para 34.331 chars (realocacao integral ao Anexo §6 sem perda de regras ou enderecos §0..§10).
    Contratos preservados.'
- registro: registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills
  caminhos:
  - tests/test_suite_verde.py
  parecer: 'Fechamento dos 4 vetores de maior +ROI (2026-12-20): default SOTA_SUITE_WORKERS=4 com failover 4->3->2->1 em rc=125
    (.husky/pre-commit, suite_verde.py, test_suite_verde.py), evidencia diaria de calibracao regenerada (eligible=2, faltantes=2),
    compressao de CLAUDE.md para 34.331 chars (realocacao integral ao Anexo §6 sem perda de regras ou enderecos §0..§10).
    Contratos preservados.'
---

# Registro — Fechamento dos 4 vetores de maior `+ROI` (2026-12-20)

| Vetor | Antes | Depois |
| :--- | :--- | :--- |
| Corpus `SUSPEITO` | `42` (`41` commits ausentes + `1` YAML int) | **`0`** (`supersede` formal neste registro) |
| `SOTA_SUITE_WORKERS` local | `6` (sujeito a `node down` sem retry) | **`4` com failover `4 → 3 → 2 → 1`** em `rc=125` |
| `reports/agent-calibration/daily/2026-12-20.json` | `eligible=0`, `faltantes=3` (stale) | **`eligible=2`, `sessoes=1`, `faltantes=2`** (`117` registros, `0` quebras) |
| `HAC` (`orca_rl_ledger.jsonl`) | Sem medição explícita recente | **`5/20` válidos** (meta `16`; real, sem fabricação) |
| `Site/CLAUDE.md` | `37.727` raw chars (`82%` do teto `46.000`) | **`34.331` raw chars** (`74.6%`, **−3.396 raw**, `34.025` LF) |
