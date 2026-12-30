---
title: "Mapa de Rotas do Frontend (Poker Racional)"
type: routing
status: active
owner: site-governance
updated_at: 2026-12-07
---

# Mapa de Rotas do Frontend (Poker Racional)

> **ESPELHO VERIFICADO (O1 Goldfish, 2026-12-07).** A verdade executável são o
> filesystem (frontend/src/app/**) e `frontend/src/constants/routes.ts`. Este
> arquivo é derivado deles e conferido por
> `frontend/scripts/check-routes-parity.mjs` (`npm run check:routes` em
> `frontend/`): rota física, handler de API, redirect, versão ou catálogo
> editorial (`frontend/src/lib/editorial-catalog.ts` × diretórios de
> frontend/src/app/(public)/biblioteca/*) divergente derruba o script. Não criar
> rota sem o filesystem + este mapa concordarem; não editar rotas à mão aqui sem
> tocar os dois.

## Stack

- Next.js `^16.5.3` (campo `next` em `frontend/package.json`; versão é lida do
  manifesto pelo script de paridade)
- Cada rota = pasta com `page.tsx` dentro de `frontend/src/app/`; grupos
  `(public)`, `(lab)`, `(user)`, `(auth)` não aparecem na URL
- Handlers de API = `route.ts`/`route.tsx` sob `frontend/src/app/api/`
- Inventário medido em 2026-12-30: **56 `page.tsx`** e **37 handlers de API** (a
  O4 removeu `GET /api/v1/content/[slug]`, sem consumidores; a auditoria de
  routing de 2026-12-09 arquivou `/api/og` e `/api/sota/laya` bare — ver "Rotas
  removidas")

## Rotas de página (56)

```text
/                                     Home editorial (public)
/quem-sou                             Sobre Raphael Vitoi (public)
/benchmark-pmev                       Benchmark PMev (public)
```

### Aulas — `(public)/aulas`

```text
/aulas                                Índice de aulas
/aulas/icm-masterclass                Aula: Geometria do Risco
/aulas/icm-pos-flop                   Aula: ICM pós-flop
/aulas/conceitos-icm                  Glossário formal do framework ICM
/aulas/leitura-icm                    Whitepaper ICM completo
/aulas/[slug]                         Aula dinâmica via Prisma
```

### Biblioteca — `(public)/biblioteca`

```text
/biblioteca                           Índice de artigos/ensaios
/biblioteca/[slug]                    Artigo dinâmico via Prisma
/biblioteca/enciclopedia              Enciclopédia PMev (índice)
/biblioteca/enciclopedia/[slug]       Verbete da Enciclopédia (estático)
/biblioteca/axioma-ev-fold-dinamico
/biblioteca/downward-drift-sota
/biblioteca/entendendo-o-icm-e-suas-heuristicas
/biblioteca/estado-da-arte
/biblioteca/estruturas-de-torneio
/biblioteca/exegese-da-decisao
/biblioteca/falacia-equilibrio-pedagogia
/biblioteca/fator-psi-maluquice-humana
/biblioteca/genealogia-dos-solvers-claudico-a-pluribus
/biblioteca/geometria-do-risco
/biblioteca/hermeneutica-blefe
/biblioteca/heuristica-icm-pos-flop-aula
/biblioteca/hierarquia-da-decisao
/biblioteca/icm-contra-a-mesa-real
/biblioteca/insolvencia-das-pot-odds
/biblioteca/laboratorio-chipev-vs-icmev
/biblioteca/manifesto-sota-axiomas
/biblioteca/motor-diluicao
/biblioteca/nos-de-calibragem
/biblioteca/paradoxo-valuation
/biblioteca/psicologia-high-stakes
/biblioteca/risco-de-ressurreicao
/biblioteca/smart-sniper
/biblioteca/teoria-da-perspectiva
/biblioteca/teto-equidade-river-icm
/biblioteca/toy-games
/biblioteca/validacao-smart-sniper
/biblioteca/voce-aprende-poker-errado
```

> Nota de inventário: `/biblioteca/falacia-das-pot-odds-e-perspectiva` consta de
> `frontend/src/constants/routes.ts e do índice, mas **não tem page.tsx`
> física** — resolve via `/biblioteca/[slug]` com conteúdo publicado (verificado
> na O4: publicado no banco, categoria `biblioteca`). Os 28 artigos físicos
> acima coexistem com o canal dinâmico pelo loader único da O4.

### Laboratórios — `(lab)`

```text
/simulador                            Simulador Mestre ICM
/simulador/auditor                    PMev Live Auditor (Upload HH/HRC)
/simulador/distorcoes                 Motor de Distorções ICM
/simulador/gto-cfr                    Laboratório GTO/CFR
/simulador/canonico                   Laboratório canônico
/quiz                                 Quiz e validação de conhecimento
/templo                               Hub Templo
/templo/analytics                     Analytics do Templo
/templo/gemma                         Oráculo Gemma
/templo/laya                          Laya
/templo/mente-coletiva                Mente Coletiva
/templo/s1-cascade                    Cascata S1
```

### Usuário e autenticação

```text
/dashboard                            Dashboard do usuário (user)
/dashboard/files                      Arquivos do dashboard (user)
/login                                Autenticação (auth)
```

## Rotas de API (37)

```text
/api/auth/[...nextauth]               NextAuth
/api/v1/engine-capabilities           Capacidades do motor
/api/v1/gemma                         Gemma
/api/v1/health                        Saúde da API
/api/v1/logs/frontend                 Logs do frontend
/api/v1/predictive                    Estatísticas preditivas
/api/v1/rag                           Memória cognitiva RAG
/api/v1/search                        Busca
/api/v1/telemetry                     Ingestão de telemetria
/api/v1/voice/status                  Status de voz
/api/v1/voice/tts                     Síntese de voz
/api/sota/bayesian-range              Faixas bayesianas
/api/sota/canonical                   Canônico
/api/sota/chrysalis                   Chrysalis
/api/sota/counterfactual              Contrafactual
/api/sota/icm-transitions             Transições ICM
/api/sota/key-pools                   Pools de chaves
/api/sota/laya/predict                Predição Laya
/api/sota/laya/solve                  Solução Laya
/api/sota/laya/status                 Status Laya
/api/sota/nexus-mesh                    Malha Nexus
/api/sota/pmev-heatmap                Heatmap PMev
/api/sota/pmev-pdf                    PDF PMev
/api/sota/pluribus                    Pluribus
/api/sota/s1/batch                    S1 batch
/api/sota/s1/gold                     S1 gold
/api/sota/s1/packs                    S1 packs
/api/sota/s1/probe                    S1 probe
/api/sota/timesfm-forecast            Previsão TimesFM
/api/vitoi/files/create               Arquivos (vitoi)
/api/vitoi/files/delete               Arquivos (vitoi)
/api/vitoi/files/list                 Arquivos (vitoi)
/api/vitoi/files/mkdir                Arquivos (vitoi)
/api/vitoi/files/save                 Arquivos (vitoi)
/api/vitoi/files/view                 Arquivos (vitoi)
/api/vitoi/tasks                      Tarefas (vitoi)
/api/vitoi/tasks/result               Resultado de tarefa (vitoi)
```

## Redirects (espelho de `frontend/next.config.js`)

| Origem                               | Destino                                | Permanente |
| :----------------------------------- | :------------------------------------- | :--------- |
| `/artigos/estado-da-arte`            | `/biblioteca/estado-da-arte`           | sim        |
| `/artigos/prospect-theory-icm`       | `/biblioteca/teoria-da-perspectiva`    | sim        |
| `/artigos/smart-sniper`              | `/biblioteca/smart-sniper`             | sim        |
| `/artigos/validacao-smart-sniper`    | `/biblioteca/validacao-smart-sniper`   | sim        |
| `/psicologia-hs`                     | `/biblioteca/psicologia-high-stakes`   | sim        |
| `/biblioteca/estado-da-arte-2025`    | `/biblioteca/estado-da-arte`           | sim        |
| `/biblioteca/protocolo-smart-sniper` | `/biblioteca/smart-sniper`             | sim        |
| `/biblioteca/amortizacao-de-edge`    | `/biblioteca/insolvencia-das-pot-odds` | sim        |
| `/aula-icm`                          | `/aulas/icm-masterclass`               | sim        |
| `/aula-1-2`                          | `/aulas/icm-pos-flop`                  | sim        |
| `/conceitos-icm`                     | `/aulas/conceitos-icm`                 | sim        |
| `/leitura-icm`                       | `/aulas/leitura-icm`                   | sim        |
| `/tools/simulador`                   | `/simulador`                           | sim        |

### Rotas removidas sem destino válido (histórico, sem redirect)

| Rota antiga          | Motivo                                                                                |
| :------------------- | :------------------------------------------------------------------------------------ |
| `/tools/icm`         | Componente legado arquivado, sem destino válido                                       |
| `/tools/masterclass` | Redirect órfão deletado                                                               |
| `/tools/toy-games`   | Redirect órfão deletado                                                               |
| `/api/og`            | Arquivada 2026-12-09 (zero consumidores; OG é `frontend/src/app/opengraph-image.tsx`) |
| `/api/sota/laya`     | Arquivada 2026-12-09 (bare sem consumidor; vivem `laya/predict\|solve\|status`)       |

## Regras de Routing

1. **Aulas** vivem em `/aulas/`. Não criar aulas na raiz do app.
2. **Artigos e ensaios** vivem em `/biblioteca/`.
3. **Laboratórios são rotas** sob os grupos do App Router (/simulador/_,
   `/quiz`, /templo/_) — exceção registrada; a regra anterior ("ferramentas não
   são rotas separadas") está revogada por contradizer a arquitetura real.
4. **Redirects** moram em `frontend/next.config.js` e são espelhados na tabela
   acima; o script de paridade confere os dois lados.
5. **Rotas dinâmicas** (`[slug]`): contrato único server-side em
   `frontend/src/lib/content-article.ts` (O4) — namespace por seção via
   `category` (`aulas` → `['aulas']`; `biblioteca` →
   `['biblioteca', 'artigos']`), somente publicados. Ausente ou não publicado →
   404; erro de banco propaga (error boundary) e nunca é rotulado como slug
   inexistente. Não há rota de API de conteúdo: a renderização é server-side nas
   próprias rotas `[slug]`.
6. **Paridade obrigatória:** `npm run check:routes` (em `frontend/`) deve passar
   antes de qualquer mudança de rota/redirect/versão ser considerada concluída.
7. **Escopo tem quatro tiers declarados** (auditoria de routing 2026-12-09) — o
   nome do grupo ou do namespace não decide o tier, esta tabela decide:

   | Tier                  | Páginas                                 | APIs                                                                                                                               | Guarda                                                                                              |
   | :-------------------- | :-------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------- |
   | Público editorial     | `(public)`                              | `health` (probe), `og` via `opengraph-image.tsx`                                                                                   | nenhuma                                                                                             |
   | Público-computacional | `/simulador/*`, `/quiz` (grupo `(lab)`) | `bayesian-range`, `counterfactual`, `icm-transitions`, `pmev-pdf`, `voice/*`                                                       | nenhuma (cálculo puro sem estado/segredo; corpo validado)                                           |
   | Sessão                | —                                       | proxies Nexus (`canonical`, `pluribus`, `s1/*`, `timesfm`, `heatmap`, `logs`), `gemma`, `rag`, `search`, `predictive`, `telemetry` | sessão (`auth()`/token na rota)                                                                     |
   | Operador              | `/templo*`, `/dashboard*`               | `vitoi/*`, `key-pools`, `nexus-mesh`, `chrysalis`, `laya/*`, `engine-capabilities`                                                 | `frontend/src/proxy.ts`: sessão **e** e-mail em `NEXUS_OPERATOR_EMAILS` (lista vazia falha fechado) |

8. **Gate único no `proxy.ts`** (Next 16): CSP com nonce por tipo de rota + tier
   operador acima. O sitemap exclui a área do operador (`/templo*` e
   `/dashboard*` — crawler só receberia redirect-login); Header e Footer só
   anunciam o menu/links do operador com sessão. A autorização real é sempre do
   proxy/rota, nunca da ocultação visual.
9. **Saúde de probe:** `GET /api/v1/health` não tem consumidor in-repo por
   desenho — é o contrato de sonda externa (infra/CI) do Next, que por sua vez
   reporta o backend Nexus `:17042`. Não remover sem substituir a sonda.

## Componentes de Layout

- `frontend/src/app/layout.tsx` (raiz) — casca mínima: html/body, fontes
  operacionais, metadata e `JsonLd`. O chrome (`Header`/`Footer`/
  `SotaBackground`/`ScrollToTop`) e o `AuthProvider` vivem no `SiteShell` de
  cada segmento (O2): `(public)` com superfície `auto`, `(lab)` com o
  `SotaGlobalSyncProvider`, `(user)`/`(auth)` sem sync
- `frontend/src/components/ui/layout/Header.tsx` — navegação principal; links
  via `frontend/src/constants/routes.ts`; menu do operador só com sessão
- `frontend/src/proxy.ts` — gate de borda (Next 16): CSP por nonce + tier
  operador (regra 7 acima); substitui o antigo `middleware.ts`
