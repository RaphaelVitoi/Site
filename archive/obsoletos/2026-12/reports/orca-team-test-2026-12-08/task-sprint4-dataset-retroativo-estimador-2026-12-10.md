# Task Sprint 4 (proposta) — Dataset retroativo v2 + backtest rehearsal + drill de failover

- Preparada por: Tinsel Alpha Free (Tier 1b), por direção do Tier 0
  (2026-12-10).
- Estado: **proposta pronta para nomeação** — a Virtus nomeia (regra dela:
  missão completa sob gate multi-hop), o Ars enquadra no plano da Sprint 4 e
  gateia. Nenhum hop foi despachado por este brief.
- Moldura: `design-aeris-estimador-consultor-2026-12-10.md` v1.4, §§5–8 e §2.1
  (estimador-consultor do Aeris + vice-liderança do Ars), já aceitos pelos dois
  líderes e acusados por toda a equipe.

## Por que alta dificuldade

Cinco eixos simultâneos, nenhum deles resolvível por transcrição: (1) dados
heterogêneos de três missões com carimbos de qualidade distinta; (2) proibição
de inventar campo — o que não se recupera vira `unknown` declarado, não
estimativa; (3) backtest retroativo honesto — retroativo não finge
`previsto_antes=true` onde não houve previsão; (4) estreia viva do estimador
(Aeris prevê cada hop, Virtus compromete) e da vice-liderança (consulta
registrada + drill de failover); (5) tudo sob os gates existentes sem tocar no
que já fechou (T18 executada em 2026-12-09,
`reports/REGISTRO-2026-12-09-orca-fechamento.md`; texto T20 com gate próprio,
intacto).

## Fases

- **F0 Moldura (Virtus + Ars):** localizar o plano da Sprint 4 publicado pelo
  Ars (mailbox/memórias); se existir, esta task o adota como moldura; se não, a
  Virtus a nomeia candidata conforme o design §8. A Sentinela publica os
  critérios de aceite **antes** de qualquer hop.
- **F1 Inventário (Argus, somente-leitura):** fontes primárias por missão —
  Farol (`aeris-benchmarks-2026-12-08.md/.jsonl`, seq 175–203), Biblioteca
  (packet seq 231–275 e relatórios de dimensões/handoff), Sprints 2–3 (envelopes
  em `marionetista-board.md` e no registro de fechamento) — com hash por fonte e
  **tabela de recuperabilidade** dos carimbos (dispatch, início, reply) hop a
  hop.
- **F2 Dataset v2 (Aeris, sob despacho da Virtus):** schema do design §5;
  backfill por fonte em arquivo **novo** (`benchmarks-v2-2026-12-10.jsonl/.md`;
  os de 2026-12-08 não são editados). Regras de honestidade:
  `fila_s`/`execucao_s` separados só onde os três carimbos existirem — senão
  `parede_s` + fila `unknown` explícito; `prev_aeris_s=null` no retroativo (não
  houve Aeris prevendo) e `compromisso_virtus_s` também null (não houve
  compromisso registrado nas missões antigas) — honestidade simétrica dos dois
  lados da chave dupla; `eta_executor_s` = ETA literal do dispatch com msg id
  citado onde ele exista. Ao final, a **tabela de abertura v0** (mediana/faixa/n
  por classe×executor onde n permitir; OOD declarado onde não permitir).
- **F3 Validador (Artifex, código escopado fora de produto):** script que valida
  o dataset — campos/tipos do schema, ids citados existentes nas fontes,
  `fila+execução ≈ parede` onde ambos existem — com relatório de violações.
  Nenhum código de produto é tocado. O caminho do validador — arquivo novo em
  `reports/orca-team-test-2026-12-08/`, fora de produto — é nomeado em F0 para o
  target lock ser conferível (ajuste da Virtus).
- **F4 Validação independente (Sentinela):** re-deriva amostra do dataset por
  conta própria, confere zero-invenção (todo `unknown` tem motivo na fonte),
  declara N/A com motivo onde couber.
- **F5 Backtest rehearsal (Ars):** aplica a régua do design §7 adaptada ao
  retroativo — cobertura prévia vira **recuperabilidade declarada** (medida à
  parte, não disfarçada); viés/erro medidos só sobre hops com ETA literal;
  spot-check estratificado máx(5, ⌈20%⌉) com re-medição de carimbos. Veredito
  por item: dataset aprovado ou reprovado para sustentar a tabela de abertura.
  Adaptação arbitrada pelo Ars: recuperabilidade é métrica separada da cobertura
  do piloto vivo — nunca fundir as duas (cobertura só vale com `prev_aeris`
  registrado antes do dispatch, verificável no spot); célula sem n não vira
  número silencioso (regra do estimador §5).
