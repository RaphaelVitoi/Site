# Operação Farol — catálogo final (Aeris)

- Run: `run_bbf114af4bce`
- Fonte: `orca orchestration inbox --run run_bbf114af4bce --full --json --limit 100` e inbox global (hops diretos ao terminal do Tier 1 / ao Aeris fora do filtro por Run), por id.
- Método de tamanho: `chars = len(body.rstrip())` por id.
- Âmbito: **29 hops, seq 175–203**, da ordem Tier1 ao reply do veredito final do Ars (`msg_4450058f1c6b`). O despacho deste catálogo final (`msg_fd0ab3b618e8`, seq 204, 2026-12-08T15:16:03Z) é o limite do snapshot e não entra na contagem.
- Convenção ETA (ack seq 177): sigma = ETA/2; anomalia se real > ETA+2sigma = 2xETA. ETAs: P1 2min, F1 3min, F2 8min, F3 8min, F4 10min, F5 5min, F6 5min, F7 8min (total sequencial ~49min).

## Marcos

1. **Ordem Tier 1 da Operação Farol** — `msg_801b3d657240` (seq 175): Parte 1 vinculação do Aeris + Parte 2 auditoria frontend somente-leitura gateada.
2. **Vinculação do Aeris** — despacho `msg_cc965ef926f9` (seq 176) -> reply `msg_f70037aa2a95` (seq 178): charter transversal confirmado + append exato no MEMORY.md.
3. **Ack de Virtus ao Tier 1 com ETAs por salto** — `msg_4ccff08dcdff` (seq 177), interino na thread da ordem; interinos seguintes em seq 181, 192 e 202.
4. **Baseline Argus (F1)** — despacho `msg_7aca7f08feab` (seq 179) -> reply `msg_9e24a29be208` (seq 182): 6/6 portas, watchdog Ready/0 (NumberOfMissedRuns 1), HEADs porcelain 0/0.
5. **Catálogo inicial do Aeris** — despacho `msg_ec8d822844e9` (seq 180) -> reply `msg_e0d82f9b5520` (seq 184), snapshot então de 5 hops enumerados.
6. **Auditoria Sentinela (F2)** — `msg_9cc65cc10dce` (seq 183) -> `msg_d7722e332be2` (seq 185): [FA1]–[FA8] 8/8 PASS nos critérios prescritos.
7. **Gate prévio do Ars (F3)** — `msg_b3805c6280f0` (seq 186) -> `msg_0df912b560c7` (seq 187): **APROVO COM A CONDIÇÃO ALTERNATIVA** (diff-zero só se SAIR não se confirmar visível a anônimo).
8. **SAIR confirmado visível a anônimo** — medição `msg_d1f7b7f98aac` (seq 188) -> `msg_bd6c0ed1e43e` (seq 190): [SA1]–[SA3] PASS, único BUTTON de texto exato SAIR em HEADER#site-header, display block / visibility visible / opacity 1, 33,2x15,6 intersectando a viewport, checkVisibility() true.
9. **Correção mínima do Artifex (F4)** — despacho `msg_becc2731f4c0` (seq 191) -> reply `msg_dd59f13e8725` (seq 194): somente `frontend/src/components/ui/layout/HeaderAuthAction.tsx`, **1 insertion / 1 deletion** (`if (session)` -> `if (session && status === 'authenticated')`, linha 21); eslint exit 0; typecheck não rodado; autenticado em runtime NÃO VERIFICADO.
10. **Revalidação isolada da Sentinela (F5)** — `msg_9ab252325f9f` (seq 195) -> `msg_efbe7461932e` (seq 198): [RV1] contexto isolado anônimo com sessão null e **`exactSairCountWholeDoc=0`**; [RV2]–[RV9] **8/8 PASS** limpas nos critérios; [RV10] git somente com a condição como correção.
11. **Despacho duplicado de catálogo (anomalia nomeada, sem apagar histórico)** — `msg_9e156fda541e` (seq 199, Virtus->Aeris, corpo idêntico de 1672 chars ao catálogo inicial seq 180) -> reply do Aeris `msg_7e87c2b6a95b` (seq 200). Virtus registra em seq 202: "um erro meu de despacho... o envio destinado ao Ars saiu para bot:Aeris com o corpo do catálogo inicial... Esse despacho duplicado fica SUPERSEDED".
12. **Veredito final do Ars (F6)** — despacho `msg_c997393792ea` (seq 201) -> reply `msg_4450058f1c6b` (seq 203): **E = 1,3269** — P_eff = 1 (P = 1,0, ramo P<=1), eta_SNR = 41/43 = 0,9534883721 (S=41, R=2, A_ns=0), A = 0,7833 (subitens 0,85 / 0,65 / 0,85), I_Etica = 1; conta completa registrada no artefato `farol-run.md`. Re-medições próprias do Ars registradas no corpo: diff do HeaderAuthAction confere com [RV10]; listener :3000 PID 20816 node.exe confere com [FB2]/[FB3]; probe /login 200, Length 68254, título confere com [FA2]/[RV3].
13. **Canal de guarda Tier1<->Aeris (transversal à missão)** — seq 189 (aviso), 193 (reply do Aeris), 196 (confirmação do Tier 1), 197 (reply do Aeris): provado nos dois sentidos durante a Farol.

