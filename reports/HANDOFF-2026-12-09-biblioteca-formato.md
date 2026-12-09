---
id: handoff-2026-12-09-biblioteca-formato
tipo: handoff
escopo:
  Site -- Biblioteca e paginas de conteudo no formato dimensional da
  /aulas/leitura-icm (rail 1600, painel cheio lg:p-16, secao cerimonial), lote
  SonarLint/Tailwind um por um e atualizacao de dependencias
  (fastapi/regex/hypothesis/schemathesis/knip/PowerShell 7.7.1)
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-09T15:14:31-03:00"
atualizado_em: "2026-12-09T15:14:31-03:00"
commit: HEAD
classes:
  - interno
caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  - DESIGN.md
  - frontend/src/app/(public)/aulas/[slug]/page.tsx
  - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
  - frontend/src/app/(public)/biblioteca/axioma-ev-fold-dinamico/page.tsx
  - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
  - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
  - frontend/src/app/(public)/biblioteca/entendendo-o-icm-e-suas-heuristicas/page.tsx
  - frontend/src/app/(public)/biblioteca/estado-da-arte/page.tsx
  - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
  - frontend/src/app/(public)/biblioteca/exegese-da-decisao/page.tsx
  - frontend/src/app/(public)/biblioteca/falacia-equilibrio-pedagogia/page.tsx
  - frontend/src/app/(public)/biblioteca/fator-psi-maluquice-humana/page.tsx
  - frontend/src/app/(public)/biblioteca/genealogia-dos-solvers-claudico-a-pluribus/page.tsx
  - frontend/src/app/(public)/biblioteca/geometria-do-risco/page.tsx
  - frontend/src/app/(public)/biblioteca/hermeneutica-blefe/page.tsx
  - frontend/src/app/(public)/biblioteca/heuristica-icm-pos-flop-aula/page.tsx
  - frontend/src/app/(public)/biblioteca/hierarquia-da-decisao/page.tsx
  - frontend/src/app/(public)/biblioteca/icm-contra-a-mesa-real/page.tsx
  - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
  - frontend/src/app/(public)/biblioteca/laboratorio-chipev-vs-icmev/page.tsx
  - frontend/src/app/(public)/biblioteca/manifesto-sota-axiomas/page.tsx
  - frontend/src/app/(public)/biblioteca/motor-diluicao/page.tsx
  - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
  - frontend/src/app/(public)/biblioteca/page.tsx
  - frontend/src/app/(public)/biblioteca/paradoxo-valuation/page.tsx
  - frontend/src/app/(public)/biblioteca/psicologia-high-stakes/page.tsx
  - frontend/src/app/(public)/biblioteca/risco-de-ressurreicao/page.tsx
  - frontend/src/app/(public)/biblioteca/smart-sniper/page.tsx
  - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
  - frontend/src/app/(public)/biblioteca/teto-equidade-river-icm/page.tsx
  - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
  - frontend/src/app/(public)/biblioteca/validacao-smart-sniper/page.tsx
  - frontend/src/app/(public)/biblioteca/voce-aprende-poker-errado/page.tsx
  - frontend/src/app/globals.css
  - frontend/src/components/files/viewer/MarkdownAndReaderViewers.tsx
  - frontend/src/components/pmev/benchmark/benchmark.module.css
  - frontend/src/components/simulator/panels/PerspectivePanel.tsx
  - frontend/src/components/simulator/panels/WasmTelemetryWidget.tsx
  - frontend/src/components/simulator/ui/PerspectiveChart.tsx
  - frontend/src/components/simulator/ui/ProspectRiskCorridorWidget.tsx
  - frontend/src/components/simulator/ui/SelectBtn.tsx
  - frontend/src/components/ui/layout/ArticleShell.tsx
  - frontend/src/components/ui/layout/SotaMarkdown.tsx
  - frontend/src/components/ui/layout/TableOfContents.tsx
  - frontend/src/lib/editorial-catalog.ts
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - scripts/ops/avaliar_impacto_sessao.py
  - uv.lock
