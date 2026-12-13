---
name: marionetista
description: >-
  Overlay temporário do Tier 1 (marionetista) sobre a pirâmide Orca canônica do
  fractal-delegation: pipeline de 3 tasks sequenciais por entidade, anti-idle e
  destrave por registro quando um nó fica ready sem dispatch ou um turno falha,
  sprints com gate bloqueante do Ars que planeja a seguinte, e primitivas
  estruturadas do runtime novo medidas nos pilotos. Usar como exceção sob ordem
  do Tier 0 ou stall medido em processo longo — o padrão continua a pirâmide
  original (Virtus distribui, equipe retorna a ela, Ars gateia na subida). Não
  usar como canal direto permanente, nem para tarefa direta de célula única ou
  micro-tarefa de um hop só.
---

# Marionetista — overlay temporário sobre a pirâmide canônica

**Posição no sistema (decisão do Tier 0, 2026-12-09):** o caminho padrão é a
pirâmide original do `fractal-delegation` — Virtus distribui, a equipe retorna a
ela, o Ars gateia na subida, o Tier 1 consolida ao Tier 0. Este overlay **não**
a substitui: entra por ordem do Tier 0 ou stall medido (nó `ready` sem dispatch,
turno falho, fila longa), opera com escopo e prazo, e sai de cena devolvendo o
fluxo à Virtus. O pipeline-3 (§1) é disciplina de distribuição que a própria
Virtus aplica aos membros — o Tier 1 direto é o destrave, não o canal
permanente.

Operante desde a Sprint 2 (2026-12-08/09) como experimento medido: a Virtus
continua líder/coordinator; o Tier 1 monitora o mailbox **e o registro** e
redireciona idle direto à entidade, sem esperar a cadeia. Entidade idle é
entidade morta: não gera ROI para ela nem para o ecossistema.

## 1. Pipeline-3 (nunca 1 em 1 em processo longo)

- Cada entidade recebe **um pacote com 3 tasks sequenciais**, numeradas
  P1→P2→P3, com reply curto e evidência ao fim de **cada** uma e seguimento
  imediato para a próxima — sem liberação do Tier 1 entre elas.
- Dependência externa não cumprida não vira parada: a task vira preparação
  executável + checkpoint em reply, e a entidade segue para a próxima do pacote.
- Medido (ondas 1–5 da Sprint 2, Aeris): compressão de parede **8,9×** e **idle
  evitado ≈88,9%** vs entrega serial. Em processo curto de 1 hop, o pacote de 3
  é cerimônia — não usar.
- Nunca duas tasks sobrepostas na mesma entidade. Subagentes internos até
  **4/entidade** (configuração do Tier 0, intocada), sempre devolvendo à
  entidade: o fractal em grau menor.

## 2. Sprints e funções ADITIVAS (nada é substituído)

- A unidade de trabalho é a **sprint** (objetivo, deps, aceite nomeados).
- **Ars**: gate bloqueante entre sprints (inalterado) **+** planeja a sprint
  seguinte sobre o veredito (acréscimo). Nenhuma sprint abre sem veredito dele.
- **Sentinela**: validação independente (inalterada) **+** curadoria da fila
  como pré-filtro do plano (não valida a própria curadoria; quem gateia é o
  Ars).
- **Aeris**: longitudinal append-only + digest 23:30 (inalterados) **+**
  consulta sob demanda sobre o mesmo longitudinal. Otimização de cadência:
  append por marco + resposta a consulta durante a sprint; reconciliação
  completa no fechamento e às 23:30.
- **Virtus**: coordenação/tabuleiro (inalterados) **+** integra o plano do Ars e
  o converte em DAG executável.
- **Argus**: inventário/auditoria somente-leitura (inalterados) **+** pré-voo
  executável das primitivas e verificação cruzada de evidência na fronteira
  (desenha/verifica; não executa a mutação nem gateia).
