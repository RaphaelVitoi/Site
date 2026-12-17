---
id: registro-2026-12-17-sonarlint-pyrefly-npm-e-calibracao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-17T11:22:21-03:00"
atualizado_em: "2026-12-17T11:22:21-03:00"
classes:
  - interno
  - sota
  - medido
caminhos:
  - httpmesh/app.py
  - httpmesh/bridge.py
  - httpmesh/clients.py
  - httpmesh/lancedb_store.py
  - llm/gemini_decisions.py
  - reports/REGISTRO-2026-12-17-sonarlint-pyrefly-npm-e-calibracao.md
  - reports/agent-calibration/daily/2026-12-16.md
  - scripts/ops/auditar_calibracao.py
  - scripts/ops/saude_da_malha.py
  - tests/test_auditar_calibracao.py
  - tests/test_gemini_decisions_decision2.py
  - tests/test_httpmesh_bridge.py
  - tests/test_httpmesh_failover_seguro.py
  - tests/test_httpmesh_governance.py
  - tests/test_saude_da_malha.py
referencias_nao_resolviveis:
  - config/config.json
  - config/skills_denylist.json
  - nucleo/nucleo_compartilhado.json
  - pendencias/_indice.md
  - pendencias/antigravity-2.0/2026-12-17-recorrencia-plugins-duplicados.md
  - scripts/ops/sync_rules_ssot.py
  - tests/test_rules_ssot.py
  - tests/test_sota_agentic_engine.py
verificado:
  - "pytest focado nos 6 arquivos afetados: 76 passed, 0 erros e 0 warnings na
    guarda SOTA"
  - "ruff format --check limpo nos 13 arquivos Python alterados; ruff check
    manteve os 11 achados pre-existentes de HEAD sem introduzir achado novo"
  - "uv pip check: 243 pacotes compativeis"
  - "frontend: npm run typecheck exit 0"
  - "pyright: 0 erros e 2 warnings pre-existentes em httpmesh/bridge.py:155,160"
  - "npm run sota:audit com :3000 saudavel (HTTP 200): exit 0, 0 erros e 2
    warnings no teto (cwv.perfil fallback :9223 e a11y.AXE_INCOMPLETE
    color-contrast); com servidor 500 reprova por html-has-lang,
    landmark-one-main e region"
  - "saude_da_malha.py exit 0 com 1 sinal informativo"
  - "suite_verde.py ensure: suite integral Python verde com cobertura 65.35%
    (>=60%); marcador de cache nao gravado por
    reports/agent-calibration/daily/2026-12-16.md ainda nao rastreado,
    reexecutada apos stage"
  - "raiz: 124 passed na suite de governanca (tests/ exceto
    test_sota_agentic_engine.py); ruff check limpo nos arquivos alterados;
    sync_rules_ssot.py --verificar exit 0; sincronizar_nucleo.py --verificar
    exit 0 com 4 dividas declaradas do Antigravity; enforce_skills_hygiene.py
    --check exit 0 (62 skills, count_drift null) apos --enforce desativar
    gdocs/gsheets"
nao_verificado:
  - "tests/test_sota_agentic_engine.py da raiz nao coletado: duckdb ausente na
    .venv da raiz"
  - "suite jest completa do frontend nao executada nesta rodada; typecheck verde"
  - "chamada HTTP live de decisao nao repetida nesta rodada"
  - "instalacao real de @next/swc-linux-x64-gnu e lightningcss-linux-x64-gnu no
    Windows: pacotes opcionais Linux-only, verificados apenas no lock"
  - "execucao da tarefa agendada via schtasks.exe: bloqueada pela politica
    (SOTA_SCHTASKS_ENABLED=0); estado lido do XML e do Get-ScheduledTaskInfo"
