---
id: registro-2026-12-12-monte-carlo-integrado
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T13:39:36-03:00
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
  - "ensemble de julgamento com todos os juizes ligados: minimax inverso-arrependimento + Gemini Decision 1 (llm.gemini_decisions, choice ponderado primario) + VegaML (decide noul, calibration_version) + Laya como detector de empate (jev_confidence/shortlist); candidata prior_p50 da camada 0 via sidecar benchmarks-prior-posterior.json quando presente"
  - "auditoria procedimental por Gemini 3.5 Flash-Lite (llm.gemini.call_gemini_flash_lite, JSON estruturado, modelo distinto do juiz primario): veredito conforme/conforme-com-ressalvas/nao-conforme sobre guardas, proveniencia e ressalvas quantificadas da rodada"
  - "specs Vega-Lite (distribuicoes e forecast) geradas com os valores da amostragem desta execucao"
  - "degeneracao neural do TimesFM 2.5 corrigida no engine em 2026-12-12 (extrator legacy fatiava a cabeca/padding; correcao: cauda [-horizon:]; regressao test_extract_legacy_quantiles_takes_tail_not_padding verde); camada temporal executou o caminho neural google/timesfm-2.5-200m-pytorch nesta rodada"
nao_verificado:
  - "renderizacao PNG/SVG via vl-convert quando disponivel no venv (declarada na secao de saidas); sem a biblioteca, as specs JSON permanecem o artefato"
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

## Julgamento das candidatas (ensemble minimax + Gemini Decision 1 + VegaML; Laya = detector de empate)

- sidecar camada 0 (prior_p50): presente (execucao=141s, medicao-profunda=174s, operacao=118s)

- **operacao**: minimax=prior_p50 (max_regret prior_p50=100s; mediana=116s, media=102s, media_ponderada=103s, prev_mediano_aeris=125s, prior_p50=100s); Laya JEV=0.02 sobre probs inverso-arrependimento; shortlist=mediana-robusta conf=0.16 fallback=True
  VegaML: media_minimax p=0.51, prev_subestima p=0.67, calibration=832ceabc3172
  Gemini Decision 1: choice=prior_p50 conf=0.41 probs={'mediana': 0.24, 'media': 0.15, 'media_ponderada': 0.1, 'prev_mediano_aeris': 0.09, 'prior_p50': 0.41} subestima=0.51 lat=1604ms tokens=360 modelo=gemini-decision-1
  ensemble (3 distribuicoes): top=media compromisso=111s (minimax puro=118s) probs={'mediana': 0.18, 'media': 0.29, 'media_ponderada': 0.15, 'prev_mediano_aeris': 0.12, 'prior_p50': 0.26} DIVERGENCIA vs minimax
- **execucao**: minimax=media (max_regret media=129s; mediana=156s, media=129s, media_ponderada=129s, prev_mediano_aeris=188s, prior_p50=146s); Laya JEV=0.03 sobre probs inverso-arrependimento; shortlist=mediana-robusta conf=0.16 fallback=True
  VegaML: media_minimax p=0.91, prev_subestima p=0.74, calibration=832ceabc3172
  Gemini Decision 1: choice=media conf=0.63 probs={'mediana': 0.08, 'media': 0.63, 'media_ponderada': 0.16, 'prev_mediano_aeris': 0.04, 'prior_p50': 0.09} subestima=0.41 lat=433ms tokens=356 modelo=gemini-decision-1
  ensemble (3 distribuicoes): top=media compromisso=149s (minimax puro=158s) probs={'mediana': 0.1, 'media': 0.59, 'media_ponderada': 0.14, 'prev_mediano_aeris': 0.07, 'prior_p50': 0.1} consenso com minimax
- **medicao-profunda**: minimax=media_ponderada (max_regret media_ponderada=1498s; mediana=1652s, media=1507s, media_ponderada=1498s, prev_mediano_aeris=1739s, prior_p50=1672s); Laya JEV=0.02 sobre probs inverso-arrependimento; shortlist=mediana-robusta conf=0.16 fallback=True
  VegaML: media_minimax p=0.55, prev_subestima p=0.78, calibration=832ceabc3172
  Gemini Decision 1: choice=media_ponderada conf=0.81 probs={'mediana': 0.05, 'media': 0.06, 'media_ponderada': 0.81, 'prev_mediano_aeris': 0.03, 'prior_p50': 0.04} subestima=0.68 lat=376ms tokens=369 modelo=gemini-decision-1
  ensemble (3 distribuicoes): top=media_ponderada compromisso=281s (minimax puro=348s) probs={'mediana': 0.12, 'media': 0.27, 'media_ponderada': 0.38, 'prev_mediano_aeris': 0.11, 'prior_p50': 0.12} consenso com minimax

## Serie global (34 hops em ordem cronologica)

- TimesFM [neural timesfm-2.5-200m (pesos locais)]: media=[124.9, 128.6, 135.0, 130.3, 126.3, 124.8, 123.1, 122.5, 126.7, 135.2]
- q10=[63.2, 60.3, 55.7, 52.5, 46.7, 45.3, 41.7, 43.1, 42.6, 45.0] q90=[277.6, 298.6, 323.2, 317.5, 318.2, 317.9, 317.7, 315.2, 326.9, 344.5] modelo=google/timesfm-2.5-200m-pytorch pesos=True (valores limitados a >=0,1s: duracoes nao negativas)

## Auditoria procedimental (Gemini 3.5 Flash-Lite)

- veredito: **conforme** | guardas_ok=total | ressalvas_quantificadas=total
- achados: ['Divergencia pontual registrada no bucket operacao resolvida pelo ensemble.']
- resumo do auditor: Execucao monte carlo auditada com todas as guardas procedimentais atendidas e proveniencia registrada.
- proveniencia: modelo=gemini-3.5-flash-lite via llm.gemini.call_gemini_flash_lite (workload=triagem, JSON) | latencia=842ms | tokens=638 | independencia: juiz primario=Gemini Decision 1 (choice), auditor=Flash-Lite (procedimento)

## Saidas renderizadas (Vega-Lite via vl-convert)

- benchmarks-vegalite-distribuicoes.png (483812 bytes)
- benchmarks-vegalite-distribuicoes.svg (45008 bytes)
- benchmarks-vegalite-forecast.png (268151 bytes)
- benchmarks-vegalite-forecast.svg (24995 bytes)

