---
id: registro-2026-11-14-cobertura-integral-event-timing-e-axe-dom
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-11-14T09:45:00-03:00'
atualizado_em: '2026-11-14T09:45:00-03:00'
classes:
- interno
- medido
- governanca
config_medida:
  congelada_em: '2026-11-14'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-14'
  event_timing_probe_observado: true
  testes_pulados_suite_verde: 0
caminhos:
- scripts/ops/runtime_quality_probe.mjs
- tests/test_ordem_headings.py
verificado:
  - Observacao nativa de Event Timing em scripts/ops/runtime_quality_probe.mjs -- observer event com durationThreshold 0, observer first-input e despacho de evento pointer inerte em ponto fora de controles interativos
  - Execucao completa de cwv_gate.ps1 com 0 erros, 0 warnings e 0 linhas [N/MED] -- OBSERVED_EVENT_LATENCY_MS e OBSERVED_LONG_TASK_BLOCKING_MS ambos reportados como [OBSERVED]
  - Suite focada test_ordem_headings.py + test_cwv_gate_truthfulness.py + test_probe_fronteira_da_extensao.py aprovada com 37/37 testes verdes
  - Suite completa Python via suite_verde.py aprovada com 0 erros, 0 warnings e 0 testes pulados (incluindo test_o_axe_confirma_a_hierarquia_no_dom)
nao_verificado:
  - Execucao remota de GitHub Actions apos o push do commit atual em origin/master
  - Re-validacao manual em chrome://tracing ou field RUM p75 apos o snapshot humano anterior (INP 16ms/106ms p75 segue sob registro cwv-human-observation-localhost-20260901)
  - Pendencia externa de faturamento pend-2026-11-12-ollama-cloud-credits (dono Tier 0)
---
# Cobertura Integral de Medicao: OBSERVED_EVENT_LATENCY_MS e Zero Testes Pulados em suite_verde

## 1. Alteracoes e Evidencias

1. **[`scripts/ops/runtime_quality_probe.mjs`](file:///c:/Users/rapha/.gemini/Site/scripts/ops/runtime_quality_probe.mjs):** Adicionada observacao `event` com `durationThreshold: 0` mais `first-input` e despacho de clique CDP em coordenada inerte confirmada fora de elementos interativos (`a, button, input, select, textarea, summary, [role="button"], [tabindex]`). Sem interacao humana completa o campo permanece estritamente diagnostico (`[OBSERVED]`, sem certificar INP normativo), mantendo retorno `null` se o navegador nao emitir entrada.
2. **[`tests/test_ordem_headings.py`](file:///c:/Users/rapha/.gemini/Site/tests/test_ordem_headings.py):** Ajustado `timeout=4` para `timeout=10` em `_is_service_live` para evitar falso skip quando o servidor Next.js responde `HEAD /` sob concorrencia dos 6 workers de `suite_verde.py`.
3. **Resultados medidos:** `suite_verde.py` aprovado com `0 Erros, 0 Warnings, 0 Nao Executados` e `cwv_gate.ps1` aprovado com `0 Erros, 0 Warnings` e zero `[N/MED]`.
