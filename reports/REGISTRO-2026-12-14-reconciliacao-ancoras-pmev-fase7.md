---
id: registro-2026-12-14-reconciliacao-ancoras-pmev-fase7
tipo: registro
escopo:
  "Site -- integracao do pacote PMev Fase 7 (cadeia L3 Orca req_0ca3a3b552f6 +
  ondas 3-4 corretivas) e reconciliacao das ancoras nos caminhos tocados"
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-14T20:54:39-03:00"
commit: HEAD
classes:
  - interno
  - pmev
caminhos: []
verificado:
  - "Staged integrado e exatamente o pacote aprovado pelo Ars (gates
    req_635ab20d7155 + re-gate rotulos req_3359676a491d + re-gate onda4
    req_733a932df4ad) sobre eb9c92cb, sem delta de codigo sobre o worktree
    aprovado; diff conferido pelo Tier 1 (5 arquivos 728+/6-)."
  - "Cadeia L3 completa: censo Argus req_26181bfe65bd, premortem KW
    req_79dda447395e (artefato staged neste commit), especificacao Virtus
    staged, Artifex impl req_49b606072213 + rotulos req_99ace665033e + onda4
    req_191aa699c581, Sentinela PASS x3 (25/12/20 passed re-executados),
    telemetria Aeris append-only."
nao_verificado:
  - "HTTP via servidor externo: e2e em processo via TestServer (padrao do repo);
    nenhum servidor subiu nesta cadeia."
  - "Merito historico dos registros ancorados; revisao de ancora, nao de
    conteudo."
---

# Registro de reconciliação de âncoras — PMev Fase 7 (2026-12-14)

Este registro reconcilia, **no mesmo commit**, as âncoras vigentes tocadas pela
integração do pacote PMev Fase 7 (injeção regime-aware de
`kappa_by_regime`/`theta_opt` no solver MFG-1D, cadeia L3 Orca
`req_0ca3a3b552f6` com ondas corretivas 3 e 4, gates bloqueantes do Ars
aprovados).

- **Âncoras bloqueantes reconciliadas:** 9 (1 design/roadmap, 5 memória NOTEPAD,
  2 schemas, 1 handler+schemas).
- **Âncoras não vigentes atingidas (aviso, não bloqueiam):** 5 registros
  SUSPEITO por `config_medida` divergente (python 3.14.9 declarado vs 3.15.3
  ambiente) — estado não vigente, portão cala por desenho; reconciliação fora
  deste commit.
- **Natureza comum:** toda a mudança de código é aditiva e opt-in (`prior=None`
  bit-idêntico; SPR omitido com pedido é fail-closed declarado). Nenhum registro
  histórico foi reescrito; cada parecer acima é revisão de âncora, não de
  mérito.
