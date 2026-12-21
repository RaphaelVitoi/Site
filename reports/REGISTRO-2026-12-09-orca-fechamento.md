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
