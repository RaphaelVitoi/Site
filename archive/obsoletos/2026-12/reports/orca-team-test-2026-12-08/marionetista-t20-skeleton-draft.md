# T20 — Protocolo v2 (TEXTO FECHADO por ordem direta do Tier 0 ao Tier 1, 2026-12-09 — sem equipe nesta rodada)

> Draft only. Nao aplicar em skill `fractal-delegation` nem no substrato da
> Virtus ate: (1) veredito final do Ars na Sprint 3, (2) integracao T18
> executada sob ordem de commit do Tier 0, (3) T10 do Tier 1 lido como evidencia
> de migracao (piloto ≠ migracao). Vocabulario abaixo = somente o EXERCITADO nos
> pilotos das Sprints 2-3; o nao exercitado fica marcado.
>
> **ALINHAMENTO RETORNO A PIRAMIDE (2026-12-08, ordem Tier 0 via Tier 1):** a
> premissa anterior deste rascunho — o canal direto do marionetista como via
> permanente de coordenacao — esta **SUPERSEDIDA**. A via canonica volta a ser a
> piramide original (Tier 1 → Virtus → membros; retornos sobem a Virtus; Ars
> gateia na subida). O marionetista vira **overlay de excecao**, nao canal
> direto permanente (regras na secao final).

## Vocabulario provado nos pilotos

- **Run** (`run-create`/`run-use`/`run-current`/`run-show`/`run-list`):
  namespace + inbox do coordinator; binding por sessao (consumer_generation),
  `coordinator_handle` null no registro. Provas: run_36f6d6ef80dd (S2),
  run_a1d74d387766 (S3); `run_unbound` recebe todo mailbox sem Run (S1/T1).
- **Task** (`task-create --deps/--spec-file`, `task-list --full/--json`,
  `task-update --status/--result/--note`): DAG linear
  evidencia→correcao→validacao→gate executado 2x (S2.4, S3.1) + hop worker S3.3.
  Status transicionam por deps + worker_done; `--note` passivo <=500 so do
  worker ativo.
- **Dispatch** (`dispatch --task --to <handle> --run [--dry-run]`): dry-run com
  preview integral do preamble e delta-zero provado (4x); real entrega ao
  terminal do bot/worker. Fence de consumer: outro membro pode tomar a ligacao
  (recuperar com `run-use` do coordinator — medido 2x).
- **Retorno estruturado** (`worker_done --outcome` + payload task/dispatch ids):
  liquidacao da task somente do pane despachado; exercitado em 7 nos
  (EVID/CORR/VAL/GATE S2.4+S3.1, worker S3.3, VAL S3.3) com outcomes succeeded e
  payloads conferidos. `worker-start` (S3.3): new-child + `--setup run` aplicado
  do orca.yaml (hookFound/wait-for-setup), task+dispatch proprios, retorno idem.
- **Gate** (`gate-create --task --question --options` /
  `gate-resolve --resolution` / `gate-list`): 2 gates exercitados com timeline
  valida (cria pending → veredito por mail → resolve espelhando escopo; task
  [blocked] enquanto pendente).
- **Ask** (`ask --question|--resume`, wake como mail): exercitado 1x no desenho
  (resposta vinculada por envelope dispatch; `answered_at` NAO recuperavel por
  request-show no id de mensagem — atribuicao parcial; drill S3.2 caiu em
  dispatch_run_mismatch nos 2 contextos).
- **Checkpoint** (`task-update --note` do worker / `status` do coordinator):
  wakes por checkpoint = 0 no piloto S2 (baseline mailbox 21) e janela S3 ate
  aqui; progress_note passivo nao acorda.

## Fallbacks permanentes (nao sao temporarios)

- bot↔bot sem Dispatch: `question`/`handoff` por `send --to bot:<name>`
  (worker_done e sinal exato de Dispatch; bot nao e Dispatch ate ser despachado
  como terminal — ai o preamble o trata como dispatched worker e o retorno volta
  a ser worker_done).
- Abertura de missao e digest fora de Run: `handoff`/`question` ao coordinator;
  mailbox terminal-only e nao-duravel (aviso medido em toda entrega ao terminal
  do Tier 1) — enderecamento duravel por run:/dispatch: e a mitigacao provada
  nos pilotos.
- Texto livre de evidencia: o corpo do worker_done carrega numeros/ponteiros;
  payload estruturado (outcome/files/report-path) nao substitui a evidencia
  textual conferida pelo coordinator a cada no.

