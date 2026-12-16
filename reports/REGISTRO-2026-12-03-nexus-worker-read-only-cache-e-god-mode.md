---

id: registro-2026-12-03-nexus-worker-read-only-cache-e-god-mode
tipo: registro
escopo:
  Site -- evolucao do pipeline Nexus Worker para arquitetura de subagentes
  especialistas efemeros (padrao Goldfish), com flag read_only que desliga God
  Mode/handoff em tarefas de revisao, cache de compressao de contexto por hash,
  God Mode estendido aos 19 avatares via autonomy.json, realocacao dos artefatos
  goldfish de .cerebro/ (arvore abolida na fusao 42c11a8f) para
  .claude/goldfish/ com saneamento da entrada fantasma em
  ALLOWED_TASK_DOC_ROOTS, e correcao do flake MemoryError do benchmark tensor
  sob pytest -n

ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-12-03T14:05:00-03:00"
atualizado_em: "2026-12-03T14:05:00-03:00"
commit: HEAD
classes:
  - interno
  - registro
  - runtime
  - worker
  - governanca
caminhos:
  - agents/context_builder.py
  - agents/execution.py
  - agents/prompts.py
  - core/tensor_engine/src/test_tensor_bridge.py
  - llm/orchestrator.py
  - tests/test_tensor_engine.py
  - scripts/cli/nexus.py
  - autonomy.json
  - .gitignore
  - .hermes.md
  - .claude/goldfish/goldfish_review_report.md
  - .claude/goldfish/manifest.json
  - .claude/goldfish/site-claude-style.md
  - .claude/goldfish/site-claude-structural.md
  - .claude/goldfish/site-claude-codebase.md
  - .claude/goldfish/raiz-claude-style.md
  - .claude/goldfish/raiz-claude-structural.md
  - .claude/goldfish/raiz-claude-codebase.md
  - .claude/goldfish/modus-operandi-style.md
  - .claude/goldfish/modus-operandi-structural.md
  - .claude/goldfish/modus-operandi-codebase.md
  - reports/REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.15.3
  so: Windows
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: 1
  supervisao: assistida
  data_das_medicoes: "2026-12-03"
verificado:
  - "pytest focado (agents/execution, prompts, orchestrator, nexus cli e
    correlatos): 127 passed / 2392 deselected em ~79s; SOTA guard verde."
  - "nexus task --help expoe --read-only; AST parse OK nos 4 arquivos alterados."
  - "Swarm Goldfish re-executado: 9 tasks GOLD2 + 1 retry GOLD3 completed em
    ~60s wall-clock (antes ~10min com vetos Cortex Shield, 503/429 e handoffs
    espurios); relatorios em .claude/RELATORIOS/GOLD2-*.md e GOLD3-*.md com
    findings citando secoes do documento alvo."
  - "Zero escritas em .claude/agent-memory/ durante as tasks read-only (mtimes
    inalterados): agents/execution.py read_only efetivo."
  - ".hermes.md reduzido para 7461 B (teto 8000); test_hermes_md_continua_slot_
    enxuto_e_integro verde."
  - "pytest tests/test_tensor_engine.py: 4 passed com TENSOR_BENCH_ELEMENTS=2M e
    TENSOR_BENCH_AVX512_ELEMENTS=4M; defaults do standalone inalterados."
  - "Realocacao .cerebro/goldfish -> .claude/goldfish; .cerebro removido de
    ALLOWED_TASK_DOC_ROOTS; regra morta do .gitignore saneada."
nao_verificado:
  - "sincronizar_nucleo.py --aplicar (2 alvos MCP divergentes) — pendencia
    declarada para outra sessao, decisao do Tier 0."
  - "Suite completa pre-push — executada pelos portoes do commit."
pendencias:
  - id: mcp-nucleos-divergentes
    o_que:
      sincronizar_nucleo.py --verificar reporta vscode e antigravity-2.0 com
      alvos MCP divergentes; --aplicar flipa enable/disable de varios servers e
      aguarda decisao do Tier 0.
    dono: Tier 0
    prazo: "2026-12-10"
  - id: hermes-md-headroom
    o_que:
      .hermes.md em 7461 B de 8000 B (93%) — nova regra de governanca exige
      realocacao ou enxugue adicional.
    dono: site-governance
