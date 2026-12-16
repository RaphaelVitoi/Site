---
id: registro-2026-12-08-sonar-s1940-bundle-analyzer-16-5-1
tipo: registro
escopo:
  Site -- dois achados SonarLint python:S1940 no avaliador de impacto e bump
  @next/bundle-analyzer 16.5.0 para 16.5.1, por ordem do Tier 0
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T06:39:38-03:00"
atualizado_em: "2026-12-08T06:39:38-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  - package.json
  - package-lock.json
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - S1940 x2 resolvidos -- `not _int_ou_zero(...) > 0` vira `<= 0` nas linhas
    1477 e 1494, equivalencia exata para inteiros; py_compile e ruff verdes
  - pytest tests/test_session_impact_evaluator.py verde (12 testes)
  - pacote @next/bundle-analyzer 16.5.1 instalado (range ^16.5.1 no package.json
    raiz), lock cirurgico de 8 linhas, npm ls limpo com 0 vulnerabilidades
  - smoke de carga do analyzer via require a partir de frontend/ (mesmo caminho
    do next.config.js lazy sob ANALYZE=true)
nao_verificado:
  - next permanece 16.5.0 pinado no lock (fora do escopo citado; analyzer 16.5.1
    carrega e resolve sem erro de peer)
  - build completo com ANALYZE=true nao rodado (analyzer e lazy e opcional por
    desenho O1; pre-commit cobre o build normal)
revisoes_de_ancora:
  - registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: auditoria-cwv-lighthouse-2026-09-01
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: auditoria-2026-10-08-integralidade-backend
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: handoff-2026-09-25-governanca-pools-openrouter-e-impacto
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: handoff-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - package-lock.json
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: handoff-2026-11-14-evolucao-skill-impacto-e-calibracao
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
    caminhos:
      - package-lock.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: handoff-2026-12-06-code-mode-e-turbo-2-11-14
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev
    caminhos:
      - package-lock.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-07-padronizacao-sistemica-markdownlint
    caminhos:
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-09-actionlint-e-a-fronteira-do-submodulo
    caminhos:
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-09-prisma-generate-e-o-typecheck-do-ci
    caminhos:
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-10-importacao-visivel-hh-hrc
    caminhos:
      - package-lock.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-10-publicacao-inputs-mtt
    caminhos:
      - package-lock.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-09-25-skill-avaliacao-impacto-sessao
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - package-lock.json
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
    caminhos:
      - package-lock.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
    caminhos:
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
    caminhos:
      - package-lock.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-08-refinamento-sonarlint-e-code-review-triage
    caminhos:
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-08-saneamento-code-review-triage
    caminhos:
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-10-lock-bundle-analyzer-16-4-6
    caminhos:
      - package-lock.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-12-review-sweeps-endurecimento-sota
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
    caminhos:
      - package-lock.json
      - package.json
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-14-evolucao-skill-impacto-sessao
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
    caminhos:
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
    caminhos:
      - package-lock.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - package-lock.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-24-seguranca-github-codeql-dependabot-knip
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
    caminhos:
      - package-lock.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
      - package-lock.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-12-03-next-16-5-e-analyzer-turbopack
    caminhos:
      - package-lock.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-12-07-recomendacoes-fechamento-e-impacto-avancado
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
  - registro: registro-2026-12-07-sonarlint-12achados-deps
    caminhos:
      - scripts/ops/avaliar_impacto_sessao.py
    parecer:
      "SonarLint S1940 x2 no avaliador de impacto (operador <= equivalente) e
      bump @next/bundle-analyzer 16.5.1 (ordem do Tier 0, 2026-12-08);
      py_compile/ruff, pytest do avaliador e smoke do analyzer verdes; next
      16.5.0 intocado."
referencias_nao_resolviveis:
  - scripts/ops/avaliar_impacto_sessao.py
---

# REGISTRO 2026-12-08 — S1940 x2 e @next/bundle-analyzer 16.5.1

Ordem do Tier 0: dois achados SonarLint `python:S1940` em
`scripts/ops/avaliar_impacto_sessao.py` e bump do `@next/bundle-analyzer` para
16.5.1.

## S1940 — operador oposto

`_rec_working_tree` (linha 1477) e `_rec_memoria` (linha 1494) usavam
`if not _int_ou_zero(...) > 0`, que o Sonar pede invertido. Trocado por `<= 0`
nos dois pontos -- para o inteiro retornado por `_int_ou_zero`, `not (x > 0)` e
`x <= 0` sao identicos; nenhum caminho de execucao muda (contrato coberto pelos
12 testes do avaliador).

## @next/bundle-analyzer 16.5.0 para 16.5.1

O pacote e declarado no `package.json` raiz (devDependencies) e carregado lazy
pelo `next.config.js` apenas sob `ANALYZE=true` (decisao O1 do Goldfish). Range
ajustado para `^16.5.1` e lock atualizado de forma cirurgica (8 linhas: versao,
integridade e o descriptor raiz). O `next` segue 16.5.0 no lock -- fora do
escopo, e o analyzer 16.5.1 carrega sem erro de peer nesse pareamento.
