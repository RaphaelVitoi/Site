---
id: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
tipo: registro
escopo: 'Site -- Ondas 1-4: harmonizacao de rotas e hubs (/templo, /simulador/canonico
  + Heatmap PMev), 100% metadata nas 51 paginas, redirects legados, PWA manifest,
  Enciclopedia Teorica PMev SSOT (17 obras SSG) e conformidade WCAG AA / baseline
  A11y'
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-12-06T05:02:07-03:00'
atualizado_em: '2026-12-06T05:02:07-03:00'
commit: HEAD
classes:
- interno
- registro
- frontend
- navegacao
- enciclopedia
- seo
- qualidade
caminhos:
- data/a11y_manual_review_baselines.json
- frontend/next.config.js
- frontend/src/app/(auth)/login/page.tsx
- frontend/src/app/(lab)/quiz/layout.tsx
- frontend/src/app/(lab)/quiz/page.tsx
- frontend/src/app/(lab)/simulador/canonico/page.tsx
- frontend/src/app/(lab)/simulador/distorcoes/page.tsx
- frontend/src/app/(lab)/simulador/gto-cfr/page.tsx
- frontend/src/app/(lab)/simulador/page.tsx
- frontend/src/app/(lab)/templo/analytics/page.tsx
- frontend/src/app/(lab)/templo/gemma/layout.tsx
- frontend/src/app/(lab)/templo/gemma/page.tsx
- frontend/src/app/(lab)/templo/laya/layout.tsx
- frontend/src/app/(lab)/templo/laya/page.tsx
- frontend/src/app/(lab)/templo/page.tsx
- frontend/src/app/(lab)/templo/s1-cascade/layout.tsx
- frontend/src/app/(lab)/templo/s1-cascade/page.tsx
- frontend/src/app/(public)/aulas/[slug]/page.tsx
- frontend/src/app/(public)/biblioteca/axioma-ev-fold-dinamico/page.tsx
- frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
- frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
- frontend/src/app/(public)/biblioteca/enciclopedia/page.tsx
- frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
- frontend/src/app/(public)/biblioteca/exegese-da-decisao/page.tsx
- frontend/src/app/(public)/biblioteca/falacia-equilibrio-pedagogia/page.tsx
- frontend/src/app/(public)/biblioteca/fator-psi-maluquice-humana/page.tsx
- frontend/src/app/(public)/biblioteca/geometria-do-risco/page.tsx
- frontend/src/app/(public)/biblioteca/hermeneutica-blefe/page.tsx
- frontend/src/app/(public)/biblioteca/heuristica-icm-pos-flop-aula/page.tsx
- frontend/src/app/(public)/biblioteca/hierarquia-da-decisao/page.tsx
- frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
- frontend/src/app/(public)/biblioteca/laboratorio-chipev-vs-icmev/layout.tsx
- frontend/src/app/(public)/biblioteca/layout.tsx
- frontend/src/app/(public)/biblioteca/manifesto-sota-axiomas/page.tsx
- frontend/src/app/(public)/biblioteca/motor-diluicao/page.tsx
- frontend/src/app/(public)/biblioteca/nos-de-calibragem/layout.tsx
- frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
- frontend/src/app/(public)/biblioteca/page.tsx
- frontend/src/app/(public)/biblioteca/paradoxo-valuation/page.tsx
- frontend/src/app/(public)/biblioteca/psicologia-high-stakes/page.tsx
- frontend/src/app/(public)/biblioteca/risco-de-ressurreicao/page.tsx
- frontend/src/app/(public)/biblioteca/smart-sniper/layout.tsx
- frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
- frontend/src/app/(public)/biblioteca/teto-equidade-river-icm/layout.tsx
- frontend/src/app/(public)/biblioteca/teto-equidade-river-icm/page.tsx
- frontend/src/app/(public)/biblioteca/toy-games/page.tsx
- frontend/src/app/(public)/biblioteca/voce-aprende-poker-errado/page.tsx
- frontend/src/app/(public)/page.tsx
- frontend/src/app/(public)/quem-sou/page.tsx
- frontend/src/app/(user)/dashboard/files/layout.tsx
- frontend/src/app/(user)/dashboard/files/page.tsx
- frontend/src/app/(user)/dashboard/page.tsx
- frontend/src/app/api/sota/canonical/route.ts
- frontend/src/app/manifest.ts
- frontend/src/app/sitemap.ts
- frontend/src/components/analytics/EngineCapabilitiesPanel.tsx
- frontend/src/components/analytics/TemploHubNavbar.tsx
- frontend/src/components/simulator/CanonicalLabContent.tsx
- frontend/src/components/simulator/SotaHubNavbar.tsx
- frontend/src/components/ui/layout/Footer.tsx
- frontend/src/components/ui/layout/Header.tsx
- frontend/src/components/ui/layout/TableOfContents.tsx
- frontend/src/constants/routes.ts
- frontend/src/lib/canonical-solvers.ts
- frontend/src/lib/encyclopedia-catalog.ts
- frontend/src/lib/encyclopedia.ts
- frontend/src/lib/heading-slugger.ts
- frontend/src/tests/app/navigation-and-sitemap.test.tsx
- reports/REGISTRO-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot.md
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
- 'npm run lint, typecheck, audit:entropy (knip): 0 erros/achados'
- 'npm run test (Jest): 121/121 suites, 787/787 testes passando, 0 erros e 0 warnings'
- 'pytest tests/test_contraste_superficie.py e tests/test_cwv_gate_truthfulness.py:
  46/46 passed'