verificado:
  - tsc -p tsconfig.audit.json exit 0 (apos restauracao do id opcional no
    SotaMarkdown, TS2322 medido e revertido)
  - jest 6 suites / 43 testes verdes (sotaMarkdownMermaid, sotaMarkdownImg,
    navigation-and-sitemap, page, masterTableAndSpatialControls,
    UniversalDocumentViewer)
  - pytest tests/test_sota_deps_roi_2026_11.py 16/16 e
    tests/test_session_impact_evaluator.py 17/17 exit 0
  - eslint 0 erros sobre os 44 arquivos alterados; prettier limpo nos tocados (2
    warns pre-existentes no HEAD medidos por git show)
  - next build exit 0 nos tres lotes; CSS compilado conferido (--measure-wide,
    clamp do h2, left-10.25, ausencia de sota-article-rail/sota-panel-reading)
  - knip 6.55.0 -- achados identicos ao baseline 6.53 (1 arquivo, 4 tipos, 2
    hints, exit 1); VirtualAlloc inicial = flake, rerun limpo
  - uv lock/sync -- fastapi 0.166.0, regex 2026.12.8, hypothesis 6.170.35,
    schemathesis 4.35.3 instalados; extras restaurados com --all-extras
  - saude_da_malha.py exit 0 (1 sinal info -- portao de calibracao aberto, nao
    bloqueia)
  - winget -- PowerShell 7.7.1.0 instalado; host da sessao segue 7.7.0 ate
    reiniciar
nao_verificado:
  - inspecao visual em navegador das pages reformuladas (dev server :3000 e do
    autor; nao tocado)
  - SonarLint em si (sem CLI no ambiente) -- S6845 mantido de proposito
    (tabIndex em regiao rolavel e requisito de teclado); S6853 mitigado com
    aria-label, pode persistir como falso positivo
  - CI remoto apos push (gate local nao e CI)
  - calibracao formal -- nenhum score fornecido pelo usuario nesta sessao;
    evento nao criado, portao aberto com 3 sessoes (pendente de arbitragem do
    Tier 0)
