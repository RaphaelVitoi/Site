---
id: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
tipo: registro
escopo: Site -- elevacao de pisos fastapi/playwright no pyproject.toml + gitlink skills/gemini-deep-research (@google/genai ^3.2.0, prettier ^3.10.0)
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-11T21:55:00-03:00'
atualizado_em: '2026-11-11T21:55:00-03:00'
classes:
  - interno
  - medido
  - governanca
  - dependencias
config_medida:
  congelada_em: '2026-11-11'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-11'
caminhos:
  - pyproject.toml
  - uv.lock
  - skills/gemini-deep-research
  - reports/REGISTRO-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research.md
pendencias_resolvidas: []
verificado:
  - 'uv lock --upgrade-package fastapi --upgrade-package playwright: fastapi 0.162.4->0.162.5, playwright 1.65.0->1.65.1'
  - 'uv sync --all-groups executado pelo operador: .venv com fastapi==0.162.5 e playwright==1.65.1'
  - 'skills/gemini-deep-research: npm install limpo sem --legacy-peer-deps; npm ls confirma @google/genai@3.2.0, prettier@3.10.0, typescript@6.0.3'
  - npm run typecheck (tsc --noEmit), npm run lint (eslint src/) e npm test (jest 47/47) verdes no submodulo
  - 'git push fork fix/workflow-inline-release: 8a81c88..ada5c2c publicado em RaphaelVitoi/gemini-cli-deep-research'
  - ts-jest@29.4.15 e typescript-eslint@8.72.2 sao latest e declaram peer typescript <7/<6.1.0; nenhuma release compativel com TS7 existe (canary 8.72.3-alpha.8 idem)
nao_verificado:
  - 'npm audit do submodulo: 29 advisories moderados/baixos pre-existentes em dependencias dev transitivas (jest/glob/minimatch, typescript-eslint) sem correcao nao-breaking; inalterado por este bump'
  - TypeScript 7.0.2 existe como latest no npm, mas fica restrito a frontend/ e skills que nao usam ts-jest/typescript-eslint; este submodulo permanece em ^6.0.3 ate os peers upstream suportarem TS7
---

# Elevacao fastapi/playwright + bump do submodulo gemini-deep-research

Dois diagnósticos `uv-pypi` do IDE e um ajuste de manifesto npm, num unico commit:

  - `pyproject.toml`: `fastapi>=0.162.4` -> `>=0.162.5` e
  `playwright>=1.65.0` -> `>=1.65.1` (latest PyPI em 2026-11-11).
  `uv.lock` regenerado; `.venv` sincronizado via `npm run deps:sync`.
  - `skills/gemini-deep-research` (submodulo, fork RaphaelVitoi): gitlink
  `8a81c88` -> `ada5c2c` com `@google/genai ^3.1.0` -> `^3.2.0` e
  `prettier ^3.9.10` -> `^3.10.0`. `typescript` permanece `^6.0.3`:
  `ts-jest@29.4.15` declara peer `<7` e `typescript-eslint@8.72.2` declara
  `<6.1.0`, e nao existe release compativel com TS 7 (nem o canary
  `8.72.3-alpha.8`). Uma tentativa de `^7.0.2` foi revertida apos medicao
  dos peers; `npm install` voltou a resolver limpo, sem `--legacy-peer-deps`.

## Reconciliacao de ancoras

54 registros vigentes e historicos ancorados em `pyproject.toml`,
`uv.lock` ou `skills/gemini-deep-research` receberam `revisoes_de_ancora`
neste commit. Em todos os casos a mudanca e de piso de versao: nenhum contrato,
workflow, API ou topologia declarada foi alterada.
