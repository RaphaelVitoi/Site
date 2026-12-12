---
id: registro-2026-12-07-auditoria-visual-integral
tipo: registro
escopo:
  Site -- glitch da tab bar do simulador pos-M14 resolvido na raiz, auditoria
  visual integral (desktop e 390px) e correcoes de coerencia encontradas
  (breadcrumb, metadata, residuo "quantico" do dashboard, Permissions-Policy)
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T23:42:15-03:00"
atualizado_em: "2026-12-07T23:42:15-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/components/simulator/ui/SimulatorNavigation.tsx
  - frontend/src/components/ui/layout/ContentPageHeader.tsx
  - frontend/src/app/layout.tsx
  - frontend/src/app/(user)/dashboard/page.tsx
  - frontend/next.config.js
  - frontend/src/tests/simulator/simulatorNavigation.test.tsx
  - frontend/tests/visual/homepage.spec.ts
  - frontend/tests/visual/__snapshots__/simulator-page.png
  - frontend/tests/visual/__snapshots__/article-geometria-do-risco.png
  - frontend/tests/visual-mobile/routes.spec.ts-snapshots/biblioteca-index-mobile-visual-regression-mobile-win32.png
verificado:
  - larguras computadas da tab bar em 1920/1280/390 (botoes iguais por grupo
    proporcional 1:4:2, conteudo centrado por justify-center medido, rotulos
    ocultos abaixo de lg com aria-label completo, alvo minimo 44px no mobile)
  - capturas integrais desktop+390 de home, biblioteca, aulas, simulador,
    canonico, quem-sou, login e templo (redirect pos-M13b) conferidas uma a uma
  - breadcrumb sem truncamento em 390 (miolo oculto) e 1920 (titulo integral)
    conferido por close-up
  - typecheck, check:routes e jest focado verdes
  - visual desktop 5/5 e mobile 6/6 (tres corridas) apos regeneracao conferida;
    axe qualitySmoke 16/16
nao_verificado:
  - header Permissions-Policy corrigido vale no proximo restart do dev server
    (listener :3000 nao encerrado nesta sessao; correcao estatica no
    next.config.js)
  - suite jest completa (alvos tocados rodaram; o pre-commit cobre o restante)
  - assinatura "Quantum Intelligence" do ContentPageHeader mantida como marca do
    Paradigma (fora do escopo M17 original)
revisoes_de_ancora:
  - registro: auditoria-2026-10-02-frontend-sota-subagents
    caminhos:
    - frontend/src/app/layout.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
    caminhos:
    - frontend/src/app/(user)/dashboard/page.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
    caminhos:
    - frontend/next.config.js
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: handoff-2026-09-22-integracao-system1-llm-dashboard
    caminhos:
    - frontend/src/app/(user)/dashboard/page.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: handoff-2026-09-23-auditoria-frontend-backend-e-laya
    caminhos:
    - frontend/src/components/ui/layout/ContentPageHeader.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
    - frontend/tests/visual/homepage.spec.ts
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: handoff-2026-09-24-laya-visual-workbench-e-rotas-admin
    caminhos:
    - frontend/src/app/(user)/dashboard/page.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: handoff-2026-10-02-frontend-sota-harmonizacao
    caminhos:
    - frontend/src/app/layout.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: handoff-2026-10-18-harmonizacao-malha-agentica-e-painel-nexus
    caminhos:
    - frontend/src/app/(user)/dashboard/page.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
    caminhos:
    - frontend/src/app/(user)/dashboard/page.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
    caminhos:
    - frontend/next.config.js
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-09-14-saneamento-linters-pmev-e-engines
    caminhos:
    - frontend/next.config.js
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global
    caminhos:
    - frontend/src/app/layout.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes
    caminhos:
    - frontend/src/app/(user)/dashboard/page.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-09-19-loopback-e-visualizador-pdf-chrome
    caminhos:
    - frontend/next.config.js
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-09-19-universal-document-viewer-e-seguranca-csp-pdf
    caminhos:
    - frontend/next.config.js
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-09-24-laya-visual-workbench-e-rotas-admin
    caminhos:
    - frontend/src/app/(user)/dashboard/page.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-10-18-painel-nexus-warmup-e-mesh-orchestrator
    caminhos:
    - frontend/src/app/(user)/dashboard/page.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-10-19-refinamento-sota-frontend-header-layout-e-surface
    caminhos:
    - frontend/next.config.js
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
    caminhos:
    - frontend/src/components/ui/layout/ContentPageHeader.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
    caminhos:
    - frontend/next.config.js
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
    - frontend/next.config.js
    - frontend/src/app/(user)/dashboard/page.tsx
    - frontend/src/app/layout.tsx
    - frontend/src/components/simulator/ui/SimulatorNavigation.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-12-04-dashboard-ssr-timeout-e-drenagem-pseudo
    caminhos:
    - frontend/src/app/(user)/dashboard/page.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
    - frontend/next.config.js
    - frontend/src/app/(user)/dashboard/page.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-12-07-m13b-m17-m21-m22
    caminhos:
    - frontend/src/app/(user)/dashboard/page.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
  - registro: registro-2026-12-07-pendencias-goldfish-m10-m15
    caminhos:
    - frontend/src/components/simulator/ui/SimulatorNavigation.tsx
    - frontend/src/tests/simulator/simulatorNavigation.test.tsx
    parecer: "Auditoria visual integral (ordem do Tier 0, 2026-12-07): tab bar proporcional sem overlap, breadcrumb sem truncamento, metadata harmonizada e header Permissions-Policy corrigido; typecheck, jest focado, visual desktop/mobile e axe verdes."
