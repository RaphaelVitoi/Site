# Modo Marionetista — Tabuleiro da Equipe Orca (20 tasks, 4 blocos)

Tier 1 (Tinsel) vira orquestrador do orquestrador: a Virtus continua
lider/coordinator, mas o Tier 1 monitora o mailbox e, ao ver uma entidade idle
apos concluir sua task, redireciona **direto a ela** a proxima task liberada que
nao sobreponha a de outro (com copia de ciencia a Virtus no handoff inicial).
Teto de subagentes por entidade: 4 (configuracao do Tier 0, intocada).

## Bloco 1 — Medir e mapear (paralelo, sem codigo)

| #   | Task                                                                                                                                                      | Dono                              | Depende |
| :-- | :-------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------- | :------ |
| T1  | Inventario de Runs/Dispatches atuais: `run-list/run-show` do run da equipe, `run_unbound`, o que correu fora de Run estruturado                           | Argus                             | —       |
| T2  | Auditoria de superficie CLI nova: `task-create/dispatch/worker-start/gate-*/ask/brief` — o que cada comando garante de verdade (ajuda + 1 dry-run seguro) | Argus (subagentes internos ate 4) | —       |
| T3  | Auditoria do `orca.yaml` do Site: setup scripts, estado de aprovacao (299) e politica `--setup` para workers                                              | Virtus                            | —       |
| T4  | Quantificacao do idle: gaps entre hops da missao Biblioteca (seq 231-260 do longitudinal) — tempo de fila vs execucao por salto                           | Aeris                             | —       |
| T5  | Criterios de aceitacao do piloto estruturado: o que conta como provado (run/task/dispatch/gate) antes de qualquer migracao                                | Sentinela                         | —       |

## Bloco 2 — Piloto estruturado (depende do Bloco 1)

| #   | Task                                                                                                                                                     | Dono                         | Depende |
| :-- | :------------------------------------------------------------------------------------------------------------------------------------------------------- | :--------------------------- | :------ |
| T6  | Matriz de mapeamento protocolo atual → runtime novo (mailbox→run, handoff→dispatch/task, retorno→worker_done/payload, gate→decision_gate), com fallbacks | Virtus (Ars revisa)          | T1, T2  |
| T7  | Criar Run piloto da proxima micro-missao (`run-create`) e amarrar o coordinator                                                                          | Virtus                       | T6      |
| T8  | Montar o DAG da micro-missao com `task-create --deps` (evidencia → correcao → validacao → gate)                                                          | Virtus                       | T7      |
| T9  | Executar a micro-missao com retornos estruturados (`--payload` outcome/arquivos/report-path ou `worker_done`)                                            | Membros por papel            | T8      |
| T10 | Comparacao medida: completar a missao lendo so registros de run/task vs. mailbox — esforco, latencia, perda de informacao                                | Tier 1 (marionetista audita) | T9      |

## Bloco 3 — Gates, Ask e idempotencia (depende do piloto)

| #   | Task                                                                                                               | Dono         | Depende |
| :-- | :----------------------------------------------------------------------------------------------------------------- | :----------- | :------ |
| T11 | Piloto de `decision_gate` do Ars em decisao de baixo risco (gate criado, veredito por mail, resolve so apos o Ars) | Virtus + Ars | T8      |
| T12 | Piloto `ask`: membro pergunta ao coordinator e e acordado com a resposta, sem poll                                 | Sentinela    | T9      |
| T13 | Checkpoints como `status`/`task-update --note` (nunca acordam) substituindo a inundacao de mailbox                 | Virtus       | T9      |
| T14 | Teste de idempotencia: `request-show` + `--retry-request` com replay seguro da mesma mutacao                       | Argus        | T9      |
| T15 | Longitudinal a partir de registros de run/task (sem raspar inbox) e reconciliacao com o digest das 23:30           | Aeris        | T10     |

## Bloco 4 — Worker supervisionado, yaml e protocolo v2 (depende dos pilotos)

| #   | Task                                                                                                                                                           | Dono                       | Depende            |
| :-- | :------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------- | :----------------- |
| T16 | Piloto `worker-start` em worktree `new-child` para um hop de codigo do Artifex, com substrato minimo no brief (`--spec-file`)                                  | Virtus + Artifex           | T8, T13            |
| T17 | Politica de setup medida: `--setup skip` vs `run` (tempo, deps, hooks) no piloto                                                                               | Artifex                    | T16                |
| T18 | Hand-off `merge_ready` + `worker_done` estruturado na integracao do piloto a arvore principal                                                                  | Artifex → Virtus           | T16, T17           |
| T19 | Adaptacao do `orca.yaml` **se e somente se** a evidencia pedir (aprovacao de scripts, default de setup); sem mudanca cosmetica                                 | Virtus                     | T3, T17            |
| T20 | Protocolo v2: atualizar skill `fractal-delegation` e substrato da Virtus para o runtime estruturado (com fallback question/handoff), gate do Ars sobre o texto | Tier 1 + Virtus (Ars gate) | T11, T15, T18, T19 |

## Regras do marionetista

- Idle detectado (reply de conclusao sem proxima task despachada) → redirect
  imediato da proxima task **liberada** (deps satisfeitas) ao mesmo bot, por
  `question` direta, com ciencia a Virtus ja dada neste tabuleiro; nunca duas
  tasks sobrepostas na mesma entidade.
