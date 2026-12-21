---
id: registro-2026-12-15-dockerignore-reconciliacao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-15T17:19:12-03:00"
atualizado_em: "2026-12-15T17:19:12-03:00"
classes:
  - interno
  - medido
verificado:
  - "simulacao do stage deps (manifests-only + npm ci --ignore-scripts --offline) exit 0 com 1340 pacotes; probe vivo 401 no-store em /api/sota/s1/probe"
nao_verificado:
  - "docker build integral e aceite 403 operador-only: pendentes de ambiente com docker/auth"
caminhos:
  - docs/research/pmev/SINTESE_CONVERGENTE_REVISAO_2026-12-15.md
  - frontend/Dockerfile
---

# Registro 2026-12-15 — fix Dockerfile deps: reconciliacao de ancoras

Correcao detectada por simulacao do stage de deps: o postinstall da raiz
(prisma generate) quebrava o build monorepo com manifests-only; deps
ganham --ignore-scripts e o builder gera o client Prisma apos copiar a fonte.
