---
id: registro-2026-12-04-s1-cascade-evolucao-4-pilares
tipo: registro
escopo:
  Site -- evolucao do S1 Cascade em 4 pilares - escalonamento parcial
  (unsettled_only) com merge por pergunta, cache LRU+TTL e decide_s1_batch no
  motor; expansao do catalogo para 8 packs / 35 questoes; bancada
  /templo/s1-cascade com QuestionBuilder multi-pack, modo batch, gold labels e
  telemetria; pseudo-labels dos 5 packs novos (876 exemplos) e recalibracao de
  vegaml_calibration.json + vegaml_review_bands.json (33 questoes)
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-12-04T03:26:57-03:00"
atualizado_em: "2026-12-04T03:26:57-03:00"
commit: HEAD
classes:
  - interno
  - registro
  - s1-cascade
  - vegaml
  - frontend
caminhos:
  - api/v1/handlers.py
  - api/v1/handlers_s1.py
  - api/v1/server.py
  - core/decision_roi_engine.py
  - frontend/src/app/(lab)/templo/s1-cascade/page.tsx
  - frontend/src/app/(lab)/templo/s1-cascade/types.ts
  - frontend/src/app/(lab)/templo/s1-cascade/QuestionBuilder.tsx
  - frontend/src/app/(lab)/templo/s1-cascade/BatchRunnerPanel.tsx
  - frontend/src/app/(lab)/templo/s1-cascade/GoldLabelPanel.tsx
  - frontend/src/app/api/sota/s1/batch/route.ts
  - frontend/src/app/api/sota/s1/gold/route.ts
  - frontend/src/app/api/sota/s1/packs/route.ts
  - frontend/src/app/api/sota/s1/probe/route.ts
  - frontend/src/constants/s1-question-packs.json
  - llm/gemini_decisions.py
  - llm/laya_bridge.py
  - llm/s1_packs.py
  - scripts/vegaml_calibrate.py
  - scripts/vegaml_pseudolabel.py
  - tests/test_s1_cascade_evolution.py
  - tests/conftest.py
  - data/vegaml_calibration.json
  - data/vegaml_review_bands.json
  - data/vegaml_pseudo_design-ui.jsonl
  - data/vegaml_pseudo_design-ui.pending.jsonl
  - data/vegaml_pseudo_memory-rag.jsonl
  - data/vegaml_pseudo_memory-rag.pending.jsonl
  - data/vegaml_pseudo_pmev-icm.jsonl
  - data/vegaml_pseudo_pmev-icm.pending.jsonl
  - data/vegaml_pseudo_roi-curation.jsonl
  - data/vegaml_pseudo_roi-curation.pending.jsonl
  - data/vegaml_pseudo_security-governance.jsonl
  - data/vegaml_pseudo_security-governance.pending.jsonl
  - data/vegaml_pseudo_control-plane.jsonl
  - data/vegaml_pseudo_control-plane.pending.jsonl
  - data/vegaml_pseudo_poker.jsonl
  - data/vegaml_pseudo_poker.pending.jsonl
  - data/vegaml_pseudo_support.jsonl
  - data/vegaml_pseudo_support.pending.jsonl
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - reports/REGISTRO-2026-12-04-s1-cascade-evolucao-4-pilares.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: 1
  supervisao: assistida
  data_das_medicoes: "2026-12-04"
