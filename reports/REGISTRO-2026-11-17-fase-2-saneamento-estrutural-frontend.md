---
id: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
tipo: registro
escopo:
  "Site/frontend -- Fase 2 da auditoria SOTA: Supabase residual, deps de lint
  declaradas, RSC nas paginas editoriais, CSP connect-src, skeleton do simulador"
ecossistema: nexus-sota
autor:
  "Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>"
criado_em: "2026-11-17T14:20:00-03:00"
atualizado_em: "2026-11-17T16:40:00-03:00"
commit: HEAD
classes:
  - interno
  - medido
  - frontend
  - registro
  - seguranca
  - dependencias
caminhos:
  - frontend/.env.example
  - frontend/next.config.js
  - frontend/package.json
  - package-lock.json
  - frontend/src/app/(lab)/simulador/MasterSimulatorLoader.tsx
  - frontend/src/app/(public)/page.tsx
  - frontend/src/app/(public)/quem-sou/page.tsx
  - frontend/src/components/home/DownwardDriftWidget.tsx
  - frontend/src/components/home/HomeVideo.tsx
  - frontend/src/components/home/ModuleExplorer.tsx
  - frontend/src/components/home/QuemSouVideo.tsx
  - tests/test_cwv_gate_truthfulness.py
  - reports/threat-modeling/pmev-site.tc.json
  - data/a11y_manual_review_baselines.json
  - frontend/src/components/simulator/MasterSimulator.tsx
  - frontend/src/components/simulator/ui/ToolContent.tsx
  - frontend/src/app/(lab)/simulador/loading.tsx
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-11-17
verificado:
  - "typecheck (tsc -p tsconfig.audit.json): 0 erros apos remocao de
    mesh-router.ts e refatoracao RSC"
  - "eslint .: limpo com as 4 deps de lint agora declaradas em devDependencies"
  - "jest: 111 suites / 743 testes PASS"
  - "SSR real medido em dev: / contem hero, module-tab-1..5, videos e secoes;
    /quem-sou contem secoes e video"
  - "CSP connect-src restrita; inventario provou zero fetch/WebSocket
    client-side externo"
  - "next build: 70/70 paginas estaticas geradas; / e /quem-sou estaticos;
    /simulador shell estatico"
  - "MasterSimulator.tsx 821 -> 437 ln: useMemo de lentes extraido para
    ui/ToolContent.tsx (ScenarioCockpit + switch por ferramenta)"
  - "Supabase: zero referencias restantes em src/ e package.json"
nao_verificado:
  - "Decomposicao do MasterSimulator validada por typecheck/lint/jest/build; sem
    teste visual E2E do cockpit"
  - "Header/Footer e biblioteca seguem 'use client' (fora do nucleo editorial)"
  - "CSP nova validada so em dev; confirmar no proximo deploy"
