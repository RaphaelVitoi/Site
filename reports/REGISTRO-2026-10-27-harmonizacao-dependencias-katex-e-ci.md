---
id: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
tipo: registro
escopo: Site -- Harmonizacao do katex no frontend e sincronizacao de package-lock para CI verde
ecossistema: nexus-sota
autor: Gemini 3.8 Flash <noreply@google.com>
criado_em: '2026-10-27T18:49:00-03:00'
atualizado_em: '2026-10-27T18:49:00-03:00'
commit: HEAD
classes: [interno, medido, governanca, registro, dependencias, sota]
caminhos:
  - frontend/package.json
  - package-lock.json
  - reports/REGISTRO-2026-10-27-harmonizacao-dependencias-katex-e-ci.md
config_medida:
  congelada_em: '2026-10-27'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: '3.14.7'
  so: Windows
  session_id: 9f97a4b6-b975-4de1-bda6-8efe243ea918
  session_started_at: '2026-10-27T14:10:00-03:00'
  condutor: Gemini 3.8 Flash <noreply@google.com>
  modelo: gemini-3.8-flash
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-10-27
verificado:
  - "Harmonizacao da declaracao de katex em frontend/package.json para ^0.18.2 eliminando disparidade com lockfile"
  - "Sincronizacao integral de dependencias de workspace em package-lock.json validada via npm ci --dry-run com codigo 0"
  - "Zero vulnerabilidades reportadas em npm audit"
nao_verificado:
  - "Execucao de suite e2e Playwright com navegadores headless completos"
---

# Registro: Harmonizacao do KaTeX no Frontend e Sincronizacao para CI Verde

## 1. Contexto e Diagnostico
No job de CI `🐍 Python Lint & Pytest Matrix`, o passo `npm ci` falhou com:
`npm error Missing: katex@0.18.7 from lock file`
O motivo medido: o `frontend/package.json` exigia exatamente `0.18.7`, enquanto a raiz definia `katex: ^0.18.2` em overrides e o `package-lock.json` havia resolvido para `0.18.10`.

## 2. Acoes Executadas
1. Atualizacao de `katex` em `frontend/package.json` para `"^0.18.2"`, harmonizando a declaracao com o override da raiz.
2. Atualizacao de `package-lock.json` via `npm install --package-lock-only`.
3. Validacao via `npm ci --dry-run` com codigo 0 e zero erros de dependencias faltantes.
