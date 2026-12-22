---
id: registro-2026-12-09-biblioteca-dimensoes
tipo: registro
escopo:
  Site -- Dimensoes padrao da identidade visual das paginas da Biblioteca (rail
  de artigo 75rem, coluna 804px) e workaround operacional do ask
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T22:29:57-03:00"
atualizado_em: "2026-12-08T22:29:57-03:00"
commit: HEAD
classes:
  - interno
caminhos:
  - frontend/src/app/globals.css
  - frontend/src/components/ui/layout/ArticleShell.tsx
  - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
  - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
  - frontend/src/app/(public)/biblioteca/entendendo-o-icm-e-suas-heuristicas/page.tsx
  - frontend/src/app/(public)/biblioteca/estado-da-arte/page.tsx
  - frontend/src/app/(public)/biblioteca/validacao-smart-sniper/page.tsx
  - frontend/src/app/(public)/biblioteca/smart-sniper/page.tsx
  - frontend/src/app/(public)/biblioteca/icm-contra-a-mesa-real/page.tsx
  - .agents/skills/marionetista/SKILL.md
verificado:
  - dimensoes medidas em navegador 1920 e 390 antes/depois -- shell TOC,
    dinamica e enciclopedia convergem para rail 1200 e coluna/painel 804 (390px,
    painel 358), sem overflow horizontal
  - build de producao verde apos as trocas de classe
  - KaTeX inline renderiza em 390px sem overflow (baseline tipografica da
    inline-block aceita como comportamento matematico normal)
nao_verificado:
  - answered_at de ask em registro consultavel (limitacao medida do runtime;
    workaround por sessao documentado na skill marionetista)
  - coordinator_handle preenchido no registro do run (vinculo por sessao)
revisoes_de_ancora:
  - registros:
      - handoff-2026-09-14-pagina-icm-contra-a-mesa-real
      - handoff-2026-12-09-biblioteca-formato
      - registro-2026-09-04-refinamento-sota-radar-telemetria-scanner-e-mcps
      - registro-2026-09-12-publicacao-artigo-genealogia-solvers-biblioteca
      - registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system
      - registro-2026-11-14-merge-evolucao-jules-851230-132415
      - registro-2026-12-07-m13b-m17-m21-m22
      - registro-2026-12-08-goldfish-editorial
      - registro-2026-12-08-goldfish-fatia1
      - registro-2026-12-08-goldfish-fatia2
      - registro-2026-12-08-goldfish-fatia4
      - registro-2026-12-08-sonar-a11y-deps
      - registro-2026-12-09-biblioteca-dimensoes
      - registro-2026-12-07-frontend-goldfish-o1-o6
    caminhos:
      - "frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx"
      - "frontend/src/app/(public)/biblioteca/enciclopedia/page.tsx"
      - "frontend/src/app/(public)/biblioteca/page.tsx"
      - "frontend/src/components/simulator/MasterSimulator.tsx"
      - "frontend/src/lib/editorial-catalog.ts"
      - "frontend/src/lib/encyclopedia-catalog.ts"
    parecer: "Lote 7B/7C: os caminhos ancorados ganharam query do simulador, CTA e selos de implementacao; mudancas aditivas, sem reescrita dos registros alvo."
---

# REGISTRO 2026-12-09 — Biblioteca: dimensões padrão da identidade visual

Padronização direta pelo Tier 1, sem migração de protocolo (decisão do Tier 0):
o trilho de artigo da Biblioteca passa a ser um só — `max-w-[75rem]` com `px-4`
e `py-12 md:py-24` no ArticleShell (inclusive o modo `full`, usado só pela rota
dinâmica), grade interna da rota dinâmica em largura total do trilho (coluna
804px em 1920), token `--reading-width` em 50.25rem (804px) para a coluna da
Enciclopédia e containers das páginas bespoke (entendendo, estado-da-arte,
validação, smart-sniper, icm-contra-a-mesa-real) trocados para o mesmo trilho,
com prosa limitada à coluna padrão onde havia `max-w-none`. Hubs (índices)
seguem em `sota-container` 1600px por desenho. Medição pós-fix em navegador:
shell/dinâmica/enciclopédia em 1200/804 e 358 no mobile, sem overflow; build de
produção verde.