revisoes_de_ancora:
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
    parecer:
      "Superado por ordem do Tier 0 em 2026-12-09 (formato dimensional da leitura-icm): o rail 75rem/coluna 804 e o trilho de artigo intermediario sao substituidos por rail 1600/painel cheio/medida-wide; a medicao anterior fica preservada como historico, nao como padrao vigente."
  - registro: registro-2026-12-08-goldfish-fatia2
    caminhos:
      - frontend/src/components/ui/layout/ArticleShell.tsx
      - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
      - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
      - frontend/src/app/(public)/biblioteca/page.tsx
    parecer:
      "Compatibilidade preservada: categorias derivadas do catalogo e SEO seguem derivados; mudancas sao de apresentacao (trilho/painel/indice), sem tocar derivacao nem titulos."
  - registro: registro-2026-12-08-goldfish-fatia3
    caminhos:
      - frontend/src/components/ui/layout/ArticleShell.tsx
      - frontend/src/components/ui/layout/TableOfContents.tsx
    parecer:
      "Slots toc/prevNext preservados; toc deixa de virar aside e passa a indice inline recolhivel acima do corpo (formato do modelo), sem mudar o contrato de entrada do shell."
  - registro: registro-2026-12-07-frontend-goldfish-o1-o6
    caminhos:
      - frontend/src/components/ui/layout/ArticleShell.tsx
      - frontend/src/lib/editorial-catalog.ts
    parecer:
      "Tokens SOTA preservados (globals segue SSOT); a remocao de .sota-article-rail/.sota-panel-reading/.reading-col aposenta classes criadas nesta sessao e sem consumidores, sem tocar nos tokens Goldfish."
  - registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: auditoria-2026-08-31-integridade-e-integracao-antigravity
    caminhos:
      - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
      - frontend/src/app/(public)/biblioteca/heuristica-icm-pos-flop-aula/page.tsx
      - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: auditoria-cwv-lighthouse-2026-09-01
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: auditoria-2026-10-02-frontend-sota-subagents
    caminhos:
      - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
      - frontend/src/app/globals.css
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: auditoria-2026-10-08-integralidade-backend
    caminhos:
      - requirements.txt
      - pyproject.toml
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: auditoria-2026-10-08-integralidade-frontend
    caminhos:
      - frontend/src/app/globals.css
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
    caminhos:
      - pyproject.toml
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-09-14-pagina-icm-contra-a-mesa-real
    caminhos:
      - frontend/src/app/(public)/biblioteca/icm-contra-a-mesa-real/page.tsx
      - frontend/src/app/(public)/biblioteca/page.tsx
      - frontend/src/components/pmev/benchmark/benchmark.module.css
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-09-23-auditoria-frontend-backend-e-laya
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
      - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
      - frontend/src/app/globals.css
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-09-25-governanca-pools-openrouter-e-impacto
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-10-02-frontend-sota-harmonizacao
    caminhos:
      - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
      - frontend/src/app/globals.css
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - requirements.txt
      - package-lock.json
      - pyproject.toml
      - scripts/ops/avaliar_impacto_sessao.py
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-10-08-remediacao-e-evolucao-frontend
    caminhos:
      - frontend/src/app/globals.css
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
    caminhos:
      - requirements.txt
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-11-14-evolucao-skill-impacto-e-calibracao
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - requirements.txt
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - requirements.txt
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
    caminhos:
      - requirements.txt
      - package-lock.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-11-28-dashboard-files-ecossistema-cloud
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-11-29-deps-calibracao-e-hub-files
    caminhos:
      - requirements.txt
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-12-06-code-mode-e-turbo-2-11-14
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: handoff-2026-12-07-tinsel-nascimento-soul-blindagens
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
      - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: plano-laya-integracao-s1s2-pmev-2026-09-20
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev
    caminhos:
      - package-lock.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-04-refinamento-sota-radar-telemetria-scanner-e-mcps
    caminhos:
      - frontend/src/components/simulator/ui/SelectBtn.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-07-padronizacao-sistemica-markdownlint
    caminhos:
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-09-actionlint-e-a-fronteira-do-submodulo
    caminhos:
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-09-prisma-generate-e-o-typecheck-do-ci
    caminhos:
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-09-remediacao-dependabot-httpx2
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-10-importacao-visivel-hh-hrc
    caminhos:
      - package-lock.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-10-publicacao-inputs-mtt
    caminhos:
      - package-lock.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-12-publicacao-artigo-genealogia-solvers-biblioteca
    caminhos:
      - frontend/src/app/(public)/biblioteca/genealogia-dos-solvers-claudico-a-pluribus/page.tsx
      - frontend/src/app/(public)/biblioteca/page.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-12-saneamento-linter-e-reconciliacao-de-ancoras
    caminhos:
      - frontend/src/app/(public)/aulas/[slug]/page.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
    caminhos:
      - package-lock.json
      - package.json
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
      - package-lock.json
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-14-saneamento-linters-pmev-e-engines
    caminhos:
      - frontend/src/app/(public)/biblioteca/estruturas-de-torneio/page.tsx
      - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
      - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
      - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global
    caminhos:
      - frontend/src/app/(public)/biblioteca/estado-da-arte/page.tsx
      - frontend/src/app/(public)/biblioteca/laboratorio-chipev-vs-icmev/page.tsx
      - frontend/src/app/(public)/biblioteca/page.tsx
      - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
      - frontend/src/app/(public)/biblioteca/teto-equidade-river-icm/page.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-18-integracao-referencial-aula12-e-downward-drift
    caminhos:
      - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
      - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
      - frontend/src/app/(public)/biblioteca/page.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes
    caminhos:
      - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
      - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
      - frontend/src/components/simulator/panels/WasmTelemetryWidget.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: 2026-09-22-auditoria-frontend-4-itens
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-09-25-skill-avaliacao-impacto-sessao
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-04-remediacao-dependabot-pypdf
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
    caminhos:
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system
    caminhos:
      - DESIGN.md
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-05-layout-espacial-formatacao-bb-e-icmev-rp
    caminhos:
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-08-auditoria-e-evolucao-frontend
    caminhos:
      - frontend/src/app/globals.css
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - package-lock.json
      - pyproject.toml
      - scripts/ops/avaliar_impacto_sessao.py
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
    caminhos:
      - package-lock.json
      - package.json
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade
    caminhos:
      - frontend/src/components/pmev/benchmark/benchmark.module.css
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
    caminhos:
      - pyproject.toml
      - scripts/ops/avaliar_impacto_sessao.py
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
    caminhos:
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
      - frontend/src/app/globals.css
      - frontend/src/components/pmev/benchmark/benchmark.module.css
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-20-saneamento-quality-gate-ascii-e-reconciliacao-de-ancoras
    caminhos:
      - DESIGN.md
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
    caminhos:
      - frontend/src/app/globals.css
      - frontend/src/components/pmev/benchmark/benchmark.module.css
      - package-lock.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
    caminhos:
      - package.json
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
    caminhos:
      - package-lock.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
    caminhos:
      - package-lock.json
      - package.json
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
    caminhos:
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
    caminhos:
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-01-elevacao-estetica-sota-otimizacao-endpoints-e-reconciliacao
    caminhos:
      - frontend/src/components/simulator/ui/ProspectRiskCorridorWidget.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
    caminhos:
      - pyproject.toml
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
      - requirements.txt
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
    caminhos:
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
    caminhos:
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
    caminhos:
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-08-refinamento-sonarlint-e-code-review-triage
    caminhos:
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-08-saneamento-code-review-triage
    caminhos:
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-10-google-genai-3-1-0
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Lock regenerado somente nos quatro pacotes atualizados nesta sessao; demais resolucoes intactas (diff conferido)."
  - registro: registro-2026-11-10-lock-bundle-analyzer-16-4-6
    caminhos:
      - package-lock.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
    caminhos:
      - requirements.txt
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
    caminhos:
      - requirements.txt
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
    caminhos:
      - requirements.txt
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
    caminhos:
      - pyproject.toml
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-12-review-sweeps-endurecimento-sota
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
    caminhos:
      - pyproject.toml
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - scripts/ops/avaliar_impacto_sessao.py
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-14-evolucao-skill-impacto-sessao
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
    caminhos:
      - package.json
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-17-elevacao-deps-google-genai-openai
    caminhos:
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Lock regenerado somente nos quatro pacotes atualizados nesta sessao; demais resolucoes intactas (diff conferido)."
  - registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
    caminhos:
      - package-lock.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-17-fase-3-backend-estrutural-sota
    caminhos:
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
      - package.json
      - pyproject.toml
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
    caminhos:
      - requirements.txt
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Lock regenerado somente nos quatro pacotes atualizados nesta sessao; demais resolucoes intactas (diff conferido)."
  - registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
    caminhos:
      - requirements.txt
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - frontend/src/app/(public)/biblioteca/[slug]/page.tsx
      - frontend/src/app/(public)/biblioteca/icm-contra-a-mesa-real/page.tsx
      - frontend/src/app/globals.css
      - frontend/src/components/simulator/panels/WasmTelemetryWidget.tsx
      - requirements.txt
      - package-lock.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - requirements.txt
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - requirements.txt
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-24-ci-verde-e-otimizacao-suites
    caminhos:
      - frontend/src/app/globals.css
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
      - requirements.txt
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-24-seguranca-github-codeql-dependabot-knip
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
    caminhos:
      - requirements.txt
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
    caminhos:
      - requirements.txt
      - package-lock.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
      - frontend/src/app/globals.css
      - package-lock.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
    caminhos:
      - requirements.txt
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-03-next-16-5-e-analyzer-turbopack
    caminhos:
      - package-lock.json
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
    caminhos:
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
    caminhos:
      - requirements.txt
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-06-fase1-modularizacao-e-deps
    caminhos:
      - requirements.txt
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-06-fase3-matrix-free-pbs-viewer
    caminhos:
      - frontend/src/components/files/viewer/MarkdownAndReaderViewers.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
      - requirements.txt
      - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
      - frontend/src/app/(public)/aulas/[slug]/page.tsx
      - frontend/src/app/(public)/biblioteca/axioma-ev-fold-dinamico/page.tsx
      - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
      - frontend/src/app/(public)/biblioteca/enciclopedia/[slug]/page.tsx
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
      - frontend/src/components/ui/layout/TableOfContents.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-07-auditoria-quinzenal-integral
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
      - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-07-cosmovisao-agregacao-tinsel
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-07-identidade-tinsel-alpha-free
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
      - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-07-m13b-m17-m21-m22
    caminhos:
      - DESIGN.md
      - frontend/src/app/(public)/biblioteca/page.tsx
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-07-recomendacoes-fechamento-e-impacto-avancado
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-07-sonarlint-12achados-deps
    caminhos:
      - pyproject.toml
      - scripts/ops/avaliar_impacto_sessao.py
      - uv.lock
    parecer:
      "Caminhos tocados por padronizacao de apresentacao/deps nesta sessao; declaracao anterior preservada nos limites do diff conferido."
  - registro: registro-2026-12-08-coerencia-pmev
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
      - frontend/src/components/simulator/panels/PerspectivePanel.tsx
      - frontend/src/components/simulator/panels/WasmTelemetryWidget.tsx
      - frontend/src/components/simulator/ui/PerspectiveChart.tsx
      - frontend/src/components/simulator/ui/ProspectRiskCorridorWidget.tsx
    parecer:
      "Toques de lint/a11y no painel (aria-label, classes canonicas, borda deduplicada) sem mudar comportamento nem telemetria."
  - registro: registro-2026-12-08-criterio-skill-metacognicao
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-cwv-watchdog-curas
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-equipe-virtus-operacao-espelho
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-goldfish-biblioteca
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-goldfish-editorial
    caminhos:
      - frontend/src/app/(public)/biblioteca/downward-drift-sota/page.tsx
      - frontend/src/app/(public)/biblioteca/estado-da-arte/page.tsx
      - frontend/src/app/(public)/biblioteca/falacia-equilibrio-pedagogia/page.tsx
      - frontend/src/app/(public)/biblioteca/insolvencia-das-pot-odds/page.tsx
      - frontend/src/app/(public)/biblioteca/manifesto-sota-axiomas/page.tsx
      - frontend/src/app/(public)/biblioteca/nos-de-calibragem/page.tsx
      - frontend/src/app/(public)/biblioteca/teoria-da-perspectiva/page.tsx
      - frontend/src/app/(public)/biblioteca/toy-games/page.tsx
      - frontend/src/lib/editorial-catalog.ts
    parecer:
      "Apresentacao editorial padronizada no formato dimensional do modelo; hierarquia editorial preservada e descricoes do SSOT revisadas sem tocar titulos/slugs."
  - registro: registro-2026-12-08-goldfish-fatia1
    caminhos:
      - frontend/src/app/(public)/biblioteca/page.tsx
      - frontend/src/app/globals.css
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
      - frontend/src/components/ui/layout/TableOfContents.tsx
      - frontend/src/lib/editorial-catalog.ts
    parecer:
      "Contratos preservados (slugger unico, busca acessivel, H1 unico); globals e SotaMarkdown refinados no sistema editorial da sessao."
  - registro: registro-2026-12-08-goldfish-fatia4
    caminhos:
      - frontend/src/app/(public)/biblioteca/page.tsx
    parecer:
      "Derivacao de categorias e contagens intacta; mudancas apenas de apresentacao no indice."
  - registro: registro-2026-12-08-google-genai-3-8-0
    caminhos:
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Lock regenerado somente nos quatro pacotes atualizados nesta sessao; demais resolucoes intactas (diff conferido)."
  - registro: registro-2026-12-08-handoff-canonico
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-impacto-avancado
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-impacto-pos-handoff
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-padrao-radar-abas
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-painel-ponte
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-refinamento-pmev
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
      - frontend/src/components/simulator/panels/PerspectivePanel.tsx
      - frontend/src/components/simulator/ui/ProspectRiskCorridorWidget.tsx
    parecer:
      "Toques de lint/a11y no painel (aria-label, classes canonicas, borda deduplicada) sem mudar comportamento nem telemetria."
  - registro: registro-2026-12-08-reforco-calibrado
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-review-findings-avaliador
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "Refactor de complexidade cognitiva com comportamento identico; suite dedicada verde (17/17)."
  - registro: registro-2026-12-08-ritual-2330-aeris
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-skill-fractal-delegation
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-snapshot-saude-e-paralelismo
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer:
      "Memoria append-only: notas de 2026-12-09 adicionadas ao final, sem reescrever declaracoes anteriores; registro nao invalidado."
  - registro: registro-2026-12-08-sonar-a11y-deps
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
      - pyproject.toml
      - uv.lock
      - requirements.txt
    parecer:
      "Dependencias atualizadas em micro-bumps com lock/sync validados; pisos sobem e contratos permanecem."
  - registro: registro-2026-12-08-sonar-s1940-bundle-analyzer-16-5-1
    caminhos:
      - package-lock.json
      - package.json
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "Dependencias atualizadas em micro-bumps com lock/sync validados; pisos sobem e contratos permanecem."
  - registro: registro-2026-12-09-orca-fechamento
    caminhos:
      - frontend/src/components/ui/layout/ArticleShell.tsx
      - frontend/src/components/ui/layout/SotaMarkdown.tsx
    parecer:
      "Shell evolui para o formato dimensional do modelo por ordem do Tier 0; slots toc/prevNext e contratos preservados."
  - registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
    caminhos:
      - requirements.txt
      - pyproject.toml
      - uv.lock
    parecer:
      "Lock regenerado somente nos quatro pacotes atualizados nesta sessao; demais resolucoes intactas (diff conferido)."
  - registro: spec-2026-12-06-code-mode-gateway
    caminhos:
      - pyproject.toml
    parecer:
      "Lock regenerado somente nos quatro pacotes atualizados nesta sessao; demais resolucoes intactas (diff conferido)."
  - registro: plan-dependency-boundary-reconciliation-2026-09-01
    caminhos:
      - requirements.txt
      - pyproject.toml
      - uv.lock
    parecer:
      "Fronteiras de dependencia preservadas: pisos sobem em micro-bumps com lock/sync validados por testes; nenhum canal de instalacao alterado."
  - registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
    caminhos:
      - requirements.txt
    parecer:
      "Pisos do requirements.txt harmonizados com o pyproject nesta sessao (fastapi/regex); sincronia verificada por tests/test_requirements_sync.py (4/4)."
  - registro: plano-frentes-abertas-2026-09-08
    caminhos:
      - requirements.txt
    parecer:
      "Pisos do requirements.txt harmonizados com o pyproject nesta sessao (fastapi/regex); sincronia verificada por tests/test_requirements_sync.py (4/4)."
