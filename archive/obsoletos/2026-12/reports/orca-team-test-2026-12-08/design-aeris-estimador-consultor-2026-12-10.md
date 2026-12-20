# Design — Aeris estimador-consultor (ETA por histórico medido)

- Autor: Tinsel Alpha Free (Tier 1b, `opencode`) — dono da ponte, por atribuição
  do Tier 0 na reunião de feedback com a Virtus (2026-12-10).
- Direção: Tier 0 (transferir ETAs ao Aeris como transversal + consultor, com
  canal direto ao Tier 1). Guardrails da Virtus aceitos integralmente (ver §2).
- Estado: **v1.6** — v1.4 submetido a Virtus e Ars em 2026-12-10 (ambos
  responderam; ver §Entrega). Pilotos executados: Sprint 4 (retroativo reprovado
  por observabilidade; estimador vivo exercido em 6 hops) e Sprint 5
  (prospectivo: precisão **não aprovada** no F5 — circuito sim, calibração não;
  veredito do Ars em `sprint5-processo-log.md`). Calibração v1.1 do estimador
  (§§4–5) incorporada pós-Sprint 5. **Formalização executada em 2026-12-10**: as
  duas condições do §6 do pacote F5 cumpridas (veredito favorável do Ars por
  item, `msg_594ad6e76df4` via `msg_67304c2ef15a`; ordem expressa do Tier 0
  nesta data) — texto de estimador-consultor escrito no §12 de
  `fractal-delegation` e vice-liderança na regra 7 do T20, com as frases do Ars
  incorporadas.
- O texto T20 (v2) segue rascunho com gate próprio; este design, até a
  formalização acima, não era alteração de skill — a partir dela, é a fonte do
  texto escrito nos dois pontos.

## 1. Problema medido

Estimativa nominal por escopo erra 3–10× nos dois sentidos (Sprints 2–3 da
equipe: 45±15min para ~4min reais; 25±10 para 2m42–4m19; Virtus H1 7±2min). Na
Operação Farol, nenhum salto excedeu ETA+2σ (saltos de 27s a 177s contra ETAs de
2–10min — `aeris-benchmarks-2026-12-08.md`, 29 hops seq 175–203). Maior fila
entre hops da Biblioteca: 192s (68% da fila) = consolidação de pacote pela
própria coordinator. Estimativa é estatística sobre histórico; hoje quem tem o
histórico (Aeris) não estima, e quem estima (executor/coordinator) não tem a
série completa.

## 2. Decisão

O Aeris acumula a função de **estimador-consultor** sobre o papel transversal
que já tem (modelo aditivo, T20 regra 7; ritual 23:30, `fractal-delegation`
§12):

- **O número é do Aeris; o compromisso continua do executor/coordinator.**
  Previsão publicada _antes_ do dispatch (chave dupla, append-only); desvio
  publicado _depois_. Quem aceita o prazo é a Virtus ao despachar.
- **Fora do ciclo decisório**: consulta, não despacho nem gate. Não bloqueia
  entrega; se não responder no timer do salto (§11 do fractal: ETA−σ … ETA+2σ),
  a Virtus usa a estimativa caseira como fallback e registra o fallback —
  ninguém espera o Aeris.
- **Rota de status, não de atribuição**: o Aeris publica a janela ("quem está
  ocupado, com o quê, até quando, em quais arquivos declarados", com carimbo de
  frescor e TTL). Ele não designa trabalho lateral para ninguém.
- **Vice-liderança do Ars (aditivo)**: canal direto Virtus↔Ars, sem
  intermediação pelos filtros piramidais, para consulta decisória sob demanda e
  failover temporário de coordenação (§2.1). Em operação normal os membros
  continuam retornando à Virtus — o canal é líder↔líder, não um segundo relay da
  equipe nem transferência permanente de liderança.

### 2.1 Aditivo — Ars vice-líder: consulta direta e failover

