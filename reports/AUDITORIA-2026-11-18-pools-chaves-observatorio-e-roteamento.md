---
id: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
tipo: auditoria
escopo: Site -- Auditoria de paridade HKCU/HKLM (87 variaveis, 11 pools), expansao
  Tier 1=5 / Tier 2=10, promocao OLLAMA_CLOUD_KEY, skill key-pool-audit, otimizacao
  bidirecional de roteamento e integracao Nexus/Dashboard
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-11-18T12:38:00-03:00'
atualizado_em: '2026-11-18T12:38:00-03:00'
commit: HEAD
classes:
- interno
- medido
- auditoria
- governanca
- seguranca
- roteamento
- observatorio
caminhos:
- .agents/skills.json
- .agents/skills/key-pool-audit/SKILL.md
- .agents/skills/key-pool-audit/scripts/Audit-KeyPools.ps1
- .agents/skills/key-pool-audit/scripts/render_key_audit.py
- .claude/agents/securitychief.md
- CLAUDE.md
- api/v1/handlers.py
- api/v1/server.py
- cli/commands.py
- data/agents_manifest.json
- database/queue_manager.py
- do.ps1
- docs/INDEX.md
- docs/POOLS-DE-CHAVES.md
- docs/SCRIPTS_E_COMANDOS_DASHBOARD.md
- engine/llm_api.py
- frontend/src/app/(user)/dashboard/page.tsx
- frontend/src/app/api/sota/key-pools/route.ts
- frontend/src/app/api/sota/nexus-mesh/route.ts
- frontend/src/components/analytics/NexusKeyPoolsPanel.test.tsx
- frontend/src/components/analytics/NexusKeyPoolsPanel.tsx
- llm/budget.py
- llm/key_observatory.py
- llm/ollama_cloud.py
- llm/openrouter_pool.py
- llm/orchestrator.py
- llm/providers.py
- reports/AUDITORIA-2026-11-18-pools-chaves-observatorio-e-roteamento.md
- reports/HANDOFF-2026-11-18-observatorio-chaves-roteamento-e-calibracao.md
- reports/agent-calibration/feedback-ledger.jsonl
- scripts/ops/Set-OpenRouterKeyPools.ps1
- scripts/setup/Setup-NexusProfile.ps1
- tests/test_governanca_skills.py
- tests/test_openrouter_pools.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  session_id: a025efc1-d6ea-4fd3-bf19-a3f676f31e95
  session_started_at: '2026-11-18T10:53:00-03:00'
  condutor: Gemini 4 Hydrogen <noreply@google.com>
  modelo: gemini-4-hydrogen
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-11-18'
verificado:
- 87/87 variaveis em 11 pools ativos sincronizadas entre HKCU e HKLM com 0 FAIL,
  0 WARN e 0 formato invalido (cmd /c audit-keys -AnomaliesOnly -Strict exit 0)
- OpenRouter expandido para 32 chaves ativas em 4 tiers (Tier1=5, Tier2=10, Tier3=5,
  Tier4=12) com Tier 1 validado ao vivo (5/5 HTTP 200, media 101 ms)
- Chave legada de HKLM/OLLAMA_API_KEY preservada como OLLAMA_CLOUD_KEY (OLLAMA_KEYS=2)
  e OPENROUTER_API_KEY dedicada ao Tier 4 para blindar a cota do Tier 1
- Skill local key-pool-audit registrada em .agents/skills.json, data/agents_manifest.json
  (@securitychief) e .claude/agents/securitychief.md via sync_agents_reality.ps1
  (10/10 passed em test_governanca_skills.py)
- Pyright (0 errors, 0 warnings, 0 informations), Ruff check/format (All checks
  passed), ESLint e tsc --build (exit 0) aprovados
- 81 testes pytest de pools/roteamento (7.57s), 10 pytest de governanca de skills
  (7.59s) e 2 suites Jest frontend aprovados sem erros ou warnings
- Quality Gate cwv_gate.ps1 SOTA VERDE nas 5 fases medidas (LCP <= 320ms, CLS 0.000168,
  TBT 32.496ms, TTFB ~100.7ms, MAX_HEAP ~20MB, axe=0, CVE=0, SRI VERIFIED)
- Feedback 9.5 do Tier 0 gravado no ledger append-only SHA-256 (sequence=99, 100
  registros, tail 90d881411ffdcecacb9d8709f8b08f7d0b60dfb7cc64e04dea1133c5ccce42cb)
