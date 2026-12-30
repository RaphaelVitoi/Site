# Relatório — Patch 03 (Bloco E): Benchmark Cego Multi-Modelo PMEV/ICM

- **Data UTC:** `2026-12-30T11:25:12.381661+00:00`
- **Repo HEAD:** `RaphaelVitoi/Site @ f8b16ab`
- **GPU:** `NVIDIA L4` (`22.5 GB` VRAM)
- **Semente:** `20261213` | **Bootstrap:** `2000` reamostras (IC 95%)
- **SHA-256 `data/pmev_benchmark_icm_chipev.v1.json`:** `61c4c7340a22e45325af9244051bec7efde74baeedbc4c6dc4daee45f1bf3e5d`

## Braço 1 — 48 Estados Reais Observados (Lugar Final Real)

| Método | Prob Válida | Simplex OK | Brier Multiclasse (IC 95%) | Log-Loss (IC 95%) | Brier ITM (IC 95%) | EQM Prêmio $EV (IC 95%) | Latência p50 (ms) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- | ---: |
| `Baseline_Uniforme_1_r` | 100.0% | 100.0% | 0.6927 [0.6528, 0.7339] | 1.3153 [1.1641, 1.4682] | 0.1830 [0.1425, 0.2243] | 60.2122 [23.6778, 110.7266] | 0.0 |
| `Baseline_ChipEV` | 0.0% | 0.0% | N/A | N/A | N/A | 46.8230 [20.3504, 84.2158] | 0.0 |
| `Oracle_ICM_Malmuth_Harville` | 100.0% | 100.0% | 0.6850 [0.6119, 0.7526] | 1.2685 [1.1076, 1.4358] | 0.1723 [0.1227, 0.2217] | 46.7371 [19.7821, 81.9085] | 0.0 |
| `Oracle_FGS_depth1_n_le_4` | 0.0% | 0.0% | N/A | N/A | N/A | 12.0746 [7.3885, 17.2590] (n=30) | 0.0 |
| `LLM_qwen25_14b_awq` | 100.0% | 79.2% | 0.6954 [0.6020, 0.7928] | 1.7642 [1.1575, 2.6310] | 0.2016 [0.1187, 0.2953] | 110.9336 [55.1262, 178.3150] | 2975.6 |
| `LLM_qwen25_7b_awq` | 100.0% | 91.7% | 0.7631 [0.6423, 0.8922] | 2.0795 [1.3062, 3.0678] | 0.2223 [0.1411, 0.3099] | 243.6466 [81.2586, 444.2920] | 1604.6 |

## Braço 2 — 240 Cenários de Fronteira PMEV / ICM / Risk Advantage

| Modelo | JSON OK | MAE ICM $EV (IC 95%) | MAE % Pool | Spearman $EV | Erro Conservação $ | MAE Bubble Factor | Acurácia Sinal Risk Adv | Inversão Sinal Risk Adv | Latência p50 (ms) |
| :--- | ---: | :--- | :--- | ---: | :--- | :--- | ---: | ---: | ---: |
| `qwen25_14b_awq` | 100.0% | 9.5614 [8.6774, 10.4727] | 0.0956 [0.0868, 0.1047] | 0.5975 | 1.8471 [0.9116, 3.0126] | 0.4016 [0.3381, 0.4640] | 47.9% | 38.3% | 3083.1 |
| `qwen25_7b_awq` | 100.0% | 109.1004 [42.9977, 184.3200] | 1.0910 [0.4300, 1.8432] | 0.5699 | 289.3631 [124.4752, 471.6428] | 1.1872 [1.0120, 1.3655] | 55.0% | 27.9% | 1626.8 |
