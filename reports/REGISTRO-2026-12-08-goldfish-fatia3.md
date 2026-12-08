---
id: registro-2026-12-08-goldfish-fatia3
tipo: registro
escopo:
  Site -- Goldfish Biblioteca Fatia 3 (ArticleShell com slots e migracao dos 23
  moldes markdown para a casca unica)
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T18:58:24-03:00"
atualizado_em: "2026-12-08T18:58:24-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/components/ui/layout/ArticleShell.tsx
  - frontend/src/components/ui/layout/TableOfContents.tsx
  - reports/reviews/goldfish_review_20261208.md
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - ArticleShell estendido com slots opcionais toc (aside sticky em lg e details
    recolhivel no mobile), prevNext intra-categoria e width em dois trilhos
    declarados (reading 4xl e wide 5xl), com default full identico ao render
    anterior para os consumidores existentes
  - migracao mecanica auditavel dos 23 moldes markdown+lab para a casca unica
    (header via props do catalogo, footer sempre presente via shareUrl, conteudo
    e embeds preservados como children); as 5 bespoke (entendendo-o-icm,
    estado-da-arte, icm-contra-a-mesa-real, smart-sniper,
    validacao-smart-sniper) ficam fora por desenho declarado, junto do indice e
    da rota dinamica que ja usava o shell
  - prevNext derivado da ordem do catalogo dentro de cada categoria, injetado
    nas 22 paginas migradas na primeira passada mais o laboratorio na segunda
  - incidente da migracao detectado e revertido antes da republicacao -- a
    primeira versao do script gravava antes de validar os fechamentos e engoliu
    um JsonLd entre wrapper e header; restauracao byte a byte do HEAD via git
    show e rerun com pareamento de divs por profundidade e escrita so apos
    sucesso
  - validacao -- typecheck, eslint e check-routes exit 0; jest completo 821/821;
    build de producao verde com as 23 rotas migradas prerenderizadas;
    conferencia visual desktop de manifesto e toy-games (header do shell, aside
    de indice, lab preservado) e mobile 390 sem overflow com details de indice
    presente
nao_verificado:
  - Fatia 4 (card-ponte da Enciclopedia no indice e decisao do slug nao-fisico)
    a seguir
  - OG/canonical individuais das 28 paginas estaticas (mesmo regime da Fatia 2)
revisoes_de_ancora:
  - registro: auditoria-2026-08-31-integridade-e-integracao-antigravity
    caminhos:
    - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
    - frontend/src/app/(public)/biblioteca/heuristica-icm-pos-flop-aula/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    parecer: "Fatia 3 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): ArticleShell com slots e migracao dos moldes markdown; bespoke preservadas, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    parecer: "Fatia 3 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): ArticleShell com slots e migracao dos moldes markdown; bespoke preservadas, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-12-publicacao-artigo-genealogia-solvers-biblioteca
    caminhos:
    - frontend/src/app/(public)/biblioteca/genealogia-dos-solvers-claudico-a-pluribus/page.tsx
    parecer: "Fatia 3 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): ArticleShell com slots e migracao dos moldes markdown; bespoke preservadas, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-14-saneamento-linters-pmev-e-engines
    caminhos:
    - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
    - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
    parecer: "Fatia 3 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): ArticleShell com slots e migracao dos moldes markdown; bespoke preservadas, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global
    caminhos:
    - frontend/src/app/(public)/biblioteca/laboratorio-chipev-vs-icmev/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    - frontend/src/app/(public)/biblioteca/teto-equidade-river-icm/page.tsx
    parecer: "Fatia 3 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): ArticleShell com slots e migracao dos moldes markdown; bespoke preservadas, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-18-integracao-referencial-aula12-e-downward-drift
    caminhos:
    - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    parecer: "Fatia 3 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): ArticleShell com slots e migracao dos moldes markdown; bespoke preservadas, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes
    caminhos:
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    parecer: "Fatia 3 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): ArticleShell com slots e migracao dos moldes markdown; bespoke preservadas, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
    - frontend/src/app/(public)/biblioteca/axioma-ev-fold-dinamico/page.tsx
    - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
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
    - frontend/src/app/(public)/biblioteca/paradoxo-valuation/page.tsx
    - frontend/src/app/(public)/biblioteca/psicologia-high-stakes/page.tsx
    - frontend/src/app/(public)/biblioteca/risco-de-ressurreicao/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    - frontend/src/app/(public)/biblioteca/teto-equidade-river-icm/page.tsx
    - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
    - frontend/src/app/(public)/biblioteca/voce-aprende-poker-errado/page.tsx
    - frontend/src/components/ui/layout/TableOfContents.tsx
    parecer: "Fatia 3 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): ArticleShell com slots e migracao dos moldes markdown; bespoke preservadas, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-goldfish-editorial
    caminhos:
    - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
    - frontend/src/app/(public)/biblioteca/falacia-equilibrio-pedagogia/page.tsx
    - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
    - frontend/src/app/(public)/biblioteca/manifesto-sota-axiomas/page.tsx
    - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
    - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
    parecer: "Fatia 3 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): ArticleShell com slots e migracao dos moldes markdown; bespoke preservadas, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-goldfish-fatia1
    caminhos:
    - frontend/src/components/ui/layout/TableOfContents.tsx
    parecer: "Fatia 3 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): ArticleShell com slots e migracao dos moldes markdown; bespoke preservadas, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-goldfish-fatia2
    caminhos:
    - frontend/src/components/ui/layout/ArticleShell.tsx
    parecer: "Fatia 3 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): ArticleShell com slots e migracao dos moldes markdown; bespoke preservadas, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-frontend-goldfish-o1-o6
    caminhos:
    - frontend/src/components/ui/layout/ArticleShell.tsx
    parecer: "Fatia 3 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): ArticleShell com slots e migracao dos moldes markdown; bespoke preservadas, nenhuma declaracao anterior invalidada."
---

# REGISTRO 2026-12-08 — Goldfish Biblioteca, Fatia 3

Terceira fatia aprovada: o ArticleShell ganha os slots que faltavam para ser
molde de verdade — indice lateral no desktop e recolhivel no mobile, navegacao
anterior/proximo dentro da categoria e trilhos de largura declarados — e os 23
artigos no molde markdown+lab migram para a casca unica com o corpo e os embeds
preservados como children. As cinco paginas bespoke e a rota dinamica ficam como
estao por desenho. A primeira tentativa da migracao mecanica falhou fechamentos
e foi integralmente revertida do HEAD antes da reaplicacao com pareamento
estrutural; o incidente esta auditado no relatorio da rodada.
