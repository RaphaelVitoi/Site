# Benchmarks v2 retroativo — Sprint 4 (backfill F2, Aeris)

- Gerado por backfill auditavel a partir do inventario F1 aprovado
  (`s4-f1-inventario-2026-12-10.md`, freeze 2026-12-10T06:58:33-03:00, hashes
  das fontes no relatorio F1). Arquivos de 2026-12-08 NAO foram editados.
- Schema v2 (design estimador-consultor sec.5) + campos extras declarados:
  `dispatch_id`, `task_id`, `msg_id`, `eta_executor_fonte`,
  `recuperabilidade_f1`, `fonte_hash`, `unknown_motivos`. `hop_ref` = msg id
  integral (Farol/Biblioteca); nas linhas Sprint = task_id (o F1 nao traz msg id
  integral das tasks, so snippets truncados no result).
- Regras aplicadas por linha (zero campo inventado):
  - `fila_s`/`execucao_s` = null em TODAS as linhas (nenhuma fonte expoe
    started_at; F1: recuperado=0). Identidade fila+execucao=parede (tol <=1s)
    declarada e nao aplicavel sem os 3 carimbos.
  - `parede_s` so nas linhas com dispatch+reply na propria linha do F1
    (classe-recuperabilidade `parede`, 11 linhas Sprint); delta em segundos
    arredondado ao inteiro mais proximo. Demais linhas: null com
    `unknown_motivos.parede` (codigo carimbo-ausente; par nao montado nesta
    linha).
  - Errata 2026-12-10 (Tier 1): o texto `unknown_motivos.parede.motivo` das 75
    linhas parede-null invertia sistematicamente a direcao dispatch/reply face
    ao inventario F1; corrigido por derivacao linha a linha do F1 (75/75
    conferidos pos-correcao, codigos/nulls inalterados, sem efeito numerico).
    Detectado pela re-derivacao F4 e exigido como errata no veredito F5 do Ars;
    validador re-executado apos a correcao.
  - `prev_aeris_s`/`compromisso_virtus_s`/`faixa_s` = null em todas as linhas
    retroativas (simetria; `previsto_antes=false`, `fallback_usado=false`,
    `motivo_divergencia=""`, `metodo="retroativo-sem-previsao (backfill F2)"`).
  - `eta_executor_s` so com valor literal transcrito + `eta_executor_fonte` (msg
    id do ack/checkpoint); ausente/faixa-sem-pontual = null com
    `unknown_motivos.eta_executor`. Linhas com eta preenchido:
    - `msg_d4739751e093` (Biblioteca, executor Ars): eta_executor_s=1500 (fonte
      msg_d4739751e093)
    - `msg_0df912b560c7` (Farol, executor Ars): eta_executor_s=480 (fonte
      msg_4ccff08dcdff)
    - `msg_4450058f1c6b` (Farol, executor Ars): eta_executor_s=300 (fonte
      msg_4ccff08dcdff)
    - `msg_9e24a29be208` (Farol, executor Argus): eta_executor_s=180 (fonte
      msg_4ccff08dcdff)
    - `msg_d7722e332be2` (Farol, executor Sentinela): eta_executor_s=480 (fonte
      msg_4ccff08dcdff)
    - `msg_dd59f13e8725` (Farol, executor Artifex): eta_executor_s=600 (fonte
      msg_4ccff08dcdff)
    - `msg_efbe7461932e` (Farol, executor Sentinela): eta_executor_s=300 (fonte
      msg_4ccff08dcdff)
    - `msg_f70037aa2a95` (Farol, executor Aeris): eta_executor_s=120 (fonte
      msg_4ccff08dcdff)
  - `servidor`: quente nas linhas das missoes Farol/Biblioteca/Sprints (servidor
    medido presente nas fontes de origem); desconhecido no probe T14 (so
    task-create, sem servidor). Carimbos de registro sem offset tratados como
    UTC (consistente com os corpos lidos).
  - `bloqueia`/`desbloqueia`: [] em todas as linhas nesta passada (deps do
    task-list nao importadas aqui; ficam para reconciliacao T10).
    `arquivos_declarados`: [] (F1 nao traz arquivos por linha). `janela_ate`:
    null (retroativo expirado). `anomalia`: false (sem prev, sem teste
    previsto+2sigma aplicavel).
  - `ood` por celula (classe x executor) apos o agrupamento: true se n_parede<5
    (sem valor pontual publicado); contagem OOD = linhas em celulas OOD
    declarada na tabela de abertura.

