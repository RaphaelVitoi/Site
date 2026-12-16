---
id: handoff-2026-12-09-routing-wiring
tipo: handoff
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-09T20:51:39-03:00
commit: bef8fcf1
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-09
verificado:
  - "auditoria completa de routing e wiring executada e aprovada pelo Tier 0 (55
    paginas, 39 APIs virando 37 apos arquivamentos, ~55 endpoints Nexus, 30
    capacidades de engines)"
  - "paridade de rotas verde e fortalecida com prova por mutacao (fantasma
    reprovado, restore byte-exato): node
    frontend/scripts/check-routes-parity.mjs exit 0"
  - "jest frontend integral: 144 suites, 899 testes aprovados, exit 0"
  - "pytest escopado: 169 aprovados nos arquivos tocados; record_index 54/54;
    cwv_gate_truthfulness 28/28"
  - "suite canonica scripts/ops/suite_verde.py exit 0 com skips ambientais
    declarados (perfil CDP Measure ausente, nexus_core_rust e quantum_tensor nao
    compilados)"
  - "tsc --build exit 0; eslint frontend exit 0; knip exit 0 sem achados; ruff
    check e format limpos nos 33 arquivos .py do stage"
  - "gate CWV de 5 fases exit 0 FRAGIL com 1 warning declarado (Fase 1 medida no
    perfil fallback :9223, nao no Measure :9226)"
  - "record_anchor_gate aprovado: ancoras integras nos arquivos em stage"
  - "tools.yaml validado no binario Toolbox real: initialize MCP ok, 1 source, 3
    tools SELECT sobre o Prisma"
  - "chrysalis E2E real: ensure spawnou o binario 1.0.6, health ONLINE degradado
    via /v1/health, validate-plan com revision e undo_id reais"
  - "probes pos-restart: Nexus :17042 UP, Laya :8192 UP, Next :3000 health com
    backend reachable, Chrysalis :8788/v1/health 200 ok true"
nao_verificado:
  - "build de producao Next e comportamento em Cloud Run (probes foram no host
    local do autor)"
  - "contagem real de apps Chrysalis sem CHRYSALIS_API_TOKEN configurado no host"
  - "consumidores MCP fora do repo (gateway :8933, nucleo compartilhado) das
    rotas Python sem proxy Next"
  - "plugins/*.json (consumidor nao medido)"
  - "CI remoto apos o push (gate local nao e CI)"
