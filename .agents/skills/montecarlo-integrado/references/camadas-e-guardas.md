> Referência integral sob demanda de `montecarlo-integrado` (camadas 0–5 e guardas integrais).

---
name: montecarlo-integrado
description: "Monte Carlo integrado (Laya, VegaML, TimesFM 2.5, Vega-Lite) sobre buckets de telemetria Orca (Aeris/Kunstwollen)."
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
2. **TimesFM 2.5-200m** — trajetória dos próximos 10 hops da série global e por
   bucket. Contrato do engine (licenças Apache 2.0 do Google, modo comercial,
   caminho neural primário) é da skill `timesfm-forecasting` §2 — aqui só o
   consumo: fator de tendência por bucket = média dos 3 primeiros passos ÷
   mediana do bucket, **limitado a [0,80; 1,25]** e ponderado por n/(n+20).
   Durações limitadas a ≥0,1s.
3. **Ensemble de julgamento (todos ligados)** — o compromisso pontual é a média
   das distribuições disponíveis sobre as candidatas: (a) inverso-arrependimento
   do minimax MC; (b) **Gemini Decision 2** (`llm/gemini_decisions.py`, juiz
   primário: choice ponderado sobre as candidatas + noul de subestimação, com
   latência/tokens/modelo no relatório); (c) **VegaML** (`llm/vegaml_bridge.py`,
   exige `CHICO_VEGAML_LOCAL=1`: corroboração noul com `calibration_version`,
   entra como distribuição construída da p(média)). **Laya**
   (`compute_jev_confidence` + shortlist lexical) atua como detector de empate.
   A candidata `prior_p50` (posterior da camada 0) entra no conjunto via
   sidecar. Divergência argmax ≠ minimax é nomeada. Indisponível sai da média e
   é declarado — nunca simulado.
4. **Auditor procedimental** — Gemini 3.5 Flash-Lite
   (`llm.gemini.call_gemini_flash_lite`, workload triagem, JSON estruturado)
   audita o _procedimento_ da rodada (guardas cumpridas, proveniência
   registrada, ressalvas quantificadas) com veredito conforme /
   conforme-com-ressalvas / não-conforme no relatório. Independência
   obrigatória: o auditor nunca é o juiz primário da rodada (Gemini Decision 2
   julga candidatas; Flash-Lite audita o processo a partir do resumo factual
   montado da própria execução). Indisponível = declarado.
5. **Vega-Lite** — specs JSON v5 (distribuições por bucket; série + banda
   q10–q90) com os valores da amostragem **desta** rodada, renderizadas em
   PNG/SVG via vl-convert (`vl-convert-python` no pyproject) quando disponível.
   Spec sem renderer é artefato válido (ausência declarada na saída); dado
   inventado na spec é defeito grave.

## Camada 0 — Base sintética e pooling parcial (antes da amostragem)

Script:
`reports/orca-team-test-2026-12-08/benchmarks-montecarlo-prior-sintetico.py`.
Prior log-normal por bucket de **alta probabilidade declarada**: pseudo-contagem
n0=8 centrada no nível global ponderado deslocado pelo fator de tendência
TimesFM 2.5 (log), dispersão = dispersão log global. Posterior preditivo t (df =
n0 + n_eff − 1) com incerteza de hiperparâmetro por MC; cauda reportada em 4
vias (bootstrap-teto, lognormal, t com intervalo, GPD POT com IC). Resolve as
três ressalvas estruturais: (1) cauda além do observado vira intervalo, não
convenção de modelo escolhida em silêncio; (2) bucket pequeno (execução n=4)
ganha posterior com peso de prior declarado (69% na v1) — sugestão quantificada,
não estatística seca; (3) proveniência disputada vira cenários A (como
apresentado) / B (peso ½) / C (excluído) com SD de sensibilidade — o pooled vira
faixa entre cenários.

**Governança de calibração dos pesos (v1 arbitrada):** n0, centros e caps são
parâmetros versionados, recalibrados por (i) arbitragem do Tier 0; (ii)
handoff/relatório do Tier 1 a Aeris/Kunstwollen; (iii) monitoramento do Tier 1
sobre a equipe Orca e as automações diárias (coleta 23:30 do Aeris + higiene);
(iv) reforço calibrado §13 (sinal dentro/fora da faixa por hop). Prior que erra
sistematicamente é revisto no nó — histórico nunca é deletado. A posterior
cenário A é publicada em sidecar (`benchmarks-prior-posterior.json`) e entra
como candidata `prior_p50` no ensemble da camada de julgamento.