---

# REGISTRO 2026-12-07 — Auditoria visual integral e glitch da tab bar

Demanda do Tier 0: resolver o glitch estetico do simulador e auditar o site
integral (coerencia, simetria, padronizacao, responsivo, proporcao, containers,
sobreposicao, tamanhos, texto e cores).

## Causa raiz do glitch (tab bar pos-M14)

Tres defeitos combinados em `SimulatorNavigation.tsx`: (1) `justify-between` no
container espalhava os grupos nas bordas; (2) botoes sem `basis-0` encolhiam
abaixo do texto -- "CALCULADORA"/"MATCHUPS" colidiam e "POS-FLOP" quebrava; (3)
classe arbitraria interpolada `md:[flex-grow:${n}]` nunca era detectada pelo
scanner do Tailwind (classe montada em runtime nao existe no CSS gerado).
Correcao: divisor fora dos grupos proporcionais (`Fragment` com irmaos),
`flexGrow` inline proporcional ao numero de abas (1:4:2), `basis-0` estatico,
botoes iguais com conteudo centrado, rotulo visivel so em `lg+` (nome acessivel
completo preservado no `aria-label`, incluindo "comece aqui" da primeira aba) e
alvo minimo 44x44 no mobile. Larguras medidas: 198-203px iguais em 1920,
152-157px em 1280, 44px em 390.

## Achados da auditoria integral e correcoes

- **Breadcrumb** (`ContentPageHeader`): titulo truncado com `...` em 390px
  ("AULAS ...") e ate no desktop do Canonico. Removido o `truncate`; o miolo
  (categoria) oculta abaixo de `sm` e o titulo quebra de linha se preciso --
  nenhum rotulo truncado.
- **Metadata** (`layout.tsx`): tres titulos-marca variantes no mesmo layout
  (achado original do M17) harmonizados; descricao twitter sem a alegacao
  "Inteligencia Quantum" (paridade com a meta description).
- **Dashboard**: card "Laboratorio Quantico (EV)" e subtitulo "Painel quantico"
  harmonizados para a nomenclatura do destino ("Laboratorio de Telemetria (EV)")
  -- residuo que o envelope do M17 declarou removido e nao estava.
- **Permissions-Policy** (`next.config.js`): `interest-cohort` removido --
  feature extinta nos Chromium atuais, gerava o warning que alimentava o badge
  "1 Issue" do devtools (causa raiz de 4.623 pixels de diff deterministico no
  snapshot do hero). O spec desktop da home ganhou a mesma remocao do
  `nextjs-portal` que ja estabilizava o mobile.

## O que a auditoria confirmou sem defeito

Home, biblioteca, aulas, canonico (heatmap simetrico), quem-sou e login
coerentes nos dois viewports; templo redireciona ao login (M13b) nos dois.
Vazios aparentes nas capturas full-page da home sao o reveal por
IntersectionObserver fora da viewport de captura -- os goldens com scroll passam
e e o comportamento real ao rolar.