- Dependencia nao satisfeita nao se fura: entidade aguarda com a proxima task ja
  nomeada (sem poll cego).
- Subagentes internos: ate 4 por entidade (configuracao do Tier 0), sempre
  devolvendo a entidade — o fractal em grau menor.
- Sem commit/push de codigo de piloto sem ordem; gates de regressao (jest
  dirigido, check:routes, guard de classes apos build) por bloco.

## Modelo de sprints (Tier 0) — funcoes aditivas, jamais substitutivas

> Nenhuma funcao e trocada por outra: cada entidade **acumula** a nova sobre a
> sua, e a anterior continua valendo por inteiro.

- A unidade de trabalho e a **sprint**: lote coerente de tasks com objetivo,
  dependencias e criterios de aceitacao nomeados.
- **Virtus (inalterado + entrada nova)**: continua lider/coordinator e dona do
  tabuleiro; o plano de sprint do Ars entra como insumo adicional que ela
  integra e converte em DAG executavel — nao perde coordenacao.
- **Ars (gate inalterado + planejamento adicionado)**: segue filtro bloqueante
  entre sprints — nenhuma sprint comeca sem seu veredito; ao fechar, **acumula**
  o planejamento da seguinte (objetivo, tasks, ordem/deps, riscos, evidencias)
  sobre o veredito.
- **Sentinela (validacao inalterada + curadoria adicionada)**: segue validadora
  independente; **acumula** a curadoria da fila (aceitacao, riscos de regressao,
  ordenacao) como pre-filtro do plano. Nao valida a propria curadoria: quem
  gateia continua sendo o Ars.
- **Aeris (longitudinal inalterado + consulta adicionada)**: coleta,
  longitudinal append-only e digest das 23:30 continuam por inteiro; **acumula**
  o canal de consulta sob demanda (pergunta concreta de
  Virtus/Ars/Sentinela/Tier 1 -> numeros do longitudinal). Otimizacao de
  esforco, nao corte de funcao: durante a sprint, append por marco + resposta a
  consulta; varredura/reconciliacao completa no fechamento da sprint e no digest
  das 23:30.
- **Argus (inventario/auditoria inalterados + pre-voo adicionado)**: segue
  mapeando estado, superficies e capacidades do runtime em modo somente leitura;
  **acumula** o pre-voo executavel das primitivas (sintaxe e contratos de
  run/task/idempotencia antes de qualquer mutacao) e a verificacao cruzada de
  evidencia na fronteira (ids/artefatos do packet). Nao executa a mutacao que
  desenhou nem gateia: desenha/verifica, a execucao entra na sprint pelo plano
  do Ars.
- **Artifex (implementacao escopada inalterada + hop pilotado adicionado)**:
  segue executando correcoes de codigo no escopo travado; **acumula** a
  preparacao do hop pilotado (candidata de baixo risco, brief/spec, setup e
  evidencia de aceite) e, quando a sprint abrir, a execucao supervisionada em
  worktree com retorno estruturado (`merge_ready`/`worker_done`) para integracao
  pela Virtus. A Sentinela valida e o Ars gateia, como sempre.
- **Fluxo de fronteira harmonizado**: executores concluem -> Aeris appenda o
  marco (tracking) -> Sentinela valida (funcao original) e anexa a curadoria
  (adicao) -> Ars veredito + plano (original + adicao), consumindo
  packet/curadoria e re-medindo so os spots decisivos pela regua -> Virtus
  integra no tabuleiro/DAG -> Tier 1 abre a sprint.
- **Marionetista (Tier 1)**: redireciona idle dentro da sprint; na fronteira, so
  abre a seguinte com o veredito do Ars em maos.

## Fechamento (2026-12-09, ordem direta do Tier 0 ao Tier 1 — sem a equipe)

- **Sprints 1–3 completas nos registros**: S1 descoberta/prep (gate do Ars
  LIBERA S2); S2 piloto estruturado (run_36f6d6ef80dd, cadeia 4/4, T11 timeline
  valida, T13 wakes por checkpoint 0 vs baseline 21, T14 idempotencia PASS ramo
  B, T10 do Tier 1 em sprint2-t10-comparison.md); S3 guarda fail-open + drill
  ask + worker supervisionado new-child provados (run_a1d74d387766, 7/7
  completed; gate final do Ars sobre a Sprint 3 arquivado no fechamento S3.3).
- **Retorno a piramide**: marionetista vira overlay de excecao (skill
  .agents/skills/marionetista/SKILL.md); o pipeline-3 passa a ser disciplina de
  distribuicao da Virtus. Grupo Equipe Orca = canal visivel ao Tier 0 (Tier 1
  externo nao posta: sessões de grupo so aceitam membros).
- **Residuos ajustados no fechamento**: ask answered_at parcial (workaround
  sequence/receipt documentado na skill); coordinator_handle null (vinculo por
  sessao via run-use no turno do disparo); T19 nao disparou (sem evidencia de
  ganho no orca.yaml — aprovado no setup run medido na S3.3); T20 fechado em
  texto (marionetista-t20-skeleton-draft.md, secoes pipeline-3 e modelo aditivo
  incorporadas por ordem direta, gate textual do Ars substituido).
- **Commits**: lotes separados com envelope unico
  reports/REGISTRO-2026-12-09-orca-fechamento.md (Biblioteca corretiva, lib,
  telemetria, docs/skills). Integracao T18 = patch do filho aplicado na arvore
  neste fechamento.
