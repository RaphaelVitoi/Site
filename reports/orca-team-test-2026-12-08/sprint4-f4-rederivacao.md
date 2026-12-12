# S4-F4 Re-derivação independente — Sprint 4 dataset retroativo (Sentinela)

- Dispatch: ctx_e3368b9b9d34 · Task: task_083c96506b9a · Run: run_b0ad2fb5b40d ·
  Brief fetchedAt 2026-12-10T10:03:10.997Z
- Método travado (critérios F0 da Sentinela): amostra sistemática determinística
  sobre hops com parede conhecida ordenados por id; tamanho max(5, teto(20% do
  universo)) = 5 sobre universo parede = 11 do F2; índices floor(i*11/5) para
  i=0..4.
- Universo parede (11 ids ordenados lexicograficamente): task_3973ab84e549,
  task_4e029a9f816a, task_599c37351a5e, task_6242a19b34ec, task_74de860dfa5b,
  task_77c530e7e26d, task_90557f957144, task_cc9d8824d99a, task_c713bcf61ddd,
  task_d5ee7244a820, task_d78af2687a49.
- AMOSTRA CONGELADA antes do recálculo (índices 0, 2, 4, 6, 8):
  task_3973ab84e549, task_599c37351a5e, task_74de860dfa5b, task_90557f957144,
  task_c713bcf61ddd.
- Recálculo a partir dos carimbos das FONTES via dispatch-show --json de cada
  dispatch amostrado nesta sessão (não dos números do F2). Limiares: DIVERGENTE
  se qualquer parede recomputada diferir >1s da dataset, >5% das linhas
  amostradas divergirem em carimbo ou citação, qualquer flip unknown/conhecido
  na amostra, ou qualquer hash de fonte divergir do F1.

## Recálculo por hop amostrado (dispatch → completed_at do dispatch-show; F2 arredonda ao inteiro)

| hop (task)        | dispatch         | dispatched_at (fonte) | completed_at (fonte)     | parede recomputada | parede_s F2 |  delta |
| ----------------- | ---------------- | --------------------- | ------------------------ | -----------------: | ----------: | -----: |
| task_3973ab84e549 | ctx_05037006bc04 | 2026-12-09 00:27:39   | 2026-12-09T00:28:42.750Z |        63.75s → 64 |          64 |  0.25s |
| task_599c37351a5e | ctx_bd2a71fe2a6d | 2026-12-09 00:09:19   | 2026-12-09T00:09:56.297Z |       37.297s → 37 |          37 | 0.297s |
| task_74de860dfa5b | ctx_036f11e7b13a | 2026-12-09 00:26:02   | 2026-12-09T00:27:01.419Z |       59.419s → 59 |          59 | 0.419s |
| task_90557f957144 | ctx_a9d45ccac932 | 2026-12-08 23:49:56   | 2026-12-08T23:50:47.754Z |       51.754s → 52 |          52 | 0.246s |
| task_c713bcf61ddd | ctx_f358ff4f4246 | 2026-12-09 00:16:50   | 2026-12-09T00:17:50.259Z |       60.259s → 60 |          60 | 0.259s |

- Divergências de parede >1s: 0 de 5. Flips unknown/conhecido na amostra: 0.
  Citações divergentes na amostra: 0 (dispatch_ids e task_ids dos dispatch-shows
  batem com as linhas do F2; fila/execução null com motivo carimbo-ausente
  correto porque dispatch-show não expõe started_at).
- Carimbos sem offset tratados como UTC conforme declarado no F2, consistente
  com completed_at em Z nas mesmas linhas.

## Hashes das fontes vs F1 (Get-FileHash SHA256 nesta sessão)

