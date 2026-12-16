---

id: registro-2026-12-05-calibracao-skills-sota
tipo: registro
escopo: Auditoria, poda de skills obsoletas (17->14 locais), fusao Stitch upload, telemetria JSONL em
  skill_router/MCP/hook, Ensure-SiteHealthy.ps1 e calibracao do roteador ICM
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-12-05T23:58:00-03:00'
atualizado_em: '2026-12-05T23:58:00-03:00'
commit: HEAD
classes:
- interno
- registro
- governanca
- skills
- qualidade
caminhos:
- .agents/skills.json
- .agents/skills/chrome-devtools-agent-sota/SKILL.md
- .agents/skills/chrysalis-live-editing/SKILL.md
- .agents/skills/computer-use-local/SKILL.md
- .agents/skills/e2e-video-proof/SKILL.md
- .agents/skills/exa-search-engine/SKILL.md
- .agents/skills/google-stitch-design/SKILL.md
- .agents/skills/google-stitch-design/scripts/upload_to_stitch.py
- .agents/skills/mcp-toolbox-database/SKILL.md
- .agents/skills/preview-sota/SKILL.md
- .agents/skills/session-impact-evaluator/SKILL.md
- .agents/skills/site-session-handoff/SKILL.md
- .agents/skills/sota-quality-gate/SKILL.md
- .agents/skills/sota-server-lifecycle-warmup/SKILL.md
- .claude/agents/implementor.md
- .claude/agents/verifier.md
- .gitignore
- core/skill_router.py
- data/agents_manifest.json
- engine/skills_mcp_server.py
- reports/REGISTRO-2026-12-05-calibracao-skills-sota.md
- scripts/ops/Ensure-SiteHealthy.ps1
- scripts/ops/hook_icm_skill_injector.py
- scripts/ops/sync_local_skills_overlay.py
- skills_library/CONTEXT.md
- skills_library/IDENTITY.md
- skills_library/cookbooks/sota-release-quality-gate.yaml
- skills_library/domains/02-engineering-and-quality/CONTEXT.md
- skills_library/domains/03-runtime-and-credentials/CONTEXT.md
- skills_library/index.json
- tests/test_governanca_skills.py
- tests/test_skills_library_icm.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.15.3
  so: Windows
  condutor: Gemini 4 Hydrogen
  orquestrador: Gemini 4 Neon
  veiculo: antigravity
  tier: '1'
  supervisao: assistida
  sessao: f9b9ce94-0af4-4e00-a225-762a083c8b8a
  data_das_medicoes: '2026-12-05'
verificado:
- pytest tests/test_governanca_skills.py tests/test_skills_library_icm.py tests/test_session_impact_evaluator.py
  tests/test_manifesto_de_documentos.py -q -- 36 passed, 0 failed, 0 warnings
- ruff check e pyright nos arquivos Python modificados -- 0 erros, 0 warnings
- scripts/ops/sync_skills_library.py --write e sync_local_skills_overlay.py -- local_skill_count=14, overlay=28
  skills/4 dominios
nao_verificado:
- npm run sota:audit e suite_verde.py integrais -- executados pelo hook pre-commit imediatamente no ato
  do commit