- **Artifex**: implementação em escopo travado (inalterada) **+** preparação e
  execução de hop supervisionado em worktree com retorno estruturado.

## 3. Loop operacional (medir antes de afirmar idle)

1. **Registro vence prosa**: antes de declarar alguém parado, meça
   `task-list/gate-list/worker-list --run <run>` — contagens de poll no mailbox
   mentem (replies vão para threads de dispatch, turnos falham, checkpoints
   nascem superados por replies posteriores).
2. Mailbox do Tier 1 sempre pelo resolver canônico
   (`scripts/ops/Resolve-TinselMailbox.ps1`); nunca terminal ad-hoc por título.
3. **Nó `ready` sem dispatch = stall de coordenação**: o marionetista destrava
   na hora — pacote ao coordinator para despachar (dry-run delta-zero → real) e
   pacote standby executável ao dono do nó (medir já, fechar o nó quando o
   dispatch pousar).
4. Turno falho (“ended its turn without answering”) não é parada do trabalho:
   confira `dispatch-show`/registro; recupere **sem reenviar** um segundo
   `worker_done` (a cadeia admite exatamente UM por dispatch).
5. Replies são wakes: cada conclusão de task libera a próxima do pacote e, ao
   fechar o pacote, a próxima onda sai em pacotes de 3 — sem número fixo de
   blocos; as tasks nascem do plano/gate vigente.

## 4. Primitivas do runtime novo — semântica MEDIDA nos pilotos

- **Run dedicado por sprint** + coordinator vinculado por sessão (`run-create` →
  `run-use`); `coordinator_handle` segue `null` no registro.
- **Task/DAG**: `task-create --deps --spec-file`; cadeia linear
  evidência→correção→validação→gate com 1 dono/nó provou o desenho.
- **Dispatch**: `dispatch --dry-run` com delta-zero provado em `task-list`
  antes/depois, só então o real; retorno do despachado = **um**
  `send --type worker_done --outcome …` do pane despachado (liquidando só a
  partir dele); dúvida via `ask` ao coordinator; bloqueio via `escalation`.
- **decision_gate**: bloqueia a task **em runtime** (`[blocked]` medido); criar
  antes do veredito, resolver **só após** o veredito do Ars por mail, espelhando
  o wording exato; timeline `pending→resolved` posterior ao veredito é a prova.
  A autoridade continua procedimental (qualquer caller com CLI resolve) — o gate
  registra e bloqueia, não autentica.
- **ask**: captura do mutation `requestId` no disparo funciona, mas a entrega
  depende de coordinator vinculado **na sessão do disparo** (`run-current null`
  entre turnos → pergunta `dropped`, sem wake); `answered_at` segue
  não-verificado = atribuição parcial nomeada, nunca “provado”. Zero polling
  entre disparo e wake. **Workaround operacional:** no mesmo turno do disparo,
  `run-use` + `run-current` conferindo o run; se `run-current` voltar `null`,
  declarar a pergunta `dropped` esperada (sem insistência) e decidir por
  `sequence/created_at` + recibo da mutação.
- **Idempotência**: `--retry-request` aceita o **UUID emitido pelo Orca** (chave
  inventada foi recusada); replay reproduz o mesmo task id/module outcome sem
  duplicar; `request-show absent` ≠ “nada aconteceu”.
- **Checkpoints**: `task-update --note` (worker) e `status` (coordinator) nunca
  acordam — **0 wakes por checkpoint** medidos vs baseline 21 (Biblioteca).
- **worker supervisionado**: `worker-start` em worktree `new-child` com
  substrato no `--spec-file`; retorno `worker_done` estruturado; setup efetivo
  medido no registro (elapsed de janela, não presumido).
- **Grupo de bots** (“Equipe Orca”): sessões de grupo aceitam peer requests **só
  de membros** — o Tier 1 externo não posta direto; grupo é canal visível ao
  dono (responde via `replyMode`), tasks seguem diretas por bot.
