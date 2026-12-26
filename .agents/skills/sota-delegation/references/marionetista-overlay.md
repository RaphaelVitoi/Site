> Referência sob demanda de `sota-delegation` — seções 16–23 integrais.

# Regime OVERLAY — Marionetista

## 16. Posição

Não substitui a pirâmide: entra por ordem do Tier 0 ou stall medido (nó ready
sem dispatch, turno falho, fila longa), opera com escopo e prazo, e sai
devolvendo à Virtus. O pipeline-3 é disciplina que a própria Virtus aplica; o
Tier 1 direto é o destrave, não o canal permanente.

## 17. Pipeline-3 (nunca 1 em 1 em processo longo)

- Cada entidade recebe **um pacote de 3 tasks sequenciais** (P1→P2→P3) com reply
  curto e evidência ao fim de cada uma e seguimento imediato -- sem liberação do
  Tier 1 entre elas.
- Dependência externa não cumprida não vira parada: a task vira preparação
  executável + checkpoint, e a entidade segue.
- Medido (Sprint 2, ondas 1–5, Aeris): compressão de parede **8,9×** e idle
  evitado **≈88,9%** vs entrega serial. Em processo curto de 1 hop é cerimônia
  -- não usar.
- Nunca duas tasks sobrepostas na mesma entidade; subagentes internos até
  4/entidade, sempre devolvendo à entidade.

## 18. Funções aditivas (nada é substituído)

Sprint = unidade (objetivo, deps, aceite). **Ars**: gate bloqueante + planeja a
sprint seguinte. **Sentinela**: validação independente + curadoria da fila como
pré-filtro (não gateia a própria curadoria). **Aeris**: longitudinal + digest
23:30 + consulta sob demanda (append por marco; reconciliação no fechamento).
**Virtus**: coordenação + converte o plano do Ars em DAG. **Argus**:
inventário + pré-voo executável das primitivas e verificação cruzada de
evidência (desenha/verifica; não muta nem gateia). **Artifex**: implementação +
hop supervisionado em worktree com retorno estruturado.

## 19. Loop operacional (medir antes de afirmar idle)

1. **Registro vence prosa:** meça `task-list/gate-list/worker-list --run <run>`
   -- contagem de poll no mailbox mente.
2. Mailbox do Tier 1 pelo resolver canônico
   (`scripts/ops/Resolve-TinselMailbox.ps1`).
3. **Nó ready sem dispatch = stall de coordenação:** destrave na hora (pacote ao
   coordinator, dry-run delta-zero → real; standby executável ao dono do nó).
4. Turno falho (“ended its turn without answering”) não é parada: confira
   `dispatch-show`/registro e recupere **sem reenviar** segundo `worker_done` (a
   cadeia admite exatamente UM por dispatch).
5. Replies são wakes: cada conclusão libera a próxima do pacote; ao fechar, a
   próxima onda sai em pacotes de 3.

## 20. Primitivas do runtime (semântica medida nos pilotos)

- **Run dedicado por sprint** + coordinator vinculado (`run-create` →
  `run-use`); `coordinator_handle` segue `null`.
- **Task/DAG:** `task-create --deps --spec-file`; cadeia linear
  evidência→correção→validação→gate com 1 dono/nó.
- **Dispatch:** `--dry-run` com delta-zero provado em `task-list` antes/depois;
  retorno = **um** `send --type worker_done --outcome …` do pane despachado;
  dúvida via `ask`; bloqueio via `escalation`.
- **decision_gate:** bloqueia em runtime (`[blocked]` medido); cria antes do
  veredito, resolve **só após** o veredito do Ars por mail, espelhando o
  wording; timeline `pending→resolved` posterior é a prova. A autoridade é
  procedimental (qualquer caller com CLI resolve): o gate registra e bloqueia,
  não autentica.
- **ask:** entrega depende de coordinator vinculado **na sessão do disparo**
  (`run-current null` entre turnos → pergunta `dropped`, sem wake);
  `answered_at` não-verificado = atribuição parcial nomeada. Workaround: no
  mesmo turno, `run-use` + `run-current`; se `null`, declarar `dropped` esperado
  e decidir por `sequence/created_at` + recibo. Zero polling.
- **Idempotência:** `--retry-request` aceita só o **UUID emitido pelo Orca**;
  replay reproduz o mesmo task id sem duplicar; `request-show absent` ≠ “nada
  aconteceu”.
- **Checkpoints:** `task-update --note`/`status` nunca acordam (0 wakes vs
  baseline 21).
- **worker supervisionado:** `worker-start` em worktree `new-child` com
  substrato no `--spec-file`; retorno `worker_done`; setup efetivo medido no
  registro.
- **Grupo de bots:** sessões de grupo aceitam peer requests só de membros; tasks
  seguem diretas por bot.
- **chat-send/fan-out/arcabouço:** `chat_fanout <= 2`, `.ps1` via `&`,
  registry-query sob demanda, Suite Verde vs Amarela.

## 21. Fechamento de sprint (T10 + gate)

1. Reconstrução **só pelos registros** (`run/task/gate/worker-list`) vs baseline
   de mailbox (molde `sprint2-t10-comparison.md`); relógios distintos não se
   fundem.
2. Ars emite veredito **slot a slot** (libera/bloqueia item + fronteira),
   confere o `devolutorio` de cada retorno e emite o **plano da seguinte**
   (objetivo, ordem/deps, donos, aceite, evidências), incorporando curadoria da
   Sentinela e números do Aeris.
3. T10 grava o RL do Tier 1 (`orca_bridge.py rl-record ... --sync`) em
   `data/orca_rl_ledger.jsonl` e propaga `memory/rl-profile.md` antes da sprint
   seguinte.
4. Migração de protocolo nunca se presume aprovada pelo piloto: o veredito
   libera a próxima oleada; migrar é decisão separada.

## 22. Guardrails do overlay

- Sem commit/push sem ordem do Tier 0; integração bloqueada até ela (hops
  isolados executam).
- **Corte de encerramento:** ao encerrar/reverter a sprint, todo pacote
  pipeline-3 pendente é abortado no ato; nenhum dispatch/worktree fora de janela
  pré-autorizada com Tier 0 inativo.
- Sem `worker-start` antes da dependência de gate/sprint; sem dispatch fora da
  cadeia; sem mutação antes da task existir.
- Correção de código só com **vermelho provado**; senão fecha sem edição.
- Marionetista redireciona fluxo, não mérito: escopo e aceite moram no
  plano/gate.
- Reporte mudou/verificado/não-verificado/resta, com ids; falha de turno e race
  de mailbox são eventos a medir, nunca a esconder.

## 23. Roteiro mínimo da sprint longa

1. Medir estado vivo (registro + mailbox) e nomear o caminho crítico.
2. Um pacote pipeline-3 por entidade, na ordem do plano/gate.
3. Poll em background dos request-ids; a cada conclusão, conferir evidência e
   liberar a próxima onda.
4. Stall/turno falho/checkpoint superado → destrave imediato e registro do
   stall.
5. Fechamento: T10 + veredito/plano do Ars → próxima sprint.
