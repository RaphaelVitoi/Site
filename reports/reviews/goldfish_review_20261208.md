---
id: reports-reviews-goldfish-review-20261208
tipo: registro
escopo: Registro reclassificado automaticamente (goldfish_review_20261208.md)
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-08T00:00:00-03:00'
atualizado_em: '2026-12-20T14:56:46-03:00'
classes:
- interno
- reclassificado
verificado:
- Reclassificado com frontmatter canonico por scripts/ops/ciclo_obsolescencia.py
nao_verificado:
- Revisao semantica integral do corpo historico
referencias_nao_resolviveis:
- app/sitemap.ts
- biblioteca/page.tsx
- components/ui/layout/ArticleShell.tsx
- constants/routes.ts
- enciclopedia/page.tsx
- lib/content-article.ts
- lib/editorial-catalog.ts
- lib/encyclopedia-catalog.ts
- lib/encyclopedia.ts
- lib/heading-slugger.ts
---

# Goldfish Review Report — Biblioteca

**Alvo:** seção Biblioteca do Site (`frontend/src/app/(public)/biblioteca/` —
índice, 28 artigos físicos, `[slug]` dinâmico Prisma, Enciclopédia + `[slug]`;
catálogos `lib/editorial-catalog.ts` e `lib/encyclopedia-catalog.ts`; sistema
editorial compartilhado em `components/ui/layout/`) **Data:** 2026-12-08 ·
**Protocolo:** EGM Goldfish (skill `egm-review`), 5 fases, reviewers em contexto
fresco read-only, sem acesso à conversa de origem. **Método:** amostra integral
do índice/enciclopédia/dinâmico/catálogos + 5–17 artigos estáticos por lente.
`check-routes-parity` verde confirmado em sessão (29 catálogo / 28 físicos).

## Status dos Reviewers

| Persona                      | Instância              | Estado    | Findings brutos           |
| :--------------------------- | :--------------------- | :-------- | :------------------------ |
| egm-zoom-out                 | Fase 1                 | completed | 2B · 8M · 3N              |
| egm-comprehension            | Fase 2                 | completed | 2B · 13M · 4N             |
| egm-design                   | A                      | completed | 1B · 9M · 2N              |
| egm-design                   | B                      | completed | 1B · 9M · 2N              |
| egm-codebase-details         | —                      | completed | 2B · 10M · 4N             |
| egm-structural               | —                      | completed | 2B · 8M · 3N              |
| egm-style                    | —                      | completed | 4B · 9M · 5N              |
| egm-inventive-catalyst       | —                      | completed | 1B · 8M · 1N              |
| egm-implementation-readiness | A                      | completed | 4B · 9M · 1N              |
| egm-implementation-readiness | B                      | completed | 3B · 9M · 2N              |
| egm-zoom-out                 | Fase 4 (intermediário) | completed | síntese de altitude       |
| **Total bruto**              |                        |           | **141 (22B · 92M · 27N)** |

## Vereditos de readiness (Fase 5, duas instâncias independentes)

- **Readiness A: NO-GO** para redesenho amplo; **GO condicional** para redesenho
  restrito (índice + tokens de header/leitura) com escopo travado.
- **Readiness B: NO-GO** para redesenho genérico; **GO condicionado** a spec
  fechar §6 boundary (IN/RESTRITO/FORA), §9 decisões do Tier 0 e §8 gates antes
  de codar.

## Causa-raiz (Fase 4 — zoom-out intermediário)

1. **[Blocker] SSOT declarada, não executável (~45–55% dos findings).** O
   catálogo é uma segunda lista copiada à mão, não a fonte do que se renderiza:
   13/28 artigos com título ≠ header, 19–20 categorias livres vs. 5 do catálogo,
   minutos de leitura em duas fontes (uma inventada). O parity script confere só
   o conjunto de slugs.
2. **[Blocker] Artigo nasceu como página JSX copiada; o molde canônico é fino
   demais (~30%).** `ArticleShell` (57 linhas, header+container+footer opcional)
   não contém TOC, largura, prev/next nem slot de lab — por isso 0/28 o usam.
   Não é indisciplina dos artigos; é contrato subdimensionado.
3. **[Major] Habilitadora: sem portão de regressão de render/editorial.** Parity
   só de slugs; nenhum render de índice/`[slug]`/shell; o único teste de slug
   trava o valor errado. A divergência cresce em silêncio.