verificado:
  - "pytest tests/test_s1_cascade_evolution.py tests/test_gemini_decisions.py
    tests/test_s1_probe_and_pipeline.py: 73 passed; suite ampliada
    (vegaml/laya/roi): 66 passed apos reexecucao (1 segfault nativo transitorio
    torch/tqdm, exit 139, flake nao regressao)."
  - "pytest focal pos-revisao (test_s1_cascade_evolution +
    test_gemini_decisions): 63 passed em 14.02s, zero warnings."
  - "tsc --noEmit -p frontend/tsconfig.json limpo; eslint limpo em s1-cascade/ e
    api/sota/s1/; GET /templo/s1-cascade HTTP 200 no dev server."
  - "Backend :17042 reiniciado com CHICO_VEGAML_LOCAL=1 e CHICO_VEGAML_THREADS=1
    (.env, gitignored); probe ao vivo engine=vegaml-0.8b
    implementation_level=trained-model com banda de revisao 0.545 aplicada por
    chamada (load_review_bands rele o arquivo a cada uso, sem restart)."
  - "Pseudo-labels drenados: +565 linhas nesta rodada; dataset total 876
    exemplos rotulados cobrindo 33 questoes em 8 packs; .pending.jsonl preservam
    ~1400 states dos 3 packs antigos para rerun sem custo de geracao."
  - "vegaml_calibrate.py --include-gold --target-precision 0.95 sobre 876
    exemplos: vegaml_calibration.json v832ceabc3172 e vegaml_review_bands.json
    regravados (33 thresholds; reachable=false na maioria por amostra fina de
    25-145 ex/questao -- melhor esforco)."
  - "Hermeticidade restaurada: fixture autouse em tests/conftest.py forca
    CHICO_VEGAML_LOCAL=0 por teste -- .env do host liga a flag e load_env() a
    injeta em os.environ, o que carregava o reader 0.8B real e derrubava 13
    testes legados de test_gemini_decisions.py na suite -n 6 (mock_create 0
    chamadas). Pos-fix: 80 passed em test_gemini_decisions + test_vegaml_bridge
    + test_s1_cascade_evolution em 13.77s."
  - "Revisao manual do diff: handlers_s1.py valida pack_id via regex
    ^[a-z0-9_-]{1,40}$ (sem path traversal), batch limitado a 100 itens,
    concorrencia clamp 1-16, expected subset de questions; decide_s1_batch isola
    falha por item; cache LRU+TTL opt-in (use_cache) e exclui input multimodal;
    merge parcial preserva proveniencia por questao."
  - "Endpoints registrados em server.py: GET+POST /api/v1/s1/packs (POST por
    limitacao do proxy encaminharAoNexus), POST /s1/batch, POST /s1/gold; rotas
    Next /api/sota/s1/{probe,packs,batch,gold} com auth de sessao."
nao_verificado:
  - "Gold labels reais: data/vegaml_gold_*.jsonl ainda nao existem; acumulam via
    bancada /templo/s1-cascade e entram no proximo fit via --include-gold."
  - "Amostra por questao dos packs novos segue fina (25-60 exemplos); bandas
    reachable=false sao melhor esforco ate mais dados."
  - "ECS de algumas questoes pioraram apos temperatura (multiway_complexity
    0.31->0.42, should_persist_memory 0.22->0.27) -- revisar em recalibracao
    futura com gold labels."
  - "Portoes de pre-commit (CWV/A11y/CVE/SRI/higiene) executados pelo hook no
    ato do commit, fora desta medicao manual."
