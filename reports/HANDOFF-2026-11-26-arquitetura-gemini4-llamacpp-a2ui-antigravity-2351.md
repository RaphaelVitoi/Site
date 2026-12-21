---

id: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
tipo: handoff
escopo:
  Site -- revisao e fechamento Gemini 4, FunctionGemma, Laya 0.5.4, llama.cpp
  b12651, Google A2UI 1.0, Antigravity 2.35.1, assinaturas Carbon Solo/Duo e
  calibracao Score 9.5 (seq 102)
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: "2026-11-26T05:50:00-03:00"
atualizado_em: "2026-11-26T05:50:00-03:00"
commit: HEAD
classes:
  - interno
  - handoff
  - governanca
  - arquitetura
caminhos:
  - .claude/project-context.md
  - .github/copilot-instructions.md
  - .vscode/settings.json
  - CLAUDE.md
  - Site.code-workspace
  - core/subagents_mesh.py
  - data/agent_identities.json
  - data/engine_capabilities.json
  - data/model_catalog.json
  - data/ollama_models.json
  - docs/ARQUITETURA_PADRAO_OURO_SOTA_2026.md
  - engine/sota_triad_mesh.py
  - engine/stitch_bridge.py
  - llm/adapters.py
  - llm/antigravity_sdk_bridge.py
  - llm/gemini.py
  - llm/gemini_decisions.py
  - llm/laya_bridge.py
  - llm/local_llama_client.py
  - llm/model_registry.py
  - llm/ollama_cloud.py
  - llm/routing_policy.py
  - llm/system2_local.py
  - llm/translategemma.py
  - reports/HANDOFF-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351.md
  - reports/agent-calibration/daily/2026-11-25.json
  - reports/agent-calibration/daily/2026-11-25.md
  - reports/agent-calibration/feedback-ledger.jsonl
  - scripts/ops/AgentCalibrationProvenance.ps1
  - tests/test_adapters_gemini_http.py
  - tests/test_agent_calibration_provenance.py
  - tests/test_antigravity_sdk_bridge.py
  - tests/test_gemini_decisions.py
  - tests/test_hook_commit_msg.py
  - tests/test_laya_bridge.py
  - tests/test_model_registry.py
  - tests/test_stitch_bridge.py
  - tests/test_subagents_mesh.py
  - tests/test_system2_local.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.15.3
  so: Windows
  condutor: Gemini 4 Hydrogen
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: "2026-11-26"
verificado:
  - ruff check e ruff format --check -- 0 erros em 26 arquivos Python (Site e
    raiz)
  - tests/test_agent_calibration_provenance.py e tests/test_hook_commit_msg.py
    -- 147 passed, 0 warnings
  - tests/test_model_catalog.py, test_governanca_agents.py e
    test_gemini_decisions.py -- 51 passed
  - Register-AgentCalibrationFeedback.ps1 e Test-AgentCalibrationLedger.ps1 --
    Score 9.5, seq 102, 103 registros validos (tail 81591d22)
  - avaliar_impacto_sessao.py --horas 18 --markdown -- paineis quantitativo e
    qualitativo coletados
nao_verificado:
  - reports/agent-calibration/daily/2026-11-25.md gerado fora da sessao mantido
    sem stage
referencias_nao_resolviveis:
  - core/subagents_mesh.py
  - llm/adapters.py
  - llm/gemini.py
  - llm/local_llama_client.py
  - llm/ollama_cloud.py
  - llm/routing_policy.py
  - memoria/HERMES.md
  - tests/test_nucleo_compartilhado.py
---

# Handoff -- Gemini 4 Architecture, llama.cpp b12651, A2UI 1.0, Antigravity 2.35.1 & Calibracao 9.5

**Sessao:** `3b7ffedd-a59a-417c-b43b-cf363d4d9e24` (inicio
`2026-11-25T18:45:52Z`) **Condutor:** `Gemini 4 Hydrogen` (Executor Tier 1,
`antigravity`) co-autorado por `Gemini 4 Carbon` (Orquestrador Tier 1) --
Supervisao `assistida` **Calibracao:** Score `9.5` | `sequence=102` (`103`
registros) |
`record_hash=81591d2221ea0eb04548b9a511c818a64dd28fd14250c55399a4875e566b641a`

---

## 1. Estado Inicial vs. Entregas Principais

Partindo de `HEAD` (`e0eba8e6` em `Site` e raiz limpa em `~/.gemini`),
aplicou-se a revisao sistematica e evolucao arquitetural completa em duas ondas
mais o refinamento e linting Tier 0:

