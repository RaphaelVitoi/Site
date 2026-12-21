---
id: registro-2026-11-29-s1-vegaml-timesfm-cascata
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor:
  "Devin (SWE-2 Flash) [Tier 1] -- sessao
  devin-swe2-site-2026-11-29-s1-vegaml-timesfm"
criado_em: "2026-11-29T00:00:00-03:00"
atualizado_em: "2026-11-29T00:00:00-03:00"
commit: HEAD
title: "Registro — cascata S1 vegaml, pseudo-labeling flash-lite e wire TimesFM+S1"
type: registro
status: active
owner: devin-swe2-flash
updated_at: 2026-11-29
verificado:
  - "76 testes pytest focados dream_rsi/timesfm verdes; 99 testes vegaml/gemini/laya verdes"
  - "ruff check + ruff format limpos nos arquivos tocados"
  - "Loop fechado live: 40 pseudo-labels -> vegaml_calibrate -> calibration_version no decide"
  - "TimesFM 3.0 covariates: forecast finito multivariado, canal past_future_covariates ativo (effect MAE 3.83)"
  - "Wire should_prune_with_laya_s1: smoke com forecaster mock — sinal presente chama variante S1, ausente cai no preditivo puro"
  - "tsc --noEmit limpo no frontend"
nao_verificado:
  - "Labeling flash-lite em lote ao vivo (quota 429 no momento do commit; parse/alinhamento testado com mock)"
  - "Inferencia Laya :8192 real no caminho de poda Dream-RSI (servico fora no smoke; fallback verificado)"
  - "Suite pytest ampla completa (rodada focada nos modulos tocados)"
referencias_nao_resolviveis:
- data/vegaml_calibration.json
---

# Registro — cascata S1 vegaml, pseudo-labeling e wire TimesFM+S1

## Escopo

Bloco de trabalho da sessão Devin SWE-2 Flash (continuação do arco vegaml/laya):

1. **Cascata de decisao S1 completa**: `laya` (mmBERT ~33ms) -> `vegaml` vega-U
   0.8B int8 (~3s CPU, probs calibradas + conformal + abstain) -> nuvem
   (gemini-decision-1) -> heuristico local. `llm/vegaml_bridge.py` (novo) +
   tier vegaml em `llm/gemini_decisions.py` com escalonamento por
   `unsettled`/`route=review` da cascade nativa vegaml.
2. **Calibracao fechada**: `scripts/vegaml_calibrate.py` gera
   `data/vegaml_calibration.json`; `vegaml_decide` aplica `calibration_version`
   e `calibrated: true` (verificado live).
3. **Pseudo-labeling flash-lite**: `scripts/vegaml_pseudolabel.py` gera states
   por pack e rotula com `gemini-3.5-flash-lite`; pending queue
   (`<out>.pending.jsonl`) preserva states sob 429; `--label-batch N`
   rotula N states por request (mitigacao de quota RPM/cota diaria, com
   fallback individual nos itens invalidos). Packs canonicos em
   `frontend/src/constants/s1-question-packs.json` (fonte unica).
4. **Fine-tune local adaptado**: `scripts/vegaml_finetune_local.py` deriva do
   `vega_finetune.py` upstream — adapter gated 0.84M params/qid, split por
   hash, negatives de outras qids, `eng._core()` para checkpoint vega-U,
   int8 CPU. Custo medido: extract ~0.9 itens/s.
5. **Wire TimesFM+S1**: `DreamTimesFMForecaster.s1_signal_for_node()` emite
   sinal `(noul, choice, confidence)` via `laya_predict_remote` (:8192) e
   `TimesFMPredictivePolicy.should_prune` consome
   `should_prune_with_laya_s1` quando o sinal existe (auto-deteccao por
   `getattr`, injecao opcional via `s1_signal=`); kill-switch
   `CHICO_DREAM_S1_PRUNE=0`; fallback para `should_prune_predictively`.
6. **Spike TimesFM**: `scripts/timesfm_spike.py` — 2.5 (Apache-2.0, 200M,
   univariado) e 3.0 (Non-Commercial, pesquisa; 330M, multivariado +
   covariaveis passadas/futuras). Smoke `--covariates` validou o canal
   `past_future_covariates` com cenario torneio/ICM sintetico.
7. **Frontend**: pagina `/templo/s1-cascade` + proxy
   `app/api/sota/s1/probe` com `encaminharAoNexus` (sessao + Bearer +
   X-User-Token, timeout 150s).

## Supressoes de seguranca ancoradas neste registro

- `scripts/laya_teacher_canary.py:147` — `noqa: S310`: `urllib.request.Request`
  para endpoint OpenAI-compat local configurado pelo operador (canario de
  teacher; URL vem de env, nao hardcoded).
- `scripts/laya_teacher_canary.py:154` — `noqa: S310`: `urlopen` no mesmo
  endpoint local do canario.
- `scripts/vegaml_finetune_local.py:56` — `noqa: S324`: `hashlib.sha1`
  usado para split deterministico 70/15/15 de dados de treino; nao e
  primitiva de seguranca.

## Nao-verificado assumido

- Throughput real do `--label-batch` sob quota flash-lite (429 ativo no
  commit); alinhamento validado com mock, parse por chave `"i"` + posicao.
- Caminho Laya :8192 na poda Dream-RSI em producao (servico fora no smoke;
  `laya_predict_remote` retorna None -> fallback preditivo, verificado).