pendencias_resolvidas: []
revisoes_de_ancora:
  - registro: plan-dependency-boundary-reconciliation-2026-09-01
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. A fronteira de dependencias do plano permanece valida: nenhum pacote
      novo, nenhuma remocao, apenas bumps de versao. Ancora e invariantes
      preservados."
  - registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
    caminhos:
      - requirements.txt
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: auditoria-2026-09-24-laya-multilingual-s1
    caminhos:
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: auditoria-2026-10-08-integralidade-backend
    caminhos:
      - api/v1/handlers.py
      - pyproject.toml
      - requirements.txt
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados. Revisado em 2026-12-04 (Devin
      SWE-2 Flash): evolucao do S1 Cascade -- escalonamento parcial
      unsettled_only com merge por questao, cache LRU+TTL opt-in,
      decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade (builder,
      batch, gold labels, telemetria) e recalibracao vegaml (876 exemplos, 33
      bandas). Contratos publicos preservados: decide_s1 manteve assinatura
      (novos kwargs opcionais), endpoints novos sao aditivos em server.py.
      Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora e
      invariantes preservados."
  - registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
    caminhos:
      - api/v1/handlers.py
      - api/v1/server.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
    caminhos:
      - pyproject.toml
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: handoff-2026-09-22-integracao-system1-llm-dashboard
    caminhos:
      - api/v1/handlers.py
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: handoff-2026-09-24-laya-gpu-homologacao-e-solver-bridge
    caminhos:
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: handoff-2026-09-24-laya-multilingual-s1-integracao
    caminhos:
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: handoff-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - api/v1/handlers.py
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados. Revisado em 2026-12-04 (Devin
      SWE-2 Flash): evolucao do S1 Cascade -- escalonamento parcial
      unsettled_only com merge por questao, cache LRU+TTL opt-in,
      decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade (builder,
      batch, gold labels, telemetria) e recalibracao vegaml (876 exemplos, 33
      bandas). Contratos publicos preservados: decide_s1 manteve assinatura
      (novos kwargs opcionais), endpoints novos sao aditivos em server.py.
      Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora e
      invariantes preservados."
  - registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: handoff-2026-11-14-decision1-laya-s1-s2-e-ancoras
    caminhos:
      - llm/gemini_decisions.py
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos:
      - api/v1/handlers.py
      - api/v1/server.py
      - llm/gemini_decisions.py
      - llm/laya_bridge.py
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados. Revisado em 2026-12-04 (Devin
      SWE-2 Flash): evolucao do S1 Cascade -- escalonamento parcial
      unsettled_only com merge por questao, cache LRU+TTL opt-in,
      decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade (builder,
      batch, gold labels, telemetria) e recalibracao vegaml (876 exemplos, 33
      bandas). Contratos publicos preservados: decide_s1 manteve assinatura
      (novos kwargs opcionais), endpoints novos sao aditivos em server.py.
      Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora e
      invariantes preservados."
  - registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
    caminhos:
      - api/v1/handlers.py
      - api/v1/server.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - llm/laya_bridge.py
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados. Revisado em 2026-12-04 (Devin
      SWE-2 Flash): evolucao do S1 Cascade -- escalonamento parcial
      unsettled_only com merge por questao, cache LRU+TTL opt-in,
      decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade (builder,
      batch, gold labels, telemetria) e recalibracao vegaml (876 exemplos, 33
      bandas). Contratos publicos preservados: decide_s1 manteve assinatura
      (novos kwargs opcionais), endpoints novos sao aditivos em server.py.
      Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora e
      invariantes preservados."
  - registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
      - llm/laya_bridge.py
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados. Revisado em 2026-12-04 (Devin
      SWE-2 Flash): evolucao do S1 Cascade -- escalonamento parcial
      unsettled_only com merge por questao, cache LRU+TTL opt-in,
      decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade (builder,
      batch, gold labels, telemetria) e recalibracao vegaml (876 exemplos, 33
      bandas). Contratos publicos preservados: decide_s1 manteve assinatura
      (novos kwargs opcionais), endpoints novos sao aditivos em server.py.
      Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora e
      invariantes preservados."
  - registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
    caminhos:
      - llm/gemini_decisions.py
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: handoff-2026-11-28-dashboard-files-ecossistema-cloud
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: handoff-2026-11-29-deps-calibracao-e-hub-files
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: handoff-2026-12-01-remediacao-sonar-pyrefly-s1
    caminhos:
      - api/v1/handlers.py
      - frontend/src/app/(lab)/templo/s1-cascade/page.tsx
      - llm/laya_bridge.py
      - scripts/vegaml_pseudolabel.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: plano-frentes-abertas-2026-09-08
    caminhos:
      - requirements.txt
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: plano-laya-integracao-s1s2-pmev-2026-09-20
    caminhos:
      - llm/laya_bridge.py
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados. Revisado em 2026-12-04 (Devin
      SWE-2 Flash): evolucao do S1 Cascade -- escalonamento parcial
      unsettled_only com merge por questao, cache LRU+TTL opt-in,
      decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade (builder,
      batch, gold labels, telemetria) e recalibracao vegaml (876 exemplos, 33
      bandas). Contratos publicos preservados: decide_s1 manteve assinatura
      (novos kwargs opcionais), endpoints novos sao aditivos em server.py.
      Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil
    caminhos:
      - api/v1/handlers.py
      - api/v1/server.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-07-procedencia-do-timesfm-e-json-do-cli
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-08-auditoria-de-tipagem-e-recorte-do-fingerprint
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-09-appkey-lida-por-string-e-a-fronteira-de-autoridade
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-09-remediacao-dependabot-httpx2
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
    caminhos:
      - api/v1/handlers.py
      - api/v1/server.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
    caminhos:
      - api/v1/handlers.py
      - api/v1/server.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
    caminhos:
      - requirements.txt
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-19-loopback-e-visualizador-pdf-chrome
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-19-universal-document-viewer-e-seguranca-csp-pdf
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-23-evolucao-pendencias-laya-e-tarefas
    caminhos:
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
    caminhos:
      - api/v1/handlers.py
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-24-laya-gpu-homologacao-e-solver-bridge
    caminhos:
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-09-24-laya-multilingual-s1-integracao
    caminhos:
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
    caminhos:
      - api/v1/handlers.py
      - api/v1/server.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-10-04-remediacao-dependabot-pypdf
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
    caminhos:
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - api/v1/handlers.py
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados. Revisado em 2026-12-04 (Devin
      SWE-2 Flash): evolucao do S1 Cascade -- escalonamento parcial
      unsettled_only com merge por questao, cache LRU+TTL opt-in,
      decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade (builder,
      batch, gold labels, telemetria) e recalibracao vegaml (876 exemplos, 33
      bandas). Contratos publicos preservados: decide_s1 manteve assinatura
      (novos kwargs opcionais), endpoints novos sao aditivos em server.py.
      Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-13-conclusao-4-trilhas-calibracao-rust-warmup-strata
    caminhos:
      - api/v1/server.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
    caminhos:
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade
    caminhos:
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
      - api/v1/server.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-10-19-saneamento-sonarqube-timesfm-e-a11y
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-10-19-verificacao-neural-timesfm-e-evolucao-ecossistema
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
    caminhos:
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
    caminhos:
      - pyproject.toml
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-08-saneamento-pure-ascii-timesfm-e-handlers
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-10-google-genai-3-1-0
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
    caminhos:
      - pyproject.toml
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
    caminhos:
      - llm/gemini_decisions.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-11-12-pool-multimodal-e-refactors-sonar
    caminhos:
      - llm/gemini_decisions.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-11-12-review-sweeps-endurecimento-sota
    caminhos:
      - llm/gemini_decisions.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
    caminhos:
      - pyproject.toml
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
    caminhos:
      - llm/gemini_decisions.py
      - llm/laya_bridge.py
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados. Revisado em 2026-12-04 (Devin
      SWE-2 Flash): evolucao do S1 Cascade -- escalonamento parcial
      unsettled_only com merge por questao, cache LRU+TTL opt-in,
      decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade (builder,
      batch, gold labels, telemetria) e recalibracao vegaml (876 exemplos, 33
      bandas). Contratos publicos preservados: decide_s1 manteve assinatura
      (novos kwargs opcionais), endpoints novos sao aditivos em server.py.
      Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-14-refino-laya-tracker-e-furb110
    caminhos:
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-14-stitch-skills-tsconfig-e-refatoracoes-sonar
    caminhos:
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
    caminhos:
      - llm/gemini_decisions.py
      - llm/laya_bridge.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-17-auditoria-fortificacao-backend-5-fases
    caminhos:
      - api/v1/handlers.py
      - api/v1/server.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-11-17-elevacao-deps-google-genai-openai
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-17-fase-3-backend-estrutural-sota
    caminhos:
      - api/v1/handlers.py
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados. Revisado em 2026-12-04 (Devin
      SWE-2 Flash): evolucao do S1 Cascade -- escalonamento parcial
      unsettled_only com merge por questao, cache LRU+TTL opt-in,
      decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade (builder,
      batch, gold labels, telemetria) e recalibracao vegaml (876 exemplos, 33
      bandas). Contratos publicos preservados: decide_s1 manteve assinatura
      (novos kwargs opcionais), endpoints novos sao aditivos em server.py.
      Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
      - pyproject.toml
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
    caminhos:
      - pyproject.toml
      - requirements.txt
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
    caminhos:
      - api/v1/handlers.py
      - llm/gemini_decisions.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - llm/laya_bridge.py
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados. Revisado em 2026-12-04 (Devin
      SWE-2 Flash): evolucao do S1 Cascade -- escalonamento parcial
      unsettled_only com merge por questao, cache LRU+TTL opt-in,
      decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade (builder,
      batch, gold labels, telemetria) e recalibracao vegaml (876 exemplos, 33
      bandas). Contratos publicos preservados: decide_s1 manteve assinatura
      (novos kwargs opcionais), endpoints novos sao aditivos em server.py.
      Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
    caminhos:
      - api/v1/handlers.py
      - api/v1/server.py
      - core/decision_roi_engine.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
      - llm/laya_bridge.py
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados. Revisado em 2026-12-04 (Devin
      SWE-2 Flash): evolucao do S1 Cascade -- escalonamento parcial
      unsettled_only com merge por questao, cache LRU+TTL opt-in,
      decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade (builder,
      batch, gold labels, telemetria) e recalibracao vegaml (876 exemplos, 33
      bandas). Contratos publicos preservados: decide_s1 manteve assinatura
      (novos kwargs opcionais), endpoints novos sao aditivos em server.py.
      Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
      - api/v1/handlers.py
      - api/v1/server.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): evolucao do S1 Cascade --
      escalonamento parcial unsettled_only com merge por questao, cache LRU+TTL
      opt-in, decide_s1_batch, 8 packs/35 questoes, bancada /templo/s1-cascade
      (builder, batch, gold labels, telemetria) e recalibracao vegaml (876
      exemplos, 33 bandas). Contratos publicos preservados: decide_s1 manteve
      assinatura (novos kwargs opcionais), endpoints novos sao aditivos em
      server.py. Testes focados verdes (63+66 passed), tsc/eslint limpos. Ancora
      e invariantes preservados."
  - registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): bump de dependencias
      fastapi>=0.165.0->=0.165.1 (patch), hypothesis>=6.170.27->=6.170.28
      (patch) e anthropic>=2.16.0->=2.17.0 (minor, extra llm-sdks/all) em
      pyproject.toml e requirements.txt, com uv.lock ressincronizado via uv
      lock. Demais alteracoes do commit sao a evolucao do S1 Cascade (motor,
      packs, bancada, calibracao vegaml) e nao tocam o contrato de dependencias
      ancorado. Ancora e invariantes preservados."
  - registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: auditoria-cwv-lighthouse-2026-09-01
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: handoff-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-09-10-importacao-visivel-hh-hrc
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-09-10-publicacao-inputs-mtt
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-10-lock-bundle-analyzer-16-4-6
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-12-review-sweeps-endurecimento-sota
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-24-seguranca-github-codeql-dependabot-knip
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-12-03-next-16-5-e-analyzer-turbopack
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): npm audit fix elevou
      dompurify 3.4.17 -> versao corrigida (GHSA-qm7q-q8h9-jg8q /
      GHSA-hrxw-jjj6-2g2j, SAFE_FOR_TEMPLATES bypass) exclusivamente via
      package-lock.json; package.json inalterado (range ^3.4.16 ja cobre a
      correcao). npm audit final: 0 vulnerabilidades. Ancora e invariantes
      preservados."
  - registro: registro-2026-09-01-cobertura-nao-executada-declarada
    caminhos:
      - tests/conftest.py
    parecer: "Revisado em 2026-12-04 (Devin SWE-2 Flash): tests/conftest.py ganhou fixture autouse que forca CHICO_VEGAML_LOCAL=0 por teste -- o .env do host liga a flag e load_env() a injeta em os.environ, o que carregava o reader vegaml 0.8B real e derrubava 13 testes legados de test_gemini_decisions.py sob xdist. Fixture nao altera escopo das demais fixtures (filtros de log, NEXUS_DISCOVERY_DB, safetensors pread) e testes do tier religam a flag explicitamente. Suite focada pos-fix: 80 passed."
  - registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
    caminhos:
      - tests/conftest.py
    parecer: "Revisado em 2026-12-04 (Devin SWE-2 Flash): tests/conftest.py ganhou fixture autouse que forca CHICO_VEGAML_LOCAL=0 por teste -- o .env do host liga a flag e load_env() a injeta em os.environ, o que carregava o reader vegaml 0.8B real e derrubava 13 testes legados de test_gemini_decisions.py sob xdist. Fixture nao altera escopo das demais fixtures (filtros de log, NEXUS_DISCOVERY_DB, safetensors pread) e testes do tier religam a flag explicitamente. Suite focada pos-fix: 80 passed."
  - registro: registro-2026-11-01-saneamento-ascii-e-higiene-testes-timesfm
    caminhos:
      - tests/conftest.py
    parecer: "Revisado em 2026-12-04 (Devin SWE-2 Flash): tests/conftest.py ganhou fixture autouse que forca CHICO_VEGAML_LOCAL=0 por teste -- o .env do host liga a flag e load_env() a injeta em os.environ, o que carregava o reader vegaml 0.8B real e derrubava 13 testes legados de test_gemini_decisions.py sob xdist. Fixture nao altera escopo das demais fixtures (filtros de log, NEXUS_DISCOVERY_DB, safetensors pread) e testes do tier religam a flag explicitamente. Suite focada pos-fix: 80 passed."
  - registro: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
    caminhos:
      - tests/conftest.py
    parecer: "Revisado em 2026-12-04 (Devin SWE-2 Flash): tests/conftest.py ganhou fixture autouse que forca CHICO_VEGAML_LOCAL=0 por teste -- o .env do host liga a flag e load_env() a injeta em os.environ, o que carregava o reader vegaml 0.8B real e derrubava 13 testes legados de test_gemini_decisions.py sob xdist. Fixture nao altera escopo das demais fixtures (filtros de log, NEXUS_DISCOVERY_DB, safetensors pread) e testes do tier religam a flag explicitamente. Suite focada pos-fix: 80 passed."
