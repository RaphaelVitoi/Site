---
id: registro-2026-12-12-monte-carlo-integrado-s311
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T12:23:00-03:00
commit: df93b068
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado.py"
verificado:
  - "supressores S311 (random.Random semeado, sementes 20261212 e 777) em
    benchmarks-montecarlo-integrado.py: geradores usados exclusivamente para a
    amostragem Monte Carlo (bootstrap/lognormal 300k draws por bucket e sprint
    futura 20k) da analise integrada Laya+VegaML+TimesFM 2.5+Vega-Lite, com
    saida deterministica e reproduzivel; nenhum uso criptografico, nenhuma
    chave, nenhum segredo, nenhuma rede"
  - "mesmo fundamento do registro-2026-12-12-monte-carlo-s311 (script irmao): a
    simulacao exige determinismo auditavel, exatamente o oposto da
    imprevisibilidade criptografica que o S311 protege"
nao_verificado:
  - "nenhuma — decisao restrita aos dois pontos de uso do gerador neste script"
---

# Decisao S311 — Monte Carlo integrado semeado nao e uso criptografico (2026-12-12)

Registro exigido pelo portao de ancora (M.O. 13.F.6) para os dois `# noqa: S311`
em `benchmarks-montecarlo-integrado.py` (sementes 20261212 do sampling principal
e 777 da sprint futura). O `random.Random` com semente fixa e o instrumento
correto: os numeros publicados (quantis, fatores de tendencia, anomalias/sprint)
precisam ser reproduziveis bit a bit pelo Aeris e pelo Kunstwollen em rodadas
futuras do mesmo pipeline.
