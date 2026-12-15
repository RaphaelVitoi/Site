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
revisoes_de_ancora:
  - registro: auditoria-2026-12-13-equipe-orca-e-evolucao-pmev
    caminhos:
      - data/pmev_evidence_bundle.v1.json
      - engine/pmev_hypothesis_solver_bridge.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (remediacao S2: z3 preguicoso
      no bridge com fix _arith_ref medido por probe, bundle regenerado com
      cvc5/highspy/clarabel=true e veredictos inalterados), revisada contra o
      diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-12-13-ondas-0-3-pmev-tier15-orca
    caminhos:
      - data/pmev_evidence_bundle.v1.json
      - engine/pmev_hypothesis_solver_bridge.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (remediacao S2: z3 preguicoso
      no bridge com fix _arith_ref medido por probe, bundle regenerado com
      cvc5/highspy/clarabel=true e veredictos inalterados), revisada contra o
      diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-12-15-dockerignore-reconciliacao
    caminhos:
      - docs/research/pmev/SINTESE_CONVERGENTE_REVISAO_2026-12-15.md
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (remediacao S2 §1.5: sintese
      alinhada a H10=falsificada sob Bonferroni p<0,005, ΔBIC −38,5671 e ledger
      Orca RL confirmado no Site), revisada contra o diff deste commit; o achado
      historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-12-15-feeder-reconciliacao
    caminhos:
      - data/pmev_evidence_bundle.v1.json
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (remediacao S2: bundle
      regenerado com cvc5/highspy/clarabel=true, veredictos e numeros
      deterministicos inalterados), revisada contra o diff deste commit; o
      achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-12-15-formato-reconciliacao
    caminhos:
      - docs/research/pmev/SINTESE_CONVERGENTE_REVISAO_2026-12-15.md
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (remediacao S2 §1.5: sintese
      alinhada a H10=falsificada sob Bonferroni p<0,005, ΔBIC −38,5671 e ledger
      Orca RL confirmado no Site), revisada contra o diff deste commit; o achado
      historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-12-15-s01-reconciliacao
    caminhos:
      - data/pmev_evidence_bundle.v1.json
      - docs/research/materials/prova_matematica_icm.md
      - docs/research/pmev/SINTESE_CONVERGENTE_REVISAO_2026-12-15.md
      - engine/pmev_hypothesis_solver_bridge.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (remediacao S2 §1.1 RP exata
      12,06%/11,66% e teto 63,93%; §1.5 sintese H10 falsificada; §1.6 z3
      preguicoso no bridge; bundle regenerado), revisada contra o diff deste
      commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-12-15-sintese-reconciliacao
    caminhos:
      - data/pmev_evidence_bundle.v1.json
      - docs/research/pmev/SINTESE_CONVERGENTE_REVISAO_2026-12-15.md
      - engine/pmev_hypothesis_solver_bridge.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (remediacao S2 §1.5 sintese
      H10 falsificada ΔBIC −38,5671 e ledger no Site; §1.6 z3 preguicoso no
      bridge; bundle regenerado), revisada contra o diff deste commit; o achado
      historico segue ancorado nos mesmos caminhos."
---

# Registro 2026-12-15 — remediacao S2: reconciliacao de ancoras

Commit da remediacao S2 (patch cirurgico sobre o Site, com fix `_arith_ref`
medido por probe no §1.6), com reconciliacao append-only dos registros ancora
vigentes tocados pelo diff.
