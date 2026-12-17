---
name: fleuma-dispatch
description: >-
  Despacho cirúrgico efêmero da Equipe Fleuma (Vermelho — Coletivo MAVERICK,
  Tier 1.5: Phlegma > Crux > Cauter/Scintilla/Acies; Cinis) para incisões
  agudas de 10-90 s, in-place, zero daemon e autopoiese por cinza fértil. Usar
  para micro-patches, hotfixes, correções pontuais de contrato/governança e
  refatorações estritamente delimitadas em Target Lock. Não usar para missões
  longas, multi-arquivo com worktree ou que exijam memória/RL longitudinal
  (usar `fractal-delegation` / Equipe Orca Azul).
---

# Fleuma Dispatch — Pulso Cirúrgico Efêmero (Vermelho · Tier 1.5)

> **Frase de Substrato Mínimo:** Sob o Rubro de **Phlegma** — chama contida (`phlégō`) que arde sem febre porque se importa (*ágape*) — **Scintilla** acende o foco ($\vec{V}_2$), **Acies** afia rigor e antevisão no Target Lock ($\vec{V}_3$), **Cauter** incisa sem dano colateral ($\vec{V}_4$), **Crux** sela a prova independente ($\vec{V}_5$) e **Cinis** dissolve o rastro devolvendo cinza fértil ($\vec{V}_6$) sob contenção soberana ($\vec{V}_1$), simétrico efêmero ao Azul profundo da Orca no Coletivo MAVERICK.

## 1. Critério de Fronteira (Vermelho Fleuma vs. Azul Orca)

| Critério | **Equipe Fleuma (Vermelho)** | **Equipe Orca (Azul)** |
| :--- | :--- | :--- |
| Duração esperada | `10-90 s` (pulso único) | `>= 5 min` (missão multi-turno) |
| Topologia de arquivos | `1-4` arquivos, in-place, Target Lock rígido | Multi-módulo, worktree isolado |
| Estado / Daemon | Zero daemon, zero `MEMORY.md` persistente | Memória por bot + `orca_rl_ledger.jsonl` |
| Autopoiese | **Cinza fértil (`Cinis`)**: teste/contrato/emenda `§X` | Memória longitudinal + RL calibrado |
| Escalonamento | Se falhar `Crux` 2x ou estourar `90 s` -> escalar para Orca ou Tier 1 | Escalar impasses para Tier 1 / Tier 0 |

## 2. Sequência de Pulso (Fio de Pólvora)

1. **`Phlegma` ($\vec{V}_1$ Contenção):** fixa o contrato mínimo (arquivos permitidos, invariante esperado, comando de prova) e seleciona apenas os nós necessários (nunca cerimônia vazia).
2. **`Scintilla` ($\vec{V}_2$ Foco):** localiza linhas exatas, callers e testes afetados (somente leitura, `< 5 s`).
3. **`Acies` ($\vec{V}_3$ Rigor + Antevisão):** identifica causa raiz, edge cases e condição de antevisão $A \ge 0.75$ dentro do Target Lock.
4. **`Cauter` ($\vec{V}_4$ Incisão):** aplica o menor diff `SEARCH/REPLACE` (anti-Boy Scout estrito; preserva assinaturas).
5. **`Crux` ($\vec{V}_5$ Prova independente):** valida Target Lock, executa testes/gates e emite veredito Tri-State (`SUCESSO` / `FRÁGIL` / `FALHOU`). **Quem corta não pontua.**
6. **`Cinis` ($\vec{V}_6$ Cinza Fértil & Dissolução):** deposita o aprendizado estrutural (teste de regressão, correção de contrato ou proposta de emenda `COSMOVISAO.md §X`), entrega o devolutório comprimido (`mudou / verificado / não verificado / resta`) e extingue a sessão.

## 3. Cascata de Modelos / Pools (Adaptados, Zero Daemon)

1. **Camada Local (custo zero):** GPU local (`Ollama` / `Laya S1 :8192`) para triagem (`Scintilla`) e diffs triviais (`Cauter`).
2. **Camada Decisão / Flash-Lite:** pools Gemini (`Flash-Lite` / `Decision`) para `Acies`, `Crux` e arbitragem `+ROI`.
3. **Camada Escalonamento Leve:** pools OpenRouter `T3/T4` em fallback ou quota local saturada.
4. **Regra de Invariante:** nunca criar daemon residente, nunca contornar hooks/gates, nunca fazer commit/push sem ordem explícita de **Raphael Vitoi (Tier 0)**.

## 4. Casa Nod e Ponte MCP (`fleuma-bridge`)

A **casa** da Equipe Fleuma é o **Nod** (app desktop local): biblioteca de skills, tarefas/agendas, Vault e conexões. O **braço** continua efêmero e roda no `Site` via `fleuma-bridge`; o Nod apenas dispara o pulso e recebe o devolutório — não vira daemon nem guarda memória da Fleuma.

- **Conexão MCP:** servidor `fleuma-bridge` no gateway compartilhado (`http://127.0.0.1:8933/servers/fleuma-bridge/mcp`), registrado no Nod como conexão MCP local pelo setup idempotente da casa (`--apply`).
- **Ferramentas expostas:**
  - `fleuma_status`: confirma o roster canônico (`phlegma`, `scintilla`, `acies`, `cauter`, `crux`, `cinis`), os perfis de cascata e a política.
  - `fleuma_contract`: valida Target Lock (1-4 arquivos do `Site`) e prova allowlist; devolve o contrato congelado sem chamar LLM nem editar arquivos.
  - `fleuma_pulse`: executa o pulso efêmero (`10-90 s`) e devolve `verdict` Tri-State (`SUCESSO` / `FRÁGIL` / `FALHOU`), `devolutorio`, `cinza_fertil`, `timeline`, `changed_files` e `rolled_back`.
- **Política da ponte:** repositório fixo `Site`; no máximo `4` arquivos; orçamento `10-90 s`; prova somente por argv allowlist (`pytest`, `python -m pytest`, `ruff check`, `python -m ruff check`, sem shell); `commit`/`push` proibidos no pulso; nenhuma memória persistente.
- **Uso:** chamar `fleuma_status` para conferir a ponte; chamar `fleuma_contract` para congelar o contrato; chamar `fleuma_pulse` uma única vez; se o veredito for `FRÁGIL` ou `FALHOU`, relatar o `error` e escalar para Orca Azul ou Tier 1. `Cinis` entrega o devolutório e encerra a sessão.
- **Bot:** opcionalmente um único bot `Phlegma` no Nod como interface de contenção (dispara pulsos e lê o devolutório). Os seis nós **não** viram seis bots persistentes; bots Nod têm memória própria e não substituem o pulso.
