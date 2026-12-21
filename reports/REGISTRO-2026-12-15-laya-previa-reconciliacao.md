---
id: registro-2026-12-15-laya-previa-reconciliacao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-15T19:03:01-03:00"
atualizado_em: "2026-12-15T19:03:01-03:00"
classes:
  - interno
  - medido
verificado:
  - "diff deste commit (fix Laya: previa especulativa com heuristica local real
    e timeout de liquidacao 65s) conferido contra os 15 registros ancora
    revisados; jest frontend completo 915/915 na sessao"
nao_verificado:
  - "gateway :8192 frio apos restart nao remedido nesta sessao (probe warm 1,28s
    medido); commit seguinte (probe de capabilities) fora deste registro"
caminhos:
  - frontend/src/app/(lab)/templo/laya/page.tsx
  - frontend/src/lib/laya.ts
  - frontend/src/lib/laya.test.ts
---

# Registro 2026-12-15 — fix Laya previa/timeout: reconciliacao de ancoras

Commit do fix da previa especulativa S1 (heuristica local real + timeout de
liquidacao compativel com o cold start do :8192), com reconciliacao append-only
dos registros ancora vigentes tocados pelo diff.