---

# HANDOFF 2026-12-09 — Biblioteca no formato dimensional, SonarLint e deps

**Condutor:** Tinsel Alpha Free [Tier 1] — `opencode`, modelo
`tinsel-alpha-free` (registro `data/agent_identities.json`,
ses_da42b4b1bffeqin5Tn9L9kxVNF, supervisão assistida). **Estado inicial:**
branch `master` em `b4831fe5`, lote Orca unstaged de 31 arquivos (índice medido
vazio — premissa "staged" corrigida em voo) sobreposto a este trabalho.

## Completed

- **Formato dimensional das pages de conteúdo** (padrão `/aulas/leitura-icm`):
  auditoria page-by-page por script (rail/padding/medida/seção/aside nas 40
  pages); `ArticleShell` volta ao rail 1600 com índice inline recolhível (sem
  aside e sem vazio central), painéis principais normalizados para
  `p-8 sm:p-12 lg:p-16`, `h2` do `SotaMarkdown` em quebra de seção centrada na
  escala `sota-page-title`, prosa limitada a `--measure-wide` (1168px) —
  otimização didática sobre os ~1344px do modelo. `DESIGN.md` §Layout reescrito
  como referência canônica. Bespoke da Biblioteca alinhados (painéis cheios,
  prosa em medida-wide); `aulas/[slug]` no trilho do sistema;
  `icm-contra-a-mesa-real` com `wide` em 73rem.
