# Monte Carlo preditivo — buckets isomorficos (2026-12-12)

Gerado por `benchmarks-montecarlo-preditivo.py` sobre os 34 hops S5+S6+S7 e o corpus v2.1. Amostragem sintetica: bootstrap empirico com reposicao (semente 20261212) + lognormal parametrico, lado a lado. Outliers Tukey nomeados e mantidos nas variantes explicitas (incluidos/excluidos/winsorizados) — nunca deletados do historico. Medias: aritmetica, ponderada por confiabilidade da fonte (consolidado Ars w=1,0; Sprint7 w=0,9; parede derivada v2.1 w=0,7) e mediana.

### operacao (n=17)

- media aritmetica: 115.5s | media ponderada (confiabilidade): 115.3s | mediana: 102s
- desvio padrao (pop.): 49.4s | MAD: 29s
- outliers Tukey [cercas -27, 261]: nenhum
- media sem outliers: 115.5s (n=17) | winsorizada: 115.5s

- bootstrap (todos): p10=56 p50=102 p90=189 p95=218 p99=218
- bootstrap (sem outliers): p10=56 p50=102 p90=189 p95=218 p99=218
- lognormal (todos): p10=62 p50=106 p90=180 p95=210 p99=280

### execucao (n=4)

- media aritmetica: 157.8s | media ponderada (confiabilidade): 157.8s | mediana: 130s
- desvio padrao (pop.): 78.5s | MAD: 34s
- outliers Tukey [cercas 48, 212]: [287]
- media sem outliers: 114.7s (n=3) | winsorizada: 139.1s

- bootstrap (todos): p10=83 p50=110 p90=287 p95=287 p99=287
- bootstrap (sem outliers): p10=83 p50=110 p90=151 p95=151 p99=151
- lognormal (todos): p10=78 p50=141 p90=254 p95=300 p99=413

### medicao-profunda (n=13)

- media aritmetica: 339.0s | media ponderada (confiabilidade): 348.4s | mediana: 194s
- desvio padrao (pop.): 457.1s | MAD: 87s
- outliers Tukey [cercas -103, 513]: [1846, 578]
- media sem outliers: 180.3s (n=11) | winsorizada: 231.5s

- bootstrap (todos): p10=80 p50=194 p90=578 p95=1846 p99=1846
- bootstrap (sem outliers): p10=80 p50=135 p90=282 p95=424 p99=424
- lognormal (todos): p10=68 p50=208 p90=642 p95=886 p99=1608

### cru-mailbox (v2.1 derivado, peso 0,7) (n=15)

- media aritmetica: 89.3s | media ponderada (confiabilidade): 89.3s | mediana: 89s
- desvio padrao (pop.): 42.0s | MAD: 27s
- outliers Tukey [cercas 2, 162]: [177]
- media sem outliers: 83.0s (n=14) | winsorizada: 88.3s

- bootstrap: p10=29 p50=89 p90=162 p95=177 p99=177

## Sprint futura simulada (10 hops, mistura observada de tipos)

- prev por hop = mediana do bucket de tipo (calibrada); sigma antiga = mediana/2; sigma nova = mediana/2 em operacao/execucao e mediana em medicao-profunda.
- anomalia = real sintetico > prev + 2*sigma_regra.

- sigma-antiga: vies mediano da sprint p10=0.79 p50=1.00 p90=1.33; P(vies em [0,80;1,25])=72.8%; anomalias/sprint media=1.5 (P(>=2)=44.7%)
- sigma-nova: vies mediano da sprint p10=0.79 p50=1.01 p90=1.33; P(vies em [0,80;1,25])=73.6%; anomalias/sprint media=0.9 (P(>=2)=22.2%)

## Decisao minimax-regret (CFR) do compromisso pontual por tipo

- operacao: cenarios={'p10': 56, 'p50': 102, 'p90': 189, 'p99': 218} minimax=media (max_regret: mediana=116, media=102, media_ponderada=103, prev_mediano_aeris=125)
- execucao: cenarios={'p10': 83, 'p50': 110, 'p90': 287, 'p99': 287} minimax=media (max_regret: mediana=156, media=129, media_ponderada=129, prev_mediano_aeris=188)
- medicao-profunda: cenarios={'p10': 80, 'p50': 194, 'p90': 578, 'p99': 1846} minimax=media_ponderada (max_regret: mediana=1652, media=1507, media_ponderada=1498, prev_mediano_aeris=1739)

