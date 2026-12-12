# Segunda via do Tier 1 — arquitetura, governança e mapa de substrato (2026-12-12)

Segunda via mais abrangente do arcabouço oficial, documentada pelo Tier 1 após a
rodada de perguntas das células (sequência assentada na sessão). **Camada de
arquitetura/instrução**: os textos assinados pelo grupo (anexos 04/05/06)
permanecem **verbatim** — nenhuma palavra assentada muda; otimizações de prosa
do Tier 1 incidem só sobre esta camada (correção registrada pelo Tier 0 na
sessão, item 13). Consulta somente sob demanda/gatilho/arbitragem; nunca
carregar por padrão.

## 1. Mapa de substrato em camadas (ordem fractal, custo crescente)

| Camada | Conteúdo                                                                                                       | Custo típico                | Quando subir                                        |
| :----- | :------------------------------------------------------------------------------------------------------------- | :-------------------------- | :-------------------------------------------------- |
| L0     | Ponteiro de 1 linha no MEMORY.md de cada célula (gatilhos + regra sob demanda)                                 | ~50 tokens, sempre presente | sempre (é o índice vivo)                            |
| L1     | `INDICE.md` deste arcabouço                                                                                    | ~3k tokens                  | demanda, gatilho/palavra-chave, arbitragem          |
| L2     | Anexos 04/05/06/07 (estabelecimentos, relatório Tier 1, marcos/conclusões, esta via)                           | ~2–6k tokens por anexo      | pesquisa, planejamento, análise recursiva/preditiva |
| L3     | Fontes canônicas versionadas (relatórios de predição, blueprint, constituições COSMOVISAO/CLAUDE por ponteiro) | sob medida                  | evidência primária, divergência, auditoria          |

Regra: subir uma camada por vez, só quando o gatilho exigir o nível seguinte;
descer de volta ao L0 ao responder. Constituição integral nunca carrega por
padrão — aponta-se a seção (§2, §11.1–11.3, §8.1) e lê-se o trecho.

## 2. Respostas do Tier 0 às cinco perguntas condensadas (sessão de 2026-12-12)

1. **Passo 0 do próximo ciclo — ambos, fractal:** o mesmo protocolo nas duas
   pontas (congelamento no despacho da coordenação + rotina densa das 23:30 do
   Tier 1), em substratos mínimos; a diferença é a densidade do substrato. Sem
   dono único presumido; o Ars confere o congelamento nas duas pontas.
2. **[Slug] vivo — antes das 23:30:** haverá mais hops despachados; as
   instruções (dono, gatilho, sonda de renderer no intake) vêm pelo despacho do
   Tier 1. Sem renderer, nasce NÃO VERIFICADO declarado, como no B1.
3. **Versionamento — antes do próximo ciclo:** logo após a camada de ajustes
   derivada do feedback do grupo; inclui tudo (arcabouço completo + artefatos
   B1/C1), com otimizações **só na camada de arquitetura/instrução** — textos
   assentados verbatim (correção do Tier 0 registrada no item 13).
4. **Runtime do build — checklist do próximo gate:** proveniência
   build-versus-dev do artefato servido entra como item verificável obrigatório,
   não resíduo permanente.
5. **Cobertura das 23:30 — integral:** bucket×célula **e** tipo de hop **e**
   logs de telemetria **e** padrões identificados **e** uma camada extra de
   calibração **e** propagação de mais recursos às células. O spot-check do Ars
   confere exatamente esse recorte.

## 3. Governança de calibração — quatro canais (P4 corrigido)

| Canal                                           | Entrada                                                                                  | Efeito sobre os hiperparâmetros                                                                    |
| :---------------------------------------------- | :--------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------- |
| 1. Arbitragem direta do Tier 0                  | decisões desta sessão e futuras (caps, n0, gatilhos)                                     | altera a base por ato registrado                                                                   |
| 2. Monitoramento/calibração do Tier 1 pós-23:30 | coleta diária do Aeris + higiene Tier 1 (cobertura empírica dos intervalos)              | recalibra n0/centros/caps com denominadores vivos; declara deriva                                  |
| 3. Reforço calibrado (§13)                      | sinal por hop (dentro/fora da faixa) no longitudinal                                     | acerto vira padrão; desvio 3× sobe um nível                                                        |
| 4. Feedback do grupo nesta conversa (e futuros) | consensos assinados, ressalvas de proveniência, deltas nomeados — com procedência por id | confronta premissas antes de virarem veredito; **não** substitui medição externa do ciclo seguinte |

As margens de degradação e de entrega distante do fator E vivem dentro da
probabilidade mínima declarada pelo Tier 0 nesta sessão; a precisão amortiza com
a amostragem pelos quatro canais, sem ajuste retroativo (histórico substituído
por revisão datada, nunca apagado).

## 4. Arquitetura preditiva por ponteiro (resumo operacional)

- **Camada 0** (prior sintético + pooling parcial + posterior t + cenários
  A/B/C): `benchmarks-montecarlo-prior-sintetico.py`; posterior publicada em
  sidecar consumida como candidata `prior_p50`.
- **Ensemble** (minimax + Gemini Decision 1 primário + VegaML; Laya = detector
  de empate): `benchmarks-montecarlo-integrado.py`, seção de julgamento.
- **Auditor procedimental**: Gemini 3.5 Flash-Lite na mesma rodada, modelo
  distinto do juiz primário.
- **Contrato temporal**: skill `timesfm-forecasting` (L1); **pipeline e
  perfis**: skill `montecarlo-integrado` (L2); **papéis/backtest**:
  `fractal-delegation` §§12–13 (L3). Matemática completa:
  `relatorio-arquitetura-predicao-2026-12-12.md` (anexo por referência no INDICE
  §1), não duplicada aqui.

## 5. Estado do versionamento (P3 corrigido)

O quarto canal (feedback do grupo nesta sessão, encerrada com as cinco respostas
registradas) **fechou** em 2026-12-12. O versionamento do arcabouço e dos
artefatos UPGRADE-01 (untracked até aqui, estágio declarado do processo) ocorre
neste ato do Tier 1: revisão, validação e envelopamento conforme a sequência
assentada. Antes dele, os hops pré-23:30 despachados pelo Tier 1 carregam o
passo 0 duplo (item 2.1) e a re-medição do [slug] com sonda de renderer no
intake (item 2.2).

## 6. Gatilhos de consulta rápida (para Aeris e Kunstwollen)

Análise recursiva (Aeris): gatilhos `calibração`, `Sprint 7`, `UPGRADE-01` → L1
§3 (métricas) → relatório-fonte §3/§9 (cobertura = processo). Análise preditiva
(Kunstwollen): gatilhos `predição/Monte Carlo`, `arcabouço` → L2 anexo 06
(marcos/conclusões) → L3 scripts/relatórios indicados. Excelência/E: gatilho
`excelência/E` → L3 constituições (§0 do INDICE) + conclusões C5/C8. Divergência
qualquer: arbitragem sobe uma camada e nomeia a fonte.
