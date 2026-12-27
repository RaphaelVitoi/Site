---
id: handoff-2026-12-27-deps-sonar-memoria-opencode-e-calibracao
tipo: handoff
escopo:
  "Elevacao de dependencias Python/npm (incluindo fastapi 0.169.0), refatoracao
  de 9 achados SonarLint (S3776/S107), simetria ENABLE_LLAMA_SERVER,
  consolidacao de pisos de teste, destilacao das 4 memorias (-57.5% B),
  diagnosticos MCP/OpenCode/Codex, revisoes PR e calibracao formal Tier 0 (seq
  121, nota 9.8/10)."
ecossistema: nexus-sota
autor: Gemini 4 Helium <noreply@google.com>
criado_em: "2026-12-27T11:16:00-03:00"
atualizado_em: "2026-12-27T11:34:00-03:00"
commit: HEAD
classes:
  - interno
  - medido
  - handoff
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: fb823e34
  head_publicado: 8e4c12e9
  session_id: 606b3ce4-0f26-4a86-b4a3-d30e84a7670d
  condutor: Gemini 4 Helium <noreply@google.com>
  orquestrador: Gemini 4 Neon <noreply@google.com>
  modelo: "orchestrator:gemini-4-neon+gemini-4-helium"
  veiculo: antigravity
  tier: "1"
  supervisao: assistida
  data_das_medicoes: "2026-12-27"
caminhos:
  - .claude/agent-memory/bolt/MEMORY.md
  - .claude/agent-memory/chico/MEMORY.md
  - .claude/agent-memory/gemma4/MEMORY.md
  - .claude/agent-memory/maverick/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - engine/fleuma_pulse.py
  - engine/gemma_server.py
  - engine/inference/llama_server_client.py
  - frontend/src/app/api/sota/nexus-mesh/route.ts
  - httpmesh/bridge.py
  - package-lock.json
  - package.json
  - pyproject.toml
  - reports/agent-calibration/feedback-ledger.jsonl
  - requirements.txt
  - scripts/ops/Invoke-AnthropicTest.ps1
  - scripts/ops/autopoietic_daily_cycle.py
  - scripts/ops/guard_gateway_oco.py
  - tests/test_laya_bridge.py
  - tests/test_llama_server_routing.py
  - tests/test_sota_deps_roi_2026_11.py
  - tests/test_sprint1_security_and_pmev.py
  - tools/hybrid_router/requirements.txt
  - uv.lock
verificado:
  - "5 commits publicados no Site (97432150, 2855434e, 1543755e, a2a2e14c,
    8e4c12e9) e 1 na raiz (f1118d3) com todos os hooks verdes"
  - "fastapi 0.169.0 resolvido e sincronizado em ambos os venvs (246 pacotes na
    raiz, 243 no Site, uv lock --check 271 ok)"
  - "pytest direcionado pos-fastapi 0.169.0: 68 passed in 23.82s (0 erros, 0
    warnings, 0 pulados)"
  - "ruff check, ruff format --check e pyright nos 7 consumidores fastapi: 0
    erros, 0 warnings"
  - "pip_audit -r requirements.txt --ignore-vuln CVE-2026-137940: No known
    vulnerabilities found, 1 ignored"
  - "Invoke-AnthropicTest.ps1 validado contra servidor HTTP efemero em Legacy e
    Windows (200 ok rc=0, 401 fail-with-body rc=22, JSON valido)"
  - "feedback-ledger.jsonl atualizado via Register-AgentCalibrationFeedback.ps1
    (seq 121, nota 9.8, 122 registros validos, tail
    accc201f9192850433c65c3e95d04de9cba071b9729afb591728ba8f81f4a24d)"
  - "UnifiedKeyPool.telemetry_overview(): 100% dos 13 pools disponiveis e 0
    chaves revogadas"
  - "Sondas ao vivo read-only MCP: exa 45/887/405ms, chrome-devtools
    31/904/52ms, playwright (:8931) 86/4939/1558ms"
  - "OpenCode Server ativo em http://127.0.0.1:4096 (HTTP 200) com provider
    orcarouter (orcarouter/auto, deepseek/deepseek-v4.1-flash-1214-free) e
    ORCAROUTER_API_KEY valida (HTTP 200, 240 modelos)"
  - "CI remoto GitHub Actions verde nos ultimos pushes: Site SOTA CI 52096959890
    (success) e CodeQL 52096959805 (success) em 8e4c12e9; raiz Portable
    Governance CI 52086856674 (success) em f1118d3"
  - "Adendo Tier 0 (2026-12-27T11:34-03): opencode mcp list em
    C:/Users/rapha/.gemini/Site confirmou 6/6 MCPs conectados, incluindo
    supabase (connected); erro anterior de logout em C:/Windows/System32 era CWD
    fora do workspace"
