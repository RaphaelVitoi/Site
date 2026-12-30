---
id: auditoria-sprint2-adversarial-timesfm
tipo: auditoria
escopo: Site -- Sprint Cientifico 2 (Live Auditor Adversarial + Bankroll Drift + TimesFM 2.5)
autor: Gemini 4 Helium
criado_em: '2026-12-30'
atualizado_em: '2026-12-30'
caminhos:
- reports/auditoria_sprint2_adversarial_timesfm.md
- reports/auditoria_sprint2_adversarial_timesfm.json
- engine/bankroll_drift.py
- tests/test_live_auditor_adversarial.py
- tests/test_bankroll_drift_and_timesfm_license.py
- scripts/validation/bench_live_auditor_sla.py
- scripts/validation/backtest_timesfm_drift.py
verificado:
- 'bateria adversarial Zero-PII (Python + TS + PDF), 4 selos e trava de escopo 3A.2 executados'
- 'backtest rolling-origin sem vazamento futuro executado com seed 20261213'
- 'backend neural medido explicitamente: timesfm-weights (weights_loaded=True)'
- 'engine/pmev_h8_drift.py preservado intacto (0 linhas alteradas) e Bloco C vegaml SKIPPED (0 CCUs)'
nao_verificado:
- 'validacao externa de campo campo_sprint1 segue em 0/5'
---

# Patch 04 — Sprint Científico 2: Auditoria Adversarial & Backtest *Rolling-Origin*

- **Data:** `2026-12-30` | **Semente validação:** `20261213` | **Semente calibração CUSUM:** `9876543`
- **Veredito Onda 3 (Patch 05):** **`GO`**
- **Bloco C (`vegaml`):** `SKIPPED` (`0 CCUs`)
- **Hard Lock `engine/pmev_h8_drift.py`:** `0` linhas alteradas
- **Estado de campo Sprint 1:** `campo_sprint1: 0/5`

## 1. Bloco A — SLA, Memória e Amostra HM2 Local (PMev Live Auditor)

| Lote (mãos) | Runs | p50 (ms) | p95 (ms) | p99 (ms) | Pico RAM (MB) | ICM Exato | Parciais | SLA `< 60s` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 100 | 15 | 126.75 | 134.04 | 139.43 | 0.354 | 88 | 12 | PASS |
| 500 | 10 | 673.01 | 709.38 | 712.75 | 1.743 | 438 | 62 | PASS |
| 2000 | 5 | 2800.08 | 3025.68 | 3047.47 | 7.323 | 1750 | 250 | PASS |

### Amostra local `handhistories.parquet` (somente métricas agregadas)
- Linhas amostradas: `2000` | PS NLHE MTT: `1428` | Aceitas: `1424` | Outros rejeitados: `572` | Vazamentos PII: `0` | Parse p50/p95: `0.359 / 0.805 ms`
- Motivos bloqueados fora de escopo: `{"fora de NLHE MTT / outlier (1)": 4}`

## 2. Bloco B — Detector de Drift de ROI (`engine/bankroll_drift.py`)

- Calibração separada (seed `9876543`): `k = 0.05`, `h_known = 174.89`, `h_base = 106.08` (alvo FPR `3.5%`).

### H0 (Estacionário, ROI `+15%`, zero drift real)

| N | Trajetórias | FPR (ROI conhecido) | FPR (janela baseline) | Downswings `>= 40 BI` | FPR em DD severo (conhec./base) |
| ---: | ---: | ---: | ---: | ---: | :--- |
| 500 | 250 | 0.40% | 0.00% | 245 | 0.4% / 0.0% |
| 1000 | 250 | 1.60% | 0.00% | 250 | 1.6% / 0.0% |
| 2000 | 250 | 2.80% | 6.80% | 250 | 2.8% / 6.8% |
| 3000 | 250 | 3.20% | 8.80% | 250 | 3.2% / 8.8% |

### H1 (Drift injetado após `t0 = 300`, `N = 2000`)

| Drift (p.p.) | Poder (ROI conhec.) | Lag mediano | Poder (janela base) | Lag mediano |
| ---: | ---: | ---: | ---: | ---: |
| -5 | 5.6% | 1047.0 | 6.0% | 1165.0 |
| -10 | 6.4% | 1078.0 | 11.2% | 1177.0 |
| -20 | 13.2% | 1019.0 | 16.4% | 1210.0 |

> **Limite informacional de Neyman-Pearson (MTT top-heavy, `sigma ~ 5.3 BI`):** para poder `80%` (`alpha = 5%` unilateral) num teste z simples, detectar `-5 pp` exige `N ~ 69.400` torneios, `-10 pp` exige `N ~ 17.360` e `-20 pp` exige `N ~ 4.340`. Em `N = 2.000`, o baixo poder em `-5/-10 pp` nao e defeito do CUSUM — e propriedade matematica da variancia de MTT, razao pela qual `engine/bankroll_drift.py` expoe `MDE` e `power` explicitamente em toda chamada.

## 3. Bloco B — Backtest *Rolling-Origin* `[Q10, Q90]` (Alvo `80%`, banda `75%–85%`)

- **Backend neural:** `timesfm-weights` (`weights_loaded=True`, `google/timesfm-2.5-200m-pytorch`, `Apache 2.0 (Permissivo / Comercial)`)
- **Modo CQR:** `asymmetric_per_tail_online_causal` (`560` trajetorias independentes: `60` warmup + `500` OOS estritamente online por horizonte).
- **Tempo carga/backtest:** `4.82 s` / `395.08 s` (`h=250` via blocos causais de 5 torneios).

| Horizonte | Método | Cob. Bruta | Pinball Bruto | Largura Bruta (BI) | Cob. CQR Causal | Pinball CQR | Largura CQR (BI) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 50 | `stationary_bootstrap` | 74.5% | 11.7572 | 74.5 | 82.6% | 11.4156 | 98.5 |
| 50 | `timesfm_2p5_neural` | 65.9% | 11.9873 | 55.6 | 81.4% | 11.1235 | 98.9 |
| 50 | `timesfm_analytic_fallback` | 95.2% | 35.5305 | 491.4 | 82.0% | 32.2145 | 289.9 |
| 100 | `stationary_bootstrap` | 62.5% | 20.2748 | 105.7 | 81.8% | 19.2152 | 166.7 |
| 100 | `timesfm_2p5_neural` | 56.8% | 20.4840 | 75.3 | 78.8% | 18.5218 | 173.9 |
| 100 | `timesfm_analytic_fallback` | 93.2% | 58.3815 | 694.9 | 79.6% | 55.8261 | 433.3 |
| 250 | `stationary_bootstrap` | 56.2% | 37.9648 | 172.7 | 79.6% | 34.8005 | 319.4 |
| 250 | `timesfm_2p5_neural` | 45.9% | 34.8803 | 98.8 | 82.0% | 28.6079 | 297.4 |
| 250 | `timesfm_analytic_fallback` | 76.2% | 66.8633 | 494.7 | 79.8% | 67.7826 | 535.7 |

## 4. Critérios do Gate para Onda 3 (Patch 05)

- `sla_100_500_under_60s`: **PASS**
- `hm2_zero_pii_leaks`: **PASS**
- `h0_fpr_le_10pct_known_and_baseline`: **PASS**
- `timesfm_2p5_weights_loaded`: **PASS**
- `timesfm_2p5_cqr_coverage_75_85`: **PASS**
- `bootstrap_cqr_coverage_75_85`: **PASS**