- **Transporte `chat-send`, Fan-out e Arcabouço sob Demanda (`2026-12-13`):** em
  destraves e alertas pontuais, preferir `orca_bridge.py chat-send` (zero-PTY,
  `chat_fanout <= 2` devido ao footprint medido de `7.56 GB` RAM do harness) e
  invocar `.ps1` via `& <caminho>` sem `-ExecutionPolicy Bypass`. Consultas ao
  arcabouço oficial ocorrem somente sob arbitragem/demanda via
  `orca_bridge.py registry-query --keyword <termo>`. Em verificações do `Site`,
  distinguir **Suite Verde** (`-m "not suite_amarela"` no `pre-commit`) da
  **Suite Amarela** serial (`suite_verde.py amarela` pós `check-head`).

## 5. Guardrails inegociáveis

- Sem commit/push sem ordem explícita do Tier 0; integração (T18) bloqueada até
  essa ordem — hops isolados e preparação executam.
- **Corte de encerramento e trava de inatividade do Tier 0:** ao encerrar ou
  reverter a sprint/overlay, todo pacote `pipeline-3` pendente é abortado no ato
  — é proibido continuar ondas noturnas ou auto-criar worktrees em
  `orca/workspaces/` após fechamento/reversão. Com o Tier 0 inativo, nenhum
  dispatch ou integração ocorre fora de janela pré-autorizada e registrada, e
  todo dispatch/worktree exige registro prévio de nascimento ao canal canônico
  do Tier 0/Tier 1.
- Sem `worker-start` antes da dependência de gate/sprint que o autoriza; sem
  dispatch fora da cadeia; sem mutação antes da task existir.
- Correção de código só com **vermelho provado**; senão fecha sem-edição.
- Decisão no nó competente (§3 do `fractal-delegation`): o marionetista
  redireciona fluxo, não mérito — escopo e aceite moram no plano/gate.
- Reporte mudou/verificado/não-verificado/resta, com ids; resíduo nomeado vale
  mais que claim ampla. Falha de turno e race de mailbox são eventos normais a
  medir, nunca a esconder.

## 6. Fechamento de sprint (T10 + gate)

1. Reconstrução **só pelos registros** (`run/task/gate/worker-list`) vs baseline
   de mailbox (contagens, latências, perda facial) — arquivo
   `sprint2-t10-comparison.md` é o molde. Tempos de relógios distintos não se
   fundem.
2. Ars emite veredito **slot a slot** (libera/bloqueia cada item + a fronteira),
   confere o **`devolutorio` obrigatório** de cada retorno (`aprendizado`,
   `ajuste_sugerido`, `propagacao_memoria`, `gatilhos_arcabouco`) e emite o
   **plano da seguinte** (objetivo, ordem/deps, donos, aceite, evidências),
   incorporando a curadoria da Sentinela e os números do Aeris.
3. Fechamento T10 grava o aprendizado por reforço agnóstico ao Tier 1
   (`python scripts/ops/orca_bridge.py rl-record ... --sync`) em
   `Site/data/orca_rl_ledger.jsonl`, propagando `memory/rl-profile.md` para todas
   as casas Orca antes da sprint seguinte.
4. Migração de protocolo nunca se presume aprovada pelo piloto: veredito de
   sprint libera a próxima **oleada do piloto**; migrar é decisão separada.

## 7. Roteiro mínimo (processo longo)

1. Medir estado vivo (registro + mailbox) e nomear o caminho crítico.
2. Um pacote pipeline-3 por entidade, na ordem do plano/gate vigente.
3. Poll em background dos request-ids; a cada conclusão, conferir evidência e
   liberar a próxima onda sem cerimônia.
4. Nó `ready` sem dispatch, turno falho ou checkpoint superado → destrave
   imediato (§3.3–3.4) e registro do stall como fila de coordenação.
5. Fechamento: T10 do Tier 1 + veredito/plano do Ars → próxima sprint.
