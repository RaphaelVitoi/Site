---
id: registro-2026-12-16-migracao-gemini-decision-2
tipo: registro
escopo:
  Site -- Migracao SOTA de Gemini Decision 1 para Gemini Decision 2 (codigo,
  testes, docs, frontends e registries)
ecossistema: nexus-sota
autor: "DeepSeek V4.1 Flash <noreply@deepseek.com>"
criado_em: "2026-12-16T18:16:28-03:00"
atualizado_em: "2026-12-16T18:20:06-03:00"
commit: HEAD
classes:
  - interno
  - sota
  - decisao
caminhos:
  - .agents/rules/decision-roi-framework.md
  - .agents/skills/montecarlo-integrado/SKILL.md
  - .claude/GOVERNANCA/COSMOVISAO.md
  - CLAUDE.md
  - api/v1/handlers.py
  - core/decision_roi_engine.py
  - data/credential_registry.json
  - data/engine_capabilities.json
  - docs/ARQUITETURA_PADRAO_OURO_SOTA_2026.md
  - docs/POOLS-DE-CHAVES.md
  - docs/triad/stitch_agent.md
  - engine/dream_timesfm_forecaster.py
  - engine/skills_mcp_server.py
  - engine/stitch_bridge.py
  - frontend/src/app/(lab)/templo/s1-cascade/layout.tsx
  - frontend/src/app/(lab)/templo/s1-cascade/page.tsx
  - frontend/src/app/(lab)/templo/s1-cascade/types.ts
  - frontend/src/app/api/sota/s1/probe/route.ts
  - llm/gemini_decisions.py
  - llm/laya_solver_adapter.py
  - reports/REGISTRO-2026-12-16-migracao-gemini-decision-2.md
  - tests/test_api_game_theory_handlers.py
  - tests/test_engine_capability_registry.py
  - tests/test_gemini_decisions_decision2.py
  - tests/test_laya_fase5_solver_adapter.py
  - tests/test_s1_cascade_evolution.py
referencias_nao_resolviveis:
  - nucleo/rules_ssot/kernel.md
verificado:
  - guia oficial gemini-api 2.13.0 (migration.md e SKILL.md) conferido -- noul
    [0,1] pleno, confidence max(noul, 1 - noul), score confidence por
    agrupamento, ultra_high imagem-only e audio sem resolution
  - smoke HTTP live gemini-decision-2 (2026-12-16) -- engine/model
    gemini-decision-2, 3/3 respostas (noul/choice/score), 2736.7 ms, 215 tokens,
    runtime google-genai v1beta (cloud); score confidence 0.476 !=
    top_probability 0.536 confirma agrupamento
  - ruff check sem achados nos arquivos Python alterados do Site
  - 7 arquivos afetados sob pytest-xdist --dist loadfile (modo do suite_verde)
    -- 107 passed; access violation em safetensors/torch no single-process e
    mitigado pelo isolamento por arquivo
  - tests/test_gemini_decisions_decision2.py 19 passed; arquivos afetados
    individualmente verdes (19+12+11+10+29+7); guardas de governanca do Site 125
    passed
  - raiz -- 48 testes (limites de contexto, nucleo compartilhado, divida
    declarada, skills hygiene) verdes; sync_rules_ssot.py --verificar e
    --aplicar OK; sincronizar_nucleo.py --verificar e enforce_skills_hygiene.py
    --check OK
  - GEMINI.md e adaptadores regenerados a partir da SSOT; comprimentos dos
    canonicos ancorados preservados (substituicao de mesmo tamanho)
nao_verificado:
  - suite completa do Site (executa no pre-commit via suite_verde)
  - commit e push nao autorizados nesta rodada
  - chamada HTTP live com resolution em imagem/video/PDF/audio -- regras
    validadas localmente e por testes hermeticos, nao exercitadas contra a API