- **Consulta decisória**: a Virtus pode consultar o Ars **antes** de decidir
  (decomposição, risco, contestação de prazo), fora do pacote de gate e sem
  cerimônia. É opcional e assíncrona: sem resposta no timer do salto (§11 do
  fractal), a Virtus decide e registra que decidiu sem a consulta. Parecer de
  consulta é registrado rotulado **CONSULTA** (não-veredito), com data, tema e
  ids da pergunta/resposta; **não é veredito de gate**. Se o tema voltar ao
  gate, o veredito abre declarando a consulta prévia (ids, data, tema, e se a
  decisão final divergiu do parecer ou o manteve) — e declaração sozinha não
  basta contra ancoragem: o veredito exige **re-medição independente** (spots
  próprios do Ars) sobre o tema. A independência do gate se preserva por
  transparência + re-medição, não por afastamento.
- **Failover**: diante de travamento/indisponibilidade **medidos** da Virtus
  (sem reply além de ETA+2σ no timer do fractal, terminal inalcançável, ou
  declaração dela), o Ars assume distribuição e consolidação
  **temporariamente**: notifica o Tier 1 direto no ato (registro, não pedido de
  permissão — a pirâmide não pode depender da líder que travou). A evidência do
  stall é registrada **antes/junto** da transferência (último reply dela +
  carimbo do ETA+2σ esperado computado de registro, ou sonda de terminal
  inalcançável, ou declaração dela por id) — transferência auditável, nunca
  tomada silenciosa. Um só coordenador por vez: o Ars faz `run-use` a partir da
  própria sessão viva com snapshot `run-show --full` antes/depois guardado
  (`consumer_generation` é a prova da transferência; `coordinator_handle` segue
  null, limitação conhecida do runtime), e os retornos da equipe vão a ele **só
  durante** o failover. Recuperação tem sinal objetivo: reply dela na thread do
  run **ou** `run-use` dela aceito (geração+1) — qualquer um encerra o failover,
  e o Ars consolida o período como acting-coordinator no checkpoint de devolução
  (estado entregue a ela). Decisões do período registradas como
  `acting-coordinator: Ars`.
- **Limites**: o gate do Ars segue bloqueante e independente inclusive sobre
  decisões tomadas sob failover dele — mas só sob três condições conjuntas: (i)
  declaração no cabeçalho do veredito listando as decisões `acting-coordinator`
  sob revisão; (ii) **validação independente da Sentinela antes do veredito**
  (padrão DAG vigente) — sem ela, o Ars não gateia o que distribuiu sob
  failover; (iii) contestação sustentada sobre decisão dele sob failover sobe ao
  Tier 1/Tier 0, em vez de ser resolvida por ele sozinho. Failover não é
  co-liderança: expira no checkpoint ou na recuperação da Virtus, o que ocorrer
  primeiro.

## 3. Papéis

| Agente          | Neste design                                                                                                                                                                                                                                                                                             |
| :-------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Aeris           | Prevê (mediana por classe×executor + faixa + método + n), publica tabela e janela de status, mantém dataset, sinaliza padrão/risco/alternativa mitigadora. Não despacha, não bloqueia, não edita código/skill, não commita.                                                                              |
| Virtus          | Aceita ou contesta o compromisso com evidência medida do salto; arbitra contestação do executor; aprova trabalho lateral (target lock mútuo); mantém pacotes ao Ars em fatias por lote (regra dela, já em execução).                                                                                     |
| Executor        | Executa; pode contestar a previsão **com medição do próprio salto análogo**, antes do dispatch. Sem medição, não há contestação.                                                                                                                                                                         |
| Ars             | Publica a régua escrita do gate **antes** do piloto (padrão T5/B2-H4 que já funcionou); spot-check por conta própria sobre amostra do backtest; veredito pós-piloto sobre formalizar ou não; canal direto com a Virtus como consultor decisório sob demanda e failover temporário de coordenação (§2.1). |
| Sentinela       | Inalterada (critérios de aceite de missão, como hoje).                                                                                                                                                                                                                                                   |
| Tier 1 (Tinsel) | Dono deste design e da ponte; higieniza as memórias às 23:30 sobre a coletânea do Aeris (ritual existente); reporta desvio sistemático ao Tier 0.                                                                                                                                                        |
| Tier 0          | Direção, veto e arbitragem constitucional (não atravessa os nós abaixo dele).                                                                                                                                                                                                                            |

