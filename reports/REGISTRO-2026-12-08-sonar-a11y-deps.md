---
id: registro-2026-12-08-sonar-a11y-deps
tipo: registro
escopo:
  Site -- correcao dos achados SonarLint S6819 e S6847, harmonizacao Tailwind
  min-h-11, bump pypdf 7.3.1 e hypothesis 6.170.34 e latentes do HomeVideo
  expostos pela suite completa
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T15:06:02-03:00"
atualizado_em: "2026-12-08T15:06:02-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - frontend/src/components/simulator/ui/SimulatorNavigation.tsx
  - frontend/src/components/simulator/MasterSimulator.tsx
  - frontend/src/components/simulator/SotaHubNavbar.tsx
  - frontend/src/components/ui/layout/Header.tsx
  - frontend/src/components/ui/layout/SotaButton.tsx
  - frontend/src/components/home/HomeVideo.tsx
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - frontend/src/tests/simulator/simulatorNavigation.test.tsx
  - frontend/src/tests/app/headerDesktopNav.test.tsx
  - frontend/src/tests/app/page.test.tsx
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - S6819 corrigido com fieldset nomeado por aria-label e resets m-0 border-0
    p-0 (padrao da casa); teste estrutural FIELDSET vermelho para verde; layout
    da fileira conferido em navegador real em /simulador com captura full-page,
    grupos proporcionais intactos
  - S6847 corrigido movendo mouse, foco, blur e teclado do li estrutural para o
    trigger e os itens do submenu (elementos interativos); fonte unica de
    visibilidade em estado React preservada conforme navegando-disclosure M15; 5
    testes novos de contrato incluindo li nao abrindo e Escape devolvendo foco
    ao trigger
  - Tailwind harmonizado de min-h-[44px] para min-h-11 nos pontos de src
    (SimulatorNavigation, Header desktop e mobile, SotaButton, SotaHubNavbar,
    MasterSimulator); zero ocorrencias restantes em src fora da assercao
    negativa do teste
  - deps com pisos atualizados (pypdf 7.3.1 e hypothesis 6.170.34 nos pontos do
    pyproject e no requirements) e uv.lock relocado somente nesses dois pacotes;
    sync completo --all-groups --all-extras; versoes instaladas conferidas por
    metadados e imports; consumidores verdes com 19 testes passed
    (test_file_slicing e test_sota_deps_roi_2026_11)
  - adjacente descoberto pela suite completa e corrigido na raiz -- HomeVideo
    sem feature-detection (matchMedia nao-funcao e play() nao-promise quebravam
    page.test no jsdom) guardado no padrao de SotaBackground; assercao stale de
    cor arbitraria atualizada para o token text-light-text-muted vigente
  - validacao integral pos-mudancas -- jest 814/814 em 125 suites, typecheck
    exit 0, eslint exit 0 nos arquivos tocados, gate CWV APPROVED SOTA GOLD no
    perfil 9226 sem fallback (artefato 150447, axe 0, 0 erros e 0 warnings)
nao_verificado:
  - painel SonarLint do IDE reexecutado apos o commit (a conformidade estatica
    esta provada pelos testes estruturais e pelo eslint; o diagnostico do editor
    nao foi reaberto por este condutor)
  - saida lateral pela ponte pt-4 do painel do Header sem passar por trigger ou
    itens pode manter o painel aberto ate a proxima interacao com a navegacao
    (residuo de borda do desenho por elementos interativos; caminhos de foco e
    teclado sem residuo)
  - primeira execucao do ritual das 23:30 e arbitragem do portao 8.3 pelo Tier 0