supersede: null
revisoes_de_ancora:
  - registro: "auditoria-2026-09-13-rearquitetura-computacional-pmev"
    caminhos:
      - "engine/pmev_falsification.py"
      - "engine/pmev_postflop_matrix.py"
    parecer:
      "Apenas selo de status comentado (auditoria de routing 2026-12-09); logica
      do motor intacta."
  - registro: "auditoria-2026-09-24-laya-multilingual-s1"
    caminhos:
      - "frontend/src/app/api/sota/laya/predict/route.ts"
      - "frontend/src/lib/laya.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "auditoria-2026-10-02-frontend-sota-subagents"
    caminhos:
      - "frontend/src/components/simulator/MasterSimulator.tsx"
      - "frontend/src/components/simulator/panels/PmLensPanel.tsx"
      - "frontend/src/components/ui/layout/Header.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "auditoria-2026-10-08-integralidade-backend"
    caminhos:
      - "core/autopoiesis_engine.py"
      - "engine/hand_evaluator.py"
      - "engine/pmev_harness_icm.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "auditoria-2026-10-08-integralidade-frontend"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
      - "frontend/src/components/files/UniversalDocumentViewer.tsx"
      - "frontend/src/components/simulator/MasterSimulator.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento"
    caminhos:
      - "api/v1/server.py"
      - "frontend/src/app/(user)/dashboard/page.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-13-rearquitetura-computacional-pmev"
    caminhos:
      - "engine/pmev_falsification.py"
      - "engine/pmev_postflop_matrix.py"
    parecer:
      "Apenas selo de status comentado (auditoria de routing 2026-12-09); logica
      do motor intacta."
  - registro: "handoff-2026-09-14-pagina-icm-contra-a-mesa-real"
    caminhos:
      - "frontend/src/constants/routes.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-15-monte-carlo-icm-worker-pool-e-transicoes"
    caminhos:
      - "frontend/src/lib/icmEngine.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-17-interceptacao-da-reincidencia-e-uniao-da-evidencia"
    caminhos:
      - "frontend/src/lib/bayesianRangeEngine.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-19-documentos-loopback-sonar-e-download"
    caminhos:
      - "frontend/src/components/files/UniversalDocumentViewer.tsx"
      - "frontend/src/proxy.ts"
      - "frontend/src/styles/fontawesome/fa-solid-900.woff2"
      - "frontend/src/styles/fontawesome/fontawesome-subset.css"
      - "frontend/src/styles/fontawesome/manifest.json"
    parecer:
      "Rotas e escopo atualizados pela auditoria de routing 2026-12-09 (37 APIs,
      tiers declarados, paridade fortalecida); verificacoes de paridade seguem
      verdes."
  - registro: "handoff-2026-09-22-integracao-system1-llm-dashboard"
    caminhos:
      - "frontend/src/app/(user)/dashboard/page.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-23-auditoria-frontend-backend-e-laya"
    caminhos:
      - "frontend/src/components/ui/layout/Footer.tsx"
      - "reports/REGISTRO-2026-09-23-evolucao-pendencias-laya-e-tarefas.md"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-23-ci-ram-e-rustfmt-staged"
    caminhos:
      - "frontend/src/app/(lab)/simulador/page.tsx"
      - "frontend/src/components/simulator/MasterSimulator.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-24-laya-gpu-homologacao-e-solver-bridge"
    caminhos:
      - "frontend/src/app/api/sota/laya/solve/route.ts"
      - "frontend/src/lib/laya.test.ts"
      - "frontend/src/lib/laya.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-24-laya-multilingual-s1-integracao"
    caminhos:
      - "frontend/src/app/api/sota/laya/predict/route.ts"
      - "frontend/src/lib/laya.test.ts"
      - "frontend/src/lib/laya.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-24-laya-pesos-carregados-e-microservico"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
      - "frontend/src/app/api/sota/laya/predict/route.ts"
      - "frontend/src/app/api/sota/laya/solve/route.ts"
      - "frontend/src/lib/laya.test.ts"
      - "frontend/src/lib/laya.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-09-24-laya-visual-workbench-e-rotas-admin"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
      - "frontend/src/app/(user)/dashboard/page.tsx"
      - "frontend/src/components/ui/layout/Header.tsx"
      - "frontend/src/constants/routes.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-10-02-frontend-sota-harmonizacao"
    caminhos:
      - "frontend/src/components/simulator/MasterSimulator.tsx"
      - "frontend/src/components/simulator/panels/PmLensPanel.tsx"
      - "frontend/src/components/ui/layout/Header.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "core/autopoiesis_engine.py"
      - "engine/hand_evaluator.py"
      - "engine/pmev_harness_icm.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-10-08-remediacao-e-evolucao-frontend"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
      - "frontend/src/components/files/UniversalDocumentViewer.tsx"
      - "frontend/src/components/simulator/MasterSimulator.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-10-18-expansao-fractal-sota-voice-nexus-e-impacto"
    caminhos:
      - "engine/sota_voice_client.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-10-18-harmonizacao-malha-agentica-e-painel-nexus"
    caminhos:
      - "frontend/src/app/(user)/dashboard/page.tsx"
      - "frontend/src/components/analytics/NexusWarmupMeshPanel.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-10-24-auditoria-sota-gemma-health-check-e-estabilidade"
    caminhos:
      - "frontend/src/components/ui/layout/Header.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-11-08-otimizacao-backend-e-integridade-sota"
    caminhos:
      - "engine/r_statistical_bridge.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-11-15-translategemma-timesfm-laya-roi"
    caminhos:
      - "api/v1/server.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao"
    caminhos:
      - "api/v1/server.py"
      - "frontend/src/app/(user)/dashboard/page.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos:
      - "frontend/knip.json"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101"
    caminhos:
      - "scripts/routines/vitoi_watcher.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-12-07-tinsel-nascimento-soul-blindagens"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
      - ".claude/agent-memory/tinsel-alpha/NOTEPAD.md"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "handoff-2026-12-09-biblioteca-formato"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
      - ".claude/agent-memory/tinsel-alpha/NOTEPAD.md"
      - "frontend/src/app/(public)/biblioteca/toy-games/page.tsx"
      - "frontend/src/components/simulator/panels/PerspectivePanel.tsx"
      - "frontend/src/lib/editorial-catalog.ts"
    parecer:
      "Rotas e escopo atualizados pela auditoria de routing 2026-12-09 (37 APIs,
      tiers declarados, paridade fortalecida); verificacoes de paridade seguem
      verdes."
  - registro: "plano-laya-integracao-s1s2-pmev-2026-09-20"
    caminhos:
      - "frontend/src/lib/bayesianRangeEngine.ts"
      - "frontend/src/lib/dynamicFoldEquityEngine.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil"
    caminhos:
      - "api/v1/server.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-04-lighthouse-certificado-e-o-certificado-que-nao-viajava"
    caminhos:
      - ".gitignore"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-04-refinamento-sota-radar-telemetria-scanner-e-mcps"
    caminhos:
      - "frontend/src/components/simulator/InsolvencyMatrix.tsx"
      - "frontend/src/components/simulator/MasterSimulator.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-09-mtt-contexto-completo-hh-hrc"
    caminhos:
      - "frontend/src/lib/icmEngine.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-11-teoria-sota-e-saneamento-multimodal"
    caminhos:
      - "frontend/src/components/simulator/MasterSimulator.tsx"
      - "frontend/src/components/ui/layout/Header.tsx"
      - "frontend/src/constants/routes.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-12-publicacao-artigo-genealogia-solvers-biblioteca"
    caminhos:
      - "frontend/src/constants/routes.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr"
    caminhos:
      - "api/v1/server.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines"
    caminhos:
      - "api/v1/server.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback"
    caminhos:
      - "frontend/knip.json"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-13-pmev-contratos-baselines-composicao-e-skill"
    caminhos:
      - "engine/pmev_hypotheses.py"
      - "engine/pmev_postflop_matrix.py"
    parecer:
      "Apenas selo de status comentado (auditoria de routing 2026-12-09); logica
      do motor intacta."
  - registro: "registro-2026-09-13-rearquitetura-computacional-pmev"
    caminhos:
      - "engine/pmev_falsification.py"
      - "engine/pmev_postflop_matrix.py"
    parecer:
      "Apenas selo de status comentado (auditoria de routing 2026-12-09); logica
      do motor intacta."
  - registro: "registro-2026-09-14-benchmark-icm-chipev-em-hand-history-e-next-env"
    caminhos:
      - ".gitignore"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-14-saneamento-linters-pmev-e-engines"
    caminhos:
      - "frontend/src/app/(public)/biblioteca/toy-games/page.tsx"
      - "frontend/src/lib/bayesianRangeEngine.ts"
    parecer:
      "Toy Games interativo montado no artigo e tipo morto removido do catalogo
      editorial; declaracoes ancoradas preservadas."
  - registro: "registro-2026-09-17-spot-aula12-filtragem-e-indiferenca-nash"
    caminhos:
      - "frontend/src/lib/bayesianRangeEngine.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-17-uniao-da-evidencia-aula12-com-o-motor-bayesiano"
    caminhos:
      - "frontend/src/lib/bayesianRangeEngine.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-18-dashboard-notificacoes-e-recomendacoes-acionaveis"
    caminhos:
      - "engine/dashboard_notifications.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-18-integracao-arcabouco-pmev-e-harmonizacao-global"
    caminhos:
      - "frontend/src/app/(lab)/quiz/page.tsx"
      - "frontend/src/app/(lab)/simulador/page.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-18-refinamento-estetico-master-simulator"
    caminhos:
      - "frontend/src/styles/fontawesome/fa-solid-900.woff2"
      - "frontend/src/styles/fontawesome/fontawesome-subset.css"
      - "frontend/src/styles/fontawesome/manifest.json"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-19-harmonizacao-roteamento-e-atualizacao-componentes"
    caminhos:
      - "frontend/src/app/(user)/dashboard/page.tsx"
      - "frontend/src/components/ui/layout/Header.tsx"
      - "frontend/src/constants/routes.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-19-loopback-e-visualizador-pdf-chrome"
    caminhos:
      - "frontend/src/components/files/UniversalDocumentViewer.tsx"
      - "frontend/src/proxy.ts"
    parecer:
      "Rotas e escopo atualizados pela auditoria de routing 2026-12-09 (37 APIs,
      tiers declarados, paridade fortalecida); verificacoes de paridade seguem
      verdes."
  - registro: "registro-2026-09-19-universal-document-viewer-e-seguranca-csp-pdf"
    caminhos:
      - "frontend/src/components/files/UniversalDocumentViewer.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "2026-09-22-auditoria-frontend-4-itens"
    caminhos:
      - ".gitignore"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-24-laya-gpu-homologacao-e-solver-bridge"
    caminhos:
      - "frontend/src/app/api/sota/laya/solve/route.ts"
      - "frontend/src/lib/laya.test.ts"
      - "frontend/src/lib/laya.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-24-laya-multilingual-s1-integracao"
    caminhos:
      - "frontend/src/app/api/sota/laya/predict/route.ts"
      - "frontend/src/lib/laya.test.ts"
      - "frontend/src/lib/laya.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-24-laya-pesos-carregados-e-microservico"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
      - "frontend/src/app/api/sota/laya/predict/route.ts"
      - "frontend/src/app/api/sota/laya/solve/route.ts"
      - "frontend/src/lib/laya.test.ts"
      - "frontend/src/lib/laya.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-24-laya-ts-strict-conformance"
    caminhos:
      - "frontend/src/lib/laya.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-24-laya-visual-workbench-e-rotas-admin"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
      - "frontend/src/app/(user)/dashboard/page.tsx"
      - "frontend/src/components/ui/layout/Header.tsx"
      - "frontend/src/constants/routes.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-25-laya-warmup-persistencia-e-timeout-s1"
    caminhos:
      - "frontend/src/app/api/sota/laya/predict/route.ts"
      - "frontend/src/app/api/sota/laya/solve/route.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-25-malha-universal-s1s2-execucao-sota"
    caminhos:
      - "frontend/src/lib/laya.test.ts"
      - "frontend/src/lib/laya.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-09-29-saneamento-lint-e-calibracao"
    caminhos:
      - "frontend/src/styles/fontawesome/fontawesome-subset.css"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-01-laya-calibracao-timeout-resiliente-e-ui-proveniencia"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
      - "frontend/src/app/api/sota/laya/predict/route.ts"
      - "frontend/src/app/api/sota/laya/solve/route.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-04-http-metrics-correlation-e-worker-shutdown"
    caminhos:
      - "api/v1/server.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-05-atlas-cenarios-acessibilidade-e-design-system"
    caminhos:
      - "frontend/src/components/simulator/MasterSimulator.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-06-strata-moe-125b-e-dashboard-nexus"
    caminhos:
      - "engine/hand_evaluator.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-08-auditoria-e-evolucao-frontend"
    caminhos:
      - "frontend/src/app/(lab)/templo/laya/page.tsx"
      - "frontend/src/components/files/UniversalDocumentViewer.tsx"
      - "frontend/src/components/simulator/MasterSimulator.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-08-auditoria-e-remediacao-backend"
    caminhos:
      - "core/autopoiesis_engine.py"
      - "engine/hand_evaluator.py"
      - "engine/pmev_harness_icm.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-13-conclusao-4-trilhas-calibracao-rust-warmup-strata"
    caminhos:
      - "api/v1/server.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade"
    caminhos:
      - "engine/pmev_postflop_matrix.py"
      - "frontend/src/styles/fontawesome/fontawesome-subset.css"
    parecer:
      "Apenas selo de status comentado (auditoria de routing 2026-12-09); logica
      do motor intacta."
  - registro: "registro-2026-10-18-painel-nexus-warmup-e-mesh-orchestrator"
    caminhos:
      - "frontend/src/app/(user)/dashboard/page.tsx"
      - "frontend/src/components/analytics/NexusWarmupMeshPanel.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-18-resolucao-sonarqube-e-saneamento-global"
    caminhos:
      - "api/v1/server.py"
      - "core/autopoiesis_engine.py"
      - "engine/pmev_hypotheses.py"
      - "frontend/src/components/simulator/panels/PredictiveProfilePanel.tsx"
      - "frontend/src/content/interativo/toy_games_page.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-18-saneamento-linters-sonar-e-markdownlint"
    caminhos:
      - "engine/sota_voice_client.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime"
    caminhos:
      - ".gitignore"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-19-refinamento-sota-frontend-header-layout-e-surface"
    caminhos:
      - "frontend/src/components/ui/layout/Footer.tsx"
      - "frontend/src/components/ui/layout/Header.tsx"
      - "frontend/src/constants/routes.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-19-resolucao-sonarqube-nexus-mesh-e-logger"
    caminhos:
      - "frontend/src/components/analytics/NexusWarmupMeshPanel.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-20-harmonizacao-tier1-e-gemini-38"
    caminhos:
      - "tools/hybrid_router/README.md"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-20-saneamento-quality-gate-ascii-e-reconciliacao-de-ancoras"
    caminhos:
      - "engine/sota_voice_client.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-24-resolucao-health-check-gemma-e-estabilidade-dev"
    caminhos:
      - "frontend/src/components/ui/layout/Header.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-10-26-saneamento-tipagem-linters-e-reconciliacao-de-ancoras"
    caminhos:
      - "engine/sota_voice_client.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-01-elevacao-estetica-sota-otimizacao-endpoints-e-reconciliacao"
    caminhos:
      - "frontend/src/app/api/sota/laya/predict/route.ts"
      - "frontend/src/app/api/sota/laya/solve/route.ts"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias"
    caminhos:
      - "frontend/src/components/ui/layout/Header.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras"
    caminhos:
      - "engine/r_statistical_bridge.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-08-integracao-sota-suite-antigravity-sdk-cli-acp"
    caminhos:
      - "engine/r_statistical_bridge.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-08-otimizacao-backend-sonarlint-pyright-e-headings"
    caminhos:
      - "engine/r_statistical_bridge.py"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-08-saneamento-ancoras-historicas-e-aquecimento-servidores"
    caminhos:
      - "reports/REGISTRO-2026-09-23-evolucao-pendencias-laya-e-tarefas.md"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-09-remediacao-telemetria-cockpit-e-homeostase-laya-chrysalis"
    caminhos:
      - "scripts/ops/Start-ChrysalisEngine.ps1"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-12-gitignore-claude-symlinks"
    caminhos:
      - ".gitignore"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-12-gitignore-history-e-extensions"
    caminhos:
      - ".gitignore"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-12-review-sweeps-endurecimento-sota"
    caminhos:
      - "scripts/ops/Start-ChrysalisEngine.ps1"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-14-merge-evolucao-jules-851230-132415"
    caminhos:
      - "frontend/src/components/simulator/MasterSimulator.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-15-harmonizacao-sota-champions-seguranca"
    caminhos:
      - ".gitignore"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-17-fase-2-saneamento-estrutural-frontend"
    caminhos:
      - "frontend/src/app/(lab)/simulador/MasterSimulatorLoader.tsx"
      - "frontend/src/components/simulator/MasterSimulator.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-17-fase-3-backend-estrutural-sota"
    caminhos:
      - "core/config.py"
      - "docker-compose.yml"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real"
    caminhos:
      - ".gitignore"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-07-auditoria-quinzenal-integral"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
      - ".claude/agent-memory/tinsel-alpha/NOTEPAD.md"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-07-auditoria-visual-integral"
    caminhos:
      - "frontend/src/app/(user)/dashboard/page.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-07-claude-otimizacao-classes-relogio-substrato"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-07-cosmovisao-agregacao-tinsel"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-07-identidade-tinsel-alpha-free"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
      - ".claude/agent-memory/tinsel-alpha/NOTEPAD.md"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-07-m13b-m17-m21-m22"
    caminhos:
      - "frontend/src/app/(lab)/templo/analytics/page.tsx"
      - "frontend/src/app/(user)/dashboard/page.tsx"
      - "frontend/src/proxy.ts"
    parecer:
      "Rotas e escopo atualizados pela auditoria de routing 2026-12-09 (37 APIs,
      tiers declarados, paridade fortalecida); verificacoes de paridade seguem
      verdes."
  - registro: "registro-2026-12-07-pendencias-goldfish-m10-m15"
    caminhos:
      - "frontend/src/components/ui/layout/Header.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-07-sonarlint-12achados-deps"
    caminhos:
      - "frontend/scripts/check-routes-parity.mjs"
      - "frontend/src/proxy.ts"
    parecer:
      "Rotas e escopo atualizados pela auditoria de routing 2026-12-09 (37 APIs,
      tiers declarados, paridade fortalecida); verificacoes de paridade seguem
      verdes."
  - registro: "registro-2026-12-08-coerencia-pmev"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
      - "frontend/src/components/simulator/panels/PerspectivePanel.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-08-criterio-skill-metacognicao"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-cwv-watchdog-curas"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-equipe-virtus-operacao-espelho"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-goldfish-biblioteca"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-goldfish-editorial"
    caminhos:
      - "frontend/src/app/(public)/biblioteca/toy-games/page.tsx"
      - "frontend/src/lib/editorial-catalog.ts"
    parecer:
      "Rotas e escopo atualizados pela auditoria de routing 2026-12-09 (37 APIs,
      tiers declarados, paridade fortalecida); verificacoes de paridade seguem
      verdes."
  - registro: "registro-2026-12-08-goldfish-fatia1"
    caminhos:
      - "frontend/src/lib/content-article.ts"
      - "frontend/src/lib/editorial-catalog.ts"
      - "frontend/src/tests/content/content-article.test.ts"
    parecer:
      "Rotas e escopo atualizados pela auditoria de routing 2026-12-09 (37 APIs,
      tiers declarados, paridade fortalecida); verificacoes de paridade seguem
      verdes."
  - registro: "registro-2026-12-08-handoff-canonico"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-impacto-avancado"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-impacto-pos-handoff"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-padrao-radar-abas"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-painel-ponte"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
      - "frontend/src/components/ui/layout/Header.tsx"
      - "frontend/src/tests/app/headerDesktopNav.test.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-08-refinamento-pmev"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
      - "frontend/src/components/simulator/panels/PerspectivePanel.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-08-reforco-calibrado"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-review-findings-avaliador"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-ritual-2330-aeris"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-skill-fractal-delegation"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-snapshot-saude-e-paralelismo"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "registro-2026-12-08-sonar-a11y-deps"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
      - "frontend/src/components/simulator/MasterSimulator.tsx"
      - "frontend/src/components/ui/layout/Header.tsx"
      - "frontend/src/tests/app/headerDesktopNav.test.tsx"
    parecer:
      "Caminhos tocados apenas por evolucao escopada e testada da rodada de
      routing 2026-12-09 (ver HANDOFF-2026-12-09-routing-wiring); declaracoes
      ancoradas preservadas no que nao foi supersedido."
  - registro: "registro-2026-12-09-python3153-sonar-automacoes"
    caminhos:
      - ".claude/agent-memory/tinsel-alpha/MEMORY.md"
    parecer:
      "Append-only: secao datada 2026-12-09 acrescida a memoria do condutor;
      conteudo ancorado intacto."
  - registro: "validacao-2026-09-13-o-all-do-pmev-postflop-matrix"
    caminhos:
      - "engine/pmev_postflop_matrix.py"
    parecer:
      "Apenas selo de status comentado (auditoria de routing 2026-12-09); logica
      do motor intacta."
  - registro: "registro-2026-12-07-frontend-goldfish-o1-o6"
    caminhos:
      - "ROUTES.md"
      - "frontend/scripts/check-routes-parity.mjs"
      - "frontend/src/lib/content-article.ts"
      - "frontend/src/lib/editorial-catalog.ts"
      - "frontend/src/proxy.ts"
    parecer:
      "Rotas e escopo atualizados pela auditoria de routing 2026-12-09 (37 APIs,
      tiers declarados, paridade fortalecida); verificacoes de paridade seguem
      verdes."
  - registro: "design-2026-12-06-roadmap-reestruturacao-e-paradigmas-pmev"
    caminhos:
      - "frontend/src/components/files/UniversalDocumentViewer.tsx"
    parecer:
      "3 re-exports de tipos mortos removidos do viewer (knip limpo);
      comportamento do componente inalterado."
  - registro: "research-pmev-experimentos-controlados-h3-h4-h8"
    caminhos:
      - "engine/pmev_controlled_experiments.py"
    parecer:
      "Apenas selo de status comentado (auditoria de routing 2026-12-09) e ruff
      format do bloco inserido; logica intacta."
  - registro: "research-pmev-spec-v0-1"
    caminhos:
      - "engine/pmev_late_registration.py"
    parecer:
      "Apenas selo de status comentado (auditoria de routing 2026-12-09); logica
      intacta."
  - registro: "plan-pmev-contract-port-2026-09-01"
    caminhos:
      - "engine/pmev_controlled_experiments.py"
      - "engine/pmev_late_registration.py"
    parecer:
      "Apenas selos de status comentados (auditoria de routing 2026-12-09);
      logica dos motores intacta."
  - registro: "registro-2026-09-04-lighthouse-certificado-e-o-certificado-que-nao-viajava"
    caminhos:
      - ".gitignore"
    parecer: "Ignore cirurgico de artefato runtime (data/vegaml_gold_memory-rag.jsonl) e de queue/ nesta rodada; datasets versionados preservados."
  - registro: "registro-2026-09-14-benchmark-icm-chipev-em-hand-history-e-next-env"
    caminhos:
      - ".gitignore"
    parecer: "Ignore cirurgico de artefato runtime (data/vegaml_gold_memory-rag.jsonl) e de queue/ nesta rodada; datasets versionados preservados."
  - registro: "2026-09-22-auditoria-frontend-4-itens"
    caminhos:
      - ".gitignore"
    parecer: "Ignore cirurgico de artefato runtime (data/vegaml_gold_memory-rag.jsonl) e de queue/ nesta rodada; datasets versionados preservados."
  - registro: "registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime"
    caminhos:
      - ".gitignore"
    parecer: "Ignore cirurgico de artefato runtime (data/vegaml_gold_memory-rag.jsonl) e de queue/ nesta rodada; datasets versionados preservados."
  - registro: "registro-2026-11-12-gitignore-claude-symlinks"
    caminhos:
      - ".gitignore"
    parecer: "Ignore cirurgico de artefato runtime (data/vegaml_gold_memory-rag.jsonl) e de queue/ nesta rodada; datasets versionados preservados."
  - registro: "registro-2026-11-12-gitignore-history-e-extensions"
    caminhos:
      - ".gitignore"
    parecer: "Ignore cirurgico de artefato runtime (data/vegaml_gold_memory-rag.jsonl) e de queue/ nesta rodada; datasets versionados preservados."
  - registro: "registro-2026-11-15-harmonizacao-sota-champions-seguranca"
    caminhos:
      - ".gitignore"
    parecer: "Ignore cirurgico de artefato runtime (data/vegaml_gold_memory-rag.jsonl) e de queue/ nesta rodada; datasets versionados preservados."
  - registro: "registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real"
    caminhos:
      - ".gitignore"
    parecer: "Ignore cirurgico de artefato runtime (data/vegaml_gold_memory-rag.jsonl) e de queue/ nesta rodada; datasets versionados preservados."
