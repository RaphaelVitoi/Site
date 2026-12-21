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
---

# Registro 2026-12-15 — restauracao de formatacao: reconciliacao

Fixup de formatacao pre-push: devolve tabs originais aos dois arquivos TS
do motor canonico e o JSON compacto manual do corpus de paridade,
mantendo apenas as correcoes semanticas ja lavradas.
