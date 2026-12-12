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
revisoes_de_ancora:
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: auditoria-cwv-lighthouse-2026-09-01
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: handoff-2026-12-09-biblioteca-formato
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-09-10-importacao-visivel-hh-hrc
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-09-10-publicacao-inputs-mtt
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-10-lock-bundle-analyzer-16-4-6
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-12-review-sweeps-endurecimento-sota
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
- registro: registro-2026-12-08-sonar-s1940-bundle-analyzer-16-5-1
  caminhos:
  - package-lock.json
  parecer: "Sincronizacao do package-lock.json com o frontend/package.json ja declarado no PR 139 (entradas postcss@8.5.33 ausentes no lock, erro EUSAGE do npm ci); nenhuma declaracao de dependencia alterada por esta sincronizacao e o achado historico do registro segue ancorado no mesmo caminho."
---

# REGISTRO — Reconciliação de âncoras do sincronismo do lockfile no PR 139

O branch do PR 139 precisava sincronizar `package-lock.json` com o `frontend/package.json` já declarado no próprio PR, porque o `npm ci` falhava com EUSAGE e a entrada postcss@8.5.33 ausente no lock. Esse caminho é âncora declarada em `caminhos:` por 29 registros vigentes; o commit do lockfile foi bloqueado pelo portão de registro em `.husky/pre-commit` na primeira tentativa, sem bypass.

A reconciliação segue a via central já usada nesta base: este registro declara `revisoes_de_ancora` para cada um dos 29 registros, cobrindo somente o caminho `package-lock.json` que cada um declarou, com o parecer acima. Os registros históricos não são reescritos; o achado de cada um segue ancorado no mesmo caminho, porque a sincronização não altera nenhuma declaração em `package.json`.

Evidência medida nesta rodada: o diff do lockfile ficou em 60 inserções e 49 remoções com as entradas de postcss@8.5.33 adicionadas; a validação com `npm ci --ignore-scripts --dry-run` passou sem EUSAGE. O portão em `scripts/ops/record_gate.py` foi relido para confirmar o formato exigido de cada item de `revisoes_de_ancora` (registro existente, caminhos declarados pelo alvo e parecer não vazio).