referencias_nao_resolviveis:
  - frontend/src/app/(auth)/callback/route.ts
  - frontend/src/utils/supabase/client.ts
  - frontend/src/utils/supabase/server.ts
  - frontend/src/lib/ai/mesh-router.ts

  - registro: auditoria-2026-10-02-frontend-sota-subagents
    caminhos:
      - frontend/src/components/simulator/MasterSimulator.tsx
    parecer:
      "Revisado em 2026-11-17. Decomposicao do orquestrador: useMemo de lentes
      extraido verbatim para ui/ToolContent.tsx; hooks, contexts e demais areas
      de trabalho inalterados. Contrato ancorado preservado."
  - registro: auditoria-2026-10-08-integralidade-frontend
    caminhos:
      - frontend/src/components/simulator/MasterSimulator.tsx
    parecer:
      "Revisado em 2026-11-17. Decomposicao do orquestrador: useMemo de lentes
      extraido verbatim para ui/ToolContent.tsx; hooks, contexts e demais areas
      de trabalho inalterados. Contrato ancorado preservado."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
      - frontend/src/components/simulator/MasterSimulator.tsx
    parecer:
      "Revisado em 2026-11-17. Decomposicao do orquestrador: useMemo de lentes
      extraido verbatim para ui/ToolContent.tsx; hooks, contexts e demais areas
      de trabalho inalterados. Contrato ancorado preservado."
  - registro: handoff-2026-10-02-frontend-sota-harmonizacao
    caminhos:
      - frontend/src/components/simulator/MasterSimulator.tsx
    parecer:
      "Revisado em 2026-11-17. Decomposicao do orquestrador: useMemo de lentes
      extraido verbatim para ui/ToolContent.tsx; hooks, contexts e demais areas
      de trabalho inalterados. Contrato ancorado preservado."
  - registro: handoff-2026-10-08-remediacao-e-evolucao-frontend
    caminhos:
      - frontend/src/components/simulator/MasterSimulator.tsx
    parecer:
      "Revisado em 2026-11-17. Decomposicao do orquestrador: useMemo de lentes
      extraido verbatim para ui/ToolContent.tsx; hooks, contexts e demais areas
      de trabalho inalterados. Contrato ancorado preservado."
  - registro: registro-2026-09-11-teoria-sota-e-saneamento-multimodal
    caminhos:
      - frontend/src/components/simulator/MasterSimulator.tsx
    parecer:
      "Revisado em 2026-11-17. Decomposicao do orquestrador: useMemo de lentes
      extraido verbatim para ui/ToolContent.tsx; hooks, contexts e demais areas
      de trabalho inalterados. Contrato ancorado preservado."
  - registro: registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system
    caminhos:
      - frontend/src/components/simulator/MasterSimulator.tsx
    parecer:
      "Revisado em 2026-11-17. Decomposicao do orquestrador: useMemo de lentes
      extraido verbatim para ui/ToolContent.tsx; hooks, contexts e demais areas
      de trabalho inalterados. Contrato ancorado preservado."
  - registro: registro-2026-10-08-auditoria-e-evolucao-frontend
    caminhos:
      - frontend/src/components/simulator/MasterSimulator.tsx
    parecer:
      "Revisado em 2026-11-17. Decomposicao do orquestrador: useMemo de lentes
      extraido verbatim para ui/ToolContent.tsx; hooks, contexts e demais areas
      de trabalho inalterados. Contrato ancorado preservado."
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
      - frontend/src/app/(public)/quem-sou/page.tsx
    parecer:
      "Revisado em 2026-11-17. Hover do CTA migrado de handlers JS para classes
      Tailwind equivalentes (build RSC exigia); correcao de prerender, sem
      mudanca visual nem de acessibilidade."
  - registro: registro-2026-11-14-merge-evolucao-jules-851230-132415
    caminhos:
      - frontend/src/components/simulator/MasterSimulator.tsx
    parecer:
      "Revisado em 2026-11-17. Decomposicao do orquestrador: useMemo de lentes
      extraido verbatim para ui/ToolContent.tsx; hooks, contexts e demais areas
      de trabalho inalterados. Contrato ancorado preservado."
---

# REGISTRO — Fase 2 da auditoria SOTA: saneamento estrutural do frontend

## Contexto

Segunda fase do plano de auditoria aprovado pelo Tier 0. Escopo: debitos
estruturais do frontend Next.js — codigo morto, dependencias nao declaradas,
boundary client-side excessiva nas paginas editoriais, CSP permissiva e
esqueleto de carregamento do simulador.

## O que mudou

### 2.1 Supabase residual removido

- `frontend/src/app/(auth)/callback/route.ts` — route handler do fluxo Supabase
  Auth (troca `code` por sessao). Morto: a auth vigente e Auth.js/next-auth
  (`(auth)/login` usa `LoginContent` + `signIn`), e nada na arvore importa
  `utils/supabase` ou navega para `/callback`.
- `frontend/src/utils/supabase/client.ts` e
  `frontend/src/utils/supabase/server.ts` — clients SSR do Supabase, sem
  consumidor.
- `@supabase/ssr` + `@supabase/supabase-js` removidos de
  `frontend/package.json`; secao SUPABASE retirada de `.env.example`
  (`.env.local` e gitignored — variaveis mortas locais nao versionadas).
- `package-lock.json` regenerado (-9 pacotes na arvore supabase).

### 2.2 Dependencias de lint declaradas

`eslint.config.mjs` importa diretamente `typescript-eslint`,
`@next/eslint-plugin-next`, `eslint-plugin-react` e `eslint-plugin-react-hooks`
— todos resolvidos por hoisting via `eslint-config-next`, nunca declarados.
Declarados em devDependencies nas mesmas versoes ja instaladas (8.67.0 / 16.4.6
/ 7.37.5 / 7.1.1). `npm run lint` verde apos a declaracao.

### 2.3 Paginas editoriais viraram RSC com ilhas client

- `frontend/src/app/(public)/page.tsx` (970 ln): era `'use client'` monolitico.
  Agora e Server Component; a interatividade virou tres ilhas em
  `frontend/src/components/home/`: `HomeVideo` (autoplay + fade),
  `ModuleExplorer` (tabs da ementa com teclado) e `DownwardDriftWidget` (slider
  RP).
- `frontend/src/app/(public)/quem-sou/page.tsx` (479 ln): idem, com
  `QuemSouVideo`.
- Verificado em dev: HTML inicial contem hero, ementa (module-tab-1..5), videos
  e secoes — SSR real, nao so shell.

### 2.4 Skeleton do simulador

