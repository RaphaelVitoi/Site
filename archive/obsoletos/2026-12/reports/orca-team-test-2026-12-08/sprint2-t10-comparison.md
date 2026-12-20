# Sprint 2 — T10: comparação medida mailbox vs registros estruturados

Owner: Tier 1 (marionetista), plano S2.9 do Ars (msg_596c5ccb7130). Método:
lado-registro medido por mim via CLI (`run-show/task-list/gate-list/worker-list`
do run_36f6d6ef80dd, 2026-12-08 noite) + git; lado-mailbox = baseline do Argus
(msg_51db94bf4a6b, pilot inbox --full: 42 msgs) + métricas do Aeris
(msg_ba7283534365). As duas faces de tempo são registradas separadas, sem fundir
relógios.

## Reconstrução só pelos registros — COMPLETA para a cadeia

| Hop                   | Dispatch         | Outcome (registro) | Dispatch→completed (estruturado)             |
| :-------------------- | :--------------- | :----------------- | :------------------------------------------- |
| EVIDENCIA (Argus)     | ctx_182ab703b007 | succeeded          | 83s (23:45:52→23:47:15)                      |
| CORRECAO (Artifex)    | ctx_a9d45ccac932 | succeeded          | 51s (23:49:56→23:50:47)                      |
| VALIDAÇÃO (Sentinela) | ctx_877b8c68467e | succeeded          | 65s (guia 23:51:42→23:52:47, inclui ask 25s) |
| GATE (Ars)            | ctx_6852d6faa9c3 | succeeded          | 55s (guia 23:53:12→23:54:07)                 |

- `task-list`: 5 tasks — cadeia 4 `completed` com deps lineares íntegras + probe
  T14 (`task_dfff322015ea`, ramo B: replay `--retry-request` reproduziu o MESMO
  task id, delta +1 exato, controle negativo absent; msg_d37bbdfd7693).
- `gate-list`: 1 gate `resolved`, created 23:48:14 → resolved 23:49:43,
  resolution espelhando o veredito do Ars ("APROVADO SOMENTE: trailing-dot 4
  variantes…").
- `worker-list`: os 4 dispatches `succeeded/liveness=live/retained`.
- Relógio total 1º dispatch → fechamento do GATE: **495s**, dos quais **89s de
  gate T11 pending = fila legítima** (filtro bloqueante operando, não idle).

## Lado mailbox (baseline Argus) — reconstruível, mas caro e com perda facial

- 42 msgs no run para 4 hops (27 status, 10 question, 4 worker_done, 1
  escalation) vs **4 tasks + 4 dispatches + 1 gate** no lado estruturado.
- Perda facial nomeada: escalation seq404 ("Worker stopped without reporting")
  **sem par estruturado localizado**; `filesModified` só no payload da CORRECAO
  (EVIDENCIA vazio correto; VALIDAÇÃO/GATE sem o campo — sem edição/veredito,
  perda formal, não de conteúdo).
- Latências de relógio-mailbox diferem das estruturadas (ex.: EVIDENCIA 64s pela
  question da Virtus vs 83s pelo dispatch) — são faces distintas; o registro
  estruturado é a fonte dos tempos de execução.

## Esforço, latência e idle (série marionetista + ondas 1–5, Aeris)

- Pipeline-3 (ondas 1–5): 90 tasks, soma de tempos 4840s, paredes somadas 546s,
  **compressão 8,9×**; idle evitado conservador ≈ **4379s (88,9%)** vs serial.
- T13 checkpoints: **0 wakes por checkpoint** no piloto vs **baseline Biblioteca
  21** (progress_note do worker registrado sem acordar o coordinator).
- Ask T12: disparado e respondido (`sim-trio-atual`) com zero polling;
  atribuição **parcial** (`answered_at` não verificado em registro) — resíduo
  nomeado.

## Perda de informação

- Registro estruturado: **nenhuma perda** para estado/outcome/deps/gate/files do
  hop.
- Residuais que o registro NÃO resolve sozinho: `coordinator_handle null` no run
  (vínculo por sessão), `answered_at` do ask, escalation órfã seq404 (só no
  mailbox).

## Veredito T10 (evidência para o gate do Ars, não aprovação de migração)

Reconstrução completa só por registros: **SIM** para a cadeia S2.4 + gate + T14.
Custo de reconstrução: mailbox puro = 42 msgs e 1 órfã; registro = 3 listagens.
Recomendação ao plano da Sprint 3: manter mailbox como fallback/auditoria
amostral (perfil do desenho T15-prep), estruturado como fonte primária onde
houver Dispatch.