## Perfil Aeris — recursivo (calibração longitudinal)

Uso: coleta das 23:30 e digests sob demanda. O Aeris roda as camadas 1–2 e
registra no longitudinal: quantis por bucket com erro amostral, fator de
tendência aplicado, anomalias sob σ nova, e o caminho real de cada engine
(neural/analítico/fallback) — a proveniência é o que permite o backtest separar
profecia autorrealizável de confirmação limpa (fractal §13: só conta hipótese
pré-dispatch com fator declarado). O caminho é neural (2.5-200m, verificado
pós-correção); o analítico só entra como fallback declarado (sem pesos ou
degeneração detectada), e seu fator limitado vale como viés de ajuste pequeno —
nunca como previsão pontual.

## Perfil Kunstwollen — preditivo (cenários julgados)

Uso: antevisão pré/durante/pós-task e insumo pré-gate (nunca veredito — o gate é
do Ars). Consome os quantis ajustados pela tendência, monta cenários
p10/p50/p90/p99, decide o compromisso por minimax-regret (CFR) entre {mediana,
média, média ponderada, prev do Aeris, prior_p50 da camada 0} e submete as
candidatas ao ensemble (minimax + Gemini Decision 2 primário + VegaML; Laya =
detector de empate). Divergência entre juízes é sinal nomeado no relatório, não
empate silencioso. Hipóteses derivadas dos cenários entram **append-only** no
longitudinal do Aeris para backtest (H-KW), com limiar e janela declarados antes
do dispatch.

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
   minimax claro — ler os dois números juntos; com o ensemble ligado, empate do
   Laya não bloqueia (quem discrimina é Gemini + minimax).
3. **Bootstrap p99 é teto observado; lognormal p99 é extrapolação de forma.**
   Declarar qual dos dois sustenta cada decisão que depende da cauda.
4. **Erro amostral por lotes sempre reportado** — quantil sem ± não é medição.
5. **n pequeno manda no peso:** execução (n=4) tem fator de tendência com peso
   0,17, erro de lote alto na mediana e posterior da camada 0 com 69% de prior —
   tratar como sugestão quantificada (peso e SD declarados), nunca como medição.
6. **Proveniência por camada no cabeçalho do relatório:** caminho de cada engine
   (neural × analítico × lexical), pesos carregados, calibration do VegaML,
   sementes e contagens de amostragem.
7. **Independência juiz × auditor:** o modelo que julga candidatas não audita o
   próprio julgamento; o resumo entregue ao auditor é factual (contagens,
   caminhos, divergências), nunca a narrativa dos juízes.

## Anti-padrões

- Média pontual publicada sem faixa (p50/p90) e sem n.
- Tendência TimesFM aplicada sem limite [0,80; 1,25] ou sem peso por n.
- Hipótese pós-hoc contada como acerto no backtest.
- Spec Vega-Lite com valores de outra rodada ou inventados.
- Tratar o caminho analítico como "TimesFM 2.5" nos números — o nome do modelo
  no relatório é o que de fato rodou (`model_used` do engine).
- Publicar prior sem peso/SD declarados, ou proveniência disputada como ponto
  único sem cenários A/B/C.
- Mesmo modelo julgando candidatas e auditando o próprio julgamento; auditor
  alimentado com narrativa em vez do resumo factual da execução.

## Referências medidas

- Rodada inaugural:
  `reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado-2026-12-12.md`
  - `benchmarks-vegalite-distribuicoes.json` /
    `benchmarks-vegalite-forecast.json`.
- Base (buckets, σ por tipo, CFR): `benchmarks-montecarlo-preditivo.py` e
  `design-aeris-estimador-consultor-2026-12-10.md` §5 (adendo 2026-12-12).
- Engines: `llm/laya_bridge.py` (0.6.0), `llm/vegaml_bridge.py` (0.8B int8,
  `CHICO_VEGAML_LOCAL=1`), `llm/gemini_decisions.py` (Gemini Decision 2, juiz
  primário), `llm/gemini.py` (Gemini 3.5 Flash-Lite, auditor procedimental),
  `engine/timesfm_engine.py` (2.5-200m Apache 2.0 do Google).
