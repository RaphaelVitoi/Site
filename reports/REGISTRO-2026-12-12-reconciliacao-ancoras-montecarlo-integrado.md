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
