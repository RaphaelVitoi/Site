---
name: timesfm-forecasting
description: "Runbook TimesFM 2.5 (200M PyTorch): previsao zero-shot de series temporais (bankroll, variancia EV, risco RIO)."
---

# TimesFM 2.5 Forecasting (200M PyTorch)

Engine canônico: `engine/timesfm_engine.py` (Google Research TimesFM 2.5, licença Apache 2.0, modo comercial/zero-shot local).

## 1. Quando Usar

Previsão zero-shot de séries temporais no ecossistema (`bankroll`, variância EV, risco RIO, telemetria longitudinal Orca/Aeris, calibração).

## 2. Contrato Operacional

- **Caminho primário:** neural (`timesfm[torch]==3.0.2`, PyTorch 200M).
- **Fallback analítico:** acionado automaticamente quando pesos não estão carregados, histórico insuficiente ou degeneração neural detectada (`spread ≈ 0` / `q10 == q90`) — **sempre declarar `model_used` real**, nunca rotular fallback como TimesFM 2.5.
- **Cauda da API 2.5:** extrator legacy deve fatiar `[-horizon:]` (não a cabeça de padding).
- **Saída mínima:** quantis (`p10`/`p50`/`p90`), flag de suficiência histórica e `model_used`.
- **Verificação:** `uv run --no-sync python -m pytest tests -k timesfm -q`.

## 3. Referência Integral sob Demanda

- [references/runbook-detalhado.md](./references/runbook-detalhado.md) — instalação, parâmetros, integração `dream_timesfm_forecaster.py`, receitas PMev e troubleshooting completos.