9 de 9 arquivos conferem exatamente com os hashes completos do F1 (linhas 13-21
do inventário): farol-jsonl 93C156BD..., farol-md A3A13116...,
bib-aeris-home-jsonl CB59A877..., bib-correcao-run 7FD464D0..., bib-dimensoes
62D20DB8..., board 77AA2106..., fechamento E00861DD..., design-estimador
2CDF44FF..., sprint2-t10-comparison CB4D50B1... (prefixos de 8 hex; valores
completos idênticos aos registrados).

## Células, cobertura e OOD conferidos (insumo F5)

- Universo do F1 confere: recuperado=0, parede=11, parcial=75, soma=86; dataset
  F2 com 86 linhas (Farol 29, Biblioteca 45, Sprint2 5, Sprint3 7) e parede
  conhecida 11/86 = 12.8%.
- Tabela de abertura v0 do F2: todas as 32 células classe x executor marcadas
  OOD sim com n_parede<5 e nenhum valor pontual publicado, o que confere com as
  contagens (maior n_parede por célula = 3 em gate/validacao).
- Flag mecânica do F2 confere: recuperabilidade 12.8% <70% reprova para tabela
  v0; células com n_total>=5 e >20% parede unknown listadas são
  cru:Virtus->Tier1 (14, 0 conhecidas), cru:Aeris->Tier1 (5, 0),
  cru:Tier1->Aeris (5, 0) e cru:Virtus->Sentinela (5, 0).
- eta_executor preenchido somente nas 8 linhas declaradas no MD do F2, todas com
  eta_executor_fonte citado (msg_d4739751e093 ou msg_4ccff08dcdff),
  prev_aeris_s=null e compromisso_virtus_s=null em todas as 86 linhas pela
  leitura integral do MD e das linhas amostradas do jsonl.

## Anomalias e residuais nomeados

1. Texto do motivo de parede invertido nas linhas parede-null lidas (jsonl
   linhas 1-38 e linha 79): o texto diz "apenas dispatch presente" onde o F1 tem
   dispatch AUSENTE e reply presente, e vice-versa, sistematicamente nas missões
   Farol/Biblioteca e na probe T14; código carimbo-ausente e os nulls estão
   corretos, o efeito é só textual de direção, sem valor numérico afetado, e
   está FORA da amostra de parede desta re-derivação.
2. Hashes de registro run_36 (435561eb...) e run_a1d (be5fb94d...) do F1 são de
   JSON canônico da task-list no freeze, cujo método de canonização não está
   especificado no inventário além do rótulo e cujos runs evoluíram desde o
   freeze; não reproduzidos nesta sessão e declarados NÃO VERIFICADOS, sem
   divergência numérica alegada.
3. Nenhuma fonte expõe started_at (confirmado nos 5 dispatch-shows amostrados),
   logo fila_s/execucao_s null em 100% das linhas é estruturalmente correto e
   não divergência.

## O que NÃO conferi (complemento explícito para o spot F5 do Ars)

- Os outros 6 hops com parede conhecida fora da amostra: task_4e029a9f816a,
  task_6242a19b34ec, task_77c530e7e26d, task_cc9d8824d99a, task_d5ee7244a820,
  task_d78af2687a49.
- As 75 linhas parede-null quanto aos valores (não há valor a recomputar);
  apenas a anomalia textual de direção do motivo acima foi observada nas linhas
  lidas para montar o universo.
- eta_executor_s das 8 linhas preenchidas quanto ao conteúdo literal das
  mensagens-fonte (existência das citações conferida na estrutura; transcrição
  não re-lida linha a linha).
- Os 2 hashes de registro citados no residual 2. Interseção declarada para o F5:
  minha lista amostrada acima; qualquer re-medição do Ars sobre esses 5 ids deve
  ser declarada como sobreposição.

## Veredito

CONFERE com divergências residuais contadas: 0 divergências de parede >1s, 0
flips e 0 citações divergentes na amostra de 5; 9/9 hashes de arquivo idênticos;
anomalia textual de motivo (residual 1) e 2 hashes de registro não reproduzidos
(residual 2) nomeados sem efeito numérico.