revisoes_de_ancora:
  - registro: spec-2026-12-06-code-mode-gateway
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: plan-dependency-boundary-reconciliation-2026-09-01
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
    caminhos:
    - requirements.txt
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: auditoria-2026-10-02-frontend-sota-subagents
    caminhos:
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/components/ui/layout/SotaButton.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: auditoria-2026-10-08-integralidade-backend
    caminhos:
    - pyproject.toml
    - requirements.txt
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: auditoria-2026-10-08-integralidade-frontend
    caminhos:
    - frontend/src/components/simulator/MasterSimulator.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-23-auditoria-frontend-backend-e-laya
    caminhos:
    - frontend/src/components/ui/layout/SotaButton.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
    - frontend/src/components/simulator/MasterSimulator.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-09-24-laya-visual-workbench-e-rotas-admin
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-10-02-frontend-sota-harmonizacao
    caminhos:
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/components/ui/layout/SotaButton.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-10-08-remediacao-e-evolucao-frontend
    caminhos:
    - frontend/src/components/simulator/MasterSimulator.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-10-24-auditoria-sota-gemma-health-check-e-estabilidade
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-11-29-deps-calibracao-e-hub-files
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-12-06-code-mode-e-turbo-2-11-14
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: handoff-2026-12-07-tinsel-nascimento-soul-blindagens
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: plano-frentes-abertas-2026-09-08
    caminhos:
    - requirements.txt
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: plano-laya-integracao-s1s2-pmev-2026-09-20
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-04-refinamento-sota-radar-telemetria-scanner-e-mcps
    caminhos:
    - frontend/src/components/simulator/MasterSimulator.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-09-remediacao-dependabot-httpx2
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-11-teoria-sota-e-saneamento-multimodal
    caminhos:
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
    caminhos:
    - requirements.txt
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-09-24-laya-visual-workbench-e-rotas-admin
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-04-remediacao-dependabot-pypdf
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
    caminhos:
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system
    caminhos:
    - frontend/src/components/simulator/MasterSimulator.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-08-auditoria-e-evolucao-frontend
    caminhos:
    - frontend/src/components/simulator/MasterSimulator.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
    caminhos:
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-19-refinamento-sota-frontend-header-layout-e-surface
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-24-resolucao-health-check-gemma-e-estabilidade-dev
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
    caminhos:
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-10-google-genai-3-1-0
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-14-merge-evolucao-jules-851230-132415
    caminhos:
    - frontend/src/components/simulator/MasterSimulator.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-17-elevacao-deps-google-genai-openai
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
    caminhos:
    - frontend/src/components/home/HomeVideo.tsx
    - frontend/src/components/simulator/MasterSimulator.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-17-fase-3-backend-estrutural-sota
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
    - pyproject.toml
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
    caminhos:
    - pyproject.toml
    - requirements.txt
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
    - frontend/src/components/simulator/MasterSimulator.tsx
    - frontend/src/components/simulator/ui/SimulatorNavigation.tsx
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/components/ui/layout/SotaButton.tsx
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis
    caminhos:
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-fase1-modularizacao-e-deps
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-onda-5-benchmark-pmev-e-mente-coletiva
    caminhos:
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot
    caminhos:
    - frontend/src/components/simulator/SotaHubNavbar.tsx
    - frontend/src/components/ui/layout/Header.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-auditoria-quinzenal-integral
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-auditoria-visual-integral
    caminhos:
    - frontend/src/components/simulator/ui/SimulatorNavigation.tsx
    - frontend/src/tests/simulator/simulatorNavigation.test.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-cosmovisao-agregacao-tinsel
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-identidade-tinsel-alpha-free
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-pendencias-goldfish-m10-m15
    caminhos:
    - frontend/src/components/home/HomeVideo.tsx
    - frontend/src/components/simulator/SotaHubNavbar.tsx
    - frontend/src/components/simulator/ui/SimulatorNavigation.tsx
    - frontend/src/components/ui/layout/Header.tsx
    - frontend/src/tests/simulator/simulatorNavigation.test.tsx
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-07-sonarlint-12achados-deps
    caminhos:
    - frontend/src/components/ui/layout/SotaButton.tsx
    - pyproject.toml
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-criterio-skill-metacognicao
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-cwv-watchdog-curas
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-equipe-virtus-operacao-espelho
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-google-genai-3-8-0
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-handoff-canonico
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-impacto-avancado
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-impacto-pos-handoff
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-reforco-calibrado
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-ritual-2330-aeris
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-skill-fractal-delegation
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: registro-2026-12-08-snapshot-saude-e-paralelismo
    caminhos:
    - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
  - registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
    caminhos:
    - pyproject.toml
    - requirements.txt
    - uv.lock
    parecer: "Correcoes SonarLint S6819/S6847, harmonizacao min-h-11, bumps pypdf 7.3.1 e hypothesis 6.170.34 e guardas do HomeVideo (2026-12-08, ordem do Tier 0); mudancas aditivas e de padrao, nenhuma declaracao anterior invalidada."
---

# REGISTRO 2026-12-08 — Sonar a11y, Tailwind canônico e deps sincronizadas

Por ordem do Tier 0, os dois achados SonarLint de acessibilidade, a sugestão
Tailwind e os dois bumps de dependência foram tratados na raiz e harmonizados. O
`role=group` improvisado virou `fieldset` nomeado no padrão que a casa já usa;
os handlers do menu migraram do `<li>` estrutural para os elementos interativos,
sem tocar na fonte única de visibilidade em estado React que o M15 fixou; e os
pisos de pypdf e hypothesis subiram com lock, sync e consumidores verdes. A
suíte completa ainda expôs dois latentes do `HomeVideo` (feature-detection
ausente) e uma asserção stale de cor — ambos corrigidos no ponto certo, com a
validação integral verde e o gate CWV aprovado sobre o resultado.