revisoes_de_ancora:
  - registro: "auditoria-2026-09-03-trabalho-do-gemini-3-8-flash"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "auditoria-2026-09-12-proveniencia-executavel-do-feedback"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "auditoria-2026-09-22-paridade-config-identidade"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "auditoria-2026-09-24-laya-multilingual-s1"
    caminhos:
      [
        "data/engine_capabilities.json",
        "engine/dream_timesfm_forecaster.py",
        "llm/laya_solver_adapter.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "auditoria-2026-09-24-mcp-gateway-compartilhado-e-persistencia"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "auditoria-2026-10-08-integralidade-backend"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "auditoria-2026-11-09-governanca-contexto-memoria-routing-cosmovisao"
    caminhos: [".claude/GOVERNANCA/COSMOVISAO.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento"
    caminhos: ["CLAUDE.md", "api/v1/handlers.py", "docs/POOLS-DE-CHAVES.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "auditoria-2026-12-02-documentos-canonicos"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "auditoria-2026-12-13-trilogia-tier1-e-realocacao-devin-1b"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "checkpoint-2026-06-14-infrastructure-hardening"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-08-29-governanca-8tiers-vulnerabilidades-subagents"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-08-30-auditoria-malha-agentica-e-trava-de-lfs"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-09-12-reconciliacao-calibracao-e-proveniencia"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate"
    caminhos:
      [
        "data/engine_capabilities.json",
        "tests/test_engine_capability_registry.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-09-19-documentos-loopback-sonar-e-download"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-09-22-integracao-system1-llm-dashboard"
    caminhos: ["CLAUDE.md", "api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-09-22-paridade-config-identidade"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-09-24-laya-gpu-homologacao-e-solver-bridge"
    caminhos: ["data/engine_capabilities.json", "llm/laya_solver_adapter.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-09-24-laya-multilingual-s1-integracao"
    caminhos:
      [
        "data/engine_capabilities.json",
        "engine/dream_timesfm_forecaster.py",
        "llm/laya_solver_adapter.py",
        "tests/test_laya_fase5_solver_adapter.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-09-25-governanca-pools-openrouter-e-impacto"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-10-08-auditoria-e-remediacao-backend"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-10-20-harmonizacao-tier1-gemini-38"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-11-14-decision1-laya-s1-s2-e-ancoras"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-11-15-translategemma-timesfm-laya-roi"
    caminhos:
      [
        "api/v1/handlers.py",
        "engine/dream_timesfm_forecaster.py",
        "llm/gemini_decisions.py",
        "llm/laya_solver_adapter.py",
        "tests/test_laya_fase5_solver_adapter.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao"
    caminhos: ["CLAUDE.md", "api/v1/handlers.py", "docs/POOLS-DE-CHAVES.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351"
    caminhos:
      [
        "CLAUDE.md",
        "data/engine_capabilities.json",
        "docs/ARQUITETURA_PADRAO_OURO_SOTA_2026.md",
        "engine/stitch_bridge.py",
        "llm/gemini_decisions.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-11-28-dashboard-files-ecossistema-cloud"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-12-01-cosmovisao-modus-operandi-skills-hygiene"
    caminhos: [".claude/GOVERNANCA/COSMOVISAO.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-12-01-remediacao-sonar-pyrefly-s1"
    caminhos:
      [
        "api/v1/handlers.py",
        "frontend/src/app/(lab)/templo/s1-cascade/page.tsx",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "handoff-2026-12-06-code-mode-e-turbo-2-11-14"
    caminhos: ["engine/skills_mcp_server.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "plano-laya-integracao-s1s2-pmev-2026-09-20"
    caminhos:
      ["data/engine_capabilities.json", "engine/dream_timesfm_forecaster.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-08-29-governanca-piramidal-sota"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-01-ancora-de-merge-e-instrucao-indexada"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-02-correcao-de-escala-e-timestamp-no-ledger"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-02-portao-de-calibracao-por-sessao"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-03-triade-fronteira-chico-e-concorrencia"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-04-credenciais-submodulos-e-adaptador-hrc"
    caminhos: ["engine/stitch_bridge.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-04-refinamento-sota-radar-telemetria-scanner-e-mcps"
    caminhos: ["engine/stitch_bridge.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-05-regua-para-agente-autonomo-de-nuvem"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-07-integracao-gpt6-astra-e-retirada-do-fable"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-07-procedencia-do-timesfm-e-json-do-cli"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-08-arbitragem-soberana-sobre-a-lei-de-concorrencia"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-08-auditoria-de-tipagem-e-recorte-do-fingerprint"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-09-appkey-lida-por-string-e-a-fronteira-de-autoridade"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-09-saneamento-medicao-datada-identificacao-agentes"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-12-ativacao-solvers-teoria-dos-jogos-e-multiway-pmev"
    caminhos: ["api/v1/handlers.py", "tests/test_api_game_theory_handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-12-preludio-o-instrumento-que-sabia-abrir-e-nao-fechar"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr"
    caminhos: ["api/v1/handlers.py", "tests/test_api_game_theory_handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines"
    caminhos:
      [
        "api/v1/handlers.py",
        "data/engine_capabilities.json",
        "tests/test_api_game_theory_handlers.py",
        "tests/test_engine_capability_registry.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes"
    caminhos: ["tests/test_engine_capability_registry.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-17-integracao-dream-rsi-e-timesfm-autopoiese"
    caminhos: ["engine/dream_timesfm_forecaster.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-18-saneamento-token-budget-e-harmonizacao-timesfm30"
    caminhos: ["engine/dream_timesfm_forecaster.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-19-loopback-e-visualizador-pdf-chrome"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-19-universal-document-viewer-e-seguranca-csp-pdf"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-22-skill-handoff-e-calibracao"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-23-evolucao-pendencias-laya-e-tarefas"
    caminhos: ["llm/laya_solver_adapter.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts"
    caminhos:
      [
        "api/v1/handlers.py",
        "engine/stitch_bridge.py",
        "llm/laya_solver_adapter.py",
        "tests/test_api_game_theory_handlers.py",
        "tests/test_laya_fase5_solver_adapter.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-24-harmonizacao-arquitetura-hibrida-vulkan-pytorch"
    caminhos: ["data/engine_capabilities.json"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-24-laya-gpu-homologacao-e-solver-bridge"
    caminhos: ["data/engine_capabilities.json", "llm/laya_solver_adapter.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-24-laya-multilingual-s1-integracao"
    caminhos:
      [
        "data/engine_capabilities.json",
        "engine/dream_timesfm_forecaster.py",
        "llm/laya_solver_adapter.py",
        "tests/test_laya_fase5_solver_adapter.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-24-mcp-gateway-compartilhado-e-persistencia"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-25-integracao-qwen-coder-e-blindagem-testes"
    caminhos: ["tests/test_laya_fase5_solver_adapter.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-25-skill-avaliacao-impacto-sessao"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-25-soberania-commit-push-e-staging-perpetuo"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-09-25-teto-de-commits-e-push-obrigatorio"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-10-04-http-metrics-correlation-e-worker-shutdown"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-10-08-auditoria-e-remediacao-backend"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-10-18-resolucao-sonarqube-e-saneamento-global"
    caminhos: ["engine/stitch_bridge.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-10-19-saneamento-sonarqube-timesfm-e-a11y"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-10-19-verificacao-neural-timesfm-e-evolucao-ecossistema"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-10-20-harmonizacao-tier1-e-gemini-38"
    caminhos: ["CLAUDE.md", "docs/ARQUITETURA_PADRAO_OURO_SOTA_2026.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-10-28-fortalecimento-e-harmonizacao-sota-triade-stitch-e-exa"
    caminhos: ["engine/stitch_bridge.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias"
    caminhos: ["engine/stitch_bridge.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-08-integracao-sota-triade-stitch-exa-jules"
    caminhos: ["docs/triad/stitch_agent.md", "engine/stitch_bridge.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-08-saneamento-pure-ascii-timesfm-e-handlers"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado"
    caminhos: [".claude/GOVERNANCA/COSMOVISAO.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-12-anatomia-assinatura-5-campos"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-12-arquitetura-s1-s2-llama-vulkan"
    caminhos:
      [
        "data/engine_capabilities.json",
        "docs/triad/stitch_agent.md",
        "engine/stitch_bridge.py",
        "llm/gemini_decisions.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-12-governanca-identidades-e-assinaturas"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-12-pool-multimodal-e-refactors-sonar"
    caminhos:
      [
        "CLAUDE.md",
        "data/engine_capabilities.json",
        "docs/POOLS-DE-CHAVES.md",
        "llm/gemini_decisions.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada"
    caminhos:
      ["CLAUDE.md", "data/engine_capabilities.json", "docs/POOLS-DE-CHAVES.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-12-preferencia-devin-e-data-governanca"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-12-review-sweeps-endurecimento-sota"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-14-llama-cpp-b12387-router-9931"
    caminhos: ["data/engine_capabilities.json"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-14-regua-graduada-familia-gemini-tier1"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-15-blindagem-calibracao-presencial-tier0"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-15-laya-0432-failover-arquitetura-s1"
    caminhos: ["data/engine_capabilities.json", "llm/gemini_decisions.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-17-arbitragem-soberana-bypass-portao"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-17-auditoria-fortificacao-backend-5-fases"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-17-auto-configuracao-harness-devin-swe2"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-17-fase-3-backend-estrutural-sota"
    caminhos: ["api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-17-fase-4-governanca-estrutural-sota"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-18-escopo-causal-reteste-e-arbitragem-tier0"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-21-blindagem-ascii-e-saneamento-linters"
    caminhos: ["api/v1/handlers.py", "llm/gemini_decisions.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-22-icm-rules-ssot-e-roi-s1"
    caminhos:
      [
        ".agents/rules/decision-roi-framework.md",
        "CLAUDE.md",
        "api/v1/handlers.py",
        "core/decision_roi_engine.py",
        "data/credential_registry.json",
        "docs/POOLS-DE-CHAVES.md",
        "engine/skills_mcp_server.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-24-ci-verde-e-otimizacao-suites"
    caminhos: ["llm/laya_solver_adapter.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-24-gpu-cuda124-llamacpp-e-sanitizacao-binarios"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-28-saneamento-governanca-piramide-devin-cloud"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar"
    caminhos: [".claude/GOVERNANCA/COSMOVISAO.md", "api/v1/handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-01-calibracao-seq107-otel-java-filter"
    caminhos: ["tests/test_api_game_theory_handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-04-s1-cascade-evolucao-4-pilares"
    caminhos:
      [
        "api/v1/handlers.py",
        "core/decision_roi_engine.py",
        "frontend/src/app/(lab)/templo/s1-cascade/page.tsx",
        "frontend/src/app/(lab)/templo/s1-cascade/types.ts",
        "frontend/src/app/api/sota/s1/probe/route.ts",
        "llm/gemini_decisions.py",
        "tests/test_s1_cascade_evolution.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis"
    caminhos: [".claude/GOVERNANCA/COSMOVISAO.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-05-calibracao-skills-sota"
    caminhos: ["engine/skills_mcp_server.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05"
    caminhos:
      [
        "frontend/src/app/(lab)/templo/s1-cascade/page.tsx",
        "frontend/src/app/(lab)/templo/s1-cascade/types.ts",
        "tests/test_s1_cascade_evolution.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-06-e2e-pmev-frontier-ci-verde"
    caminhos:
      [
        "api/v1/handlers.py",
        "data/engine_capabilities.json",
        "tests/test_engine_capability_registry.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-06-fase3-matrix-free-pbs-viewer"
    caminhos: ["data/engine_capabilities.json"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-06-fase4-pmev-v2-mfg-kkt"
    caminhos: ["data/engine_capabilities.json"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-06-fase5-pmev-v3-egraph-efe-portfolio"
    caminhos: ["data/engine_capabilities.json"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-06-ondas-1-4-navegacao-canonico-enciclopedia-ssot"
    caminhos:
      [
        "frontend/src/app/(lab)/templo/s1-cascade/layout.tsx",
        "frontend/src/app/(lab)/templo/s1-cascade/page.tsx",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-07-claude-otimizacao-classes-relogio-substrato"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-07-cosmovisao-agregacao-tinsel"
    caminhos: [".claude/GOVERNANCA/COSMOVISAO.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-08-emenda-e-tier1-orca"
    caminhos: [".claude/GOVERNANCA/COSMOVISAO.md", "CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-08-relatorio-equipe-orca"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-12-blueprint-equipe-orca-predicao"
    caminhos: [".agents/skills/montecarlo-integrado/SKILL.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-12-reconciliacao-ancoras-montecarlo-integrado"
    caminhos: [".agents/skills/montecarlo-integrado/SKILL.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-12-reconciliacao-arquitetura-predicao"
    caminhos: [".agents/skills/montecarlo-integrado/SKILL.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-12-reconciliacao-render-vegalite"
    caminhos: [".agents/skills/montecarlo-integrado/SKILL.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-12-relatorio-arquitetura-predicao"
    caminhos: [".agents/skills/montecarlo-integrado/SKILL.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-13-devin-tier1b-e-trilogia-fronteira"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-13-ondas-0-3-pmev-tier15-orca"
    caminhos: [".claude/GOVERNANCA/COSMOVISAO.md", "CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-13-trilogia-sessao-e-calibracao-seq114"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-13-trilogia-tier1-denso-e-refinamentos"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-15-capabilities-probe-reconciliacao"
    caminhos: ["api/v1/handlers.py", "tests/test_engine_capability_registry.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-15-deps-md032-reconciliacao"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-15-sintese-reconciliacao"
    caminhos: ["tests/test_api_game_theory_handlers.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-16-auditoria-canonicos-cosmovisao-modus-claude"
    caminhos: [".claude/GOVERNANCA/COSMOVISAO.md", "CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-16-claude-coletivos"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-16-claude-piramide-tier7"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-16-claude-refino-entropia"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-16-integracao-total-dois-repositorios"
    caminhos: ["api/v1/handlers.py", "data/engine_capabilities.json"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "registro-2026-12-16-reconciliacao-ancoras-fleuma"
    caminhos:
      [
        ".claude/GOVERNANCA/COSMOVISAO.md",
        "CLAUDE.md",
        "api/v1/handlers.py",
        "llm/gemini_decisions.py",
      ]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "relatorio-2026-06-16-auditoria-e-harmonizacao-v8-gold"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "relatorio-2026-08-29-analise-integral-ecossistema-sota-v8-gold"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "relatorio-2026-08-29-impacto-quantitativo-qualitativo-sota-v8-gold"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "spec-2026-12-06-code-mode-gateway"
    caminhos: ["engine/skills_mcp_server.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "taxonomia-canonica-de-documentacao-e-relatorios"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "validacao-2026-09-12-a-grade-que-nao-cabia-e-o-aviso-que-virou-bloqueio"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa"
    caminhos: ["CLAUDE.md"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
  - registro: "validacao-2026-11-27-omnikernel-v1-1-ab-benchmark"
    caminhos: ["engine/skills_mcp_server.py"]
    parecer:
      "Migracao Gemini Decision 2 (2026-12-16, ordem do Tier 0): atualizacao de
      referencias, semantica e proveniencia do modelo; declaracao anterior
      preservada, nao invalidada."
---

# Migracao Gemini Decision 2 — Registro

## Delta

- **Bridge e cascata (`llm/gemini_decisions.py`):** modelo e engine
  `gemini-decision-2`; `noul` em `[0, 1]` pleno com fallback de confidence
  `max(noul, 1 - noul)`; `score` preserva `confidence` de agrupamento e expoe
  `top_probability`; validacao pre-HTTP de `resolution` (imagem
  low/medium/high/ultra_high, video/PDF low/medium/high, audio sem resolution);
  proveniencia declara a semantica e a pendencia de recalibracao.
- **Limiares recalibraveis:** `decision_noul_threshold()` via
  `CHICO_DECISION_NOUL_THRESHOLD` no plano de controle;
  `_roi_s1_min_confidence()` via `CHICO_ROI_S1_MIN_CONFIDENCE` no motor `+ROI`.
- **Consumidores:** handlers S1/probe, solver adapter, stitch bridge,
  DreamTimesFM, skills MCP server, frontends da bancada S1,
  `data/engine_capabilities.json` e `data/credential_registry.json` atualizados
  para o novo engine; pool corrigido para `llm/key_pool.py`.
- **Documentacao viva:** `CLAUDE.md`, `COSMOVISAO.md` (voz preservada), regra e
  skill de decisao/montecarlo, `docs/ARQUITETURA_PADRAO_OURO_SOTA_2026.md`,
  `docs/POOLS-DE-CHAVES.md`, `docs/triad/stitch_agent.md`; SSOT da raiz
  (`nucleo/rules_ssot/kernel.md`, `decision-roi-framework.md`), `CLAUDE.md`,
  `COSMOVISAO_MALHA_SOTA_v8_GOLD.md`, `MODUS_OPERANDI.md` e label do compilador.
- **Testes:** `tests/test_gemini_decisions_decision2.py` cobre extremos de
  `noul`, `score`/`choice`, `resolution`, proveniencia, thresholds e `+ROI`;
  referencias `gemini-decision-1` atualizadas em
  `tests/test_s1_cascade_evolution.py`,
  `tests/test_api_game_theory_handlers.py`,
  `tests/test_laya_fase5_solver_adapter.py`; guarda de regressao no manifesto em
  `tests/test_engine_capability_registry.py`.
- **Preservado:** relatorios historicos, diarios e snapshots datados mantem o
  registro de epoca (Decision 1 segue ativo upstream sem data de encerramento).

## Verificacao

- `tests/test_gemini_decisions_decision2.py`: 19 passed.
- 7 arquivos afetados sob `-n 2 --dist loadfile` (mesmo modo do `suite_verde`):
  107 passed em 24.11s.
- Guardas de governanca do Site: 125 passed.
- Smoke HTTP live contra `gemini-decision-2`: 3/3 respostas (`noul` 0.927 com
  confidence igual, `choice` billing 0.969, `score` 1.511 com confidence 0.476 e
  top_probability 0.536), 2736.7 ms, 215 tokens, runtime
  `google-genai v1beta (cloud)`; proveniencia declara `noul-range=0..1` e
  `score-confidence=clustering`.
- Raiz: 48 passed; compilador SSOT aplicado e verificado; nucleo e skills
  hygiene OK.
- Lint: `ruff check` sem achados.
- Portoes de registro e ancora aprovados com o envelope revisado.

## Diagnostico do crash combinado

- Reproducao single-process: segfault (`access violation`) em
  `safetensors.torch.load_file`/`torch` dentro de `laya.agent.__init__`, no
  teste
  `test_laya_fase5_solver_adapter.py::TestLayaSolverAdapter::test_adapt_for_pluribus_modula_iterations`.
- Causa: carregamento concorrente/repetido de mmap de PyTorch/safetensors no
  mesmo processo apos outros modulos; cada arquivo isolado passa e o
  `suite_verde.py` usa `--dist loadfile` exatamente para manter cada arquivo em
  seu worker.
- Confirmado sob o modo do portao (`-n 2 --dist loadfile`): 107 passed, sem
  crash.

## Nao verificado

- Suite integral do Site (roda no pre-commit com cache por arvore).
- Chamada HTTP live com `resolution` em imagem/video/PDF/audio (regras validadas
  localmente e por testes hermeticos).
- Commit e push (aguardam ordem explicita do Tier 0).