## Findings priorizados (consolidados, deduplicados)

### Blockers

#### C1. Metadado editorial redeclared por página — SSOT não governa título, descrição, categoria, ícone nem tempo

- **Lente:** zoom-out F2, comprehension F2/F8, design A F1, design B F7,
  codebase F8, estrutural F2, estilo F5/F6, inventiva F9, readiness A F3
- **Escopo:** `lib/editorial-catalog.ts` vs. metadata/header/H1 dos 28 artigos;
  `constants/routes.ts:40-70` reenumera slugs à mão.
- **Descrição:** 4 títulos por artigo (catálogo/metadata/header/H1), 20 strings
  livres de categoria contra 5 do catálogo (só 3 batem), `categoryHref` com zero
  usos (breadcrumb do meio linka para o índice sem filtro), `isLab` mentiroso
  nos dois sentidos.
- **Rationale & Recomendação:** registro único por artigo no catálogo
  (title/desc/categoryId/icon/flags) consumido por metadata+header+índice;
  parity estendida a título/categoria; categoria exibida derivada do slug, com
  rótulos autorais atuais virando campo `kicker` separado, se o Tier 0 os quiser
  manter.
- **Destino SOTA:** plano (Fatia 2); decisão Tier 0 sobre taxonomia.

#### C2. Molde de artigo inexistente na prática: 0/28 no ArticleShell, 0/28 com TOC, 13/28 sem rodapé

- **Lente:** todas as 10
- **Escopo:** `components/ui/layout/ArticleShell.tsx` vs. os 28
  `biblioteca/*/page.tsx`; larguras
  `max-w-4xl`/`5xl`/`6xl`/`reading-col`/`max-w-300` sem regra.
- **Descrição:** três/quatro moldes coexistem; o dinâmico é o único com
  shell+TOC+footer; artigos longos (398 linhas) sem índice. O zoom intermediário
  corrige a inferência comum: o shell atual é fino demais para ser molde —
  adotá-lo como está colapsa ~0 finding e quebra labs bespoke legítimos.
- **Rationale & Recomendação:** engordar o contrato do shell com slots (TOC,
  lab, aside, prev/next, metadados) e duas larguras declaradas ANTES de migrar;
  migrar só os ~23 moldes markdown+lab, nunca as bespoke
  (`icm-contra-a-mesa-real`, `smart-sniper`, `validacao-smart-sniper`).
- **Destino SOTA:** plano (Fatia 3); boundary da spec deve declarar componentes
  compartilhados como RESTRITO (blast radius: templo, aulas, dashboard —
  readiness B F1).

#### C3. Três extratores de TOC/slug incompatíveis; um teste trava o slug errado

- **Lente:** codebase F2/F10, comprehension F15, estrutural F5, inventiva F8,
  readiness A F6
- **Escopo:** `lib/heading-slugger.ts` (correto, casa com `rehype-slug`) vs.
  `lib/content-article.ts:57-68` (`slugifyHeading` diverge: colapsa runs, come
  `_`, sem dedup) vs. regex de `TableOfContents.tsx:28-42` (lê `##/###` do
  bruto, casa headings dentro de code fences, ignora o H1 demovido).
- **Descrição:** consumidor vivo do slugger errado é `aulas/[slug]`; na
  Biblioteca o risco hoje é de manutenção. Teste `content-article.test.ts:18`
  afirma compatibilidade com o valor que não casa.
- **Rationale & Recomendação:** um único extrator em `lib/` reusando
  `createHeadingSlugger`, corrigir o teste travado, adicionar caso de heading
  duplicado/acentuado.
- **Destino SOTA:** plano (Fatia 1 — componentes compartilhados, zero migração).

#### C4. Material bruto: capa promete o que o corpo não entrega; evidência contraditória entre artigos

- **Lente:** estilo F2/F3, inventiva F9, readiness A F12, design A F10
- **Escopo:** `editorial-catalog.ts:53-55,88-90,136-138` × corpos;
  `teoria-da-perspectiva:88-99` (ledger H1–H12 "sem evidência") ×
  `downward-drift-sota:59` (bootstrap "comprovou" a mesma H8).
- **Descrição:** Geometria do Risco promete Bubble Factor que o corpo nunca
  define; Estado da Arte promete arquitetura do ecossistema e entrega donk bet;
  Insolvência promete spot numérico e entrega genérico. H8 está simultaneamente
  "em validação" e "comprovada".
