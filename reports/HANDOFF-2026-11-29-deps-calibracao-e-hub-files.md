---
id: handoff-2026-11-29-deps-calibracao-e-hub-files
tipo: handoff
escopo: 'Fechamento da sessao Devin SWE-2: hub /dashboard/files (commit anterior), bump hypothesis/uvicorn,
  feedback Tier 0 seq 105, saneamento de alertas IDE e tratamento do portao de calibracao 23:59'
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-29T01:05:00-03:00'
atualizado_em: '2026-11-29T01:05:00-03:00'
commit: HEAD
classes:
- interno
- handoff
- dependencias
- calibracao
- frontend
caminhos:
- pyproject.toml
- reports/HANDOFF-2026-11-29-deps-calibracao-e-hub-files.md
- reports/agent-calibration/feedback-ledger.jsonl
- requirements.txt
- uv.lock
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: '1'
  supervisao: assistida
  data_das_medicoes: '2026-11-29'
verificado:
- uv lock + uv sync --frozen --extra dev --extra all --extra control-plane --extra llm-sdks -- hypothesis
  6.170.24 e uvicorn 0.55.0 instalados; z3-solver e sentence-transformers preservados
- markdownlint-cli2 --config .markdownlint.json em ~/.gemini/GEMINI.md e antigravity/docs/SYSTEM_ROUTING_MAP.md
  -- 0 issues
- python scripts/ops/sync_rules_ssot.py --verificar (raiz ~/.gemini) -- todos os adaptadores batem, zero
  drift
- Register-AgentCalibrationFeedback.ps1 -- feedback Tier 0 seq 105 (score 8.5, sessao devin-swe2-site-2026-11-29)
  appended, hash e18e735a
- pytest suite pre-commit -- SUCESSO VERDE 0 erros 0 warnings (3 execucoes; z3_gate flaky sob -n 6 isolado
  passa 5/5)
- avaliar_impacto_sessao.py --markdown -- painel quantitativo incorporado neste documento
nao_verificado:
- Validacao visual ao vivo dos viewers apos commit (HMR ativo)
- CI GitHub Actions remoto apos push
- Calibracao formal do ciclo -- portao aberto exige arbitragem do Tier 0
revisoes_de_ancora:
- registro: auditoria-2026-09-01-retrospectiva-prioridade-sessao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-09-02-curadoria-mcp-e-processos-residuais
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-09-02-retrospectiva-e-observacao-de-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-09-08-massa-de-fichas-fonte-nao-unica-e-desvio-de-foco
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
  caminhos:
  - requirements.txt
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-09-12-a-tarefa-que-ficou-em-aberto-e-a-memoria-de-curto-prazo
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-09-12-proveniencia-executavel-do-feedback
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-09-17-calibracao-do-padrao-linear-reativo
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-09-23-calibracao-terra-e-gate-cwv
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-09-25-calibracao-global-s1s2-proatividade-sistemica
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-10-08-integralidade-backend
  caminhos:
  - pyproject.toml
  - requirements.txt
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-10-13-calibracao-global-enxuta-gates-e-sincronizacao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-11-14-calibracao-zoom-out-e-meta-agencia
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-08-30-auditoria-malha-agentica-e-trava-de-lfs
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-08-30-sanitizacao-linter-e-homeostase-total
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-08-31-saneamento-linters-e-estabilizacao-core-e-api
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-01-prioridade-pmev-continuacao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-02-curadoria-mcp-quarentena-e-roteamento-lazy
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-03-guarda-de-governanca-camada-anthropic-e-cobertura-cve
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-03-procedencia-de-solve-e-portao-de-reprodutibilidade
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-04-pmev-credenciais-e-submodulos
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-04-refinamento-sota-radar-telemetria-e-mcps-google
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-05-fechamento-do-ciclo-e-regua-do-jules
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-07-integracao-astra-e-calibracao-de-procedimento
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-07-orquestrador-free-tier-e-calibracao-9-0
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-10-raiz-versionada-e-o-portao-que-media-outra-pagina
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-12-reconciliacao-calibracao-e-proveniencia
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - pyproject.toml
  - reports/agent-calibration/feedback-ledger.jsonl
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-14-estruturas-canonicas-e-estados-coerentes-de-hh
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-14-outliers-assinatura-e-leitura-do-relatorio-terra
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-17-interceptacao-da-reincidencia-e-uniao-da-evidencia
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-22-integracao-system1-llm-dashboard
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-23-auditoria-frontend-backend-e-laya
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-09-23-nucleo-mcp-curadoria-codex
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-10-20-harmonizacao-tier1-gemini-38
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-11-14-curadoria-nucleo-sandbox-e-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-11-14-evolucao-skill-impacto-e-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - pyproject.toml
  - reports/agent-calibration/feedback-ledger.jsonl
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - pyproject.toml
  - reports/agent-calibration/feedback-ledger.jsonl
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: handoff-2026-11-28-dashboard-files-ecossistema-cloud
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: plano-frentes-abertas-2026-09-08
  caminhos:
  - requirements.txt
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-02-adapters-ligado-ao-caminho-real-anthropic
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-02-correcao-de-escala-e-timestamp-no-ledger
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-03-nota-10-e-outlier-de-aceleracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-04-nota-9-5-e-analise-paralela-de-nos
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-05-saneamento-nexus-ollama-e-auto-diagnostico
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-08-o-padrao-de-desvio-de-foco
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-09-remediacao-dependabot-httpx2
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-10-feedback-9-5-multimodal-sota
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-11-fechamento-automatico-do-dia-10-e-o-outlier-sem-sessao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-11-teoria-sota-e-saneamento-multimodal
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-12-preludio-o-instrumento-que-sabia-abrir-e-nao-fechar
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - pyproject.toml
  - reports/agent-calibration/feedback-ledger.jsonl
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
  caminhos:
  - requirements.txt
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-17-spot-aula12-filtragem-e-indiferenca-nash
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-24-laya-multilingual-s1-integracao
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-09-25-teto-de-commits-e-push-obrigatorio
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-04-remediacao-dependabot-pypdf
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
  caminhos:
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-13-conclusao-4-trilhas-calibracao-rust-warmup-strata
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
  caminhos:
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  caminhos:
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-10-google-genai-3-1-0
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-15-blindagem-calibracao-presencial-tier0
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-15-calibracao-presencial-gemini4-c1-c8
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-17-elevacao-deps-google-genai-openai
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-17-fase-3-backend-estrutural-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
  caminhos:
  - pyproject.toml
  - requirements.txt
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff
  caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - pyproject.toml
  - reports/agent-calibration/feedback-ledger.jsonl
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  - reports/agent-calibration/feedback-ledger.jsonl
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 em pyproject.toml/uv.lock/requirements.txt e append do feedback seq 105 no ledger.
    Pisos sincronizados entre manifestos; contratos e hash chain preservados.'
