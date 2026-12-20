# Observabilidade do runtime — requisitos medidos (Sprint 4)

- Origem: residuals da Sprint 4 (F1/F2/F6), consolidados pelo Tier 1 em
  2026-12-10.
- Dono: runtime Orca (fora da equipe Virtus — backlog do Tier 0). Este arquivo é
  spec com evidência; nenhuma implementação cabe à equipe neste passo.
- Anti-requisito geral: **nenhuma coleta retroativa fabricada**. O que o runtime
  não registrou no passado permanece `unknown` declarado (lição do F2: 0/86 hops
  retroativos com 3 carimbos).

## R-OBS-1 — `started_at` por hop no registro estruturado

- Evidência: inventário F1 (`s4-f1-inventario-2026-12-10.md`) — nenhuma das 86
  linhas (Farol/Biblioteca/Sprints 2–3) expõe carimbo de início; separação
  fila×execução irrecuperável no retroativo (dataset v2: fila/execução null em
  86/86, recuperabilidade 12,8% só por parede).
- Requisito: todo registro de task/dispatch expõe `started_at` (início de
  execução do worker) ao lado de dispatch/reply, consultável por id.
- Verificação: próximo hop longitudinal do digest do Aeris com os 3 carimbos
  presentes e `fila+execução = parede` dentro da tolerância do validador.

## R-OBS-2 — Recibos concisos com `consumer_generation` e `mutation.requestId`

- Evidência: fricções FR1/FR2 do drill F6 (log da Sentinela) — recibo conciso de
  `run-use` não expôs `consumer_generation`; recibo conciso de `task-create` não
  expôs `mutation.requestId`. Workaround medido: `run-show --full` e id da task
  (custo de cerimônia por transferência).
- Requisito: recibos concisos dessas mutações carregam os dois campos.
- Verificação: drill de transferência repetido lendo só os recibos concisos.

## R-OBS-3 — `coordinator_handle` preenchido no `run-show`

- Evidência: null persistente na Sprint 4 inteira (S0 do drill em diante);
  atribuição hoje vive em contador de geração + notificações com ids.
- Requisito: `run-show` exibe o handle do coordinator vivo vinculado.
- Verificação: `run-show --full` de um run com coordinator ativo mostra handle
  não-nulo coerente com a sessão vinculada.

## R-OBS-4 — Binding de sessão visível cross-session

- Evidência: fricção do drill — `run-current` de outra sessão não revela o
  vínculo alheio ao run (binding por sessão invisível); o fence
  `consumer_fenced` só aparece ao colidir.
- Requisito: `run-show` lista sessões vinculadas + geração vigente.
- Verificação: segunda sessão lê o vínculo da primeira sem tentar dispatch.

## R-OBS-5 — `answered_at` de ask recuperável por registro

- Evidência: já nomeado no rascunho T20 ("não provado": `answered_at` de ask não
  recuperável por request-show no id de mensagem); reaparece como lacuna irmã
  das anteriores — mesma classe de defeito (registro incompleto).
- Requisito: request-show do ask expõe `answered_at` consultável por id.
- Verificação: drill ask→reply com `answered_at` lido do registro por um
  terceiro nó.

## Ordem sugerida de implementação

R-OBS-1 (destrava fila×execução e o estimador prospectivo) → R-OBS-2 (barato,
destrava auditoria de failover) → R-OBS-3/4 (atribuição) → R-OBS-5 (fecho da
família). Nenhum deles bloqueia a operação atual — bloqueiam a _medição_ fina
dela, como a Sprint 4 provou com 12,8% de recuperabilidade retroativa.

## Adendo Sprint 6 (2026-12-10) — evidência do censo F1

- **R-OBS-1 (started_at)**: o censo F1-S6 mediu a cobertura real das fontes nos
  records existentes: `dispatched_at` em 17/17 dispatches; `brief_fetched_at`
  não-null em **7/17** (fonte-2 utilizável quando não-null, como no F1/F2/F4 da
  Sprint 6); `completed_at` de task/result em 17/22. `progress_updated_at` é
  valor único sobrescrito — usá-lo como início seria dedução de checkpoint,
  proibida pelo protocolo. Uma divergência de pareamento foi medida (F1-S6:
  fila/exec do coletor somaram 185s contra parede 218s dos records) — reforça
  que só carimbo de início de runtime resolve a identidade sem ambiguidade.
- **R-OBS-2/3/4**: o drill F6-S4 seguiu sem itemização por geração nos records —
  a janela do incremento extra (gen4) estreitou-se a 10:10:03→10:10:05Z por
  `updated_at` congelado, sem ator nomeado. Recibos concisos seguem sem
  `consumer_generation`/`mutation.requestId` (FR1/FR2).
- A Sprint 6 operou integralmente com esses limites declarados (nulls com
  código+motivo+fonte tentada); nada do retroativo foi preenchido por
  inferência. A prioridade de implementação permanece R-OBS-1 → R-OBS-2.
