---
id: registro-2026-11-19-bump-gitlink-exa-mcp-server
tipo: registro
escopo:
  Site -- avanca gitlink do submodulo skills/exa-mcp-server para 352eab4 na
  branch chore/sonarlint-campaign-20260911, publicada no fork
  RaphaelVitoi/exa-mcp-server
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-11-19T11:05:00-03:00"
atualizado_em: "2026-11-19T11:05:00-03:00"
verificado: tsc --noEmit -p tsconfig.test.json limpo e vitest 158/158 verdes no submodulo skills/exa-mcp-server (medido pelo autor em 2026-11-19); gitlink 1a4349d para 352eab4 conferido por git diff --cached --submodule.
nao_verificado: integracao do submodulo com o runtime do Site em producao (nenhum consumidor exercitado apos o bump); push do fork privado RaphaelVitoi/exa-mcp-server nao reconferido neste commit.
classes:
  - interno
  - medido
  - governanca
  - resiliencia
config_medida:
  congelada_em: "2026-11-19"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: "2026-11-19"
caminhos:
  - reports/REGISTRO-2026-11-19-bump-gitlink-exa-mcp-server.md
  - skills/exa-mcp-server
---

# Registro -- Bump do gitlink skills/exa-mcp-server (2026-11-19)

## O que mudou

O submodulo `skills/exa-mcp-server` avancou de `1a4349d` para `352eab4` na
branch `chore/sonarlint-campaign-20260911`. Dois commits locais que estavam fora
do gitlink foram publicados no fork `RaphaelVitoi/exa-mcp-server`:

- `59495ce` -- `rateLimitersInitialization` checado com `!== undefined`
  (typescript:S6544);
- `352eab4` -- `formatUnknownError` serializa objetos nao-primitivos via
  `JSON.stringify` antes de cair em `String()`, eliminando o `[object Object]`
  (typescript:S6551, o achado reportado pelo SonarLint nesta sessao).

## Particularidade do remoto

O remote `fork` (`github.com/RaphaelVitoi/exa-mcp-server`) nao existia mais no
GitHub ("Repository not found"). O repositorio foi recriado como **privado**
nesta sessao e a branch publicada. O clone local do submodulo tambem era raso
(`--depth` implicito) e faltava o objeto `394f9210`;
`git fetch --unshallow origin` completou o historico antes do push.

## Validacao

- `tsc --noEmit -p tsconfig.test.json` no submodulo: limpo;
- `vitest run` no submodulo: 13 arquivos, 158/158 testes verdes;
- `errorHandler.ts:120` (`String(error)`) agora so e alcancado por primitivos
  (string/number/boolean/bigint/null/undefined) -- objetos passam por
  `JSON.stringify`, o que resolve o S6551 na fonte.