---

# Registro — S1 Cascade: evolucao em 4 pilares

## Contexto

Sessao de continuacao: diagnostico de TimeoutErrorServer no /dashboard (ja
respondido: AbortSignal.timeout(2500) vs busy_timeout SQLite 5000, nao e crash)
e implementacao completa da evolucao do Cascade1 aprovada pelo Tier 0 em 4
pilares.

## Entregas

1. **Motor** (`llm/gemini_decisions.py`): `decide_s1` renomeado para
   `_decide_s1_core` internamente; novo wrapper com `escalation_mode`
   (`all`|`unsettled_only`), cache LRU+TTL (256 entradas, TTL via
   `CHICO_S1_CACHE_TTL_S`, opt-in `use_cache`), telemetria
   (`s1_telemetry_snapshot`, `s1_cache_stats`, `reset_s1_telemetry`) e
   `decide_s1_batch` paralelo com resumo. Escalonamento parcial mescla respostas
   assentadas do Laya com as escaladas, com `question_engines` e proveniencia
   por questao.
2. **Packs**: `s1-question-packs.json` com 8 packs / 35 questoes; fonte unica
   Python em `llm/s1_packs.py` (cache por mtime, `merge_s1_packs` com prefixo
   `{pack}__{qid}` em colisao); `decision_roi_engine` passa a ler o pack
   `roi-curation` canonico com fallback inline.