referencias_nao_resolviveis:
  - scripts/ops/avaliar_impacto_sessao.py
---

# HANDOFF — Auditoria de routing/wiring, correcoes integradas e Chrysalis ligado

**Condutor:** Tinsel Alpha Free `[Tier 1]` — modelo `tinsel-alpha-free`, veículo
`opencode`, supervisão assistida, sessão `ses_da31c10c6ffeG6aDZblVkUKt1Z`  
**Tier 0:** Raphael Vitoi (auditoria pedida, correções aprovadas em duas ordens
expressas nesta sessão: "Recomendações aprovadas…" e "Aprovado. Faça-o útil,
otimizado e adaptado.", seguidas de revisão + handoff + commit + push
condicionados a gate)  
**Base:** `master @ bef8fcf1` (sincronizado com `origin/master` ao abrir a
rodada)  
**Relato completo:** `reports/AUDITORIA-2026-12-09-routing-wiring.md` (§1–§10
achados; §11 correções; §12 Chrysalis)

## Completed

- Auditoria completa de routing/wiring (inventário executável, knip, probes,
  grafo de imports) com relatório §1–§10.
- **Honestidade:** `InsolvencyMatrix` sem dado fabricado (estados vazia/
  calculando); `PredictiveProfilePanel` declara sem-sessão/sem-modelo.
