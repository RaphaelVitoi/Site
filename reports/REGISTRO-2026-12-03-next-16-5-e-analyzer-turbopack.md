---
id: registro-2026-12-03-next-16-5-e-analyzer-turbopack
tipo: registro
escopo: Site -- elevacao do framework Next.js 16.4.6 para 16.5.0 (Turbopack ~4.2x cold compile, bundle report no build, analyzer
  de rota, GC de disco default), com dev server reiniciado
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-12-03T13:30:00-03:00'
atualizado_em: '2026-12-03T13:30:00-03:00'
commit: HEAD
classes:
- interno
- registro
- dependencias
- frontend
caminhos:
- frontend/AGENTS.md
- frontend/package.json
- package-lock.json
- reports/REGISTRO-2026-12-03-next-16-5-e-analyzer-turbopack.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-03'
verificado:
- 'npm install: next/@next/eslint-plugin-next/eslint-config-next/swc-win32-x64-msvc resolvidos em 16.5.0; npm audit 0 vulnerabilidades.'
- 'npm --workspace frontend run typecheck (tsc -p tsconfig.audit.json): saida 0.'
- 'npm --workspace frontend run lint (eslint .): saida 0.'
- 'npm --workspace frontend run build: Next.js 16.5.0 Turbopack, compilado em 14.5s, 70/70 paginas geradas.'
- 'Dev server reiniciado na 16.5.0 (processo 16.4.6 encerrado): /api/auth/session 200; warmup das 7 rotas canonicas todas
  200.'
nao_verificado:
- Bateria playwright.quality e test:visual -- fora do escopo do bump de framework.
- sota:audit e suite_verde integral -- executados pelos portoes do pre-commit/pre-push.
revisoes_de_ancora:
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: auditoria-cwv-lighthouse-2026-09-01
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: handoff-2026-08-29-governanca-8tiers-vulnerabilidades-subagents
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-10-importacao-visivel-hh-hrc
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-10-publicacao-inputs-mtt
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: 2026-09-22-auditoria-frontend-4-itens
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-08-refinamento-sonarlint-e-code-review-triage
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-08-saneamento-code-review-triage
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-10-lock-bundle-analyzer-16-4-6
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-12-review-sweeps-endurecimento-sota
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-24-seguranca-github-codeql-dependabot-knip
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
  caminhos:
  - frontend/package.json
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
  caminhos:
  - package-lock.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: relatorio-2026-08-29-analise-integral-ecossistema-sota-v8-gold
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
- registro: relatorio-2026-08-29-impacto-quantitativo-qualitativo-sota-v8-gold
  caminhos:
  - frontend/package.json
  parecer: 'Revisado em 2026-12-03 (Devin SWE-2 Flash): Next.js 16.4.6->16.5.0 em frontend/package.json e package-lock.json
    (@next/eslint-plugin-next e eslint-config-next alinhados, swc binaries pinados). Build de producao verde (70/70 rotas),
    typecheck e lint limpos, dev server reiniciado e warmup das 7 rotas canonicas OK. Ancora e invariantes preservados.'
---

# Registro 2026-12-03 -- Next.js 16.4.6 -> 16.5.0

## O que mudou

- `frontend/package.json`: `next`, `@next/eslint-plugin-next`, `eslint-config-next`
  de `^16.4.6` para `^16.5.0`; `@next/swc-linux-x64-gnu` e
  `@next/swc-win32-x64-msvc` pinados em `16.5.0`.
- `package-lock.json`: resolvido pelo npm workspaces; `next` 16.5.0.
- `frontend/AGENTS.md`: arquivo gerado pelo Next 16.5 (`agentUpgrade`),
  marcador de lembretes de upgrade.

## Por que

O `@next/bundle-analyzer` ja estava em 16.5.0 enquanto o core seguia em
16.4.6 -- dessintonia de minor version. O 16.5 entrega o analyzer do
Turbopack completo: bundle report durante `next build --analyze`, route
summaries como indice do analyzer, cold compile ~4.2x mais rapido com 38%
menos memoria e GC de disco ligado por padrao.

## Verificacao

- typecheck, lint e build de producao verdes (70/70 rotas, invariante da
  skill de lifecycle mantido).
- Incidente resolvido no caminho: o dev server na :3000 seguia em 16.4.6 em
  memoria apos o npm install, e o Auth.js passou a receber HTML no lugar de
  JSON (`ClientFetchError`). Processo encerrado e `next dev` reiniciado na
  16.5.0; `/api/auth/session` 200 e as 7 rotas canonicas de warmup todas 200.

## Ancoras

Registros historicos com ancora nos caminhos tocados receberam
`revisoes_de_ancora` neste documento (M.O. 13.F).