revisoes_de_ancora:
  - registro: "handoff-2026-09-17-interceptacao-da-reincidencia-e-uniao-da-evidencia"
    caminhos: ["scripts/ops/saude_da_malha.py", "tests/test_saude_da_malha.py"]
    parecer:
      "Revisao de 2026-12-17 (S1135): comentario 'de TODO commit' reescrito para
      'de cada commit' e teste novo garante ausencia do token TODO; logica de
      sinais e fallback XML preservados com 19 testes verdes."
  - registro: "handoff-2026-11-14-decision1-laya-s1-s2-e-ancoras"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "handoff-2026-11-15-translategemma-timesfm-laya-roi"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "handoff-2026-12-05-envelope-skills-library-e-auditor-de-calibracao"
    caminhos:
      [
        "scripts/ops/auditar_calibracao.py",
        "scripts/ops/saude_da_malha.py",
        "tests/test_auditar_calibracao.py",
        "tests/test_saude_da_malha.py",
      ]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes. Revisao
      de 2026-12-17 (S1135): comentario 'de TODO commit' reescrito para 'de cada
      commit' e teste novo garante ausencia do token TODO; logica de sinais e
      fallback XML preservados com 19 testes verdes."
  - registro: "registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada"
    caminhos: ["scripts/ops/saude_da_malha.py", "tests/test_saude_da_malha.py"]
    parecer:
      "Revisao de 2026-12-17 (S1135): comentario 'de TODO commit' reescrito para
      'de cada commit' e teste novo garante ausencia do token TODO; logica de
      sinais e fallback XML preservados com 19 testes verdes."
  - registro: "registro-2026-09-19-refatoracao-sonar-python-e-icm"
    caminhos: ["scripts/ops/saude_da_malha.py"]
    parecer:
      "Revisao de 2026-12-17 (S1135): comentario 'de TODO commit' reescrito para
      'de cada commit' e teste novo garante ausencia do token TODO; logica de
      sinais e fallback XML preservados com 19 testes verdes."
  - registro: "registro-2026-11-12-arquitetura-s1-s2-llama-vulkan"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "registro-2026-11-12-pool-multimodal-e-refactors-sonar"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "registro-2026-11-12-review-sweeps-endurecimento-sota"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "registro-2026-11-13-avisos-do-portao-e-saude-da-malha"
    caminhos: ["scripts/ops/saude_da_malha.py", "tests/test_saude_da_malha.py"]
    parecer:
      "Revisao de 2026-12-17 (S1135): comentario 'de TODO commit' reescrito para
      'de cada commit' e teste novo garante ausencia do token TODO; logica de
      sinais e fallback XML preservados com 19 testes verdes."
  - registro: "registro-2026-11-13-obsoleto-auditado-e-aviso-com-atencao"
    caminhos: ["scripts/ops/saude_da_malha.py"]
    parecer:
      "Revisao de 2026-12-17 (S1135): comentario 'de TODO commit' reescrito para
      'de cada commit' e teste novo garante ausencia do token TODO; logica de
      sinais e fallback XML preservados com 19 testes verdes."
  - registro: "registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "registro-2026-11-15-laya-0432-failover-arquitetura-s1"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "registro-2026-11-21-blindagem-ascii-e-saneamento-linters"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "registro-2026-12-04-s1-cascade-evolucao-4-pilares"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "registro-2026-12-05-auditor-de-calibracao-local-e-sinal-da-tarefa"
    caminhos:
      [
        "scripts/ops/auditar_calibracao.py",
        "scripts/ops/saude_da_malha.py",
        "tests/test_auditar_calibracao.py",
        "tests/test_saude_da_malha.py",
      ]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes. Revisao
      de 2026-12-17 (S1135): comentario 'de TODO commit' reescrito para 'de cada
      commit' e teste novo garante ausencia do token TODO; logica de sinais e
      fallback XML preservados com 19 testes verdes."
  - registro: "registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
  - registro: "registro-2026-12-16-arbitragem-do-limiar-de-transbordo"
    caminhos: ["httpmesh/clients.py", "tests/test_httpmesh_failover_seguro.py"]
    parecer:
      "Revisao de 2026-12-17 (S7503): start e health sincronos, com chamadores
      atualizados; request/fanout, rotas do barramento, warmup e
      retroalimentacao LanceDB preservados e testes verdes."
  - registro: "registro-2026-12-16-backend-honesto-e-assinatura-do-manifesto"
    caminhos: ["httpmesh/bridge.py", "tests/test_httpmesh_bridge.py"]
    parecer:
      "Revisao de 2026-12-17 (S7503): start e health sincronos, com chamadores
      atualizados; request/fanout, rotas do barramento, warmup e
      retroalimentacao LanceDB preservados e testes verdes."
  - registro: "registro-2026-12-16-barramento-autopoietico-e-revisao-de-ancoras"
    caminhos: ["httpmesh/bridge.py", "scripts/ops/saude_da_malha.py"]
    parecer:
      "Revisao de 2026-12-17 (S1135): comentario 'de TODO commit' reescrito para
      'de cada commit' e teste novo garante ausencia do token TODO; logica de
      sinais e fallback XML preservados com 19 testes verdes. Revisao de
      2026-12-17 (S7503): start e health sincronos, com chamadores atualizados;
      request/fanout, rotas do barramento, warmup e retroalimentacao LanceDB
      preservados e testes verdes."
  - registro: "registro-2026-12-16-comentario-de-backend-coerente"
    caminhos: ["httpmesh/bridge.py"]
    parecer:
      "Revisao de 2026-12-17 (S7503): start e health sincronos, com chamadores
      atualizados; request/fanout, rotas do barramento, warmup e
      retroalimentacao LanceDB preservados e testes verdes."
  - registro: "registro-2026-12-16-migracao-gemini-decision-2"
    caminhos:
      ["llm/gemini_decisions.py", "tests/test_gemini_decisions_decision2.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "registro-2026-12-16-padrao-ouro-quatro-limites"
    caminhos:
      [
        "httpmesh/bridge.py",
        "httpmesh/lancedb_store.py",
        "tests/test_httpmesh_bridge.py",
      ]
    parecer:
      "Revisao de 2026-12-17 (S7503): start e health sincronos, com chamadores
      atualizados; request/fanout, rotas do barramento, warmup e
      retroalimentacao LanceDB preservados e testes verdes."
  - registro: "registro-2026-12-16-reconciliacao-ancoras-fleuma"
    caminhos: ["llm/gemini_decisions.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "registro-2026-12-17-elevacao-insumo-consumo-e-reconciliacao"
    caminhos:
      ["llm/gemini_decisions.py", "tests/test_gemini_decisions_decision2.py"]
    parecer:
      "Revisao de 2026-12-17 (S3776): helpers extraidos para reduzir
      complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas nem
      as regras da Decision 2; testes de contrato e complexidade verdes."
  - registro: "agent-calibration-daily-2026-12-05"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
  - registro: "agent-calibration-daily-2026-12-06"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
  - registro: "agent-calibration-daily-2026-12-07"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
  - registro: "agent-calibration-daily-2026-12-08"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
  - registro: "agent-calibration-daily-2026-12-09"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
  - registro: "agent-calibration-daily-2026-12-10"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
  - registro: "agent-calibration-daily-2026-12-11"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
  - registro: "agent-calibration-daily-2026-12-12"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
  - registro: "agent-calibration-daily-2026-12-13"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
  - registro: "agent-calibration-daily-2026-12-14"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
  - registro: "agent-calibration-daily-2026-12-15"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
  - registro: "agent-calibration-daily-2026-12-17"
    caminhos: ["scripts/ops/auditar_calibracao.py"]
    parecer:
      "Revisao de 2026-12-17: --data passou a gravar <dia>.md e a corte ignora
      relatorios posteriores; execucao diaria sem --data preservada;
      2026-12-16.md gerado sem alterar 2026-12-17.md e 11 testes verdes."
---

# SonarLint/Pyrefly, npm e calibracao diaria — Registro 2026-12-17

## Delta

- **Achados SonarLint/Pyrefly (Site):**
  - `httpmesh/app.py`: S9152 — cleanup do `lifespan` movido para `try/finally`,
    garantindo `gateway.aclose()` e `store.close()` mesmo com excecao no corpo;
    teste de excecao no corpo verde.
  - `httpmesh/clients.py`, `httpmesh/lancedb_store.py`, `httpmesh/bridge.py` e
    `httpmesh/app.py`: S7503 — `ResilientGateway.start` e
    `GovernanceStore.health` convertidos para funcoes sincronas; chamadores
    atualizados (`__aenter__`, `request`, fanout, `lifespan`, `_start` e rotas
    de saude); `__aenter__` e `__aexit__` permanecem assincronos.
  - `llm/gemini_decisions.py`: S3776 — helpers extraidos
    (`_media_kind_for_type`, `_media_kind_for_mime`,
    `_validar_resolution_de_dict`, `_probabilities_from`, `_preencher_*`) para
    reduzir complexidade cognitiva abaixo de 15 sem alterar assinaturas publicas
    nem as regras da Decision 2.
  - `scripts/ops/saude_da_malha.py`: S1135 era falso positivo ("todo" em
    portugues no comentario "de TODO commit"), reescrito para "de cada commit";
    teste novo garante ausencia do token TODO e preserva logica de sinais e
    fallback XML.
- **Achados SonarLint/Pyrefly (raiz, fora deste repositorio):**
  - Em `scripts/ops/sync_rules_ssot.py`: S3358 — ternario aninhado em
    `_resolve_target` trocado por `if/elif/else`; S3776 —
    `_render_target_content` extraido de `compile_targets`; simplificacao
    `Path(str(mod_rel))` -> `Path(mod_rel)`. Cobertura em
    `tests/test_rules_ssot.py` (10 passed).
- **Itens npm:**
  - `@next/swc-linux-x64-gnu` 16.5.3 e `lightningcss-linux-x64-gnu` 1.33.0:
    `MISSING` no Windows, mas `optional: true, os: ["linux"]` no lock —
    justificados, nao instalados.
  - `@tanstack/react-virtual`: 3.15.3 ja instalado, satisfaz `^3.14.34`; ausente
    do `npm outdated`.
  - `mermaid` 12.3.0 -> 13.0.0 (major), `next-auth` 5.0.0-beta.32 -> 4.24.15
    (downgrade de beta para latest v4) e `prisma` 7.10.1 -> 8.0.0-rc.43 (RC):
    nao adotados sem aprovacao do Tier 0.
  - `npm`: runtime 11.20.0, `npm view npm version` 12.2.3 (major),
    `packageManager` `npm@10.9.2` e engines `npm >=10.0.0`; sem bump.
- **Calibracao diaria de 2026-12-16:**
  - `reports/agent-calibration/daily/2026-12-16.json`:
    `schema_version: agent-calibration-evidence/v4`, `reconstruido: true`,
    `reconstruido_em: 2026-12-17T04:56:32.7362405-03:00`, 0 sessoes elegiveis,
    `sessoes_faltantes: 3`, `calibration_planning_permitted: false` (portao
    fechado). Lastro reconstruido pela tarefa agendada
    `NexusSOTA-AgentCalibrationDailyEvaluation`, nao por esta sessao.
  - `reports/agent-calibration/daily/2026-12-16.md`: backfill gerado com autor
    `Tinsel Alpha Free` via
    `auditar_calibracao.py --data 2026-12-16 --autor "Tinsel Alpha Free" --escrever`;
    corte anterior a 2026-12-16 (ultima auditoria escrita 2026-12-15), 115
    registros, ultima sequencia 114, tail
    `b1935d2501348f760124897c4c27028c607005f870a6b2f4f573c5a798563c44`, 0
    quebras, 0 eventos novos, 0 de 3 sessoes elegiveis. `2026-12-17.md`
    permaneceu inalterado.
  - `scripts/ops/auditar_calibracao.py`: `--data` passou a gravar `<dia>.md`
    (nao `date.today()`) e a corte usa `p.stem < dia_local.isoformat()`;
    execucao diaria sem `--data` preservada.
  - Tarefa agendada medida: XML em
    `C:\WINDOWS\System32\Tasks\NexusSOTA-AgentCalibrationDailyEvaluation`;
    `LastRunTime` 17/12/2026 04:56:25, `LastTaskResult` 0, `NextRunTime`
    17/12/2026 23:59:00, `NumberOfMissedRuns` 0, `State` Ready (`schtasks.exe`
    indisponivel com `SOTA_SCHTASKS_ENABLED=0`).
- **Raiz — recorrencia de plugins Antigravity duplicados:** `gdocs`/`gsheets`
  reabilitados pelo host em 2026-12-17 11:04:43;
  `enforce_skills_hygiene.py --check` acusou
  `re_enabled_plugins: ["gdocs","gsheets"]` e contagem 64 contra 62 esperados.
  Remediacao pelo guardiao canonico `enforce_skills_hygiene.py --enforce`;
  pendencia registrada em
  `pendencias/antigravity-2.0/2026-12-17-recorrencia-plugins-duplicados.md` e
  indice atualizado (50 registros: 5 abertos, 1 reparado, 44 resolvidos).

## Verificacao

- `pytest` focado nos 6 arquivos afetados: 76 passed, guarda SOTA 0 erros / 0
  warnings.
- `ruff format --check` limpo nos 13 arquivos Python alterados; `ruff check`
  manteve os 11 achados pre-existentes em HEAD sem achado novo.
- `uv pip check`: 243 pacotes compativeis.
- `frontend`: `npm run typecheck` exit 0.
- `pyright`: 0 erros; 2 warnings pre-existentes em `httpmesh/bridge.py:155,160`.
- `npm run sota:audit` com `:3000` saudavel (HTTP 200): exit 0, 0 erros e 2
  warnings no teto (`cwv.perfil` fallback `:9223` e `a11y.AXE_INCOMPLETE`
  color-contrast); com servidor 500 reprova por `html-has-lang`,
  `landmark-one-main` e `region`.
- `saude_da_malha.py`: exit 0 com 1 sinal informativo.
- `suite_verde.py ensure`: suite integral Python verde com cobertura 65.35%
  (`>= 60%`); marcador nao gravado com o arquivo de backfill ainda nao rastreado
  e reexecutado apos stage.
- Raiz: 124 passed na suite de governanca (`tests/` exceto
  `tests/test_sota_agentic_engine.py`, que exige `duckdb` ausente); `ruff check`
  limpo nos arquivos alterados; `sync_rules_ssot.py --verificar` exit 0;
  `sincronizar_nucleo.py --verificar` exit 0 com 4 dividas declaradas do
  Antigravity; `enforce_skills_hygiene.py --check` exit 0 (62 skills,
  `count_drift: null`) apos `--enforce`.
