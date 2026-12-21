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
---

# REGISTRO 2026-12-08 — Goldfish Biblioteca, Fatia 2

Segunda fatia aprovada pelo Tier 0: o metadado que o catalogo declara passa a
ser o que a pagina exibe. As 27 categorias fisicas foram derivadas do SSOT
editorial com link para o indice ja filtrado pela categoria (o indice agora le
`?categoria=` na montagem); o titulo SEO perdeu o sufixo duplicado nas quatro
paginas que o embutiam; a enciclopedia ganhou OG e canonical por obra; e os
minutos de leitura deixaram de ser dois numeros concorrentes — card e total
derivam do mesmo calculo sobre o documento real. Corpo de artigo intocado.
