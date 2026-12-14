---
id: registro-2026-12-14-reconciliacao-ancoras-autonomy-posix
tipo: registro
escopo:
  "Site -- resolucao cross-platform do token python no executor Windows
  (basename por separador duplo) e reconciliacao das ancoras"
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-14T18:05:00-03:00"
commit: HEAD
classes:
  - interno
caminhos: []
verificado:
  - "CI run 49390381813 falhou nas 3 matrizes Python apenas no caso de caminho
    completo entre aspas do teste de regressao Monitor Luna: Path.posix nao
    separa barras invertidas, logo o stem nao casava o alias."
  - "Correcao usa basename por re.split de separadores duplos antes do match de
    alias; arquivo de regressao verde local (18 passed) e ruff limpo."
nao_verificado:
  - "Merito historico dos registros ancorados; revisao de ancora, nao de
    conteudo."
revisoes_de_ancora:
  - registro: "auditoria-2026-09-29-elo-de-autonomia-entre-politica-e-runtime"
    caminhos: ["agents/autonomy.py"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca agents/autonomy.py. Natureza da mudanca: correcao pos-CI da resolucao de python por caminho completo no executor Windows - o match de alias passa a usar o basename separado por barras duplas ou simples, independente da plataforma, preservando o comportamento nos demais casos cobertos pela regressao. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-09-19-refatoracao-sonar-python-e-icm"
    caminhos: ["agents/autonomy.py"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca agents/autonomy.py. Natureza da mudanca: correcao pos-CI da resolucao de python por caminho completo no executor Windows - o match de alias passa a usar o basename separado por barras duplas ou simples, independente da plataforma, preservando o comportamento nos demais casos cobertos pela regressao. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
  - registro: "registro-2026-12-06-nexus-orquestrador-routing-e-autonomia"
    caminhos: ["agents/autonomy.py"]
    parecer: "Ancora reconferida em 2026-12-14. Este commit toca agents/autonomy.py. Natureza da mudanca: correcao pos-CI da resolucao de python por caminho completo no executor Windows - o match de alias passa a usar o basename separado por barras duplas ou simples, independente da plataforma, preservando o comportamento nos demais casos cobertos pela regressao. Revisao de ancora, nao de merito; o registro historico nao foi reescrito."
---