- **Escopo em 4 tiers declarados** no `ROUTES.md` + gate no `proxy.ts` (laya e
  engine-capabilities no tier operador), sitemap sem `/templo*`, Header/Footer
  gateados por sessão, bayesian com fonte única + zod.
- **Arquivamentos com ponteiro** (`archive/auditoria-routing-2026-12-09/` com
  README de restauração): `/api/og`, laya bare, barrel
  `archive/auditoria-routing-2026-12-09/frontend/lib-index.ts`, 12 renames
  `git mv` preservando história; excisões mortas provadas.
- **Integrações:** Toy Games vivo no artigo; Matrix-Free com WASM opt-in;
  DeepStack/Rebel/Claudico na allowlist canonical + Frontier (fallbacks locais
  rotulados); `speculativeSolve` corrigido (2 bugs de contrato) e integrado ao
  Templo Laya; heurística Laya unificada na lib; formulário `validate-plan` no
  painel Chrysalis (+ testes dos 2 painéis sem cobertura).
- **Fontes ligadas:** `Lesson` no loader de aulas; quiz Prisma+fixture fundidos
  (banco offline degrada); `IcmScenario` publicado no Atlas;
  `VitoiPerspectiveMetric` lido no analytics; `PmevBenchmarkStudy` sincronizado
  ao schema Prisma e lido no benchmark; parser preditivo único
  (`frontend/src/lib/server/predictive-profile.ts`).
