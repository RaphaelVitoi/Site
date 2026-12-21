---
id: registro-2026-12-14-reconciliacao-ancoras-prettier
tipo: registro
escopo: "Site -- bump do prettier para 3.10.3 (package.json e lock da raiz) e reconciliacao das ancoras"
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-14T09:36:51-03:00"
commit: HEAD
classes:
  - interno
  - dependencias
caminhos: []
verificado:
  - "Spec ^3.10.3 no package.json da raiz e entrada node_modules/prettier 3.10.3 no package-lock.json (npm view latest=3.10.3 conferido)."
  - "Binario local substituido pelo 3.10.3 (node_modules/prettier) e prettier --check verde nos arquivos TS tocados na tarefa sonar anterior."
  - "record_gate.py contra o diff staged reconciliado neste registro central."
nao_verificado:
  - "Manifestos aninhados de skills harmonizados localmente fora deste repo (untracked) nao entram no commit."
  - "Merito historico dos registros ancorados; revisao de ancora, nao de conteudo."
---

# Reconciliação de âncoras do bump do prettier
