---
id: registro-2026-12-12-reconciliacao-ancoras-montecarlo-integrado
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T12:32:00-03:00
commit: df93b068
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - "engine/timesfm_engine.py"
  - "tests/test_timesfm_engine.py"
  - "tests/test_skills_library_icm.py"
  - "data/agents_manifest.json"
  - "skills_library/index.json"
  - ".claude/agents/pesquisador.md"
  - ".agents/skills/montecarlo-integrado/SKILL.md"
verificado:
  - "correcao da degeneracao neural TimesFM 2.5:
    _extract_quantiles_from_legacy_forecast fatiava a cabeca (padding constante
    3.42) em vez da cauda [-horizon:] que a API legacy devolve; regressao
    test_extract_legacy_quantiles_takes_tail_not_padding vermelha antes e verde
    depois; forecast neural real verificado (pesos
    google/timesfm-2.5-200m-pytorch, q10<=media<=q90 nas 3 series)"
  - "suite tests/test_timesfm_engine.py 29 passed; governanca de skills e
    paridade ICM verdes apos registro completo da skill montecarlo-integrada
    (frontmatter name:, declaracao em @pesquisador, entrada no indice com censo
    16->17, doc gerado sincronizado)"
  - "contratos publicos do engine preservados (TimesFMEngine,
    forecast_univariate, modos de governanca e licencas inalterados); mudancas
    de inventario aditivas"
nao_verificado:
  - "comportamento dos consumidores a jusante do extrator legacy alem das suites
    executadas (mesh telemetry, bankroll, icm decay cobertos em
    test_timesfm_engine.py; demais handlers via suite completa do hook)"
revisoes_de_ancora:
  - registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
    caminhos:
      - engine/timesfm_engine.py
    parecer:
      "Correcao da degeneracao neural TimesFM 2.5 (2026-12-12): extrator legacy
      passa a fatiar a cauda [-horizon:] (padding a esquerda + futuro no fim,
      convencao da propria lib); assinaturas e governanca de licenca
      inalteradas; suites verdes."
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos:
      - engine/timesfm_engine.py
      - tests/test_timesfm_engine.py
    parecer:
      "Idem: correcao da fatia do extrator legacy + teste de regressao novo no
      arquivo de testes; nenhum teste removido ou enfraquecido."
  - registro: registro-2026-09-04-refinamento-sota-radar-telemetria-scanner-e-mcps
    caminhos:
      - engine/timesfm_engine.py
    parecer:
      "Idem correcao da degeneracao neural (cauda [-horizon:]); contratos
      publicos e licencas preservados."
  - registro: registro-2026-09-07-procedencia-do-timesfm-e-json-do-cli
    caminhos:
      - engine/timesfm_engine.py
    parecer:
      "Idem correcao da degeneracao neural (cauda [-horizon:]);
      procedencia/licenca Apache 2.0 do 2.5 inalteradas."
  - registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
    caminhos:
      - engine/timesfm_engine.py
      - tests/test_timesfm_engine.py
    parecer:
      "Idem correcao da degeneracao neural + regressao no arquivo de testes;
      nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
    caminhos:
      - tests/test_timesfm_engine.py
    parecer:
      "Arquivo acrescido do teste de regressao do extrator legacy e imports
      reordenados (ruff I001); contratos de capacidade inalterados."
  - registro: registro-2026-09-18-saneamento-token-budget-e-harmonizacao-timesfm30
    caminhos:
      - engine/timesfm_engine.py
      - tests/test_timesfm_engine.py
    parecer:
      "Idem correcao da degeneracao neural + regressao; harmonizacao 3.0
      (governanca non-commercial) intocada."
  - registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
    caminhos:
      - engine/timesfm_engine.py
      - tests/test_timesfm_engine.py
    parecer:
      "Idem correcao da degeneracao neural + regressao; blindagem ASCII nao
      tocada (textos novos em ASCII nos artefatos desta sessao)."
  - registro: registro-2026-10-19-saneamento-sonarqube-timesfm-e-a11y
    caminhos:
      - engine/timesfm_engine.py
    parecer:
      "Idem correcao da degeneracao neural (cauda [-horizon:]); saneamento
      anterior preservado."
  - registro: registro-2026-10-19-verificacao-neural-timesfm-e-evolucao-ecossistema
    caminhos:
      - engine/timesfm_engine.py
      - tests/test_timesfm_engine.py
    parecer:
      "Verificacao neural refeita pos-correcao: pesos 2.5-200m carregam e
      produzem trajetorias variaveis com q10<=media<=q90; declaracao anterior de
      caminho neural nao invalidada — o defeito era de extracao, nao de modelo."
  - registro: registro-2026-10-20-saneamento-quality-gate-ascii-e-reconciliacao-de-ancoras
    caminhos:
      - engine/timesfm_engine.py
    parecer:
      "Idem correcao da degeneracao neural; gate e reconciliacoes anteriores
      preservados."
  - registro: registro-2026-10-26-saneamento-tipagem-linters-e-reconciliacao-de-ancoras
    caminhos:
      - tests/test_timesfm_engine.py
    parecer:
      "Arquivo acrescido de regressao do extrator legacy; imports reordenados
      por ruff I001; tipagem/lint verdes."
  - registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
    caminhos:
      - .claude/agents/pesquisador.md
    parecer:
      "Documento gerado regenerado via scripts/routines/sync_agents_reality.ps1
      apos declaracao da skill montecarlo-integrada em @pesquisador (manifesto);
      mudanca aditiva de inventario, triade e dependencias intactas."
  - registro: registro-2026-11-01-saneamento-ascii-e-higiene-testes-timesfm
    caminhos:
      - tests/test_timesfm_engine.py
    parecer:
      "Arquivo acrescido de regressao; higiene ASCII mantida (identificadores e
      textos novos em ASCII)."
---

# Reconciliacao de ancoras — Monte Carlo integrado + correcao TimesFM (2026-12-12)

Registro central exigido pelo portao (`record_gate.py`, M.O. 13.F): o commit que
integra o Monte Carlo Laya+VegaML+TimesFM 2.5+Vega-Lite e corrige a degeneracao
neural do TimesFM toca 14 registros historicos ancorados em
`engine/timesfm_engine.py`, `tests/test_timesfm_engine.py` e
`.claude/agents/pesquisador.md`. Nenhuma declaracao anterior e invalidada: a
correcao e de extracao (fatia final `[-horizon:]` no extrator legacy, com
regressao dedicada) e as mudancas de inventario sao aditivas (skill
`montecarlo-integrada` declarada e indexada, censo local 16→17). Os registros
`registro-2026-12-08-skill-fractal-delegation` e
`registro-2026-12-09-orca-fechamento` foram auto-revisados nas proprias listas
`revisoes_de_ancora` neste mesmo commit (ancoras em manifesto/indice/teste de
paridade).
