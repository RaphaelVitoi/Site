---
id: registro-2026-12-07-sonarlint-12achados-deps
tipo: registro
escopo:
  Site -- correcao dos 12 achados SonarLint (JS/TS/Python) e bumps
  openai/anthropic com validacao por baseline, por ordem do Tier 0
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T22:15:54-03:00"
atualizado_em: "2026-12-07T22:15:54-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - frontend/scripts/check-routes-parity.mjs
  - frontend/src/components/simulator/ui/ToolContent.tsx
  - frontend/src/components/ui/layout/SiteShell.tsx
  - frontend/src/components/ui/layout/SotaButton.tsx
  - frontend/src/lib/montecarlo.ts
  - frontend/src/lib/icmWorkerPool.ts
  - frontend/src/proxy.ts
  - scripts/ops/avaliar_impacto_sessao.py
  - pyproject.toml
  - uv.lock
  - reports/REGISTRO-2026-12-07-sonarlint-12achados-deps.md
verificado:
  - baselines antes das edicoes (npm run check:routes verde; saida do avaliador
    de impacto capturada)
  - npm run typecheck verde apos a contrapartida no chamador
    (exactOptionalPropertyTypes do tsconfig.audit)
  - jest focado verde (montecarlo reprodutibilidade, fallback e operatorProxy;
    20 testes)
  - pytest focado verde (test_s1_mesh_universal importa o modulo refatorado; 6
    testes)
  - ruff check limpo no script refatorado apos fix de formatacao do bloco de
    imports
  - diff de saida do avaliador antes/depois somente com volatilidade ambiental
    (contagem de dirty, latencias medidas, marcador de suite)
  - uv lock cirurgico (openai 3.65.0 para 3.66.0; anthropic 2.17.0 para 2.18.0)
    com uv sync e pip-audit sem vulnerabilidades conhecidas
nao_verificado:
  - suite jest completa (somente alvos rodaram; o pre-commit cobre o restante no
    commit)
  - re-scan do SonarLint no IDE (a validacao local foi typecheck, eslint nos
    tocados e jest focado)
  - execucao sob ANALYZE=true (bundle-analyzer nao declarado nem instalado;
    lazy-require do O1 mantido por desenho)
revisoes_de_ancora:
  - registro: spec-2026-12-06-code-mode-gateway
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: plan-dependency-boundary-reconciliation-2026-09-01
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: auditoria-2026-10-02-frontend-sota-subagents
    caminhos:
    - frontend/src/components/ui/layout/SotaButton.tsx
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: auditoria-2026-10-08-integralidade-backend
    caminhos:
    - pyproject.toml
    - scripts/ops/avaliar_impacto_sessao.py
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-09-15-monte-carlo-icm-worker-pool-e-transicoes
    caminhos:
    - frontend/src/lib/icmWorkerPool.ts
    - frontend/src/lib/montecarlo.ts
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
    caminhos:
    - frontend/src/proxy.ts
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-09-23-auditoria-frontend-backend-e-laya
    caminhos:
    - frontend/src/components/ui/layout/SotaButton.tsx
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-09-25-governanca-pools-openrouter-e-impacto
    caminhos:
    - scripts/ops/avaliar_impacto_sessao.py
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-10-02-frontend-sota-harmonizacao
    caminhos:
    - frontend/src/components/ui/layout/SotaButton.tsx
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
    - pyproject.toml
    - scripts/ops/avaliar_impacto_sessao.py
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-11-14-evolucao-skill-impacto-e-calibracao
    caminhos:
    - scripts/ops/avaliar_impacto_sessao.py
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-11-29-deps-calibracao-e-hub-files
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: handoff-2026-12-06-code-mode-e-turbo-2-11-14
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: plano-laya-integracao-s1s2-pmev-2026-09-20
    caminhos:
    - frontend/src/lib/montecarlo.ts
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-09-09-mtt-contexto-completo-hh-hrc
    caminhos:
    - frontend/src/lib/montecarlo.ts
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-09-09-remediacao-dependabot-httpx2
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-09-11-teoria-sota-e-saneamento-multimodal
    caminhos:
    - frontend/src/lib/montecarlo.ts
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-09-18-harmonizacao-e-merge-montecarlo-semente-explicita
    caminhos:
    - frontend/src/lib/icmWorkerPool.ts
    - frontend/src/lib/montecarlo.ts
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-09-18-refinamento-sota-montecarlo-icm
    caminhos:
    - frontend/src/lib/icmWorkerPool.ts
    - frontend/src/lib/montecarlo.ts
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-09-19-loopback-e-visualizador-pdf-chrome
    caminhos:
    - frontend/src/proxy.ts
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free
    caminhos:
    - scripts/ops/avaliar_impacto_sessao.py
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-09-25-skill-avaliacao-impacto-sessao
    caminhos:
    - scripts/ops/avaliar_impacto_sessao.py
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-04-remediacao-dependabot-pypdf
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
    caminhos:
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
    - pyproject.toml
    - scripts/ops/avaliar_impacto_sessao.py
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
    caminhos:
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
    caminhos:
    - pyproject.toml
    - scripts/ops/avaliar_impacto_sessao.py
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
    - frontend/src/lib/icmWorkerPool.ts
    - frontend/src/lib/montecarlo.ts
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime
    caminhos:
    - scripts/ops/avaliar_impacto_sessao.py
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
    caminhos:
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-28-homologacao-pr103-jules-e-selagem-montecarlo
    caminhos:
    - frontend/src/lib/montecarlo.ts
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
    caminhos:
    - frontend/src/lib/montecarlo.ts
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-10-google-genai-3-1-0
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
    caminhos:
    - pyproject.toml
    - scripts/ops/avaliar_impacto_sessao.py
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-14-evolucao-skill-impacto-sessao
    caminhos:
    - scripts/ops/avaliar_impacto_sessao.py
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-17-elevacao-deps-google-genai-openai
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
    caminhos:
    - frontend/src/components/simulator/ui/ToolContent.tsx
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-17-fase-3-backend-estrutural-sota
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
    caminhos:
    - frontend/src/components/simulator/ui/ToolContent.tsx
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
    - frontend/src/components/ui/layout/SotaButton.tsx
    - frontend/src/proxy.ts
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-12-06-fase1-modularizacao-e-deps
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
    - frontend/src/components/simulator/ui/ToolContent.tsx
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-12-07-recomendacoes-fechamento-e-impacto-avancado
    caminhos:
    - scripts/ops/avaliar_impacto_sessao.py
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
  - registro: registro-2026-12-07-frontend-goldfish-o1-o6
    caminhos:
    - frontend/scripts/check-routes-parity.mjs
    - frontend/src/components/ui/layout/SiteShell.tsx
    - frontend/src/proxy.ts
    parecer: "Correcoes SonarLint sem mudanca de comportamento (baselines antes/depois, typecheck, jest focado e ruff verdes) e bumps minor openai/anthropic com lock cirurgico e pip-audit limpo (2026-12-07)."