- **hm2→κ:** `scripts/validation/calibrar_kappa_hm2.py` mediu 60.000 mãos de
  torneio (VPIP 24,43%, agressão 0,4932) → κ=0,8068 em
  `data/kappa_calibration.json` (baseline declarada como premissa), consumido
  pelos toggles de PmLens/Perspective com proveniência na tela.
- **Chrysalis ligado:** lifecycle idempotente no Nexus (kickoff no startup
  - lazy no health, cooldown anti-spam, loopback-only,
    `CHRYSALIS_AUTOSTART=false` desliga) e saúde em duas camadas (`/v1/health`
    público degradado declarado; `/v1/apps` com `CHRYSALIS_API_TOKEN` opcional
    via Bearer). Serviço no ar ao fim da rodada. Fronteira AGPL intacta
    (HTTP-only, zero código copiado).
- **Acessórios:** `tools.yaml` populado e validado no binário real; catálogo de
  scripts regenerado por gerador persistente (18/160 com cobertura honesta);
  selos de status em 17 motores test-only/pesquisa; paridade fortalecida (token
  exato, anti-fantasma, contagens, permanentes) provada por mutação com restore
  byte-exato; subset FontAwesome regenerado (`fa-chart-area`).

## In Progress

- Nenhum pacote aberto. Commit desta rodada (assinatura do condutor) e push
  subsequente executados logo após este registro, sob a ordem "revise, corrija,
  otimize, melhore, envelope, valide" do Tier 0.