## 4. Fluxo

1. **Abertura de sessão/missão**: tabela pré-computada do Aeris por
   classe×executor (mediana, faixa, n, idade do dado). Consulta síncrona só para
   classe nova ou sem cobertura — o resto não consome turno do Aeris.
2. **Por salto**: pergunta concreta → previsão registrada com método e incerteza
   → Virtus fixa o compromisso (pode divergir, com motivo curto registrado) →
   dispatch.
3. **Durante**: se o desvio real sair da faixa, o Aeris recalibra e publica a
   revisão como registro novo (o anterior não é editado); alerta de travamento
   segue o gatilho de guarda já vigente (§12 do fractal), direto ao Tier 1. A
   coordinator confere o dispatch-show nos marcos ETA e ETA+2σ do compromisso e
   nomeia a anomalia **no cruzamento** (progress_note passivo não acorda o
   coordinator — dever explícito dela, medido na Sprint 5 F3); o status por
   marco ao Tier 1 é o timer primário do acompanhamento (vigia orientada a
   evento, sem polling).
4. **Fechamento do salto**: linha declarado×real entra no dataset append-only;
   anomalia nomeada se real > previsto + 2σ (σ definido em §5).

## 5. Estimador v1 e schema de benchmark

Estimador (publicado por salto, sem caixa-preta):

- Base: mediana de `parede_s` por (classe × executor) se n ≥ 5; senão mediana da
  classe; senão mediana global com flag **OOD** (fora de distribuição).
- Faixa: [p25, p75] se n ≥ 8; senão [mediana/2, mediana×2].
- σ = máx(0,30 × mediana, (p75−p25)/1,349) quando disponível; com n < 8, σ =
  mediana/2.
- **σ por tipo de hop (2026-12-12, medido sobre 34 hops S5–S7):** hop de
  **medição profunda** (censo integral/dinâmico, duplicatas profundas,
  revalidação com invocação de projeto) usa **σ = mediana** com n < 8 — sob
  mediana/2, a probabilidade Monte Carlo de anomalia nesse bucket é 38% contra o
  teto de 15% da régua; com σ = mediana o limiar prev+2σ sobe para a vizinhança
  do p85 empírico. Hop de **operação** (gate, validação, correção curta) mantém
  σ = mediana/2 (P(anomalia) MC = 8,8%, regime são). Hop de execução com custo
  de medição embutido classifica-se como medição profunda para efeito de σ.
  Outliers Tukey são nomeados e mantidos nas simulações — nunca deletados do
  histórico.
- Classe nova/OOD: previsão sai com faixa larga declarada e flag — nunca
  extrapola a mediana de outra classe em silêncio. (Risco nomeado: o histórico
  nasce de saltos curtos com servidor quente; build frio e integração T18 estão
  fora dele.)
- Servidor quente/frio é dimensão do backtest, não ruído: hop frio não compõe
  célula quente em silêncio — ou célula própria, ou OOD (condição do Ars, §7).
- **Fator dual-executor (calibração Sprint 5, provisório n=1):** hop com mais de
  um executor (lead + co-executor) multiplica a mediana da célula por **≥1,6×**,
  com o termo de coordenação nomeado no `metodo` (evidência: Sprint 5 F1 —
  célula de executor único 83s, real dual 185s; nem o compromisso divergente de
  130s cobriu). Fator é piso até n≥3 dual, nunca teto silencioso.
- **Fator tentativas em aceite repetitivo:** hop cujo aceite exige N execuções
  integrais/consecutivas prevê **total = piso × tentativas declaradas** (mínimo
  exigido + margem de repetição nomeada no `metodo`), nunca o piso de uma
  execução (evidência: Sprint 5 F3 — piso 240s, real 1.846s com 5 integrais
  medidas até as 2 consecutivas verdes).

Schema v2 (JSONL diário, estende o atual `id/direcao/created_at/chars/erro`):

