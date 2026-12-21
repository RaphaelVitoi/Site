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