1. **Onda 1 -- Gemini 4, Implicit Caching 4096, Extended Thinking, Tool Search &
   Split-VRAM:**
   - [llm/model_registry.py](llm/model_registry.py): registro de `gemini-4-neon`
     (`$3/$15`) e `gemini-4-hydrogen` (`$1.50/$7.50`), suporte a `xhigh` em
     Neon/Hydrogen, `implicit_cache_min_tokens=4096` (vs `2048` legado),
     `supports_flex_inference=True`, cliffs tarifarios (`2026-12-01`
     Carbon/Argon; `2027-01-01` `3.8-flash`),
     `custo_estimado(..., as_of, flex_or_batch, cached_tokens_in)` e
     `swe-1.6-slow` em `MODELOS_RETIRADOS`.
   - [llm/adapters.py](llm/adapters.py): `validar_thinking_level` (`minimal`
     apenas em `3.5-flash-lite`; `xhigh` em Neon/Hydrogen),
     `GoogleGenAIAdapter.build_interactions` (bloqueia `cached_content` em
     `Gemini 4` / `Interactions API`, Long Decode ate `1,048,576`,
     `service_tier`, `defer_loading` + `tool_search`) e `preservar_assinaturas`
     preservando `thought_signature`.
   - [llm/gemini.py](llm/gemini.py),
     [llm/translategemma.py](llm/translategemma.py),
     [llm/routing_policy.py](llm/routing_policy.py),
     [llm/gemini_decisions.py](llm/gemini_decisions.py) e
     [llm/ollama_cloud.py](llm/ollama_cloud.py): timeouts e niveis `xhigh`,
     `CONTROL_PLANE_S1_QUESTIONS` e `decide_control_plane()` zero-output, ajuste
     `round(cooldown_s)`.
   - Split-VRAM GTX 1060 6GB + Intel UHD 630 na raiz multiprojeto
     (`Start-SOTA-Background.ps1`, `Invoke-SotaAutopoieticMesh.ps1`,
     `gemma4:e2b`, guarda `>85%` VRAM).
2. **Onda 2 -- FunctionGemma 270M, Laya 0.5.4, llama.cpp b12651, Antigravity
   2.35.1, A2UI 1.0 & Assinaturas:**
   - [llm/laya_bridge.py](llm/laya_bridge.py),
     [llm/local_llama_client.py](llm/local_llama_client.py),
     [llm/system2_local.py](llm/system2_local.py),
     [core/subagents_mesh.py](core/subagents_mesh.py),
     [data/ollama_models.json](data/ollama_models.json),
     [data/engine_capabilities.json](data/engine_capabilities.json):
     `functiongemma:270m` (`TOOL_DISPATCH`), helpers `Laya 0.5.4`
     (`get_laya_version`, `compute_jev_confidence`, `laya_shortlist_choice`),
     catalogo `LLAMA_ROUTER_CATALOG` (`b12651`, 17 aliases GGUF Q4_0/Q4_K_M e
     `KV q8_0/q4_0`), saneamento de `model-context-presets.ini` e arquivamento
     de 10 symlinks `0 B`.
   - [engine/stitch_bridge.py](engine/stitch_bridge.py) &
     [engine/sota_triad_mesh.py](engine/sota_triad_mesh.py): protocolo
     bidirecional **Google A2UI 1.0** (`build_a2ui_agent_envelope`,
     `parse_a2ui_renderer_envelope`, `StitchScreen.to_a2ui_envelope`,
     `StitchDesignBridge.build_a2ui_preview`) com sanitizacao anti-XSS.
   - Suite **Antigravity 2.35.1** (`IDE 2.9.0`, `CLI 1.5.17`, `SDK v0.1.24`,
     `VS v1.0.261116.0`, `Zed v1.5.0 ACP`), harmonizacao de
     [data/agent_identities.json](data/agent_identities.json),
     [data/model_catalog.json](data/model_catalog.json), [CLAUDE.md](CLAUDE.md),
     [.claude/project-context.md](.claude/project-context.md),
     [docs/ARQUITETURA_PADRAO_OURO_SOTA_2026.md](docs/ARQUITETURA_PADRAO_OURO_SOTA_2026.md),
     [scripts/ops/AgentCalibrationProvenance.ps1](scripts/ops/AgentCalibrationProvenance.ps1),
     [tests/test_agent_calibration_provenance.py](tests/test_agent_calibration_provenance.py)
     e [tests/test_hook_commit_msg.py](tests/test_hook_commit_msg.py).

---

