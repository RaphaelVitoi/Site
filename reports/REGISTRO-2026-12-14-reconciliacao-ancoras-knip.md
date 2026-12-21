---
id: registro-2026-12-14-reconciliacao-ancoras-knip
tipo: registro
escopo: "Site -- bump do knip para 6.56, ajuste da sua configuracao e reconciliacao das ancoras nos caminhos tocados"
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-14T06:40:26-03:00"
commit: HEAD
classes:
  - interno
  - dependencias
caminhos: []
verificado:
  - "Diff staged medido: package.json (knip ^6.55.0 -> ^6.56.0), package-lock.json (cadeia oxc-parser 0.161.0 -> 0.162.0) e frontend/knip.json (entry/project com prisma e css; ignores de tailwind removidos)."
  - "record_gate.py listou 47 registros declarantes de ancora nos caminhos tocados; identidade e caminhos extraidos da saida literal do portao."
nao_verificado:
  - "Execucao integral do knip neste commit; a prova e o job de frontend no CI pos-push."
  - "Merito historico dos registros ancorados; revisao de ancora, nao de conteudo."
---

# Reconciliação de âncoras do bump do knip

Registro central das âncoras que o portão de registro apontou contra o bump do knip (package.json, package-lock.json, frontend/knip.json). Nenhum registro histórico foi reescrito.

