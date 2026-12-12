---
title: "O2 — Shell por segmento no frontend (Goldfish)"
tipo: design
status: implemented (2026-12-07; gates no relatório Goldfish §9, execução O2)
owner: site-governance
updated_at: 2026-12-07
id: design-2026-12-07-frontend-o2-shell-segments
escopo:
  Site -- shell por segmento do frontend (raiz minima, layouts por grupo, sync
  so no lab, superficie por contexto)
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07"
verificado:
  - build exit 0 e axe 8/8 no escopo da onda
  - Jest de navegacao/sincronia 17/17
  - CWV exit 0 (LCP mediano 203,4ms)
nao_verificado:
  - axe em hover/foco (fechado na O6)
  - budget de bundle por rota (fechado na O6)
source:
  reports/reviews/goldfish_review_20261207.md (Fase 4, Onda O2) +
  reports/PENDENCIAS-FRONTEND-GOLDFISH-20261207.md
---

# O2 — Shell por segmento

## Problema-raiz (Fase 4)

A fronteira de superfície está resolvida na raiz e remendada por segmento: o
layout raiz crava `data-surface="laboratory"`, embrulha **todas** as rotas em
`AuthProvider + SotaGlobalSyncProvider + Header/Footer + SotaBackground`; cada
superfície depois remenda com ternários de pathname (`lib/surface.ts`)
espalhados por Header/Footer/Background, um `<div class="light-page">` editorial
dentro do shell escuro, e o hack `body:has(.simulator-immersive)` para o header
compacto.

Evidência medida na inspeção (2026-12-07):

- Consumidores reais de `useSotaSync`: só componentes de `simulator/**` e
  `templo/gemma` — todos sob `(lab)`. Nenhum consumidor em
  `(public)/(user)/(auth)`.
- Superfície clara = somente `/` e `/quem-sou` (`surface.ts`); o grupo
  `(public)` é misto (editorial claro × cockpit escuro em aulas/biblioteca).
- Header consome sessão (`useSession`) e sonda `/api/v1/gemma` só com sessão:
  `AuthProvider` e Header são um par inseparável.
- Dois layouts de artigo em `(public)` injetam `SotaHubNavbar` (consome o sync):
  sem o provider na raiz, quebram fora do `(lab)` — são anomalia a remover.
- `not-found.tsx`/`error.tsx` (raiz) relyavam no chrome do layout raiz.

## Decisões

- **D1 — Auth desce por segmento, junto com o Header (padrão-ouro, delegado pelo
  humano).** Cada layout de grupo monta `AuthProvider > SiteShell`. O
  `SessionProvider` monta uma vez por navegação de segmento; não há estado de
  sessão cross-segmento a preservar manualmente.
- **D2 — Sync só no `(lab)`, com exceção de embed medida no build.** O provider
  sai da raiz e entra no `SiteShell` do `(lab)` (cobre simulador, quiz e
  templo/gemma). Cinco páginas públicas embutem labs que consomem o sync
  (`aulas/icm-pos-flop`,
  `biblioteca/{voce-aprende-poker-errado,estado-da-arte,risco-de-ressurreicao,downward-drift-sota}`):
  nesses artigos o provider mora no layout do próprio artigo — escopo mínimo do
  embed, sem voltar à raiz. Todas as demais páginas editoriais ficam sem o
  provider e seu JS.
- **D3 — Superfície vira contexto estático de segmento**, não pathname no
  chrome: `SurfaceContext` (`editorial | cockpit`, default `cockpit`) provido
  pelo `SiteShell`. Header/Footer/SotaBackground consomem `useSurface()`; a
  única leitura de pathname para _superfície_ passa a viver no shell do
  `(public)` (`surface="auto"`, misto por construção) — removendo os ternários
  dos três componentes. Leituras legítimas de pathname (link ativo, progresso de
  leitura, header compacto do simulador) permanecem onde estão.
