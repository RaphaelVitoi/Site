---
title: "O6 — Enforcement no frontend (Goldfish)"
tipo: design
status: implemented (2026-12-07; gates no relatório Goldfish §9, execução O6)
owner: site-governance
updated_at: 2026-12-07
id: design-2026-12-07-frontend-o6-enforcement
escopo:
  Site -- enforcement do frontend (CSP com nonce hibrida, budget de bundle, axe
  hover/foco, matriz visual, scrollbar escopada)
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07"
verificado:
  - smoke CSP -- nonce real nas rotas dinamicas e politica unica sem interseccao
  - budget de bundle verde nos dois bundlers (check-bundle-budget.mjs)
  - axe 16/16 com repouso, hover e foco; visual desktop 5/5 + mobile 3/3
nao_verificado:
  - First Load JS por rota do Next (budget mede pelas tags do HTML
    pre-renderizado)
  - INP/TBT laboratoriais (aviso de cobertura do cwv_gate)
  - semantica wasm-unsafe-eval validada apenas pelo fallback funcional do pool
source:
  reports/reviews/goldfish_review_20261207.md (Fase 4, Onda O6) + baseline O1
  (§9)
---

# O6 — Enforcement

Baseline herdada da O1: build verde; artefatos JS 13.060,1 KB (webpack); axe
repouso 8/8 em `/` e `/simulador`; CWV home LCP ~180–200ms. Esta onda transforma
medidas pontuais em **gates repetíveis**.

## Decisões

- **D1 — CSP única no proxy, híbrida por tipo de rota (fecha, nunca abre).** O
  `proxy.ts` (matcher expandido, padrões de operador mantidos) é o único emissor
  da CSP — duas políticas somadas se intersectam e quebram o Next. Nonce
  (`btoa(crypto.randomUUID())`) **só nas rotas renderizadas por requisição**
  (`[slug]` dinâmicos e `/dashboard`), decidido por `isDynamicRoute` a partir do
  catálogo editorial: nas pré-renderizadas (○) o HTML é assado no build e o Next
  emite `nonce:"$undefined"` (medido) — para elas vale `'unsafe-inline'` (status
  quo), nunca as duas políticas ao mesmo tempo. `object-src` → `'none'`;
  `img-src` restrito a `'self' data: blob:` + `lh3.googleusercontent.com` +
  `cdn.discordapp.com` (hosts medidos). `JsonLd` fica sem nonce deliberadamente:
  ler `headers()` no layout raiz dinamiza todas as rotas estáticas (medido no
  build: ○→ƒ), e o bloco `application/ld+json` não é executável. Verificação
  empírica: nonce presente no HTML da rota dinâmica + suíte de qualidade verde.
- **D2 — Budget de bundle por rota dourada.** `frontend/bundle-budget.json` +
  `scripts/check-bundle-budget.mjs` (`npm run check:bundle`, após qualquer build
  — o manifesto do Next 16 não mapeia rota→chunks em nenhum bundler, medido na
  onda). Tamanho por rota = tags `<script src>` do HTML pré-renderizado da rota,
  somados sem duplicar; tetos = medido × 1,10 arredondado, gerados com `--write`
  e revisados aqui. Rotas douradas: `/` e `/biblioteca` e
  `/biblioteca/paradoxo-valuation` (editorial), `/simulador` (lab, teto próprio
  maior), `/login` (auth). Guarda adicional de total JS em `.next/static`.
- **D3 — Axe cobre repouso, hover e foco.** `qualitySmoke` ganha `/biblioteca` e
  `/login` em repouso (desktop+mobile, pela matriz existente), hover no CTA da
  home + axe, e foco por teclado no Header da home + axe + anel de foco
  computado. O globo continua WCAG 2/2.1/2.2 A/AA como hoje.
- **D4 — Matriz visual mobile separada.** Novo
  `playwright.visual.mobile.config.ts` (390×844, touch) +
  `tests/visual-mobile/routes.spec.ts` (`/biblioteca`, `/login`, hero mobile) —
  sem tocar o template de snapshot do desktop. Baselines desktop existentes
  serão regenerados na onda (estão velhas desde O2/O5) e devem ser revisados no
  commit.
- **D5 — Scrollbar visível só onde há rolagem de conteúdo.** Classe utilitária
  `.scroll-visible` (fino, mesmo tom do `files-hub`) aplicada aos containers
  roláveis conhecidos: trilho de abas do simulador, trilho de ferramentas,
  trilho do dashboard, lista do `TheoryPanel`, drawer mobile do Header e blocos
  de código/tabelas do `SotaMarkdown` via classe nos componentes roláveis
  abertos. A pagina continua sem scrollbar customizada (comportamento nativo do
  SO volta fora do escopo global oculto atual apenas nesses containers).
- **D6 — Sem runtime novo, sem dependência nova.** Nonce usa `crypto` da borda;
  budget usa manifesto do build; nada de analyzer permanente (decisão O1
  mantida).

## Critérios de saída / gates

1. Paridade verde; build (Turbopack e webpack) exit 0.
2. Smoke CSP: HTML da home com `nonce=` nas tags do Next, zero erro de CSP que
   quebre hidratação (suíte de qualidade verde é a prova), `object-src 'none'` e
   `img-src` restrito nos headers servidos.
3. `check:bundle` verde sobre o build webpack (orçamentos publicados em
   `bundle-budget.json`).
4. `test:quality` verde incluindo os casos novos de hover/foco e rotas
   `/biblioteca`/`/login`; visual desktop+mobile verde após regeneração
   documentada.
5. CWV da home sem recessão vs O5 (LCP 179,1ms / CLS 0,00013).
6. Jest dos escopos tocados verde (navegação/conteúdo/login).
