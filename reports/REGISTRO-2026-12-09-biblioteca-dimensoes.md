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
  - registro: auditoria-2026-10-02-frontend-sota-subagents
    caminhos:
      - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: auditoria-2026-10-08-integralidade-frontend
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: handoff-2026-09-14-pagina-icm-contra-a-mesa-real
    caminhos:
      - frontend/src/app/(public)/biblioteca/icm-contra-a-mesa-real/page.tsx
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: handoff-2026-09-23-auditoria-frontend-backend-e-laya
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: handoff-2026-10-02-frontend-sota-harmonizacao
    caminhos:
      - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: handoff-2026-10-08-remediacao-e-evolucao-frontend
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global
    caminhos:
      - frontend/src/app/(public)/biblioteca/estado-da-arte/page.tsx
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-10-08-auditoria-e-evolucao-frontend
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
      - frontend/src/app/(public)/biblioteca/icm-contra-a-mesa-real/page.tsx
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-11-24-ci-verde-e-otimizacao-suites
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
      - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
      - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-12-08-goldfish-editorial
    caminhos:
      - frontend/src/app/(public)/biblioteca/estado-da-arte/page.tsx
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-12-08-goldfish-fatia1
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-12-08-goldfish-fatia2
    caminhos:
      - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
      - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
      - frontend/src/components/ui/layout/ArticleShell.tsx
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-12-08-goldfish-fatia3
    caminhos:
      - frontend/src/components/ui/layout/ArticleShell.tsx
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-12-09-orca-fechamento
    caminhos:
      - .agents/skills/marionetista/SKILL.md
      - frontend/src/components/ui/layout/ArticleShell.tsx
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-12-07-frontend-goldfish-o1-o6
    caminhos:
      - frontend/src/components/ui/layout/ArticleShell.tsx
    parecer:
      "Dimensoes padrao Biblioteca 2026-12-09 (ordem direta do Tier 0 ao Tier
      1): rail de artigo 75rem e coluna 804px harmonizados na raiz (shell, rota
      dinamica, enciclopedia e bespoke); declaracao anterior nao invalidada."
  - registro: registro-2026-12-09-biblioteca-dimensoes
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
    parecer:
      "Auto-revisao do fechamento de dimensoes: este envelope declara os
      caminhos do lote e os revisa no mesmo commit."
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