- **D4 — Simulador com layout único.** Novo `(lab)/simulador/layout.tsx` monta
  `SotaHubNavbar` uma vez; as três subpáginas param de injetá-lo e o master
  aposenta o `LabPill` inline (mesmos destinos/labels do hub, barra de física
  unificada). O `body:has(.simulator-immersive)` aposenta-se em favor de regra
  escopada
  `.simulator-immersive { margin-top: calc(var(--simulator-header-height) - var(--header-height)) }`.
- **D5 — Raiz mínima.** `src/app/layout.tsx` fica com html/body, fontes
  operacionais, metadata, `JsonLd` e `children`. O
  `<main class="pt-(--header-height)">` migra para o `SiteShell` (um por
  segmento). `not-found.tsx` e `error.tsx` (nível raiz, fora dos layouts de
  segmento) montam `AuthProvider + SiteShell` explicitamente para não perder
  chrome/bg.
- **D6 — Remover `SotaHubNavbar` dos layouts de artigo** (`icm-masterclass`,
  `voce-aprende-poker-errado`): navbar de laboratório dentro de artigo público é
  a anomalia; com o sync restrito ao `(lab)`, esses layouts voltam a envolver só
  o conteúdo.

## Matriz resultante

| Segmento                   | Auth            | Sync    | Superfície                                               | Chrome                                               |
| :------------------------- | :-------------- | :------ | :------------------------------------------------------- | :--------------------------------------------------- |
| `(public)`                 | sim             | não     | `auto` (editorial em `/`, `/quem-sou`; cockpit no resto) | Header/Footer/Background/ScrollToTop via `SiteShell` |
| `(lab)`                    | sim             | **sim** | cockpit                                                  | idem                                                 |
| `(user)`                   | sim             | não     | cockpit                                                  | idem                                                 |
| `(auth)`                   | sim             | não     | cockpit                                                  | idem                                                 |
| raiz (`not-found`/`error`) | sim (explícito) | não     | cockpit (explícito)                                      | via `SiteShell`                                      |

## Fronteira (Target Lock)

- Criar: `components/ui/layout/SurfaceContext.tsx`,
  `components/ui/layout/SiteShell.tsx`, `src/app/(lab)/layout.tsx`,
  `src/app/(user)/layout.tsx`, `src/app/(auth)/layout.tsx`,
  `src/app/(lab)/simulador/layout.tsx`.
- Modificar: `src/app/layout.tsx`, `src/app/(public)/layout.tsx`,
  `(lab)/simulador/{page,distorcoes/page,gto-cfr/page,canonico/page}.tsx`,
  `(public)/aulas/icm-masterclass/layout.tsx`,
  `(public)/biblioteca/voce-aprende-poker-errado/layout.tsx`, `Header.tsx`,
  `Footer.tsx`, `SotaBackground.tsx` (só a fonte do booleano de superfície),
  `src/app/globals.css` (regra `:has`), `src/lib/surface.ts` (comentário),
  `not-found.tsx`, `error.tsx`.
- Proibido nesta onda: valores de token, engine/hooks do simulador,
  `proxy.ts`/`auth.ts`, qualquer `route.ts`, páginas de conteúdo além das listas
  acima.

## Critérios de saída / gates

1. `npm run check:routes` verde (URLs inalteradas).
2. `next build` exit 0; artefatos `.next/static` comparados à baseline O1 (JS
   13.060,1 KB).
3. `npm run test:quality` (axe) 8/8 no escopo coberto, como na O1.
4. CWV gate contra build de produção (home) sem regressão vs baseline O1.
5. Suites Jest de navegação/sync afetadas verdes, se existirem no escopo tocado.
6. Zero leitura de pathname para superfície em Header/Footer/SotaBackground
   (grep).

## Rollback

Reverter a onda inteira (diff cirúrgico por arquivo, sem migração de dados). Sem
alteração de contrato de API, schema ou URL.
