---
id: registro-2026-12-08-goldfish-fatia1
tipo: registro
escopo:
  Site -- Goldfish Biblioteca Fatia 1 (componentes compartilhados, zero migracao
  de artigos)
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T18:25:03-03:00"
atualizado_em: "2026-12-08T18:25:03-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/lib/heading-slugger.ts
  - frontend/src/lib/content-article.ts
  - frontend/src/lib/encyclopedia.ts
  - frontend/src/components/ui/layout/TableOfContents.tsx
  - frontend/src/components/ui/layout/SotaMarkdown.tsx
  - frontend/src/app/globals.css
  - frontend/src/app/(public)/biblioteca/page.tsx
  - frontend/src/lib/editorial-catalog.ts
  - frontend/src/tests/content/content-article.test.ts
  - frontend/src/tests/content/encyclopedia-normalize.test.ts
  - reports/reviews/goldfish_review_20261208.md
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - bug H1 da enciclopedia corrigido -- normalizador apara linhas em branco apos
    o frontmatter antes de remover o H1 duplicado; teste novo cobre
    frontmatter+branco+H1 e variante colada
  - extrator unico de TOC em heading-slugger (fence-aware, com dedup) consumido
    por content-article, TableOfContents e encyclopedia; slugifyHeading
    divergente aposentado e expectativa do teste corrigida para o slug real do
    github-slugger, com casos de duplicados e fences
  - scroll-padding-top global no html a partir de --header-height;
    HeadingWithCopy virou botao focavel separado (heading nao clicavel, sem
    translate no hover) com catch no clipboard e scroll-mt proprio
  - regioes rolaveis de tabela, diagrama mermaid e fallback em codigo focaveis
    com role region rotulado
  - indice da Biblioteca -- busca sem acentos via NFD nos dois lados incluindo
    topics e formatTags preservados no mapeamento editorial, label sr-only,
    input text-base no mobile, limpar com aria-label e alvo minimo, abas com
    aria-pressed e rotulo completo, contagem aria-live, empty-state com reset,
    descricao em 2 linhas com title e cor do icone derivada da categoria
  - validacao dirigida -- 22 testes verdes (content-article,
    encyclopedia-normalize, navigation-and-sitemap), typecheck e eslint exit 0
    nos tocados
nao_verificado:
  - suite completa e gate CWV (rodam no fechamento da rodada de fatias)
  - Fatias 2 a 4 e fila editorial (proximos commits)
revisoes_de_ancora:
  - registro: auditoria-2026-10-02-frontend-sota-subagents
    caminhos:
    - frontend/src/app/globals.css
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: auditoria-2026-10-08-integralidade-frontend
    caminhos:
    - frontend/src/app/globals.css
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-14-pagina-icm-contra-a-mesa-real
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-23-auditoria-frontend-backend-e-laya
    caminhos:
    - frontend/src/app/globals.css
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
    - frontend/src/app/globals.css
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor
    caminhos:
    - frontend/src/app/globals.css
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-10-02-frontend-sota-harmonizacao
    caminhos:
    - frontend/src/app/globals.css
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-10-08-remediacao-e-evolucao-frontend
    caminhos:
    - frontend/src/app/globals.css
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-11-28-dashboard-files-ecossistema-cloud
    caminhos:
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-12-publicacao-artigo-genealogia-solvers-biblioteca
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
    caminhos:
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-18-integracao-referencial-aula12-e-downward-drift
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: 2026-09-22-auditoria-frontend-4-itens
    caminhos:
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-05-layout-espacial-formatacao-bb-e-icmev-rp
    caminhos:
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-08-auditoria-e-evolucao-frontend
    caminhos:
    - frontend/src/app/globals.css
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
    - frontend/src/app/globals.css
    - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
    caminhos:
    - frontend/src/app/globals.css
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
    - frontend/src/app/globals.css
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-24-ci-verde-e-otimizacao-suites
    caminhos:
    - frontend/src/app/globals.css
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
    - frontend/src/app/globals.css
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
    - frontend/src/lib/encyclopedia.ts
    - frontend/src/lib/heading-slugger.ts
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    - frontend/src/components/ui/layout/TableOfContents.tsx
    - frontend/src/lib/encyclopedia.ts
    - frontend/src/lib/heading-slugger.ts
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-m13b-m17-m21-m22
    caminhos:
    - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-frontend-goldfish-o1-o6
    caminhos:
    - frontend/src/lib/content-article.ts
    - frontend/src/lib/editorial-catalog.ts
    parecer: "Fatia 1 do Goldfish Biblioteca em componentes compartilhados (2026-12-08, aprovacao do Tier 0); correcoes de contrato com testes, nenhuma declaracao anterior invalidada."
---

# REGISTRO 2026-12-08 — Goldfish Biblioteca, Fatia 1

Primeira fatia da sequencia aprovada pelo Tier 0 a partir do relatorio Goldfish
de 2026-12-08: somente componentes compartilhados, sem tocar corpo de artigo.
Corrige o H1 duplicado das 11 obras da enciclopedia, aposenta o slugifier
divergente em favor do extrator unico ciente de fences, da ancora de TOC o
respiro do header fixo, torna a copia de link por heading acessivel por teclado
e da a busca do indice normalizacao sem acentos, topics pesquisaveis e semantica
completa.