---

# REGISTRO 2026-12-07 — 12 achados SonarLint corrigidos e deps bumpeadas

Diagnósticos SonarLint (severidade 4) apresentados pelo Tier 0, tratados um a um
com análise, correção mínima e validação por baseline anterior. Nenhum achado
foi aplicado às cegas: dois exigiam contrapartida ou avaliação (S4782 sob
`exactOptionalPropertyTypes`; bundle-analyzer).

## Disposição por achado

| achado                                                 | disposição                                                                                                                                                                                                                                                                                                                                       |
| :----------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `check-routes-parity.mjs` S6594 (`RegExp.exec`)        | corrigido — `exec()` com variável nomeada                                                                                                                                                                                                                                                                                                        |
| `check-routes-parity.mjs` S7776 (Set)                  | corrigido — `nonPhysicalSlugs` vira `Set`, leitura via `.has()`                                                                                                                                                                                                                                                                                  |
| `check-routes-parity.mjs` S2871 ×3 (sort)              | corrigido — `localeCompare` consistente nos três sorts (paridade comparada pelo mesmo comparador)                                                                                                                                                                                                                                                |
| `ToolContent.tsx` S6759 (readonly)                     | corrigido — props de `LoadingFallback` como `Readonly<>`                                                                                                                                                                                                                                                                                         |
| `SiteShell.tsx` S3358 (ternário aninhado)              | corrigido — `if/else` em statements, semântica idêntica                                                                                                                                                                                                                                                                                          |
| `SotaButton.tsx` S4524 (default)                       | corrigido — `default` movido ao fim; fallthrough preservado                                                                                                                                                                                                                                                                                      |
| `montecarlo.ts` S4782 ×4 (`\| undefined` redundante)   | corrigido com contrapartida — removido o `\| undefined` sob `exactOptionalPropertyTypes` do `tsconfig.audit`; o único chamador afetado (`icmWorkerPool.ts:293`) passou a omitir `seed` condicionalmente, que é a semântica documentada (“omitir = sorteie”). Hot loop intocado (target lock do Bolt respeitado: só tipos e um literal de config) |
| `proxy.ts` S3358 ×2 (ternário aninhado)                | corrigido — `devEval` extraído; CSP byte-idêntica nos dois ramos                                                                                                                                                                                                                                                                                 |
| `avaliar_impacto_sessao.py` S3776 (complexidade 17→15) | corrigido — helpers `_pontuar_direcao`, `_classificar_roi`, `_nivel_governanca`                                                                                                                                                                                                                                                                  |
| `avaliar_impacto_sessao.py` S3776 (complexidade 37→15) | corrigido — sete helpers `_rec_*` + `_normalizar_recomendacoes`; orquestrador fino, ordem e dicionários idênticos                                                                                                                                                                                                                                |
| `avaliar_impacto_sessao.py` S107 (14 parâmetros)       | corrigido — quatro parâmetros `devin_*` agrupados em um `dict` (14→11); CLI atualizado no mesmo gesto                                                                                                                                                                                                                                            |
| `avaliar_impacto_sessao.py` S1192 (literal duplicado)  | corrigido — constante `_MD_SEP_3COL`                                                                                                                                                                                                                                                                                                             |

## Dependências

- `openai>=3.65.0` → `>=3.66.0` e `anthropic>=2.17.0` → `>=2.18.0` nos dois
  grupos do `pyproject.toml` (`llm-sdks` e `all`); `uv lock` cirúrgico (só os
  dois pacotes), `uv sync --all-groups --all-extras`, imports confirmados nas
  versões novas e `pip-audit` sem vulnerabilidades.
- `@next/bundle-analyzer` avaliado **sem ação**: não está declarado no
  `package.json` nem instalado (o `next.config.js` o requer sob demanda com
  `ANALYZE=true`, decisão O1 sem devDep permanente) — não há versão no
  repositório para bumpar até que o Tier 0 decida declará-lo.