nao_verificado:
- Chamada paga end-to-end em todos os provedores pagos fora do probe HTTP Tier 1
  / sockets locais
- Fechamento automatico via Record-AgentCalibration.ps1 (exige >= 3 sessoes elegiveis
  acumuladas no ledger)
referencias_nao_resolviveis:
  - llm/budget.py
  - engine/llm_api.py
  - llm/ollama_cloud.py
  - llm/openrouter_pool.py
  - llm/orchestrator.py
  - llm/providers.py
---

# Auditoria SOTA: Paridade HKCU/HKLM, Pools de Chaves, Observatorio e Roteamento Bidirecional

**Data:** 2026-11-18  
**Condutor:** Gemini 4 Hydrogen `<noreply@google.com>` [Tier 1]  
**Regime:** Protocolo Chico v8.0 Gold | Escopo: Offline + Telemetria DB + Probe HTTP Tier 1 + Quality Gate 5 Fases

---

## 1. Achados de Auditoria e Remediacao no Registro (HKCU <-> HKLM)

1. **Divergencia e Promocao de Chave Legada Ollama:**
   - **Achado:** `HKCU\OLLAMA_API_KEY` (`23fcbfeffd...ZgS4`) divergia de `HKLM\OLLAMA_API_KEY` (`92bd3981ff...ojTp`).
   - **Remediacao:** A chave legada de `HKLM` foi preservada e promovida para `OLLAMA_CLOUD_KEY` em ambos os hives, e `HKCU\OLLAMA_API_KEY` foi sincronizada em `HKLM`. O runtime Ollama Cloud (`llm/ollama_cloud.py` + `llm/providers.py`) passou a enxergar `OLLAMA_KEYS = 2` (primaria + backup legada).
2. **Paridade Completa (`HKCU_ONLY` e Tuning RX 570):**
   - `HF_TOKEN`, `SOTA_OPENAI_API_KEY` e `SOTA_SITE_TOKEN` foram replicados de `HKCU` para `HKLM`.
   - `OLLAMA_KV_CACHE_TYPE=q8_0`, `OLLAMA_MAX_LOADED_MODELS=2`, `OLLAMA_CONTEXT_LENGTH=32768` e `OLLAMA_FLASH_ATTENTION=1` foram harmonizados entre `HKCU` e `HKLM` com broadcast `WM_SETTINGCHANGE`.
   - Auditoria final via `audit-keys -AnomaliesOnly -Strict`: **87/87 variaveis sincronizadas em 11 pools**, `InvalidFmt = 0`, `FAIL = 0`, `WARN = 0`, apenas `INFO = 1` para heranca de processo antigo em `OPENROUTER_API_KEY` ate reinicio do shell.
3. **Expansao e Desacoplamento de Tiers OpenRouter (`32` chaves):**
   - `OPENROUTER_TIER1_KEY_2` rotacionada (`sha8 22eba9b5`) e `OPENROUTER_TIER1_KEY_5` adicionada (`34b51f77`) -> **Tier 1 = 5 chaves**.
   - `OPENROUTER_TIER2_KEY_8..10` (`a89d74b3`, `3639dfc3`, `4145ccc4`) adicionadas -> **Tier 2 = 10 chaves**.
   - `OPENROUTER_API_KEY` (`9669414e`) desacoplada de Tier 1 e dedicada exclusivamente ao **Tier 4** (`12` entradas unicas), evitando concorrencia de subagentes e ferramentas legadas sobre a cota cognitiva do Tier 1.

---

## 2. Otimizacao Bidirecional de Roteamento ("Ida e Volta")

