---
id: registro-2026-11-12-review-sweeps-endurecimento-sota
tipo: registro
escopo:
  "Site -- varredura de findings de review (SonarLint/Pyright/Sonar/theil) sobre
  a malha LLM: endurecimento do hook commit-msg, pools de chaves com circuit
  breaker preservado, sessoes/locks asyncio por event loop, completude de
  answers Laya/Gemini e admissao RAM/VRAM Ollama; reconciliacao de 69 registros
  ancorados"
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-11-12T09:55:00-03:00"
atualizado_em: "2026-11-12T09:55:00-03:00"
classes:
  - interno
  - medido
  - governanca
config_medida:
  congelada_em: "2026-11-12"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: "2026-11-12"
caminhos:
  - .husky/commit-msg
  - .vscode/settings.json
  - agents/context_builder.py
  - core/perspective_schemas.py
  - llm/budget.py
  - llm/decision_pool.py
  - llm/gemini.py
  - llm/gemini_decisions.py
  - llm/gemini_pool.py
  - llm/orchestrator.py
  - llm/session.py
  - llm/system2_local.py
  - memory/notepad_active.md
  - memory/notepad_memory.py
  - memory_rag.py
  - package-lock.json
  - package.json
  - scripts/ops/Start-ChrysalisEngine.ps1
  - scripts/ops/Start-LlamaVulkan.ps1
  - tests/test_decision_pool.py
  - tests/test_gemini_decisions.py
  - tests/test_gemini_pool.py
  - tests/test_hook_commit_msg.py
  - tests/test_llm_layer_sota.py
  - tests/test_openrouter_pools.py
  - tests/test_stitch_bridge.py
  - tests/test_system2_local.py
  - reports/REGISTRO-2026-11-12-review-sweeps-endurecimento-sota.md
pendencias_resolvidas: []
verificado:
  - "ruff check limpo em todos os arquivos tocados; ruff format --check verde
    apos formatacao dos 6 arquivos sinalizados pelo gate"
  - "pytest focado: 112 passed (hook, gemini_decisions, decision_pool,
    system2_local, llm_layer_sota, queue_acid) + suite completa verde no
    pre-commit"
  - "SOTA QUALITY & INTEGRITY GUARD: 0 erros, 0 warnings nas 5 fases (CWV, a11y,
    CVE, SRI, higiene)"
  - "hook commit-msg: bash -n ok; testes de repo descartavel provam sha
    completo/prefixo aceitos e prefixo+ZZZ rejeitado"
nao_verificado:
  - "versao/comportamento empirico do Ollama implantado (eviccao de modelo
    ocioso e offload VRAM) -- logica implementada assume /api/ps size/size_vram
    e eviction sob pressao"
  - "diagnosticos SonarLint/Pyright sao apontados pelo editor; cada finding foi
    conferido contra o codigo atual e os stale ignorados"
---

# Varreduras de review e endurecimento SOTA da malha LLM (2026-11-12)

## O que foi feito

Tres levas de findings de review (SonarLint, Pyright, markdownlint,
PSScriptAnalyzer, tailwindcss-intellisense) verificadas uma a uma contra o
codigo atual; corrigidos somente os ainda validos, com testes de regressao onde
o comportamento mudou.

- **Hook de commit**: `Assinatura:` exige os 6 campos como tokens `chave=valor`
  nao-vazios (substring e valor vazio nao contam); `sha=` e extraido como token
  integral, validado em hex (4-40) e conferido como prefixo do `git write-tree`.
- **Pools de chaves**: `has_credentials` distingue pool vazio de tudo-bloqueado;
  `_resolve_api_keys` so recarrega sem credenciais -- cooldown/revogacao nao sao
  mais apagados por reload; `GeminiDecisionsClient` pool-managed resolve
  candidatas do pool a cada chamada.
- **Completude de decisao**: answers Laya e Gemini passam a exigir valor
  nao-None no campo do tipo (`0`/`False` validos); `_laya_decision_result` e
  `_validated_answers` rejeitam respostas incompletas com erro explicito.
- **Async por event loop**: sessoes HTTP e semaforos registradas por loop com
  poda de loops encerrados (sessoes orfas fechadas best-effort); estado do
  `AsyncTokenBucket` atomico entre loops via `_state_guard`.
- **Ollama local**: `_available_ram_gb` devolve `None` so em falha de telemetria
  (0.0 valido reprova); admissao considera RAM recuperavel de modelos ociosos
  (`/api/ps` size-size_vram) e delega ao Ollama a faixa coberta por VRAM.
- **Higiene**: markdown do notepad gerado com blanks corretos; PS1 fecha
  HttpWebResponse; `.devin/config.json` associado a jsonc; polars opcional com
  type ignore; prettier 3.10.1 pinado em package.json e lockfile.

## Reconciliacao de ancoras

69 registros vigentes declaram ancora em caminhos tocados por esta varredura;
`revisoes_de_ancora` acima registra a revisao de cada um -- todas as mudancas
sao incrementais de implementacao/teste e nao redefinem regras, tiers ou
identidades que os registros declaram.
