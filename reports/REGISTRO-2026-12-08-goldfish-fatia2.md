---
id: registro-2026-12-08-goldfish-fatia2
tipo: registro
escopo:
  Site -- Goldfish Biblioteca Fatia 2 (metadado derivado das categorias, SEO sem
  sufixo duplicado, minutos de leitura computados)
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T18:39:53-03:00"
atualizado_em: "2026-12-08T18:39:53-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/app/(public)/biblioteca/page.tsx
  - frontend/src/app/(public)/biblioteca/enciclopedia/page.tsx
  - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
  - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
  - frontend/src/components/ui/layout/ArticleShell.tsx
  - reports/reviews/goldfish_review_20261208.md
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - categorias dos 27 artigos fisicos derivados do catalogo editorial (script
    com relatorio por slug; 25 diretos mais motor-diluicao e
    estruturas-de-torneio em entradas inline de uma linha) e categoryHref
    apontando para o indice filtrado, com o indice lendo ?categoria= na
    montagem; validacao-smart-sniper permanece excecao bespoke declarada (header
    proprio sem category literal)
  - ArticleShell ganhou categoryHref opcional aditivo com repasse condicional ao
    header (default identico para os demais consumidores)
  - artigo dinamico resolve a categoria editorial do slug pelo catalogo em vez
    de exibir a crua do banco, com canonical proprio e titulo sem sufixo
    duplicado; painel lateral troca jargao de infra por categoria editorial e
    data de atualizacao real do registro
  - sufixo duplicado removido dos titulos de metadata em validacao-smart-sniper,
    estado-da-arte, genealogia e entendendo-o-icm (o template da raiz ja
    acrescenta | Raphael Vitoi)
  - enciclopedia com OG article e canonical nos verbetes; minutos do card e
    total do indice passam a derivar do mesmo calculo wordCount/210 do documento
    carregado, encerrando a dupla regua com os valores inventados do catalogo
  - contadores do hero do indice e subtitulo da enciclopedia derivados dos
    catalogos em tempo de render, sem literais 11 e 6 digitados
  - validacao -- check-routes verde (55 paginas, 29 catalogo, 28 fisicos),
    typecheck e eslint exit 0, testes dirigidos verdes (navigation-and-sitemap,
    content-article, toy-games-theory)
nao_verificado:
  - OG/canonical das 28 paginas estaticas individuais (helper unico de metadado
    entra com a migracao da Fatia 3; hoje herdam o OG generico da raiz)
  - publicacao real no banco do slug nao-fisico (visibilidade no indice segue
    sem garantia ate decisao da Fatia 4)
  - suite completa e CWV no fechamento da rodada; Fatia 3, Fatia 4 e fila
    editorial a seguir
revisoes_de_ancora:
  - registro: auditoria-2026-08-31-integridade-e-integracao-antigravity
    caminhos:
    - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
    - frontend/src/app/(public)/biblioteca/heuristica-icm-pos-flop-aula/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: auditoria-2026-10-02-frontend-sota-subagents
    caminhos:
    - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-14-pagina-icm-contra-a-mesa-real
    caminhos:
    - frontend/src/app/(public)/biblioteca/icm-contra-a-mesa-real/page.tsx
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-10-02-frontend-sota-harmonizacao
    caminhos:
    - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-12-publicacao-artigo-genealogia-solvers-biblioteca
    caminhos:
    - frontend/src/app/(public)/biblioteca/genealogia-dos-solvers-claudico-a-pluribus/page.tsx
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-14-saneamento-linters-pmev-e-engines
    caminhos:
    - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
    - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global
    caminhos:
    - frontend/src/app/(public)/biblioteca/estado-da-arte/page.tsx
    - frontend/src/app/(public)/biblioteca/laboratorio-chipev-vs-icmev/page.tsx
    - frontend/src/app/(public)/biblioteca/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    - frontend/src/app/(public)/biblioteca/teto-equidade-river-icm/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-18-integracao-referencial-aula12-e-downward-drift
    caminhos:
    - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes
    caminhos:
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
    - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
    - frontend/src/app/(public)/biblioteca/icm-contra-a-mesa-real/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
    - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-onda-5-benchmark-pmev-e-mente-coletiva
    caminhos:
    - frontend/src/app/(public)/biblioteca/enciclopedia/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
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
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-m13b-m17-m21-m22
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-goldfish-fatia1
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-frontend-goldfish-o1-o6
    caminhos:
    - frontend/src/components/ui/layout/ArticleShell.tsx
    parecer: "Fatia 2 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): categorias derivadas do catalogo e SEO sem sufixo duplicado; corpo dos artigos intacto, nenhuma declaracao anterior invalidada."
---

# REGISTRO 2026-12-08 — Goldfish Biblioteca, Fatia 2

Segunda fatia aprovada pelo Tier 0: o metadado que o catalogo declara passa a
ser o que a pagina exibe. As 27 categorias fisicas foram derivadas do SSOT
editorial com link para o indice ja filtrado pela categoria (o indice agora le
`?categoria=` na montagem); o titulo SEO perdeu o sufixo duplicado nas quatro
paginas que o embutiam; a enciclopedia ganhou OG e canonical por obra; e os
minutos de leitura deixaram de ser dois numeros concorrentes — card e total
derivam do mesmo calculo sobre o documento real. Corpo de artigo intocado.
