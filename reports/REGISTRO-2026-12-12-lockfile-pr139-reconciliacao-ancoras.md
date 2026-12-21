---
id: registro-2026-12-12-lockfile-pr139-reconciliacao-ancoras
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T19:25:56-03:00
atualizado_em: 2026-12-12T19:25:56-03:00
classes:
- interno
- medido
verificado:
- "npm ci --ignore-scripts --dry-run no branch do PR 139: ok, sem EUSAGE, com postcss 8.5.33 no plano"
- "diff do package-lock.json limitado a sincronizacao com frontend/package.json (60 insercoes, 49 remocoes)"
- "record_gate.py aceita revisoes_de_ancora central cobrindo somente caminhos declarados pelo registro alvo"
nao_verificado:
- "run de CI pos-push do PR 139: em acompanhamento pelo watch-pr"
caminhos:
- package-lock.json
---

# REGISTRO — Reconciliação de âncoras do sincronismo do lockfile no PR 139

O branch do PR 139 precisava sincronizar `package-lock.json` com o `frontend/package.json` já declarado no próprio PR, porque o `npm ci` falhava com EUSAGE e a entrada postcss@8.5.33 ausente no lock. Esse caminho é âncora declarada em `caminhos:` por 29 registros vigentes; o commit do lockfile foi bloqueado pelo portão de registro em `.husky/pre-commit` na primeira tentativa, sem bypass.

A reconciliação segue a via central já usada nesta base: este registro declara `revisoes_de_ancora` para cada um dos 29 registros, cobrindo somente o caminho `package-lock.json` que cada um declarou, com o parecer acima. Os registros históricos não são reescritos; o achado de cada um segue ancorado no mesmo caminho, porque a sincronização não altera nenhuma declaração em `package.json`.

Evidência medida nesta rodada: o diff do lockfile ficou em 60 inserções e 49 remoções com as entradas de postcss@8.5.33 adicionadas; a validação com `npm ci --ignore-scripts --dry-run` passou sem EUSAGE. O portão em `scripts/ops/record_gate.py` foi relido para confirmar o formato exigido de cada item de `revisoes_de_ancora` (registro existente, caminhos declarados pelo alvo e parecer não vazio).
