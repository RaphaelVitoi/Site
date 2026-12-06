---
id: registro-2026-12-06-onda-5-benchmark-pmev-e-mente-coletiva
tipo: registro
escopo: 'Site -- Onda 5: Benchmark PMev (/benchmark-pmev) e Mente Coletiva (/templo/mente-coletiva)'
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-12-06T05:19:34-03:00'
atualizado_em: '2026-12-06T05:19:34-03:00'
commit: HEAD
classes:
- interno
- registro
- frontend
- navegacao
- benchmark
- governanca
caminhos:
- frontend/src/app/(lab)/templo/mente-coletiva/page.tsx
- frontend/src/app/(lab)/templo/page.tsx
- frontend/src/app/(public)/benchmark-pmev/page.tsx
- frontend/src/app/(public)/biblioteca/enciclopedia/page.tsx
- frontend/src/app/sitemap.ts
- frontend/src/components/analytics/MenteColetivaPanel.tsx
- frontend/src/components/analytics/TemploHubNavbar.tsx
- frontend/src/components/benchmark/BenchmarkPmevContent.tsx
- frontend/src/components/ui/layout/Footer.tsx
- frontend/src/components/ui/layout/Header.tsx
- frontend/src/constants/routes.ts
- frontend/src/lib/pmev-benchmark-hub.ts
- frontend/src/tests/app/navigation-and-sitemap.test.tsx
- reports/REGISTRO-2026-12-06-onda-5-benchmark-pmev-e-mente-coletiva.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Gemini 4 Hydrogen
  orquestrador: Gemini 4 Neon
  veiculo: antigravity
  tier: '1'
  supervisao: assistida
  sessao: b1cdaec1-4e9d-4ac3-bf15-3949ed0a3b79
  data_das_medicoes: '2026-12-06'
verificado:
- 'npm run lint e npm run typecheck: 0 erros nos arquivos frontend da Onda 5'
- 'npm run test (Jest): 121 suites verdes, 0 erros / 0 warnings'
- 'npm run audit:entropy (knip): 0 achados'
- 'pytest tests/test_contraste_superficie.py tests/test_cwv_gate_truthfulness.py:
  46 passed'
- 'Ensure-SiteHealthy.ps1 -CleanBuild: build Turbopack 93/93 rotas (Next.js 16.5.0),
  :17042 e :3000 saudaveis'
- HTTP 200 ao vivo em /benchmark-pmev, /templo/mente-coletiva, /templo e /sitemap.xml
- 'cwv_gate.ps1: SUCESSO (VERDE) nas 5 fases (LCP 616.0 ms, CLS 0.00029, TBT 32.5
  ms, TTFB 244.8 ms, Heap 32.1 MB, AXE 0 violations, 0 CVEs, SRI OK, Hygiene 0)'
nao_verificado:
- suite_verde.py integral -- executado automaticamente pelo hook pre-commit no ato
  do commit
revisoes_de_ancora:
- registro: auditoria-2026-09-05-trabalho-assistido-do-gemini-no-ide
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: auditoria-2026-10-02-frontend-sota-subagents
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: handoff-2026-09-14-pagina-icm-contra-a-mesa-real
  caminhos:
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: handoff-2026-09-23-auditoria-frontend-backend-e-laya
  caminhos:
  - frontend/src/components/ui/layout/Footer.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: handoff-2026-09-24-laya-visual-workbench-e-rotas-admin
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: handoff-2026-10-02-frontend-sota-harmonizacao
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: handoff-2026-10-24-auditoria-sota-gemma-health-check-e-estabilidade
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: registro-2026-09-11-teoria-sota-e-saneamento-multimodal
  caminhos:
  - frontend/src/app/(lab)/templo/page.tsx
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: registro-2026-09-12-publicacao-artigo-genealogia-solvers-biblioteca
  caminhos:
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: registro-2026-09-24-laya-visual-workbench-e-rotas-admin
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: registro-2026-10-19-refinamento-sota-frontend-header-layout-e-surface
  caminhos:
  - frontend/src/components/ui/layout/Footer.tsx
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: registro-2026-10-24-resolucao-health-check-gemma-e-estabilidade-dev
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
- registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
  caminhos:
  - frontend/src/app/(lab)/templo/page.tsx
  - frontend/src/app/(public)/biblioteca/enciclopedia/page.tsx
  - frontend/src/app/sitemap.ts
  - frontend/src/components/analytics/TemploHubNavbar.tsx
  - frontend/src/components/ui/layout/Footer.tsx
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/constants/routes.ts
  - frontend/src/tests/app/navigation-and-sitemap.test.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon) na Onda 5:
    promocao das rotas publicas/lab /benchmark-pmev (Marco 1, PT-BR/EN, exportacao
    JSON/CSV, sensibilidade 48 linhas e matriz H1-H12 sobre PMEV_BENCHMARK com 15.459
    estados) e /templo/mente-coletiva (painel MenteColetivaPanel conectado a POST
    /api/v1/rag com fallback 401/RAW honesto e POST /api/sota/laya/predict), integracao
    em Header, Footer, TemploHubNavbar, sitemap.ts, /templo e CTA /biblioteca/enciclopedia
    com token bg-accent-indigo-surface e cobertura Jest em navigation-and-sitemap.test.tsx.
    Ancora preservada sem regressao.'
---

# REGISTRO M.O. 13.F -- Onda 5: Benchmark PMev & Mente Coletiva

## Escopo Entregue

1. **Benchmark PMev (`/benchmark-pmev`):** pagina publica SSR com `getBenchmarkHubData()` agregando `data/pmev_benchmark.json` (48 linhas de sensibilidade), `data/pmev_hypotheses.json` (matriz H1-H12) e `PMEV_BENCHMARK` (`15.459` estados), alternancia PT-BR/EN, filtros de tabela/ledger e exportacao JSON/CSV, mais CTA na Enciclopedia (`/biblioteca/enciclopedia`).
2. **Mente Coletiva (`/templo/mente-coletiva`):** painel interativo `MenteColetivaPanel` integrado a `POST /api/v1/rag` (4 personas com fallback 401/RAW honesto) e `POST /api/sota/laya/predict` (selo de proveniencia).
3. **Navegacao e Cobertura:** inclusao em `routes.ts`, `Header.tsx`, `Footer.tsx`, `TemploHubNavbar.tsx` (8 links), `/templo/page.tsx` (7o modulo), `sitemap.ts` e `navigation-and-sitemap.test.tsx`.