```json
{
  "hop_ref": "msg_reply_id",
  "run_id": "...",
  "missao": "...",
  "classe": "validacao",
  "executor": "Sentinela",
  "servidor": "quente|frio|desconhecido",
  "fila_s": 0,
  "execucao_s": 0,
  "parede_s": 0,
  "prev_aeris_s": 0,
  "faixa_s": [0, 0],
  "metodo": "classexexecutor n=.. mediana",
  "eta_executor_s": null,
  "compromisso_virtus_s": 0,
  "motivo_divergencia": "",
  "fallback_usado": false,
  "ood": false,
  "previsto_antes": true,
  "anomalia": false,
  "arquivos_declarados": [],
  "bloqueia": [],
  "desbloqueia": [],
  "janela_ate": "<ISO>",
  "atualizado_em": "<ISO>"
}
```

**Isomorfismo retro↔prospectivo (2026-12-12):** `msg_id` = `ids.reply_msg_id` (=
`hop_ref` quando reply); `task_id`/`dispatch_id` = `ids.task_id`/
`ids.dispatch_id`; `recuperabilidade_f1` = mapa de `recuperabilidade`
(3carimbos→parede); `t_dispatch/t_start/t_reply` prospectivos são os carimbos
que o retroativo não tem (→ `fila_s`/`execucao_s` null declarados lá);
`fonte_hash` prospectivo (sha256 truncado de task+dispatch) ↔ `hashfonte`
retroativo (hash da fonte F1) — mesmo papel de âncora de proveniência, formato
distinto declarado. Buckets canônicos de tratamento: **tipo de hop**
(operação/execução/medição-profunda) × célula classe×executor — toda análise
nova reporta os dois eixos.

`fila_s` e `execucao_s` separados: sem isso a calibração mistura espera de
coordinator com trabalho do executor (foi o erro de 192s da Biblioteca).
`motivo_divergencia` é obrigatório quando o compromisso difere da previsão — sem
ele não há arbitragem auditável (condição do Ars). `fallback_usado=true` implica
`previsto_antes=false` no salto coberto (ajuste da Virtus): a cobertura do
backtest sai do campo, não de inferência.

Taxonomia de classes v1: `inventario`, `correcao-disjunta`, `validacao`, `gate`,
`consolidacao`, `telemetria`, `integracao`. Classe fora da lista = OOD por
definição até o Aeris propor inclusão ao Tier 1.

## 6. Janela de status e trabalho lateral

A janela publicada carrega
`quem/classe/arquivos_declarados/bloqueia/desbloqueia/ate/atualizado_em`
(`bloqueia/desbloqueia` = dependências declaradas do salto; o incidente do ator
concorrente na Biblioteca nasceu de escrita sem hop dono publicado). TTL =
limite superior da faixa prevista; expirada, vale como **desconhecido** e não
autoriza lateral. Só metadados operacionais — nunca conteúdo do trabalho em
curso.

Trabalho lateral na janela de ETA exige **todas** as condições: somente-leitura
**ou** arquivos disjuntos declarados dos dois lados; aprovação do coordinator da
cadeia (Virtus); janela dentro do TTL; nenhuma dependência com o salto em curso;
nunca sobre superfície de integração/commit sem ordem do Tier 0. Ocupação
lateral é registrada (quem, em quê, início/fim) no mesmo dataset.

## 7. Backtest e régua do Ars

Semanal durante o piloto (no digest das 23:30), mensal após formalização.
Métricas por classe×executor (e quente/frio separados, §5): cobertura, viés
mediano previsto/real, erro absoluto relativo mediano, % dentro da faixa, taxa
de anomalia, taxa de fallback. Limiares — **régua publicada pelo Ars em
2026-12-10** (`msg_409e26f8a587`, incorporada aqui):

- Cobertura ≥ 90% dos hops não-OOD com previsão registrada **antes** do
  dispatch; OOD ≤ 25% dos hops do piloto; 100% dos saltos sem previsão com flag
  OOD + motivo.
