# T14 — Evidencia de idempotencia (execucao Virtus, run_36f6d6ef80dd)

Protocolo: folha do Argus msg_0b9b4c55c680 (ramo B: id de retry = mutation.requestId UUID emitido pelo Orca) + desenho msg_974df3a5ac83. Executor: Virtus (mesma identidade de chamador em todos os passos). Probe NUNCA despachado.

## Passo 0 — Baseline (2026-12-08T21:03:46.8346787-03:00)
- task-list --run run_36f6d6ef80dd: N=4 (EVIDENCIA/CORRECAO/VALIDACAO/GATE todos [completed]).
- worker-list --run: 4 dispatch records succeeded retained (ctx_182ab703b007, ctx_a9d45ccac932, ctx_877b8c68467e, ctx_6852d6faa9c3).
- gate-list --run: 1 gate resolved (gate_f92d6678d51b).

## Passo 1 — Criacao (sem --retry-request)
Comando: orca orchestration task-create --run run_36f6d6ef80dd --task-title 'T14-PROBE idempotency - do not dispatch' --spec 'T14 idempotency probe: harmless task; do not dispatch.' --json --full
- exit 0; result.task.id = task_dfff322015ea (status ready, deps [], created_at 2026-12-09 00:03:50Z).
- mutation.requestId REQ = 84e1e145-98c5-489a-b449-1d55f6b8857d; replayed=false. (Ramo B percorrido: chave inventada foi recusada em T7 com invalid_argument — exige UUID emitido pelo Orca.)

## Passo 2 — request-show #1
Comando: orca orchestration request-show --request 84e1e145-98c5-489a-b449-1d55f6b8857d --json --full → exit 0
- state=completed, method=orchestration.taskCreate, receipt.task.id = task_dfff322015ea (identico), interpretation: "already took effect... Replaying it with --retry-request ... returns the recorded outcome and starts nothing new."

## Passo 3 — Replay identico + --retry-request REQ
Mesmo comando do passo 1 acrescido de --retry-request 84e1e145-98c5-489a-b449-1d55f6b8857d → exit 0
- result.task.id = task_dfff322015ea (MESMO id), status ready, created_at identico (00:03:50), mutation.replayed=true. Nenhum task novo criado.

## Passo 4 — request-show #2
request-show --request 84e1e145-98c5-489a-b449-1d55f6b8857d --json → exit 0, state=completed, receipt identico (replayed=false no recibo gravado).

## Passo 5 — Controle negativo
request-show --request t14probe-absent-control-argus-2 --json → exit 0, state=absent, interpretation: "No receipt for request ... under this caller identity... Absent is not proof that nothing happened."

## Passo 6 — Delta final
- task-list --run: N+1 = 5 exatos (4 completed anteriores + task_dfff322015ea [ready]); marcador T14-PROBE exatamente 1x; probe SEM dispatch (nenhum dispatch record p/ task_dfff322015ea).
- worker-list --run inalterado (mesmos 4 succeeded retained); gate-list inalterado (1 resolved).

## Criterios (desenho T14-prep)
(i) replay mesmo task_id/recibo — PASS | (ii) delta exatamente +1 — PASS | (iii) marcador unico — PASS | (iv) request-show completed antes/depois mesmo UUID — PASS | (v) worker/gate inalterados — PASS.
Controle negativo absent conforme a ajuda — PASS como desenho.
Limpeza: probe deixada pendente [ready] fora do DAG de execucao, nunca despachada; cancelamento (task-update --status failed --result "T14 probe cleanup") somente sob ordem no fechamento, conforme desenho.