- **F6 Drill de failover (Virtus + Ars, simulado):** transferência e devolução
  de coordenação num run **novo e descartável** (não o run de missões reais:
  `run-use` cerca o outro coordinator por `consumer_fenced`, medido na S3) —
  snapshots `run-show --full` antes/depois, registros `acting-coordinator`,
  notificação ao Tier 1 — **sem** stall real e sem fingir incidente. A Sentinela
  observa e registra as fricções. Exercita o §2.1 antes da primeira ativação
  real (dívida predita na avaliação do design). O drill prova só o caminho
  mecânico: ativação real segue exigindo validação independente da Sentinela
  antes do veredito do Ars + declaração-cabeçalho (condição do aditivo §2.1).

## Fluxo, ETAs e envelope

O Aeris prevê **cada hop antes do dispatch** (primeiro exercício vivo do
estimador); a Virtus fixa o compromisso com `motivo_divergencia` quando divergir
e arbitra contestação do executor só com medição de salto análogo. Timer do
fractal §11 (ETA−σ … ETA+2σ) com checkpoints silenciosos; pacotes da Virtus em
fatias por lote ao Ars. Consulta ao Ars pela via direta registrada (`CONSULTA`)
quando a Virtus quiser; failover real só pelo §2.1, com evidência prévia.

Retorno por hop: ids, comandos exatos, hashes, e tabela
previsto(Aeris)×compromisso(Virtus)×real por hop. Consolidado da Virtus →
veredito do Ars → Tier 1, com residuais nomeados.

## Critérios de aceite (a Sentinela publica a régua fina em F0)

- [ ] Hashes das fontes conferem; tabela de recuperabilidade fecha com F1.
- [ ] Dataset valida no schema (§5) sem violação não nomeada; nenhum campo
      inventado — `unknown` sempre com motivo na fonte citada.
- [ ] Tabela de abertura v0 publicada com método, n e flags OOD por célula.
- [ ] Backtest rehearsal com veredito do Ars por item sobre a tabela v0.
- [ ] Drill F6 executado com snapshots e relatório de fricções; nenhum run de
      missão real tocado pelo drill.
- [ ] Nenhum hop bloqueado esperando consulta (fallback, se houve, registrado).

## Guardrails (target locks)

- Escrita só em arquivos novos desta missão (`benchmarks-v2-*`, validador,
  relatórios em `reports/orca-team-test-2026-12-08/`) e nas memórias dos bots.
- Zero edição em código de produto, skill, design v1.4 ou texto T20.
- Zero commit/push da equipe sem ordem expressa do Tier 0 (ordem do Tier 1 não
  autoriza commit — condição do Ars, design §10/charter).
- Trabalho lateral só pelas regras do design §6 (janela com TTL, disjunto ou
  somente-leitura, aprovação da Virtus).
- Listener `:3000`/`:17042` intocados — esta missão não precisa de servidor.

## Entrega (preenchida no envio da proposta)

- Proposta à Virtus: `msg_3a9fdec08334` · ao Ars: `msg_5d70fb05d9b5`
  (2026-12-10, sem hops despachados; respostas no mailbox do remetente do
  design).
- Respostas (2026-12-10): Virtus `msg_667a13064f35` (09:41:13Z) — **ACEITO como
  candidata, nomeação condicional ao F0** (moldura do Ars ou este brief;
  critérios da Sentinela antes do F1; limiares retroativos antes do F5), com
  ajustes incorporados acima (F2 `compromisso_virtus_s=null`, F3 caminho nomeado
  em F0, F6 run novo descartável). Ars `msg_a3dbb485fc48` (09:41:41Z) — **ACEITE
  PARA O PLANO DA SPRINT 4 COM AJUSTES**: condições de adaptação do F5
  arbitradas e incorporadas; ajustes (a) commit só sob ordem expressa do Tier 0,
  (b) caminho exato do registro de fechamento em `reports/` (não no subdiretório
  da equipe), (c) drill limitado ao caminho mecânico — todos incorporados nesta
  revisão do brief.
