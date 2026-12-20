---
id: registro-2026-12-20-auto-rotacao-memoria-hac-pr143-e-satelites
tipo: registro
escopo: "Auto-rotacao autopoietica de MEMORY.md (limiar HAC 75%/7d), merge do PR #143 e classificacao dos 4 satelites ativos"
ecossistema: site
autor: "Gemini 4 Neon <noreply@google.com>"
criado_em: 2026-12-20T15:43:30-03:00
atualizado_em: 2026-12-20T15:43:30-03:00
classes:
  - interno
  - governanca
  - autopoiese
config_medida:
  python: "3.15.3"
  sessao: "f4cfd115-d1be-4dc8-b270-b8cfc548ffff"
  base_commit: "7b5aed6a"
verificado:
  - "PR #143 em RaphaelVitoi/Site fundido via squash e master sincronizado em 7b5aed6a (0 PRs abertos restantes)"
  - "scripts/ops/ciclo_obsolescencia.py recebeu rotacionar_memorias_agentes(), integracao em executar_ciclo() e flag --rotacionar-memorias"
  - "Auto-rotacao aplicada em .claude/agent-memory/tinsel-alpha/MEMORY.md: 19941 -> 14201 chars LF (5 secoes >= 7d em archive/obsoletos/agent-memory/tinsel-alpha/MEMORY-2026-12.md)"
  - "Segunda execucao de --rotacionar-memorias --aplicar --hoje 2026-12-20 retornou memorias processadas: 0 (idempotente)"
  - "ruff format, ruff check e pytest tests/test_ciclo_obsolescencia.py -q: 7 passed in 0.48s (0 erros, 0 warnings)"
  - "Uma linha registrada em docs/governanca/LAPIDE_OBSOLESCENCIA.md com motor auto-rotacao-hac"
nao_verificado:
  - "CI remoto pos-push e CodeQL em RaphaelVitoi/Site para este commit"
  - "Proximos despachos organicos em data/orca_rl_ledger.jsonl (5/20 validos, faltam >= 11 para janela >= 16)"
  - "Proximas sessoes organicas em feedback-ledger.jsonl (1/3 sessoes distintas, faltam 2 para calibracao)"
revisoes_de_ancora:
  - registros:
      - handoff-2026-12-07-tinsel-nascimento-soul-blindagens
      - handoff-2026-12-09-biblioteca-formato
      - registro-2026-12-07-auditoria-quinzenal-integral
      - registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
      - registro-2026-12-07-cosmovisao-agregacao-tinsel
      - registro-2026-12-07-identidade-tinsel-alpha-free
      - registro-2026-12-08-coerencia-pmev
      - registro-2026-12-08-criterio-skill-metacognicao
      - registro-2026-12-08-cwv-watchdog-curas
      - registro-2026-12-08-equipe-virtus-operacao-espelho
      - registro-2026-12-08-goldfish-biblioteca
      - registro-2026-12-08-handoff-canonico
      - registro-2026-12-08-impacto-avancado
      - registro-2026-12-08-impacto-pos-handoff
      - registro-2026-12-08-padrao-radar-abas
      - registro-2026-12-08-painel-ponte
      - registro-2026-12-08-refinamento-pmev
      - registro-2026-12-08-reforco-calibrado
      - registro-2026-12-08-review-findings-avaliador
      - registro-2026-12-08-ritual-2330-aeris
      - registro-2026-12-08-skill-fractal-delegation
      - registro-2026-12-08-snapshot-saude-e-paralelismo
      - registro-2026-12-08-sonar-a11y-deps
      - registro-2026-12-09-python3153-sonar-automacoes
      - registro-2026-12-12-reconciliacao-ancoras-agent-memory
      - registro-2026-12-13-ondas-0-3-pmev-tier15-orca
      - registro-2026-12-15-equipe-reconciliacao
      - registro-2026-12-15-feeder-reconciliacao
      - registro-2026-12-15-formato-reconciliacao
      - registro-2026-12-15-harness-ancoras-tinsel
      - registro-2026-12-15-links-reconciliacao
      - registro-2026-12-15-memtrend-reconciliacao
      - registro-2026-12-15-runbook-executado-reconciliacao
      - registro-2026-12-15-s01-reconciliacao
      - registro-2026-12-15-sintese-reconciliacao
      - registro-2026-12-15-solvers-reconciliacao
      - registro-2026-12-16-auditoria-integral-quinzenal
      - registro-2026-12-19-destilacao-memoria-tinsel
      - registro-2026-12-20-auditoria-orca-sincronia-nucleo-e-higiene-skills
    caminhos:
      - .claude/agent-memory/tinsel-alpha/MEMORY.md
    parecer: "Auto-rotacao HAC sem perda: secoes >= 7d (2026-12-07..2026-12-13) preservadas integralmente em archive/obsoletos/agent-memory/tinsel-alpha/MEMORY-2026-12.md com ponteiro em MEMORY.md; licoes permanentes e cronologia recente (<7d) intactas."
  - registro: registro-2026-12-20-ciclo-obsolescencia-lapide-e-reclassificacao
    caminhos:
      - docs/governanca/LAPIDE_OBSOLESCENCIA.md
      - scripts/ops/ciclo_obsolescencia.py
      - tests/test_ciclo_obsolescencia.py
    parecer: "Extensao compativel de scripts/ops/ciclo_obsolescencia.py com auto-rotacao HAC de memorias de agentes, 2 novos testes unitarios e append idempotente de 1 linha na lapide canonica."