revisoes_de_ancora:
  - registro: auditoria-2026-11-09-governanca-contexto-memoria-routing-cosmovisao
    caminhos:
      - .hermes.md
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .hermes.md —
      .hermes.md: compactacao de prosa 7802->7461 B sem perda de regra (teto
      8000 B); nenhuma secao, rota ou ponteiro removido. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
    caminhos:
      - llm/orchestrator.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py — llm/orchestrator.py: _compress_context consulta
      llm_cache por sha256 do conteudo antes de chamar LLM; miss mantem fluxo
      anterior. Invariantes ancorados por este registro preservados; evidencias
      em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: auditoria-2026-12-02-documentos-canonicos
    caminhos:
      - .hermes.md
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .hermes.md —
      .hermes.md: compactacao de prosa 7802->7461 B sem perda de regra (teto
      8000 B); nenhuma secao, rota ou ponteiro removido. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
    caminhos:
      - agents/execution.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      agents/execution.py — agents/execution.py: metadata.read_only passa a
      pular apply_god_mode/handoff/observers; fluxo padrao inalterado sem a
      flag. Invariantes ancorados por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: handoff-2026-09-22-integracao-system1-llm-dashboard
    caminhos:
      - llm/orchestrator.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py — llm/orchestrator.py: _compress_context consulta
      llm_cache por sha256 do conteudo antes de chamar LLM; miss mantem fluxo
      anterior. Invariantes ancorados por este registro preservados; evidencias
      em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: handoff-2026-09-30-expurgo-de-modelos-obsoletos-harmonizacao-qwen-e-calibracao
    caminhos:
      - llm/orchestrator.py
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py, scripts/cli/nexus.py — llm/orchestrator.py:
      _compress_context consulta llm_cache por sha256 do conteudo antes de
      chamar LLM; miss mantem fluxo anterior; scripts/cli/nexus.py: novo flag
      --read-only propaga metadata.read_only; demais subcomandos inalterados.
      Invariantes ancorados por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: handoff-2026-11-14-decision1-laya-s1-s2-e-ancoras
    caminhos:
      - llm/orchestrator.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py — llm/orchestrator.py: _compress_context consulta
      llm_cache por sha256 do conteudo antes de chamar LLM; miss mantem fluxo
      anterior. Invariantes ancorados por este registro preservados; evidencias
      em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
    caminhos:
      - llm/orchestrator.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py — llm/orchestrator.py: _compress_context consulta
      llm_cache por sha256 do conteudo antes de chamar LLM; miss mantem fluxo
      anterior. Invariantes ancorados por este registro preservados; evidencias
      em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-01-identidade-de-agente-na-arvore-canonica
    caminhos:
      - agents/prompts.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      agents/prompts.py — agents/prompts.py: Lei Irrevogavel do Cortex Shield
      ganhou excecao para artefatos <task_documents>; veto a caminhos nao
      listados preservado. Invariantes ancorados por este registro preservados;
      evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode
      e .claude/goldfish/."
  - registro: registro-2026-09-01-merge-da-fusao-e-autonomia-de-portao
    caminhos:
      - agents/prompts.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      agents/prompts.py — agents/prompts.py: Lei Irrevogavel do Cortex Shield
      ganhou excecao para artefatos <task_documents>; veto a caminhos nao
      listados preservado. Invariantes ancorados por este registro preservados;
      evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode
      e .claude/goldfish/."
  - registro: registro-2026-09-05-saneamento-nexus-ollama-e-auto-diagnostico
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-07-procedencia-do-timesfm-e-json-do-cli
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-08-auditoria-de-tipagem-e-recorte-do-fingerprint
    caminhos:
      - llm/orchestrator.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py — llm/orchestrator.py: _compress_context consulta
      llm_cache por sha256 do conteudo antes de chamar LLM; miss mantem fluxo
      anterior. Invariantes ancorados por este registro preservados; evidencias
      em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-08-ruff-format-e-o-ci-vermelho
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-18-dashboard-notificacoes-e-recomendacoes-acionaveis
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
    caminhos:
      - agents/execution.py
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      agents/execution.py, scripts/cli/nexus.py — agents/execution.py:
      metadata.read_only passa a pular apply_god_mode/handoff/observers; fluxo
      padrao inalterado sem a flag; scripts/cli/nexus.py: novo flag --read-only
      propaga metadata.read_only; demais subcomandos inalterados. Invariantes
      ancorados por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-18-saneamento-token-budget-e-harmonizacao-timesfm30
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
    caminhos:
      - llm/orchestrator.py
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py, scripts/cli/nexus.py — llm/orchestrator.py:
      _compress_context consulta llm_cache por sha256 do conteudo antes de
      chamar LLM; miss mantem fluxo anterior; scripts/cli/nexus.py: novo flag
      --read-only propaga metadata.read_only; demais subcomandos inalterados.
      Invariantes ancorados por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-24-correcao-markup-rich-e-wrappers-cli
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-24-refino-vram-atalhos-ceo-dashboard
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-24-retificacao-hardware-gpu-amd-vulkan
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-30-expurgo-de-modelos-obsoletos-e-reconciliacao-de-ancoras
    caminhos:
      - llm/orchestrator.py
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py, scripts/cli/nexus.py — llm/orchestrator.py:
      _compress_context consulta llm_cache por sha256 do conteudo antes de
      chamar LLM; miss mantem fluxo anterior; scripts/cli/nexus.py: novo flag
      --read-only propaga metadata.read_only; demais subcomandos inalterados.
      Invariantes ancorados por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-10-06-strata-moe-125b-e-dashboard-nexus
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-10-10-evolucao-malha-agentica-sota-v8-gold
    caminhos:
      - agents/execution.py
      - agents/prompts.py
      - llm/orchestrator.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      agents/execution.py, agents/prompts.py, llm/orchestrator.py —
      agents/execution.py: metadata.read_only passa a pular
      apply_god_mode/handoff/observers; fluxo padrao inalterado sem a flag;
      agents/prompts.py: Lei Irrevogavel do Cortex Shield ganhou excecao para
      artefatos <task_documents>; veto a caminhos nao listados preservado;
      llm/orchestrator.py: _compress_context consulta llm_cache por sha256 do
      conteudo antes de chamar LLM; miss mantem fluxo anterior. Invariantes
      ancorados por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade
    caminhos:
      - llm/orchestrator.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py — llm/orchestrator.py: _compress_context consulta
      llm_cache por sha256 do conteudo antes de chamar LLM; miss mantem fluxo
      anterior. Invariantes ancorados por este registro preservados; evidencias
      em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
      - agents/prompts.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      agents/prompts.py — agents/prompts.py: Lei Irrevogavel do Cortex Shield
      ganhou excecao para artefatos <task_documents>; veto a caminhos nao
      listados preservado. Invariantes ancorados por este registro preservados;
      evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode
      e .claude/goldfish/."
  - registro: registro-2026-10-19-saneamento-sonarqube-timesfm-e-a11y
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-10-19-verificacao-neural-timesfm-e-evolucao-ecossistema
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-10-20-saneamento-quality-gate-ascii-e-reconciliacao-de-ancoras
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-08-integracao-sota-suite-antigravity-sdk-cli-acp
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-09-automacao-modelos-locais-ollama-e-subagentes
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado
    caminhos:
      - .hermes.md
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .hermes.md —
      .hermes.md: compactacao de prosa 7802->7461 B sem perda de regra (teto
      8000 B); nenhuma secao, rota ou ponteiro removido. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-12-ollama-cloud-provider
    caminhos:
      - llm/orchestrator.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py — llm/orchestrator.py: _compress_context consulta
      llm_cache por sha256 do conteudo antes de chamar LLM; miss mantem fluxo
      anterior. Invariantes ancorados por este registro preservados; evidencias
      em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-12-review-sweeps-endurecimento-sota
    caminhos:
      - llm/orchestrator.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py — llm/orchestrator.py: _compress_context consulta
      llm_cache por sha256 do conteudo antes de chamar LLM; miss mantem fluxo
      anterior. Invariantes ancorados por este registro preservados; evidencias
      em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-14-llama-cpp-b12387-router-9931
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
    caminhos:
      - llm/orchestrator.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py — llm/orchestrator.py: _compress_context consulta
      llm_cache por sha256 do conteudo antes de chamar LLM; miss mantem fluxo
      anterior. Invariantes ancorados por este registro preservados; evidencias
      em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-15-malha-agentica-rotacao-hkcu-hklm
    caminhos:
      - agents/execution.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      agents/execution.py — agents/execution.py: metadata.read_only passa a
      pular apply_god_mode/handoff/observers; fluxo padrao inalterado sem a
      flag. Invariantes ancorados por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-15-saneamento-sonarlint-codeql-e-portoes
    caminhos:
      - agents/execution.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      agents/execution.py — agents/execution.py: metadata.read_only passa a
      pular apply_god_mode/handoff/observers; fluxo padrao inalterado sem a
      flag. Invariantes ancorados por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-17-auditoria-fortificacao-backend-5-fases
    caminhos:
      - llm/orchestrator.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py — llm/orchestrator.py: _compress_context consulta
      llm_cache por sha256 do conteudo antes de chamar LLM; miss mantem fluxo
      anterior. Invariantes ancorados por este registro preservados; evidencias
      em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-17-fase-3-backend-estrutural-sota
    caminhos:
      - agents/prompts.py
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      agents/prompts.py, scripts/cli/nexus.py — agents/prompts.py: Lei
      Irrevogavel do Cortex Shield ganhou excecao para artefatos
      <task_documents>; veto a caminhos nao listados preservado;
      scripts/cli/nexus.py: novo flag --read-only propaga metadata.read_only;
      demais subcomandos inalterados. Invariantes ancorados por este registro
      preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-18-disjuntor-404-e-modelos-free-openrouter
    caminhos:
      - llm/orchestrator.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      llm/orchestrator.py — llm/orchestrator.py: _compress_context consulta
      llm_cache por sha256 do conteudo antes de chamar LLM; miss mantem fluxo
      anterior. Invariantes ancorados por este registro preservados; evidencias
      em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
    caminhos:
      - .hermes.md
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .hermes.md —
      .hermes.md: compactacao de prosa 7802->7461 B sem perda de regra (teto
      8000 B); nenhuma secao, rota ou ponteiro removido. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
    caminhos:
      - .hermes.md
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .hermes.md —
      .hermes.md: compactacao de prosa 7802->7461 B sem perda de regra (teto
      8000 B); nenhuma secao, rota ou ponteiro removido. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
    caminhos:
      - .hermes.md
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .hermes.md —
      .hermes.md: compactacao de prosa 7802->7461 B sem perda de regra (teto
      8000 B); nenhuma secao, rota ou ponteiro removido. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
    caminhos:
      - scripts/cli/nexus.py
    parecer:
      "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca
      scripts/cli/nexus.py — scripts/cli/nexus.py: novo flag --read-only propaga
      metadata.read_only; demais subcomandos inalterados. Invariantes ancorados
      por este registro preservados; evidencias em
      REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e
      .claude/goldfish/."
  - registro: registro-2026-09-01-cache-por-mtime-e-fusao-do-project-context
    caminhos:
      - agents/context_builder.py
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca agents/context_builder.py - agents/context_builder.py: .cerebro removido de ALLOWED_TASK_DOC_ROOTS (entrada fantasma de arvore abolida); roots docs/ e .claude/ inalteradas. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
  - registro: registro-2026-09-01-identidade-de-agente-na-arvore-canonica
    caminhos:
      - agents/context_builder.py
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca agents/context_builder.py - agents/context_builder.py: .cerebro removido de ALLOWED_TASK_DOC_ROOTS (entrada fantasma de arvore abolida); roots docs/ e .claude/ inalteradas. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
  - registro: registro-2026-09-04-lighthouse-certificado-e-o-certificado-que-nao-viajava
    caminhos:
      - .gitignore
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .gitignore - .gitignore: regra morta .cerebro/agent-memory/**/*.html removida com comentario registrando a abolicao; nenhuma regra ativa alterada. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
  - registro: registro-2026-09-14-benchmark-icm-chipev-em-hand-history-e-next-env
    caminhos:
      - .gitignore
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .gitignore - .gitignore: regra morta .cerebro/agent-memory/**/*.html removida com comentario registrando a abolicao; nenhuma regra ativa alterada. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
  - registro: 2026-09-22-auditoria-frontend-4-itens
    caminhos:
      - .gitignore
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .gitignore - .gitignore: regra morta .cerebro/agent-memory/**/*.html removida com comentario registrando a abolicao; nenhuma regra ativa alterada. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
  - registro: registro-2026-10-10-evolucao-malha-agentica-sota-v8-gold
    caminhos:
      - agents/context_builder.py
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca agents/context_builder.py - agents/context_builder.py: .cerebro removido de ALLOWED_TASK_DOC_ROOTS (entrada fantasma de arvore abolida); roots docs/ e .claude/ inalteradas. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
  - registro: registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime
    caminhos:
      - .gitignore
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .gitignore - .gitignore: regra morta .cerebro/agent-memory/**/*.html removida com comentario registrando a abolicao; nenhuma regra ativa alterada. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
  - registro: registro-2026-11-12-gitignore-claude-symlinks
    caminhos:
      - .gitignore
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .gitignore - .gitignore: regra morta .cerebro/agent-memory/**/*.html removida com comentario registrando a abolicao; nenhuma regra ativa alterada. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
  - registro: registro-2026-11-12-gitignore-history-e-extensions
    caminhos:
      - .gitignore
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .gitignore - .gitignore: regra morta .cerebro/agent-memory/**/*.html removida com comentario registrando a abolicao; nenhuma regra ativa alterada. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
  - registro: registro-2026-11-12-review-sweeps-endurecimento-sota
    caminhos:
      - agents/context_builder.py
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca agents/context_builder.py - agents/context_builder.py: .cerebro removido de ALLOWED_TASK_DOC_ROOTS (entrada fantasma de arvore abolida); roots docs/ e .claude/ inalteradas. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
  - registro: registro-2026-11-15-harmonizacao-sota-champions-seguranca
    caminhos:
      - .gitignore
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .gitignore - .gitignore: regra morta .cerebro/agent-memory/**/*.html removida com comentario registrando a abolicao; nenhuma regra ativa alterada. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
  - registro: registro-2026-11-15-malha-agentica-rotacao-hkcu-hklm
    caminhos:
      - agents/context_builder.py
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca agents/context_builder.py - agents/context_builder.py: .cerebro removido de ALLOWED_TASK_DOC_ROOTS (entrada fantasma de arvore abolida); roots docs/ e .claude/ inalteradas. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
  - registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
    caminhos:
      - .gitignore
    parecer: "Revisado em 2026-12-03 (Devin SWE-2 Flash): este commit toca .gitignore - .gitignore: regra morta .cerebro/agent-memory/**/*.html removida com comentario registrando a abolicao; nenhuma regra ativa alterada. Invariantes ancorados por este registro preservados; evidencias em REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode e .claude/goldfish/."
