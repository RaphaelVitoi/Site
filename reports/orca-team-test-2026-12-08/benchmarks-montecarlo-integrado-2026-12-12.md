---
id: registro-2026-12-12-monte-carlo-integrado
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T12:30:00-03:00
commit: df93b068
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado.py"
  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado-2026-12-12.md"
verificado:
  - "amostragem ampliada: 300k draws bootstrap e lognormal por bucket com erro amostral por 20 lotes; sprint futura com 20k sprints sob sigma antiga vs nova"
  - "TimesFM 2.5-200m via engine.timesfm_engine (modo comercial, pesos locais do cache HF) com guarda de degeneracao e degradacao declarada ao analitico quando constante"
  - "Laya via llm.laya_bridge (jev_confidence + shortlist_choice) e VegaML via llm.vegaml_bridge (decide noul com calibration_version) executados sobre os cenarios desta rodada"
  - "specs Vega-Lite (distribuicoes e forecast) geradas com os valores da amostragem desta execucao"
  - "degeneracao neural do TimesFM 2.5 corrigida no engine em 2026-12-12 (extrator legacy fatiava a cabeca/padding; correcao: cauda [-horizon:]; regressao test_extract_legacy_quantiles_takes_tail_not_padding verde); camada temporal executou o caminho neural google/timesfm-2.5-200m-pytorch nesta rodada"
nao_verificado:
  - "renderizacao visual das specs Vega-Lite em navegador (altair ausente no venv; specs validadas estruturalmente)"
---

# Monte Carlo integrado — Laya + VegaML + TimesFM 2.5 + Vega-Lite (2026-12-12)

Gerado por `benchmarks-montecarlo-integrado.py` (semente 20261212; skill `montecarlo-integrado`: perfil Aeris = calibracao recursiva das buckets; perfil Kunstwollen = cenarios preditivos julgados). Amostragem ampliada: 300000 draws bootstrap/lognormal por bucket (era 60k) e 20000 sprints futuras (eram 4k). Outliers Tukey nomeados e mantidos em todas as camadas.

## Bucket operacao (n=17, outliers nenhum)

- media 115.5s | ponderada 115.3s | mediana 102s | desvio 49.4s
- bootstrap 300k: p10=56±0 p50=102±0 p90=189±0 p99=218±0
- lognormal 300k: p10=62±0 p50=106±0 p90=181±1 p99=282±4
- TimesFM [neural timesfm-2.5-200m (pesos locais)]: media[0..2]=[117.7, 108.3, 110.1] modelo=google/timesfm-2.5-200m-pytorch pesos=True
- fator de tendencia: bruto 1.10 -> limitado 1.10 x peso n/(n+20)=0.46 = 1.045; quantis ajustados p50=107 p90=198 p99=228

## Bucket execucao (n=4, outliers nenhum)

- media 157.8s | ponderada 157.8s | mediana 130s | desvio 78.5s
- bootstrap 300k: p10=83±0 p50=151±20 p90=287±0 p99=287±0
- lognormal 300k: p10=78±0 p50=141±1 p90=255±1 p99=416±6
- TimesFM [neural timesfm-2.5-200m (pesos locais)]: media[0..2]=[127.2, 122.7, 136.4] modelo=google/timesfm-2.5-200m-pytorch pesos=True
- fator de tendencia: bruto 0.99 -> limitado 0.99 x peso n/(n+20)=0.17 = 0.998; quantis ajustados p50=151 p90=286 p99=286

## Bucket medicao-profunda (n=13, outliers [1846, 578])

- media 339.0s | ponderada 348.4s | mediana 194s | desvio 457.1s
- bootstrap 300k: p10=80±0 p50=194±0 p90=578±0 p99=1846±0
- lognormal 300k: p10=68±1 p50=209±2 p90=642±8 p99=1595±40
- TimesFM [neural timesfm-2.5-200m (pesos locais)]: media[0..2]=[145.6, 160.8, 151.7] modelo=google/timesfm-2.5-200m-pytorch pesos=True
- fator de tendencia: bruto 0.79 -> limitado 0.80 x peso n/(n+20)=0.39 = 0.921; quantis ajustados p50=179 p90=532 p99=1701

## Sprint futura simulada (20k sprints, 10 hops, mistura observada)

- sigma-antiga: vies mediano p50=1.00 (p10=0.78 p90=1.33); P(vies em [0,80;1,25])=72.5%; anomalias/sprint media=1.48 P(>=2)=45.1%
- sigma-nova: vies mediano p50=1.00 (p10=0.78 p90=1.33); P(vies em [0,80;1,25])=72.4%; anomalias/sprint media=0.89 P(>=2)=22.2%

## Julgamento das candidatas (Laya JEV/shortlist + VegaML decide)

- **operacao**: minimax=media (max_regret media=102s; mediana=116s, media=102s, media_ponderada=103s, prev_mediano_aeris=125s); Laya JEV=0.03 sobre probs inverso-arrependimento; shortlist=mediana-robusta conf=0.16 fallback=True
  VegaML: media_minimax p=0.77, prev_subestima p=0.81, calibration=832ceabc3172
- **execucao**: minimax=media (max_regret media=129s; mediana=156s, media=129s, media_ponderada=129s, prev_mediano_aeris=188s); Laya JEV=0.05 sobre probs inverso-arrependimento; shortlist=mediana-robusta conf=0.16 fallback=True
  VegaML: media_minimax p=0.89, prev_subestima p=0.81, calibration=832ceabc3172
- **medicao-profunda**: minimax=media_ponderada (max_regret media_ponderada=1498s; mediana=1652s, media=1507s, media_ponderada=1498s, prev_mediano_aeris=1739s); Laya JEV=0.02 sobre probs inverso-arrependimento; shortlist=mediana-robusta conf=0.16 fallback=True
  VegaML: media_minimax p=0.60, prev_subestima p=0.55, calibration=832ceabc3172

## Serie global (34 hops em ordem cronologica)

- TimesFM [neural timesfm-2.5-200m (pesos locais)]: media=[124.9, 128.6, 135.0, 130.3, 126.3, 124.8, 123.1, 122.5, 126.7, 135.2]
- q10=[63.2, 60.3, 55.7, 52.5, 46.7, 45.3, 41.7, 43.1, 42.6, 45.0] q90=[277.6, 298.6, 323.2, 317.5, 318.2, 317.9, 317.7, 315.2, 326.9, 344.5] modelo=google/timesfm-2.5-200m-pytorch pesos=True (valores limitados a >=0,1s: duracoes nao negativas)

