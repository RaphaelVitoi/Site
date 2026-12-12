---
id: registro-2026-12-12-montecarlo-prior-sintetico
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T13:39:11-03:00
commit: 8c6f60d2
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-prior-sintetico.py"
  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-prior-sintetico-2026-12-12.md"
verificado:
  - "base sintetica v1: prior log-normal por bucket com pseudo-contagem n0=8 (alta probabilidade declarada), centro = nivel global ponderado deslocado pelo fator de tendencia TimesFM 2.5 neural, sigma0 = dispersao log global; posterior preditivo t com incerteza de hiperparametro por MC semeado (50k)"
  - "cenarios de proveniencia A/B/C sobre os disputados S5-F1..F6 + S6-F3 com SD de sensibilidade reportado por quantidade-chave"
  - "cauda em 4 vias por bucket: bootstrap (teto observado), lognormal, preditiva t com intervalo de hiperparametro, GPD peaks-over-threshold com IC bootstrap"
  - "sidecar benchmarks-prior-posterior.json (posterior cenario A) consumido pelo MC integrado como candidata prior_p50 no ensemble de compromisso"
  - "renderizacao PNG/SVG da spec via vl-convert quando disponivel no venv (declarada na secao de saidas)"
nao_verificado:
  - "hiperparametros da base (n0=8, blend de centro) sao v1 arbitrada — calibracao por arbitragem/handoff/monitoramento diario/RL (skill montecarlo-integrado, camada 0); forma GPD instavel em excedencias pequenas (IC largo declarado)"
---

# Camada 0 — base sintetica, pooling parcial e cenarios de proveniencia (2026-12-12)

Gerado por `benchmarks-montecarlo-prior-sintetico.py` (skill `montecarlo-integrado`, camada 0; contrato temporal L1 `timesfm-forecasting`). Nivel global log: mu=4.953 sigma=0.721 (ponderado, cenario A). Prior por bucket: mu0 = mu_global + log(fator_tendencia), sigma0 = sigma_global, n0=8.

## Bucket operacao (n=17, peso prior 33%)

- tendencia TimesFM [neural timesfm-2.5-200m; bruto 1.10 limitado 1.10 peso 0.46]: fator=1.045; mu0=4.997 (prior), posterior mu=4.772 sigma=0.555 df=23 n_eff=16.1
- preditiva t: p10=56 p50=118 p90=249 p95=312 p99=487 (intervalo de hiperparametro do p99: [377; 714], mediana 500)
- cauda 4 vias (p99): bootstrap-teto=218 | lognormal=281 | t-preditiva=487 [377; 714] | GPD p99=385 [245; 462]

## Bucket execucao (n=4, peso prior 69%)

- tendencia TimesFM [neural timesfm-2.5-200m; bruto 0.99 limitado 0.99 peso 0.17]: fator=0.998; mu0=4.951 (prior), posterior mu=4.950 sigma=0.633 df=11 n_eff=3.6
- preditiva t: p10=57 p50=141 p90=347 p95=462 p99=848 (intervalo de hiperparametro do p99: [557; 1828], mediana 914)
- cauda 4 vias (p99): bootstrap-teto=287 | lognormal=413 | t-preditiva=848 [557; 1828] | GPD indisponivel (excedencias <4)

## Bucket medicao-profunda (n=13, peso prior 40%)

- tendencia TimesFM [neural timesfm-2.5-200m; bruto 0.79 limitado 0.80 peso 0.39]: fator=0.921; mu0=4.871 (prior), posterior mu=5.157 sigma=0.869 df=19 n_eff=12.0
- preditiva t: p10=53 p50=174 p90=566 p95=810 p99=1667 (intervalo de hiperparametro do p99: [1078; 3275], mediana 1755)
- cauda 4 vias (p99): bootstrap-teto=1846 | lognormal=1600 | t-preditiva=1667 [1078; 3275] | GPD indisponivel (excedencias <4)

## Execucao (n=4) — antes/depois do pooling

- empirico puro (n=4): mediana 130s media 158s — sugestao sem denominador. Com a base: prior pesa 69%, preditiva t p50=141 p90=347 p99=848 (df=11) — o numero continua sugestao, mas agora com peso e dispersao declarados e encolhendo para o global na medida do prior.

## Proveniencia S5+S6 disputada — cenarios A/B/C

- cenario A (linhas=34): vies mediano pooled prev/real=0.784
- cenario B (linhas=34): vies mediano pooled prev/real=0.784
- cenario C (linhas=27): vies mediano pooled prev/real=0.772
- sensibilidade (SD entre A/B/C): operacao: SD entre cenarios p50=3s p90=12s p99=40s; execucao: SD entre cenarios p50=0s p90=0s p99=0s; medicao-profunda: SD entre cenarios p50=5s p90=67s p99=298s

Leitura: o pooled deixa de ser um ponto herdado — vieses por cenario acima e SD de sensibilidade por bucket quantificam o custo da disputa. Se SD de sensibilidade do p50 superar ~10% da mediana do bucket, a proveniencia vira item de arbitragem (handoff), nao de ajuste silencioso.

## Governanca de calibracao da base

- **Arbitragem (Tier 0):** n0, centros e caps sao v1; mudanca de hiperparametro e decisao registrada, nao edicao silenciosa.
- **Handoff/relatorio (Tier 1):** esta rodada e o relatorio de calibracao inicial; Aeris e Kunstwollen recebem a base pela skill (camada 0) e registram desvios no longitudinal.
- **Monitoramento diario:** coleta 23:30 do Aeris + higiene do Tier 1 recalibram com denominadores vivos (backtest de quais quantis empiricos caem nos intervalos preditos).
- **Reforco (§13):** sinal por hop (real dentro/fora da faixa preditiva) alimenta o posterior; prior que erra sistematicamente e revisto no no — linhas historicas nunca sao deletadas.

## Saidas renderizadas (Vega-Lite via vl-convert)

- benchmarks-vegalite-prior-preditivo.png (207622 bytes)
- benchmarks-vegalite-prior-preditivo.svg (19777 bytes)

