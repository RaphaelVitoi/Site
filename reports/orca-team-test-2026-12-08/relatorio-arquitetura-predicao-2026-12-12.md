---
id: registro-2026-12-12-relatorio-arquitetura-predicao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T13:30:00-03:00
commit: 8c6f60d2
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - ".agents/skills/timesfm-forecasting/SKILL.md"
  - ".agents/skills/montecarlo-integrado/SKILL.md"
  - ".agents/skills/fractal-delegation/SKILL.md"
  - "skills_library/index.json"
  - "skills_library/cookbooks/data-timeseries-forecast.yaml"
  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-prior-sintetico.py"
  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-prior-sintetico-2026-12-12.md"
  - "reports/orca-team-test-2026-12-08/benchmarks-prior-posterior.json"
  - "reports/orca-team-test-2026-12-08/benchmarks-vegalite-prior-preditivo.json"
  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado.py"
  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado-2026-12-12.md"
  - "reports/orca-team-test-2026-12-08/benchmarks-vegalite-distribuicoes.json"
  - "reports/orca-team-test-2026-12-08/benchmarks-vegalite-forecast.json"
  - "reports/orca-team-test-2026-12-08/REGISTRO-2026-12-12-reconciliacao-arquitetura-predicao.md"
verificado:
  - "correcao TimesFM 2.5 (commit 8c6f60d2): extrator legacy fatiava a
    cabeca/padding; cauda [-horizon:] com regressao dedicada verde; caminho
    neural primario verificado (pesos google/timesfm-2.5-200m-pytorch, Apache
    2.0 do Google)"
  - "camada 0 executada: prior sintetico n0=8, pooling parcial log-normal,
    posterior t com incerteza de hiperparametro (MC 50k), cauda 4 vias, cenarios
    de proveniencia A/B/C com SD de sensibilidade"
  - "ensemble todos-ligados executado: minimax + Gemini Decision 1 (choice
    primario) + VegaML (calibration_version) + Laya detector de empate;
    candidata prior_p50 da camada 0 via sidecar; divergencia operacao nomeada"
  - "auditoria procedimental Gemini 3.5 Flash-Lite executada na rodada canonica:
    veredito conforme-com-ressalvas, guardas_ok=total, achados pertinentes, 688
    tokens, modelo distinto do juiz primario"
  - "skills harmonizadas em camadas L1/L2/L3 com ponteiros cruzados; cookbook
    data-timeseries-forecast e indice atualizados (censo 17); testes focalizados
    e gates verdes staged"
  - "specs Vega-Lite renderizadas em PNG/SVG via vl-convert-python (1.9.0,
    pyproject) pelos dois scripts do pipeline, com conferencia visual das 3
    figuras (secao 10); sem a biblioteca, os scripts declaram a ausencia e as
    specs JSON permanecem o artefato"
nao_verificado:
  - "variancia entre rodadas das probabilidades dos juizes externos (Decision
    1/VegaML sao medicoes datadas de cada rodada, nao constantes)"
  - "cobertura empirica dos intervalos preditivos ao longo do tempo (backtest
    longitudinal acumula nas coletas 23:30; primeira leitura e processo, nao
    fato consumado)"
  - "GPD em buckets com excedencias <4 (indisponivel declarado; forma de cauda
    nesses buckets segue apoiada na preditiva t com intervalo largo)"
referencias_nao_resolviveis:
  - llm/gemini.py
---

# Relatorio consolidado — arquitetura de predicao refeita (2026-12-12)

## 1. Decisao executiva

O impasse registrado nas rodadas de telemetria — (i) cauda do Monte Carlo como
convencao de modelo, (ii) execucao com n=4 tratado como estatistica, (iii)
pooled de 34 hops herdando transcricoes disputadas S5+S6 — esta **resolvido
estruturalmente**: nenhum numero e mais publicado como ponto fingido. Cada
quantidade carrega desvio proporcional a evidencia, e a parcela epistemica do
desvio encolhe com 1/raiz(n0+n) conforme a amostragem monitorada cresce. O que
resta nao e ignorancia escondida: e o processo de calibracao medido (cobertura
dos intervalos no backtest longitudinal), com piso na variabilidade intrinseca
dos hops.

## 2. Arquitetura final em camadas

| Camada       | Artefato                                                                                                             | Contrato unico                                                                                                          |
| :----------- | :------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------- |
| L0 codigo    | `engine/timesfm_engine.py`, `llm/laya_bridge.py`, `llm/vegaml_bridge.py`, `llm/gemini_decisions.py`, `llm/gemini.py` | chamadas reais, proveniencia por engine                                                                                 |
| L1 temporal  | skill `timesfm-forecasting`                                                                                          | licencas (2.0/2.5 Apache do Google liberado; 3.0 NC proibido comercial), invocacao neural primaria, invariante de saida |
| L2 pipeline  | skill `montecarlo-integrado` + scripts em `reports/orca-team-test-2026-12-08/`                                       | composicao sobre buckets; perfis Aeris e Kunstwollen                                                                    |
| L3 protocolo | `fractal-delegation` §§12–13                                                                                         | papeis, backtest, separacao profecia autorrealizavel (§13), sem copiar contrato das camadas abaixo                      |