## Hops

| seq | id | direcao | created_at (UTC) | chars | erro |
|---:|---|---|---|---:|---|
| 175 | msg_801b3d657240 | Tier1->run | 2026-12-08T14:58:15Z | 2769 | null |
| 176 | msg_cc965ef926f9 | Virtus->Aeris | 2026-12-08T14:58:45Z | 2370 | null |
| 177 | msg_4ccff08dcdff | Virtus->Tier1 | 2026-12-08T14:58:54Z | 1390 | null |
| 178 | msg_f70037aa2a95 | Aeris->run | 2026-12-08T14:59:12Z | 1696 | null |
| 179 | msg_7aca7f08feab | Virtus->Argus | 2026-12-08T14:59:40Z | 1183 | null |
| 180 | msg_ec8d822844e9 | Virtus->Aeris | 2026-12-08T14:59:54Z | 1672 | null |
| 181 | msg_e0b0794e3b93 | Virtus->Tier1 | 2026-12-08T15:00:04Z | 824 | null |
| 182 | msg_9e24a29be208 | Argus->run | 2026-12-08T15:00:36Z | 2683 | permission.rejected / Permission denied: shell |
| 183 | msg_9cc65cc10dce | Virtus->Sentinela | 2026-12-08T15:00:55Z | 1954 | null |
| 184 | msg_e0d82f9b5520 | Aeris->run | 2026-12-08T15:01:08Z | 1886 | null |
| 185 | msg_d7722e332be2 | Sentinela->run | 2026-12-08T15:02:28Z | 4492 | null |
| 186 | msg_b3805c6280f0 | Virtus->Ars | 2026-12-08T15:03:15Z | 2898 | null |
| 187 | msg_0df912b560c7 | Ars->run | 2026-12-08T15:03:44Z | 3690 | null |
| 188 | msg_d1f7b7f98aac | Virtus->Sentinela | 2026-12-08T15:04:02Z | 1509 | null |
| 189 | msg_f47a73b5c8c0 | Tier1->Aeris | 2026-12-08T15:04:21Z | 916 | null |
| 190 | msg_bd6c0ed1e43e | Sentinela->run | 2026-12-08T15:05:04Z | 2850 | null |
| 191 | msg_becc2731f4c0 | Virtus->Artifex | 2026-12-08T15:05:28Z | 1933 | null |
| 192 | msg_50284449efed | Virtus->Tier1 | 2026-12-08T15:05:36Z | 754 | null |
| 193 | msg_76b54078fd77 | Aeris->Tier1 | 2026-12-08T15:06:08Z | 1843 | null |
| 194 | msg_dd59f13e8725 | Artifex->run | 2026-12-08T15:07:08Z | 1392 | null |
| 195 | msg_9ab252325f9f | Virtus->Sentinela | 2026-12-08T15:07:30Z | 1926 | null |
| 196 | msg_82470e2783f8 | Tier1->Aeris | 2026-12-08T15:08:56Z | 511 | null |
| 197 | msg_17491b90ea0f | Aeris->Tier1 | 2026-12-08T15:10:04Z | 1799 | null |
| 198 | msg_efbe7461932e | Sentinela->run | 2026-12-08T15:10:27Z | 6135 | 7 FAILED net::ERR_ABORTED (primeira rodada RV2; remedição limpa failedCount 0) |
| 199 | msg_9e156fda541e | Virtus->Aeris | 2026-12-08T15:10:58Z | 1672 | despacho duplicado: envio destinado ao Ars saiu para bot:Aeris com corpo do catálogo inicial |
| 200 | msg_7e87c2b6a95b | Aeris->run | 2026-12-08T15:11:58Z | 2301 | null |
| 201 | msg_c997393792ea | Virtus->Ars | 2026-12-08T15:13:29Z | 2287 | null |
| 202 | msg_fd7c45cf0caf | Virtus->Tier1 | 2026-12-08T15:13:42Z | 930 | null |
| 203 | msg_4450058f1c6b | Ars->run | 2026-12-08T15:15:11Z | 7467 | null |

## Tempos (despacho -> reply) vs ETAs declarados

