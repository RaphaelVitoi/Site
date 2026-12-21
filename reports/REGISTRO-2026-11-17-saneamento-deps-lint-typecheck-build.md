---
id: registro-2026-11-17-saneamento-deps-lint-typecheck-build
tipo: registro
escopo: Site -- elevacao fastapi/openai/anthropic, sincronia requirements.txt, saneamento Pyright/Ruff/SonarLint/Tailwind/Mermaid/Markdownlint
  e validacao de build Next.js
ecossistema: nexus-sota
autor: Antigravity (Gemini 4 Hydrogen) <raphavitoi@gmail.com>
criado_em: '2026-11-17T22:00:00-03:00'
atualizado_em: '2026-11-17T22:08:00-03:00'
commit: HEAD
classes:
- interno
- medido
- governanca
- registro
caminhos:
- .vscode/settings.json
- docs/GOVERNANCA_PIRAMIDAL_SOTA.md
- engine/pmev_operators.py
- frontend/src/app/(lab)/simulador/loading.tsx
- frontend/src/components/simulator/ui/ToolContent.tsx
- memory/feedback/feedback_20261115_calibracao_arvore_zoomout_selo_gemini4.md
- pyproject.toml
- requirements.txt
- tests/test_estado_global_limitado_fase3.py
- uv.lock
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-11-17'
verificado:
- 'npm run check:fast: ruff check . (All checks passed), pyright --project pyproject.toml (0 errors, 0 warnings, 0 informations),
  eslint . (ok), tsc --build tsconfig.json (ok).'
- 'npm run lint:md: markdownlint em todos os .md sem erros.'
- 'npm run build: tsc -b tsconfig.worker.json e next build (70/70 paginas estaticas geradas, exit 0).'
- 'pytest tests/test_estado_global_limitado_fase3.py -q: 6 passed.'
- 'pytest tests/test_requirements_sync.py -q: 4 passed.'
- 'pytest -k pmev -q: 207 passed, 2104 deselected.'
nao_verificado:
- skills/exa-mcp-server tsc --noEmit sem node_modules locais no submodulo (validacao limitada as linhas editadas)
- testes E2E visuais Playwright (nao alterados nem exigidos por este escopo)
referencias_nao_resolviveis: []
---

# Registro de Saneamento, Elevacao de Deps e Build

Registro de reconciliacao de ancoras para as alteracoes validadas em `check:fast`, `lint:md`, `build` e `pytest`.