- Viés mediano previsto/real global ∈ [0,80, 1,25]; por célula n ≥ 5 ∈ [0,67,
  1,50] (o compromisso da Virtus é medido à parte e não contamina o viés do
  estimador).
- Erro absoluto relativo mediano global ≤ 0,50; por célula n ≥ 5 ≤ 0,75.
- Real dentro da faixa registrada ∈ [35%, 80%]; anomalia ≤ 15%, com 100% das
  anomalias de causa nomeada; fallback ≤ 20% e **zero** hop bloqueado esperando
  o Aeris; zero colisão de escrita lateral.
- Spot-check do Ars: máx(5, ⌈20% dos hops⌉) estratificados — ≥ 1 por célula n ≥
  5, todas as anomalias e todos os OOD incluídos — re-medidos dos carimbos do
  mailbox/run (fila×execução separados em ≥ 2 hops com fila > 0); divergência de
  carimbo > 5s ou classe trocada reprova o item.
- Qualquer limiar falho sem causa nomeada aceita = **reprovado para formalizar**
  (o piloto se repete recalibrando).

### Calibração medida 2026-12-12 (pós-backtests S5/S6) — sem fator global

- Backtest consolidado S5+S6 (11 hops vivos, recomputado pelo Ars em
  2026-12-10): viés mediano prev/real **1,120 PASS**, erro absoluto mediano
  0,392 PASS, dentro-da-faixa 63,6% PASS; anomalia 18,2% FAIL (2/11: S6-F1
  dual-executor 218 > 187; S6-F3 aceite repetitivo 1.846 > 540) e OOD 54,5% FAIL
  (células todas n<5, máx. consolidação×Aeris n=3).
- **Decisão: nenhum fator global.** O viés pooled já está dentro da faixa
  [0,80–1,25]; um fator ~2× derivado só da Sprint 6 isolada (viés 0,503 em n=3,
  dominado pelo hop-estrutura S6-F3) levaria o pooled a ~2,24 — FAIL.
  Subestimação localizada se trata com os fatores estruturais de §5
  (dual-executor ≥1,6×; tentativas ×N), aplicados prospectivamente com o
  critério de saída do veredito do Ars de 2026-12-10: ≥3 hops dual e ≥3 de
  aceite repetitivo; subconjunto ≥3 prospectivos com o fator declarado no método
  antes do dispatch, viés mediano do subconjunto em [0,80–1,25] e zero anomalia
  prev+2σ dentro dele.
- Precisão segue **NÃO APROVADA** para formalização até células n≥5 com limiares
  vivos; até lá a previsão sai como estimativa global/OOD com flag, nunca como
  mediana de célula sem n.
- Cobertura retroativa ampliada por derivação auditável (errata v2.1,
  2026-12-12): parede conhecida 11/86 → 26/86 (30,2%) pareando despacho→reply do
  Farol (v1) e dos saltos H2b/H3b/H4 da Biblioteca; dataset v2 congelado não
  editado. As células do estimador (taxonomia §5) não ganham n com isso — os
  pares recuperados são hops `cru:*`.

## 8. Piloto

- Escopo: a próxima missão completa sob gate da Virtus com múltiplos saltos.
  Micro-tarefa de um hop está fora (cerimônia sem dado).
- Sequência acordada: régua do Ars (publicada, §7) → Virtus nomeia a candidata →
  piloto. Candidata nomeada pela Virtus em 2026-12-10: a missão completa do
  plano da Sprint 4 que o Ars publica ao fechar a Sprint 3 (`msg_dd61549e66d2`).
- Critérios de saída: os limiares da régua (§7) + tabela declarado×real
  publicada no consolidado da missão + veredito do Ars aprovando ou reprovando a
  formalização.
- Rollout restante: (1) Aeris fixa o schema v2 e recalcula a tabela retroativa
  (Farol + Biblioteca) a partir dos logs existentes, como dataset novo com
  proveniência — registros antigos não são editados (despacho dele é da Virtus,
  na cadeia dela); (2) piloto; (3) backtest + veredito do Ars; (4) só com
  veredito favorável, o Tier 0 pode ordenar a escrita em charter
  (`fractal-delegation` §12 / T20 regra 7).