- 'Ensure-SiteHealthy.ps1 -CleanBuild: Next.js 16.5.0 Turbopack 91/91 rotas com 0
  warnings; :17042 e :3000 saudaveis'
nao_verificado:
- suite_verde.py e cwv_gate.ps1 integrais -- executados pelo hook pre-commit no ato
  do commit
revisoes_de_ancora:
- registro: auditoria-2026-08-31-integridade-e-integracao-antigravity
  caminhos:
  - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
  - frontend/src/app/(public)/biblioteca/heuristica-icm-pos-flop-aula/page.tsx
  - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
  - frontend/src/app/(public)/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: auditoria-cwv-lighthouse-2026-09-01
  caminhos:
  - frontend/src/app/(public)/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: auditoria-2026-09-01-retrospectiva-prioridade-sessao
  caminhos:
  - frontend/src/app/(user)/dashboard/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: auditoria-2026-09-05-trabalho-assistido-do-gemini-no-ide
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: auditoria-2026-09-23-calibracao-terra-e-gate-cwv
  caminhos:
  - data/a11y_manual_review_baselines.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: auditoria-2026-10-02-frontend-sota-subagents
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: auditoria-2026-10-08-integralidade-frontend
  caminhos:
  - frontend/src/app/(lab)/templo/laya/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  caminhos:
  - frontend/src/app/(user)/dashboard/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-09-14-pagina-icm-contra-a-mesa-real
  caminhos:
  - frontend/src/app/(public)/biblioteca/page.tsx
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
  caminhos:
  - frontend/next.config.js
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-09-22-integracao-system1-llm-dashboard
  caminhos:
  - frontend/src/app/(user)/dashboard/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-09-23-auditoria-frontend-backend-e-laya
  caminhos:
  - frontend/src/components/ui/layout/Footer.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
  caminhos:
  - frontend/src/app/(lab)/simulador/gto-cfr/page.tsx
  - frontend/src/app/(lab)/simulador/page.tsx
  - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
  - frontend/src/app/(public)/page.tsx
  - frontend/src/app/(public)/quem-sou/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-09-24-laya-pesos-carregados-e-microservico
  caminhos:
  - frontend/src/app/(lab)/templo/laya/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-09-24-laya-visual-workbench-e-rotas-admin
  caminhos:
  - frontend/src/app/(lab)/templo/laya/page.tsx
  - frontend/src/app/(user)/dashboard/page.tsx
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-10-02-frontend-sota-harmonizacao
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-10-08-remediacao-e-evolucao-frontend
  caminhos:
  - frontend/src/app/(lab)/templo/laya/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-10-18-harmonizacao-malha-agentica-e-painel-nexus
  caminhos:
  - frontend/src/app/(user)/dashboard/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-10-24-auditoria-sota-gemma-health-check-e-estabilidade
  caminhos:
  - frontend/src/app/(lab)/templo/gemma/page.tsx
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  caminhos:
  - frontend/src/app/(user)/dashboard/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-11-28-dashboard-files-ecossistema-cloud
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: handoff-2026-12-01-remediacao-sonar-pyrefly-s1
  caminhos:
  - frontend/src/app/(lab)/templo/s1-cascade/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-09-o-axe-mede-extensao-de-navegador
  caminhos:
  - data/a11y_manual_review_baselines.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-11-teoria-sota-e-saneamento-multimodal
  caminhos:
  - frontend/src/app/(lab)/templo/gemma/page.tsx
  - frontend/src/app/(lab)/templo/page.tsx
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-12-publicacao-artigo-genealogia-solvers-biblioteca
  caminhos:
  - frontend/src/app/(public)/biblioteca/page.tsx
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-12-saneamento-linter-e-reconciliacao-de-ancoras
  caminhos:
  - frontend/src/app/(public)/aulas/[slug]/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
  caminhos:
  - frontend/next.config.js
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-14-saneamento-linters-pmev-e-engines
  caminhos:
  - frontend/next.config.js
  - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
  - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
  - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
  - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global
  caminhos:
  - frontend/src/app/(lab)/quiz/page.tsx
  - frontend/src/app/(lab)/simulador/gto-cfr/page.tsx
  - frontend/src/app/(lab)/simulador/page.tsx
  - frontend/src/app/(public)/biblioteca/page.tsx
  - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
  - frontend/src/app/(public)/biblioteca/teto-equidade-river-icm/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-18-integracao-referencial-aula12-e-downward-drift
  caminhos:
  - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
  - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
  - frontend/src/app/(public)/biblioteca/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes
  caminhos:
  - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
  - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
  - frontend/src/app/(user)/dashboard/page.tsx
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-19-loopback-e-visualizador-pdf-chrome
  caminhos:
  - frontend/next.config.js
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-19-operador-local-dev-autenticacao
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-19-universal-document-viewer-e-seguranca-csp-pdf
  caminhos:
  - frontend/next.config.js
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-24-laya-pesos-carregados-e-microservico
  caminhos:
  - frontend/src/app/(lab)/templo/laya/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-09-24-laya-visual-workbench-e-rotas-admin
  caminhos:
  - frontend/src/app/(lab)/templo/laya/page.tsx
  - frontend/src/app/(user)/dashboard/page.tsx
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-10-01-laya-calibracao-timeout-resiliente-e-ui-proveniencia
  caminhos:
  - frontend/src/app/(lab)/templo/laya/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-10-08-auditoria-e-evolucao-frontend
  caminhos:
  - frontend/src/app/(lab)/templo/laya/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-10-18-painel-nexus-warmup-e-mesh-orchestrator
  caminhos:
  - frontend/src/app/(user)/dashboard/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  caminhos:
  - data/a11y_manual_review_baselines.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  caminhos:
  - data/a11y_manual_review_baselines.json
  - frontend/src/app/(lab)/templo/gemma/page.tsx
  - frontend/src/app/(public)/page.tsx
  - frontend/src/app/(public)/quem-sou/page.tsx
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-10-19-refinamento-sota-frontend-header-layout-e-surface
  caminhos:
  - frontend/next.config.js
  - frontend/src/components/ui/layout/Footer.tsx
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/constants/routes.ts
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-10-24-resolucao-health-check-gemma-e-estabilidade-dev
  caminhos:
  - frontend/src/app/(lab)/templo/gemma/page.tsx
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-11-01-elevacao-estetica-sota-otimizacao-endpoints-e-reconciliacao
  caminhos:
  - frontend/src/app/(public)/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  caminhos:
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
  caminhos:
  - data/a11y_manual_review_baselines.json
  - frontend/next.config.js
  - frontend/src/app/(public)/page.tsx
  - frontend/src/app/(public)/quem-sou/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-11-17-renovacao-baseline-color-contrast-grain
  caminhos:
  - data/a11y_manual_review_baselines.json
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
  caminhos:
  - data/a11y_manual_review_baselines.json
  - frontend/next.config.js
  - frontend/src/app/(lab)/templo/gemma/page.tsx
  - frontend/src/app/(lab)/templo/laya/page.tsx
  - frontend/src/app/(public)/page.tsx
  - frontend/src/app/(user)/dashboard/files/page.tsx
  - frontend/src/app/(user)/dashboard/page.tsx
  - frontend/src/components/ui/layout/Header.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-11-24-ci-verde-e-otimizacao-suites
  caminhos:
  - data/a11y_manual_review_baselines.json
  - frontend/src/app/(public)/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
  caminhos:
  - frontend/src/app/(user)/dashboard/files/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-12-04-dashboard-ssr-timeout-e-drenagem-pseudo
  caminhos:
  - frontend/src/app/(user)/dashboard/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
  caminhos:
  - frontend/src/app/(lab)/templo/s1-cascade/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
