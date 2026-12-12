# Errata v2.1 — pareamento derivado do dataset retroativo (2026-12-12)

Dataset derivado `benchmarks-v2-1-2026-12-12.jsonl`, gerado por derivação
auditável a partir do dataset congelado `benchmarks-v2-2026-12-10.jsonl` (**não
editado**; hashes de fonte por linha preservados). Nenhum campo foi inventado:
`parede_s` só foi preenchido onde despacho e reply têm carimbos explícitos nas
fontes primárias.

## Método

- Farol (12 pares): pares despacho→reply da tabela de Marcos de
  `aeris-benchmarks-2026-12-08.md`, com
  `parede_s = created_at(reply) − created_at(dispatch)` do dataset v1
  (`aeris-benchmarks-2026-12-08.jsonl`), em segundos.
- Biblioteca (3 pares): intervalos com relógios explícitos da tabela "ETA real x
  estimado" de `biblioteca-correcao-run.md` (diferença entre os carimbos inicial
  e final publicados).
- Linhas tocadas: `parede_s` preenchido, `unknown_motivos.parede` removido,
  `metodo` marcado como
  `retroativo-v2.1-pareamento-derivado (errata 2026-12-12)` e `atualizado_em`
  atualizado. `recuperabilidade_f1` e `fonte_hash` permanecem os do F1 original
  — a recuperabilidade de origem não é reescrita; o que muda é só o campo
  derivado.
- `ood` recomputado por célula (classe × executor, regra `n_parede < 5` do v2):
  **zero flips** — nenhuma célula cruza o limiar com os 15 pares recuperados.

## Pares aplicados (15)

| reply (`hop_ref`)  | despacho                | parede_s | fonte                                                   |
| :----------------- | :---------------------- | -------: | :------------------------------------------------------ |
| `msg_f70037aa2a95` | `msg_cc965ef926f9`      |       27 | Farol P1 (v1)                                           |
| `msg_9e24a29be208` | `msg_7aca7f08feab`      |       56 | Farol F1 (v1)                                           |
| `msg_e0d82f9b5520` | `msg_ec8d822844e9`      |       74 | Farol catálogo inicial (v1)                             |
| `msg_d7722e332be2` | `msg_9cc65cc10dce`      |       93 | Farol F2 (v1)                                           |
| `msg_0df912b560c7` | `msg_b3805c6280f0`      |       29 | Farol F3 gate (v1)                                      |
| `msg_bd6c0ed1e43e` | `msg_d1f7b7f98aac`      |       62 | Farol medição SAIR (v1)                                 |
| `msg_76b54078fd77` | `msg_f47a73b5c8c0`      |      107 | Farol guarda Tier1→Aeris (v1)                           |
| `msg_dd59f13e8725` | `msg_becc2731f4c0`      |      100 | Farol F4 (v1)                                           |
| `msg_17491b90ea0f` | `msg_82470e2783f8`      |       68 | Farol confirmação→reply Aeris (v1)                      |
| `msg_efbe7461932e` | `msg_9ab252325f9f`      |      177 | Farol F5 (v1)                                           |
| `msg_7e87c2b6a95b` | `msg_9e156fda541e`      |       60 | Farol catálogo duplicado (v1; anomalia nomeada mantida) |
| `msg_4450058f1c6b` | `msg_c997393792ea`      |      102 | Farol F6 veredito (v1)                                  |
| `msg_ff96725bd87c` | H2b (20:01:31→20:04:13) |      162 | Biblioteca (run md)                                     |
| `msg_ea85cb5d04c1` | H3b (20:04:48→20:06:17) |       89 | Biblioteca (run md)                                     |
| `msg_d4739751e093` | H4 (20:09:56→20:12:09)  |      133 | Biblioteca (run md)                                     |

## Não derivados (permanecem null, com motivo)

- Biblioteca H1 (`msg_d57e7071c52f`) e H3 (`msg_881c63c75dca`): replies ausentes
  do dataset v2 e sem linha inequívoca para ancorar a derivação — não se deriva
  por proximidade.
- Biblioteca H2: total desde o despacho **não verificado** na fonte (sem carimbo
  de recebimento) — só o intervalo repro→reply foi medido, o que não é
  `parede_s`.
- Biblioteca H3+B4: intervalo composto (5m26s) mistura bloco original e correção
  B4 sem carimbos por salto; o bloco original (3m53s) não tem relógios
  inicial/final nomeados por reply — não derivado.
- Checkpoints, interinos Virtus→Tier1 e demais hops sem par despacho/reply
  explícito: permanecem null com `unknown_motivos.parede` original.

## Cobertura

- Parede conhecida: **11/86 (12,8%) → 26/86 (30,2%)**; por missão: Farol
  0→12/29, Biblioteca 0→3/45, Sprint2/3 inalterados (11/12).
- Validador oficial (`benchmarks-v2-validator.ps1`) sobre o v2.1: **0
  violações** (V1–V5), identidade fila+execução N/A nas 86 (sem `t_start` no
  retroativo, como no v2).
- O dataset v2.1 **não** retroalimenta o backtest do estimador v1: as células do
  estimador são classes da taxonomia v1 (Sprint2/3), já completas; os pares
  recuperados são hops `cru:*` de telemetria de processo.