## Contagens

- Linhas: 86 (Farol 29, Biblioteca 45, Sprint2 5, Sprint3 7)
- Recuperabilidade (F1): parcial=75, parede=11
- Parede conhecida: 11/86 = 12.8%

## Tabela de abertura v0 (por celula classe x executor)

| classe                | executor            | n_total | n_parede | cobertura | mediana_s (so n_parede>=5) | faixa_s (so n_parede>=8: [p25,p75]; 5-7: [med/2,medx2]) | OOD |
| --------------------- | ------------------- | ------: | -------: | --------: | -------------------------- | ------------------------------------------------------- | --- |
| cru:Virtus->Tier1     | Virtus              |      14 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Aeris->Tier1      | Aeris               |       5 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Tier1->Aeris      | Tier1               |       5 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Virtus->Sentinela | Virtus              |       5 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Sentinela->Virtus | Sentinela           |       4 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Aeris->run        | Aeris               |       3 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Artifex->Tier1    | Artifex             |       3 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Sentinela->run    | Sentinela           |       3 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Virtus->Aeris     | Virtus              |       3 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Virtus->Ars       | Virtus              |       3 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| gate                  | Ars                 |       3 |        3 |    100.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| validacao             | Sentinela           |       3 |        3 |    100.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| correcao-disjunta     | Artifex             |       2 |        2 |    100.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Argus->Tier1      | Argus               |       2 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Ars->Virtus       | Ars                 |       2 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Ars->run          | Ars                 |       2 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Artifex->Virtus   | Artifex             |       2 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Sentinela->Tier1  | Sentinela           |       2 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Tier1->Argus      | Tier1               |       2 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Tier1->Artifex    | Tier1               |       2 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Tier1->Sentinela  | Tier1               |       2 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Tier1->Virtus     | Tier1               |       2 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Virtus->Artifex   | Virtus              |       2 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| inventario            | Argus               |       2 |        2 |    100.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Argus->run        | Argus               |       1 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Ars->Tier1        | Ars                 |       1 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Artifex->run      | Artifex             |       1 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Tier1->Ars        | Tier1               |       1 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Tier1->run        | Tier1               |       1 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| cru:Virtus->Argus     | Virtus              |       1 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| telemetria            | structworker        |       1 |        1 |    100.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |
| validacao             | coordinator-creator |       1 |        0 |      0.0% | — (n_parede<5)             | — OOD sem valor pontual                                 | sim |

## Flag de reprovacao mecanica (limiares do Ars, F0)

- Recuperabilidade total (parede conhecida/total) = 12.8% (<70%): REPROVA
- Celulas n_total>=5 com >20% parede_s unknown (reprovam):
  cru:Aeris->Tier1/Aeris; cru:Tier1->Aeris/Tier1; cru:Virtus->Sentinela/Virtus;
  cru:Virtus->Tier1/Virtus
- **FLAG: REPROVADA-MECANICA** — o v0 sustenta apenas o mapa de cobertura acima;
  nenhum valor pontual de celula n_parede<5 e publicado, e a recuperabilidade de
  12,8% nao sustenta estimador ate backfill com pareamento dispatch+reply por
  thread (fora do escopo zero-invencao desta passada).

Gerado em 2026-12-10T10:01:30Z pelo backfill F2 (Aeris). Sem commit/push.
