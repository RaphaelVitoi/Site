---
id: registro-2026-12-07-frontend-goldfish-o1-o6
tipo: registro
escopo:
  Site -- remodelação frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7),
  auditoria multi-lente, shell por segmento, catálogo único, contrato [slug],
  CSP com nonce híbrida e gates publicados
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T12:12:53-03:00"
atualizado_em: "2026-12-07T12:12:53-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - reports/reviews/goldfish_review_20261207.md
  - reports/PENDENCIAS-FRONTEND-GOLDFISH-20261207.md
  - docs/designs/SPEC_FRONTEND_O2_SHELL_SEGMENTS.md
  - docs/designs/SPEC_FRONTEND_O3_CATALOG_TEMPLATE.md
  - docs/designs/SPEC_FRONTEND_O4_SLUG_CONTRACT.md
  - docs/designs/SPEC_FRONTEND_O5_PIGGYBACK.md
  - docs/designs/SPEC_FRONTEND_O6_ENFORCEMENT.md
  - frontend/bundle-budget.json
  - frontend/scripts/check-routes-parity.mjs
  - frontend/scripts/check-bundle-budget.mjs
  - frontend/src/lib/editorial-catalog.ts
  - frontend/src/lib/content-article.ts
  - frontend/src/components/ui/layout/SiteShell.tsx
  - frontend/src/components/ui/layout/ArticleShell.tsx
  - frontend/src/proxy.ts
  - ROUTES.md
referencias_nao_resolviveis:
  - frontend/src/app/(public)/biblioteca/[slug]/DynamicArticleClient.tsx
  - frontend/src/app/api/v1/content/[slug]/route.ts
  - frontend/src/app/(lab)/simulador/layout.tsx
  - frontend/src/app/(public)/aulas/[slug]/seed_lesson.py
  - frontend/src/tests/library/dynamic-article-status.test.tsx
verificado:
  - paridade de rotas/catálogo verde (check-routes-parity.mjs) em todas as ondas
  - build exit 0 (Turbopack e, quando aplicável, webpack) em todas as ondas
  - Jest dos escopos tocados verde por onda (48+ suites; 460 testes na varredura
    final)
  - axe qualitySmoke 16/16 (repouso, hover e foco por teclado) após a O6
  - visual desktop 5/5 + mobile 3/3 após regeneração documentada das baselines
  - CWV exit 0 em O1, O2, O4 (smoke), O6 e refinamentos (LCP ~180-200ms, CLS <=
    0,0067)
  - budget de bundle verde nos dois bundlers (check-bundle-budget.mjs)
nao_verificado:
  - First Load JS por rota -- Next 16 não imprime; budget mede pelas tags do
    HTML pré-renderizado
  - INP e TBT laboratoriais -- aviso de cobertura do cwv_gate, não inferidos de
    outras métricas
  - axe em hover/foco e superfícies fora das rotas-chave cobertas
  - duplicatas sombreadas no banco e tabela Lesson -- sem escrita no banco nesta
    remodelação
pendencias:
  - id: templo-exposicao-publica
    o_que:
      Decidir exposicao publica vs protegida do Templo e glossario dos modulos
      (M13)
    dono: raphael-vitoi
  - id: home-sistema-editorial
    o_que:
      Migrar a home (hex avulsos, largura bespoke, video autoplay) para tokens e
      container do sistema (M10/M11)
    dono: raphael-vitoi
  - id: navegacao-disclosure
    o_que:
      Disclosure completo do submenu desktop do Header (M15) e
      agrupamento/onboarding das abas do simulador (M14)
    dono: raphael-vitoi
