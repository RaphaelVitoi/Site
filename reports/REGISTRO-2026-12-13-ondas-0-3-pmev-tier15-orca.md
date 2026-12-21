---
id: registro-2026-12-13-ondas-0-3-pmev-tier15-orca
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T14:52:00-03:00'
atualizado_em: '2026-12-13T15:30:00-03:00'
classes:
- codigo
- governanca
- medido
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-12-13'
caminhos:
- .claude/GOVERNANCA/COSMOVISAO.md
- .claude/agent-memory/tinsel-alpha/MEMORY.md
- .claude/agent-memory/virtus/MEMORY.md
- .claude/agents/virtus.md
- .claude/goldfish/modus-operandi-codebase.md
- .claude/goldfish/modus-operandi-structural.md
- .claude/goldfish/modus-operandi-style.md
- .claude/goldfish/raiz-claude-codebase.md
- .claude/goldfish/raiz-claude-structural.md
- .claude/goldfish/raiz-claude-style.md
- .claude/goldfish/site-claude-codebase.md
- .claude/goldfish/site-claude-structural.md
- .claude/goldfish/site-claude-style.md
- .husky/pre-push
- CLAUDE.md
- api/v1/handlers_pmev_frontier.py
- api/v1/server.py
- core/game_theory_schemas.py
- data/ESTADO_DE_ROTEAMENTO.json
- data/agent_identities.json
- data/agents_manifest.json
- data/model_catalog.json
- data/pmev_evidence_bundle.v1.json
- data/pmev_hypotheses.json
- docs/designs/ROADMAP_REESTRUTURACAO_E_PARADIGMAS_PMEV.md
- docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md
- engine/pmev_empirical_feeder.py
- engine/pmev_falsification.py
- engine/pmev_hypotheses.py
- engine/pmev_hypothesis_solver_bridge.py
- engine/pmev_late_registration.py
- frontend/src/components/benchmark/BenchmarkPmevContent.tsx
- frontend/src/lib/pmev-benchmark-hub.ts
- frontend/src/lib/pmevEvidenceContract.ts
- frontend/src/tests/library/pmevEvidenceContract.test.ts
- llm/routing.py
- llm/routing_policy.py
- pyproject.toml
- scripts/ops/orca_bridge.py
- scripts/ops/suite_verde.py
- scripts/validation/executar_evidencia_pmev.py
- tests/control_plane/test_z3_gate.py
- tests/test_api_pmev_frontier_e2e.py
- tests/test_arbitrator.py
- tests/test_architectural_stress_and_failover.py
- tests/test_cwv_gate_amostragem_ttfb.py
- tests/test_orca_upgrade.py
- tests/test_pmev_empirical_feeder.py
- tests/test_pmev_hypotheses.py
- tests/test_pmev_hypothesis_solver_bridge.py
- tests/test_routing_policy.py
- tests/test_suite_verde.py
- tests/test_tensor_engine.py
verificado:
- 'Onda 0: @virtus (20o agente, Tier 1.5) registrada e sync_agents_reality.ps1 ->
  [OK] Simetria SOTA; delimitadores KaTeX restaurados em Site/CLAUDE.md e .claude/goldfish/*.md'
- 'Onda 1-2: pmev_empirical_feeder.py (18.476 torneios -> 9.313 NLHE elegiveis ->
  9.268 com finish -> 1.114.201 maos pareadas) + pmev_hypothesis_solver_bridge.py
  (MLE OOS k=2 vs k=3 e H12 k=3 vs k=6 auditados por bot:Ars com verdict=pass), bundle
  SHA 0e64737125d343163fe08e2deccb1a694baf67e2ca13a98e8091d14e2bdd3d22 em 35.5s'
- 'Onda 3: GET /api/v1/pmev/evidence e POST /api/v1/pmev/falsify + /benchmark-pmev
  Secao V + Fase 6 do Roadmap; pytest 10 suites -> 134 passed in 123.33s (0 erros,
  0 warnings); Jest 4 suites -> 14 passed; ruff check/format e tsc/eslint verdes'
- 'Suite Amarela: isolados 7 testes (Z3 latency + 6 skipped SIMD/Rust/CWV) com @pytest.mark.suite_amarela
  em pytest -m not suite_amarela; tests/test_suite_verde.py (50/50) e suite_verde.py
  amarela (1 passed, 6 skipped, 0 errors); .husky/pre-push ordena check-head seguido
  de amarela'
nao_verificado:
- Hipoteses H2 (Kim 2025) e H11 (estudo cego controlado com pros) mantidas em sem_evidencia
  por ausencia de dados externos
- Execucao da suite global irrestrita alem das 10 suites Pytest e 4 suites Jest direcionadas
  desta entrega
---
# Ondas 0-3: Equipe Orca Tier 1.5, Feeder 100% HM2 <-> Solvers H1-H12 e Consumidores REST/UI

Registro central consolidando as Ondas 0-3 (Virtus Tier 1.5 como 20o agente canonico, saneamento de delimitadores KaTeX pos-lint da Tinsel, estratificacao ortogonal de 100% dos torneios NLHE elegiveis do corpus HM2, ponte MLE OOS auditada por `bot:Ars`, endpoints REST `/api/v1/pmev/evidence` e `/api/v1/pmev/falsify`, Secao V de `/benchmark-pmev` e Fase 6 do Roadmap), juntamente com a reconciliacao formal das ancoras vigentes tocadas.