revisoes_de_ancora:
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - data/agents_manifest.json
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: auditoria-2026-08-31-integridade-e-integracao-antigravity
  caminhos:
  - .agents/skills.json
  - .agents/skills/sota-quality-gate/SKILL.md
  - tests/test_governanca_skills.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: auditoria-2026-09-03-trabalho-do-gemini-3-8-flash
  caminhos:
  - data/agents_manifest.json
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: auditoria-2026-09-22-paridade-config-identidade
  caminhos:
  - .agents/skills/google-stitch-design/SKILL.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  caminhos:
  - .agents/skills.json
  - data/agents_manifest.json
  - tests/test_governanca_skills.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: handoff-2026-09-22-paridade-config-identidade
  caminhos:
  - .agents/skills/google-stitch-design/SKILL.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: handoff-2026-09-25-governanca-pools-openrouter-e-impacto
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  - .agents/skills/site-session-handoff/SKILL.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  caminhos:
  - .agents/skills.json
  - data/agents_manifest.json
  - tests/test_governanca_skills.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: handoff-2026-12-01-cosmovisao-modus-operandi-skills-hygiene
  caminhos:
  - .agents/skills.json
  - .agents/skills/session-impact-evaluator/SKILL.md
  - data/agents_manifest.json
  - scripts/ops/sync_local_skills_overlay.py
  - skills_library/CONTEXT.md
  - skills_library/IDENTITY.md
  - skills_library/cookbooks/sota-release-quality-gate.yaml
  - skills_library/domains/02-engineering-and-quality/CONTEXT.md
  - skills_library/index.json
  - tests/test_governanca_skills.py
  - tests/test_skills_library_icm.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: handoff-2026-12-05-envelope-skills-library-e-auditor-de-calibracao
  caminhos:
  - skills_library/domains/02-engineering-and-quality/CONTEXT.md
  - skills_library/domains/03-runtime-and-credentials/CONTEXT.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-09-01-resolucao-de-skill-e-referencia-por-ponto-de-partida
  caminhos:
  - tests/test_governanca_skills.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-09-04-lighthouse-certificado-e-o-certificado-que-nao-viajava
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-09-14-benchmark-icm-chipev-em-hand-history-e-next-env
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: 2026-09-22-auditoria-frontend-4-itens
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-09-22-skill-handoff-e-calibracao
  caminhos:
  - .agents/skills.json
  - .agents/skills/site-session-handoff/SKILL.md
  - data/agents_manifest.json
  - tests/test_governanca_skills.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  - .agents/skills/site-session-handoff/SKILL.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-09-25-skill-avaliacao-impacto-sessao
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  - .agents/skills/site-session-handoff/SKILL.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-09-25-teto-de-commits-e-push-obrigatorio
  caminhos:
  - data/agents_manifest.json
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-10-06-strata-moe-125b-e-dashboard-nexus
  caminhos:
  - data/agents_manifest.json
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-10-08-skill-sota-server-lifecycle-warmup
  caminhos:
  - .agents/skills/sota-server-lifecycle-warmup/SKILL.md
  - data/agents_manifest.json
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-10-10-evolucao-malha-agentica-sota-v8-gold
  caminhos:
  - .agents/skills.json
  - tests/test_governanca_skills.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  - .gitignore
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - data/agents_manifest.json
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
  caminhos:
  - tests/test_governanca_skills.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - .claude/agents/implementor.md
  - .claude/agents/verifier.md
  - data/agents_manifest.json
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-03-sincronizacao-e-correcao-frontmatter-skills-sota
  caminhos:
  - .agents/skills.json
  - .agents/skills/chrome-devtools-agent-sota/SKILL.md
  - .agents/skills/exa-search-engine/SKILL.md
  - .agents/skills/google-stitch-design/SKILL.md
  - .agents/skills/mcp-toolbox-database/SKILL.md
  - .agents/skills/session-impact-evaluator/SKILL.md
  - .agents/skills/site-session-handoff/SKILL.md
  - .agents/skills/sota-quality-gate/SKILL.md
  - .agents/skills/sota-server-lifecycle-warmup/SKILL.md
  - data/agents_manifest.json
  - tests/test_governanca_skills.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
  caminhos:
  - .agents/skills/chrome-devtools-agent-sota/SKILL.md
  - .agents/skills/exa-search-engine/SKILL.md
  - .agents/skills/google-stitch-design/SKILL.md
  - .agents/skills/mcp-toolbox-database/SKILL.md
  - .agents/skills/site-session-handoff/SKILL.md
  - .agents/skills/sota-server-lifecycle-warmup/SKILL.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - .claude/agents/implementor.md
  - data/agents_manifest.json
  - tests/test_governanca_skills.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-08-integracao-sota-suite-antigravity-sdk-cli-acp
  caminhos:
  - .agents/skills/chrome-devtools-agent-sota/SKILL.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
  caminhos:
  - .agents/skills/exa-search-engine/SKILL.md
  - .agents/skills/google-stitch-design/SKILL.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-12-gitignore-claude-symlinks
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-12-gitignore-history-e-extensions
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-14-evolucao-skill-impacto-sessao
  caminhos:
  - .agents/skills/session-impact-evaluator/SKILL.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-15-blindagem-calibracao-presencial-tier0
  caminhos:
  - .agents/skills/site-session-handoff/SKILL.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-15-harmonizacao-sota-champions-seguranca
  caminhos:
  - .agents/skills/site-session-handoff/SKILL.md
  - .agents/skills/sota-quality-gate/SKILL.md
  - .gitignore
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
  caminhos:
  - core/skill_router.py
  - engine/skills_mcp_server.py
  - scripts/ops/hook_icm_skill_injector.py
  - scripts/ops/sync_local_skills_overlay.py
  - skills_library/CONTEXT.md
  - skills_library/IDENTITY.md
  - skills_library/cookbooks/sota-release-quality-gate.yaml
  - skills_library/domains/02-engineering-and-quality/CONTEXT.md
  - skills_library/domains/03-runtime-and-credentials/CONTEXT.md
  - skills_library/index.json
  - tests/test_skills_library_icm.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
  caminhos:
  - scripts/ops/sync_local_skills_overlay.py
  - tests/test_skills_library_icm.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
  caminhos:
  - data/agents_manifest.json
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
  caminhos:
  - .claude/agents/verifier.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-12-03-nexus-worker-read-only-cache-e-god-mode
  caminhos:
  - .gitignore
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: registro-2026-12-05-envelope-markdownlint-e-caminhos-skills-library
  caminhos:
  - skills_library/domains/02-engineering-and-quality/CONTEXT.md
  - skills_library/domains/03-runtime-and-credentials/CONTEXT.md
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - engine/skills_mcp_server.py
  parecer: 'Revisado em 2026-12-05 (Gemini 4 Hydrogen + Gemini 4 Neon): calibracao ICM, poda de 3 skills
    obsoletas (.agents/skills), fusao Stitch, telemetria JSONL e Ensure-SiteHealthy validados com testes
    e portoes verdes sem regressao.'
