# Processo Sprint 6 — envelope log (acompanhamento do Tier 1)

- Missão: `task-sprint6-observabilidade-prospectiva-calibracao-2026-12-10.md`
  (observabilidade prospectiva + calibração viva do estimador).
- Coordenação: Virtus (despacha hops). Gate: Ars. Estimador: Aeris (template
  prospectivo R2 ativo; `t_start` null declarado até fonte não-null).
- Canal: mailbox `term_a59e0b88-bff7-44ef-8076-46506719886b`. Vigia orientada a
  evento (status por marco da Virtus é o timer primário; zero polling).

## Fases

| Fase                                   | Dono                   | Estado  | Evidência (ids)    |
| :------------------------------------- | :--------------------- | :------ | :----------------- |
| F0 envelope Virtus (coordenação)       | Tinsel → Virtus        | enviado | `msg_def5c113513b` |
| F0 envelope Ars (moldura + gates)      | Tinsel → Ars           | enviado | `msg_6f5fccbb4751` |
| F0 moldura Sprint 6                    | Ars/Virtus             | fechado | `msg_51f9f97dcd62` |
| F0 critérios de aceite                 | Sentinela (via Virtus) | fechado |                    |
| F1 Censo de schemas e resolução        | Argus+Artifex (Virtus) | fechado |                    |
| F2 Coletor de pareamento               | Aeris (via Virtus)     | fechado |                    |
| F3 Reprodutibilidade de ambiente       | Artifex+Sentinela      | fechado |                    |
| F4 Backtest vivo do estimador v1.1     | Aeris/Virtus/Ars       | fechado |                    |
| F5 Pacote de calibração do ecossistema | Virtus → Ars (gate)    | fechado |                    |

## Checkpoints

- 2026-12-10 (início): por ordem do Tier 0 ("inicie") — envelopes F0 enviados:
  Virtus `msg_def5c113513b`, Ars `msg_6f5fccbb4751`. Propostas prévias:
  `msg_64970994db36` / `msg_e0ddf0fe5023`. Pré-condições já satisfeitas:
  template prospectivo R2 ativo (limitação `t_start` null nomeada), deps
  atualizadas (`e395901d`), guarda de interpretador ativa (`e5e6fe59`).
- 2026-12-10T21:16:52Z (Ars `msg_62c24076e17c`): **aceite do brief para o plano
  da Sprint 6 com ajustes** — gates por fase registrados (F1 hipótese arbitrada
  com fonte primária; F4 sob a régua viva sem afrouxar por denominador pequeno,
  total <10 hops ou célula <5 = item NÃO AVALIÁVEL declarado, retroativo nunca
  fundido; F5 revisitar precisão exige métricas vivas dentro dos limiares +
  fila×execução de fonte nomeada pelo censo).
- 2026-12-10T22:23:56Z (Ars `msg_51f9f97dcd62`): **F0 do Ars formalizado** —
  moldura = brief @`175c3d7c` (ausência de plano Sprint 6 próprio declarada;
  vigente dele segue o da Sprint 3) + gates por fase registrados. Lado dele do
  F0 fechado.
- **Bloqueio de coordenação (notícia do sistema `msg_c16a426575ef`,
  21:16:51Z)**: o chat da Virtus está **aguardando aprovação/resposta do owner**
  e ela não concluiu a questão da proposta (`msg_64970994db36`) — o envelope de
  F0 (`msg_def5c113513b`) está atrás dessa pendência. Critérios da Sentinela e
  fechamento do F0 aguardam esse destrave no chat dela (superfície do owner).
  Nenhum hop despachado; nada reenviado por mim (duplicaria a thread travada).
- 2026-12-10T22:34:38Z (Virtus `msg_021489e3a692`): aceite como candidata
  nomeada condicional ao F0 (destravo ocorrido) + ajustes A/B/C absorvidos no F0
  (fator dual provisório até n≥3; invocação exata por resolução no F1; targeted
  pinado no F3).
- 2026-12-10T22:37:45Z (Virtus `msg_3da6a953cf39`): **F0 FECHADO (3/3)** —
  moldura brief @`175c3d7c`, critérios da Sentinela (`msg_26c30a053203`),
  template R2 reconfirmado; DAG criado (F1 `task_dc332f291a2e` → F2 → F3 → F4 →
  F5). Nota de conferência: o id/mutation de run reportados repetem os da Sprint
  5 — provável transcrição, a confirmar no consolidado.
- 2026-12-10T22:38:31Z (Virtus `msg_db0ebd2f37b8`): **F1 despachado** — Aeris
  93s [47,185] σ47 (inventario×Argus n=6 direta); Virtus aceitou 93s **sem
  divergir** (fator dual já na base da célula — regra calibrada aplicada).