- **Auditoria do lote Orca:** 23 remoções de `width=` conferidas arquivo a
  arquivo (todas com TOC, inertes sob a precedência do shell — zero regressão);
  prop `width` morta aposentada do `ArticleShell`; guarda `hasToc` na rota
  dinâmica e na Enciclopédia; 15 `max-w-[50.25rem]` tokenizados e depois
  absorvidos pela `--measure-wide`.
- **Texto (hub + SSOT):** revisão sóbria das descrições do
  `editorial-catalog.ts` (26) e dos textos do índice da Biblioteca; sistema
  editorial do Markdown (KaTeX emoldurado em escala nativa 1.21em, citação em
  serifa, separador de três pontos, filetes) em `globals.css`.
- **Lote SonarLint/Tailwind um por um:** S6772 (7), S6535 via `String.raw` no
  manifesto (bug real de render do LaTeX), S7924 (contraste da seleção), S6853
  mitigado com `aria-label`, S6819 (`<section>` em vez de `role=region`), S6551
  (guarda de tipo no `labelFormatter`), S3358 (ternário do TOC), S4782 (prop
  pública resolvida na raiz; handlers com `// NOSONAR` justificado), S3776
  (`_candidato_cdp` extraído), classes canônicas do Tailwind v4 em lote.
- **Dependências:** `pyproject.toml`/`uv.lock` — fastapi 0.166.0, regex
  2026.12.8, hypothesis 6.170.35, schemathesis 4.35.3 (lock sem churn
  transitivo); `uv sync --all-extras` restaurando o conjunto do venv após a poda
  de extras; knip `^6.53.0`→`^6.55.0` na raiz com achados idênticos ao baseline;
  PowerShell 7.7.1.0 instalado via winget (host atual segue 7.7.0 até
  reiniciar).