revisoes_de_ancora:
  - registro: auditoria-2026-08-31-integridade-e-integracao-antigravity
    caminhos:
    - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
    - frontend/src/app/(public)/biblioteca/heuristica-icm-pos-flop-aula/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/page.tsx
    - frontend/src/components/simulator/ReferencialAula12.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: auditoria-cwv-lighthouse-2026-09-01
    caminhos:
    - frontend/src/app/(public)/page.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: auditoria-2026-09-22-paridade-config-identidade
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: auditoria-2026-10-02-frontend-sota-subagents
    caminhos:
    - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
    - frontend/src/app/globals.css
    - frontend/src/app/layout.tsx
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/panels/PmLensPanel.tsx
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/components/ui/layout/SotaButton.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: auditoria-2026-10-08-integralidade-frontend
    caminhos:
    - frontend/src/app/globals.css
    - frontend/src/components/simulator/IcmDistortionsContent.tsx
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/panels/TheoryPanel.tsx
    - frontend/src/components/simulator/ui/GeminiVoicePlayer.tsx
    - frontend/src/components/simulator/ui/MonteCarloConvergenceWidget.tsx
    - frontend/src/components/simulator/ui/ScenarioQuickSelector.tsx
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    - frontend/tests/accessibility/qualitySmoke.spec.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
    caminhos:
    - frontend/src/components/simulator/panels/PluribusMultiwayPanel.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-09-14-pagina-icm-contra-a-mesa-real
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    - frontend/src/constants/routes.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-09-17-interceptacao-da-reincidencia-e-uniao-da-evidencia
    caminhos:
    - frontend/src/components/simulator/panels/BayesianBeliefPanel.tsx
    - frontend/src/components/simulator/ui/PkoDevControl.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
    caminhos:
    - frontend/next.config.js
    - frontend/src/proxy.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-09-22-integracao-system1-llm-dashboard
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-09-22-paridade-config-identidade
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-09-23-auditoria-frontend-backend-e-laya
    caminhos:
    - frontend/src/app/globals.css
    - frontend/src/components/ui/layout/ContentPageHeader.tsx
    - frontend/src/components/ui/layout/Footer.tsx
    - frontend/src/components/ui/layout/SotaButton.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
    - frontend/src/app/(lab)/simulador/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    - frontend/src/app/(public)/page.tsx
    - frontend/src/app/globals.css
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/ui/ActionRow.tsx
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-09-24-laya-visual-workbench-e-rotas-admin
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/constants/routes.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor
    caminhos:
    - data/agent_identities.json
    - frontend/src/app/globals.css
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-10-02-frontend-sota-harmonizacao
    caminhos:
    - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
    - frontend/src/app/globals.css
    - frontend/src/app/layout.tsx
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/panels/PmLensPanel.tsx
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/components/ui/layout/SotaButton.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-10-08-remediacao-e-evolucao-frontend
    caminhos:
    - frontend/src/app/globals.css
    - frontend/src/components/simulator/IcmDistortionsContent.tsx
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/panels/TheoryPanel.tsx
    - frontend/src/components/simulator/ui/GeminiVoicePlayer.tsx
    - frontend/src/components/simulator/ui/MonteCarloConvergenceWidget.tsx
    - frontend/src/components/simulator/ui/ScenarioQuickSelector.tsx
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    - frontend/tests/accessibility/qualitySmoke.spec.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-10-18-expansao-fractal-sota-voice-nexus-e-impacto
    caminhos:
    - frontend/src/components/simulator/ui/GeminiVoicePlayer.tsx
    - frontend/src/components/ui/layout/ArticleVoiceNarration.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-10-24-auditoria-sota-gemma-health-check-e-estabilidade
    caminhos:
    - frontend/src/app/(lab)/templo/gemma/page.tsx
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
    - data/agent_identities.json
    - data/model_catalog.json
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
    caminhos:
    - data/agent_identities.json
    - data/model_catalog.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: handoff-2026-11-28-dashboard-files-ecossistema-cloud
    caminhos:
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-04-refinamento-sota-radar-telemetria-scanner-e-mcps
    caminhos:
    - frontend/src/components/simulator/DashboardSOTA.tsx
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/ui/GravitationalScannerPanel.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-10-importacao-visivel-hh-hrc
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-10-publicacao-inputs-mtt
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-11-teoria-sota-e-saneamento-multimodal
    caminhos:
    - frontend/src/app/(lab)/templo/gemma/page.tsx
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/ReferencialAula12.tsx
    - frontend/src/components/simulator/panels/TheoryPanel.tsx
    - frontend/src/components/simulator/ui/SpatialControls.tsx
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/constants/routes.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-12-a-identidade-do-antigravity-e-o-catalogo-que-faltava
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-12-publicacao-artigo-genealogia-solvers-biblioteca
    caminhos:
    - frontend/src/app/(public)/biblioteca/genealogia-dos-solvers-claudico-a-pluribus/page.tsx
    - frontend/src/app/(public)/biblioteca/page.tsx
    - frontend/src/constants/routes.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-12-saneamento-linter-e-reconciliacao-de-ancoras
    caminhos:
    - frontend/src/app/(public)/aulas/[slug]/page.tsx
    - frontend/src/components/simulator/panels/PluribusMultiwayPanel.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
    caminhos:
    - frontend/next.config.js
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
    caminhos:
    - frontend/src/components/simulator/panels/PluribusMultiwayPanel.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
    caminhos:
    - data/agent_identities.json
    - frontend/package.json
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-14-saneamento-linters-pmev-e-engines
    caminhos:
    - frontend/next.config.js
    - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
    - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-17-spot-aula12-filtragem-e-indiferenca-nash
    caminhos:
    - frontend/src/components/simulator/panels/BayesianBeliefPanel.tsx
    - frontend/src/components/simulator/ui/BayesianPokerTable.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-17-uniao-da-evidencia-aula12-com-o-motor-bayesiano
    caminhos:
    - frontend/src/components/simulator/panels/BayesianBeliefPanel.tsx
    - frontend/src/components/simulator/ui/PkoDevControl.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global
    caminhos:
    - frontend/src/app/(lab)/simulador/page.tsx
    - frontend/src/app/(public)/aulas/icm-pos-flop/page.tsx
    - frontend/src/app/(public)/biblioteca/laboratorio-chipev-vs-icmev/page.tsx
    - frontend/src/app/(public)/biblioteca/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    - frontend/src/app/(public)/biblioteca/teto-equidade-river-icm/page.tsx
    - frontend/src/app/layout.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-18-integracao-referencial-aula12-e-downward-drift
    caminhos:
    - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-18-refinamento-estetico-master-simulator
    caminhos:
    - frontend/src/components/simulator/ui/ActionRow.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes
    caminhos:
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    - frontend/src/components/simulator/ReferencialAula12.tsx
    - frontend/src/components/simulator/panels/WasmTelemetryWidget.tsx
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/constants/routes.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-19-loopback-e-visualizador-pdf-chrome
    caminhos:
    - frontend/next.config.js
    - frontend/src/proxy.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-19-universal-document-viewer-e-seguranca-csp-pdf
    caminhos:
    - frontend/next.config.js
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: 2026-09-22-auditoria-frontend-4-itens
    caminhos:
    - frontend/package.json
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-09-24-laya-visual-workbench-e-rotas-admin
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/constants/routes.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system
    caminhos:
    - DESIGN.md
    - frontend/package.json
    - frontend/playwright.quality.config.ts
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/ui/ScenarioQuickSelector.tsx
    - frontend/tests/accessibility/qualitySmoke.spec.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-05-layout-espacial-formatacao-bb-e-icmev-rp
    caminhos:
    - frontend/src/components/simulator/ui/MasterTableVisualizer.tsx
    - frontend/src/components/simulator/ui/SpatialControls.tsx
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-05-regua-de-tier-efetivo-no-catalogo-de-identidade
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-08-auditoria-e-evolucao-frontend
    caminhos:
    - frontend/src/app/globals.css
    - frontend/src/components/simulator/IcmDistortionsContent.tsx
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/panels/TheoryPanel.tsx
    - frontend/src/components/simulator/ui/GeminiVoicePlayer.tsx
    - frontend/src/components/simulator/ui/MonteCarloConvergenceWidget.tsx
    - frontend/src/components/simulator/ui/ScenarioQuickSelector.tsx
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    - frontend/tests/accessibility/qualitySmoke.spec.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-18-reformatacao-prettier-article-voice-narration
    caminhos:
    - frontend/src/components/ui/layout/ArticleVoiceNarration.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
    - frontend/src/app/(lab)/templo/gemma/page.tsx
    - frontend/src/app/(public)/page.tsx
    - frontend/src/app/globals.css
    - frontend/src/components/simulator/GemmaAnalysisPanel.tsx
    - frontend/src/components/simulator/ReferencialAula12.tsx
    - frontend/src/components/simulator/ui/GravitationalScannerPanel.tsx
    - frontend/src/components/simulator/ui/MasterTableVisualizer.tsx
    - frontend/src/components/simulator/ui/MonteCarloConvergenceWidget.tsx
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    - data/a11y_manual_review_baselines.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-18-saneamento-linters-sonar-e-markdownlint
    caminhos:
    - frontend/src/components/ui/layout/ArticleVoiceNarration.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-19-refinamento-sota-frontend-header-layout-e-surface
    caminhos:
    - frontend/next.config.js
    - frontend/src/components/ui/layout/Footer.tsx
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/components/ui/layout/SotaBackground.tsx
    - frontend/src/constants/routes.ts
    - frontend/src/lib/surface.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-19-saneamento-linters-markdown-e-conformidade-tipagem
    caminhos:
    - frontend/src/components/simulator/ui/ScenarioQuickSelector.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-20-saneamento-quality-gate-ascii-e-reconciliacao-de-ancoras
    caminhos:
    - DESIGN.md
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
    caminhos:
    - frontend/package.json
    - frontend/src/app/globals.css
    - frontend/src/components/simulator/ResurrectionRiskSimulator.tsx
    - frontend/src/components/simulator/panels/ComparisonRadar.tsx
    - frontend/src/components/simulator/ui/InsolvencyRadar.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-24-resolucao-health-check-gemma-e-estabilidade-dev
    caminhos:
    - frontend/src/app/(lab)/templo/gemma/page.tsx
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-27-estabilizacao-completa-esteira-ci-github-actions
    caminhos:
    - frontend/tests/accessibility/qualitySmoke.spec.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
    caminhos:
    - frontend/src/components/ui/layout/ContentPageHeader.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
    caminhos:
    - frontend/tests/accessibility/qualitySmoke.spec.ts
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-01-elevacao-estetica-sota-otimizacao-endpoints-e-reconciliacao
    caminhos:
    - frontend/src/app/(public)/page.tsx
    - frontend/src/components/simulator/DownwardDriftSimulator.tsx
    - frontend/src/components/simulator/IcmDistortionsContent.tsx
    - frontend/src/components/simulator/ui/BayesianPokerTable.tsx
    - frontend/src/components/simulator/ui/InsolvencyRadar.tsx
    - frontend/src/components/simulator/ui/MasterTableVisualizer.tsx
    - frontend/src/components/simulator/ui/MonteCarloConvergenceWidget.tsx
    - frontend/src/components/simulator/ui/ProspectRiskCorridorWidget.tsx
    - frontend/src/components/simulator/ui/SprPipeline.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-08-refinamento-sonarlint-e-code-review-triage
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-08-saneamento-code-review-triage
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-10-identidade-devin-swe-2-flash
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-12-preferencia-devin-e-data-governanca
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-14-merge-evolucao-jules-851230-132415
    caminhos:
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/panels/RangeMatrix.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-14-regua-graduada-familia-gemini-tier1
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-17-auto-configuracao-harness-devin-swe2
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
    caminhos:
    - frontend/next.config.js
    - frontend/package.json
    - frontend/src/app/(lab)/simulador/MasterSimulatorLoader.tsx
    - frontend/src/app/(lab)/simulador/loading.tsx
    - frontend/src/app/(public)/page.tsx
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/ui/ToolContent.tsx
    - data/a11y_manual_review_baselines.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-17-fase-4-governanca-estrutural-sota
    caminhos:
    - data/model_catalog.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
    caminhos:
    - frontend/src/app/(lab)/simulador/loading.tsx
    - frontend/src/components/simulator/ui/ToolContent.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff
    caminhos:
    - data/agent_identities.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
    - frontend/next.config.js
    - frontend/package.json
    - frontend/src/app/(lab)/simulador/MasterSimulatorLoader.tsx
    - frontend/src/app/(lab)/templo/gemma/page.tsx
    - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
    - frontend/src/app/(public)/layout.tsx
    - frontend/src/app/(public)/page.tsx
    - frontend/src/app/globals.css
    - frontend/src/app/layout.tsx
    - frontend/src/components/simulator/DashboardSOTA.tsx
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/panels/PluribusMultiwayPanel.tsx
    - frontend/src/components/simulator/panels/ScenarioStage.tsx
    - frontend/src/components/simulator/panels/WasmTelemetryWidget.tsx
    - frontend/src/components/simulator/ui/ActionRow.tsx
    - frontend/src/components/simulator/ui/GeminiVoicePlayer.tsx
    - frontend/src/components/simulator/ui/GravitationalScannerPanel.tsx
    - frontend/src/components/simulator/ui/InsolvencyRadar.tsx
    - frontend/src/components/simulator/ui/SimulatorNavigation.tsx
    - frontend/src/components/ui/layout/ArticleVoiceNarration.tsx
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/components/ui/layout/SotaBackground.tsx
    - frontend/src/components/ui/layout/SotaButton.tsx
    - frontend/src/lib/surface.ts
    - frontend/src/proxy.ts
    - data/a11y_manual_review_baselines.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
    - data/agent_identities.json
    - data/model_catalog.json
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-24-ci-verde-e-otimizacao-suites
    caminhos:
    - frontend/src/app/(public)/page.tsx
    - frontend/src/app/globals.css
    - data/a11y_manual_review_baselines.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
    caminhos:
    - data/agent_identities.json
    - data/model_catalog.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
    - frontend/package.json
    - frontend/src/app/globals.css
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-12-03-next-16-5-e-analyzer-turbopack
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
    caminhos:
    - frontend/package.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
    - frontend/src/app/(lab)/templo/gemma/page.tsx
    - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
    - frontend/src/components/simulator/panels/PostFlopPanel.tsx
    - frontend/src/components/simulator/ui/ToolContent.tsx
    - frontend/src/components/ui/layout/GlassPanel.tsx
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-12-06-onda-5-benchmark-pmev-e-mente-coletiva
    caminhos:
    - frontend/src/app/sitemap.ts
    - frontend/src/components/ui/layout/Footer.tsx
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/constants/routes.ts
    - frontend/src/tests/app/navigation-and-sitemap.test.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
    - frontend/next.config.js
    - frontend/src/app/(lab)/simulador/page.tsx
    - frontend/src/app/(lab)/templo/gemma/page.tsx
    - frontend/src/app/(public)/aulas/[slug]/page.tsx
    - frontend/src/app/(public)/biblioteca/axioma-ev-fold-dinamico/page.tsx
    - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
    - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
    - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
    - frontend/src/app/(public)/biblioteca/exegese-da-decisao/page.tsx
    - frontend/src/app/(public)/biblioteca/falacia-equilibrio-pedagogia/page.tsx
    - frontend/src/app/(public)/biblioteca/fator-psi-maluquice-humana/page.tsx
    - frontend/src/app/(public)/biblioteca/geometria-do-risco/page.tsx
    - frontend/src/app/(public)/biblioteca/hermeneutica-blefe/page.tsx
    - frontend/src/app/(public)/biblioteca/heuristica-icm-pos-flop-aula/page.tsx
    - frontend/src/app/(public)/biblioteca/hierarquia-da-decisao/page.tsx
    - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
    - frontend/src/app/(public)/biblioteca/manifesto-sota-axiomas/page.tsx
    - frontend/src/app/(public)/biblioteca/motor-diluicao/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/page.tsx
    - frontend/src/app/(public)/biblioteca/paradoxo-valuation/page.tsx
    - frontend/src/app/(public)/biblioteca/psicologia-high-stakes/page.tsx
    - frontend/src/app/(public)/biblioteca/risco-de-ressurreicao/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    - frontend/src/app/(public)/biblioteca/teto-equidade-river-icm/page.tsx
    - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
    - frontend/src/app/(public)/biblioteca/voce-aprende-poker-errado/page.tsx
    - frontend/src/app/(public)/page.tsx
    - frontend/src/app/sitemap.ts
    - frontend/src/components/simulator/SotaHubNavbar.tsx
    - frontend/src/components/ui/layout/Footer.tsx
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/constants/routes.ts
    - frontend/src/tests/app/navigation-and-sitemap.test.tsx
    - data/a11y_manual_review_baselines.json
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: validacao-2026-09-12-a-grade-que-nao-cabia-e-o-aviso-que-virou-bloqueio
    caminhos:
    - frontend/src/components/simulator/panels/BayesianBeliefPanel.tsx
    parecer: "Remodelacao frontend Goldfish O1-O6 (+ refinamentos O6.1-O6.7): caminhos tocados por refatoracao estrutural (shell por segmento, catalogo unico, contrato [slug], CSP hibrida, regua de container); comportamento e contratos preservados e validados pelos gates registrados no relatorio Goldfish (paridade, build, Jest, axe, visual, CWV e budget)."
  - registro: auditoria-2026-09-23-calibracao-terra-e-gate-cwv
    caminhos:
    - data/a11y_manual_review_baselines.json
    parecer: "Reamarrar de hash do baseline a11y na remodelacao Goldfish O5; home (public)/page.tsx mudou em copy sem mudanca de cor ou SVG do grain; decisao de contraste inalterada."
  - registro: registro-2026-09-09-o-axe-mede-extensao-de-navegador
    caminhos:
    - data/a11y_manual_review_baselines.json
    parecer: "Reamarrar de hash do baseline a11y na remodelacao Goldfish O5; home (public)/page.tsx mudou em copy sem mudanca de cor ou SVG do grain; decisao de contraste inalterada."
  - registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
    caminhos:
    - data/a11y_manual_review_baselines.json
    parecer: "Reamarrar de hash do baseline a11y na remodelacao Goldfish O5; home (public)/page.tsx mudou em copy sem mudanca de cor ou SVG do grain; decisao de contraste inalterada."
  - registro: registro-2026-11-17-renovacao-baseline-color-contrast-grain
    caminhos:
    - data/a11y_manual_review_baselines.json
    parecer: "Reamarrar de hash do baseline a11y na remodelacao Goldfish O5; home (public)/page.tsx mudou em copy sem mudanca de cor ou SVG do grain; decisao de contraste inalterada."
