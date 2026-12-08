---
id: handoff-2026-12-07-auditoria-integral-e-correcoes
tipo: handoff
escopo: >-
  Site e raiz multiprojeto -- auditoria integral de governanca, documentacao,
  configuracoes, dependencias, roteamento de modelos, wiring backend/frontend e
  malha agentica, seguida da correcao dos portoes medidos, da realocacao da
  classe VERIFICACAO e da sincronizacao de manifests.
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T21:30:00-03:00"
atualizado_em: "2026-12-07T21:30:00-03:00"
commit: HEAD
classes: [interno, governanca, medido]
config_medida:
  sistema: "Windows (win32)"
  harness: "OpenCode"
  modelo: "tinsel-alpha-free"
  medido_em: "2026-12-07T21:30:00-03:00"
verificado:
  - "Ruff: 0 erros; 828 arquivos ja formatados (antes: 3 erros em
    tests/test_autonomy_scope_adapters.py)"
  - "Pyright: 0 erros, 0 warnings (antes: 2 erros em agents/execution.py)"
  - "TypeScript pelo comando exato do CI (npm run typecheck): 0 erros (antes: 2
    em biblioteca/page.tsx)"
  - "Jest: 124/124 suites e 805/805 testes (antes: 1 suite falhando por ESM de
    next-auth/react, com copy desatualizada escondida atras dela)"
  - "ESLint, Prettier (arquivos alterados) e Markdownlint (arquivos alterados):
    limpos"
  - "Suite Python integral via scripts/ops/suite_verde.py: verde e selada para a
    arvore d0731b61, cobertura 70,64% (piso 60)"
  - "Apos o sync das dependencias: 24 testes dirigidos verdes (requirements,
    pisos de runtime e config de editor) e uv lock --check exit 0"
  - "requirements.txt x [project.dependencies]: 46 = 46, zero divergencia
    (tests/test_requirements_sync.py)"
  - "Pools OpenRouter: 32 valores unicos (T1=5, T2=10, T3=5, T4=5, 7
    dedicadas/multimodais), score 80 em todas, zero bloqueadas, zero revogadas;
    nomes espelhados HKCU==HKLM"
  - "Runtime vivo: /health 200 com 19 agentes; paridade de rotas 55 paginas / 39
    APIs / 13 redirects"
nao_verificado:
  - "Suite integral com as versoes novas materializadas: o pre-commit desta
    operacao a executa; falha ali impede este handoff de ser publicado"
  - "frontend/Dockerfile com npm ci sem lockfile no contexto ./frontend
    permanece P0: exige ciclo medido com Docker, ausente no host"
  - "Build Next de producao, Playwright visual/qualidade, bundle budget,
    cwv_gate.ps1, builds Docker, deploy e chamadas reais a provedores nao
    executados"
  - "Validacao HTTP individual de cada chave nao executada; o inventario vem do
    Registro e da telemetria local"
  - "AUTH_SECRET ainda sem fonte no Registro; consolidacao pendente de janela do
    operador"
  - "Feedback de calibracao desta sessao: nenhum score numerico fornecido pelo
    Tier 0; nenhum evento criado -- elogio nao e nota"
