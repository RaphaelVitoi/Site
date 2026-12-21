---
id: registro-2026-12-20-helium-verificado-impacto-v2-e-matriz-fastops
tipo: registro
escopo: Promocao gemini-4-helium VERIFICADO, arquivamento implementor/MEMORY.md, reativacao v2 avaliar_impacto_sessao.py e
  matriz comparativa FastOps (Helium minimal vs 3.5-flash-lite low vs 3.8-flash low)
ecossistema: multiprojeto
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T10:25:00-03:00'
atualizado_em: '2026-12-20T10:25:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- CLAUDE.md
- .agents/skills/session-impact-evaluator/SKILL.md
- archive/nexus_v8/.claude/agent-memory/implementor/MEMORY.md
- llm/model_registry.py
- scripts/ops/avaliar_impacto_sessao.py
- tests/test_avaliar_impacto_sessao.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 78d3524e8232468b0305bfe38d1e38dc869259cb
  session_id: f027b25e-e25a-47c8-ae2f-f94b8f3c8012
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-12-20
verificado:
- 'llm/model_registry.py: gemini-4-helium promovido para VerificationStatus.VERIFICADO (Standard $1.50/$7.50, Batch/Flex $0.75/$3.75,
  Cache Read $0.075/$0.0375, thinking_level minimal/low/medium/high/xhigh, AA v5.1 Xhigh 55)'
- 'archive/nexus_v8/.claude/agent-memory/implementor/MEMORY.md: arquivamento reversivel via git mv (0 consumidores em tests/,
  scripts/, core/, engine/)'
- scripts/ops/avaliar_impacto_sessao.py (v2) + tests/test_avaliar_impacto_sessao.py + .agents/skills/session-impact-evaluator/SKILL.md
  + CLAUDE.md §9.3 sincronizados; archive/nexus_v8/scripts/ops/avaliar_impacto_sessao.py preservado
- 'ruff format --check e ruff check: 0 erros em llm/model_registry.py, scripts/ops/avaliar_impacto_sessao.py e tests/test_avaliar_impacto_sessao.py'
- 'pytest Site: 11 passed (test_model_catalog.py, test_avaliar_impacto_sessao.py, test_s1_mesh_universal.py::test_avaliar_impacto_sessao_benchmark_regime)
  e 2 passed apos correcao ISO --since (0 Erros, 0 Warnings)'
- 'pytest raiz: tests/test_limites_de_contexto.py 6 passed apos reancorar Site/CLAUDE.md (37692 -> 37727 chars)'
- 'avaliar_impacto_sessao.py --horas 24 --markdown executado ao vivo: Postura ESTAVEL, 12 commits, 88 arq (+5636/-10550),
  0 sinais graves/info, 0 pendencias abertas/vencidas'
- Matriz comparativa FastOps 3 vias verificada (Helium minimal vs 3.5-flash-lite low vs 3.8-flash low) contra llm/model_registry.py
  e benchmarks publicos Artificial Analysis / Google docs
nao_verificado:
- Indice local do MCP gemini-api-docs ainda nao contem pagina dedicada para gemini-4-helium (verificacao ancorada em OpenRouter
  / Artificial Analysis v5.1 em 2026-12-20)
- CI remoto pos-push nos dois repositorios
pendencias: []
pendencias_resolvidas: []
---

# Registro Oficial — Gemini 4 Helium Verificado, Avaliador de Impacto v2 e Matriz FastOps (3 vias)

**Veredito:** `gemini-4-helium` promovido para `VERIFICADO`, memória legada de `@implementor` arquivada reversivelmente, `avaliar_impacto_sessao.py` (v2) reativado e validado ao vivo, e estratégia FastOps em 3 vias formalizada com aprovação do Tier 0. **Trilogia Tier 1:** `Prelúdio ✓ | Interlúdio ✓ | Handoff ✓`.

---

## 1. Matriz Comparativa FastOps (3 vias)

| Dimensão | `gemini-3.5-flash-lite` (`low`) | `gemini-3.8-flash` (`low`) | `gemini-4-helium` (`minimal`) |
| :--- | :--- | :--- | :--- |
| **Default no Registry** | `low` (`llm/model_registry.py`) | `high` (selecionável em `low`) | `high` (suporta `minimal`..`xhigh`) |
| **Preço Standard (1M in / out)** | **$0.30 / $2.50** | $0.75 / $3.75 até `2026-12-31` (**$1.50 / $7.50 em `2027-01-01`**) | $1.50 / $7.50 |
| **Preço Batch/Flex (1M in / out)** | **$0.15 / $1.25** | $0.375 / $1.875 → $0.75 / $3.75 (cliff) | $0.75 / $3.75 |
| **Cache Read / Prefix Mínimo** | Sem cache implícito listado | Cache implícito (mín. `4096` tok) | Cache Read $0.075 Std / $0.0375 Batch (mín. `4096` tok) |
| **Velocidade / Latência** | **~329–350 tok/s** (picos >400 tok/s) | **TTFT ~3,22 s** em `low` (vs 8,30 s `medium` e >17,70 s `high`) | ~251–262 tok/s; sub-10s leve / mediana 0,8 min multi-step `minimal` |
| **Inteligência / Benchmarks** | SWE-Bench Pro `54.2%`, GPQA `83.8%` | **AA Intelligence Index `52`** em `low` (~58% mais barato/tarefa vs `high`: $0.24 vs $0.58) | AA v5.1 Xhigh `55` (vs Hydrogen `54.0`); >40% menos tokens de saída vs Hydrogen |
| **Estado / Pool API** | `stateless`; **2.000 RPD** medidos (`120/120` ok) | `stateful` (`thought_signature`) | `stateful` (`thought_signature`); sem RPD free equivalente no pool |
| **Veredito `+ROI`** | **Manter** na borda de alto volume/PAYG | **Melhor `+ROI` PAYG intermediário até `2026-12-31`** | **Vence em `FLAT_FEE` (Antigravity) e substitui `3.8-flash` em `2027-01-01`** |

