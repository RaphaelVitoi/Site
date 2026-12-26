---
name: montecarlo-integrado
description: "Monte Carlo integrado (Laya, VegaML, TimesFM 2.5, Vega-Lite) sobre buckets de telemetria Orca (Aeris/Kunstwollen)."
---

# Monte Carlo Integrado — Laya + VegaML + TimesFM 2.5 + Vega-Lite

Script canônico: `reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado.py` (rodar da raiz do `Site` com `.venv/Scripts/python.exe` explícito; sementes fixas).

## 1. Camadas (0–5)

| Camada | Função / Engine |
| :--- | :--- |
| **0 — Prior sintético** | `benchmarks-montecarlo-prior-sintetico.py` (log-normal `n0=8`, posterior t, cauda em 4 vias, cenários A/B/C → `benchmarks-prior-posterior.json`). |
| **1 — Amostragem** | Bootstrap empírico + lognormal (`300k` draws/bucket, erro por 20 lotes, `20k` sprints futuras; outliers Tukey nomeados, nunca deletados). |
| **2 — TimesFM 2.5-200m** | `engine/timesfm_engine.py` (fator tendência `limitado a [0,80; 1,25]`, ponderado por `n/(n+20)`, durações `≥ 0,1s`). |
| **3 — Ensemble** | Média entre minimax MC, **Gemini Decision 2** (`llm/gemini_decisions.py`, primário), **VegaML** (`llm/vegaml_bridge.py`, `CHICO_VEGAML_LOCAL=1`), **Laya** (detector de empate). |
| **4 — Auditor** | **Gemini 3.5 Flash-Lite** (`llm/gemini.py`), independente do juiz primário, audita procedimento com resumo factual. |
| **5 — Vega-Lite** | Specs JSON v5 da rodada atual (PNG/SVG via `vl-convert-python` quando disponível; dado inventado é defeito grave). |

## 2. Perfis & 7 Guardas Obrigatórias

- **Aeris (recursivo 23:30):** camadas 1–2 + proveniência real (neural × analítico × fallback).
- **Kunstwollen (preditivo):** cenários `p10/p50/p90/p99`, minimax-regret (CFR) + ensemble; hipóteses `H-KW` append-only.
- **Guardas:** (1) checar spread/variância neural (degeneração → analítico); (2) JEV baixo = empate de candidatas; (3) distinguir bootstrap `p99` (teto observado) vs lognormal `p99` (extrapolação); (4) sempre reportar `±` erro amostral; (5) `n` pequeno manda no peso; (6) proveniência completa no cabeçalho; (7) independência juiz × auditor.

## 3. Referência Integral sob Demanda

- [references/camadas-e-guardas.md](./references/camadas-e-guardas.md) — detalhamento completo das camadas 0–5, governança de calibração, anti-padrões e referências medidas.
