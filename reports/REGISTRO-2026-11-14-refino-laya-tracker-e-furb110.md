---
id: registro-2026-11-14-refino-laya-tracker-e-furb110
tipo: registro
escopo: Site -- commit complementar com _LatencyTracker thread-safe, _serialize_prediction DRY (C901 <=
  10) e FURB110 em llm/laya_bridge.py e scripts/ops/homologar_laya_gpu.py
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-11-14T12:27:00-03:00'
atualizado_em: '2026-11-14T12:27:00-03:00'
classes:
  - interno
  - medido
  - governanca
  - otimizacao
config_medida:
  congelada_em: '2026-11-14'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-14'
caminhos:
  - llm/laya_bridge.py
  - reports/REGISTRO-2026-11-14-refino-laya-tracker-e-furb110.md
  - scripts/ops/homologar_laya_gpu.py
verificado:
  - ruff format --check, ruff check, ruff check --select C901,PERF,FURB e pyright (0 erros, 0 warnings)
    em llm/laya_bridge.py e scripts/ops/homologar_laya_gpu.py
  - pytest suite S1/S2/Decision1/Stitch (157 passed in 18.53s) e suite_verde.py integral (arvore 1161954b,
    0 erros, 0 warnings, 0 nao executados) ja executadas sobre o codigo exato em disco
  - Daemon live http://127.0.0.1:8192 (PID 19564) operando com esta exata implementacao de _LatencyTracker
    e _serialize_prediction
nao_verificado:
  - Execucao remota de GitHub Actions apos o push final
---

# Refino Estrutural Laya S1 -- _LatencyTracker, _serialize_prediction e FURB110

1. **`scripts/ops/homologar_laya_gpu.py`:** Extracao de `_LatencyTracker` (janela rolante thread-safe com leitura de `last_latency_ms` dentro do lock) e `_serialize_prediction` DRY entre `/predict` e `/solve`, reduzindo `criar_fastapi_app` para complexidade `C901 <= 10`.
2. **`llm/laya_bridge.py`:** Aplicacao de `choice or None` (`FURB110`) em `laya_predict` e `_build_batch_prediction_item`.
3. **Reconciliacao:** Reconcilia os registros vigentes ancorados nestes dois caminhos, incluindo `handoff-2026-11-14-decision1-laya-s1-s2-e-ancoras`.
