# Processo Sprint 4 — envelope log (acompanhamento do Tier 1)

- Início: 2026-12-10, por ordem direta do Tier 0 ("Inicie o processo e
  acompanhe").
- Missão: `task-sprint4-dataset-retroativo-estimador-2026-12-10.md` (F0–F6),
  commitada em `8f9f7dbd` com ajustes dos líderes em `5fb74f4b`.
- Coordenação: Virtus (despacha hops; membros retornam a ela). Gate: Ars.
  Estimador: Aeris prevê cada hop antes do dispatch (estreia viva).
- Canal de retorno/acompanhamento: mailbox do remetente
  `term_a59e0b88-bff7-44ef-8076-46506719886b` (terminal `TINSEL-DESIGN-AERIS`).
- Regras vigentes: timer do fractal §11 (ETA−σ … ETA+2σ), fallback sem bloqueio,
  consulta ao Ars registrada (`CONSULTA`), failover §2.1 só com gatilho medido,
  zero commit/push da equipe sem ordem expressa do Tier 0.

## Fases

| Fase                                 | Dono                   | Estado  | Evidência (ids)    |
| :----------------------------------- | :--------------------- | :------ | :----------------- |
| F0 envelope Virtus (coordenação)     | Tinsel → Virtus        | enviado | `msg_f1e0f4a1f2d5` |
| F0 envelope Ars (moldura + limiares) | Tinsel → Ars           | enviado | `msg_bde843d527d1` |
| F0 moldura Sprint 4                  | Ars/Virtus             | fechado | `msg_32902be23db3` |
| F0 critérios de aceite               | Sentinela (via Virtus) | fechado | `msg_75e82eb32559` |
| F0 limiares retroativos F5           | Ars                    | fechado | `msg_32902be23db3` |
| F1 Inventário                        | Argus (via Virtus)     | fechado | `msg_94e83ed0cc98` |
| F2 Dataset v2 + tabela v0            | Aeris (via Virtus)     | fechado | `msg_4a32a131e005` |
| F3 Validador                         | Artifex (via Virtus)   | fechado | `msg_ad1841b4853e` |
| F4 Validação independente            | Sentinela (via Virtus) | fechado | `msg_d1a60eb25bde` |
| F5 Backtest rehearsal                | Ars                    | fechado | `msg_9de9ff60b68f` |
| F6 Drill de failover                 | Virtus + Ars           | fechado | `msg_8e0d1c1de95c` |

## Checkpoints

- 2026-12-10 (início): envelopes F0 enviados — Virtus `msg_f1e0f4a1f2d5`, Ars
  `msg_bde843d527d1`; ambos os chats iniciaram turno.
- 2026-12-10T09:53:51Z (Ars `msg_32902be23db3`): moldura = brief @`5fb74f4b`
  adotado (ausência medida de plano Sprint 4 próprio; SHA256 do brief
  `7072E2EA…` conferido por ele). Limiares retroativos F5 publicados:
  recuperabilidade separada da cobertura viva; dataset reprovado para a tabela
  v0 se recuperabilidade <70% no total ou célula n≥5 com >20% de `parede_s`
  unknown; viés/erro só no subconjunto com ETA literal (<10 hops ou <30% = NÃO
  AVALIÁVEL); células v0 só n≥5, faixa só n≥8.
- 2026-12-10T09:54:35Z (Virtus `msg_1b3b38634ed9`): status intermediário —
  moldura/limiares registrados, critérios despachados à Sentinela
  (`msg_aab2f64ed19d`), F1 não despachado.
- 2026-12-10T09:56:53Z (Virtus `msg_4b0ec97bc588`): **F0 FECHADO (3/3)** —
  critérios da Sentinela publicados (`msg_75e82eb32559`; validador nomeado
  `benchmarks-v2-validator.ps1`); run `run_b0ad2fb5b40d` criado com DAG F1
  `task_a30239c4c303` [ready] → F2 `task_6acab4f8ec21` → F3
  `task_4aab1a2a1053` + F4 `task_083c96506b9a` → F5 `task_414faffa15d7`. Estreia
  do estimador em curso: consulta ao Aeris `msg_5dd2fe6da086` para previsão do
  F1 (classe inventario×Argus) antes do dispatch; nenhum hop despachado ainda.
  F6 será criado como run novo descartável após o F5.
- 2026-12-10T09:57:37Z (Virtus `msg_002702acca75`): **F1 despachado** — estreia
  viva do estimador. Previsão do Aeris (`msg_812e86f29915`): 176s, faixa
  [88,352], σ88 (mediana da classe inventario n=2: (56+296)/2; OOD-célula
  declarado). Virtus aceitou sem divergência; dry-run delta-zero → dispatch real
  `ctx_510a205507e2`.
- 2026-12-10T09:59:29Z (Virtus `msg_94e83ed0cc98`): **F1 fechado** — universo
  congelado de 86 hops (Farol 29, Biblioteca 45, Sprints 2–3 12); classes:
  recuperado (3 carimbos) **0**, parede-recuperável 11, parcial 75. Achado
  central: nenhuma fonte expõe `started_at` — separação fila×execução é
  impossível em 74/86 pelo registro longitudinal. Real do F1: 102s, dentro da
  faixa, desvio −74s, sem anomalia. Relatório `s4-f1-inventario-2026-12-10.md`
  (SHA256 `4E5C7094…55125A`). Implicação registrada para o F5 (sem
  pré-julgamento): pelos limiares do Ars, recuperabilidade 3-carimbos = 0/86 e
  parede conhecida = 11/86.
- 2026-12-10T10:00:13Z (Virtus `msg_85ae3e02ad95`): **F2 despachado** — chave
  dupla exercida com divergência registrada: Aeris 137s [98,200] σ75 (mediana
  global n=12, OOD); compromisso da Virtus 180s com `motivo_divergencia`
  (qualificador de escopo da previsão + referência cruzada do F1). Dispatch
  `ctx_14bfe86eaca3` ao Aeris; F3/F4 em paralelo após o F2, depois F5. Sem
  commit/push.
- 2026-12-10T10:02:21Z (Virtus `msg_4a32a131e005`): **F2 fechado** — dataset v2
  com 86 linhas, fila/execução null em todas (sem `started_at` nas fontes),
  parede só nas 11 com dispatch+reply, ETA literal em apenas 8 linhas.
  Recuperabilidade declarada **12,8% (11/86)**, flagida REPROVADA-MECÂNICA sem
  disfarce face aos limiares do Ars; tabela v0 sai toda OOD/sem número (nenhuma
  célula com n_parede ≥5), como manda a regra. Real do F2: 113s (Aeris 137,
  Virtus 180 divergente) — dentro da faixa e do timer, sem anomalia.
- 2026-12-10T10:03:13Z (Virtus `msg_68f05eaf0b75`): **F3+F4 despachados em
  paralelo** — F3 (Artifex) Aeris 93s [47,186] σ47, compromisso Virtus 140s
  divergente com motivo (timer 93–234s); F4 (Sentinela) Aeris 93s [47,186] σ47
  célula direta OOD=false, compromisso 93s aceito (timer 46–187s). F5 só após os
  dois `worker_done` conferidos. Sem commit/push.
- 2026-12-10T10:04:41Z (Virtus `msg_d1a60eb25bde`): **F4 fechado** —
  re-derivação confere (amostra 5/11, deltas ≤0,42s, zero flips, 9/9 hashes);
  real 83s vs Aeris/Virtus 93s, sem anomalia. Resíduos: texto de motivo com
  direção dispatch/reply invertida nas linhas null fora da amostra; 2 hashes do
  F1 não reproduzidos (canonização não especificada).
- 2026-12-10T10:07:36Z (Virtus `msg_ad1841b4853e`): **F3 fechado + F5
  despachado** — validador `benchmarks-v2-validator.ps1` exit 0, 0 violações em
  86 linhas, negativo adulterado detectado (V5 exit 2), re-executado idêntico;
  real 153s vs Aeris 93 / Virtus 140 divergente, dentro do timer, sem anomalia.
  F5: Aeris 64s [32,128] σ32 (gate×Ars n=6 direta), Virtus 100s divergente com
  motivo (qualificador de escopo).
- 2026-12-10T10:08:42Z (Virtus `msg_9de9ff60b68f`, veredito Ars
  `msg_0d9b243bdd32`): **F5 fechado** — dataset APROVADO como inventário
  honesto, REPROVADO para sustentar a tabela v0: recuperabilidade 0/86 (3
  carimbos) e 12,8% (parede) <70%; viés/erro NÃO AVALIÁVEL (literal n=8,
  pareamento zero); tabela v0 reprovada como estimador (32 células OOD, zero
  valor pontual — correto não publicar). Real do F5: 64s = previsão do Aeris
  (desvio −0,4s nos spots), dentro do timer do compromisso, sem anomalia. Errata
  textual exigida antes de reuso do v2 (direção dispatch/reply nos
  `unknown_motivos`).
- 2026-12-10T10:09:34Z–10:11:18Z (Virtus `msg_65ed3d0f9794`, `msg_e83fa5f3fafc`
  do Ars, `msg_0c2ed953ae94`, `msg_8e0d1c1de95c`): **F6 drill fechado** — rodada
  completa gen1→gen2 (Ars, marcador `task_4502240d3a07` não despachado +
  notificação ao Tier 1 no ato) →gen3 (devolução da Virtus) em run novo
  descartável `run_707bfd1d5791`; parede ~60s vs Aeris/compromisso 180s (dentro
  da faixa [90,360], sem anomalia); runs reais intocados (prova da Sentinela nos
  3 runs). Fricções FR1–FR7: recibos concisos sem
  `consumer_generation`/`mutation.requestId`, binding invisível no `run-current`
  alheio, `coordinator_handle` null persistente. **Divergência nomeada**:
  run-show final lê geração 4, um incremento após a devolução gen3 sem
  itemização nos records — causa NÃO VERIFICADA, impacto nulo (marcador
  intacto). Sprint 4 F0–F6 completa; pendentes: errata do v2, passada de
  pareamento dispatch+reply, commit sob ordem do Tier 0.

## Correção e otimização do acompanhamento (Tier 1, 2026-12-10)

- **Correção do timer**: o acompanhamento do Tier 1 nesta sessão foi checkpoint
  síncrono dentro do turno (sleeps de 120–180s), **sem vigia persistente entre
  turnos** — por isso o relatório das 10:03Z estava defasado quando a equipe já
  havia fechado F3–F6 (10:04–10:11Z). O relógio efetivo da missão foi o dos
  timers por hop da Virtus (ETA−σ…ETA+2σ sobre o compromisso), não um timer do
  Tier 1.
- **Otimização adotada (vigia orientada a evento)**: o status por marco da
  coordinator ao Tier 1 (já exercido nesta missão: 9 mensagens do F0 ao F6) é o
  timer primário — zero polling; a leitura do mailbox pelos ids das threads do
  processo é o primeiro ato de qualquer turno subsequente do Tier 1; sleeps
  dentro do turno ficam limitados a um ciclo de checkpoint por entrega de status
  ao Tier 0. Timers de parede do Tier 1 sem evento associado estão abolidos como
  mecanismo de acompanhamento.
- **Otimizações para a formalização (decisão do Tier 1, a dobrar no
  fechamento)**: (1) errata do v2 — corrigir a direção dispatch/reply nos
  `unknown_motivos` antes de qualquer reuso do dataset; (2) observabilidade do
  runtime — pedir `started_at` por hop e `consumer_generation` +
  `mutation.requestId` nos recibos concisos (FR1/FR2 medidos), ao lado das
  lacunas já registradas (`answered_at`, `coordinator_handle`); (3) pareamento
  dispatch+reply por thread como passada explícita futura — recuperabilidade só
  sobe com coleta nova, nunca com inferência sobre o retroativo; (4)
  divergências da Virtus sobre a previsão do Aeris foram sistematicamente para
  cima (3/3 casos: +43s, +47s, +36s) com acerto em 1/3 (F3) — calibrar o buffer
  de compromisso dela contra essa tabela no próximo piloto, sem remover a chave
  dupla que tornou o desvio julgável.

## Aprendizado por reforço calibrado (Tier 1, 2026-12-10)

Sinais por hop (erro absoluto, s) — Aeris vs Virtus: F1 74 = 74 (compromisso =
previsão aceita) · F2 **24 < 67** · F3 60 > **13** · F4 10 = 10 (aceita) · F5
**0 < 36** (previsão exata do Aeris: 64s) · F6 120 = 120 (aceita). Síntese:
Aeris nunca pior exceto F3; MAE Aeris 48,0s vs Virtus 53,3s; mediana do erro
absoluto 42s vs 51,5s; viés mediano prev/real 1,17 vs compromisso/real 1,58.
Dose entregue por mailbox nesta data, um sinal por nó:

- **Aeris** (`msg_5a49b13223ce`): padrão registrado (cascata honesta com
  método/faixa/OOD pré-dispatch; F5 na mosca; qualificador de escopo do F2
  correto e reutilizado). Correção curta: classe nova sem n não soma componentes
  de missões distintas como certas (F6: 180s previstos, ~60s reais) — prever
  pelo piso observado com faixa larga assimétrica declarada.
- **Virtus** (`msg_9f4ef335407f`): padrões registrados (F0 3/3 antes de hops;
  verificação por hop; status por marco; divergência gen4 nomeada sem afirmar
  autoria). Correção curta: as 3 divergências foram para cima com acerto em 1/3
  (F3) — divergir só com fator de escopo medido **distinto** do qualificador já
  embutido na previsão (no F5 ele foi contado duas vezes); F3 é o modelo do
  desvio legítimo.
- **Ars** (`msg_4b4c92819cf1`): padrão registrado (régua pré-registrada →
  veredito mecânico F5 sem disputa, spots próprios conferidos; notificação no
  ato no drill). Nenhum desvio nomeado nesta missão.

## Protocolo de pareamento prospectivo (coleta futura, sem inferência retroativa)

A recuperabilidade do retroativo (0/86 com 3 carimbos) é fato histórico e **não
será preenchida por dedução**. Para hops futuros, o pareamento vale
prospectivamente: (1) três carimbos por hop na thread do run — `t_dispatch`
(created_at do dispatch), `t_start` (worker-start ou primeiro evento do worker
com timestamp do runtime; sem ele, fila/execução ficam null declarados — deduzir
início do primeiro checkpoint é proibido), `t_reply` (created_at do
`worker_done`); (2) vínculo dispatch↔reply pelos ids estruturados do payload
(task/dispatch ids), nunca por proximidade temporal; (3) o digest longitudinal
do Aeris grava 1 linha/hop com os 3 carimbos e os ids; (4) recuperabilidade
prospectiva é medida por missão e só publica célula n≥5 quando a taxa superar os
limiares da régua. Dependência de runtime já nomeada: expor `started_at` por hop
(hoje ausente em todas as fontes medidas no F1).

## Pendentes executados nesta rodada

- **Errata do v2 executada** (Tier 1): direção dispatch/reply dos
  `unknown_motivos.parede` corrigida por derivação linha a linha do inventário
  F1 — 75/75 linhas parede-null invertidas, códigos/nulls inalterados, zero
  efeito numérico; nota de errata no `.md` companheiro; validador re-executado
  pós-correção: exit 0, 0 violações nas 5 classes (86 linhas). Detectada pela
  re-derivação F4, exigida no veredito F5.
- Pareamento: protocolo especificado acima (execução = coleta futura).
- Commit dos artefatos da missão: sob a autorização do Tier 0 nesta data ("pode
  prosseguir para os pendentes"), registrado no corpo do commit.

## Pós-Sprint 4 — residuais executados e proposta Sprint 5 (2026-12-10)

- **Reforço acusado pelos três nós**: Ars `msg_806ddc37ee3e` (padrão da régua
  registrado; item de formalização confirmado como dele); Virtus
  `msg_c8f4fd67abc9` (correção do buffer aceita e registrada no substrato dela,
  seção "Buffer de compromisso" em `memory/substrato-minimo.md`); Aeris
  `msg_b3022af65bd4` (padrão no digest + fato datado no MEMORY; regra de
  classe-nova registrada).
- **Veredito de sprint do Ars** (`msg_046a798b1a83`): Sprint 4 **FECHADA como
  rehearsal honesto, sem aprovar o estimador nem a formalização** — dataset
  aprovado como inventário e reprovado como tabela v0; drill provou só a
  mecânica; formalizar exige o backtest **vivo** do piloto prospectivo.
- **R2 template prospectivo concluído**: despacho da Virtus ao Aeris
  `msg_06581af7b5aa`, conclusão conferida `msg_3b4f14a9bcfe`, formato em
  `memory/benchmarks-2026-12-08.md` seção "R2 Sprint 4" (campos de 3 carimbos
  - ids por payload estruturado, identidade fila+exec=parede tol ≤1s, exemplo
    sintético marcado; retroativo intocado). Definição operacional de `t_start`
    medida: `started_at` ausente em todas as fontes; `brief_fetched_at` existe
    mas null nos conferidos (`ctx_a186…`/`ctx_bd2a…`); `progress_updated_at`
    **não** serve como início (seria dedução de checkpoint, proibida). Sem fonte
    não-null: `t_start`/fila/execução null declarados — o template está ativo
    como definição, com essa limitação nomeada até o runtime expor a fonte (spec
    em `observability-runtime-asks-2026-12-10.md`, R-OBS-1).
- **Sprint 5 proposta**: brief
  `task-sprint5-laya-determinismo-formalizacao-2026-12-10.md` enviado à Virtus
  (`msg_7c0f87e8e80c`) e ao Ars (`msg_e649f81b400e`). Respostas: Virtus
  `msg_01f748e58732` — **ACEITO como candidata nomeada, condicional ao F0**
  (moldura, critérios da Sentinela antes do F1, template ativo confirmado); Ars
  `msg_046a798b1a83` §2 — **ACEITO para o plano, gate por fase** (F1 hipótese
  arbitrada com fonte primária; F4 sob a régua viva; F5 pacote de formalização
  só com veredito favorável + ordem do Tier 0). F0 da Sprint 5 é o próximo
  movimento formal (Virtus/Ars/Sentinela); nenhum hop da Sprint 5 despachado até
  lá.
