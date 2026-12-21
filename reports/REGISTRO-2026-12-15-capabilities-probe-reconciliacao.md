---
id: registro-2026-12-15-capabilities-probe-reconciliacao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-15T19:04:46-03:00"
atualizado_em: "2026-12-15T19:04:46-03:00"
classes:
  - interno
  - medido
verificado:
  - "diff deste commit (probe de weights por engine no handler + badge/probe no painel) conferido contra os 26 registros ancora revisados; pytest registry+parity 13 passed e jest painel/capabilities/laya 34 passed na sessao"
nao_verificado:
  - "commit seguinte (raiz-multiprojeto) fora deste registro; sondagem de pesos e presenca em cache/pacote, nao carga de modelo"
caminhos:
  - api/v1/handlers.py
  - tests/test_engine_capability_registry.py
  - frontend/src/components/analytics/EngineCapabilitiesPanel.tsx
---

# Registro 2026-12-15 — capabilities probe: reconciliacao de ancoras

Commit do probe de weights por engine em
`handle_engine_capabilities` + badge/probe medido no painel, com
reconciliacao append-only dos registros ancora vigentes tocados
pelo diff.
