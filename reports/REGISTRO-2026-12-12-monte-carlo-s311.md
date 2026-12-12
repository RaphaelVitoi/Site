---
id: registro-2026-12-12-monte-carlo-s311
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T11:11:30-03:00
commit: f25537df
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - "reports/orca-team-test-2026-12-08/benchmarks-buckets-montecarlo.py"
verificado:
  - "supressores S311 (random.Random semeado, sementes 42 e 7) em
    benchmarks-buckets-montecarlo.py: gerador usado exclusivamente para
    simulacao Monte Carlo lognormal de duracoes de hop, com saida deterministica
    e reproduzivel; nenhum uso criptografico, nenhuma chave, nenhum segredo,
    nenhuma rede"
  - "alternativa avaliada: numpy.random.default_rng — rejeitada neste artefato
    porque trocaria as sequencias deterministicas ja publicadas nos numeros da
    analise de 2026-12-12 (quantis e P(anomalia) por bucket) sem ganho de
    seguranca para simulacao semeada publica"
nao_verificado:
  - "nenhuma — decisao restrita aos dois pontos de uso do gerador neste script"
---

# Decisao S311 — Monte Carlo semeado nao e uso criptografico (2026-12-12)

Registro exigido pelo portao de commit (M.O. 13.F.6: supressor novo sem
Record-Id bloqueia) para os dois `# noqa: S311` em
`benchmarks-buckets-montecarlo.py`. O `random.Random` da biblioteca padrao e o
instrumento correto aqui: a simulacao precisa ser deterministica e reproduzivel
(sementes fixas publicadas com os resultados), exatamente o oposto de
imprevisibilidade criptografica que o S311 protege. Trocar o gerador mudaria os
numeros ja reportados sem mudar nenhuma propriedade de seguranca.
