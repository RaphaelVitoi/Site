---
id: registro-2026-12-15-remediacao-s2-reconciliacao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-15T18:55:54-03:00"
atualizado_em: "2026-12-15T18:55:54-03:00"
classes:
  - interno
  - medido
verificado:
  - "diff deste commit (remediacao S2 §1.1/§1.5/§1.6 + bundle regenerado)
    conferido contra os 7 registros ancora revisados; suite S2 do patch 37
    passed na venv do Site"
nao_verificado:
  - "commits seguintes da mesma sessao (fix Laya e probe de capabilities) fora
    deste registro; roadmap FGS/MFG da sintese segue nao implementado"
caminhos:
  - docs/research/materials/prova_matematica_icm.md
  - docs/research/pmev/SINTESE_CONVERGENTE_REVISAO_2026-12-15.md
  - engine/pmev_hypothesis_solver_bridge.py
  - data/pmev_evidence_bundle.v1.json
---

# Registro 2026-12-15 — remediacao S2: reconciliacao de ancoras

Commit da remediacao S2 (patch cirurgico sobre o Site, com fix `_arith_ref`
medido por probe no §1.6), com reconciliacao append-only dos registros ancora
vigentes tocados pelo diff.
