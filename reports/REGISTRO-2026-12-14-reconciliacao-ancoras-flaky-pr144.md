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
---