- **Rationale & Recomendação:** reescrever `desc` a partir do corpo real ou
  escrever a seção faltante; alinhar os dois textos ao estado real do ledger e
  calibrar o escopo epistêmico nas capas ("proposta teórica; H1–H12 sem
  evidência").
- **Destino SOTA:** pendencias/ editoriais com dono por artigo (fila própria,
  fora das fatias de código).

### Majors

#### C5. Busca do índice promete "conceito" e entrega substring sem acento

- **Lente:** todas as de índice (comprehension F7, design A F5, inventiva F3,
  estrutural F8, codebase F13)
- **Escopo:** `biblioteca/page.tsx:29-46,117-156,224-254`.
- **Descrição:** planter diz "Buscar por conceito"; filtro ignora
  `topics`/categoria/corpo e diacríticos ("heuristica" não acha "Heurística");
  sem `<label>`/`aria-label`, sem `aria-pressed`, sem `aria-live`, sem reset no
  empty-state (que cita a query mesmo vazia); input `text-xs` dispara zoom no
  iOS; `desc` truncada em 1 linha; aba trunca a primeira palavra
  ("Laboratórios"); cor da categoria declarada no catálogo e descartada no
  ícone/dot/badge.
- **Recomendação:** normalizar NFD sem diacríticos, indexar `topics`+categoria,
  label sr-only, `aria-live` de contagem, reset no vazio, `line-clamp-2`, cor
  derivada de `colorClass`.
- **Destino SOTA:** plano (Fatias 1 e 4).

#### C6. Enciclopédia aparece duas vezes com densidades opostas; contagens somadas

- **Lente:** zoom-out F5, comprehension F3, design A F10/F4, estrutural F9,
  inventiva F5, readiness B F5
- **Escopo:** `editorial-catalog.ts:229-257` × `enciclopedia/page.tsx`;
  prev/next em `lib/encyclopedia.ts:135-137`.
- **Descrição:** índice geral lista as 17 obras pobres (truncadas, sem
  topics/lab link) e conta "46 Ensaios"; índice dedicado é rico. Prev/next cruza
  Vol.→Tratado em silêncio. Breadcrumb da obra duplicado (header + corpo) com o
  meio linkando para o índice errado.
- **Recomendação:** no índice geral, um card-ponte para a Enciclopédia
  (contadores separados artigos≠obras); prev/next rotula a transição de grupo ou
  encerra por grupo; um breadcrumb só, com `categoryHref` correto.
- **Destino SOTA:** plano (Fatia 4) + decisão Tier 0 de IA.

#### C7. Trilha de aprendizado decorativa e hardcoded

- **Lente:** zoom-out F5, design A F8, inventiva F4, readiness B F5
- **Escopo:** `biblioteca/page.tsx:58-101`.
- **Descrição:** 5 badges literais (passo 4 sai para `/aulas`, passo 5 cai no
  índice genérico), sem conectores, sem relação com os painéis abaixo, CTA
  duplicado ("Abrir Atlas") e hrefs literais ignorando `ROUTES`.
- **Recomendação:** trilha como campo ordenado do catálogo renderizada como
  `<ol>` com progresso; "próximo recomendado" no rodapé dos artigos via shell;
  remover CTA duplicado.
- **Destino SOTA:** plano (Fatias 3–4); decisão Tier 0 sobre a ordem pedagógica.

#### C8. Headings e leitura longa: hierarquia achatada, âncoras sob o header, medida excessiva

- **Lente:** design B F2/F3/F4, estrutural F3/F4, inventiva F7, readiness A F11
- **Escopo:** `SotaMarkdown.tsx:99-157,324-332`; `ContentPageHeader` H1 × `#`
  demovido vira H2 irmão das seções; saltos H2→H4 em `smart-sniper`; numeração
  "1.1" sob a seção 02 em `validacao-smart-sniper`.
- **Descrição:** copy-link no heading inteiro sem teclado/foco (só hover, some
  no touch e bloqueia seleção de texto); sem `scroll-padding-top` o salto do TOC
  nasce sob o header fixo de 93px; parágrafos de 110+ caracteres no container de
  1600px com `opacity-90` sobre token já calibrado.
- **Recomendação:** botão-ícone focável separado (`aria-label`, visível em
  `:focus-visible`), `scroll-padding-top` global de 1 linha,wrapper de leitura
  ~68ch, descartar o `#` inicial no modo demote (como a enciclopédia já faz).
- **Destino SOTA:** plano (Fatia 1).

#### C9. Tabelas roláveis e figuras de solver hostis ao teclado e ao mobile

- **Lente:** design B F5/F9, inventiva F7, readiness A F14
- **Escopo:** `SotaMarkdown.tsx:226-236,250-262`;
  `entendendo-o-icm…/page.tsx:39-60,160-171` (21 prints 800×450 fixos, pares
  lado a lado ~300px, alts que omitem os valores da legenda).
- **Descrição:** wrappers `overflow-x-auto` sem `tabIndex`/`role`/`aria-label`;
  ledger H1–H12 de 6 colunas corta o critério de falsificação no mobile; prints
  ilegíveis sem zoom.
- **Recomendação:** regiões roláveis focáveis rotuladas; ledger empilhado em
  cards <md ou colunas secundárias ocultas; figuras com aspecto real, link de
  zoom e valores no `alt`.
- **Destino SOTA:** plano (Fatia 1) + pendência editorial (ledger).

#### C10. SEO sem SSOT: títulos em 3 fontes, OG genérico herdado, `lastModified` fabricado

- **Lente:** codebase F6, estrutural F11, readiness B F7, zoom-out (correção F4:
  OG existe na raiz, o defeito é ser genérico/errado, não ausente)
- **Escopo:** metadata dos 28 + enciclopédia; `app/sitemap.ts:9-16` grava
  `new Date()` para tudo.
- **Descrição:** sufixo `| Raphael Vitoi` duplicado em ~4 títulos; nenhum
  estático define OG próprio (preview cai no da home); canonical ausente; JsonLd
  em 5/28 escrito à mão; nenhuma data real de artigo.
- **Recomendação:** helper único `articleMetadata` (título puro + OG `article` +
  canonical) derivado do registro único de C1; `lastModified` real por artigo ou
  campo omitido; snapshot de metadata das 46 URLs como gate.
- **Destino SOTA:** plano (Fatia 2).

#### C11. Tempos de leitura inventados e em duas réguas

- **Lente:** estilo F1/F14, comprehension F9, inventiva F10, codebase F15,
  readiness B F11
- **Escopo:** `encyclopedia-catalog.ts` (`estimatedMinutes` hardcoded) ×
  `lib/encyclopedia.ts:133` (`wordCount/210`).
- **Descrição:** 18 min para consolidação de 10 volumes, 3 min para spec
  reproduzível; soma pública "133 min" vs ≈121 computados; card mostra um
  número, a obra mostra outro. O zoom intermediário classificou o tema como
  inflação na metade "metadata" — o resíduo válido é este.
- **Recomendação:** uma régua só derivada do documento (ou remover); contadores
  sempre computados, nunca digitados.
- **Destino SOTA:** plano (Fatia 2).

#### C12. Dinâmico Prisma: slug não-físico pode 404; painel expõe infra ao leitor

- **Lente:** zoom-out F8 (com correção: exclusão do sitemap é decisão
  documentada e testada), comprehension F12, inventiva F2, codebase F1,
  readiness A F4
- **Escopo:** `biblioteca/[slug]/page.tsx`, `lib/content-article.ts`,
  `editorial-catalog.ts:32`.
- **Descrição:** `falacia-das-pot-odds-e-perspectiva` está no índice sem
  garantia de publicação (banco fora do repo); sidebar mostra "Loader
  Prisma"/"Conteúdo dinâmico" e esconde `createdAt/updatedAt` que o contrato já
  retorna; sem `generateStaticParams`.
- **Recomendação:** decisão binária do Tier 0 (publicar+ssgizar ou ocultar até
  existir); painel vira metadado de leitura (categoria, tempo, atualizado em);
  nunca migrar os 28 estáticos para Prisma sem gate próprio (readiness B F3).
- **Destino SOTA:** decisão Tier 0 + plano (Fatia 4).

#### C13. Material bruto: absolutos, símbolos órfãos, duplicações literais e erros numéricos

- **Lente:** estilo F9–F12, inventiva F9, readiness A/B F10/F9, design A F10
- **Escopo:** manifesto, insolvência, downward-drift, teoria-da-perspectiva,
  toy-games, estado-da-arte, nos-de-calibragem.
- **Descrição:** "eficiência de 100%", "Edge Infinita/Nula", "custo
  estatisticamente infinito"; `$x^{2+f}$` e `$C_i$` com variáveis/sinais
  indefinidos; parágrafo idêntico em manifesto e insolvência; "seis operadores"
  listando cinco; duas seções "## 4."; "Negal de Perspectiva"; 97×93 nós;
  parâmetros do Toy Game divergentes (21%/80% × 24%/76,9%); Vol. I "10 volumes"
  num acervo de 11; ICM4/ICM5 sobrepostos; GTO expandido como "Game Optimal
  Theory" (errado).
- **Recomendação:** revisão editorial artigo a artigo com dono e fonte de
  verdade numérica por claim (padrão interno a replicar:
  `icm-contra-a-mesa-real` — definições planas, números computados, seção "O que
  isto não prova"); findings de layout não reescrevem frase prescritiva.
- **Destino SOTA:** pendencias/ editoriais (fila própria, fora das fatias de
  código).

#### C14. Bug concreto: H1 duplicado nas 11 obras da enciclopédia

- **Lente:** codebase F5 (validado na Fase 4 sem desconto)
- **Escopo:** `lib/encyclopedia.ts:42-46`; padrão `---` + branco +
  `# Arco 0X 12` nos 11 arquivos-fonte.
- **Descrição:** o normalizador testa a remoção do H1 só na primeira linha do
  corpo; com a linha em branco pós-frontmatter, o `#` nunca é removido e vira
  `<h2>` solto sob o H1 do header. A mesma função promove linhas `SEÇÃO/VOLUME`
  a headings sem essa transformação ser declarada.
- **Recomendação:** aparar brancos à esquerda antes de testar (correção de ~3
  linhas) + teste de regressão; declarar a promoção de headings como
  transformação editorial assumida.
- **Destino SOTA:** plano (Fatia 1, primeiro item).

#### C15. Cobertura de testes protege o contrato errado

- **Lente:** codebase F12, readiness A F7, readiness B F12
- **Escopo:** `frontend/src/tests/`; `scripts/check-routes-parity.mjs`.
- **Descrição:** nenhum render de índice/`[slug]`/`ArticleShell`; o único teste
  de página mocka o shell real; parity não cobre
  título/categoria/DB/`sourceRelPath`; testes de slug travam valores
  contraditórios.
- **Recomendação:** suíte mínima de render (índice, `[slug]` 3 estados, shell),
  gate de metadado (header == catálogo) e snapshot de metadata das 46 URLs;
  gates existentes de rota/tipo/lint/build reusados.
- **Destino SOTA:** plano (Fatias 1–2) + nota REGISTRO.

#### C16. Tokens visuais por artigo: hex soltos, hover em painel de leitura, cor sem legenda

- **Lente:** design A F3/F7/F11, design B F11, estrutural F13, inventiva F7
- **Escopo:** `biblioteca/page.tsx:64,241,263` (`#3730A3/#4F46E5`), bordas
  laterais escolhidas por artigo, `GlassPanel:hover` global acendendo em corpo
  de artigo não-clicável.
- **Descrição:** cinco larguras/paddings sem token; hover glow índigo em painel
  de leitura sinaliza clique inexistente e troca a cor da régua lateral sem
  significado; H2 índigo uppercase × H3 esmeralda codificam hierarquia por
  matiz.
- **Recomendação:** dois tokens de largura no shell, acento derivado de
  `categoryId`, hex proibido fora de token, hover restrito a
  `[data-interactive]`.
- **Destino SOTA:** plano (Fatias 1 e 3).

### Nits

#### N1. Contadores hardcoded ao lado dos derivados — **Lente:** estilo F14, inventiva F10, codebase F14 · **Destino:** plano (Fatia 2).

#### N2. "Obra completa" contradita por Arcos 11–12 pendentes; CTA "Ler Obra Completa" em spec de 3 min — **Lente:** estilo F15 · **Destino:** pendência editorial.

#### N3. Tom oscila técnico/coloquial; handle interno `(@gemma)` e metáforas sem regra — **Lente:** estilo F16/F17 · **Destino:** pendência editorial.

#### N4. Bloco decorativo "Paradigma VITOI / Quantum Intelligence" no header compartilhado — **Lente:** design B F8, comprehension F18 · **Destino:** decisão (componente RESTRITO, blast radius).

#### N5. Micro-a11y do header: `aria-current` ausente, ícones sem `aria-hidden`, chevron órfão no mobile — **Lente:** design B F8, codebase F9 · **Destino:** plano (Fatia 1, com cuidado de blast radius).

#### N6. Micro-renderização do `SotaMarkdown`: `<th align>`, regex de `<strong>` dentro de fences, player sem título — **Lente:** codebase F16 · **Destino:** plano (Fatia 1).

## O que NÃO fazer (Fase 4)

- **Big-bang "28 páginas no ArticleShell"** como está: o shell não contém
  TOC/largura/nav; forçar quebra labs bespoke legítimos. Engordar o contrato
  antes de migrar.
- **Migrar tudo para Prisma** "para unificar": destrói corpo versionado, parity
  verde e ganho estático.
- **Reescrever `SotaMarkdown`** (mermaid strict lazy + KaTeX lazy já medidos
  bons) ou trocar a busca caseira por engine nova para 46 itens.
- **Criar TOC/slugger novo**: um já existe provado — aposentar os outros dois.
- **Fabricar `lastModified`/JsonLd em massa**: repetir o defeito com outra data
  inventada.

## Sequência segura proposta (Fase 4, com desconto entre si)

| Fatia | Conteúdo                                                                                                                                                                                           | Colapsa (est.)   |
| :---- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :--------------- |
| 1     | Componentes compartilhados, zero migração: bug H1 da enciclopédia; slugger único; `scroll-mt`; heading copy por botão focável; label/`aria-pressed`/`aria-live` na busca; foco em tabelas roláveis | ~25–35           |
| 2     | Metadado derivado, corpo intacto: registro único por artigo → metadata+header; helper único de SEO; uma régua de leitura; parity estendida a título/categoria                                      | ~35–45           |
| 3     | Molde fino onde o corpo é markdown+lab (~23, não as bespoke): shell com slots (TOC, prev/next intra-categoria, 2 larguras), `isLab` como contrato com preset/instrução                             | ~30–40           |
| 4     | Índice único + critério estático/dinâmico: card-ponte da Enciclopédia, busca com `topics`, decisão binária do slug não-físico, painel do dinâmico como metadado de leitura                         | ~15–20           |
| —     | Fora das fatias: revisão editorial artigo a artigo (C4, C13, N2, N3) e bespoke preservadas como estão                                                                                              | residual honesto |

## O que está bom e deve ser preservado

1. **Enciclopédia como SSOT honesto** — `dynamicParams=false`, loader de `docs/`
   com normalização declarada, callouts epistêmicos, telemetria real e prev/next
   (ressalvas: C14, minutos de C11).
2. **`icm-contra-a-mesa-real` como padrão didático interno** — previsão antes do
   desfecho, números computados, seção "O que isto não prova".
3. **`SotaMarkdown` maduro** — mermaid `securityLevel:'strict'` lazy, KaTeX sob
   demanda, fallback em código, anti-CLS por aspecto.
4. **Paridade de rotas verificável** — `check-routes-parity` verde + sitemap
   derivado; a infraestrutura de SSOT existe, falta fazê-la valer sobre
   título/categoria.
5. **Presets de lab quando conectados** — `toy-games` e
   `voce-aprende-poker-errado` provam que a ponte texto↔simulação funciona
   quando o preset viaja junto.
6. **Contrato do dinâmico no servidor** — `null→notFound()`, erro propaga,
   `cache()` deduplica metadata+página, OG completo na rota.

## Divergências registradas do consolidado original

- Tema "client pages sem metadata" inflado: as 4 client têm `layout.tsx` irmão
  com metadata; o resíduo real é `SotaMarkdown` 100% client e OG genérico.
- "OG/canonical ausentes" impreciso: a raiz emite OG/Twitter herdáveis
  (genéricos) e `metadataBase`; o defeito é OG errado e sufixo duplicado em ~4
  títulos.
- Slug não-físico fora do sitemap é decisão documentada e testada — inválido
  como bug; válido apenas o índice linkar sem garantia de publicação.
- Índices de slug: quem diverge é `slugifyHeading` (consumidor vivo:
  `aulas/[slug]`); na Biblioteca o risco é de manutenção, não de link quebrado
  hoje.

---

_Relatório compilado pelo condutor (síntese egm-synthesizer) a partir dos 10
reviewers + zoom intermediário. Nenhum finding foi aplicado — triagem Modo C
aguarda arbitragem do Tier 0._