- registro: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
  caminhos:
  - frontend/src/app/(lab)/templo/s1-cascade/page.tsx
  parecer: 'Revisado em 2026-12-06 (Gemini 4 Hydrogen + Gemini 4 Neon): evolucao integral
    do frontend nas Ondas 1-4 -- harmonizacao de navegacao/Header/Footer/SotaHubNavbar/TemploHubNavbar/sitemap.xml,
    promocao de /templo a hub real com EngineCapabilitiesPanel, novo /simulador/canonico
    com proxy /api/sota/canonical e Heatmap PMev 13x13, cobertura 100% de metadata
    nas 51 paginas + 8 redirects legados + manifest.webmanifest, Enciclopedia Teorica
    PMev SSOT (17 obras/25.192 palavras em SSG com 0 erros KaTeX), ajuste WCAG AA
    bg-accent-indigo-surface em 7 CTAs e re-vinculacao de data/a11y_manual_review_baselines.json
    para edicoes nao-alvo em page.tsx. Ancora preservada sem regressao.'
---

# Registro — Ondas 1–4: Navegação, Lab Canônico, SEO e Enciclopédia PMev (SSOT)

## 1. Onda 1 & Onda 2 — Navegação, Hubs e Capabilities

- Harmonização entre `Header.tsx`, `Footer.tsx`, `SotaHubNavbar.tsx`, `TemploHubNavbar.tsx`, `routes.ts`, `sitemap.ts` e Home (`(public)/page.tsx`).
- Novo `EngineCapabilitiesPanel.tsx` consumindo `GET /api/v1/engine-capabilities` sem fabricar probes de runtime.
- Paridade completa em `/biblioteca` (incluindo `falacia-das-pot-odds-e-perspectiva`).