nao_verificado:
  - "CI remoto GitHub Actions pos-push deste commit final ainda nao executado"
  - "pillow 13.0.0 CVE-2026-137940 permanece sem versao de correcao upstream (ja
    aceito no sota:audit)"
  - "tenacity permanece em >=9.1.4 devido ao teto upstream tenacity<9.2.0 em
    google-genai 3.12.0"
---

# HANDOFF Oficial — 2026-12-27 (deps, SonarLint, memorias, OpenCode e calibracao seq 121)

- **Contrato `claimed-once`:** `status: ready`
  (`ready -> claimed -> superseded`).
- **Autoria:** `Gemini 4 Helium [Tier 1]` (executor) + `Gemini 4 Neon [Tier 1]`
  (orquestrador) via `antigravity`, `supervisao: assistida`,
  `session_id: 606b3ce4-0f26-4a86-b4a3-d30e84a7670d`.

## 1. Avaliacao Factual de Impacto (11 eixos)

| Eixo                               | Valor                                                                                                                                                                                                         | Proveniencia |
| :--------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :----------- |
| Entregas Git (12h)                 | 5 commits, 22 arq (+1923/-1251), dirty=10                                                                                                                                                                     | `[Git]`      |
| Branch / HEAD                      | `master` @ `8e4c12e9` (raiz `main` @ `f1118d3`)                                                                                                                                                               | `[Git]`      |
| Saude da Malha                     | 0 graves, 0 info                                                                                                                                                                                              | `[Medido]`   |
| Pendencias Corpus                  | 0 abertas, 0 vencidas (delta: n/d)                                                                                                                                                                            | `[Medido]`   |
| Calibracao / Ledger                | 122 registros (seq 121, nota 9.8); daily=2026-12-26, faltam=3                                                                                                                                                 | `[Medido]`   |
| TimesFM Forecast                   | INSUFFICIENT_HISTORY                                                                                                                                                                                          | `[Medido]`   |
| CWV / A11y                         | LCP 257.28 ms / CLS 0.00192 / TTFB 100.40 ms / AXE 0/1                                                                                                                                                        | `[Medido]`   |
| Suite Verde                        | `96aa4a69 (2026-12-27T07:44:41-03:00)` (cobertura 67.32%)                                                                                                                                                     | `[Medido]`   |
| Identidades Canonicas              | 26                                                                                                                                                                                                            | `[Medido]`   |
| Memoria Local                      | diario=8 md, agent-memory=10 md (`-57.5% B` nas 4 destiladas)                                                                                                                                                 | `[Medido]`   |
| Pools de Chaves (`UnifiedKeyPool`) | 13/13 pools saudaveis, 0 revogadas (`t1: 5/5`, `t2: 10/10`, `t3: 5/5`, `t4: 12/12`, `dedicated: 3/3`, `gemini_flash_lite: 9/9`, `gemini_decision: 3/3`, `fallback: 1/1`, `media_*: 2/2`, `ollama_cloud: 2/2`) | `[Medido]`   |

## 2. Feedback Literal Tier 0 e Aprendizados

- **Nota registrada (`seq 121`, `Register-AgentCalibrationFeedback.ps1`):**
  `9.8` / `10` `[Declarado]`