## 2. Especificacao Verificada -- Assinatura `Gemini 4 Carbon` (Solo & Duo Orquestrador)

Confirmado por testes executaveis em
[tests/test_hook_commit_msg.py](tests/test_hook_commit_msg.py)
(`test_gemini_4_carbon_solo_e_duo_orquestrador_passam_sem_avisos`) e
[tests/test_agent_calibration_provenance.py](tests/test_agent_calibration_provenance.py):

- **Modo Solo (`Gemini 4 Carbon`):**
  - Git author:
    `git -c user.name="Gemini 4 Carbon" -c user.email="noreply@google.com"`
  - Trailer `Assinatura:`:
    `Assinatura: Gemini 4 Carbon [Tier 1] -- modelo=gemini-4-carbon condutor=antigravity ts=<ISO-8601> sha=<tree-sha> supervisao=assistida|automatizada sessao=<id>`
  - Calibracao: `conductor_model="gemini-4-carbon"`,
    `conductor_vehicle="antigravity"`
- **Modo Duo Orquestrador (`Gemini 4 Carbon -> Gemini 4 Hydrogen` ou
  `Claude Sonnet 5.5`):**
  - Git author e `Assinatura:` primaria pertencem ao **Executor**
    (`Gemini 4 Hydrogen [Tier 1] -- modelo=gemini-4-hydrogen condutor=antigravity ...`)
  - Orquestrador recebe trailer
    `Co-authored-by: Gemini 4 Carbon <noreply@google.com>`
  - Calibracao:
    `conductor_model="orchestrator:gemini-4-carbon+gemini-4-hydrogen"` (registro
    unico por sessao, validado sem duplicacao)

---

## 3. Painel de Impacto Medido (`avaliar_impacto_sessao.py --horas 18`)

### Painel Quantitativo (11 Eixos)

| Metrica de Impacto               | Valor Medido                          | Status / Observacao                                                           |
| :------------------------------- | :------------------------------------ | :---------------------------------------------------------------------------- |
| **Entregas Git (18.0h)**         | **0 commits / 0 arq.**                | Pre-commit da entrega atual em `master`, dirty=38 antes do commit             |
| **CWV, A11y & Seguranca**        | **LCP 545.1ms / CLS 0.0002**          | TBT 32.5ms, axe=0, CVE crit/high=0                                            |
| **Economia de Tokens MCP (S1)**  | **-40.56%**                           | Capacidade S1 em regime (32 ferramentas, overhead 354.5 us)                   |
| **Ingress Fast-Path S1**         | **0.0858 ms** (85.8 us)               | Triagem O(1) de tarefas sem compilar grafo                                    |
| **Passivo de Pendencias**        | **0 abertas** (0 vencidas, 0.0%)      | Resolucao formal via M.O. 13.F                                                |
| **Integridade do Ledger**        | **103 registros** (tail `81591d22`)   | Score `9.5` em `seq 102`; TimesFM `INSUFFICIENT_HISTORY` (0/4 no novo ciclo)  |
| **Resolucao de Tarefas SQLite**  | **100.0%** (0/0)                      | pending=0 / failed=0                                                          |
| **Saude da Malha**               | **INFO** (0 alertas graves)           | 1 sinal informativo (`NexusSOTA-AgentCalibrationDailyEvaluation` sob sandbox) |
| **Pools OpenRouter Multi-Tier**  | **32 chaves** (32 ativas, score 80.0) | T1: 5 \| T2: 10 \| T3: 5 \| T4: 12 (0 bloq / 0 rev)                           |
| **Eficiencia Economica & Infra** | **21 locais / 18 identidades**        | Tier 1=17, Tier 2=1; Cotas Pro Tier 1 (`Faixa.FLAT_FEE`) prioritarias         |
| **Memoria Agentica Local**       | **56 notas** (`site`: 53)             | Repositorio `memoria/` harmonizado                                            |

### Diagnostico Qualitativo por Eixo

| Eixo Avaliado        | Nivel                   | Evidencia Medida                                                                    |
| :------------------- | :---------------------- | :---------------------------------------------------------------------------------- |
| `entrega_git`        | **ATENCAO -> FECHANDO** | Commit e push autorizados em `Site` e raiz na sequencia deste handoff               |
| `qualidade_cwv`      | **OTIMO**               | SOTA GOLD aprovado (LCP 545.1ms, CLS 0.0002, 0 axe, 0 CVE)                          |
| `governanca_malha`   | **OTIMO**               | Zero pendencias abertas e zero alertas graves                                       |
| `calibracao_timesfm` | **ESTAVEL**             | Pos-calib `seq 101` reiniciado; `seq 102` (9.5) inicia janela com 1 sessao elegivel |
| `infra_mcp_pools`    | **OTIMO**               | Fila 100.0% resolvida; poda MCP -40.56%; 32/32 chaves ativas                        |
| `memoria_dreaming`   | **CONSOLIDANDO**        | Entrada `2026-11-26` depositada em `memoria/HERMES.md` e relatorio na raiz          |