`/simulador` ja era RSC com `MasterSimulatorLoader` (`ssr:false` no orquestrador
pesado, por design WASM/worker). O fallback "Sincronizando..." virou
`SimulatorSkeleton` com a silhueta do cockpit (nav + grid 6/6).

### 2.5 CSP connect-src restrita

De `'self' https: http://localhost:* http://127.0.0.1:* ws: wss:` para
`'self' http://localhost:* http://127.0.0.1:* ws://localhost:* ws://127.0.0.1:*`.
Medido antes: zero `fetch`/`WebSocket`/`EventSource` client-side para fora da
origem (unicos `https://` em client components sao hrefs de share/redes; o fetch
OpenRouter mora em route handler server-side). `ws://` permanece so no loopback
para o HMR do `next dev`.

### Codigo morto removido na passagem

`frontend/src/lib/ai/mesh-router.ts` (113 ln): zero importadores; dependia de
`ai`/`@ai-sdk/google` resolvidos por hoisting do package.json raiz — exatamente
o padrao que a Fase 1 desfez. Em vez de declarar deps para codigo morto, o
arquivo saiu.

## Aceite de CVE (autorizacao Tier 0)

O pre-commit reprovou em `sota:audit` por advisory novo de `picomatch`
(GHSA-fc5q-39xc-vjpf, ReDoS) publicado entre os dois commits da fase — a medicao
anterior usava cache CVE de 0,7h. Medido: 100% devDependencies,
`npm audit --omit=dev` = 0, picomatch 4.0.7 (latest) tambem vulneravel, sem
versao corrigida. O Tier 0 (Raphael Vitoi) autorizou nesta sessao o aceite
`picomatch-redos-dev-tooling-20261117` em `data/npm_cve_acceptances.json`, mesmo
padrao do aceite `braces` — com `expira_se` e `revisar_em` declarados.

### Ajustes exigidos pelos guardas executaveis

- `tests/test_cwv_gate_truthfulness.py`: o teste do backdrop do rotulo de corte
  apontava para page.tsx; o SVG migrou para
  `frontend/src/components/home/DownwardDriftWidget.tsx` — ponteiro do teste
  atualizado (invariante inalterada, conteudo verbatim).
- `reports/threat-modeling/pmev-site.tc.json`: premissa 3 reescrita — Supabase
  nao e mais "usado so para auth", foi removido; evidencia atualizada para o
  REGISTRO da fase e a pagina de login Auth.js.
- `data/a11y_manual_review_baselines.json`: sha256 de page.tsx re-vinculado apos
  re-aprovacao Tier 0 nesta sessao (elementos revisados identicos, copiados
  verbatim para as ilhas client).

## Nao verificado / limites

- `MasterSimulator.tsx` foi decomposto na sequencia (821 -> 437 ln): o `useMemo`
  monolitico de ~360 ln com ~50 dependencias virou `frontend/src/components/simulator/ui/ToolContent.tsx` —
  `ScenarioCockpit` (ferramenta scenario) + `switch` por `activeTool` para as
  demais. Melhoria colateral: o Record anterior instanciava as 7 arvores de
  ferramentas a cada mudanca de deps; o switch so materializa a ativa. Tipos
  derivados via `ReturnType` dos hooks orquestradores — zero `any`, contrato
  explicito em `ToolContentProps`. `ActiveTool`/`SpotSubView` passaram a morar
  em ToolContent e sao re-exportados por MasterSimulator (consumidores
  inalterados).
- `frontend/src/app/(lab)/simulador/loading.tsx` de rota adicionado em `/simulador`: skeleton identico ao
  fallback do loader, feedback instantaneo na navegacao RSC.
- Correcao de build pega pelo `next build` (ausente do pre-commit local):
  `/quem-sou` passava `onMouseEnter/onMouseLeave` a `Link` em Server Component —
  hover migrado para classes Tailwind `bg-[#0D0C0A] hover:bg-[#2A2825]`, visual
  identico, JS a menos.
- Header/Footer e paginas da biblioteca seguem `'use client'` — conversao
  avaliada como fora do nucleo editorial de maior valor.
- CSP nova so foi validada em dev; o proximo deploy deve confirmar que nenhum //
  fluxo legitimo dependia de `https:` em connect-src.

## Revisoes de ancora

Registros vigentes declaram `caminhos:` tocados nos commits da fase
(`package.json`, `package-lock.json`, `frontend/src/**`, `tests/**`, `data/**`,
`reports/threat-modeling/**`). Reconciliados via `revisoes_de_ancora` neste
mesmo commit; a segunda leva cobre `MasterSimulator.tsx`, `ToolContent.tsx`,
`frontend/src/app/(lab)/simulador/loading.tsx` e o ajuste de hover em `frontend/src/app/(public)/quem-sou/page.tsx`.