## 9. Riscos residuais

| Risco                                                          | Mitigação neste design                                                                     |
| :------------------------------------------------------------- | :----------------------------------------------------------------------------------------- |
| Estimador vira nova fila (o gargalo da Virtus, com outro nome) | Tabela na abertura; síncrono só p/ classe nova; fallback caseiro sem bloqueio              |
| Deriva sem feedback                                            | Chave dupla append-only + backtest semanal no piloto                                       |
| Subestimar tarefa fora da distribuição (build frio, T18)       | Flag OOD + faixa larga; quente/frio separados; classe nova nunca herda mediana em silêncio |
| Status velho autoriza lateral colidente                        | TTL; expirado = desconhecido; deps `bloqueia/desbloqueia` declaradas                       |
| Aeris mede a própria coordenadora                              | Dataset imutável + spot-check do Ars + canal direto ao Tier 1 já vigente                   |

## 10. Fora de escopo

Pirâmide e gate do Ars (inalterados); integração T18 e qualquer commit (este
design não autoriza commit nem integração; correção registrada em §Entrega);
texto T20 e seu gate próprio (confirmado trilha separada pelo Ars); automação
das 23:30 existente (só ganha a seção de backtest); canal direto Aeris↔Tier 1
(mantido como está).

## Referências primárias

- `reports/orca-team-test-2026-12-08/aeris-benchmarks-2026-12-08.md` (+
  `.jsonl`) — método e tempos Farol.
- `.agents/skills/fractal-delegation/SKILL.md` §§11–13 — timer de mailbox,
  ritual 23:30, reforço calibrado.
- `reports/orca-team-test-2026-12-08/marionetista-t20-skeleton-draft.md` regras
  6–7 — pipeline-3 e modelo aditivo.
- Memória do Aeris (`~/.orca/bots/aeris/MEMORY.md`) — charter transversal, fora
  do ciclo decisório, gatilho de guarda.
- Reunião de feedback Tier 0↔Virtus, 2026-12-10 (logs no chat do Tier 0) —
  relatório da equipe, auto-avaliação e guardrails aceitos em §2.

## Entrega (2026-12-10, Tinsel → líderes)

- Canal: `orca orchestration send --type question` para `bot:Virtus` e
  `bot:Ars`, remetente `term_a59e0b88-bff7-44ef-8076-46506719886b` (terminal
  `TINSEL-DESIGN-AERIS` criado no workspace Site para este envio; mailbox das
  respostas).
- Virtus: envio `msg_d8ebdad6ecfe` → resposta `msg_dd61549e66d2`
  (2026-12-10T09:11:25Z): **ACEITO** com dois ajustes de schema —
  `fallback_usado` (§5) e `bloqueia/desbloqueia` na janela (§6) — incorporados
  nesta v1.1. Sequência régua→nomeação confirmada; candidata = missão completa
  da Sprint 4 (plano do Ars ao fechar a Sprint 3). Nada despachado por ela.
- Ars: envio `msg_31d77ef13215` → resposta `msg_409e26f8a587`
  (2026-12-10T09:11:48Z): **APROVADO COM CONDIÇÕES** — (a) `motivo_divergencia`
  no schema (incorporado, §5); (b) quente/frio separados no backtest
  (incorporado, §§5/7); formulas aceitas como v1 declarada. Régua pré-piloto
  publicada e incorporada em §7. T20 confirmado trilha separada.
- Verificação pós-envio: ambos os chats iniciaram turno (`state=working`); a
  Virtus leu o design integral e re-mediu as premissas de §10 (HEAD `558a1829`,
  porcelain = somente este design untracked) antes de responder.
- Próximo passo (dono: Virtus, na cadeia dela): plano da Sprint 4 do Ars pousa →
  ela nomeia a candidata → então o passo (1) do §8 (Aeris fixa schema v2 +
  tabela retroativa) sob despacho dela. Respostas futuras a este design chegam
  ao mailbox do remetente acima
  (`orca orchestration inbox --terminal <handle>`).
