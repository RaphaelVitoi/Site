---
id: registro-2026-11-14-polling-inpage-event-timing-s9382
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-11-14T09:55:00-03:00'
atualizado_em: '2026-11-14T09:55:00-03:00'
classes:
- interno
- medido
- governanca
config_medida:
  congelada_em: '2026-11-14'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-14'
  regra_sonarlint: javascript:S9382
caminhos:
- scripts/ops/runtime_quality_probe.mjs
verificado:
  - Execucao direta de node scripts/ops/runtime_quality_probe.mjs contra http://127.0.0.1:9223 e http://localhost:3000/ retornou exit 0 com eventLatencyMs 24ms e 0 violacoes axe
  - Suite test_probe_fronteira_da_extensao.py + test_cwv_gate_truthfulness.py aprovada com 32/32 testes verdes e 0 warnings
  - npx eslint --no-ignore scripts/ops/runtime_quality_probe.mjs aprovado com exit 0 e 0 erros
nao_verificado:
  - Execucao remota de GitHub Actions apos o push em origin/master
  - Pendencia externa de faturamento pend-2026-11-12-ollama-cloud-credits (dono Tier 0)
---
# Eliminacao de await em Laco (SonarLint javascript:S9382) em runtime_quality_probe.mjs

## 1. Alteracao e Evidencia

1. **[`scripts/ops/runtime_quality_probe.mjs`](file:///c:/Users/rapha/.gemini/Site/scripts/ops/runtime_quality_probe.mjs#L240-L259):** Substituido o laco `while (Date.now() < prazo)` que executava `await runtimeValue(...)` e `await new Promise(...)` por uma unica chamada `await runtimeValue(...)` com `Promise` executada no contexto da pagina (`setInterval` de 60ms com teto de 1500ms).
2. **Beneficio tecnico:** Elimina o achado SonarLint `javascript:S9382` ("Unexpected `await` inside a loop") e reduz roundtrips CDP durante a coleta de Event Timing.