revisoes_de_ancora:
  - registro: auditoria-2026-09-01-formatacao-ruff-e-ancoras
    caminhos:
      - .github/workflows/sota-ci.yml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
    caminhos:
      - docs/MCP_ECOSYSTEM_TOPOLOGY_2026.md
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: auditoria-2026-09-03-trabalho-do-gemini-3-8-flash
    caminhos:
      - llm/model_registry.py
      - llm/routing_policy.py
      - tests/test_routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: auditoria-2026-09-07-preludio-jules-astra-e-correcao-da-delegacao
    caminhos:
      - llm/model_registry.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
    caminhos:
      - requirements.txt
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
    caminhos:
      - .github/workflows/sota-ci.yml
      - llm/model_registry.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: auditoria-2026-09-29-elo-de-autonomia-entre-politica-e-runtime
    caminhos:
      - governance/KERNEL.md
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: auditoria-2026-10-08-integralidade-backend
    caminhos:
      - pyproject.toml
      - requirements.txt
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: auditoria-2026-12-02-documentos-canonicos
    caminhos:
      - README.md
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-09-09-ci-verde-e-as-seis-causas
    caminhos:
      - .github/workflows/sota-ci.yml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
    caminhos:
      - pyproject.toml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-09-14-pagina-icm-contra-a-mesa-real
    caminhos:
      - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
    caminhos:
      - agents/execution.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-09-25-pool-rotacional-gemini-flash-lite
    caminhos:
      - tests/test_gemini_pool.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-10-20-harmonizacao-tier1-gemini-38
    caminhos:
      - llm/model_registry.py
      - llm/routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - llm/model_registry.py
      - llm/routing_policy.py
      - pyproject.toml
      - requirements.txt
      - tests/test_gemini_pool.py
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
      - pyproject.toml
      - requirements.txt
      - tests/test_routing_policy.py
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
    caminhos:
      - llm/model_registry.py
      - llm/routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-11-29-deps-calibracao-e-hub-files
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: handoff-2026-12-06-code-mode-e-turbo-2-11-14
    caminhos:
      - Dockerfile
      - pyproject.toml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: plan-dependency-boundary-reconciliation-2026-09-01
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: plano-frentes-abertas-2026-09-08
    caminhos:
      - .github/workflows/sota-ci.yml
      - requirements.txt
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: plano-laya-integracao-s1s2-pmev-2026-09-20
    caminhos:
      - llm/model_registry.py
      - llm/routing_policy.py
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-07-delegacao-gemini-flash-lite-cinco-itens
    caminhos:
      - llm/model_registry.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-07-integracao-gpt6-astra-e-retirada-do-fable
    caminhos:
      - llm/model_registry.py
      - llm/routing_policy.py
      - tests/test_routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-07-promocao-do-duo-gemini-na-faixa-gratuita
    caminhos:
      - llm/routing_policy.py
      - tests/test_routing_policy.py
      - data/ESTADO_DE_ROTEAMENTO.json
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
    caminhos:
      - llm/model_registry.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-08-bindings-wasm-defasados
    caminhos:
      - .github/workflows/sota-ci.yml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-08-ruff-format-e-o-ci-vermelho
    caminhos:
      - llm/model_registry.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-09-actionlint-e-a-fronteira-do-submodulo
    caminhos:
      - .github/workflows/sota-ci.yml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-09-remediacao-dependabot-httpx2
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-12-publicacao-artigo-genealogia-solvers-biblioteca
    caminhos:
      - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
    caminhos:
      - requirements.txt
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-14-benchmark-icm-chipev-em-hand-history-e-next-env
    caminhos:
      - .github/workflows/sota-ci.yml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
    caminhos:
      - agents/execution.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global
    caminhos:
      - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-18-integracao-referencial-aula12-e-downward-drift
    caminhos:
      - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
    caminhos:
      - llm/model_registry.py
      - llm/routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
    caminhos:
      - llm/routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-09-25-pool-rotacional-gemini-flash-lite
    caminhos:
      - tests/test_gemini_pool.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-01-harmonizacao-malha-subagentes
    caminhos:
      - llm/routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-04-remediacao-dependabot-pypdf
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
    caminhos:
      - .github/workflows/sota-ci.yml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system
    caminhos:
      - .github/workflows/sota-ci.yml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-09-auditoria-governanca-e-remediacao-sota-v8-gold
    caminhos:
      - README.md
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-10-evolucao-malha-agentica-sota-v8-gold
    caminhos:
      - agents/execution.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
    caminhos:
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade
    caminhos:
      - llm/routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
      - README.md
      - llm/model_registry.py
      - llm/routing_policy.py
      - tests/test_routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-20-saneamento-quality-gate-ascii-e-reconciliacao-de-ancoras
    caminhos:
      - governance/KERNEL.md
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
    caminhos:
      - llm/routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-27-estabilizacao-completa-esteira-ci-github-actions
    caminhos:
      - tests/test_gemini_pool.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
    caminhos:
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
    caminhos:
      - pyproject.toml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
    caminhos:
      - .github/workflows/sota-ci.yml
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-08-harmonizacao-logs-testes-e-materializacao-submodulos
    caminhos:
      - tests/test_routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-10-google-genai-3-1-0
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
    caminhos:
      - pyproject.toml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-12-governanca-identidades-e-assinaturas
    caminhos:
      - llm/model_registry.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-12-review-sweeps-endurecimento-sota
    caminhos:
      - tests/test_gemini_pool.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
    caminhos:
      - pyproject.toml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
    caminhos:
      - llm/model_registry.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
    caminhos:
      - llm/routing_policy.py
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-14-llama-cpp-b12387-router-9931
    caminhos:
      - llm/routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
    caminhos:
      - llm/routing_policy.py
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
    caminhos:
      - llm/model_registry.py
      - llm/routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-15-malha-agentica-rotacao-hkcu-hklm
    caminhos:
      - agents/execution.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-15-saneamento-sonarlint-codeql-e-portoes
    caminhos:
      - agents/execution.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-17-elevacao-deps-google-genai-openai
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-17-fase-3-backend-estrutural-sota
    caminhos:
      - docker-compose.yml
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
      - .github/workflows/sota-ci.yml
      - README.md
      - pyproject.toml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
    caminhos:
      - .github/workflows/sota-ci.yml
      - README.md
      - pyproject.toml
      - requirements.txt
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
    caminhos:
      - llm/model_registry.py
      - llm/routing_policy.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - llm/model_registry.py
      - llm/routing_policy.py
      - pyproject.toml
      - requirements.txt
      - tests/test_gemini_pool.py
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-24-ci-verde-e-otimizacao-suites
    caminhos:
      - .github/workflows/sota-ci.yml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
      - pyproject.toml
      - requirements.txt
      - tests/test_routing_policy.py
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-24-seguranca-github-codeql-dependabot-knip
    caminhos:
      - .github/workflows/sota-ci.yml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-28-ci-extras-control-plane-llm-sdks
    caminhos:
      - .github/workflows/sota-ci.yml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-03-nexus-worker-read-only-cache-e-god-mode
    caminhos:
      - agents/execution.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-06-fase1-modularizacao-e-deps
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-06-nexus-orquestrador-routing-e-autonomia
    caminhos:
      - agents/execution.py
      - tests/test_gemini_pool.py
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
      - frontend/src/app/(public)/biblioteca/page.tsx
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: registro-2026-12-07-frontend-goldfish-o1-o6
    caminhos:
      - frontend/src/components/ui/layout/ArticleShell.tsx
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: spec-2026-12-06-code-mode-gateway
    caminhos:
      - pyproject.toml
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
  - registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
    caminhos:
      - Dockerfile
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer: >-
      Revisado em 2026-12-07 no commit que zera os portoes medidos, realoca VERIFICACAO e sincroniza dependencias. O caminho citado segue existindo e mantem seu papel; nenhuma regra, numero medido, decisao ou conclusao deste registro foi reescrita.