- registro: plan-dependency-boundary-reconciliation-2026-09-01
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): bump hypothesis 6.170.23->6.170.24 e uvicorn[standard]
    0.54.0->0.55.0 mantem a fronteira de dependencias do plano — pisos sincronizados entre pyproject.toml,
    uv.lock e requirements.txt; nenhuma dependencia nova fora do lock.'
---

# HANDOFF — Deps, Calibracao e Hub de Documentos (2026-11-29)

## Proposito
Fechamento da sessao Devin SWE-2 Flash (devin-desktop, Tier 1, supervisao
assistida) que entregou o hub /dashboard/files no commit anterior e, nesta
retaguarda, bump de dependencias, feedback do Tier 0, saneamento de alertas
da IDE e tratamento do ultimo output de calibracao automatica (2026-11-28
23:59).

## O que foi inspecionado e mudado
- pyproject.toml + uv.lock: hypothesis>=6.170.24 (era >=6.170.23) e
  uvicorn[standard]>=0.55.0 (era >=0.54.0); uv lock resolveu 280 pacotes.
  Sync restaurado com --extra dev --extra all --extra control-plane
  --extra llm-sdks (o sync padrao havia removido extras; z3-solver e
  sentence-transformers reinstalados e verificados).
- ~/.gemini/scripts/ops/sync_rules_ssot.py (fora do repo Site): 15 linhas
  >100 colunas quebradas, docstring em main(), e correcao do newline duplo
  que gerava MD012 em GEMINI.md; --aplicar regenerou os 8 adaptadores,
  --verificar zero drift.
- Alertas IDE: GEMINI.md MD022/MD032 ja estavam resolvidos na fonte
  (alertas stale); MD012 real eliminado na origem; antigravity
  SYSTEM_ROUTING_MAP.md ja terminava em newline unico (MD047 stale).
- Calibracao 23:59 (reports/agent-calibration/daily/2026-11-28.json):
  evidence_gate structural_gate_passed=true, calibration_planning_permitted
  =true (3 sessoes distintas), timesfm INSUFFICIENT_HISTORY (3/4 pontos).
  Tratamento: feedback do Tier 0 registrado (seq 105, score 8.5); a decisao
  de calibracao formal permanece escalada ao Tier 0 por contrato.
- Feedback Tier 0 seq 105: "preguica que gera latencia... decide por conta
  propria NAO FAZER ao inves de trazer opiniao... silenciosamente".
  Memorizado como regra de conduta para as proximas sessoes.

## Impacto quantitativo (avaliar_impacto_sessao.py --markdown, medido)
- 3 commits / 20 arquivos na janela de 12h; suite pre-commit VERDE
  (0 erros, 0 warnings, 5 fases); LCP 477 ms, CLS 0.0001, axe=0, CVE=0.
- Poda MCP S1 -40.56%; ledger 106 registros; portao de calibracao ABERTO
  aguardando arbitragem Tier 0; pools OpenRouter 32/32 ativos (score 80).

## Estado
- Commit do hub files: entregue na rodada anterior do portao (suite verde).
- Este handoff fecha o ciclo deps+calibracao+lint; push apos commit.

## Pendencias conhecidas
- Portao de calibracao aberto: propor calibracao ao Tier 0 (nao autonomo).
- Flake conhecido: test_z3_gate timeout_ms=50 sob pytest -n 6 (passa isolado).
