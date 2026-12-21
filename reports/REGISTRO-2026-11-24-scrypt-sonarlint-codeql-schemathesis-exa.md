---

id: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
tipo: registro
escopo: Site -- conciliacao scrypt (os.urandom(16), n=16384, dklen=32) em fingerprints
  CodeQL/SonarLint S2053/S5344, bump schemathesis>=4.34.2, constante _PYTEST_LOG_CLI_OFF
  (S1192), blindagem ASCII em test_sota_deps_roi_2026_11.py e avanco do submodulo
  skills/exa-mcp-server (434d7e2).
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-11-24T12:50:47-03:00'
atualizado_em: '2026-11-24T12:50:47-03:00'
commit: HEAD
classes:
- interno
- registro
- infraestrutura
- seguranca
- governanca
caminhos:
- core/mesh_integrations.py
- llm/decision_pool.py
- llm/gemini_pool.py
- llm/media_pool.py
- llm/openrouter_pool.py
- pyproject.toml
- reports/REGISTRO-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa.md
- scripts/ops/suite_verde.py
- skills/exa-mcp-server
- tests/test_sota_deps_roi_2026_11.py
- uv.lock
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.15.3
  so: Windows
  condutor: Gemini 4 Hydrogen
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-11-24'
verificado:
- ruff check e ruff format --check em todos os 7 arquivos Python modificados -- 0
  erros, 0 pendencias de formatacao
- pyright nos 7 arquivos Python modificados -- 0 erros, 0 warnings
- uv pip check (251 pacotes compativeis) apos bump de schemathesis 4.34.1 -> 4.34.2
- pytest (gemini_pool, openrouter_pools, gemini_decisions, media_pool, suite_verde,
  mesh_integrations, patches_skills, sota_deps_roi_2026_11) -- 126 passed, 0 erros
  e 0 warnings
- submodulo skills/exa-mcp-server commit 434d7e2 (agnost ^0.2.2, exa-js, jose, @upstash/*)
  validado (vitest 13 arquivos / 158 testes) e publicado em fork
nao_verificado:
- Reanalise remota do CodeQL Advanced Setup apos push para origin/master
referencias_nao_resolviveis:
  - llm/decision_pool.py
  - llm/gemini_pool.py
  - llm/openrouter_pool.py
---

# Registro -- Conciliacao scrypt/CodeQL/SonarLint, Schemathesis 4.34.2 e Submodulo exa-mcp-server

## Sintese

1. **Conciliacao CodeQL x SonarLint (`S2053`/`S5344`) nos fingerprints (`_key_sha8`/`_sha8`):**
   - `core/mesh_integrations.py`, `llm/decision_pool.py`, `llm/gemini_pool.py`, `llm/media_pool.py` e `llm/openrouter_pool.py` atualizados para `hashlib.scrypt(..., salt=os.urandom(16), n=16384, r=8, p=1, dklen=32).hex()[:8]` com `@lru_cache(maxsize=256)`.
2. **Qualidade, Blindagem ASCII e Dependencias Python:**
   - `scripts/ops/suite_verde.py`: extraida constante `_PYTEST_LOG_CLI_OFF = "log_cli=false"` (`python:S1192`).
   - `tests/test_sota_deps_roi_2026_11.py`: substituido caractere nao-ASCII na docstring (blindagem ASCII).
   - `pyproject.toml` e `uv.lock`: `schemathesis` elevado de `>=4.34.1` para `>=4.34.2` nos grupos espelhados `dev`.
3. **Submodulo `skills/exa-mcp-server`:**
   - Commit `434d7e2` publicado em `fork/chore/sonarlint-campaign-20260911` (`agnost ^0.2.2`, `exa-js ^2.29.0`, `jose ^6.2.18`, `@upstash/ratelimit ^2.2.2`, `@upstash/redis ^1.41.1`) e gitlink atualizado no superprojeto.