### Síntese de Decisão Aprovada (Tier 0)
1. **Manter `gemini-3.5-flash-lite` (`minimal`/`low`)** como camada econômica de borda e alto volume (`PAYG`/pool de chaves): triagem S1, parsing JSON, RAG, tradução, voz, autocomplete, health-check e pseudo-labeling. `gemini-4-helium` em `minimal` custa **5× mais na entrada e 3× mais na saída** sem ganho proporcional de economia em single-turn curto.
2. **Manter `gemini-3.8-flash` (`low`)** como faixa intermediária `PAYG` até **`2026-12-31`**: entrega AA Index `52` com TTFT `~3,22 s` e preço promocional `$0.75/$3.75` (~58% abaixo de `high` por tarefa).
3. **Executar migração planejada `gemini-3.8-flash → gemini-4-helium` em `2027-01-01`**: com o *price cliff* do `3.8-flash` para `$1.50/$7.50`, ambos empatam em tabela e o Helium passa a entregar maior geração cognitiva, `minimal`..`xhigh` e `20%–30%` menor custo real em menos turnos. Sob assinatura (`Faixa.FLAT_FEE`, Antigravity), Helium já é preferencial para FastOpps agênticas e execução no Orchestrator.

---

## 2. Entregas Consolidadas nesta Rodada

- **`llm/model_registry.py`:** `gemini-4-helium` promovido de `NAO_VERIFICADO` para `VERIFICADO`; validador de `thinking_level='xhigh'` e nota `google.gemini_4_verified_2026_11` atualizados (com `minimal` anotado para Helium).
- **Arquivamento reversível:** `.claude/agent-memory/implementor/MEMORY.md` movido via `git mv` para `archive/nexus_v8/.claude/agent-memory/implementor/MEMORY.md` (zero consumidores ativos; diretório vazio removido).
- **`scripts/ops/avaliar_impacto_sessao.py` (v2):** reativado em versão modular livre de imports mortos do legado Nexus v8 (arquivo histórico preservado em `archive/nexus_v8/scripts/ops/avaliar_impacto_sessao.py` para `tests/test_s1_mesh_universal.py`). Bug real corrigido na execução ao vivo: `--since` migrado de hora fracionária (`24.0 hours ago`) para timestamp ISO.
- **Testes e governança:** `tests/test_avaliar_impacto_sessao.py`, `.agents/skills/session-impact-evaluator/SKILL.md`, `CLAUDE.md` (§9.3) e âncora de tamanho na raiz (`../nucleo/limites_de_contexto.json`: `37692 → 37727` chars).

---

## 3. Tabela Viva do Avaliador v2 (`avaliar_impacto_sessao.py --horas 24 --markdown`)

_Gerado em 2026-12-20T13:15:19+00:00 (janela Git: 24h), postura **ESTAVEL**._

| Eixo | Valor | Proveniencia |
| :--- | :--- | :--- |
| Entregas Git (24h) | 12 commits, 88 arq (+5636/-10550), dirty=6 | `[Git]` |
| Branch / HEAD | `master` @ `78d3524e` | `[Git]` |
| Saude da Malha | 0 graves, 0 info | `[Medido]` |
| Pendencias Corpus | 0 abertas, 0 vencidas (delta: n/d) | `[Medido]` |
| Calibracao / Ledger | 117 registros (seq 116, nota 10); daily=2026-12-20, faltam=3 | `[Medido]` |
| TimesFM Forecast | INSUFFICIENT_HISTORY | `[Medido]` |
| CWV / A11y | LCP 249.564999999478 ms \| CLS 0.00192282491658593 \| TTFB 84.644999999553 ms \| AXE 0/1 | `[Medido]` |
| Suite Verde | `f5ea37ac (2026-12-20T10:02:53-03:00)` | `[Medido]` |
| Identidades Canonicas | 25 | `[Medido]` |
| Memoria Local | diario=8 md, agent-memory=25 md | `[Medido]` |

---

## 4. Ressalvas Declaradas

- O índice local do MCP `gemini-api-docs` ainda não possui página dedicada para `gemini-4-helium`; a verificação tarifária/benchmark ancora em OpenRouter e Artificial Analysis v5.1 (`2026-12-20`).
- CI remoto pós-push nos dois repositórios permanece não verificado neste registro pré-push.
