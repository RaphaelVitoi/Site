FROM node:22-alpine3.20 AS base

# SOTA: Expurgo de vulnerabilidades residuais no Alpine (Zero-Day Patching)
RUN apk update && apk upgrade --no-cache

# Stage 1: Resolucao de Dependencias O(1) (Monorepo Root Context)
FROM base AS deps
WORKDIR /app
COPY package.json package-lock.json ./
COPY frontend/package.json ./frontend/package.json
RUN npm ci --workspace=frontend --include-workspace-root --ignore-scripts

# Stage 2: Compilacao (Build) e Purificacao Standalone
FROM base AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY package.json package-lock.json ./
COPY data ./data
COPY frontend ./frontend
ENV NEXT_TELEMETRY_DISABLED=1
RUN npm --workspace=frontend exec prisma generate
RUN npm --workspace=frontend run build

# Stage 3: Runtime SOTA (Friccao Zero)
FROM base AS runner
WORKDIR /app
ENV NODE_ENV=production
ENV NEXT_TELEMETRY_DISABLED=1

COPY --from=builder --chown=node:node /app/frontend/public ./frontend/public
COPY --from=builder --chown=node:node /app/frontend/.next/standalone ./
COPY --from=builder --chown=node:node /app/frontend/.next/static ./frontend/.next/static

# O standalone do Next herda os .env do diretorio do app (medido em
# 2026-12-07: frontend/.env de 1893 B dentro de .next/standalone/frontend/).
# Segredo nao pertence a imagem: o runtime recebe AUTH_SECRET/API_SECRET_TOKEN
# pelo ambiente do deploy.
RUN rm -f frontend/.env frontend/.env.local frontend/.env.production frontend/.env.development

USER node

EXPOSE 3000
ENV PORT=3000
ENV HOSTNAME="0.0.0.0"

# Autenticacao: o .dockerignore exclui .env, entao o ambiente de deploy precisa fornecer
# AUTH_SECRET e AUTH_URL (origem publica do site). Sem AUTH_URL, toda rota /api/auth responde
# 500 UntrustedHost. Nao usar AUTH_TRUST_HOST aqui: confiaria em qualquer cabecalho Host.

# Healthcheck SOTA
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 CMD wget --no-verbose --tries=1 --spider http://localhost:3000/ || exit 1

CMD ["node", "frontend/server.js"]
