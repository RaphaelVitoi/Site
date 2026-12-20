# Backtest consolidado do estimador — Sprints 5+6 (11 hops previstos)

- Autor: Tinsel Alpha Free (Tier 1b), 2026-12-10 — pacote de calibração
  continuada submetido ao gate do Ars (régua `msg_409e26f8a587`).
- Base: hops **vivos** com previsão pré-dispatch registrada (retroativo S4 não
  fundido, por regra). Fontes: status de dispatch/fechamento da Virtus no
  mailbox do Tier 1 (ids por hop na tabela) e `sprint5/6-processo-log.md`.
- Método: mediana de célula (classe×executor) se n≥5 no histórico; senão classe;
  senão global OOD — estimador v1 (design §5) + fatores v1.1 declarados por hop
  quando aplicáveis. Compromisso da Virtus **não** entra nas métricas do
  estimador (medido à parte no veredito F5-S6).

## Tabela (previsto × compromisso × real)

| Hop   | Célula                    | Aeris prev (faixa, σ) | Virtus         | Real   | Erro abs. rel. | OOD no dispatch |
| :---- | :------------------------ | :-------------------- | :------------- | :----- | :------------- | :-------------- |
| S5-F1 | inventario×Argus          | 176 [88,352] σ88      | 176 aceito     | 102s   | 0,725          | célula          |
| S5-F2 | consolidação×Aeris        | 137 [98,200] σ75      | 180 divergente | 113s   | 0,212          | sim             |
| S5-F3 | validação×Artifex         | 93 [47,186] σ47       | 140 divergente | 153s   | 0,392          | célula          |
| S5-F4 | validação×Sentinela       | 93 [47,186] σ47       | 93 aceito      | 83s    | 0,120          | não             |
| S5-F5 | gate×Ars                  | 64 [32,128] σ32       | 100 divergente | 56s    | 0,143          | não             |
| S5-F6 | drill (nova)              | 180 [90,360] σ90      | 180 aceito     | 60s    | 2,000          | sim             |
| S6-F1 | inventario×Argus          | 93 [47,185] σ47       | 93 aceito      | 218s   | 0,619          | não             |
| S6-F2 | consolidação×Aeris        | 137 [98,200] σ75      | 137 aceito     | 234s   | 0,415          | sim             |
| S6-F3 | reprodutibilidade×Artifex | 240 [120,900] σ150    | 240 aceito     | 1.846s | 0,870          | sim             |
| S6-F4 | consolidação×Aeris        | 89 [45,178] σ45       | 89 aceito      | 73s    | 0,219          | não             |
| S6-F5 | gate×Ars                  | 64 [32,128] σ32       | 64 aceito      | 97s    | 0,340          | não             |

## Métricas vs régua (`msg_409e26f8a587`)

| Item                                | Medido (n=11, denominadores explícitos)                   | Limiar       | Estado            |
| :---------------------------------- | :-------------------------------------------------------- | :----------- | :---------------- |
| Cobertura (prev antes do dispatch)  | 11/11                                                     | ≥90% não-OOD | PASS              |
| Fallback / bloqueado pelo estimador | 0/11 · 0                                                  | ≤20% · zero  | PASS              |
| Viés mediano prev/real              | **1,120**                                                 | [0,80–1,25]  | PASS              |
| Erro absoluto relativo mediano      | **0,392**                                                 | ≤0,50        | PASS              |
| Dentro da faixa                     | 7/11 = 63,6%                                              | [35%–80%]    | PASS              |
| Anomalia (real > prev+2σ)           | 2/11 = 18,2%                                              | ≤15%         | **FAIL**          |
| OOD no dispatch                     | 6/11 = 54,5%                                              | ≤25%         | **FAIL**          |
| Por célula (n≥5 alegada)            | nenhuma célula com n≥5 hops (máx. consolidação×Aeris n=3) | n≥5          | **NÃO AVALIÁVEL** |

As duas anomalias são exatamente os hops-estrutura que os fatores v1.1 miram:
S6-F1 dual-executor (real 218 > 187) e S6-F3 aceite repetitivo (1.846 > 480).
Contrafactuais **pós-hoc, ilustrativos — não são evidência**: com fator dual
≥1,6× a previsão S6-F1 seria 149s σ75 (prev+2σ=299 ≥ 218, sem anomalia); com
fator tentativas ×5 a S6-F3 seria 1.200s σ750 (prev+2σ=2.700 ≥ 1.846, sem
anomalia). Os fatores valem prospectivamente a partir da calibração v1.1; o
backtest que os julga é o das próximas missões.

## Discrepâncias de transcrição resolvidas por records (esta consolidação)

- **Run real da Sprint 6:** `run_7d4f2e28b308` (criado 22:36:15Z, gen 1) — os
  status da Virtus repetiram o id/mutation da Sprint 5
  (`run_0807ed12c04b`/`e7cd82cb`) por transcrição entre sprints.
- **Compromisso do F5-S6:** o dispatch registrou **aceito 64s sem divergir**
  (timer 32–128s, `msg_ca0e0f87998f`); o “100” da tabela de fechamento é o
  compromisso do F5-S5 transcrito. Vale o registro do dispatch.
- **Fila/execução do F1-S6:** o coletor (F2) reportou 21s/164s somando 185s, mas
  dispatch→completed medido é **218s** (22:38:12→22:41:50Z, correção da própria
  Virtus). Parede 218s prevalece; o par fila/exec do F1-S6 fica **disputado**
  (provável pareamento de reply intermediário) até re-derivação dos records —
  não usado como evidência de fila/execução neste pacote.
- **Geração extra do drill da S4 (gen4):** records atuais estreitam a janela a
  10:10:03→10:10:05Z (`updated_at` do run congelado em 10:10:05Z, geração final
  4), sem itemização de ator por geração no `run-show` — causa segue NÃO
  VERIFICADA, impacto nulo confirmado.

## Pedido ao gate

Veredito do Ars por item sobre: (1) precisão do estimador **não aprovada** com
estes denominadores (anomalia 18,2% e OOD 54,5% fora da régua; células n<5 não
avaliáveis) — confirmando/reformulando; (2) fatores v1.1 seguem provisórios até
≥3 hops dual e ≥3 hops de aceite repetitivo com denominadores que sustentem; (3)
nenhuma escrita adicional em charter além do já formalizado na S5 sem backtest
vivo dentro dos limiares + ordem expressa do Tier 0. Total prospectivo ≥10 já
atingido (11); o que falta é célula e limiar, não volume bruto.
