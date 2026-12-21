---
id: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-10T19:05:00-03:00'
atualizado_em: '2026-11-10T19:05:00-03:00'
classes: [interno, medido, governanca, dependencias]
config_medida:
  congelada_em: '2026-11-10'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: 2026-11-10
caminhos:
- package.json
- package-lock.json
verificado:
  - 'npm view: ai 7.0.169 e @ai-sdk/google 4.0.117 sao as ultimas publicadas no npm'
  - 'npm install: lock sincronizado — ai 7.0.166->7.0.169, @ai-sdk/google 4.0.114->4.0.117, mais @ai-sdk/gateway 4.0.139->4.0.142 e @ai-sdk/provider-utils 5.0.76->5.0.79 (deps internas do mesmo bump)'
  - 'Unico consumidor: frontend/src/lib/ai/mesh-router.ts; bumps sao patch, sem mudanca de API esperada'
  - 'npm audit: 5 low severity pre-existentes, nenhum novo'
nao_verificado:
  - 'Suite jest/frontend nao executada neste commit (gates do hook sao CWV+pytest); risco residual baixo por ser patch em SDK de AI'
---

# Registro — ai 7.0.169 e @ai-sdk/google 4.0.117 (2026-11-10)

## Escopo

Harmonizacao pedida pelo Tier 0: pisos de `ai` e `@ai-sdk/google` no
`package.json` elevados para as ultimas versoes publicadas, com
`package-lock.json` regenerado via `npm install`.

## Reconciliacao de ancoras

31 registros vigentes ancorados em `package.json`/`package-lock.json`
receberam `revisoes_de_ancora` neste commit.
