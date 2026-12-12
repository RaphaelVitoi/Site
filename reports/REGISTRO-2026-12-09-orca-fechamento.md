---
id: registro-2026-12-09-orca-fechamento
tipo: registro
escopo:
  Site -- Fechamento das Sprints Orca 1-3, correcao Biblioteca pos-Goldfish pela
  equipe, lib trailing-dot + guarda fail-open, caracterizacao telemetry do hop
  supervisionado e documentacao do modo marionetista
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T21:45:37-03:00"
atualizado_em: "2026-12-12T12:31:30-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/components/ui/layout/ArticleShell.tsx
  - frontend/src/components/ui/layout/SotaMarkdown.tsx
  - frontend/src/lib/heading-slugger.ts
  - frontend/src/lib/markdown-url-policy.ts
  - frontend/src/lib/markdown-url-policy.test.ts
  - frontend/src/lib/telemetry-client.test.ts
  - frontend/src/tests/content/heading-slugger.test.ts
  - .agents/skills/marionetista/SKILL.md
  - reports/orca-team-test-2026-12-08/biblioteca-correcao-run.md
  - reports/orca-team-test-2026-12-08/marionetista-board.md
  - reports/orca-team-test-2026-12-08/marionetista-sprint1-index.md
  - reports/orca-team-test-2026-12-08/marionetista-t20-skeleton-draft.md
  - reports/orca-team-test-2026-12-08/marionetista-t6-matrix.md
  - reports/orca-team-test-2026-12-08/sprint2-t10-comparison.md
  - reports/orca-team-test-2026-12-08/t14-idempotency-evidence.md
  - data/agents_manifest.json
  - skills_library/index.json
  - tests/test_skills_library_icm.py
  - .claude/agents/chico.md
verificado:
  - Biblioteca pos-Goldfish corrigida pela equipe Orca sob gate do Ars --
    ancoras TOC 15 quebradas para 0, KaTeX rolavel em 390px sob threshold
    arbitrado, painel de artigo com TOC 500px para 804px em 1920
  - markdown-url-policy -- trailing-dot normalizado (1 ponto, aprovacao
    somente-escopo do gate T11) e guarda fail-open TAB/LF/CR/backslash crus
    rejeitados antes do parser, preservando %encoded
  - telemetry -- caracterizacao teste-only da fronteira 60KiB aprovada no gate
    S3.3, patch do filho aplicado na arvore (T18) neste fechamento
  - processo -- Sprints 1-3 completas nos registros dos runs dedicados; T10
    registro-vs-mailbox medido (sprint2-t10-comparison.md); T13 com 0 wakes por
    checkpoint vs baseline 21; idempotencia T14 PASS ramo B
  - validacao deste fechamento -- jest dirigido dos 3 fronts alterados (slugger
    10, markdown-url-policy e telemetry-client) verde na arvore final
nao_verificado:
  - answered_at de ask em registro consultavel (atribuicao parcial nomeada;
    entrega depende de coordinator vinculado na sessao do disparo)
  - coordinator_handle preenchido no registro do run (vinculo por sessao)
  - consumidores/runtime em navegador das mudancas de lib (validacao por jest,
    eslint, diff e grep de consumidores; sem inspecao visual nova)
  - baseline visual do KaTeX inline em 390px (scroll medido; baseline nao)
