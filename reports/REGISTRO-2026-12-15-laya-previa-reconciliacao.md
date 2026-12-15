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
revisoes_de_ancora:
  - registro: auditoria-2026-09-24-laya-multilingual-s1
    caminhos:
      - frontend/src/lib/laya.ts
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: previa
      especulativa usa simularPredicaoHeuristica real do texto em vez de
      constantes cravadas noul/score 0,95; timeout padrao de liquidacao 65s),
      revisada contra o diff deste commit; o achado historico segue ancorado nos
      mesmos caminhos."
  - registro: auditoria-2026-10-08-integralidade-frontend
    caminhos:
      - frontend/src/app/(lab)/templo/laya/page.tsx
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: timeout da pagina
      templo/laya 20s para 65s, superando o cold start do gateway :8192 (~30s; a
      rota usa ate 60s de upstream) para a previa ser substituida pela
      liquidacao), revisada contra o diff deste commit; o achado historico segue
      ancorado nos mesmos caminhos."
  - registro: handoff-2026-09-24-laya-gpu-homologacao-e-solver-bridge
    caminhos:
      - frontend/src/lib/laya.test.ts
      - frontend/src/lib/laya.ts
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: previa
      especulativa usa simularPredicaoHeuristica real do texto em vez de
      constantes cravadas noul/score 0,95; timeout padrao de liquidacao 65s; 2
      testes RED→GREEN), revisada contra o diff deste commit; o achado historico
      segue ancorado nos mesmos caminhos."
  - registro: handoff-2026-09-24-laya-multilingual-s1-integracao
    caminhos:
      - frontend/src/lib/laya.test.ts
      - frontend/src/lib/laya.ts
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: previa
      especulativa usa simularPredicaoHeuristica real do texto em vez de
      constantes cravadas noul/score 0,95; timeout padrao de liquidacao 65s; 2
      testes RED→GREEN), revisada contra o diff deste commit; o achado historico
      segue ancorado nos mesmos caminhos."
  - registro: handoff-2026-09-24-laya-pesos-carregados-e-microservico
    caminhos:
      - frontend/src/app/(lab)/templo/laya/page.tsx
      - frontend/src/lib/laya.test.ts
      - frontend/src/lib/laya.ts
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: previa
      especulativa usa simularPredicaoHeuristica real do texto em vez de
      constantes cravadas; timeout de liquidacao 65s na lib e na pagina,
      superando o cold start do :8192), revisada contra o diff deste commit; o
      achado historico segue ancorado nos mesmos caminhos."
  - registro: handoff-2026-09-24-laya-visual-workbench-e-rotas-admin
    caminhos:
      - frontend/src/app/(lab)/templo/laya/page.tsx
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: timeout da pagina
      templo/laya 20s para 65s, superando o cold start do gateway :8192 (~30s; a
      rota usa ate 60s de upstream) para a previa ser substituida pela
      liquidacao), revisada contra o diff deste commit; o achado historico segue
      ancorado nos mesmos caminhos."
  - registro: handoff-2026-10-08-remediacao-e-evolucao-frontend
    caminhos:
      - frontend/src/app/(lab)/templo/laya/page.tsx
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: timeout da pagina
      templo/laya 20s para 65s, superando o cold start do gateway :8192 (~30s; a
      rota usa ate 60s de upstream) para a previa ser substituida pela
      liquidacao), revisada contra o diff deste commit; o achado historico segue
      ancorado nos mesmos caminhos."
  - registro: registro-2026-09-24-laya-gpu-homologacao-e-solver-bridge
    caminhos:
      - frontend/src/lib/laya.test.ts
      - frontend/src/lib/laya.ts
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: previa
      especulativa usa simularPredicaoHeuristica real do texto em vez de
      constantes cravadas noul/score 0,95; timeout padrao de liquidacao 65s; 2
      testes RED→GREEN), revisada contra o diff deste commit; o achado historico
      segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-24-laya-multilingual-s1-integracao
    caminhos:
      - frontend/src/lib/laya.test.ts
      - frontend/src/lib/laya.ts
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: previa
      especulativa usa simularPredicaoHeuristica real do texto em vez de
      constantes cravadas noul/score 0,95; timeout padrao de liquidacao 65s; 2
      testes RED→GREEN), revisada contra o diff deste commit; o achado historico
      segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-24-laya-pesos-carregados-e-microservico
    caminhos:
      - frontend/src/app/(lab)/templo/laya/page.tsx
      - frontend/src/lib/laya.test.ts
      - frontend/src/lib/laya.ts
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: previa
      especulativa usa simularPredicaoHeuristica real do texto em vez de
      constantes cravadas; timeout de liquidacao 65s na lib e na pagina,
      superando o cold start do :8192), revisada contra o diff deste commit; o
      achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-24-laya-ts-strict-conformance
    caminhos:
      - frontend/src/lib/laya.ts
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: previa
      especulativa usa simularPredicaoHeuristica real do texto em vez de
      constantes cravadas noul/score 0,95; timeout padrao de liquidacao 65s),
      revisada contra o diff deste commit; o achado historico segue ancorado nos
      mesmos caminhos."
  - registro: registro-2026-09-24-laya-visual-workbench-e-rotas-admin
    caminhos:
      - frontend/src/app/(lab)/templo/laya/page.tsx
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: timeout da pagina
      templo/laya 20s para 65s, superando o cold start do gateway :8192 (~30s; a
      rota usa ate 60s de upstream) para a previa ser substituida pela
      liquidacao), revisada contra o diff deste commit; o achado historico segue
      ancorado nos mesmos caminhos."
  - registro: registro-2026-09-25-malha-universal-s1s2-execucao-sota
    caminhos:
      - frontend/src/lib/laya.test.ts
      - frontend/src/lib/laya.ts
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: previa
      especulativa usa simularPredicaoHeuristica real do texto em vez de
      constantes cravadas noul/score 0,95; timeout padrao de liquidacao 65s; 2
      testes RED→GREEN), revisada contra o diff deste commit; o achado historico
      segue ancorado nos mesmos caminhos."
  - registro: registro-2026-10-01-laya-calibracao-timeout-resiliente-e-ui-proveniencia
    caminhos:
      - frontend/src/app/(lab)/templo/laya/page.tsx
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: timeout da pagina
      templo/laya 20s para 65s, superando o cold start do gateway :8192 (~30s; a
      rota usa ate 60s de upstream) para a previa ser substituida pela
      liquidacao), revisada contra o diff deste commit; o achado historico segue
      ancorado nos mesmos caminhos."
  - registro: registro-2026-10-08-auditoria-e-evolucao-frontend
    caminhos:
      - frontend/src/app/(lab)/templo/laya/page.tsx
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (fix Laya: timeout da pagina
      templo/laya 20s para 65s, superando o cold start do gateway :8192 (~30s; a
      rota usa ate 60s de upstream) para a previa ser substituida pela
      liquidacao), revisada contra o diff deste commit; o achado historico segue
      ancorado nos mesmos caminhos."
---

# Registro 2026-12-15 — fix Laya previa/timeout: reconciliacao de ancoras

Commit do fix da previa especulativa S1 (heuristica local real + timeout de
liquidacao compativel com o cold start do :8192), com reconciliacao append-only
dos registros ancora vigentes tocados pelo diff.
