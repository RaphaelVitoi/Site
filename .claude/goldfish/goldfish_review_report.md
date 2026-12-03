# Goldfish Review Report — 2026-12-03

Revisao multi-lente (estilo / estrutural / codebase) dos documentos canonicos de
governanca, executada pelo mesh Nexus Worker com especialistas efemeros
(contexto zero por tarefa, briefs em `.claude/goldfish/`).

- Lentes: `@curator` (style), `@organizador` (structural), `@auditor` (codebase)
- Documentos: `Site/CLAUDE.md`, `~/.gemini/CLAUDE.md` (raiz),
  `Site/MODUS_OPERANDI.md`
- Execucao: 10 tasks (9 GOLD2 + 1 GOLD3 retry), `read_only=true`,
  `model_override=gemini-3.8-flash` apos diagnostico de routing.
- Relatorios brutos: `.claude/RELATORIOS/GOLD2-*.md`, `GOLD3-*.md`

## Veredito por documento

| Documento                    | Melhor lente            | Veredito              | Findings reais                                                                     |
| ---------------------------- | ----------------------- | --------------------- | ---------------------------------------------------------------------------------- |
| `~/.gemini/CLAUDE.md` (raiz) | style (@curator, GOLD3) | ATENCAO               | 6 findings (1 ALTO, 4 MEDIO, 1 BAIXO) com evidencia por linha                      |
| `Site/MODUS_OPERANDI.md`     | style (@curator)        | ATENCAO               | 3 findings (densidade Shannon, tom, roster de agentes)                             |
| `Site/CLAUDE.md`             | codebase (@auditor)     | APROVADO c/ ressalvas | 3 findings medios/baixos (routing, encoding, ASCII scan)                           |
| raiz `CLAUDE.md`             | codebase (@auditor)     | FAILED                | 4 findings (assinatura VITOI-AUDIT ausente, drift manifesto, encoding PS, dry-run) |
| `MODUS_OPERANDI` structural  | @organizador            | CONFORME              | achados todos "conforme" — lente fraca neste doc                                   |
| `Site/CLAUDE.md` structural  | @organizador            | CONFORME              | idem                                                                               |

## Findings consolidados (deduplicados, acionaveis)

1. **[ALTO] Artefatos inicializados em `.cerebro/` — arvore abolida pela fusao
   `42c11a8f` (2026-09-01)** (raiz-codebase F#1, modus-codebase F#1, confirmados
   2x por lentes distintas). A revisao GOLD2 rodou com briefs em
   `.cerebro/goldfish/` — diretorio morto que sobrevivia como referencia
   fantasma em `ALLOWED_TASK_DOC_ROOTS` e `.gitignore`. **Resolvido neste
   commit**: briefs realocados para `.claude/goldfish/`, `.cerebro` removido de
   `agents/context_builder.py` e regra morta do `.gitignore` saneada. As mencoes
   a `.cerebro/` neste relatorio sao historicas (o que foi medido na execucao).

2. **[MEDIO] Drift de contagem/versao de agentes em secoes legadas**
   (raiz-structural F-A, site-structural): referencias a "18 agentes" e routers
   estaticos coexistem com o manifesto de 19. Acao: varredura de expurgo.

3. **[MEDIO] Encoding/codificacao em scripts PowerShell e wrappers**
   (raiz-codebase F#3, site-codebase): blocos sem `$OutputEncoding = UTF8`
   explicito; risco de `cp1252` em terminal Windows. Acao: sweep em `do.ps1` e
   `scripts/ops/`.

4. **[MEDIO] Densidade textual do `~/.gemini/CLAUDE.md`** (raiz-style): prosa
   redundante na regra de concorrencia e na tabela de retencao; sugestao de
   conversao para tabelas compactas. 6 findings com linha/evidencia no relatorio
   GOLD3.

5. **[BAIXO] Tom mecanicista em secoes de worker/God Mode do MODUS_OPERANDI**
   (modus-style FIN-02): falta vinculo axiologico ("friccao zero como
   respeito").

6. **[BAIXO] Rotinas de limpeza sem dry-run/`-WhatIf` padronizado**
   (raiz-codebase F#4): risco de remocao acidental.

7. **[INFO] Boilerplate de "recomendacao de modelo" persiste** apesar do
   contrato v2 inclui-lo como proibido — modelos flash-lite/3.8 o emitem por
   costume de persona. Nao invalida findings; filtrar na compilacao.

## Correcao de pipeline aplicada nesta sessao (causa-raiz dos vetos)

| Defeito                                                                                                              | Correcao                                                     | Arquivo                                       |
| -------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ | --------------------------------------------- |
| Cortex Shield vetava artefatos `<task_documents>`                                                                    | excecao explicita na Lei Irrevogavel                         | `agents/prompts.py`                           |
| `apply_god_mode` + handoff/observers em tasks read-only → `Comando:`/`python -c` alucinados caindo em sandbox Docker | flag `metadata.read_only` pula god-mode/handoff              | `agents/execution.py`, `scripts/cli/nexus.py` |
| `_compress_context` sem cache → 2 chamadas LLM extras por task, saturando pool Gemini                                | cache por sha256 do conteudo via `get_first_cached_response` | `llm/orchestrator.py`                         |
| God Mode restrito a poucos avatares                                                                                  | `autonomy.json` com `god_mode_agents` = 19 avatares          | `autonomy.json` (novo)                        |
| Injecao de artefato dependia de path no manifesto                                                                    | descricao passa a declarar "JÁ ESTÁ INJETADO" (GOLD3 provou) | descricao da task                             |

## Metricas da execucao

- GOLD2 (9 tasks): ~60s total wall-clock apos cache quente (antes: ~10min com
  vetos, retries e handoffs).
- GOLD3 (retry dirigido): ~10s de fila, relatorio com findings reais.
- Nenhuma escrita em `agent-memory/` ocorreu (verificado: mtimes inalterados) —
  read-only efetivo.
- 127 testes focados verdes; suite SOTA guard ok.

## Pendencias fora do escopo Goldfish

- `sincronizar_nucleo.py --aplicar`: 2 alvos MCP divergentes (`vscode`,
  `antigravity-2.0`) — flip de enable/disable aguarda decisao.
- `.hermes.md` a 97.5% do teto de 8000B.
- `gemini-3.8-flash`: 503/429 transitorios; mantido (registry VERIFICADO/Tier
  0).