---

# HANDOFF 2026-12-07 -- Auditoria integral, correcoes e realocacao de VERIFICACAO

## Estado inicial e proposito

Auditoria integral pedida pelo Tier 0 sobre governanca, fundamentos canonicos
(COSMOVISAO e CLAUDE.md), documentacao, indices, memoria, configuracoes,
dependencias, engines, roteamento, wiring backend/frontend e malha agentica. O
fechamento entrega as correcoes que puderam ser medidas, preservando o que
depende de decisao soberana ou de um ciclo de medicao que o host nao permite.

Ponto de partida: HEAD f55e2299, arvore limpa, marcador de suite valido para a
arvore 89ee038e.

## Correcoes aplicadas

| Fronteira                                   | Defeito medido                                                        | Correcao                                                                                 |
| :------------------------------------------ | :-------------------------------------------------------------------- | :--------------------------------------------------------------------------------------- |
| agents/execution.py                         | dict[str, float] recebia str; object passado a SubagentMissionRequest | anotacao dict[str, float \\                                                              | str] nos 3 pontos e cast no call site |
| tests/test_autonomy_scope_adapters.py       | import duplicado e parametrize em string                              | import unico e tupla                                                                     |
| biblioteca/page.tsx                         | LibraryCategory nao importado; catalogo orfao                         | import do tipo e remocao do orfao                                                        |
| ArticleShell.tsx                            | prop opcional presente com undefined sob exactOptionalPropertyTypes   | spread condicional                                                                       |
| app-resilience.test.tsx                     | ESM de next-auth/react, usePathname nulo e copy desatualizada         | mocks e assercoes alinhadas ao componente atual                                          |
| Dockerfile                                  | COPY math de diretorio inexistente                                    | linha removida                                                                           |
| frontend/Dockerfile                         | standalone do Next herdava .env do app                                | runner apaga os .env antes de USER node                                                  |
| .dockerignore                               | padroes da raiz nao cobriam subdiretorios                             | **/node_modules, **/.next, _*/.env*, \**/dist-workers, \**/_.tsbuildinfo, **/**pycache** |
| docker-compose.yml                          | AUTH_SECRET_FILE sem leitor e mount tasks.db fora da fila real        | AUTH_SECRET/AUTH_URL por ambiente; mount removido                                        |
| .github/workflows/sota-ci.yml               | contagens em prosa desatualizadas                                     | numeros removidos; o comando e a fonte                                                   |
| README.md                                   | 49 paginas                                                            | 55 (paridade medida)                                                                     |
| governance/KERNEL.md                        | autonomy.json declarado nunca versionado                              | correcao datada: rastreado desde 2026-12-03 (861907dc)                                   |
| docs/MCP_ECOSYSTEM_TOPOLOGY_2026.md         | retrato historico lido como estado atual                              | nota de vigencia apontando para a raiz multiprojeto                                      |
| llm/routing_policy.py                       | conflito citava claude-sonnet-5; Faixa.GRATUITA x texto pago          | 5.5 e semantica do free tier explicitada                                                 |
| llm/model_registry.py                       | alias auto-referente                                                  | nota corrigida                                                                           |
| tests/test_servico_de_arquivo_2026_09_30.py | guarda exigia secret de arquivo no compose                            | guarda revisada: se existir, continua obrigado a estar bloqueado                         |
| pyproject.toml, requirements.txt, uv.lock   | pisos antigos de uvicorn, laya, hypothesis e schemathesis             | 0.56.0, 0.5.13, 6.170.33 e 4.35.2; lock re-resolvido e conferido                         |
| nucleo compartilhado (raiz multiprojeto)    | declarava 32 chaves (6+6+10+10)                                       | 25 chaves (5+10+5+5), espelhadas HKCU/HKLM, conforme o Registro medido                   |

## Roteamento -- a decisao e os numeros

VERIFICACAO passou de gemini-3.8-flash para gemini-3.5-flash-lite como primario,
mantendo o 3.8 como segundo degrau e Gemini 4 Argon como escalonamento. Medido
em queue/tasks.db (dezembro/2026): o 3.8 teve 102 tentativas, 75 HTTP 429, 15
HTTP 5xx e 12 sucessos (11,8%), contra teto de 50 RPD na cota livre; o
3.5-flash-lite teve 120/120 sucessos e 2.000 RPD. A contagem de modelos
distintos no caminho quente caiu de 6 para 5, registrada em
data/ESTADO_DE_ROTEAMENTO.json como consolidacao deliberada, nao colapso -- o
detector continua comparando o declarado com o medido.

## Dependencias

Upgrade verificado numa worktree descartavel com venv propria, sem tocar no
ambiente vivo: 76 testes dirigidos verdes com as versoes novas e 76 com as
antigas. Aplicado depois ao pyproject, ao requirements.txt e ao uv.lock.

## Pools de chaves (paridade e saude)

| Pool                    | Valores unicos | Score | Bloqueadas | Revogadas |
| :---------------------- | -------------: | ----: | ---------: | --------: |
| OpenRouter Tier 1       |              5 |    80 |          0 |         0 |
| OpenRouter Tier 2       |             10 |    80 |          0 |         0 |
| OpenRouter Tier 3       |              5 |    80 |          0 |         0 |
| OpenRouter Tier 4       |              5 |    80 |          0 |         0 |
| Dedicadas e multimodais |              7 |    80 |          0 |         0 |

Todos os nomes de pool existem em HKCU e HKLM com o mesmo valor (medido). Gemini
texto: 5 valores distintos em 11 nomes (aliases declarados). Decision: 3. A cota
Google e por projeto; a OpenRouter e por chave -- a rotacao entrega resiliencia,
nao throughput.

## Avaliacao de impacto (proxy, com ressalva)

Tabela produzida por scripts/ops/avaliar_impacto_sessao.py. **Ressalva medida:**
a janela de 12 h incorpora 5 commits anteriores a esta sessao (b77219d4,
728784b0, 434cc97c, 51a44b20, f55e2299), entao os numeros de entrega e o indice
ROI nao sao atribuiveis integralmente a este trabalho.

| Dimensao            |  Antes | Depois |  Delta | Direcao | Peso |
| :------------------ | -----: | -----: | -----: | :------ | ---: |
| pendencias_abertas  |    0.0 |    3.0 |    3.0 | piorou  |    3 |
| economia_tokens_pct |  40.56 |  40.56 |    0.0 | estavel |    2 |
| latencia_s1_ms      | 0.0739 | 0.0991 | 0.0252 | piorou  |    2 |
| ttfb_ms             |  86.06 | 105.71 |  19.65 | piorou  |    2 |
| taxa_resolucao_pct  |  100.0 |  100.0 |    0.0 | estavel |    1 |

| Eixo       | Nivel | Evidencia                                                         |
| :--------- | :---- | :---------------------------------------------------------------- |
| entrega    | ALTO  | 5 commits, 181 arquivos, +10289/-6095 linhas (janela contaminada) |
| governanca | MEDIO | 3 pendencias abertas, 0 vencidas                                  |
| eficiencia | ALTO  | poda -40.56%, S1 0.099 ms                                         |
| qualidade  | ALTO  | APROVADO=True, TTFB 105.71 ms                                     |

Indice ROI qualitativo: **-0.07 (negativo)** -- proxy de janela, nao veredito
desta sessao.

## Pendencias abertas e proximo passo

1. **P0 de deploy:** frontend/Dockerfile sem lockfile no contexto ./frontend. O
   lock e o da raiz. Correcao recomendada: contexto na raiz, npm ci no monorepo,
   build por workspace, runner copiando frontend/.next/standalone e CMD node
   frontend/server.js (estrutura medida). Exige Docker para medir.
2. **Segredos:** API_SECRET_TOKEN existe no Registro sob o nome SOTA_SITE_TOKEN,
   mas AUTH_SECRET nao esta no Registro sob nenhum nome. Ha tres valores
   distintos de AUTH_SECRET em .env, _env.ps1, frontend/.env e
   frontend/.env.local; o de frontend/.env e igual ao token do site. Consolidar
   e rotacionar exige o operador. Nada foi apagado.
3. **Drift de versao:** .venv 3.14.9 x CI 3.12/3.13 x Docker 3.12 x Pyright
   3.12.
4. **Duas entradas de cognicao:** llm/orchestrator.py e engine/llm_api.py (esta
   em @gemma4 via engine/cognitive.py); unificar e refactor grande.
5. **Telemetria:** keys_last_audit no banco e de 2026-09-25; o Registro e o
   inventario vivo.
6. **Calibracao:** portao aberto com 3 sessoes elegiveis; nenhuma nota desta
   sessao foi fornecida, entao nenhum evento foi criado.

## Publicacao

Commit unico no Site com Assinatura individual e push para origin/master sob
demanda explicita do Tier 0; a correcao do nucleo compartilhado segue em commit
proprio no repositorio da raiz multiprojeto.
