---
title: "O5 — Fusões piggyback no frontend (Goldfish)"
tipo: design
status: implemented (2026-12-07; gates no relatório Goldfish §9, execução O5)
owner: site-governance
updated_at: 2026-12-07
id: design-2026-12-07-frontend-o5-piggyback
escopo:
  Site -- fusoes piggyback do frontend (botao unico, piso tatitil,
  acento-superficie, claims, microcopy)
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07"
verificado:
  - build exit 0, Jest dos escopos tocados 18/18 e axe qualitySmoke 8/8
  - CWV exit 0 sem regressao (LCP 179,1ms, CLS 0,00013)
  - grep zero para classes de botao aposentadas em src/
nao_verificado:
  - M10/M11 home, M13 exposicao do Templo, M14/M15 navegacao completa (adiados
    com motivo)
  - M21 headings de dashboards/paineis e M22 matriz responsiva (O6)
source:
  reports/reviews/goldfish_review_20261207.md (Fase 4, Onda O5) +
  reports/PENDENCIAS-FRONTEND-GOLDFISH-20261207.md
---

# O5 — Fusões piggyback (só onde o código já foi aberto)

Regra da onda (Fase 4): ponto cirúrgico no primitivo tocado, **nenhum sweep
visual isolado**. O que não passa nesse filtro fica adiado com motivo, não
esquecido.

## Decisões

- **D1 — Sistema de botão único: `SotaButton`.** `primary` alinha ao indigo
  normativo do DESIGN (superfície `accent-indigo-surface` + branco, hover
  escurece via `*-surface-active`); `gold` permanece como variante de destaque
  opt-in. Deletados `.btn-primary` (1 uso migrado) e `.btn-gold` (0 usos) do
  `globals.css`; `DESIGN.md` §Buttons reescrito para o sistema de componente.
  `danger` sai de `bg-rose-600` avulso para tokens `accent-rose-surface`;
  removidos `hover:text-text-bright` sobre superfícies (4,456:1, abaixo do piso)
  e o shimmer decorativo permanente.
- **D2 — Piso tátil-tipográfico nos primitivos abertos:** alvos ≥44px
  (`SotaButton sm`, links desktop do Header, links do drawer, fechar do drawer,
  pills do hub, abas do simulador) e eliminação da microtipografia <0,65rem nos
  mesmos primitivos (tagline do Header, legal do Footer, labels de navegação).
- **D3 — Acento não é superfície nos pontos abertos:** `ArticleVoiceNarration`
  troca `bg-accent-amber`/`bg-accent-indigo` puros + hover que clareia por pares
  `*-surface`/`*-surface-active` com texto branco.
- **D4 — Labels de navegação de laboratório alinhados ao Header**
  (`Simulador Mestre`, `Distorções ICM`, `Laboratório GTO / CFR`,
  `Laboratório Canônico`, `Quiz de Estratégia`) no `SotaHubNavbar` — mesma
  string nos dois lugares, sem criar uma terceira fonte.
- **D5 — Header (desktop):** indicador de ativo em **todos** os itens (hoje só
  nos sem submenu — ativo comunicava só por cor); removidos
  `aria-haspopup`/`aria-expanded` do `Link` (não é disclosure; o painel segue
  hover/focus-within, padrão completo fica adiado abaixo).
- **D6 — Loading nomeado:** `LoadingFallback(label?)` com `role="status"`; cada
  `Suspense` do `ToolContent` nomeia o recurso (calculadora, matchups, radar,
  perspectiva, pós-flop, CFR, quiz, cockpit). Wrappers dos painéis passam à
  variante tonal `.sota-card` (sem blur empilhado); `GlassPanel` só levanta no
  hover quando `data-interactive`.
- **D7 — Claims falsas de mecanismo corrigidas, branding preservado:** sai
  "cálculo quântico de equidade" (home) e "fundamentos absolutos"/"em tempo
  real" sem medida (`MasterSimulator`); `aria-label` da seção de telemetria =
  título visível; aba "Quantum PM" → "Perspectiva PM" (jargão indefinido; teste
  atualizado). Branding metafórico "Quantum" restante (labels de telemetria,
  tagline) é identidade de produto do autor — adiado como decisão dele, não
  renomeado em massa.
- **D8 — Home: lastro visível sem reescrever a tese.** Abaixo do subtítulo,
  linha de leitura relacionada (`Geometria do Risco`) + glossário
  (`/aulas/conceitos-icm`). Os números do autor permanecem; o link dá o caminho
  de verificação.
- **D9 — Microcopy de erro/404 acionável** (`error.tsx`/`not-found.tsx`, abertos
  na O2): linguagem plana, ação nomeada, ícone decorativo com `aria-hidden`.
- **D10 — `scroll-behavior` respeita `prefers-reduced-motion`** (regra global no
  bloco reduzido existente). Scrollbar global oculta: **adiada** (mudança visual
  ampla, pede decisão de design própria).

## Adiados com motivo (não executados nesta onda)

| Item                                               | Motivo                                                                   |
| :------------------------------------------------- | :----------------------------------------------------------------------- |
| M8 glass aninhado em `DashboardSOTA`/painéis       | arquivo não aberto; medição visual própria                               |
| M10 tokens/layout da home, M11 vídeo autoplay      | redesenho de superfície (decisão de design/produto), não fusão piggyback |
| M13 Templo público × operação interna              | decisão Tier 0 do autor (expor/proteger), glossário sozinho é cosmético  |
| M14 agrupamento/onboarding das 7 abas              | decisão de desenho de interação                                          |
| M15 disclosure completo do submenu (foco ao abrir) | reestruturação do padrão de navegação desktop                            |
| M16 scrollbar global visível                       | decisão visual ampla                                                     |
| M17 demais claims/branding "Quantum"               | identidade de produto do autor                                           |
| M21 salto H1→H3 em dashboards/painéis              | headings de conteúdo/componentes fora do template de artigo              |
| M22 matriz responsiva/gates                        | O6                                                                       |

## Critérios de saída / gates

1. Paridade verde (nenhuma rota muda); build exit 0.
2. Jest dos escopos tocados verde (navegação do simulador com o novo label,
   login, suítes de conteúdo).
3. Axe `test:quality` 8/8 e CWV da home sem regressão vs O4 (Header mudou altura
   de alvos).
4. Grep: zero `.btn-primary`/`.btn-gold` em `src/` e no DESIGN; zero
   `bg-accent-amber`/`bg-rose-600` nos primitivos abertos.
