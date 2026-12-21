---
id: registro-2026-12-07-pendencias-goldfish-m10-m15
tipo: registro
escopo:
  Site -- execucao das pendencias Goldfish executaveis (home editorial M10/M11,
  disclosure do Header M15, onboarding do simulador M14 e glossario do Templo
  M13) e triagem das pendencias da raiz, por ordem do Tier 0
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T22:43:42-03:00"
atualizado_em: "2026-12-07T22:43:42-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - frontend/src/app/(public)/page.tsx
  - frontend/src/components/home/HomeVideo.tsx
  - frontend/src/components/home/ModuleExplorer.tsx
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/components/simulator/ui/SimulatorNavigation.tsx
  - frontend/src/components/simulator/SotaHubNavbar.tsx
  - frontend/src/app/(lab)/templo/page.tsx
  - frontend/src/tests/simulator/simulatorNavigation.test.tsx
pendencias_resolvidas:
  - home-sistema-editorial
  - navegacao-disclosure
verificado:
  - npm run typecheck e npm run check:routes verdes apos todas as frentes
  - jest focado verde (simulatorNavigation com nome acessivel completo do PMev,
    navigation-and-sitemap, montecarlo, operatorProxy)
  - visual desktop e mobile regenerados e reverdes apos conferencia (home,
    artigo, simulador, login, indice)
  - axe qualitySmoke 16/16 incluindo foco de teclado no header e hover de CTA
nao_verificado:
  - decisao de exposicao do Templo (M13, metade decisoria) — opcoes na secao
    propria; pendencia permanece aberta estreitada
  - suite jest completa (somente alvos tocados rodaram; o pre-commit cobre o
    restante no commit)
  - pendencias da raiz em feudos de outros condutores (triagem abaixo; execucao
    e dos donos nativos)
---

# REGISTRO 2026-12-07 — Pendências Goldfish executadas (M10/M11, M14, M15) e triagem completa

Ordem do Tier 0: ver as pendências e resolver o que for resolvível. Inventário
medido: 3 pendências Goldfish no Site (frontmatter) + 10 abertas em
`pendencias/<condutor>/` na raiz (índice lido integralmente).

## Executado (Site)

| pendência                                           | execução                                                                                                                                                                                                                                                                                                                    |
| :-------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `home-sistema-editorial` (M10)                      | Hex arbitrários migrados aos tokens light do sistema (139+19 ocorrências viraram classes `light-*` e `var(--color-light-*)` em SVG); `Section`/`Rule` na régua única `.sota-container`; comentário de paleta reescrito em termos dos tokens                                                                                 |
| `home-sistema-editorial` (M11)                      | `HomeVideo` via `next/dynamic` no importador; sem `autoPlay` e sem `play()` duplo — play único por IntersectionObserver (threshold 0.35), desligado sob `prefers-reduced-motion` ou Save-Data, `preload="metadata"`                                                                                                         |
| `navegando-disclosure` (M15)                        | Fonte única de visibilidade (estado React; removidos `group-hover/focus-within`); `aria-haspopup`/`aria-expanded` sincronizados no trigger; Enter/Espaço/seta abrem **e movem o foco** ao primeiro item; Escape fecha e devolve o foco ao trigger; mouse/foco abrem, sair fecha só sem foco dentro; chevron atado ao estado |
| `navegando-disclosure` (M14)                        | Abas do simulador agrupadas (Monte · comece aqui / Análise / Avançado) com `role=group` rotulados; PMev com nome acessível completo (“PMev — Perspectiva Matemática”, teste atualizado); hub marca “(comece aqui)” no Simulador Mestre                                                                                      |
| `templo-exposicao-publica` (M13, metade executável) | Seção Glossário dos módulos na página do Templo definindo Panóptico, Oráculo, Laya S1, Mente Coletiva, Cascata S1, Telemetria (AGN) e Documentos; URL crua removida dos cards                                                                                                                                               |

## Não executado por desenho

- **M13 (decisão de exposição):** permanece aberta e estreitada. Opções para o
  Tier 0: (a) manter público com o glossário (estado atual); (b) proteger
  `templo/*` atrás da autenticação existente, deixando só o hub-legível; (c)
  separar telemetria/operação (dashboard) do hub público de documentação. O
  glossário vale nas três.
- **Raiz (10 abertas, feudos alheios §8.7):** triagem para arbitragem —
  recorrência de reescrita pelo host (`datacloud_*` ×2, `mcp_config` 12/14
  servidores, `debugmcp` ×3): a classe do defeito é a disputa de dono da verdade
  entre `sincronizar_nucleo` e a IDE; caminho estrutural é decidir escopo via
  `--decidir` por recurso ou aceitar a reaplicação monitorada, com o condutor
  nativo executando. `gdk` promovido pede reload no Antigravity; gateway fatal e
  plugins vazios são do Hermes; `MEMORY.md` com 3 autores é do plugin `icarus`;
  conectores OAuth fora do `credential_registry` são do WorkBuddy (o registro é
  SSOT do Site — inventário deles entra por eles). Nenhum arquivo de feudo
  alheio foi editado nesta operação.

## Resíduo declarado

Sombra `rgba(13,12,10,…)` residual no invólucro do vídeo da home (tinta de
sombra, não cor de superfície — fora do mapa de tokens por desenho); suite jest
completa não rodada (alvos sim; pre-commit cobre).