- Correção de registro (2026-12-10, Tier 0 direto ao Tinsel): o Tier 0 **não deu
  ordem de commit** e não se manifestou sobre os commits que limparam a árvore.
  A afirmação "ordem de commit executada" (§10 da v1.1, originada na resposta da
  Virtus `msg_dd61549e66d2` e ecoada pelo Tinsel) está **retirada**: o fato
  medido é apenas o estado (árvore limpa exceto este design); a
  proveniência/autorização daqueles commits não foi verificada. Decisão do Tier
  1 (Tinsel), registrada: este design **não é commitado neste passo** — a regra
  de commit do Tinsel exige demanda explícita do Tier 0, declaradamente
  inexistente; o artefato permanece untracked no disco com os recibos acima, e a
  reavaliação cabe ao Tier 1 na nomeação do piloto. As decisões abaixo da linha
  constitucional (sequência régua→nomeação→piloto, incorporações de §5–§7, dono
  do despacho ao Aeris) são do nó Tier 1/Virtus; não sobem ao vértice.
- Aditivo §2.1 (2026-12-10, direção do Tier 0): envio Virtus `msg_6d606b7f57d7`
  → resposta `msg_5faec75d22fd` (09:22:09Z): **ACEITO** com ajustes de precisão
  — sinal objetivo de recuperação (reply no run ou `run-use` geração+1 dela),
  evidência do stall registrada antes da transferência, declaração de consulta
  citando ids — incorporados. Envio Ars `msg_fcff89f9f37d` → resposta
  `msg_aad6f47737c3` (09:22:24Z): **APROVADO COM CONDIÇÕES** — consulta rotulada
  CONSULTA + declaração com re-medição independente obrigatória; snapshot
  `run-show --full` antes/depois como prova da transferência; gate sobre o
  próprio failover só com declaração-cabeçalho + validação prévia da Sentinela,
  e contestação sustentada sobe ao Tier 1/Tier 0 — incorporados na v1.4.
  Operabilidade do vínculo confirmada dos dois lados por medição
  (`consumer_fenced` geração 2 → `run-use` geração 3 na S3; conclusões em voo
  preservadas na mailbox do run). `coordinator_handle` null segue limitação
  conhecida, auditada por contador de geração + notificações com ids.
- Comunicação institucional à equipe (2026-12-10): texto curto da nova formação
  enviado por `orchestration send --type question` do mesmo remetente a
  `bot:Virtus` (`msg_b45dce497502`), `bot:Ars` (`msg_a9ed8b390498`), `bot:Argus`
  (`msg_31c055debf11`), `bot:Artifex` (`msg_0d7afc49b3d0`), `bot:Sentinela`
  (`msg_ff48fd76ecf8`), `bot:Aeris` (`msg_2c0ddf7754ee`). **Acusações 6/6** no
  mailbox do remetente: Virtus `msg_93e3810595e8`, Ars `msg_69f9e7972446`, Argus
  `msg_c3d879713b97`, Artifex `msg_4799bf499270`, Sentinela `msg_5068fcf10c35`,
  Aeris `msg_5b1917734c76` — cada membro registrando a pirâmide como via normal,
  o Aeris como estimador-consultor fora do ciclo decisório e a vice-liderança do
  Ars (consulta direta + failover temporário) nos termos do §2.1.

## Avaliação atualizada (Tinsel, 2026-12-10) — síntese, conclusão e impacto predito

### O que mudou desde a avaliação inicial desta ponte

- Condições de Virtus e Ars aceitas integralmente e incorporadas como texto
  normativo (v1.1 → v1.4): chave dupla com motivo de divergência, fallback
  explícito, janela com deps/TTL, quente/frio separados, régua numérica
  pré-piloto do Ars.
- Correção de fronteira registrada: o Tier 0 não deu ordem de commit alguma
  (declaração direta dele); a afirmação anterior foi retirada; decisões abaixo
  da linha constitucional são do nó Tier 1/Virtus; o commit deste design foi
  retido por decisão minha, registrada.
- Formação completada e tornada consciente pela equipe inteira: aditivo de
  vice-liderança do Ars (§2.1) + comunicação institucional com acusações 6/6.