- **Fala literal:**
  > "Adorei o sistema de tripartido de session funcionando, mas falta um certo
  > refino, organização estrategico, referencia (para que os momentos da sessao
  > nao se percam no loop), otimização, especialmente com foco em facilitar
  > esses recursos par a ação mais eficiente e excelente possível. Vi talvez uma
  > ondulação na eficiencia em alguns momentos (e talvez um pouquinho de
  > latencia extra)."
- **Sinal medido que corrobora o feedback:** o retorno de
  `Register-AgentCalibrationFeedback.ps1` registrou
  `trilogy_state: {"present": true, "fase": "handoff", "sessao_match": true, "ttl_ok": false}`
  — confirmando que o estado tripartido funciona, mas o `TTL`/referenciamento de
  checkpoints ainda se degrada em sessoes longas, alem do overhead de injeções
  repetidas de lembrete a cada turno apos o limiar de 8 calls.
- **Licoes acionaveis para o proximo ciclo (Trilogia Tier 1):**
  1. **Referenciamento indexado de marcos:** adicionar campo estruturado de
     `anchors`/resumo-curto em cada checkpoint (`preludio` / `interludio` /
     `handoff`) para evitar perda de momentos no loop.
  2. **Debounce e TTL dinamico:** suprimir reinjecoes repetidas do aviso
     `PreInvocation` enquanto nao houver mudanca de fase relevante e recalcular
     o `TTL` conforme atividade real da sessao (reduzindo ruido de tokens e
     latencia extra).
  3. **Consolidação de ambiente Python:** `UV_PROJECT_ENVIRONMENT` aponta para
     `~/.gemini/.venv` enquanto `Site/tests/conftest.py` exige `Site/.venv`;
     manter `--project` explicito ou helper unico evita double-sync.
  4. **Seguranca em scripts PowerShell 5.1/7.x:** sempre passar payloads JSON
     via stdin UTF-8 sem BOM (`--data-binary '@-'`) com `--fail-with-body`, e
     tipar `[string[]]@(...)` sob `Set-StrictMode -Version Latest`.

## 3. Contrato Tipado (`deliverables` — 4 baldes)

### Completed

- **Commits publicados no `Site` (`fb823e34..8e4c12e9`):**
  - `97432150`: reports diarios de calibracao `2026-12-26`.
  - `2855434e`: deps Python (`regex 2026.12.28`, `typer 0.30.1`,
    `edge-tts 7.4.3`, `laya 0.7.0`, `types-defusedxml/PyYAML 20261226`,
    `tenacity>=9.1.4` mantido) + npm (`vega@^6.4.5`, `vega-embed@^8.0.1`) +
    `test_laya_bridge.py` + `test_sota_deps_roi_2026_11.py`.
  - `1543755e`: 9 achados SonarLint (`S3776`/`S107`) em 5 modulos.
  - `a2a2e14c`: guard simetrico `ENABLE_LLAMA_SERVER` em
    `engine/gemma_server.py` + teste + consolidacao de 5 funcoes datadas em
    `test_sota_deps_runtime_floors_and_tenacity_guard`.
  - `8e4c12e9`: destilacao das 4 memorias (`39369 B -> 16716 B`, `-57.5% B`,
    `-61.2%` linhas).
- **Commit publicado na Raiz (`e38abc6..f1118d3`):** snapshot MCP `2026-12-26` +
  `config/skills_denylist.json` (`60/60`).
- **Mudancas validadas em worktree (ainda nao commitadas):**
  - `Site`: `fastapi 0.168.5 -> 0.169.0` (`pyproject.toml`, `requirements.txt`,
    `tools/hybrid_router/requirements.txt`, `uv.lock`,
    `tests/test_sota_deps_roi_2026_11.py`); revisoes em `httpmesh/bridge.py`,
    `scripts/ops/autopoietic_daily_cycle.py`,
    `tests/test_sprint1_security_and_pmev.py` e
    `scripts/ops/Invoke-AnthropicTest.ps1`; calibracao `seq 121`
    (`feedback-ledger.jsonl`, `records=122`, SHA-256 valido); memoria
    `.claude/agent-memory/chico/MEMORY.md`, harmonizacao
    `.claude/agent-memory/gemma4/MEMORY.md` e este handoff.
  - `Raiz`: `../scripts/ops/Ensure-OpenCodeServer.ps1` (Opcao 1 porta `4096` ->
    failover Opcao 2), `../scripts/ops/Set-MissingApiKeys.ps1` (corrigido
    `[string[]]@(...)` sob StrictMode) e snapshots
    `reports/saude_mcp/{capacidades_vivas,estado_vivo}.json`.