## 2. Onda 3 — `/templo` Hub, `/simulador/canonico` & Cobertura 100% SEO/PWA

- `/templo/page.tsx` promovido de redirect seco para hub completo de 6 módulos + painel de capacidades.
- Novo `POST /api/sota/canonical` + `canonical-solvers.ts` + `CanonicalLabContent.tsx` + `/simulador/canonico` conectando Chen & Ankenman (`AKQ`, `Clairvoyance`), Matthew Janda (`MDF`, `Geometric Sizing`, `Bluff Ratios`) e `POST /api/sota/pmev-heatmap` (13×13).
- Adicionada `metadata` nas 51/51 páginas, 8 redirects permanentes em `next.config.js` e Web App Manifest (`manifest.ts`).

## 3. Onda 4 — Enciclopédia Teórica PMev (SSOT Zero-Redundância) & Contraste AA

- `encyclopedia-catalog.ts` e `encyclopedia.ts` servem diretamente os 17 manuscritos canônicos de `docs/` via SSG em `/biblioteca/enciclopedia` e `/biblioteca/enciclopedia/[slug]`, com correção Unicode no `TableOfContents` (`heading-slugger.ts`) e sanitização KaTeX (`0` erros de renderização).
- Ajustados 7 CTAs em `/biblioteca/*` para `bg-accent-indigo-surface` (`hover:bg-accent-indigo-surface-active`) conforme contrato WCAG AA (`test_contraste_superficie.py`) e re-vinculado `data/a11y_manual_review_baselines.json` para as edições não-alvo em `frontend/src/app/(public)/page.tsx`.
