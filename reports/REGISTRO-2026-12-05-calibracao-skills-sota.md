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
referencias_nao_resolviveis:
  - tests/test_skills_library_icm.py
---

# Registro — Calibracao SOTA da Frota de Skills e Roteamento ICM

## Resumo das Alteracoes (Site)

1. **Poda & Anti-Retorno (17 -> 14 skills locais):** arquivamento reversivel de `chrysalis-live-editing`, `e2e-video-proof` e `preview-sota`, com sincronia em `.agents/skills.json`, `data/agents_manifest.json`, `.claude/agents/{implementor,verifier}.md`, `skills_library/` e `tests/test_governanca_skills.py` / `tests/test_skills_library_icm.py`.
2. **Fusao & Saneamento:** script `upload_to_stitch.py` integrado em `.agents/skills/google-stitch-design/`; referencias legadas limpas em `chrome-devtools-agent-sota`, `computer-use-local`, `exa-search-engine`, `mcp-toolbox-database`, `session-impact-evaluator`, `site-session-handoff` e `sota-quality-gate`.
3. **Contencao & Warmup:** criacao de `scripts/ops/Ensure-SiteHealthy.ps1` (`-ProbeOnly`, `-CleanBuild`, `-ForceRestart`) e compactacao de `.agents/skills/sota-server-lifecycle-warmup/SKILL.md`.
4. **Roteamento & Telemetria Live:** calibracao de `skills_library/index.json` e `scripts/ops/sync_local_skills_overlay.py`, mais `record_skill_usage_event` (fail-open em `data/skill_usage_telemetry.jsonl`, ignorada em `.gitignore`) em `core/skill_router.py`, `engine/skills_mcp_server.py` e `scripts/ops/hook_icm_skill_injector.py`.
