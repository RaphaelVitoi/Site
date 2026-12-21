---
id: registro-2026-12-21-sprint1-sprint2-security-pmev-bff
tipo: registro
escopo: Sprints 1 e 2 da avaliacao pos-merge (2026-12-21) -- build/contratos, SSRF Cloud Run, fleuma_bridge, 5 bugs PMev (Python+WASM), custo_estimado cliff, token['jwt'] e auth/rate-limit BFF
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-21T14:29:00-03:00'
atualizado_em: '2026-12-21T14:29:00-03:00'
classes:
- interno
- medido
- seguranca
- pmev
caminhos:
- Dockerfile
- ROUTES.md
- docker-compose.yml
- engine/fleuma_bridge.py
- engine/game_theory_solvers.py
- engine/pmev_falsification.py
- engine/pmev_mfg_1d.py
- engine/vitoi_perspective_engine.py
- frontend/prisma/seed.ts
- frontend/public/wasm/vitoi_equity_engine_bg.wasm
- frontend/src/app/api/sota/laya/predict/route.ts
- frontend/src/app/api/sota/laya/solve/route.test.ts
- frontend/src/app/api/sota/laya/solve/route.ts
- frontend/src/app/api/sota/laya/status/route.test.ts
- frontend/src/app/api/sota/laya/status/route.ts
- frontend/src/app/api/v1/rag/route.ts
- frontend/src/app/api/v1/telemetry/route.ts
- frontend/src/app/api/v1/voice/tts/route.test.ts
- frontend/src/app/api/v1/voice/tts/route.ts
- frontend/src/auth.ts
- frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm
- httpmesh/bridge.py
- httpmesh/clients.py
- llm/model_registry.py
- package.json
- tests/test_dockerfile_closure_runtime.py
- tests/test_sprint1_security_and_pmev.py
- tests/test_sprint2_pmev_and_registry.py
- tests/test_vitoi_perspective_engine.py
- wasm-equity/lib.rs
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 5d6293a34893ce46c7b21abbd127ab991a94edb4
  session_id: 040f6c9f-ba13-4fe1-99e4-df792598372f
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-21'
verificado:
- 'cargo test em wasm-equity (13 passed, 0 failed) e npm run wasm:build (wasm-opt OK).'
- 'npm run typecheck (0 erros) e Jest nas 4 rotas afetadas (4 suites, 13 passed, 0 erros/warnings).'
- 'pytest nas 8 suites afetadas (95 passed, 0 erros/warnings) e ruff check (All checks passed!).'
- 'node frontend/scripts/check-routes-parity.mjs (Paridade OK: 55 paginas + 37 APIs + 13 redirects + Next ^16.5.3).'
nao_verificado:
- 'docker build real do Dockerfile e docker-compose.yml nao executado nesta estacao; existencia dos paths de COPY validada via test_todo_copy_do_dockerfile_existe_no_disco.'
- 'security/mcp-server (submodulo externo) e Sprint 3 (anti-entropia reports/, MEMORY.md, HAC) ainda pendentes.'
---

# Registro — Sprints 1 e 2 (Build, Segurança, PMev & BFF)

- **Sprint 1:** correção de `Dockerfile`/`docker-compose.yml`/`ROUTES.md`/`package.json`/`seed.ts`, proteção SSRF em `httpmesh/bridge.py` + `clients.py`, hardening de `fleuma_bridge.py` e 3 correções PMev Python (`MDF_PMev`, `H9`, `prior_kappa` no FPK).
- **Sprint 2:** `node_ev` ponderado em Pluribus (Python + WASM), kernel `wasm-equity/lib.rs` (`is_combo_valid >= 338 B`, remoção de dupla penalidade `kappa`, fallback de colisão), `custo_estimado()` com `date.today()` default, assinatura HS256 `token['jwt']` em `auth.ts` e endurecimento de auth/limites/rate-limit em `laya/*`, `voice/tts`, `telemetry` e `rag`.
- **Reconciliação:** âncoras históricas revisadas em lote via `record_gate.py --plano-reconciliacao`.