- **Diagnosticos & higiene:**
  - `C:\Users\rapha\.codex`: `20` arquivos temporarios orfaos removidos
    (`10,04 MB`), auth intacta (`Logged in using ChatGPT`).
  - OpenCode Server ativo em `http://127.0.0.1:4096` (`HTTP 200`), provider
    `orcarouter` configurado (`orcarouter/auto`,
    `deepseek/deepseek-v4.1-flash-1214-free`), `ORCAROUTER_API_KEY` validada
    (`HTTP 200`, `240` modelos).

### In Progress

- Commit e push das alteracoes finais no `Site` e na `Raiz` (aguardando
  autorizacao explicita do Tier 0).
- Reconexao OAuth Supabase no OpenCode
  (`opencode mcp logout supabase && opencode mcp auth supabase`).

### Blocked / Failed

- Nenhum bloqueio tecnico nos portoes desta sessao. O unico item externo falho e
  o refresh token OAuth expirado do MCP `supabase` no OpenCode
  (`HTTP 404 No such refresh token found`).

### Key Decisions

- Manter `tenacity>=9.1.4` ate `google-genai` liberar o teto `<9.2.0` upstream.
- Nao gravar chaves de API em `opencode.json`; `ORCAROUTER_API_KEY` mantida
  exclusivamente no Windows Registry (`HKCU:\Environment`).
- Fixar `port: 4096` no servico nativo do OpenCode com failover automatizado em
  `../scripts/ops/Ensure-OpenCodeServer.ps1`.
- Nao comitar automaticamente sem autorizacao explicita final
  (`sota-session-closure §5`).

## 4. `evidence_CommandOutput`

- `uv lock --upgrade-package fastapi && uv pip check` → `Resolved 271 packages`,
  `fastapi==0.169.0`, `246` pacotes compativeis (raiz) e `243` (Site).
- `pytest tests/test_requirements_sync.py tests/test_sota_deps_roi_2026_11.py tests/test_gemma_server_sota.py tests/test_llama_server_routing.py tests/test_sprint1_security_and_pmev.py tests/test_autopoietic_hac.py -q`
  → `68 passed in 23.82s` (`0` erros, `0` warnings, `0` pulados).
- `ruff check`, `ruff format --check`, `pyright` (7 consumidores fastapi) →
  `All checks passed!`, `7 files already formatted`,
  `0 errors, 0 warnings, 0 informations`.
- `pip_audit -r requirements.txt --ignore-vuln CVE-2026-137940` →
  `No known vulnerabilities found, 1 ignored`.
- `Test-AgentCalibrationLedger.ps1` →
  `{"status":"valid","records":122,"tail_hash":"accc201f9192850433c65c3e95d04de9cba071b9729afb591728ba8f81f4a24d"}`.

## 5. Adendo Pos-Publicacao — Arbitragem Tier 0 (2026-12-27 11:34-03)

- **Resolucao confirmada (`[Medido]`):** `opencode mcp list` executado no
  workspace `C:/Users/rapha/.gemini/Site` retornou **6/6 MCPs `connected`**:
  `advisor`, `agy-swarm-bridge`, `nexus-bridge`, `opencode_console`, `supabase`
  e `taskmem`.
- **Causa do erro transitório de CLI:** `opencode mcp logout supabase` falhou
  com `MCP server not found: supabase` apenas por ter sido invocado em
  `C:\Windows\System32` (fora do diretório do projeto onde o OpenCode resolve os
  MCPs).
- **Status atualizado:** pendencia de reconexao OAuth do `supabase` no OpenCode
  encerrada sem reexecucao das suites (preservado selo verde documental de
  `suite_verde.py`).
