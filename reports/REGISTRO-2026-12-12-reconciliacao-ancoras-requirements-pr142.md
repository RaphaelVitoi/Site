---
id: registro-2026-12-12-reconciliacao-ancoras-requirements-pr142
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T21:32:39-03:00
atualizado_em: 2026-12-12T21:32:39-03:00
classes:
- interno
- medido
verificado:
- "merge de origin/master no branch do PR 142 com conflito restrito a tools/hybrid_router/requirements.txt"
- "resolucao mantendo httpx da branch e uvicorn e pandas da master, sem reverter nenhum bump"
- "record_gate.py aceita revisoes_de_ancora central cobrindo somente caminhos declarados pelo registro alvo"
nao_verificado:
- "run de CI pos-push do PR 142: em acompanhamento pelo watch-pr"
caminhos:
- tools/hybrid_router/requirements.txt
revisoes_de_ancora:
- registro: handoff-2026-11-08-otimizacao-backend-e-integridade-sota
  caminhos:
  - tools/hybrid_router/requirements.txt
  parecer: "Merge da master no PR 142 mantendo todos os bumps em tools/hybrid_router/requirements.txt (httpx>=0.29.0 da branch, uvicorn>=0.55.0 e pandas>=3.1.2 da master); nenhuma outra declaracao do registro alterada e o achado segue ancorado no mesmo caminho."
- registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  caminhos:
  - tools/hybrid_router/requirements.txt
  parecer: "Merge da master no PR 142 mantendo todos os bumps em tools/hybrid_router/requirements.txt (httpx>=0.29.0 da branch, uvicorn>=0.55.0 e pandas>=3.1.2 da master); nenhuma outra declaracao do registro alterada e o achado segue ancorado no mesmo caminho."
- registro: registro-2026-11-08-otimizacao-backend-sonarlint-pyright-e-headings
  caminhos:
  - tools/hybrid_router/requirements.txt
  parecer: "Merge da master no PR 142 mantendo todos os bumps em tools/hybrid_router/requirements.txt (httpx>=0.29.0 da branch, uvicorn>=0.55.0 e pandas>=3.1.2 da master); nenhuma outra declaracao do registro alterada e o achado segue ancorado no mesmo caminho."
- registro: registro-2026-11-11-hybrid-router-genai-jules-zod4
  caminhos:
  - tools/hybrid_router/requirements.txt
  parecer: "Merge da master no PR 142 mantendo todos os bumps em tools/hybrid_router/requirements.txt (httpx>=0.29.0 da branch, uvicorn>=0.55.0 e pandas>=3.1.2 da master); nenhuma outra declaracao do registro alterada e o achado segue ancorado no mesmo caminho."
---

# REGISTRO — Reconciliação de âncoras do merge no PR 142

O merge de origin/master no branch do PR 142 tocou `tools/hybrid_router/requirements.txt`, caminho ancorado em `caminhos:` por registros vigentes; o portão de registro em `.husky/pre-commit` bloqueou o primeiro commit exatamente por esses quatro registros.

A reconciliação segue a via central já usada nesta base: este registro declara `revisoes_de_ancora` para cada um dos quatro, cobrindo somente o caminho que cada um declarou, com o parecer acima. Os registros históricos não são reescritos; a resolução do conflito manteve os três bumps (httpx da branch e uvicorn e pandas da master) sem reverter nenhum, e não existe pyproject ou uv.lock próprio em tools/hybrid_router para regenerar.

Evidência medida nesta rodada: o único conflito do merge foi tools/hybrid_router/requirements.txt; o portão em `scripts/ops/record_gate.py` foi relido para confirmar o formato exigido de cada item de `revisoes_de_ancora` (registro existente, caminhos declarados pelo alvo e parecer não vazio).
