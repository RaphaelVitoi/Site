---
name: montecarlo-integrado
description:
  Monte Carlo integrado com Laya, VegaML, TimesFM 2.5 e Vega-Lite sobre os
  buckets de telemetria da equipe Orca (perfis Aeris recursivo e Kunstwollen
  preditivo).
---

# Monte Carlo Integrado — Laya + VegaML + TimesFM 2.5 + Vega-Lite

Pipeline preditivo sobre os buckets isomórficos da equipe Orca (tipo de hop
operação/execução/medição-profunda × célula classe×executor). Cinco camadas, uma
rodada, proveniência por camada. Script canônico:
`reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado.py` (rodar da
raiz do Site com `.venv/Scripts/python.exe` explícito; sementes fixas;
suppressores S311 cobertos pelo Record-Id
`registro-2026-12-12-monte-carlo-integrado-s311`).

## As cinco camadas

1. **Amostragem ampliada** — bootstrap empírico + lognormal, 300k draws por
   bucket, quantis com erro amostral por 20 lotes; sprint futura (10 hops,
   mistura observada) com 20k sprints sob σ antiga vs σ nova por tipo. Outliers
   Tukey **nomeados e mantidos** — nunca deletados do histórico.
2. **TimesFM 2.5-200m** (`engine/timesfm_engine.py`, modo comercial Apache 2.0,
   pesos do cache HF local) — trajetória dos próximos 10 hops da série global e
   por bucket. Fator de tendência por bucket: média dos 3 primeiros passos ÷
   mediana do bucket, **limitado a [0,80; 1,25]** e ponderado por n/(n+20).
   Durações limitadas a ≥0,1s.
3. **Laya** (`llm/laya_bridge.py`) — `compute_jev_confidence` sobre as
   candidatas de compromisso (pesos inversos ao arrependimento máximo) e
   `laya_shortlist_choice` para ranquear cenários (caminho lexical em CPU;
   `fallback_used` da proveniência é parte do resultado, não detalhe).
4. **VegaML** (`llm/vegaml_bridge.py`, exige `CHICO_VEGAML_LOCAL=1`) —
   `vegaml_decide` com perguntas `noul` por bucket; probabilidades, confiança e
   `calibration_version` no relatório. Indisponível = camada declarada ausente,
   nunca simulada.
5. **Vega-Lite** — specs JSON v5 (distribuições por bucket; série + banda
   q10–q90) com os valores da amostragem **desta** rodada. Spec sem renderer é
   artefato válido; dado inventado na spec é defeito grave.

## Perfil Aeris — recursivo (calibração longitudinal)

Uso: coleta das 23:30 e digests sob demanda. O Aeris roda as camadas 1–2 e
registra no longitudinal: quantis por bucket com erro amostral, fator de
tendência aplicado, anomalias sob σ nova, e o caminho real de cada engine
(neural/analítico/fallback) — a proveniência é o que permite o backtest separar
profecia autorrealizável de confirmação limpa (fractal §13: só conta hipótese
pré-dispatch com fator declarado). Se a trajetória analítica extrapolar para
baixo (artefato de extrapolação linear), o fator limitado continua válido como
viés de ajuste pequeno — nunca como previsão pontual.

## Perfil Kunstwollen — preditivo (cenários julgados)

Uso: antevisão pré/durante/pós-task e insumo pré-gate (nunca veredito — o gate é
do Ars). Consome os quantis ajustados pela tendência, monta cenários
p10/p50/p90/p99, decide o compromisso por minimax-regret (CFR) entre {mediana,
média, média ponderada, prev do Aeris} e submete as candidatas aos dois juízes:
Laya (JEV + shortlist) e VegaML (perguntas noul). Divergência entre juízes é
sinal nomeado no relatório, não empate silencioso. Hipóteses derivadas dos
cenários entram **append-only** no longitudinal do Aeris para backtest (H-KW),
com limiar e janela declarados antes do dispatch.

## Guardas de calibração (obrigatórias, nesta ordem)

1. **Degeneração neural (corrigida, guarda mantida):** a saída constante medida
   em 2026-12-12 (0,96 / 0,31 / 2,15 / 3,42) era fatia errada no extrator legacy
   do engine — ele lia a cabeça (padding) em vez da cauda `[-horizon:]` que a
   API 2.5 devolve; corrigido com teste de regressão
   (`test_extract_legacy_quantiles_takes_tail_not_padding`). A guarda permanece:
   se spread ≈ 0 ou q10=q90, degradar ao analítico e registrar. Nunca publicar
   saída neural sem checar variância.
2. **JEV baixo = candidatas empatadas**, não discordância do Laya: pesos
   inverso-arrependimento próximos entre si produzem confiança baixa mesmo com
   minimax claro — ler os dois números juntos.
3. **Bootstrap p99 é teto observado; lognormal p99 é extrapolação de forma.**
   Declarar qual dos dois sustenta cada decisão que depende da cauda.
4. **Erro amostral por lotes sempre reportado** — quantil sem ± não é medição.
5. **n pequeno manda no peso:** execução (n=4) tem fator de tendência com peso
   0,17 e erro de lote alto na mediana — tratar como sugestão.
6. **Proveniência por camada no cabeçalho do relatório:** caminho de cada engine
   (neural × analítico × lexical), pesos carregados, calibration do VegaML,
   sementes e contagens de amostragem.

## Anti-padrões

- Média pontual publicada sem faixa (p50/p90) e sem n.
- Tendência TimesFM aplicada sem limite [0,80; 1,25] ou sem peso por n.
- Hipótese pós-hoc contada como acerto no backtest.
- Spec Vega-Lite com valores de outra rodada ou inventados.
- Tratar o caminho analítico como "TimesFM 2.5" nos números — o nome do modelo
  no relatório é o que de fato rodou (`model_used` do engine).

## Referências medidas

- Rodada inaugural:
  `reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado-2026-12-12.md`
  - `benchmarks-vegalite-distribuicoes.json` /
    `benchmarks-vegalite-forecast.json`.
- Base (buckets, σ por tipo, CFR): `benchmarks-montecarlo-preditivo.py` e
  `design-aeris-estimador-consultor-2026-12-10.md` §5 (adendo 2026-12-12).
- Engines: `llm/laya_bridge.py` (0.6.0), `llm/vegaml_bridge.py` (0.8B int8,
  `CHICO_VEGAML_LOCAL=1`), `engine/timesfm_engine.py` (2.5-200m Apache 2.0).