## Blocked / Failed

- `suite_verde.py`: verde com skips ambientais declarados (perfil CDP Measure
  `:9226` ausente; `nexus_core_rust`/`quantum_tensor` não compilados) e
  **marcador não gravado** por 1 arquivo untracked de runtime
  (`data/vegaml_gold_memory-rag.jsonl`, 1769 bytes, artefato runtime/teste fora
  do commit por desenho).
- Gate CWV: exit 0 **FRÁGIL** — Fase 1 medida no perfil fallback `:9223` (o gate
  declara não equivaler ao Measure `:9226`); CVE/SRI/higiene PASS integrais.
- Instância Nexus em execução só assume o kickoff Chrysalis no próximo restart
  natural (processo do autor não foi tocado nesta sessão).

## Key Decisions

- Namespace `/api/sota/*` bipartido resolvido por **declaração de tiers** (não
  por trancar a computação pública que o simulador público usa): cálculo puro
  sem estado/segredo é público-computacional; dado de operador é tier operador
  no proxy.
- Barrel `archive/auditoria-routing-2026-12-09/frontend/lib-index.ts` arquivado
  (não "integrado"): zero importadores runtime medidos; mantê-lo como entry do
  knip mascarava exports mortos.
- Quiz funde banco+fixture com **banco primeiro** (nada publicado se perde;
  fixture deduplicada sai) em vez de trocar a fonte e encolher o quiz.