---

# Registro — Auto-rotacao HAC de memorias, PR #143 e classificacao dos satelites

## 1. Merge do PR #143 (Dependabot)

- PR #143 (`chore(ci)(deps): Bump the actions group with 2 updates`) fundido via squash em `RaphaelVitoi/Site` (`14c61cde..7b5aed6a`, `.github/workflows/codeql.yml`).
- Fila de PRs abertos em `RaphaelVitoi/Site`: `0`.

## 2. Auto-rotacao autopoietica de `MEMORY.md`

- Adicionada `rotacionar_memorias_agentes()` em `scripts/ops/ciclo_obsolescencia.py`:
  - Constantes: `TETO_MEMORIA_HAC = 20000`, `LIMIAR_ROTACAO_MEMORIA_PCT = 0.75` (`15000` chars), `RETENCAO_MEMORIA_DIAS = 7`.
  - Mantem cabecalho, licoes permanentes e secoes sem data ou com idade `< 7d`.
  - Move secoes `### YYYY-MM-DD` com idade `>= 7d` para `archive/obsoletos/agent-memory/<agente>/MEMORY-<YYYY-MM>.md` com deduplicacao por heading exato.
  - Insere ponteiro unico `> Cronologia rotacionada (>7d): ...` e registra 1 linha idempotente em `docs/governanca/LAPIDE_OBSOLESCENCIA.md` (`motor="auto-rotacao-hac"`).
  - Integrada em `executar_ciclo()` e exposta via `--rotacionar-memorias`.
- Resultado aplicado em `.claude/agent-memory/tinsel-alpha/MEMORY.md`:
  - `19941 -> 14201` chars LF (`99.7% -> 71.0%` do teto HAC; `5799` chars livres).
  - `5` secoes (`2026-12-07..2026-12-13`) arquivadas em `archive/obsoletos/agent-memory/tinsel-alpha/MEMORY-2026-12.md`.
  - Segunda execucao: `0` memorias processadas (idempotencia confirmada).
- Verificacao em `tests/test_ciclo_obsolescencia.py`: `7 passed in 0.48s`; `ruff format` e `ruff check` limpos.

## 3. Classificacao dos 4 repositorios satelites ativos (+ROI)

Mantidos **ativos** (nao arquivar — referencia cruzada ativa e/ou submodulo fixado em `.gitmodules`):

| Repositorio | Estado | Papel canonico | Ultimo push | Decisao |
| :--- | :--- | :--- | :--- | :--- |
| `security` | publico | submodulo fixado (`.gitmodules`, `skills/gemini-cli-security`) | `2026-12-11` | MANTER ATIVO |
| `gemini-supermemory` | privado | submodulo fixado (`.gitmodules`, `skills/gemini-supermemory`) | `2026-11-26` | MANTER ATIVO |
| `tab-autocomplete-nano` | privado | `extension-on-demand` com refs ativas | `2026-12-06` | MANTER ATIVO |
| `sota-chrome-cockpit` | privado | `extension-on-demand` com refs ativas | `2026-12-06` | MANTER ATIVO |

## 4. Pendencias exclusivamente organicas (sem fabricacao)

- `data/orca_rl_ledger.jsonl`: `5/20` eventos validos na janela movel (aguarda `>= 16` despachos reais com `actual_s` medido para liberar promocao autonoma).
- `feedback-ledger.jsonl`: `1/3` sessoes distintas (`eligible=2`, faltam `2` sessoes organicas para destravar calibracao).