## In Progress

- Conferência visual fina pelo autor (capturas do topo de
  `/biblioteca/estruturas-de-torneio` e de uma bespoke lado a lado com a
  `leitura-icm`) — próximo passo determinístico do Tier 0/Tier 1 seguinte.
- Calibração formal: portão aberto com 3 sessões com feedback (medido em
  2026-12-08); nenhum score fornecido nesta sessão — evento não criado, pendente
  de arbitragem do Tier 0.

## Blocked / Failed

- Nada bloqueado. Falhas medidas e resolvidas no caminho: TS2322 ao tipar `id`
  como obrigatório nos handlers (revertido com NOSONAR justificado), quebra do
  teste de contratos por poda de extras no `uv sync` seco (restaurado com
  `--all-extras`), flake `VirtualAlloc` do knip sob carga (rerun limpo).

## Key Decisions

- `--measure-wide` (1168px) como teto único de prosa: replica o formato do
  modelo sem importar as linhas de ~140 caracteres dele.
- Índice inline recolhível substitui o aside com TOC: o vazio central era o
  defeito visual dominante nas capturas do Tier 0.
- S6845 mantido: `tabIndex` em região rolável é requisito de teclado; trocar
  `div[role=region]` por `<section aria-label>` resolve o S6819 sem perder isso.
