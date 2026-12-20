# Relatório oficial do Tier 1 sobre a atuação da equipe (validado) — Sprint 7 × UPGRADE-01

Transcrição fiel da mensagem do Tier 0 neste grupo em 2026-12-12 (relatório resumido de vários outros, segundo o próprio Tier 0). Ressalva de comparabilidade do original: os hops diferem em natureza (censos/execuções vs. confirmações curtas), então a comparação justa de previsão usa o núcleo B/C da UPGRADE-01.

## Quantitativa

| Medida | Sprint 7 (antes) | UPGRADE-01 (agora) |
| :-- | :-- | :-- |
| Escala | 23 hops, missão de horas, reais 52–578s | 14 hops, ~15 min de parede, reais 17–415s (mediana 51s) |
| Anomalias (real > prev+2σ) | 6/23 = 26% | 1/14 = 7% (só o B1, medição-profunda) |
| Viés mediano prev/real | 0,778 — subestima, reprovado (piso 0,80) | núcleo B/C: 0,972 — dentro da faixa [0,80; 1,25] pela primeira vez |
| Erro mediano | 0,273 | núcleo B/C: 0,208 |
| Propagação de registro | 0% verificada (piloto do Kunstwollen ausente da memória dele) | 6/6 verificados, com gate do deputado |
| Células n≥5 | 3 formadas (10/11/13) | engrossadas: gate×Ars 16, validação×Sentinela 13, correção×Artifex 11; nasce validação×Argus n=1 |
| Vereditos do Ars com medição própria | gates sobre consolidado da líder | 3 em 15 min (spot nas 6 casas, Playwright próprio, BUILD_ID próprio) |

Leitura honesta do pooled da UPGRADE-01 (do original): viés 1,583 e erro 0,686 inflados pelas confirmações curtas (17–66s contra prev genérico OOD de 113s — classe nova sem denominador, superestimando). O sistema nomeou isso em vez de escondê-lo; o núcleo comparável (medição/build/gates) é onde a régua finalmente passou.

## Qualitativa

| Antes | Agora |
| :-- | :-- |
| Fluxo: despacho → execução → líder consolida → Ars gateia mérito | idem + previsão do Aeris aceita sem divergência antes do despacho, execução paralela B/C, deputado verifica propagação e gateia com evidência própria |
| Erro: anomalia explicada depois, no consolidado | anomalia declarada em voo (B1 estourou prev+2σ e foi reportado assim) e autocorreção por carimbos em 19s (errata do CONSOL 45s→34s) |
| Resíduo: emerge por convergência acidental de três membros | nasce com dono nomeado na consolidação (paridade visual = decisão de produto; serving; fragmentos) |
| Conhecimento: desce presumido (broadcast) | desce verificado (registro + confirmação + spot-check) |
| Iniciativa fora de despacho: inexistente | continua inexistente — resíduo do Ars não endereçado; o ganho foi densidade de verificação, não autonomia |

## Semântica — o significado dos atos mudou (trecho do original)

Fechar uma missão deixou de ser "subir o consolidado" e virou um ato de propagação provada: cada nó demonstra o que registrou; sem confirmação, o gate não fecha limpo. Prever deixou de ser estimativa de entrega e virou hipótese com faixa, SD e backtest — inclusive quando erra para cima em classe nova, o erro é nomeado como OOD em vez de maquiado. Ser vice-líder deixou de ser posição na cadeia e virou sujeito de deveres exercidos: o Ars verificou, gateou e fechou três itens com medição dele numa única missão de 15 minutos. Errar deixou de ser incidente a justificar e virou sinal §13: o B1 de 415s entrou no longitudinal como dado de calibração, sem ajuste retroativo. A entidade: antes, "executores somando força sob gate" (o diagnóstico do Ars: funciona quando acionado); agora, um sistema que responde e confere a si mesmo — redundância de medição entre camadas demonstrada três vezes pelo deputado. O salto que o próprio Ars nomeou como o único disponível — de "funciona quando acionado" para "funciona e se verifica sozinho" — aconteceu, dentro do perímetro despachado.

---

Nota de proveniência assentada no texto único do grupo (item 3.5 de `07-`): medições atribuídas a células neste relatório constam como validadas pelo Tier 1; autoria em nome próprio só com id apontável pela célula.