---

# Goldfish Review Report — Frontend Webpage (Poker Racional)

**Alvo:** `Site/frontend/` (produto vivo) contra as âncoras `DESIGN.md` e
`ROUTES.md` **Modo:** A adaptado a produto vivo (lentes de spec aplicadas
ao sistema renderizável) + agrupamento Modo B **Data:** 2026-12-07 · **Idioma:**
PT-BR · **Edições nesta rodada:** nenhuma (read-only absoluto)

> Adaptação declarada: as Fases 1–3 foram despachadas **em paralelo** (economia
> de turno), preservando contexto fresco e isolamento de cada lente; a Fase 4
> re-rodou sobre os findings consolidados. A Fase 5 é a lente
> `implementation-readiness` já despachada, reordenada pela Fase 4 (§8). Nenhum
> build, servidor, axe ou consulta Prisma foi executado — o que não foi medido
> está em §7 como **não-verificado**, nunca como conformidade.

## 1. Status dos Reviewers

| Reviewer (persona)         | Fase                  | Status                       | Brutos                        |
| :------------------------- | :-------------------- | :--------------------------- | :---------------------------- |
| `zoom_out`                 | 1 + 4 (intermediário) | completed                    | 12 + 3 refinamentos           |
| `comprehension`            | 2                     | completed                    | 10                            |
| `design`                   | 3                     | completed                    | 13 (7 Major, 5 médios, 1 Nit) |
| `codebase_details`         | 3                     | completed                    | 13                            |
| `structural`               | 3                     | completed                    | 13                            |
| `style`                    | 3                     | completed                    | 16                            |
| `inventive_catalyst`       | 3                     | completed                    | 6                             |
| `implementation_readiness` | 3/5                   | completed                    | 10                            |
| **Total**                  |                       | **9/9 completed, 0 not run** | **93 brutos (Fases 1–3)**     |

Deduplicação do sintetizador: **35 findings** — 🔴 8 Blockers · 🟡 22 Majors ·
🟢 5 Nits. Severidade final = a maior atribuída por qualquer lente ao mesmo
defeito, com arbitragem registrada quando houve rebaixamento (ex.: frase
"PENDENTE" do `DESIGN.md`, Blocker na lente style por ser âncora normativa,
arbitrada como Nit de higiene documental — não atinge usuário final).

## 2. Veredito de altitude (Fase 4)

Os 93 brutos têm **dois geradores**, não doze:

1. **Verdade declarada em prosa e duplicada à mão.** `ROUTES.md` se diz
   canônico, `DESIGN.md` copia manualmente os tokens de `globals.css`, a
   biblioteca mantém três catálogos. Cada rota/token/artigo novo exige N edições
   manuais não verificáveis → drift garantido por construção.
2. **Fronteira de superfície resolvida na raiz, remendada por segmento.** O
   layout raiz crava `data-surface="laboratory"` e embrulha tudo em providers
   globais; cada grupo depois remenda com ternário de pathname, `<div>`
   editorial ou layout próprio.

Correção é **fundir e mover a fronteira** (§8.6 da governança: fundir >
construir) — nunca criar o sistema genérico que vira a quarta cópia.

**Go/No-go:** 🔴 **NO-GO** para otimização visual direta sem decidir antes; 🟢
**GO** para a Onda O1 (verdade verificável, zero UI). Veredito da lente
readiness, confirmado pela Fase 4.

## 3. Findings Priorizados

### 🔴 Blockers

#### B1. `ROUTES.md` canônico é falso nos três pilares da própria autoridade — Blocker

- **Lentes:** codebase-details, readiness, zoom-out, comprehension, design,
  structural (6)
