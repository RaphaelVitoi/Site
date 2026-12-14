---
id: registro-2026-12-14-reconciliacao-ancoras-flaky-pr144
tipo: registro
escopo: "Site -- correcao do teste flaky de porta efemera (PR 144) e reconciliacao das ancoras no caminho tocado"
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-14T12:11:42-03:00"
commit: HEAD
classes:
  - interno
caminhos: []
verificado:
  - "Causa-raiz do CI run 49302579666 reproduzida por construcao (TEMP repro_port_reuse.py): porta efemera liberada pode ser reutilizada no bind seguinte; com o socket aberto durante bind e probe as portas sao garantidas distintas."
  - "Teste corrigido executado 200/200 em loop direto e o arquivo inteiro verde (11 passed)."
nao_verificado:
  - "Re-run do PR 144 (branch dependabot) nao executado: a correcao vai a master e o PR re-roda na propria atualizacao."
  - "Merito historico dos registros ancorados; revisao de ancora, nao de conteudo."
revisoes_de_ancora:
  - registro: "registro-2026-12-06-fase1-modularizacao-e-deps"
    caminhos: ["tests/test_onda1b_runtime_and_routines.py"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca tests/test_onda1b_runtime_and_routines.py. Natureza da mudanca: correcao do teste flaky de porta efemera do probe unified bus (CI run 49302579666 no Python 3.13, PR 144) - o socket da porta fechada permanece aberto durante o bind e o probe, com assert de portas distintas, eliminando a reutilizacao da porta efemera liberada como porta aberta. Nenhum codigo de producao alterado. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-12-06-lint-e-deps-2026-12-06"
    caminhos: ["tests/test_onda1b_runtime_and_routines.py"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca tests/test_onda1b_runtime_and_routines.py. Natureza da mudanca: correcao do teste flaky de porta efemera do probe unified bus (CI run 49302579666 no Python 3.13, PR 144) - o socket da porta fechada permanece aberto durante o bind e o probe, com assert de portas distintas, eliminando a reutilizacao da porta efemera liberada como porta aberta. Nenhum codigo de producao alterado. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
---