3. **Bancada**: `/templo/s1-cascade` reescrita com `QuestionBuilder` (merge
   multi-pack, edicao visual), `BatchRunnerPanel` (p50/p95/by_engine),
   `GoldLabelPanel` (grava em `data/vegaml_gold_<pack>.jsonl`), telemetria S1 e
   6 engines no probe (inclui tiers isolados laya/vegaml/gemini-decision-1).
4. **Calibracao**: pseudo-labels Gemini para os 5 packs novos + recalibracao
   sobre 876 exemplos; bandas de revisao por questao aplicadas em runtime.

## Impacto medido (avaliar_impacto_sessao.py --markdown, janela 12h)

| Metrica                  | Valor                                                                       |
| :----------------------- | :-------------------------------------------------------------------------- |
| Commits na janela        | 0 (41 itens dirty pre-commit)                                               |
| CWV/A11y/CVE             | LCP 601.5ms / CLS 0.0001 / axe=0 / CVE crit+high=0                          |
| Economia tokens MCP (S1) | -40.56% (warmup descartado)                                                 |
| Ingress Fast-Path S1     | 0.0705 ms                                                                   |
| Pendencias formais       | 1 aberta (mcp-nucleos-divergentes, Tier 0, nao bloqueia)                    |
| Ledger                   | 110 registros, tail 2622a7ea; calibracao TimesFM INSUFFICIENT_HISTORY (2/4) |
| Filas SQLite             | 100% resolvidas (0 pending / 0 failed)                                      |
| Saude da malha           | SAUDAVEL (0 alertas graves)                                                 |
| Pools OpenRouter         | 32 chaves, 32 ativas, score 80.0 (T1:5 T2:10 T3:5 T4:12)                    |

Postura geral do painel: ATENCAO (caused by working tree dirty e calibracao
insuficiente -- ambas endereçadas por este commit).

## Estado do backend

Backend :17042 ativo com `CHICO_VEGAML_LOCAL=1` e `CHICO_VEGAML_THREADS=1` via
`.env` (gitignored). Probe ao vivo confirmou `vegaml-0.8b` trained-model com
review-band gate ativo. Frontend :3000 dev server compila a bancada.

## Proximos passos

- Acumular gold labels na bancada e re-rodar
  `vegaml_calibrate.py --include-gold` quando houver massa suficiente.
- Drenar `.pending.jsonl` restantes (~1400 states) em janelas de cota do pool
  Gemini (rerun retoma sem custo de geracao).
- Decisao em aberto do fio anterior: subir `AbortSignal.timeout` do dashboard de
  2500ms para ~6000ms (cobre busy_timeout SQLite de 5s) — não endereçado.
