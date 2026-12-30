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