Roteamento: cookbook `data-timeseries-forecast` (skills: data-analyst-sota,
mcp-toolbox-database, timesfm-forecasting, montecarlo-integrado) e manifesto
declarando as duas skills no @pesquisador sustentam a descoberta; a ponte
Antigravity (suite canonica allowlistada) nao foi alterada —
montecarlo-integrado vive na suite local descoberta por varredura.

## 3. Camada 0 — base sintetica e pooling parcial

Prior log-normal por bucket: pseudo-contagem **n0=8** ("observacoes" sinteticas
de alta probabilidade), centro = nivel global ponderado (mu=4,953; sigma=0,721)
deslocado pelo fator de tendencia TimesFM 2.5 neural, dispersao = sigma global.
Posterioris (cenario A):

| Bucket           |   n | Peso do prior | Posterior mu/sigma (log) | Preditiva t p50/p90/p99             |
| :--------------- | --: | ------------: | :----------------------- | :---------------------------------- |
| operacao         |  17 |           33% | 4,772 / 0,555 (df 23)    | 118s / 249s / 487s [377; 714]       |
| execucao         |   4 |           69% | 4,950 / 0,633 (df 11)    | 141s / 347s / 848s [557; 1.828]     |
| medicao-profunda |  13 |           40% | 5,157 / 0,869 (df 19)    | 174s / 566s / 1.667s [1.078; 3.275] |

- **Cauda em 4 vias** (p99): operacao — bootstrap-teto 218s, lognormal 281s, t
  487s [377; 714], GPD 385s [245; 462]; execucao — 287s / 413s / 848s [557;
  1.828], GPD indisponivel; medicao — 1.846s / 1.600s / 1.667s [1.078; 3.275],
  GPD indisponivel. A preditiva t e deliberadamente mais larga que o lognormal
  plug-in porque carrega incerteza de parametro alem da variabilidade: o
  intervalo, nao o centro, e a informacao confiavel para decisao de cauda.
- **Proveniencia em cenarios:** A (como apresentado) vies mediano pooled 0,784;
  B (disputados S5-F1..F6+S6-F3 a peso 0,5) 0,784; C (disputados excluidos, 27
  linhas) 0,772. SD de sensibilidade: p50 0–5s por bucket; p99 de
  medicao-profunda 298s (a linha disputada de 1.846s _e_ a cauda). Gatilho de
  arbitragem declarado: SD do p50 > ~10% da mediana do bucket.

## 4. Ensemble de julgamento (todos ligados)

Compromisso pontual = media das distribuicoes disponiveis sobre as candidatas
{mediana, media, media_ponderada, prev_mediano_aeris, prior_p50 (camada 0 via
sidecar)}: (a) inverso-arrependimento do minimax MC; (b) Gemini Decision 1 (juiz
primario, choice ponderado); (c) VegaML convertido em distribuicao a partir de
p(media adequada), com calibration_version. Laya = detector de empate (JEV
0,02–0,03 nas tres buckets: candidatas proximas demais para discriminar — nao
bloqueia o ensemble).

Rodada canonica de 2026-12-12: operacao — minimax puro virou para prior_p50
(arrependimento 100s) e Gemini tambem escolheu prior_p50 (0,41), mas o ensemble
mediou para top=media, compromisso **111s** (DIVERGENCIA nomeada); execucao —
consenso media (Gemini 0,63 + Vega 0,92), compromisso **149s**; medicao-profunda
— consenso media_ponderada (Gemini 0,81), compromisso **281s**. Probabilidades
de juizes externos sao medicoes datadas da rodada (variam entre execucoes); a
amostragem subjacente e deterministica (sementes fixas).

## 5. Auditoria procedimental

Gemini 3.5 Flash-Lite (`llm.gemini.call_gemini_flash_lite`, workload triagem,
JSON estruturado) audita o procedimento — nunca as candidatas — a partir de
resumo factual montado da propria execucao (contagens, outliers, caminhos de
engine, pesos de prior, juizes respondentes, divergencias). Independencia:
modelo distinto do juiz primario por desenho e por guarda da skill. Rodada
canonica: **conforme-com-ressalvas** (guardas_ok=total;
ressalvas_quantificadas=parcial), achados = divergencia nomeada em operacao e
outlier mantido em medicao-profunda; latencia 1.291ms, 688 tokens. Indisponivel
= declarado sem bloquear a rodada.

