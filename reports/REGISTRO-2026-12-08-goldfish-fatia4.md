---
id: registro-2026-12-08-goldfish-fatia4
tipo: registro
escopo:
  Site -- Goldfish Biblioteca Fatia 4 (card-ponte da Enciclopedia no indice
  geral e contagens separadas de artigos e obras)
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T19:12:22-03:00"
atualizado_em: "2026-12-08T19:12:22-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/app/(public)/biblioteca/page.tsx
  - reports/reviews/goldfish_review_20261208.md
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - indice geral sem a listagem duplicada e pobre das 17 obras -- as categorias
    enciclopedia e tratados saem do grid e viram um unico card-ponte para o
    Atlas, visivel enquanto a selecao incluir esse acervo (incluindo busca por
    topics, que segue encontrando as obras pelo card-ponte)
  - contagens separadas por natureza -- o hero passa a anunciar os ensaios
    manuais derivados do catalogo em vez da soma 46 que misturava artigos e
    obras; volumes e tratados derivados dos mesmos arrays
  - conferencia visual do indice em navegador real -- card-ponte renderizado uma
    unica vez com contadores derivados, abas com rotulos completos e icones
    coloridos por categoria, sem overflow horizontal
  - slug nao-fisico mantido visivel por decisao fundamentada -- a spec O4 mediu
    HTTP 200 em 2026-12-07 e a exclusao do sitemap e decisao documentada e
    testada; ocultar o link sem evidencia de publicacao seria a correcao errada
    no sentido oposto
  - validacao -- build de producao verde, jest 821/821, gate CWV APPROVED SOTA
    GOLD pos-mudanca (artefato 191218)
nao_verificado:
  - estado atual da linha publicada no Prisma para o slug nao-fisico (sem acesso
    ao banco nesta sessao; decisao de ocultar ou manter segue como pendencia
    nomeada para conferencia com acesso)
  - OG/canonical individuais das 28 paginas estaticas (dentro da migracao de
    casca da Fatia 3, o helper unico de metadado fica como evolucao nomeada)
revisoes_de_ancora:
  - registro: handoff-2026-09-14-pagina-icm-contra-a-mesa-real
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 4 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): card-ponte da Enciclopedia no indice geral e contagens separadas; nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-12-publicacao-artigo-genealogia-solvers-biblioteca
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 4 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): card-ponte da Enciclopedia no indice geral e contagens separadas; nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 4 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): card-ponte da Enciclopedia no indice geral e contagens separadas; nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-18-integracao-referencial-aula12-e-downward-drift
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 4 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): card-ponte da Enciclopedia no indice geral e contagens separadas; nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 4 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): card-ponte da Enciclopedia no indice geral e contagens separadas; nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-m13b-m17-m21-m22
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 4 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): card-ponte da Enciclopedia no indice geral e contagens separadas; nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-goldfish-fatia1
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 4 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): card-ponte da Enciclopedia no indice geral e contagens separadas; nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-goldfish-fatia2
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 4 do Goldfish Biblioteca (2026-12-08, aprovacao do Tier 0): card-ponte da Enciclopedia no indice geral e contagens separadas; nenhuma declaracao anterior invalidada."
---

# REGISTRO 2026-12-08 — Goldfish Biblioteca, Fatia 4

Quarta fatia aprovada: o indice geral da Biblioteca deixa de listar as 17 obras
da Enciclopedia em duas categorias pobres duplicadas e passa a pontear para o
Atlas num unico card com contadores derivados. Artigos e obras voltam a ter
contagens separadas por natureza. O slug exclusivamente dinamico permanece
visivel porque a spec O4 o mediu publicado e sua exclusao do sitemap e decisao
testada — a conferencia direta no banco segue como pendencia nomeada, nao como
chute.
