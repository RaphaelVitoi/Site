---
id: registro-2026-12-15-formato2-reconciliacao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-15T16:22:54-03:00"
atualizado_em: "2026-12-15T16:22:54-03:00"
classes:
  - interno
  - medido
verificado:
  - "diff vs origin colapsado ao conteudo real apos restauracao (TS 4 linhas, corpus 1 valor, teste +bloco de paridade), testes alvo verdes"
nao_verificado:
  - "ferramenta que converteu tabs/JSON na sessao: nao isolada; restauracao por blob original + reaplicaçao cirurgica das edicoes"
caminhos:
  - data/engine_parity_scenarios.json
  - frontend/src/lib/canonicalTheoryEngine.ts
  - frontend/src/tests/simulator/canonicalTheoryEngine.test.ts
revisoes_de_ancora:
  - registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
    caminhos:
      - data/engine_parity_scenarios.json
    parecer:
      "Restauracao de formatacao original (tabs nos TS, JSON compacto manual no corpus) sem mudanca semantica, verificada por diff minimo vs origin e testes verdes (py parity + jest canonical), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
    caminhos:
      - frontend/src/lib/canonicalTheoryEngine.ts
      - frontend/src/tests/simulator/canonicalTheoryEngine.test.ts
    parecer:
      "Restauracao de formatacao original (tabs nos TS, JSON compacto manual no corpus) sem mudanca semantica, verificada por diff minimo vs origin e testes verdes (py parity + jest canonical), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
    caminhos:
      - data/engine_parity_scenarios.json
      - frontend/src/lib/canonicalTheoryEngine.ts
      - frontend/src/tests/simulator/canonicalTheoryEngine.test.ts
    parecer:
      "Restauracao de formatacao original (tabs nos TS, JSON compacto manual no corpus) sem mudanca semantica, verificada por diff minimo vs origin e testes verdes (py parity + jest canonical), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-13-pmev-contratos-baselines-composicao-e-skill
    caminhos:
      - data/engine_parity_scenarios.json
    parecer:
      "Restauracao de formatacao original (tabs nos TS, JSON compacto manual no corpus) sem mudanca semantica, verificada por diff minimo vs origin e testes verdes (py parity + jest canonical), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-12-15-sintese-reconciliacao
    caminhos:
      - frontend/src/lib/canonicalTheoryEngine.ts
      - frontend/src/tests/simulator/canonicalTheoryEngine.test.ts
      - data/engine_parity_scenarios.json
    parecer:
      "Restauracao de formatacao original (tabs nos TS, JSON compacto manual no corpus) sem mudanca semantica, verificada por diff minimo vs origin e testes verdes (py parity + jest canonical), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
---

# Registro 2026-12-15 — restauracao de formatacao: reconciliacao

Fixup de formatacao pre-push: devolve tabs originais aos dois arquivos TS
do motor canonico e o JSON compacto manual do corpus de paridade,
mantendo apenas as correcoes semanticas ja lavradas.