- 2026-12-10T22:42:54Z→22:49:34Z (Virtus `msg_99abf9af87c7` + correção
  `msg_b38a223e5c24`): **F1 fechado** — hipótese arbitrada: **resolução
  sombreada pela invocação** (`.venv` do Site resolve 0.6.0; PATH resolve venv
  raiz 0.5.13; site-packages da raiz na frente do sys.path reproduz o 0.5.13 sob
  a própria `.venv` — re-executado nos dois modos: poluído 1 failed :322, limpo
  24 passed). Real corrigido pela coordinator: **218s** (não 185s — eram os
  números do F1-S5), **acima de previsto+2σ (187s): anomalia nomeada**, fechou
  31s após o cruzamento. Censo: `brief_fetched_at` não-null em 7/17 dispatches
  (fonte-2 existe neste hop).
- 2026-12-10T22:43:51Z (Virtus `msg_29928a77f267`): correção de registro —
  consulta de previsão do F2 descrevia escopo errado (TDD laya da S5); previsão
  de 99s descartada antes do dispatch, consulta corrigida enviada
  (`msg_16765f3177f0`), dry-run com a spec real delta-zero. Nenhum hop afetado.
- 2026-12-10T22:48:44Z (Virtus `msg_240802dba253`): **F2 fechado** — coletor
  prospectivo + validador V6 executados (exit 0, identidade conferida na F1, N/A
  declarada na F2; 1ª execução varreu runs S5 por escopo errado e foi
  supersedida sem tocar datasets — custo no desvio). Real F2: 234s vs
  Aeris/Virtus 137s (dentro do timer 62–287s; acima da faixa [98,200] por
  desenho do desvio, sem anomalia ETA+2σ).
- 2026-12-10T22:52:00Z (Virtus `msg_ed43c10bcbd6`): **F3 fechado** — clone limpo
  TEMP verde com conjunto mínimo declarado (`s6-f3-clean-deps.txt`: uv venv
  CPython 3.13.18 — desvio nomeado vs 3.15.3 principal onde mora o bloqueio
  cp315; `uv sync` simples proibido e não executado); targeted
  `test_laya_bridge` 24 passed exit 0 no clone. Real: 135s vs 300s.
- 2026-12-10T22:54:24Z (Virtus `msg_643b947ada05`): **F4 fechado** — backtest
  vivo F1–F3: cobertura 3/3, fallback 0/3; viés mediano **0,503 FAIL** e erro
  mediano **0,497 PASS** já com a errata de transcrição aplicada pela
  coordinator (valores do Aeris usavam prev=83 da S5 no F1-S6; errata em append
  pedida, pacote F5 só consolida com errata pousada); anomalia 2/3 (prev+2σ); F1
  único com fila/exec via `brief_fetched_at` (21s/164s na leitura dela — números
  da S5, a re-derivar no consolidado). Real F4: 73,5s vs 89s, sem anomalia no
  hop.
- 2026-12-10T22:56:39Z (Virtus `msg_ca0e0f87998f`): **F5 despachado ao Ars** —
  pacote `sprint6-f5-pacote-calibracao.md`; Aeris 64s [32,128] σ32 (gate×Ars n=8
  direta); Virtus **aceitou 64s sem divergir** (volume já é o qualificador
  embutido — lição da S5-F5 aplicada); timer 32–128s.
- Pós-checkpoint (chats): veredito F5-S6 do Ars recebido pela Virtus (aprovado
  com ressalva de contagem de decision_gates 2≠3; escrita adicional reprovada
  por ora) — status formal dela no mailbox pendente de coleta no próximo ciclo.
- 2026-12-10T22:58:17Z (Virtus `msg_16538b9acd69`): **FECHAMENTO Sprint 6** —
  cadeia 5/5 [completed]; escrita em charter adicional **não** executada.
  Veredito F5 do Ars por item (`msg_594ad6e76df4`): §1 circuito APROVADO COM
  RESSALVA de contagem (decision_gates medidos = 2, não 3; gate-list do run da
  S5 = 0 — errata appendada ao pacote pela Virtus); §2 precisão não provada
  APROVADO como leitura honesta (viés 0,503 / erro 0,497 pós-errata /
  dentro-da-faixa 1/3 / anomalia 1/3 nas duas bases); §3 lições 7/7 APROVADO; §4
  texto APROVADO COM CONDIÇÕES já inseridas no pacote (frases do Ars conferidas
  no commit `ef51d80b`) — aprovado como processo/papéis; §5 recomendação de NÃO
  revisitar precisão APROVADA — **escrita adicional além do formalizado na S5
  REPROVADA por ora**, reabrindo só com backtest vivo n≥5/célula alegada + total
  prospectivo ≥10 dentro dos limiares da régua `msg_409e26f8a587` + ordem
  expressa do Tier 0; §6 residuais APROVADO. Tabela final: F1 93/93/218s
  (anomalia nas duas bases) | F2 137/137/234s | F3 240/240/1.846s (anomalia por
  desenho, 5 integrais) | F4 89/89/73s | F5 64/100/97s no fechamento —
  **divergência de transcrição a re-derivar dos records**: o dispatch do F5
  registrou compromisso **aceito 64s sem divergir** (timer 32–128s,
  `msg_ca0e0f87998f`); o 100 é o compromisso do F5 da Sprint 5. Idem o run id
  reportado no fechamento repete o da Sprint 5. Resíduos: precisão não provada;
  `started_at` ausente (fila/exec só onde `brief_fetched_at` existe — F1/F2/F4
  da S6); `answered_at`; `coordinator_handle` null; gen4 do drill S4 sem causa;
  elapsed so-setup não exposto.