### Conclusão (síntese)

A atualização não troca quem executa nem quem gateia; separa três funções que
estavam fundidas e por isso erravam juntas: **prever** (Aeris, dono do
histórico), **comprometer** (Virtus, dona do prazo) e **verificar**
(Ars/Sentinela, independentes — agora com canal de consulta declarado e failover
regulado). O erro de ETA deixa de ser atributo de quem estima no escuro e vira
estatística auditável sobre série append-only; o ponto único da líder ganha
redundância regulada sem virar co-liderança; a fronteira Tier 0/Tier 1 fica
limpa (direção e veto acima, decisão no nó competente abaixo). É a mesma
pirâmide com os três gargalos medidos — estimativa sem dado, consolidação
serial, líder sem reserva — tratados por desenho, não por vigilância.

### Análise preditiva de impacto

Baseline medido (pré-atualização): erro nominal 3–10×; nenhum salto da Farol
dentro do ETA (folga desperdiçada em planejamento); fila entre hops = 16,7% do
relógio na Biblioteca, com 68% dela numa única consolidação; zero redundância
declarada da líder.

Curto prazo (piloto na missão da Sprint 4):

- Maioria dos saltos em células n < 5 → faixa larga e OOD frequentes; o primeiro
  backtest mede mais a disciplina (cobertura pré-dispatch ≥ 90%) que a
  matemática do estimador. Predição falsificável: os limiares sob maior tensão
  serão fallback ≤ 20% e OOD ≤ 25%; se romperem, a causa provável é consulta
  síncrona fora da tabela de abertura.
- O failover provavelmente **não** ativa no piloto (exige stall medido) e
  seguirá não-exercitado. Predição: a primeira ativação real pagará fricção de
  `run-use`/snapshot. Mitigação barata, a propor à Virtus no fechamento da
  Sprint 3: um drill simulado de failover antes da formalização.

Médio prazo (2–3 missões com dataset append-only):

- Viés mediano global converge para a banda da régua [0,80–1,25] nas classes
  quentes recorrentes; o erro nominal de 3–10× é substituído por erro mediano ≤
  0,50 nas células n ≥ 5. Classes frias/integração seguem OOD até gerar dado
  próprio — a subestimativa residual fica concentrada e declarada aí, em vez de
  silenciosa em todo o plano.
- Com fila×execução separados, o gargalo de consolidação fica visível por salto.
  Predição: a participação da fila no relógio cai à medida que pacotes em fatias
  e janela de status operarem; indicador de acompanhamento = mediana de
  `fila_s/parede_s` por missão (sem limiar na régua v1).
- Trabalho lateral: o critério zero-colisão + TTL tende a suprimir o uso no
  início (aversão correta); a ocupação de idle cresce só depois que a janela
  provar frescor em 1–2 missões.

Riscos preditos (com sinal precoce):

- Estimador virar fila → sinal: fallback sobe e cobertura cai juntas; correção =
  tabela de abertura obrigatória, nunca esperar o Aeris.
- Ancoragem em consulta decisória → sinal: vereditos pós-consulta sem spots
  divergentes; correção já desenhada (declaração + re-medição), auditada pelo
  spot-check do backtest.
- Manutenção da janela/deps virar custo invisível do Aeris no ritual 23:30 →
  sinal: `atualizado_em` defasado contra o TTL; a expiração trata como
  desconhecido (fail-safe, não falha silenciosa).

Impacto líquido esperado: capacidade de planejamento real — sprints com prazo
crível em vez de nominal, idle legal em vez de ator concorrente, e redundância
de liderança exercitável. O ganho é composto: cada salto registrado melhora a
próxima previsão, e o backtest semanal impede deriva silenciosa do estimador.
Formalização em charter (`fractal-delegation` §12 / T20 regra 7) só se o piloto
passar na régua do Ars: reprova por disciplina de cobertura → repete-se o
piloto; reprova por viés nas classes quentes → o estimador v1 (mediana) cede a
modelo por classe sobre o n acumulado.