- κ derivado com **baseline declarada como premissa** no JSON: contagens são
  medidas, a derivação é modelo nomeado — nunca misturados.
- Chrysalis: lifecycle gerencia **só o processo**; token de conta só via
  env/registro (`CHRYSALIS_API_TOKEN`), nunca lendo o arquivo de credencial do
  serviço.
- **Persistence-type-changes:** `PmevBenchmarkStudy` adicionado ao
  `schema.prisma` sincronizando tabela já existente no SQLite local (sem
  migração de dados; `prisma validate` + `generate` ok);
  `data/kappa_calibration.json` novo (artefato versionado de medição);
  `tools.yaml` ganha source sqlite read-only; `.gitignore` ganha `queue/`.

## Impacto da sessão (avaliador agnóstico, proxies declarados)

`scripts/ops/avaliar_impacto_sessao.py --markdown` (janela 12h do avaliador, não
só esta sessão — baseline de commits anteriores incluída):

| Dimensão                     |  Antes | Depois | Direção  | Peso |
| :--------------------------- | -----: | -----: | :------- | ---: |
| pendências abertas           |    0.0 |    0.0 | estável  |    3 |
| economia de tokens MCP       | 40.56% | 40.56% | estável  |    2 |
| latência S1 (ms)             | 0.0769 | 0.0693 | melhorou |    2 |
| TTFB (ms, artefato anterior) |  82.01 | 115.98 | piorou   |    2 |
| resolução de tarefas         | 100.0% | 100.0% | estável  |    1 |