| Direcao | Modulo | Problema Anterior | Correcao Implementada |
| :--- | :--- | :--- | :--- |
| **Ida** | `llm/openrouter_pool.py` | Empate deterministico concentrava carga na Key 1; HTTP 402 sem cooldown proprio | Cursor `_tier_cursors` round-robin nos empates + `DEFAULT_COOLDOWN_402` (15m) + `is_key_available` / `has_available_key` / `get_ranked_keys_for_tier` |
| **Ida** | `llm/orchestrator.py` | Tarefas de subagente/compressao podiam vazar para Tier 1/default | `_resolve_openrouter_tier` + `_resolve_openrouter_keys_for_task` isolam compressao (Tier 3) e subagentes (Tier 4), blindando Tier 1 |
| **Ida** | `database/queue_manager.py` + `llm/budget.py` | Consultas N+1 por chave em `_rank_keys_by_health` | `get_keys_recent_stats_batch` com consulta unica parametrizada `json_each(?)` e fallback seguro sync/async |
| **Ida** | `engine/llm_api.py` + `llm/ollama_cloud.py` | Ordem de extracao OpenRouter podia tocar Tier 1 cedo; Ollama Cloud lia so 1 chave | Ordem `Tier 4 -> Tier 2 -> Tier 3 -> Tier 1` para fallback de engine e `OLLAMA_KEYS` com fallback em `OLLAMA_CLOUD_KEY` |
| **Volta** | `llm/providers.py` | `_check_gemini_availability` e `_check_openrouter_availability` nao sincronizavam quarentena viva nem reportavam sucesso/falha aos pool managers | `OpenRouterStrategy.check_quarantine` ativo; `_notify_pool_success` e `_notify_pool_failure` propagam latencia e status HTTP aos singletons em memoria |

---

## 3. Observatorio `key-pool-audit`, Nexus CLI e Dashboard Web

- **Skill, Bridge & CLI Global:** `.agents/skills/key-pool-audit/` (`SKILL.md`, `Audit-KeyPools.ps1`, `render_key_audit.py`), declarada em `.agents/skills.json`, `data/agents_manifest.json` (`@securitychief`), `.claude/agents/securitychief.md` e `C:/Users/rapha/.gemini/bin/audit-keys.cmd`. Expoe auditoria mascarada (`prefixo...sufixo + hmac sha8`), paineis Rich e flags `-Live`, `-Pool`, `-AnomaliesOnly`, `-Plain`, `-Json` e `-Strict`.
- **Nexus CLI & Scripts:** Integrado em `cli/commands.py` (`audit-keys` / `nexus-audit-keys` com `# noqa: S603 -- Record-Id`), `do.ps1` (`-AuditKeys` / `-Live`) e `scripts/setup/Setup-NexusProfile.ps1` (`nexus-audit-keys`).
- **Backend HTTP & Frontend Next.js:** `llm/key_observatory.py` alimenta rotas autenticadas `GET` e `POST /api/v1/keys/observatory` (`api/v1/handlers.py`, `api/v1/server.py`), proxy server-side `/api/sota/key-pools`, no de observatorio em `/api/sota/nexus-mesh` e painel interativo `NexusKeyPoolsPanel.tsx` em `frontend/src/app/(user)/dashboard/page.tsx`.

---

## 4. Evidencias Medidas

| Verificacao | Escopo | Resultado Observado |
| :--- | :--- | :--- |
| `audit-keys -AnomaliesOnly -Strict` | 87 variaveis em 11 pools (HKCU/HKLM/Process + DB) | Exit `0` (`87/87` synced, `0` FAIL, `0` WARN, `1` INFO) |
| `audit-keys -Pool Tier1 -Live` | Probe HTTP Tier 1 OpenRouter + sockets locais | `5/5` HTTP 200 (media `101 ms`); Ollama `:11434` (`197 ms`), API `:17042` (`19 ms`), Gemma `:17043` (`11 ms`) |
| `pyright` + `ruff check` + `ruff format` | `pyproject.toml` + arquivos Python tocados | `0` errors, `0` warnings, `0` informations; `All checks passed!` |
| `pytest` (pools/roteamento + skills) | 6 suites de pools/roteamento + `test_governanca_skills.py` | `81 passed in 7.57s` + `10 passed in 7.59s`, `0` errors, `0` warnings |
| `eslint` + `tsc --build` + `jest` | Workspace frontend + `NexusKeyPoolsPanel.test.tsx` + `NexusOperationsPanel.test.tsx` | Lint exit `0`, typecheck exit `0`, Jest `2 passed, 2 total` (`0` errors, `0` warnings) |
| `npm run sota:audit` (`cwv_gate.ps1`) | 5 fases CWV/A11y/CVE/SRI/Higiene em `http://localhost:3000` | `SUCESSO (VERDE)` (`LCP ~310-317ms`, `CLS 0.000168`, `TBT 32.496ms`, `TTFB ~100.7ms`, `axe=0`, `CVE=0`, `SRI VERIFIED`) |
| `Test-AgentCalibrationLedger.ps1` | Ledger append-only SHA-256 | `valid`, `100` registros, `sequence=99` (`Score=9.5`, hash `90d88141`) |