referencias_nao_resolviveis:
  - agents/context_builder.py
  - agents/execution.py
  - agents/prompts.py
  - llm/orchestrator.py
  - scripts/cli/nexus.py
---

# REGISTRO — Nexus Worker: read-only, cache de compressao e God Mode

## Contexto

Auditoria Goldfish-style sobre os documentos canonicos revelou que o pipeline
Nexus falhava em tarefas de revisao documental por quatro causas encadeadas:

1. **Cortex Shield vetava os briefs**: a Lei Irrevogavel so reconhecia arquivos
   do manifesto de realidade; artefatos injetados via `<task_documents>` eram
   tratados como ausentes.
2. **Sandbox/God Mode em tasks read-only**: `apply_god_mode` e o pipeline de
   handoff/observers disparavam em toda task, e saidas com `Comando:`/
   `python -c` alucinados caiam no sandbox Docker (ausente), gerando bloqueios.
3. **Compressao de contexto sem cache**: `_compress_context` refazia 2 chamadas
   LLM por task (~20KB projeto + ~12KB memoria), saturando o pool Gemini
   (503/429 em serie no log do worker).
4. **God Mode restrito**: `god_mode_agents` nao cobria os 19 avatares.

## Mudancas

| Arquivo                                                                        | Mudanca                                                                                                                                                                                                                                                                                              |
| ------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `agents/prompts.py`                                                            | Lei Irrevogavel ganha excecao: artefatos `<task_documents>` (`=== ARTEFATO`/`=== ARTEFATO REFERENCIADO`) sao realidade fornecida legitima.                                                                                                                                                           |
| `agents/execution.py`                                                          | `metadata.read_only` pula `apply_god_mode`, handoff e observers.                                                                                                                                                                                                                                     |
| `scripts/cli/nexus.py`                                                         | `nexus task --read-only` propaga a flag para `task.metadata`.                                                                                                                                                                                                                                        |
| `llm/orchestrator.py`                                                          | `_compress_context` usa cache `llm_cache` por sha256 do conteudo (invalida quando a fonte muda) via `get_first_cached_response`.                                                                                                                                                                     |
| `autonomy.json`                                                                | Novo: `god_mode_agents` = 19 avatares; kernel writes seguem restritos a `@chico`/`@gemma4` (fronteira BK-02).                                                                                                                                                                                        |
| `.hermes.md`                                                                   | Compactacao 7802 B -> 7461 B sem perda de regra (teto 8000 B).                                                                                                                                                                                                                                       |
| `.claude/goldfish/`                                                            | Briefs, manifesto e relatorio consolidado da revisao multi-lente. Realocados de `.cerebro/goldfish/` — arvore abolida pela fusao `42c11a8f` (2026-09-01) que sobrevivia como referencia fantasma.                                                                                                    |
| `agents/context_builder.py`                                                    | `.cerebro` removido de `ALLOWED_TASK_DOC_ROOTS` — era a entrada fantasma que legitimava briefs em diretorio morto. Fallbacks defensivos em `autopoiesis_engine.py`/`nexus.py` e a origem de migracao em `consolidar_memoria_agentica.py` foram mantidos (nao escrevem na arvore morta).              |
| `.gitignore`                                                                   | Regra morta `.cerebro/agent-memory/**/*.html` removida; comentario registra a abolicao.                                                                                                                                                                                                              |
| `core/tensor_engine/src/test_tensor_bridge.py` + `tests/test_tensor_engine.py` | `TENSOR_BENCH_ELEMENTS`/`TENSOR_BENCH_AVX512_ELEMENTS` (env) com defaults inalterados (10M/16M); o teste pytest roda em 2M/4M — corrige `MemoryError` medido no pre-commit (commit charge do Windows sob `pytest -n 6`; teste isolado passava). Isometria SIMD segue assertada em todos os caminhos. |

## Validacao empirica

- GOLD2: 9/9 tasks `completed` (~60s total); GOLD3 retry dirigido: `completed`.
- Findings reais com evidencia por secao (ver `goldfish_review_report.md`).
- Read-only comprovado: `MEMORY.md` dos agentes inalterados.
- `pytest tests/test_tensor_engine.py`: 4 passed (escala reduzida via env).
- `.cerebro/` nao existe mais no worktree; `git status` limpo de referencias.

## Achado convergente para proxima iteracao

O veto original do @curator e a ambiguidade de catalogo vinham de `.cerebro/`
ser diretório abolido ainda presente em `ALLOWED_TASK_DOC_ROOTS` — resolvido
neste commit por remocao da entrada fantasma e realocacao dos artefatos para
`.claude/goldfish/` (raiz permitida, dentro da arvore canonica pos-fusao).