| salto | despacho -> reply | real | ETA | anomalia se |
|---|---|---:|---:|---:|
| P1 vinculação Aeris | seq176 14:58:45Z -> seq178 14:59:12Z | 27s | 2min | >4min |
| F1 Argus baseline | seq179 14:59:40Z -> seq182 15:00:36Z | 56s | 3min | >6min |
| F2 Sentinela auditoria | seq183 15:00:55Z -> seq185 15:02:28Z | 93s | 8min | >16min |
| F3 Virtus plano + Ars gate | seq186 15:03:15Z -> seq187 15:03:44Z | 29s (segmento desde seq185 = 76s) | 8min | >16min |
| medição SAIR (condição do gate) | seq188 15:04:02Z -> seq190 15:05:04Z | 62s | — (sem ETA próprio no despacho) | — |
| F4 Artifex correção | seq191 15:05:28Z -> seq194 15:07:08Z | 100s | 10min | >20min |
| F5 Sentinela revalidação | seq195 15:07:30Z -> seq198 15:10:27Z | 177s | 5min | >10min |
| F6 Ars veredito final | seq201 15:13:29Z -> seq203 15:15:11Z | 102s | 5min | >10min |
| catálogos Aeris (sem ETA próprio) | seq180->184 = 74s; seq199 (duplicado) -> seq200 = 60s | 74s / 60s | — (F7 = catálogo final, seq204 em diante) | — |

Nenhum salto com reply excedeu o ETA, portanto nenhum excedeu ETA+2sigma. A cadeia seq175->seq203 cobre 16min56s de relógio (14:58:15Z–15:15:11Z), com o interlúdio do duplicado seq199–200 entre a revalidação (seq198) e o despacho correto ao Ars (seq201).

## Anomalias e padrões nomeados

- **Despacho duplicado (anomalia nomeada, erro exato reconhecido por Virtus em seq 202)**: "o envio destinado ao Ars saiu para bot:Aeris com o corpo do catálogo inicial (msg_9e156fda541e, reincidindo no escopo inicial; reply dele msg_7e87c2b6a95b já consta no Run). Esse despacho duplicado fica SUPERSEDED". Histórico mantido: seq199/200 entram no catálogo como salto duplicado, sem apagar nem recontar como despacho ao Ars. Seq 202 também nomeia um duplicado de outra missão entregue na transição (mail do Ars sobre Espelho II, E=1,3577, já consolidado — nenhuma ação refeita), fora da contagem Farol.
- **`permission.rejected` (registros no ciclo)**: menção condicional no despacho seq179 ("registre erro exato permission.rejected se ocorrer"); **ocorrência** em seq182 [FB2] — `permission.rejected / Permission denied: shell` no Get-NetTCPConnection individual da porta 9222, recuperado no mesmo hop via `netstat -ano`; **segunda registração substantiva** em seq187, quando o Ars o cita como "Erro exato já registrado na baseline... não re-medido por mim". Não há segunda ocorrência nova nos corpos seq175–203 (busca textual por `permission.rejected`); menções em seq184/193/197/200 são ecos dos replies de catálogo/guarda do Aeris.
- **Artefato de sequência em seq198**: primeira rodada de RV2 com 7 FAILED `net::ERR_ABORTED` (session/providers/favicon.svg) ao abortar a aba inicial ao navegar; remedição limpa em contexto isolado nascido em / a supersede com failedCount 0. Mesmo corpo: contexto padrão com sessão autenticada preexistente (bodyLength 127) descartado como prova anônima; prova anônima isolada com exactSairCount=0.
- **Recipients/threading**: despachos diretos ao handle individual (Aeris, Argus, Sentinela, Ars, Artifex); replies para `run:run_bbf114af4bce` com thread_id do pedido na maioria. Padrões distintos: interinos de Virtus ao terminal do Tier 1 (seq 177, 181, 192, 202) e canal de guarda Aeris<->Tier1 (seq 189, 193, 196, 197) constam no inbox global, não no filtro `--run`; despacho/veredito final (seq 201/203) carregam thread_id = `msg_0df912b560c7` (reply do gate), agrupando F6 na thread do gate.
- **Repetições/dedupes**: corpo do catálogo inicial repetido com o mesmo tamanho (1672 chars) em seq180 e seq199; auditoria/revalidação repetem as 8 combinações com os mesmos critérios (FA e RV), com a rodada abortada de RV2 descartada e substituída; contexto padrão autenticado de RV1 reaproveitado pelo Ars apenas como evidência limitada de renderização autenticada, sem login/clique.
- **Resíduos nomeados no veredito (seq203), registrados sem juízo**: autenticado exercitado por login/clique não verificado; typecheck não rodado; overflow interno, console não-erro, interações, acessibilidade completa, rotas/viewports fora das 8 e SAIR anônimo runtime fora de /login não verificados; watchdog [FB6] com NumberOfMissedRuns=1 não re-medido pelo Ars nesta etapa.

## Arquivos desta coleta (finais)

- `memory/benchmarks-2026-12-08.md` (este resumo final)
- `memory/benchmarks-2026-12-08.jsonl` (29 linhas, 1 por hop seq 175–203: id, direcao, created_at, chars, erro)