Pools OpenRouter (do mesmo avaliador): **32 chaves, 32 ativas, score 80.0** (T1:
5, T2: 10, T3: 5, T4: 12; 0 bloqueadas, 0 revogadas). ROI qualitativo do
avaliador: **0.0 NEUTRO** (fórmula sobre a janela ampla; proxies declarados, não
causais — a entrega desta sessão entra pela próxima janela). CWV do artefato
anterior do avaliador (LCP 416.4ms/CLS 0/axe 0) diverge do gate de hoje (exit 0
FRÁGIL, perfil fallback) — prevalece o gate fresco acima.

## Evidence (comando → saída literal, exit codes reais)

```text
node frontend/scripts/check-routes-parity.mjs
  ✓ Paridade OK: 55 páginas + 37 APIs + 13 redirects + catálogo 29 artigos (28 físicos) + Next ^16.5.0   EXIT 0
npm --workspace frontend run test
  Test Suites: 144 passed, 144 total · Tests: 899 passed, 899 total   EXIT 0
python -m pytest (escopo: cli_nexus, desambiguacao, engines selados, PMev)
  169 passed   EXIT 0
python -m pytest tests/test_record_index.py   → 54 passed   EXIT 0
python -m pytest tests/test_cwv_gate_truthfulness.py → 28 passed   EXIT 0
python scripts/ops/suite_verde.py        → [SUITE] verde ... EXIT 0 (skips declarados)
npm run typecheck                        → tsc --build, EXIT 0
npm --workspace frontend run lint        → eslint ., EXIT 0
npx knip (frontend/)                     → sem achados, EXIT 0
pwsh scripts/ops/cwv_gate.ps1            → Errors 0, Warnings 1 (perfil), EXIT 0
pwsh scripts/ops/record_anchor_gate.ps1  → APROVADO (110 arquivos em stage à época), EXIT 0
curl :8788/v1/health                     → {"ok":true,"version":"1.0.6",...} 200
curl :17042/api/v1/chrysalis/health      → 401 sem token (gate correto); :17042/health 200
toolbox.exe --config=tools.yaml --stdio  → initialize ok, 1 source, 3 tools
```

## Calibração §8.3

Nenhum score fornecido pelo Tier 0 nesta sessão — **sem evento de feedback
criado** (nunca inventar nota). O avaliador registra portão com 3 sessões
elegíveis no lastro (quorum atingido); a calibração formal segue aguardando
arbitragem presencial do Tier 0.

## Próximo passo

1. Commit assinado desta rodada + push (executados em sequência a este registro,
   sob a ordem expressa do Tier 0).
2. Opcional do operador: definir `CHRYSALIS_API_TOKEN` (HKCU) para a contagem
   real de apps Chrysalis no painel.
3. Na próxima janela de manutenção: rodar o gate CWV com o perfil Measure
   `:9226` ativo para certificação em paridade plena.