- `String.raw` no manifesto em vez de remover escapes: remover quebraria o
  LaTeX; o raw preserva o significado e é o precedente das demais pages.
- Commit único do material da sessão (Orca + este trabalho + deps + sonar), por
  sobreposição de arquivos entre os lotes; stage por caminhos explícitos.

## Dependências e consumidores

`ArticleShell`/`SotaMarkdown`/`ContentPageHeader`/`TableOfContents` são a base
das 23 pages de shell da Biblioteca, da rota dinâmica `[slug]`, da Enciclopédia
e da rota dinâmica de aulas; `SotaMarkdown` também serve ao viewer de arquivos e
aos painéis do simulador (teto `--measure-wide` inócuo em containers estreitos,
verificado por construção + suítes). Nenhum contrato público removido além da
prop morta `width` (zero chamadores, medido) e das classes CSS sem uso
(`.sota-article-rail`, `.sota-panel-reading`, `.reading-col`, grep final
zerado).

## Avaliação de impacto da sessão (medida pré-commit, dirty = lote inteiro)

### Painel de Avaliacao de Impacto da Sessao (Agnostico Tier 1-2-3)

| Metrica de Impacto               | Valor Medido                              | Status / Observacao                                                              |
| :------------------------------- | :---------------------------------------- | :------------------------------------------------------------------------------- |
| **Entregas Git (12.0h)**         | **0 commits / 0 arq.**                    | +0/-0 linhas, branch `master`, dirty=51                                          |
| **CWV, A11y & Seguranca**        | **LCP 294.9ms / CLS 0.0002**              | TBT 32.5ms, axe=0, CVE crit/high=0, suite HEAD=False                             |
| **Economia de Tokens MCP (S1)**  | **-40.56%**                               | Capacidade S1 em regime (warmup descartado, 32 ferramentas) (overhead: 403.0 us) |
| **Ingress Fast-Path S1**         | **0.0826 ms** (82.6 us)                   | Triagem O(1) de tarefas sem compilar grafo                                       |
| **Passivo de Pendencias**        | **0 abertas** (0 vencidas, reducao: 0.0%) | Resolucao formal via M.O. 13.F                                                   |
| **Integridade do Ledger**        | **112 registros** (tail: `2e8bb234`)      | Portao: 3 sessoes (faltam 0, ref 2026-12-08, TimesFM: PROJECTION_ACTIVE)         |
| **Resolucao de Tarefas SQLite**  | **100.0%** (0/0)                          | pending=0 / failed=0                                                             |
| **Saude da Malha**               | **INFO** (0 alertas graves)               | 1 sinal(is) observado(s) via saude_da_malha.py                                   |
| **Pools OpenRouter Multi-Tier**  | **32 chaves** (32 ativas, score: 80.0)    | T1: 5 \| T2: 10 \| T3: 5 \| T4: 12 (0 bloq / 0 rev)                              |
| **Eficiencia Economica & Infra** | **21 locais / 23 identidades**            | Tier 1=22, Tier 2=1; Cotas Pro Tier 1 (Faixa.FLAT_FEE) prioritarias              |
| **Memoria Agentica Local**       | **63 notas** (site: 53)                   | repo ~/.gemini/memoria: 3 dirty, ultimo commit 2026-12-08                        |

Telemetria dos pools (`get_telemetry_summary`, agregada sem segredos): 32
chaves, score médio 80.0, T1=5/T2=10/T3=5/T4=12, 0 bloqueadas, 0 revogadas;
contadores da sessão zerados (attempts=0 em todas — nenhuma chamada de
inferência nesta sessão).

## Publicação

Este registro viaja no commit de fechamento da sessão (stage por caminhos
explícitos dos 52 arquivos acima + este handoff; hooks e gates da árvore no ato
do commit/push). Push autorizado pelo Tier 0 na ordem desta sessão; CI remoto é
verificado à parte após o push.