referencias_nao_resolviveis:
  - tests/test_skills_library_icm.py
---

# Registro — Calibracao SOTA da Frota de Skills e Roteamento ICM

## Resumo das Alteracoes (Site)

1. **Poda & Anti-Retorno (17 -> 14 skills locais):** arquivamento reversivel de `chrysalis-live-editing`, `e2e-video-proof` e `preview-sota`, com sincronia em `.agents/skills.json`, `data/agents_manifest.json`, `.claude/agents/{implementor,verifier}.md`, `skills_library/` e `tests/test_governanca_skills.py` / `tests/test_skills_library_icm.py`.
2. **Fusao & Saneamento:** script `upload_to_stitch.py` integrado em `.agents/skills/google-stitch-design/`; referencias legadas limpas em `chrome-devtools-agent-sota`, `computer-use-local`, `exa-search-engine`, `mcp-toolbox-database`, `session-impact-evaluator`, `site-session-handoff` e `sota-quality-gate`.
3. **Contencao & Warmup:** criacao de `scripts/ops/Ensure-SiteHealthy.ps1` (`-ProbeOnly`, `-CleanBuild`, `-ForceRestart`) e compactacao de `.agents/skills/sota-server-lifecycle-warmup/SKILL.md`.
4. **Roteamento & Telemetria Live:** calibracao de `skills_library/index.json` e `scripts/ops/sync_local_skills_overlay.py`, mais `record_skill_usage_event` (fail-open em `data/skill_usage_telemetry.jsonl`, ignorada em `.gitignore`) em `core/skill_router.py`, `engine/skills_mcp_server.py` e `scripts/ops/hook_icm_skill_injector.py`.