- **Escopo:** `ROUTES.md:11-16,24-57,63` × frontend/src/app/**/page.tsx,
  app/api/**, `frontend/package.json:40`
- **Descrição:** omite rotas vivas e linkadas (`/benchmark-pmev`,
  `/simulador/canonico`, `/templo/{laya,mente-coletiva,s1-cascade}`,
  `/dashboard/files`, `/biblioteca/enciclopedia/[slug]`, índice `/aulas`, 28
  artigos físicos); declara inexistentes `/(auth)/callback` e `/api/v1/profile`;
  diz `/api/v1/content/[slug]` "não registrado" havendo `route.ts` com filtro
  `isPublished`; omite ~34 dos 40 handlers de API; declara Next 16.3.5 (real
  `^16.5.0`); regra 3 ("ferramentas não são rotas separadas") contradita pelo
  próprio mapa e pelo código; segunda fonte "mestra" em `frontend/src/constants/routes.ts`
  importada pelo Header.
- **Recomendação:** eleger `frontend/src/constants/routes.ts` + filesystem como verdade
  executável; gerar `ROUTES.md` a partir deles com teste de paridade no
  pre-commit; revogar/reescrever a regra 3 como exceção "laboratório".
- **Destino SOTA:** Onda O1 · `ROUTES.md` + `frontend/src/constants/routes.ts`

#### B2. Redirects: documentados não existem (404); existentes não estão documentados — Blocker

- **Lentes:** codebase-details (Blocker); precisado pela Fase 4 (Major de
  enquadramento)
- **Escopo:** `ROUTES.md:70-81` × `frontend/next.config.js:37-80`
- **Descrição:** as 8 URLs "removidas" (`/aula-icm`, `/aula-1-2`,
  `/conceitos-icm`, `/leitura-icm`, /tools/*) não têm redirect nem página
  → 404. Os 8 redirects reais (/artigos/*, `/psicologia-hs`, renames de
  /biblioteca/*) não constam do mapa. Doc e config divergem **em direções
  opostas**. A regra 4 ainda cita `next.config.ts` (real: `.js`).
- **Recomendação:** tabela de redirects = espelho gerado do `next.config.js`;
  decidir por URL antiga: redirect permanente ou histórico sem promessa.
- **Destino SOTA:** Onda O1 · `next.config.js` + `ROUTES.md`

#### B3. Shell resolvido na raiz: tema por pathname, providers globais em toda rota — Blocker

- **Lentes:** zoom-out, readiness, inventive, comprehension
- **Escopo:** `frontend/src/app/layout.tsx:106-119`, `frontend/src/lib/surface.ts:7-15`,
  `Header.tsx`, `Footer.tsx`, `SotaBackground.tsx`, `frontend/src/app/(public)/layout.tsx`
- **Descrição:** raiz sempre dark (`data-surface="laboratory"` fixo); home
  editorial entra como `<div class="light-page">` dentro dela; Header/Footer
  ramificam claro/escuro por string de pathname (`/`, `/quem-sou`);
  `SotaGlobalSyncProvider` (localStorage+debounce de física da mesa) e
  `AuthProvider` embrulham inclusive páginas editoriais estáticas, embora
  consumidores reais sejam só ~10 arquivos de lab; simulador resolve via hack
  `body:has(.simulator-immersive)` +
  `--header-height`/`--simulator-header-height`.
- **Recomendação:** raiz vira casca mínima; shell/superfície vivem no layout do
  segmento (`(public)/(lab)/(user)/(auth)`); sync desce ao lab. Decisão prévia
  obrigatória: `AuthProvider` só desce se o Header descer junto.
- **Destino SOTA:** Onda O2 · matriz shell/superfície em spec própria

#### B4. Biblioteca/Aulas: três catálogos manuais e três modelos de conteúdo, com colisão de slug e erro→404 — Blocker

- **Lentes:** readiness, inventive, codebase-details, zoom-out, structural (5)
- **Escopo:** `frontend/src/app/(public)/biblioteca/page.tsx` (`LIBRARY_CATEGORIES`),
  `frontend/src/constants/routes.ts:38-68`, filesystem (28 físicas),
  `frontend/src/app/(public)/biblioteca/[slug]/page.tsx`, `frontend/src/app/(public)/aulas/[slug]/page.tsx`,
  `frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx`
- **Descrição:** filesystem × constantes × categorias hardcoded mantêm o mesmo
  acervo três vezes (drift já visível: `FALACIA_POT_ODDS` sem diretório);
  `frontend/src/app/(public)/aulas/[slug]` e `frontend/src/app/(public)/biblioteca/[slug]` consultam o mesmo
  `prisma.content.findFirst({slug})` sem namespace/tipo; erro de banco vira
  `notFound()` (404), violando a regra 5 do `ROUTES.md`; o padrão server de
  aulas × client+SWR de biblioteca refaz fetch do mesmo dado; Enciclopédia é
  terceiro modelo (`generateStaticParams`, `dynamicParams=false`).
- **Recomendação:** O3 funde os catálogos (artigo = 1 pasta **ou** 1 entrada de
  registro, nunca 3); O4 decide o `[slug]` **medindo o Prisma antes** — se
  publicado = 0, deletar em vez de harmonizar código morto; contrato único com
  namespace e matriz 404/503/não-publicado.
- **Destino SOTA:** Ondas O3+O4 · spec `content-model`

#### B5. Tokens: verdade duplicada à mão entre `DESIGN.md` e `globals.css`, sem paridade — Blocker

- **Lentes:** readiness, codebase-details, design
- **Escopo:** `DESIGN.md:5-87` (frontmatter) × `frontend/src/app/globals.css`
  (`@theme` + aliases)
- **Descrição:** o frontmatter é cópia manual dos valores do CSS sem
  gerador/checker; `spacing` e `rounded` button/control/panel **não existem**
  como tokens (só `--radius-4xl/5xl` e `--container-width`; resto é default
  Tailwind); nomes divergem sem mapa (`primary/deep/panel` =
  `--color-bg-base/deep/panel`); *-surface não existe para gold/cyan/pink;
  paleta paralela de 786 usos aguardando "decisão de design system" nunca
  registrada.
- **Recomendação:** congelar o CSS como SSOT (ele já é declarado normativo em
  `DESIGN.md:128`); ou teste de paridade nome-a-nome, ou deletar o frontmatter
  duplicado. **Não** construir gerador a partir do Markdown (inverte a fonte —
  Fase 4).
- **Destino SOTA:** Onda O1 · nota-REGISTRO da paleta paralela

#### B6. Tipografia editorial declarada ≠ tipografia renderizada — Blocker

- **Lentes:** style, design, zoom-out, codebase-details (4)
- **Escopo:** `globals.css:200-202,296,606-613` × `DESIGN.md:62-72,164-176` ×
  `(public)/page.tsx:77,129,163,…`
- **Descrição:** `@theme` define só `--font-body/heading/mono` — `font-display`
  é classe morta e `font-serif` resolve o serif default do Tailwind, **não** EB
  Garamond; quem pinta os headings é .light-page h* não-layered. A home usa
  `tracking-tight` (−0.025em) sobre a base −0.05em declarada. Fontes editoriais
  carregam para todo `(public)`, mas frontend/src/app/(public)/aulas/biblioteca são dark e renderizam
  Montserrat — a serifada só aparece em `/`, `/quem-sou` e benchmark.
- **Recomendação:** definir `--font-display: var(--font-playfair)` no `@theme`
  ou remover as classes; declarar o mecanismo real no `DESIGN.md`; escopar
  fontes ao subgrupo claro ou aplicar a superfície editorial aos índices.
- **Destino SOTA:** Ondas O1/O2 · `DESIGN.md` Typography + `@theme`

#### B7. H1 duplicado em 22 de 28 artigos — Blocker

- **Lentes:** structural
- **Escopo:** `ContentPageHeader.tsx:76` × `SotaMarkdown.tsx:138-145`; conteúdo
  `# Título` em 22 artigos físicos
- **Descrição:** o header emite `<h1>` e o primeiro `#` do Markdown também vira
  `<h1>`. Dois H1 por página, com impacto em SEO, leitores de tela e hierarquia.
- **Recomendação:** uma fonte só de H1 — rebaixar o `h1` do Markdown incorporado
  para `h2` no `SotaMarkdown` (corrige os 22 de uma vez; Fase 4: não virar 28
  edits).
- **Destino SOTA:** Onda O3 (piggyback no template de artigo)

#### B8. Performance sem orçamento e com dependência fantasma — Blocker

- **Lentes:** readiness; refinado pela Fase 4 (Major)
- **Escopo:** `next.config.js:3-5,33-36` × `frontend/package.json`
- **Descrição:** `require('@next/bundle-analyzer')` **incondicional** no config,
  mas o pacote não consta no `package.json` (instalação limpa não é reproduzível
  a partir dos manifestos — sem afirmar quebra de build, que não foi executado);
  nenhum budget de bundle por rota/superfície nos scripts/gates; pesados
  presentes (`mermaid`, `pdfjs`, `recharts`, `codemirror`, `katex`,
  `react-player`) já com `dynamic()` pontual correto em vários pontos.
- **Recomendação:** decidir em O1 — require lazy sob `ANALYZE=true` **ou**
  devDep declarada (não carregar analyzer eterno); medir baseline por rota antes
  de cortar qualquer dependência (medir antes de otimizar).
- **Destino SOTA:** Onda O1 (decisão+baseline) · O6 (enforcement)

### 🟡 Majors

| #   | Finding                                                                                                                                                                                                                                                                                                                         | Escopo (evidência)                                                                                                                           | Lentes                                     |
| :-- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------- |
| M1  | Navegação re-declarada 3–5× com labels divergentes; `LabPill` reinventa a navbar reusada pelas subpáginas; `SotaHubNavbar` retorna `null` até hidratar (nav some e volta); "Motores"/"Inteligência" não dizem o destino                                                                                                         | `Header.tsx:48-174`, `Footer.tsx:17-129` (18 links planos), `SotaHubNavbar.tsx:9-21`, `TemploHubNavbar.tsx:7-16`, `frontend/src/app/(lab)/simulador/page.tsx:43-88` | zoom, comprehension, inventive, structural |
| M2  | Família simulador com 3–4 shells/templates entre irmãos e alturas mágicas vazando para o Header global                                                                                                                                                                                                                          | `frontend/src/app/(lab)/simulador/page.tsx:20-60`, `frontend/src/app/(lab)/simulador/gto-cfr/page.tsx:11-31`, `distorcoes/`, `canonico/`, `globals.css:212-216`, `Header.tsx:713-716`                | structural, zoom                           |
| M3  | 10 layouts triviais (passthrough de metadata, 9–12 linhas); grupos `(lab)/(user)/(auth)` sem layout (assimetria); shell da biblioteca repetido à mão em 28 folhas (13 com/13 sem footer; 5 fogem do padrão)                                                                                                                     | app/**/layout.tsx (14), frontend/src/app/(public)/biblioteca/*/page.tsx, `frontend/src/app/(public)/biblioteca/layout.tsx:1-10`                                                              | structural, zoom                           |
| M4  | Três sistemas de botão incompatíveis, semântica invertida (`SotaButton primary` = dourado × `.btn-primary` indigo do DESIGN); `.btn-gold com **zero usos**; .btn-primary` residual                                                                                                                                            | `globals.css:454-461`, `SotaButton.tsx:28-56`, `DESIGN.md:95-115,206-207`                                                                    | zoom, codebase, design                     |
| M5  | Acento puro carregando texto/branco, com hover que **clareia** — proibido literalmente em `DESIGN.md:237`; `bg-rose-600` avulso fora dos tokens                                                                                                                                                                                 | `ArticleVoiceNarration.tsx:42-43`, `ProspectRiskCorridorWidget.tsx:321,332,343`, `SotaButton.tsx:31-39`                                      | design                                     |
| M6  | Contraste 4,5:1 declarado, não enforced: nenhum gate axe no DOM (estado/hover/foco); `selection:` com fundo a 30% de opacidade não medido; resíduos de M5 provam a ausência do gate                                                                                                                                             | `DESIGN.md:158-160`, `layout.tsx:107`, `axe-core` só em devDeps                                                                              | design, readiness                          |
| M7  | Alvos <44px e microtipografia abaixo da própria norma: nav desktop 0,58rem/`py-2`, drawer `py-1.5`, fechar `h-10 w-10` (40px), `SotaButton sm` 38px, `LabPill` ~32px, tagline 0,5rem, legal 0,6rem                                                                                                                              | `Header.tsx:400,528,548,637`, `SotaButton.tsx:50`, `frontend/src/app/(lab)/simulador/page.tsx:79`, `DESIGN.md:183`                                                  | design, zoom, comprehension, structural    |
| M8  | Glass não-estrutural: 41× `glass-panel` com overrides de raio/sombra + 85× `backdrop-blur pagos **por card** + :hover` com glow/lift em todo painel, contra a "Glass Is Structural Rule"                                                                                                                                      | `globals.css:328-335,648-655`, `DashboardSOTA.tsx:170-237`, `SotaBackground.tsx:71-82`                                                       | design, inventive, codebase                |
| M9  | Client na raiz de tudo (`'use client'` em Header/Footer/Auth/Sync) + `SotaMarkdown` client hidratando react-markdown+KaTeX inteiros por artigo; 143/497 arquivos com `'use client'` medido (excesso caso a caso = não-verificado)                                                                                               | `layout.tsx:110-119`, `SotaMarkdown.tsx:1,6-10`                                                                                              | design, inventive                          |
| M10 | Home fora do sistema de layout: hex paralela (`#B09460`, `#0D0C0A`, `#FAFAF7`×`#FAFAF8` no mesmo arquivo), `max-w-260 px-10` fixo (gutter mobile 40px × 24px normativos), `py-24` bespoke                                                                                                                                       | `(public)/page.tsx:16-31,616,623`, `Header.tsx:419,…`, `ModuleExplorer.tsx:103-156`                                                          | zoom, design, codebase, comprehension      |
| M11 | Vídeo da home sem `dynamic()`, `autoPlay` no caminho crítico, sem respeitar `prefers-reduced-motion`/`Save-Data`, `play()` disparado 2×                                                                                                                                                                                         | `(public)/page.tsx:4-6,623`, `HomeVideo.tsx:9-38`                                                                                            | design                                     |
| M12 | Arquitetura de informação confusa para quem chega: hero sem definir Nexus/ICM/PMev/SOTA/Edge; Biblioteca × Enciclopédia × Aulas × Atlas × Mente Coletiva sobrepostos; CTAs do hero não levam a Aulas (porta do iniciante); numerais I–IV/I–V reusados em cards idênticos                                                        | `(public)/page.tsx:10-13,48-115,341-489`, `frontend/src/app/(public)/biblioteca/page.tsx:226-336`, `frontend/src/app/(public)/aulas/page.tsx:13-54`                                              | comprehension                              |
| M13 | "Templo" público expõe operação interna (pools de chaves, telemetria) sob nomes indefinidos (Panóptico, Oráculo, Laya S1, Cascata S1, AGN), com URL crua impressa no card e 5 módulos em /templo/* + 2 em /dashboard/* vendidos como um só conjunto                                                                         | `(lab)/templo/page.tsx:9-123`, `TemploHubNavbar.tsx:7-16`, `Header.tsx:139-168`                                                              | comprehension, style                       |
| M14 | Entrada no simulador: 7 abas planas ("Quantum PM" indefinido) sem ordem/agrupamento/"comece aqui", contra a Progressive Disclosure do DESIGN; barra de estado físico aparece nas subpáginas e some na principal                                                                                                                 | `frontend/src/app/(lab)/simulador/page.tsx:34-39`, `SimulatorNavigation.tsx:26-58`, `SotaHubNavbar.tsx:54-102`                                                      | comprehension                              |
| M15 | Submenu do Header: indicador de ativo só em itens sem submenu (ativo = só cor/glow), `aria-haspopup/expanded` num `Link`, visibilidade com duas fontes (React × `group-hover/focus-within`), Enter não move o foco                                                                                                              | `Header.tsx:33,372-414,408`                                                                                                                  | design                                     |
| M16 | Motion/scroll: scrollbar globalmente oculta (inclusive drawer e trilho `overflow-x-auto` cuja affordance depende dela); `scroll-smooth` não desligado em `prefers-reduced-motion`; `animate-pulse/ping/spin` ubíquos fora da lista curada                                                                                       | `globals.css:267-287,534-559`, `Header.tsx:331`, `Footer.tsx:217`                                                                            | design, zoom, readiness                    |
| M17 | Claims sem lastro visível: percentuais da tese da home (>10%, 10–12%, >30%) sem artefato/n/spot; "cálculo quântico de equidade" (não há computação quântica), "tempo real", badge SOTA GOLD em massa e 3 títulos-marca variantes no mesmo layout                                                                                | `(public)/page.tsx:85-87,168-178,337-364`, `MasterSimulator.tsx:353,378`, `layout.tsx:67,70,82-88`                                           | style, comprehension                       |
| M18 | Nomes acessíveis e microcopy: aria-label ≠ título visível (3 nomes p/ a mesma seção), loading único "Sincronizando Mente Coletiva…" p/ 11 Suspense sem `role=status`, erro/404 metafóricos e não-acionáveis ("Recalibrar Execução", "Território Fora do Grafo"), sociais só com `title`, ponto de status invisível a teclado/AT | `MasterSimulator.tsx:293,346,351-377`, `ToolContent.tsx:67-72`, `error.tsx:37-55`, `not-found.tsx:11-30`, `(public)/page.tsx:547-557`        | style                                      |
| M19 | CSP de produção frouxa: `script-src 'unsafe-inline'` sem nonce, `object-src 'self' data: blob:`, `frame-src chrome-extension:`, `img-src https:` irrestrito convivendo com COEP `require-corp`                                                                                                                                  | `next.config.js:91,94,103-104,127-129`                                                                                                       | design                                     |
| M20 | SRP e fronteiras: componentes de 1,0–1,6k linhas misturando estado/fetch/chrome/render; `components/simulator/` com raiz plana de 18 `.tsx` ao lado de `hooks/panels/ui`; `ui/layout/` com não-layout; `analytics/` hospedando `ErrorBoundary` e navbar do Templo; sufixo contradiz a pasta                                     | `frontend/src/app/(user)/dashboard/files/page.tsx`, `frontend/src/app/(lab)/templo/gemma/page.tsx`, `frontend/src/app/(lab)/templo/s1-cascade/page.tsx`, `PmevRangeViewer.tsx`, `Header.tsx` (~750)                       | structural, zoom                           |
| M21 | Salto H1→H3 sistêmico (cards/painéis abrem em H3 sob o H1; masterclass com 8×H3, 0×H2; painéis do simulador 13 H3 + 18 H4 vs 3 arquivos com H2)                                                                                                                                                                                 | `frontend/src/app/(user)/dashboard/page.tsx:238-320`, `frontend/src/app/(public)/aulas/icm-masterclass/page.tsx`, `frontend/src/app/(public)/aulas/icm-pos-flop/page.tsx:132-200`, simulator/panels/*                              | structural                                 |
| M22 | Responsividade prescrita em prosa, sem matriz: 390px só nomeado p/ o simulador; frontend/src/app/(lab)/templo/dashboard/files/biblioteca sem comportamento mobile definido; gates visuais só em `/` e `/simulador` (desktop 1920), axe só em 2 rotas                                                                                                   | `playwright.config.ts`, `playwright.quality.config.ts`, `DESIGN.md:180-186`                                                                  | readiness, design                          |

### 🟢 Nits

| #   | Finding                                                                                                                                                                                                         | Escopo                                                                          |
| :-- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------ |
| N1  | Microdrift documental: frase quebrada "contraste em **PENDENTE** estado" (`DESIGN.md:128`); piso 4,5:1 na âncora × ">= 4,6:1" no CSS; `version: alpha` × "SOTA GOLD"; exceção de tracking −0,035em sem registro | `DESIGN.md:2,128,158-160`; `globals.css:94,366`                                 |
| N2  | Larguras de leitura sem token: alternam `max-w-4xl` (13×) × `max-w-5xl` (20×); `max-w-260`/`max-w-300` bespoke                                                                                                  | `(public)/page.tsx:616`, `frontend/src/app/(public)/quem-sou/page.tsx`, `frontend/src/app/(public)/biblioteca/validacao-smart-sniper/page.tsx` |
| N3  | `seed_lesson.py` + `__pycache__` dentro de `frontend/src/app/` (router deve ter só `page.tsx`); slug `falacia-das-pot-odds` só-dinâmico indistinto dos irmãos físicos no índice                                          | `frontend/src/app/(public)/aulas/[slug]/seed_lesson.py`; `frontend/src/constants/routes.ts:41`                         |
| N4  | Ruído de identidade: dot de telemetria (polling 30s) dentro da marca; `GlassPanel` como `div[role=button]` com Enter/Space sintéticos; hover/lift em painel de leitura não-interativo                           | `Header.tsx:192,328-335`, `GlassPanel.tsx:26-46`                                |
| N5  | Sigla "RP" sem expansão na 1ª aparição; tese 10% e slogan repetidos hero→seção→footer; frontmatter do Atlas diz 44px/8×12, código tem 48px (resto do Atlas **confere**)                                         | `ScenarioQuickSelector.tsx:128-130`; `DESIGN.md:108-112` × `:81`                |

## 4. Conformidades medidas (preservar — não são findings)

- **Atlas/ScenarioQuickSelector fiel à spec:** exatamente 12 cenários (2
  baseline + 8 clinical + 2 toy), famílias nomeadas, grid 2→3→4, `aria-pressed`,
  foco visível, `motion-reduce`, família ativa aberta, alvo 48px. Nenhuma falsa
  compensação detectada neste ponto (inventive) — **é o modelo a copiar**, não a
  corrigir.
- **Simulador:** painéis pesados sob `dynamic(ssr:false)` onde há WASM/worker;
  `SimulatorNavigation` é tablist de estado interno operável por teclado
  (separação correta de navegação de rota); 3 contextos segmentados por
  frequência de mudança (desenho correto).
- **Carregamento sob demanda já correto em ilhas:** Mermaid (relato medido de
  1.144 KB economizados), `react-player` via `dynamic`, `pdfjs-dist` via import
  dinâmico, Recharts atrás de painéis + `optimizePackageImports`, subset
  FontAwesome 19 KB, fontes editoriais escopadas a `(public)`, `:focus-visible`
  global.
- **Núcleo visual do DESIGN confere:** valores de cor do frontmatter = `@theme`;
  `.sota-container` 1600px com gutters 24/40/64; `.glass-panel` base (raio 32px,
  sombra dupla); camadas *-surface bem desenhadas — falta enforcement (M5/M6),
  não desenho.
- **Estrutura:** todos os `href` literais resolvem; slugs da Enciclopédia
  linkados existem; nenhum espaçamento fora da grade de 4px; home/`quem-sou` com
  H1 único e sequência limpa.
- **Segurança (pontos fortes):** `connect-src 'self'` em produção,
  COOP/COEP/HSTS/nosniff, `poweredByHeader: false`, `images.remotePatterns` com
  2 hosts — a direção em M19 é fechar, nunca abrir.

## 5. Não-verificado (não é conformidade nem defeito provado)

- Contraste renderizado e em `:hover` (exige DOM + axe; razões como 4,663:1
  ficam NV nesta rodada).
- Bundle por rota e CWV (nenhuma medição anexada; `unclear` se analyzer quebra
  build em instalação limpa).
- Viewport 390px e alturas exatas de alvo em render; hierarquia de headings
  inferida do JSX, não do DOM.
- Resolução em runtime do slug só-dinâmico (depende de Prisma publicado; seed
  não consultado).
- "Excesso" de `'use client'`/`style={{`/hex caso a caso (contagens medidas;
  violação individual não auditada).
- Cobertura Jest em editorial/templo/dashboard (qualitativa por inventário das
  lentes).

## 6. O que NÃO fazer (Fase 4)

- **Theme-engine genérico** (provider de temas, `data-surface` runtime): a
  fronteira certa é layout de segmento; engine vira a 3ª implementação da mesma
  decisão.
- **Gerador de tokens a partir do `DESIGN.md`**: inverte a fonte (CSS já é
  normativo). No máximo paridade ou deleção do frontmatter duplicado.
- **HubNav genérico/component library/Storybook prematuro**:
  `frontend/src/constants/routes.ts` já é a SSOT de links; componentes finos por contexto
  bastam.
- **Unificar os dois `[slug]` antes de medir o Prisma** — risco clássico de
  otimizar código morto.
- **Glass/blur e paleta paralela como onda própria**: a paleta já foi medida
  (786 usos, zero reprovações registradas); migrar é reformatar/decisão de
  design system, piggyback no que já será tocado — não correção.
- **Refatorar componentes gigantes antes de O2/O3**; tocar nos positivos do §4
  (regressão de fronteira que funciona).

## 7. Plano de otimização por ondas (Fase 5 — readiness reordenada pela Fase 4)

| Onda                                                   | Objetivo                                                                                                                                                                                                                                                                    | Fronteira (Target Lock)                                                                                                             | Critério de saída                                                                                  |
| :----------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------- |
| **O1 — Verdade verificável** (readiness c/ Fase 4)     | Matar o drift na fonte, zero UI: gerar/conferir `ROUTES.md` (rotas+APIs+redirects+versão), corrigir frase PENDENTE, decidir analyzer (lazy ou devDep), baseline de bundle/CWV e matriz mínima de gates (axe+visual 390px+desktop por superfície); rotas-douradas exemplares | `ROUTES.md`, `DESIGN.md`, redirects em `next.config.js`, teste/script de paridade, frontend/tests/**, wiring de analyzer aprovado | Paridade = 0 divergências; baseline registrada; decisões Tier 0 como pendências                    |
| **O2 — Shell por segmento**                            | Raiz mínima; layout+superfície por grupo; sync desce ao lab; editorial escopado às rotas claras; `frontend/src/app/(lab)/simulador/layout.tsx` único                                                                                                                                               | `layout.tsx` raiz × `(public)/(lab)/(user)/(auth)`, `Header/Footer` só com autorização de lock                                      | `/biblioteca`+`/aulas` sem JS do sync; zero ternário novo por pathname; bundle antes/depois medido |
| **O3 — Um catálogo**                                   | Fundir os 3 catálogos; `ArticleShell` no `frontend/src/app/(public)/biblioteca/layout.tsx`; H1 único via `SotaMarkdown`; larguras de leitura tokenizadas                                                                                                                                              | `frontend/src/constants/routes.ts`, `frontend/src/app/(public)/biblioteca/page.tsx`, lib/encyclopedia*, `SotaMarkdown`, layouts de artigo                                | Artigo novo = 1 pasta ou 1 entrada; listagem/sitemap/rotas derivam da mesma lista; 0 H1 duplicado  |
| **O4 — Decidir o `[slug]**                            | Medir Prisma publicado; contrato único com namespace + matriz 404/503, ou deletar rotas mortas; mover seed_lesson.py` p/ `scripts/`                                                                                                                                        | As duas rotas `[slug]`, `api/v1/content/[slug]`, queries Prisma                                                                     | Contagem publicada registrada; ou removidas, ou contrato único documentado                         |
| **O5 — Fusões piggyback** (não é onda de sweep visual) | Um sistema de botão (deletar perdedores, incl. `.btn-gold`), labels na constante única, piso 44px/microtipografia nos primitivos tocados, glossário 1ª ocorrência + claims linkados ou removidos, acento-só-superfície nos pontos tocados                                   | Só componentes já abertos por O2/O3 + testes espelho                                                                                | Perdedores deletados (não "deprecados"); nenhum sweep isolado                                      |
| **O6 — Enforcement** (só após baseline)                | Budget de bundle por superfície no gate; axe em repouso/hover/foco nas rotas-chave; CSP com nonce; `prefers-reduced-motion` global (scroll + animações); matriz visual completa                                                                                             | `cwv_gate`/`next.config.js` só com arbitragem Tier 0; specs Playwright                                                              | Gates verdes nas rotas-douradas; budget publicado e respeitado                                     |

**Arquivos de risco (lock + autorização, nunca em onda oportunista):**
`frontend/src/app/layout.tsx` e layouts de grupo; components/simulator/** e hooks
(`useQuantumEngine` selado — proibido memoizar/remover em massa sem medição);
queries Prisma dos `[slug]`; `frontend/src/proxy.ts`/`auth.ts`; `next.config.js`
(CSP/redirects); frontend/src/app/api/**; gates/hooks de qualidade.

## 8. Próximo passo sugerido (Modo C)

Apresentar a tabela B1–B8/M1–M22/N1–N5 ao humano para arbitragem
(`Aceito | Rejeitado | Adiado | Decisão Tier 0`), onda a onda. Ordem sugerida:
aprovar **O1** agora (nenhum finding visual depende dela para ser verdade, mas
toda otimização depende dela para ser segura); O2–O4 exigem spec própria com
Target Lock; O5/O6 só piggyback/gated.

## 9. Resolução (Modo C — arbitragem humana 2026-12-07)

**Decisão do humano:** "aceito" sobre o relatório integral.

**Triagem:** os 35 findings deduplicados (B1–B8, M1–M22, N1–N5) ficam **Aceito**
— nenhum `Rejeitado`. "Aceito" arbitra o finding, não autoriza pular a
sequência: a execução segue as ondas O1→O6 do §7, com Target Lock por onda.
Itens de enforcement (budget/CSP-nonce/gates completos) estão **Aceito quanto ao
defeito e Adiados quanto à execução** até a baseline da O1 existir (O6) —
adiamento de execução, não rejeição.

| Bloco                     | Findings                         | Destino                                                 | Decisão ainda pendente                                |
| :------------------------ | :------------------------------- | :------------------------------------------------------ | :---------------------------------------------------- |
| Verdade verificável       | B1, B2, B5, B8, N1               | O1 · `reports/PENDENCIAS-FRONTEND-GOLDFISH-20261207.md` | analyzer: require lazy × devDep declarada             |
| Shell por segmento        | B3, M2, M3                       | O2 (spec própria)                                       | Auth desce junto com Header? (decidir antes de codar) |
| Catálogo único + headings | B4, B7, M3, N2, N3, N5           | O3 (spec própria)                                       | —                                                     |
| Contrato `[slug]`         | B4, M9 (parcial)                 | O4 (spec própria)                                       | Medir Prisma publicado antes: unificar × deletar      |
| Fusões piggyback          | M1, M4, M5, M7, M8, M10–M18, M21 | O5 (só no código aberto por O2/O3)                      | Sistema único de botão (qual vencedor)                |
| Enforcement               | B8, M6, M19, M22                 | O6 (gated, pós-baseline)                                | Budget por superfície; nonce CSP                      |
| SRP/fronteiras            | M20                              | O3+ (diff >150 linhas exige spec)                       | —                                                     |
| Nit residuais             | N4                               | O5 piggyback                                            | —                                                     |

**Não executado nesta arbitragem:** nenhuma edição de código/spec além desta
seção e do arquivo de pendências. O2–O4 exigem spec com Target Lock própria;
O5/O6 não são sweeps visuais isolados. Se uma onda mudar a spec
substancialmente, re-rodar o review apenas sobre o delta (regra do Modo C).

### Execução O1 (gate aprovado: "Executar O1 c/ baseline", 2026-12-07)

- `ROUTES.md` reescrito do inventário medido (55 páginas, 40 APIs, versão de
  `package.json`); 13 redirects espelhados (5 permanentes novos para as URLs
  antigas documentadas; 3 removidas sem destino válido como histórico).
- Paridade automatizada: `frontend/scripts/check-routes-parity.mjs`
  (`npm run check:routes) — **verde**: 55 + 40 + 13 + Next ^16.5.0`. Wiring em
  pre-commit: não ligado nesta onda.
- `DESIGN.md`: frase "PENDENTE" corrigida; freeze de tokens e aliases de escala
  documentados; estado tipográfico editorial registrado (correção de token fica
  para a O2).
- Analyzer: require **lazy** sob `ANALYZE=true` em `next.config.js` (sem devDep
  eterna; pacote não instalado).
- Baseline medida: `next build` (Turbopack e webpack) **exit 0**; artefatos
  `.next/static` — JS 409 arquivos/13.060,1 KB, CSS 445,5 KB, woff2 1.071,4 KB
  (totais de build; Next 16 não imprime First Load por rota); axe `test:quality`
  **8/8** (`/` e `/simulador` desktop+mobile, Atlas, Quiz); CWV gate **exit 0**
  (LCP mediano 197,9ms, CLS 0,0067, TTFB 5,3ms, heap 7,3MB, axe 0 violações, CVE
  0; artefato `reports/cwv/cwv_report_20261207_105041.md`) com aviso de
  cobertura INP/TBT laboratoriais não certificados.
- **Não-verificado residual da O1:** First Load JS por rota, INP/TBT
  laboratoriais, axe em hover/foco e demais superfícies, paridade automatizada
  de tokens.

### Execução O2 — shell por segmento (spec `docs/designs/SPEC_FRONTEND_O2_SHELL_SEGMENTS.md`, 2026-12-07)

- Raiz mínima (html/body/fontes/metadata/`JsonLd`); `SiteShell` novo por
  segmento com `AuthProvider` junto ao Header (decisão-ouro delegada pelo
  humano), `<main>` e chrome; layouts `(lab)` (com sync), `(user)`, `(auth)`
  criados; `(public)` monta o shell com superfície `auto`.
- Superfície por `SurfaceContext` (`editorial|cockpit`) provido pelo shell:
  Header/Footer/SotaBackground não leem mais pathname para superfície (grep:
  zero `checkIsLightPage` no chrome; restam a leitura única do `SiteShell` no
  grupo misto e a barra de progresso, legítima).
- Sync restrito ao `(lab)`; exceção medida pelo build: 5 páginas públicas com
  labs embutidos (`frontend/src/app/(public)/aulas/icm-pos-flop`, 4 artigos da biblioteca) montam
  `SotaGlobalSyncProvider` no layout do próprio artigo. `SotaHubNavbar` removido
  de 2 layouts de artigo público.
- `(lab)/simulador/layout.tsx` único com `SotaHubNavbar`; `LabPill` do master
  aposentado; `body:has(.simulator-immersive)` aposentado (regra escopada
  `.simulator-immersive`); `not-found`/`error` montam shell explícito.
- Gates: `check:routes` ✓ · build ✓ (Turbopack e webpack) · Jest escopos tocados
  **17/17** ✓ · axe `test:quality` **8/8** ✓ · CWV **exit 0** (LCP 203,4ms, CLS
  0,0040, TTFB 5,9ms; `reports/cwv/cwv_report_20261207_105636.md`) · artefatos
  webpack JS **13.043,6 KB** vs 13.060,1 KB na O1 (−0,13%; ganho estrutural é
  por grafo de rota pública, não no total).

### Execução O3 — catálogo único + template (spec `docs/designs/SPEC_FRONTEND_O3_CATALOG_TEMPLATE.md`, 2026-12-07)

- SSOT `frontend/src/lib/editorial-catalog.ts`: índice da biblioteca, `ROUTES.LIBRARY`
  (via `articlePath`, chaves/tipo literais preservados) e sitemap (só
  `physical`) derivam da mesma lista; `LIBRARY_CATEGORIES` local deletado do
  índice. Slug só-dinâmico fora do sitemap (contrato de teste atualizado).
- Paridade estendida ao catálogo: ✓ 29 artigos (28 físicos + 1 não-físico
  declarado) == diretórios == `ROUTES.LIBRARY`.
- `SotaMarkdown demoteHeadings` (h1→h2) aplicada nos 24 call sites físicos +
  template dinâmico + Enciclopédia; prova renderizada:
  `/biblioteca/paradoxo-valuation com exatamente **1 <h1>`**.
- `ArticleShell` criado e adotado em `DynamicArticleClient` (header/footer
  canônicos; `ScrollToTop` duplicado removido); Enciclopédia mantém template
  próprio (prev/next) com demote. Físicas bespoke preservadas até a decisão O4
  (Fase 4: modelo antes de unificar).
- `--reading-width` + `.reading-col` tokenizados (aplicados na Enciclopédia);
  `seed_lesson.py` movido para `frontend/scripts/` (`__pycache__` residual sob
  `app/` por remoção negada pela política de shell).
- Layouts passthrough reclassificados na spec (D7): todos emparelham com páginas
  `'use client'` e são a casa do `metadata`; colapso real = extração client
  (O5).
- Gates: `check:routes` ✓ · build ✓ · Jest conteúdo/sitemap **23/23** ✓ · axe
  **8/8** ✓ · CWV **exit 0** (LCP 185,8ms, CLS 0,00014, TTFB 6,3ms;
  `reports/cwv/cwv_report_20261207_110138.md`).

### Execução O4 — contrato `[slug]` (spec `docs/designs/SPEC_FRONTEND_O4_SLUG_CONTRACT.md`, 2026-12-07)

- Medição somente-leitura (`frontend/prisma/dev.db`): `Content` 13 linhas, **9
  publicadas**; 8 sombreadas por páginas físicas, 1 viva só via dinâmico
  (`falacia-das-pot-odds-e-perspectiva`); `Lesson` 3 linhas sem leitor nas
  rotas. Decisão por medição: **unificar**, não deletar (a Fase 4 reservava a
  deleção para publicado = 0).
- Loader único `frontend/src/lib/content-article.ts`
  (`getPublishedContent(section, slug)` com namespace por `category`;
  `extractTableOfContents` com slugify alinhado ao rehype-slug — o original de
  `frontend/src/app/(public)/aulas/[slug]` não lowercaseava e os links do TOC não casavam com os ids).
  Matriz: ausente/não-publicado → 404; erro de banco propaga.
- `frontend/src/app/(public)/biblioteca/[slug]` server puro no `ArticleShell`; deletados
  `DynamicArticleClient.tsx`, `GET /api/v1/content/[slug]` e seu teste de
  estados client (substituído por testes do loader). APIs: 40 → **39** (paridade
  verde).
- Smoke renderizado: falacia **200 com 1 `<h1>**; /aulas/falacia-…` **404** e
  `/biblioteca/leitura-icm` **404** (namespace fecha o vazamento cross-seção que
  existia); slug inexistente 404.
- Gates: `check:routes` ✓ · build ✓ · Jest **27/27** ✓ · axe **8/8** ✓. Resíduo:
  duplicatas sombreadas no banco e tabela `Lesson` — limpeza de dados é decisão
  própria (D6 da spec), sem escritas nesta onda.

- **Não-verificado residual (O1–O5):** First Load por rota; INP/TBT
  laboratoriais; axe hover/foco e superfícies fora do escopo.

### Execução O5 — fusões piggyback (spec `docs/designs/SPEC_FRONTEND_O5_PIGGYBACK.md`, 2026-12-07)

- Botão único: `SotaButton` vencedor — `primary` = indigo normativo
  (*-surface, hover escurece), `gold` opt-in, `danger` em tokens, shimmer e
  `hover:text-text-bright` removidos; classes utilitárias de botão deletadas do
  CSS (grep zero em `src/`), único uso migrado, §Buttons do DESIGN reescrito.
- Piso 44px + fim da microtipografia nos primitivos abertos (Header
  desktop/drawer, hub, abas do simulador, `SotaButton sm`); labels do hub
  alinhados ao submenu do Header; indicador de ativo do Header em todos os itens
  e `aria-haspopup`/`aria-expanded` inválidos removidos do `Link`.
- Acento-superfície na narração de artigo; loading nomeado por recurso com
  `role="status"` (9 sites do `ToolContent`); wrappers à variante tonal
  `.sota-card`; lift do glass só com `data-interactive`; `scroll-behavior`
  respeita `prefers-reduced-motion`.
- Claims cirúrgicos: fora "cálculo quântico de equidade", "fundamentos
  absolutos" e "em tempo real" sem medida; `aria-label` = título visível; aba
  "Quantum PM" → "Perspectiva PM"; home ganha lastro visível (leitura
  relacionada + glossário) sem reescrever os números do autor. Microcopy de
  erro/404 em linguagem plana.
- Adiados com motivo na spec (M8 aninhado, M10/M11 home, M13 exposição do
  Templo, M14 onboarding, M15 disclosure completo, M16 scrollbar, M17 branding
  "Quantum", M21–M22).
- Gates: `check:routes` ✓ · build ✓ · Jest escopos tocados **18/18** ✓ (labels
  atualizados nos testes) · axe **8/8** ✓ · CWV **exit 0** (LCP 179,1ms, CLS
  0,00013; `reports/cwv/cwv_report_20261207_110927.md`).

### Execução O6 — enforcement (spec `docs/designs/SPEC_FRONTEND_O6_ENFORCEMENT.md`, 2026-12-07)

- CSP única no proxy, híbrida por tipo de rota (decisão medida): nonce btoa +
  `'strict-dynamic' **só nas rotas renderizadas por requisição** ([slug]`
  dinâmicos, `/dashboard`) — smoke: falacia com 24 attrs `nonce=` casando com o
  header; pré-renderizadas (○) seguem com `'unsafe-inline'` porque o HTML é
  assado no build (`nonce:"$undefined"` medido). `object-src 'none'`; `img-src`
  restrito a self/data/blob + `lh3.googleusercontent.com` + `cdn.discordapp.com`
  (hosts medidos no acervo e nos corpos do banco). Duas políticas somadas
  (config + proxy) foram a primeira falha — removida a CSP do `next.config.js`.
  `JsonLd` sem nonce deliberado (ler `headers()` dinamizaria o site; bloco
  não-executável).
- Budget publicado e verde: `bundle-budget.json` (JS por HTML pré-renderizado,
  tetos = medido × 1,10) + `check:bundle` — home 780,0/833,0 KB · biblioteca
  782,6/848,0 · artigo-lab 1.374,4/1.474,0 · simulador 783,6/856,0 · login
  774,6/840,0 · total 13.250,4/14.303,0 KB (medido no Turbopack; gerado no
  webpack).
- Axe 16/16: repouso em `/`, `/simulador`, `/biblioteca`, `/login`
  (desktop+mobile), hover no CTA da home, foco por teclado no Header com anel
  visível (`bypassCSP` só no contexto de teste, para a injeção do axe-core).
- Visual: desktop 5/5 + mobile 3/3 (config `playwright.visual.mobile` nova);
  baselines desktop **regeneradas** (estavam defasadas desde a O2) — revisar no
  commit.
- Scrollbar fina visível (`.scroll-visible`) nos containers roláveis nomeados;
  CWV **exit 0** (LCP 187,3ms, CLS 0,00012;
  `reports/cwv/cwv_report_20261207_112012.md`).

### Refinamento O6.1 — feedback visual do autor (2026-12-07)

- **Barras de rolagem visíveis removidas de tudo** (reversão da D5 da O6 por
  preferência explícita do autor): classe utilitária de visibilidade deletada;
  trilhos de abas, drawer e blocos roláveis voltam a ocultar a barra. Proporção
  adaptada no lugar: abas do simulador viraram `flex-1` com rótulo truncável
  (cabem sem corte no desktop) e paddings reduzidos nas trilhas.
- **Intro do simulador restaurada**: parágrafo explicativo sob o título (PMev,
  Atlas, ChipEV × ICMev), preenchendo o vazio à direita da barra compacta.
  Smoke: texto presente no HTML de `/simulador`.
- **Header harmônico**: `--header-height` 89→93px e variante compacta 65→69px
  (alvo mínimo de 44px da O5), hub sticky ancorado em
  `calc(var(--header-height) + 8px)` em vez de `top-24` fixo.
- **Fontes miúdas legíveis**: Atlas (índice/RP/nome/subtítulo 0,42–0,62rem →
  0,6–0,72rem) e `±` do Alvo GTO (12px → 14px semibold).
- Bônus do log de dev: `'wasm-unsafe-eval'` no `script-src` (o pool WASM
  paralelo caía por CSP e ia ao fallback single-thread).
- Gates: build ✓ · budget ✓ · Jest 14/14 ✓ · axe 16/16 ✓ · visual desktop 5/5 +
  mobile 3/3 (baselines regeneradas) ✓ · CWV exit 0 (LCP 179,4ms, CLS 0,00012) ✓
  · dev religado e monitorado (200 em `/simulador`, intro presente).

### Refinamento O6.3 — simetria/identidade vs Biblioteca (2026-12-07)

- **Seletor BASELINE removido do hub em todas as páginas do simulador** (único
  lugar como controle; `referenceStatus` segue no sync com default, sem UI).
  Rótulos do hub curtos (`GTO/CFR`, `Canônico`, `Quiz`) — hub em uma linha.
- **Abas sem reticências**: rótulos simplificados na fonte (`Cenário`, `PMev`,
  `Radar`), sem `truncate`; desktop em `flex-1`, mobile rola sem barra.
- **Header do master na anatomia do `ContentPageHeader`** em escala compacta:
  fileira tile âmbar + chip, título flush à esquerda, subtítulo itálico com
  filete âmbar e bloco direito funcional
  (`Atlas de Cenários · 12 · Mesa Final 9P`) — mesma régua `max-w-7xl` do hub e
  do conteúdo abaixo, sem vazio à direita nem fileiras centradas desencontradas.
- Gates: build ✓ · budget ✓ · Jest 14/14 ✓ · axe 16/16 ✓ · visual desktop 5/5
  (baselines do simulador regeneradas) + mobile 3/3 ✓ · dev religado e
  monitorado (200 em `/simulador` com bloco direito presente; sem erro de
  compilação).

### Refinamento O6.2 — segundo feedback visual do autor (2026-12-07)

- **Seletor BASELINE removido do hub em todas as páginas do simulador** (única
  ocorrência como controle; o estado `referenceStatus` segue no sync com o
  default, sem UI). Rótulos do hub simplificados para caberem inteiros
  (`GTO/CFR`, `Canônico`, `Quiz`) — o hub volta a uma linha.
- **Abas sem reticências**: rótulos simplificados na fonte
  (`Cenário Ativo→Cenário`, `Perspectiva PM→PMev`, `Radar Topologia→Radar`), sem
  `truncate` — desktop em `flex-1`, mobile com rolagem invisível.
- **Header do master refeito na identidade do `ContentPageHeader`** (tile âmbar,
  chip de categoria, título, subtítulo itálico com filete âmbar) em escala
  compacta, com descrição otimizada nesta onda; metadata sem "em tempo real".
- Gates: build ✓ · budget ✓ · Jest 14/14 ✓ · axe 16/16 ✓ · visual desktop 5/5
  (baselines do simulador regeneradas) + mobile 3/3 ✓. Dev do autor (porta 3000)
  serve o código novo via HMR — tentativa de restart meu colidiu (`EADDRINUSE`)
  e foi abandonada sem derrubar o dele; intro nova confirmada no HTML servido.

### Refinamento O6.4 — remoção do indicador de física do hub (2026-12-07)

- **Indicador Hero/Pote/posição removido inteiro do `SotaHubNavbar`** (feedback
  do autor: elemento sem razão de existir no header do hub, em todas as páginas
  do simulador). O hub não depende mais do sync para renderizar (sem espera de
  hidratação/pop-in): fileira única de pills que distribuem a largura (`flex-1`)
  na régua `max-w-7xl` do conteúdo abaixo.
- Hero do master alinhado ao `ContentPageHeader`: título maior (4xl/5xl),
  subtítulo `text-lg`, bloco direito basalhado embaixo (`items-end`, como na
  Biblioteca).
- Gates: build ✓ · budget ✓ · Jest 14/14 ✓ · axe 16/16 ✓ · visual desktop 5/5 +
  mobile 3/3 ✓ · dev religado e monitorado (200 em `/simulador`, bloco direito
  presente, BASELINE ausente do HTML).

### Refinamento O6.5 — régua única de container no simulador (2026-12-07)

- Causa do X nas capturas, medida no código: a Biblioteca usa `.sota-container`
  (1600px, respiros 24/40/64 — a mesma do header global) e o simulador estava
  preso em `max-w-7xl` (1280px) com respiros próprios — mesma janela, margem
  esquerda ~100px maior e conteúdo mais estreito.
- Troca de régua nas superfícies do simulador: hero do master, hub, tablist de
  workspaces (fundo full-bleed, miolo no container), as 4 seções do
  `MasterSimulator` e os skeletons (`MasterSimulatorLoader`/`loading.tsx`)
  passaram de `max-w-7xl px-4/6/8` para `.sota-container` — mesmas bordas do
  header global, da Biblioteca e do Templo.
- Gates: build ✓ · budget ✓ · Jest 14/14 ✓ · axe 16/16 ✓ · visual desktop 5/5
  (baselines do simulador regeneradas pela largura nova) + mobile 3/3 ✓ · dev
  religado e monitorado (200 em `/simulador`).
- Verificação geométrica (Playwright, viewport 2560): `h1` x=544 = pill do hub
  x=544; container 1600px centrado (480–2080) — bordas idênticas às da
  Biblioteca. A captura do autor que mostrava o hub insetado era chunk em cache
  pré-régua.

### Refinamento O6.6 — padrão integral do hero (2026-12-07)

- Diferenças medidas (mesma janela/zoom): (1) régua 1280 vs 1600 — corrigida na
  O6.5; (2) **consumo vertical do hero**: Biblioteca ~300px (breadcrumb +
  tile/chip + título hero + subtítulo em 2 linhas, paddings 56/64) vs simulador
  compacto ~170px sem breadcrumb; (3) escala tipográfica do título; (4) bloco
  direito flutuando no topo vs basalhado ao subtítulo; (5) ordem das camadas:
  pill-bar flutuante acima do hero + workspace pill centrada vs hero → pill-bar
  → conteúdo; (6) **segundo elemento comprimido**: painel do Atlas com 2 cards
  ocupando metade de um grid de 4 (vazio interno) vs TRILHA densa em duas
  colunas.
- Correção: master passa a usar o `ContentPageHeader` **real** (breadcrumb com
  `categoryHref` novo, título hero, subtítulo fileteado, bloco direito do
  componente) — o mesmo das páginas irmãs distorções/canônico; cards do Atlas
  viram flex com `flex-1 min-w-40` (linha sempre preenchida, sem grid com
  buraco).
- Gates: build ✓ · budget ✓ · Jest 14/14 ✓ · axe 16/16 ✓ · visual desktop 5/5
  (baselines do simulador regeneradas) + mobile 3/3 ✓. Dev do autor na :3000
  serve o código novo via HMR (breadcrumb presente no HTML); restart meu colidiu
  (`EADDRINUSE`) e foi abandonado sem derrubar o dele.

### Refinamento O6.7 — fundo uniforme do Footer (2026-12-07)

- Causa das laterais circuladas pelo autor: `FooterBackground` (dark) empilhava
  grade mascarada + brilho radial índigo centrado sobre o `bg-bg-deep` — centro
  mais claro, laterais mais escuras, costura visível de dois tons no mesmo
  elemento.
- Correção: fundo chapado de ponta a ponta — só o grão (`bg-grain` 3%,
  `mix-blend-overlay` no dark / `multiply` no claro), sem gradientes radiais nem
  grade. Gates: build ✓ · Jest navegação 13/13 ✓ · axe 16/16 ✓ · visual desktop
  5/5 (baselines regeneradas pelo fundo novo) + mobile 3/3 ✓. Dev do autor na
  :3000 serve o código novo via HMR (brilho radial ausente do HTML servido);
  restart meu colidiu (`EADDRINUSE`) e foi abandonado sem derrubar o dele.
