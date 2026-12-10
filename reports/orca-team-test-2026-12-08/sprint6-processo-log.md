# Processo Sprint 6 — envelope log (acompanhamento do Tier 1)

- Missão: `task-sprint6-observabilidade-prospectiva-calibracao-2026-12-10.md`
  (observabilidade prospectiva + calibração viva do estimador).
- Coordenação: Virtus (despacha hops). Gate: Ars. Estimador: Aeris (template
  prospectivo R2 ativo; `t_start` null declarado até fonte não-null).
- Canal: mailbox `term_a59e0b88-bff7-44ef-8076-46506719886b`. Vigia orientada a
  evento (status por marco da Virtus é o timer primário; zero polling).

## Fases

| Fase                                   | Dono                   | Estado   | Evidência (ids)    |
| :------------------------------------- | :--------------------- | :------- | :----------------- |
| F0 envelope Virtus (coordenação)       | Tinsel → Virtus        | enviado  | `msg_64970994db36` |
| F0 envelope Ars (moldura + gates)      | Tinsel → Ars           | enviado  | `msg_e0ddf0fe5023` |
| F0 moldura Sprint 6                    | Ars/Virtus             | pendente |                    |
| F0 critérios de aceite                 | Sentinela (via Virtus) | pendente |                    |
| F1 Censo de schemas e resolução        | Argus+Artifex (Virtus) | pendente |                    |
| F2 Coletor de pareamento               | Aeris (via Virtus)     | pendente |                    |
| F3 Reprodutibilidade de ambiente       | Artifex+Sentinela      | pendente |                    |
| F4 Backtest vivo do estimador v1.1     | Aeris/Virtus/Ars       | pendente |                    |
| F5 Pacote de calibração do ecossistema | Virtus → Ars (gate)    | pendente |                    |

## Checkpoints

- _(registros do acompanhamento serão anexados aqui)