## Nao provado / nao incluir como garantia no v2

- `answered_at` de ask em registro consultavel; `coordinator_handle` preenchido;
  status de run exposto em `run-show`; elapsed so-setup separado na janela do
  worker-start; vinculo de consumer persistindo entre turnos de outro membro;
  `dispatch-list` (comando inexistente); semantica de
  `--inject/--return-preamble` (omitidos na v1 dos pilotos, conforme checklist
  do Ars).
- `worker-start` com `--setup skip` (lado nao medido do S3.4), timeout de
  execucao longa, e integracao `merge_ready`/apply em arvore principal (T18) —
  todos pendentes de execucao sob ordem.

## Regras candidatas ao texto v2 (p/ gate do Ars sobre o texto) — ALINHADAS ao retorno a piramide

1. **Piramide e o default:** Tier 1 → Virtus (coordinator/dona do tabuleiro) →
   membros; retornos sobem sempre a Virtus; o Ars gateia na subida, antes da
   consolidacao ao Tier 0. Nenhuma task muda de dono por atalho.
2. **Overlay marionetista = excecao com prazo:** o Tier 1 so escreve direto ao
   membro sob (a) ordem do Tier 0 ou (b) stall medido (entidade idle apos
   conclusao sem proxima task despachada pela piramide). Todo desvio tem
   prazo/deadline nomeado e **devolve o fluxo a Virtus** ao concluir o bloco
   excepcional — sem sobreposicao (nunca 2 tasks na mesma entidade) e sem furar
   dependencia.
3. Nenhum dispatch real sem dry-run delta-zero na primeira vez de cada cadeia.
4. Nenhuma correcao sem gate de escopo resolvido apos veredito registrado
   (timeline create→veredito→resolve); o coordinator verifica a evidencia de
   cada no antes do dispatch seguinte (autodeclaracao nao completa task).
5. Checkpoints nunca acordam: conclusao/gate/ask acordam; o resto e
   note/status/item. Idempotencia: retry so com UUID de recibo real
   (`mutation.requestId`); chave inventada e recusada. Subagentes internos (ate
   4/entidade) devolvem a entidade-mãe, nunca direto ao Tier 1.
6. **Pipeline-3 de distribuicao (pela Virtus):** em processo longo, cada
   entidade recebe um pacote de 3 tasks sequenciais com reply por task e
   seguimento imediato; dependencia externa vira preparacao executavel +
   checkpoint, nunca parada. Medido nas Sprints 2-3: compressao de parede 8,9x e
   idle evitado ~88,9% vs serial. Em micro-tarefa de um hop, o pacote e
   cerimonia — nao usar.
7. **Modelo aditivo de funcoes:** nenhuma funcao e trocada por outra. Ars
   acumula planejamento sobre o gate bloqueante e a vice-lideranca (canal direto
   lider↔lider de consulta decisoria registrada e failover temporario regulado:
   gate sobre decisoes tomadas sob acting-coordinator exige validacao
   independente previa + declaracao no cabecalho do veredito listando as
   decisoes sob revisao); Sentinela acumula curadoria sobre a validacao
   independente; Aeris acumula estimativa/consulta sob demanda sobre o
   longitudinal + digest (estimador-consultor: preve antes do dispatch,
   compromisso do coordinator, fallback sem bloqueio, janela de status com TTL,
   backtest com spot-check do Ars; precisao pontual nao e garantida — limiares
   sao criterio de calibracao continuada); Argus acumula pre-voo/verificacao
   sobre inventario/auditoria; Artifex acumula hop supervisionado sobre a
   implementacao escopada. A sprint e a unidade; o Ars e o filtro entre sprints
   e planeja a seguinte, curado pela Sentinela e informado pelo Aeris sob
   demanda.

> **Fechamento direto (2026-12-09):** as secoes pipeline-3 (regra 6) e modelo
> aditivo (regra 7) foram incorporadas por ordem direta do Tier 0 ao Tier 1
> ("feche voce mesmo o que falta; nao use a equipe dessa vez"), suprindo o
> residuo nomeado pelo Ars na onda 7. Os criterios textuais dele (comando+
> campo+fallback e marca MEDIDO/NV por termo) valem como padrao deste texto; o
> gate formal dele sobre o texto fica substituido por esta ordem expressa —
> decisao registrada, nao oculta. Migracao de protocolo segue NAO aprovada como
> decisao separada.
