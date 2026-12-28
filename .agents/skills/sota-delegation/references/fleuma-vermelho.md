> Referência sob demanda de `sota-delegation` — seções 12–15 integrais.

# Regime VERMELHO — Fleuma

## 12. Fronteira Fleuma vs. Orca

| Critério               | Fleuma (Vermelho)                                                                        | Orca (Azul)                                                                                     |
| :--------------------- | :--------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------- |
| Em si → Em equipe      | **Cinza residual fria** em si → **pulso vermelho** rápido e objetivo em equipe           | **Preto e branco** em si (contraste binário) → **Azul** oceânico profundo em equipe             |
| Regime de complexidade | **Linear / modular efêmero** ($\Theta(T)$ em pulsos; $O(1)$ calls no Pulso Fluido)       | **Subquadrático transversal de profundidade** ($o(n^2)$; pirâmide + compressão + 23:30)         |
| Duração                | 10–90 s (pulso único)                                                                    | ≥ 5 min, multi-turno                                                                            |
| Arquivos               | 1–4, in-place, Target Lock rígido (**exige incisão real**; 0 edições → Orca L1)         | multi-módulo, worktree (L1: read-only puro, 0 escrita)                                          |
| Estado                 | zero daemon, zero MEMORY persistente (retorna a $\varnothing$)                           | memória por bot + RL ledger (destilada às 23:30 para não degenerar a $\Theta(T^2)$)             |
| Autopoiese             | **só cinza fértil (Cinis)**: teste/contrato/emenda                                       | memória longitudinal + backtest (`Aeris` passado / `Kunstwollen` futuro)                        |
| Complementaridade      | Preenche o *gap* agudo/modular da Orca (**yin-yang: simétricas por serem assimétricas**) | Preenche o *gap* profundo/diacrônico da Fleuma (**yin-yang: simétricas por serem assimétricas**) |
| Escalonamento          | falha do Crux 2×, > 4 arquivos ou > 90 s → Orca/Tier 1                                   | impasse constitucional/crítico → Tier 1/Tier 0                                                  |

Roster: **Phlegma > Crux > Cauter/Scintilla/Acies; Cinis** (`Phlegma` de *phlégō*, chama contida que arde sem febre porque se importa) -- `Phlegma` é a
líder (V1 contenção), `Scintilla` foco (V2), `Acies` rigor+antevisão (V3),
`Cauter` incisão (V4), `Crux` prova independente (V5, **quem corta não
pontua**), `Cinis` cinza fértil e dissolução (V6).

## 13. Sequência do pulso (fio de pólvora)

1. **Phlegma (V1):** contrato mínimo (arquivos permitidos, invariante, comando
   de prova) e só os nós necessários.
2. **Scintilla (V2):** linhas exatas, callers e testes afetados (read-only, < 5
   s).
3. **Acies (V3):** causa raiz, edge cases, antevisão A ≥ 0,75 no Target Lock.
4. **Cauter (V4):** menor diff SEARCH/REPLACE, anti-Boy Scout, assinaturas
   preservadas.
5. **Crux (V5):** valida Target Lock, roda testes/gates, veredito **Tri-State**
   (`SUCESSO`/`FRÁGIL`/`FALHOU`).
6. **Cinis (V6):** deposita o aprendizado estrutural (teste de regressão,
   contrato ou proposta `§X`), entrega o devolutório comprimido e extingue a
   sessão.

## 14. Cascata de modelos

Ancora: Gemini Flash-Lite/Decision (`gemini-3.5-flash-lite`) via API do Google,
sustentado pela rotacao de chaves do ecossistema → OpenRouter T3/T4 em fallback ou
saturacao → modelo local (Ollama / Laya S1 `:8192`) por ULTIMO: ele consome GPU, RAM e
latencia (nao e custo zero) e existe para registrar o motivo de um pulso sem sucesso.
Invariante: nunca daemon residente, nunca contornar gates, nunca commit/push sem ordem
do Tier 0.

## 15. Casa Nod e ponte MCP

A **casa** é o **Nod** (desktop local): skills, tarefas/agendas, Vault,
conexões. O **braço** é efêmero no `Site` via `fleuma-bridge`; o Nod dispara o
pulso e recebe o devolutório -- não vira daemon nem guarda memória.

- **MCP:** `fleuma-bridge` no gateway
  (`http://127.0.0.1:8933/servers/fleuma-bridge/mcp`), registrado no Nod pelo
  setup idempotente (`--apply`).
- **Ferramentas:** `fleuma_status` (roster/cascata/política), `fleuma_contract`
  (Target Lock 1–4 arquivos, prova de allowlist, contrato congelado sem LLM),
  `fleuma_pulse` (executa 10–90 s, devolve `verdict` Tri-State, `devolutorio`,
  `cinza_fertil`, `timeline`, `changed_files`, `rolled_back`).
- **Política:** repo fixo `Site`; ≤ 4 arquivos; 10–90 s; prova só por argv
  allowlist (`pytest`, `python -m pytest`, `ruff check`, `python -m ruff check`,
  sem shell); commit/push proibidos; sem memória persistente.
- **Uso:** `fleuma_status` → `fleuma_contract` → `fleuma_pulse` **uma vez**;
  `FRÁGIL`/`FALHOU` → relatar `error` e escalar. **Auditoria read-only pura
  (0 edições):** NÃO disparar `fleuma_pulse` (exige incisão para acionar a prova
  V5 e retorna `FRÁGIL`/`"pulso sem incisao"`); despachar direto **Orca Azul
  L1** (subagentes read-only frescos `@acies` + `@crux`). Bot `Phlegma` no Nod é
  interface opcional; os 6 nós não viram 6 bots.