## 6. Correcao TimesFM 2.5 (commit 8c6f60d2, referencia)

A API legacy devolve a sequencia completa com padding constante a esquerda
(2.016 posicoes) e o futuro no fim; o extrator fatiava a cabeca e produzia
constante (3,42 na serie global) com q10=q90. Fix de uma linha (cauda
`[-horizon:]`, convencao do backtest da propria lib), regressao dedicada
vermelha→verde, forecast neural real verificado nas series. A guarda de
degeneracao permanece como invariante de consumo nas skills L1/L2.

## 7. Governanca de calibracao dos pesos

Hiperparametros da base (n0=8, centros, caps [0,80; 1,25], pesos por n/(n+20))
sao v1 arbitrada, recalibrados por quatro canais nomeados pelo Tier 0: **(i)
arbitragem** — mudanca de hiperparametro e decisao registrada; **(ii)
handoff/relatorio** — Tier 1 entrega a base e os desvios a Aeris/Kunstwollen,
que registram no longitudinal; **(iii) monitoramento diario** — coleta 23:30 do
Aeris + higiene do Tier 1 medem cobertura empirica dos intervalos (proporcao de
reais dentro das faixas preditas) e declaram deriva; **(iv) reforco calibrado
(§13)** — sinal por hop dentro/fora da faixa alimenta o posterior; prior
sistematicamente errado e revisto no no competente. Historico nunca e deletado:
cenarios e revisoes substituem, nunca apagam.

## 8. Evidencia de verificacao desta rodada

- Scripts canonicos re-executados apos otimizacoes (timestamps dinamicos de
  rodada; numeros de amostragem identicos; ensemble identico a rodada anterior).
- Ruff e pyright limpos nos dois scripts; suites focalizadas verdes (governanca
  de skills, paridade/roteamento ICM, engine TimesFM — 57 passed na verificacao
  pre-consolidado).
- Portoes `record_gate.py` e `record_anchor_gate.ps1` aprovados sobre o conjunto
  staged (reconciliacao central dos registros ancorados incluida).
- Otimizacoes aplicadas nesta revisao: timestamps de rodada dinamicos nos dois
  scripts (antes constantes desatualizadas), docstring da camada temporal
  harmonizada com o caminho neural primario, remocao de `os.environ.setdefault`
  vestigial na camada 0, referencias de engines completadas na skill L2 (Gemini
  Decision 1 + Flash-Lite).

## 9. Residuos nomeados

- Renderizacao visual das specs Vega-Lite nao verificada em navegador (altair
  ausente; specs estruturalmente validas com valores da rodada).
- GPD indisponivel em execucao/medicao-profunda por excedencias <4 — cauda
  nesses buckets apoiada na preditiva t de intervalo largo, declarada.
- Cobertura empirica dos intervalos e processo: primeira leitura real vem das
  proximas coletas/backtest; ate la, calibracao e desenho monitorado, nao fato
  consumado.
- Variancia entre rodadas dos juizes externos deve ser lida como incerteza de
  medicao do julgamento, nunca como erro de amostragem.

## 10. Figuras renderizadas (Vega-Lite -> PNG/SVG via vl-convert)

Geradas pelos dois scripts do pipeline a partir das specs JSON da rodada (mesmos
valores); verificacao visual conferida em 2026-12-12 (outlier de 1.846s visivel
na serie; banda neural q10–q90 integra; intervalos da camada 0 legiveis).

![Distribuicoes bootstrap por tipo de hop](benchmarks-vegalite-distribuicoes.png)

![Serie longitudinal e trajetoria TimesFM](benchmarks-vegalite-forecast.png)

![Preditiva t por bucket (camada 0)](benchmarks-vegalite-prior-preditivo.png)

## 11. Adendo P1 — propagação 6/6 confirmada (2026-12-12, Tier 1 por ordem do Tier 0)

A premissa P1 registrada na sessão do grupo (5/6 por ordem
mecânica/indisponibilidade de servidor, provável 6/6) **confirma-se 6/6**: o
sexto assentimento completou o ciclo sem divergência de conteúdo — motivo: a
lacuna era mecânica (servidor), não de célula. O registro desta confirmação vive
no adendo §7 do INDICE do arcabouço oficial
(`arcabouco-oficial-2026-12-12/INDICE.md`), sem tocar nos textos assentados. Na
mesma ordem, os hops pré-23:30 foram aprovados — começando pela re-medição
numérica do [slug] vivo (renderer restaurado no intake, dono nomeado, passo 0
duplo congelado no despacho) e o passo 0 do próximo ciclo, despachados pelo Tier
1 à Virtus (PRE23-01).