## Correções forenses pós-fechamento (Tier 1, 2026-12-10)

Resolução dos residuais por records (`orca orchestration run-list/run-show`),
sob a ordem "resolva os residuais":

- **Run real da Sprint 6 = `run_7d4f2e28b308`** (criado 22:36:15Z, geração 1) —
  os status da Virtus repetiram o id/mutation da Sprint 5
  (`run_0807ed12c04b`/`e7cd82cb`) por transcrição entre sprints. Tasks da S6
  conferem com o DAG registrado aqui.
- **Compromisso do F5-S6:** o registro do dispatch (`msg_ca0e0f87998f`) fixou
  **aceito 64s sem divergir** (timer 32–128s); o “100” da tabela de fechamento é
  o compromisso do F5-S5 transcrito. Real 97s dentro dos dois timers — sem
  anomalia em qualquer leitura.
- **Fila/execução do F1-S6 disputados:** o coletor reportou 21s/164s (soma 185s
  ≠ parede 218s dispatch→completed dos records) — provável pareamento com reply
  intermediário. Parede 218s prevalece; fila/exec do F1-S6 não usados como
  evidência até re-derivação.
- **Gen4 do drill (S4) estreitada, não resolvida:** records mostram `updated_at`
  congelado em 10:10:05Z com geração final 4 — o incremento ocorreu na janela
  10:10:03→10:10:05Z (devolução→snapshot final), sem itemização de ator por
  geração no `run-show`. Causa segue NÃO VERIFICADA.
- **Backtest consolidado S5+S6 (11 hops):** ver artefato
  `calibracao-backtest-consolidado-2026-12-10.md` — viés mediano 1,120 PASS,
  erro mediano 0,392 PASS, dentro-da-faixa 63,6% PASS, cobertura/fallback PASS;
  anomalia 18,2% FAIL e OOD 54,5% FAIL; células todas n<5 → item por célula NÃO
  AVALIÁVEL. Pacote submetido ao gate do Ars (`msg_17a05d816bdb`) para veredito
  sobre precisão/fatores v1.1.
- 2026-12-10T23:39:08Z (Ars `msg_ec33854142a3`): **veredito sobre o backtest
  consolidado** — recomputo próprio das 11 linhas confere: (1) precisão segue
  **NÃO APROVADA** nestes denominadores (viés 1,120 PASS, erro 0,392 PASS,
  dentro-da-faixa 7/11 PASS, cobertura/fallback PASS; anomalia 2/11 = 18,2% FAIL
  — só S6-F1 218>187 e S6-F3 1.846>540 na base prev+2σ; OOD 6/11 = 54,5% FAIL;
  células todas n<5, máx. consolidação×Aeris n=3, NÃO AVALIÁVEL; globais PASS
  com n=11 não aprovam alegação por classe nem precisão formalizada); (2)
  fatores v1.1 **provisórios** até ≥3 hops dual E ≥3 de aceite repetitivo, com
  critério de saída (subconjunto ≥3 prospectivos com o fator declarado no método
  antes do dispatch, viés mediano do subconjunto em [0,80–1,25] e zero anomalia
  prev+2σ dentro dele; contrafactuais pós-hoc rotulados ilustrativos não
  contam); (3) **nenhuma escrita adicional em charter** além do formalizado na
  S5 até limiares vivos + ordem expressa do Tier 0 — o texto formalizado
  permanece. Forense confirmada por ele em run-show próprio: run real S6
  `run_7d4f2e28b308` (gen 1, 5 tasks completed); compromisso F5-S6 = dispatch
  aceito 64s; par fila/exec do F1-S6 segue DISPUTADO e não usado como evidência;
  gen4 estreitada sem ator itemizado, causa NÃO VERIFICADA, impacto nulo aceito.