---

## 4. Buckets Disjuntos de Handoff

### Completed

- Onda 1 & Onda 2 implementadas e refinadas apos linting do Tier 0 em `Site` e
  `~/.gemini` (incl. `FunctionGemma`, `Laya 0.5.4`, `llama.cpp b12651`,
  `Google A2UI 1.0`, `Antigravity 2.35.1` e Split-VRAM GTX 1060 6GB).
- `ruff check` (`0` erros em 26 arquivos), `ruff format --check`
  (`26 files already formatted`), Pure ASCII (`0` violacoes em `.py` do `Site`),
  PS1 BOM/CRLF e limites `< 46 KB` de governanca verificados.
- `test_agent_calibration_provenance.py` + `test_hook_commit_msg.py`
  (`147 passed`), testes unitarios de dominio (`269 passed` nas ondas) e
  governanca/catalogo (`47 passed` + `15` checks raiz fora de paths bloqueados
  por sandbox).
- Feedback `9.5` gravado e cadeia SHA-256 validada (`sequence: 102`,
  `records: 103`, tail
  `81591d2221ea0eb04548b9a511c818a64dd28fd14250c55399a4875e566b641a`).

### In Progress / Out-of-Session

- Incluidos por ordem expressa do Tier 0 (adendo de 2026-11-26):
  `reports/agent-calibration/daily/2026-11-25.json` e
  `reports/agent-calibration/daily/2026-11-25.md`, gerados em `2026-11-25 23:59`
  pela task diaria. O `.md` e anterior ao feedback 9.5 e cita 102 registros; e
  historico datado e nao se reescreve. A cadeia agora tem 103 registros (seq
  102, tail `81591d22`).
- Divergencia preexistente de plugins de terceiros do Hermes (`blender` e `rea`,
  cada um com `mcp.json` em `%LOCALAPPDATA%/hermes/plugins`) mantida intocada
  por ser feudo do condutor (CLAUDE.md raiz, secao 8.7). Aguarda arbitragem do
  Tier 0: expurgar por mover, nunca `rm`, ou declarar no nucleo.
- Deriva viva de hospedeiros medida em 2026-11-26 05:55 por
  `sincronizar_nucleo.py --verificar`
  (`tests/test_nucleo_compartilhado.py::test_hospedeiros_batem_com_a_fonte`
  falha, os outros 14 testes da raiz passam): `vscode` (entrada `debugmcp`
  reescrita pela extensao como `streamableHttp` com `autoApprove`/`timeout`) e
  `antigravity-2.0 config/mcp_config.json` (entrada de `mcpServers` regravada
  pela IDE). Nao vem desta sessao e nao foi corrigida com `--aplicar`, porque a
  extensao e a IDE regravam esses arquivos vivos. Decisao pendente do Tier 0.

### Blocked

- Nenhum bloqueio critico no escopo da sessao; verificacao completa de
  `npm run sota:audit`, `suite_verde.py`, `commit` e `push` e executada com
  `BypassSandbox: true` imediatamente apos este handoff.

### Key Decisions

- Orquestradores autorizados no modo bifasico `Orchestrator`
  (`Antigravity 2.35.1`): `Gemini 4 Argon`, `Gemini 4 Carbon`, `Gemini 4 Neon` e
  `Claude Opus 5.5`; Executores: `Gemini 4 Hydrogen` e `Claude Sonnet 5.5`
  (`Claude Sonnet 5.5` proibido como solo ou orquestrador em
  [scripts/ops/AgentCalibrationProvenance.ps1](scripts/ops/AgentCalibrationProvenance.ps1)).
- `Gemini 4 Carbon` possui autoria/assinatura explicita tanto **Solo**
  (`Assinatura: Gemini 4 Carbon [Tier 1] ...`) quanto em **Duo Orquestrador**
  (`Assinatura:` do Executor +
  `Co-authored-by: Gemini 4 Carbon <noreply@google.com>`).
- Piso de `Implicit Caching` no `Gemini 4` fixado em `4096` tokens
  (`Interactions API` rejeita `cached_content` explicito).