revisoes_de_ancora:
  - registro: registro-2026-12-09-orca-fechamento
    caminhos:
      - data/agents_manifest.json
      - skills_library/index.json
      - tests/test_skills_library_icm.py
    parecer:
      "Revisao 2026-12-12 (commit Monte Carlo integrado): manifesto, indice e
      teste de paridade ganham a skill montecarlo-integrada (censo local 16->17
      nos asserts, via sync_skills_library --write); declaracoes deste registro
      intactas — mudanca aditiva de inventario, nenhum sentido alterado."
  - registro: registro-2026-12-08-goldfish-fatia3
    caminhos:
      - frontend/src/components/ui/layout/ArticleShell.tsx
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1):
      ArticleShell ganha trilho 75rem com TOC e comentario de precedencia de
      width; default full inalterado."
  - registro: registro-2026-12-08-goldfish-fatia2
    caminhos:
      - frontend/src/components/ui/layout/ArticleShell.tsx
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): mesma
      revisao de shell da Fatia 3; declaracao anterior nao invalidada."
  - registro: registro-2026-12-07-frontend-goldfish-o1-o6
    caminhos:
      - frontend/src/components/ui/layout/ArticleShell.tsx
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): trilho com
      TOC 75rem medido em navegador (coluna 804px em 1920); parecer anterior nao
      invalidado."
  - registro: registro-2026-12-08-goldfish-fatia1
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
      - frontend/src/lib/heading-slugger.ts
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): slug do
      TOC alinhado ao id renderizado (spans matematicos verbatim, underscore
      intrapalavra preservado); SotaMarkdown com rolagem interna do KaTeX em
      telas estreitas."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
      - frontend/src/lib/heading-slugger.ts
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): mesma
      revisao de slug da Fatia 1; declaracao anterior nao invalidada."
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
      - frontend/src/lib/heading-slugger.ts
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): mesma
      revisao de slug da Fatia 1; declaracao anterior nao invalidada."
  - registro: auditoria-2026-10-08-integralidade-frontend
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1):
      SotaMarkdown ganha rolagem interna do KaTeX em telas estreitas; declaracao
      anterior nao invalidada."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): mesma
      revisao KaTeX da auditoria; declaracao anterior nao invalidada."
  - registro: handoff-2026-10-08-remediacao-e-evolucao-frontend
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): mesma
      revisao KaTeX da auditoria; declaracao anterior nao invalidada."
  - registro: handoff-2026-11-28-dashboard-files-ecossistema-cloud
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): mesma
      revisao KaTeX da auditoria; declaracao anterior nao invalidada."
  - registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): mesma
      revisao KaTeX da auditoria; declaracao anterior nao invalidada."
  - registro: 2026-09-22-auditoria-frontend-4-itens
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): mesma
      revisao KaTeX da auditoria; declaracao anterior nao invalidada."
  - registro: registro-2026-10-05-layout-espacial-formatacao-bb-e-icmev-rp
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): mesma
      revisao KaTeX da auditoria; declaracao anterior nao invalidada."
  - registro: registro-2026-10-08-auditoria-e-evolucao-frontend
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): mesma
      revisao KaTeX da auditoria; declaracao anterior nao invalidada."
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): mesma
      revisao KaTeX da auditoria; declaracao anterior nao invalidada."
  - registro: registro-2026-12-09-orca-fechamento
    caminhos:
      - frontend/src/lib/markdown-url-policy.ts
      - frontend/src/lib/markdown-url-policy.test.ts
      - frontend/src/lib/telemetry-client.test.ts
      - .agents/skills/marionetista/SKILL.md
      - reports/orca-team-test-2026-12-08/biblioteca-correcao-run.md
      - reports/orca-team-test-2026-12-08/marionetista-board.md
      - reports/orca-team-test-2026-12-08/marionetista-sprint1-index.md
      - reports/orca-team-test-2026-12-08/marionetista-t20-skeleton-draft.md
      - reports/orca-team-test-2026-12-08/marionetista-t6-matrix.md
      - reports/orca-team-test-2026-12-08/sprint2-t10-comparison.md
      - reports/orca-team-test-2026-12-08/t14-idempotency-evidence.md
      - data/agents_manifest.json
      - skills_library/index.json
      - tests/test_skills_library_icm.py
      - .claude/agents/chico.md
    parecer:
      "Auto-revisao do fechamento: este envelope declara os caminhos dos lotes
      lib/telemetry/docs e os revisa no mesmo commit de cada lote."
  - registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
    caminhos:
      - data/agents_manifest.json
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: auditoria-2026-09-03-trabalho-do-gemini-3-8-flash
    caminhos:
      - data/agents_manifest.json
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
    caminhos:
      - data/agents_manifest.json
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
    caminhos:
      - data/agents_manifest.json
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: handoff-2026-12-01-cosmovisao-modus-operandi-skills-hygiene
    caminhos:
      - data/agents_manifest.json
      - skills_library/index.json
      - tests/test_skills_library_icm.py
      - .claude/agents/chico.md
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-09-22-skill-handoff-e-calibracao
    caminhos:
      - data/agents_manifest.json
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-09-25-teto-de-commits-e-push-obrigatorio
    caminhos:
      - data/agents_manifest.json
      - .claude/agents/chico.md
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-10-06-strata-moe-125b-e-dashboard-nexus
    caminhos:
      - data/agents_manifest.json
      - .claude/agents/chico.md
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-10-08-skill-sota-server-lifecycle-warmup
    caminhos:
      - data/agents_manifest.json
      - .claude/agents/chico.md
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
      - data/agents_manifest.json
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
    caminhos:
      - data/agents_manifest.json
      - .claude/agents/chico.md
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-11-03-sincronizacao-e-correcao-frontmatter-skills-sota
    caminhos:
      - data/agents_manifest.json
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
      - data/agents_manifest.json
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
    caminhos:
      - skills_library/index.json
      - tests/test_skills_library_icm.py
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
    caminhos:
      - tests/test_skills_library_icm.py
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
    caminhos:
      - data/agents_manifest.json
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
      - .claude/agents/chico.md
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-12-05-calibracao-skills-sota
    caminhos:
      - data/agents_manifest.json
      - skills_library/index.json
      - tests/test_skills_library_icm.py
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-12-07-coherence-estado-arte-arquivados
    caminhos:
      - data/agents_manifest.json
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
  - registro: registro-2026-12-08-skill-fractal-delegation
    caminhos:
      - data/agents_manifest.json
      - skills_library/index.json
      - .claude/agents/chico.md
    parecer:
      "Fechamento Orca 2026-12-09 (ordem direta do Tier 0 ao Tier 1): declaracao
      da skill marionetista (manifesto, indice ICM, doc gerado) e contagem 16;
      declaracao anterior nao invalidada."
---

# REGISTRO 2026-12-09 — Fechamento Orca (Biblioteca, lib, telemetria, processo)

Fechamento direto do Tier 1 sob ordem expressa do Tier 0 ("feche voce mesmo o
que falta; nao use a equipe dessa vez"), apos as Sprints 1-3 operadas pela
equipe Orca em modo marionetista e o retorno a piramide canonica. Este envelope
ancora os quatro lotes do fechamento: correcao Biblioteca pos-Goldfish, lib
trailing-dot + guarda fail-open, caracterizacao telemetry integrada (T18) e a
documentacao de processo (skill marionetista como overlay de excecao sobre a
piramide, tabuleiro, matriz T6, indice Sprint 1, evidencia T14, comparacao T10 e
texto T20 fechado com secoes pipeline-3 e modelo aditivo incorporadas).

Residuos ajustados neste fechamento: gate textual do Ars sobre o T20 substituido
pela ordem direta registrada no proprio documento; T19 nao disparou por falta de
evidencia de ganho no orca.yaml; ask/coordinator_handle seguem como limitacoes
medidas do runtime, com workaround por sessao documentado na skill marionetista.
Migracao de protocolo permanece decisao separada, nao aprovada por este
registro.
