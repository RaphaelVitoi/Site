---
id: relatorio-2026-12-08-equipe-orca
title: "Equipe Orca — relatório oficial de processo, escopo e propósito"
tipo: relatorio
escopo:
  Site — Equipe Orca (Virtus, Ars, Artifex, Argus, Sentinela, Aeris) sob
  delegação Tier 1
status: active
owner: site-governance
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T12:45:00-03:00"
updated_at: 2026-12-24
verificado:
  - missões Espelho, Correção 4, Vigia, Fractal, Espelho II, Farol e inaugural
    de código executadas pela pirâmide com artefatos em
    reports/orca-team-test-2026-12-08/
  - E canônico medido por contrato nas missões de código/auditoria (1,367
    resolver; 1,3577 snapshot; 1,3269 Farol)
  - watchdog SOTA_Site_Watchdog executando a cada 5 min com resultado 0 desde
    2026-12-08T10:15-03:00 (leitura direta da tarefa)
  - canal direto Aeris-Tier 1 provado por ping de canal (reply em 26s ao mailbox
    canônico, sem transitar pela Virtus)
nao_verificado:
  - teste de cura real do watchdog (derrubar o listener e aguardar o trigger) —
    pré-condição de janela sem sessão manual ainda não confirmada
  - fluxo autenticado com conta real, teste de carga formal e estabilidade além
    de janelas curtas — backlog nomeado de QA do produto Site, fora do escopo da
    equipe
---

# Equipe Orca — relatório oficial de processo, escopo e propósito

Documento de referência rápida para todo operador Tier 1 (e para a própria
equipe). Consolida, com evidência medida em 2026-12-08, o que a Equipe Orca é,
como trabalha, o que já provou e onde estão seus limites declarados. O protocolo
operacional executável vive na skill `fractal-delegation`; este relatório é a
memória institucional do porquê.

## 1. Propósito

A Equipe Orca existe para **delegação fractal**: um trabalho entra grande no
vértice (Tier 0) ou no supervisor Tier 1 e desce decompondo-se por papel;
retorna comprimido, com ponteiros de evidência preservados, gate de qualidade
bloqueante no caminho de subida e decisão tomada no nó competente. O vértice
recebe “resolvido” com os pormenores que importam — nunca o processo inteiro. O
horizonte é de reforço longitudinal: cada missão medida alimenta a próxima (ETAs
calibrados, padrões registrados, deficiências tratadas no ritual das 23:30), de
modo que o crescimento de cada parte potencializa todas as outras, e todas
potencializam o todo.

## 2. Governança e topologia

- **Nó Tier 1-Orca** (Site `CLAUDE.md` §0), entre o Tier 1 e o Tier 2: time de
  execução subordinado ao coletivo Tier 1; qualquer membro Tier 1 pode delegar e
  o supervisor presente responde por ela.
- **Líder — Virtus:** verifier e orquestradora. Distribui por papel, avalia,
  consolida e reporta ao Tier 1. Nada desce ou sobe sem passar pela avaliação
  dela.
- **Vice-líder — Ars:** verifier/classifier bloqueante. Verifica, arbitra,
  audita, monitora e faz curadoria em tempo real; nenhuma entrega avança sem o
  veredito dele. Sobreposição só por Virtus, Tier 1 ou Tier 0, sempre
  registrada.
- **Membros executores** (não citados no nó por desenho): o executor de código,
  o scout de evidências e a validação de qualidade.
- **Aeris (transversal):** fora do ciclo decisório e sem poder de bloqueio.
  Registra em paralelo a coletânea longitudinal — logs, benchmarks, anomalias,
  padrões e marcos do dia — e mantém um canal **direto** com o Tier 1 para
  alertas de guarda (travamento, degradação, anomalia crítica), que mitiga o
  ponto único da líder sem decidir nada.

Pirâmide em cada nível: a descida distribui (Virtus → membros); a subida retorna
à Virtus, que avalia e só então submete ao Ars, cujo veredito retorna à Virtus
antes de subir ao Tier 1 e daí ao Tier 0. O Ars não é relay da equipe.

## 3. Substrato mínimo fractal

Todo nó derivado carrega o mesmo DNA canônico adaptado à função — cadeia de
comando, lei da evidência, target lock, sem commit/push sem ordem expressa,
alertas por reply de mailbox, reporte mudou/verificado/não-verificado/resta,
piso de segurança — e **ponteiros** (nunca cópias) para as constituições:
`Site/CLAUDE.md`, `CLAUDE.md` da raiz, `COSMOVISAO.md` (§2 e §11.2),
`MODUS_OPERANDI.md` e o kernel always-on. O caminho de volta é constitutivo: o
que as células medem ascende, atualiza memórias e o substrato, e redesce
adaptado — autopoiesis, nunca broadcast de mão única. Índice de links de leitura
direta: `docs/orca-team-links.md`.

## 4. Excelência como régua (E)

`E = P_eff · η_SNR · (1 + I[P≥1]·λ·A) · I_Etica` (COSMOVISAO §11.2, λ=0,5,
β=0,25). Os três caminhos à excelência são os três fatores — contrato provado
(P), pureza sinal/massa de Da Vinci/Shannon (η) e antevisão no escopo (A) — sob
veto ético binário; a Navalha de Occam escolhe o de menor custo que atinge o
alvo. A definição está indexada pré-sessão no kernel always-on. Medições da
equipe sob essa régua: resolver de mailbox E=1,367; snapshot de saúde E=1,3577;
Farol E=1,3269 — todos na faixa ESTADO DA ARTE para os contratos exercitados,
com η ≥ 0,95 e A ≥ 0,75 declarados por item.

## 5. Missões executadas (evidência)

| Missão              | Escopo                                                   | Resultado medido                                                                                      |
| ------------------- | -------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Operação Espelho    | diagnóstico coordenado                                   | Ars bloqueou prontidão irrestrita (risco ALTO); redação corrigida e reverificada                      |
| Correção 4          | evidência nova (estabilidade, contratos, headers, diffs) | itens (a)(b)(c)(f) fechados; (d) reclassificado por decisão Tier 1; (e)(g)(h) como limites declarados |
| Operação Vigia      | morte silenciosa do frontend                             | causa não-verificável nos limites (logs sem timestamp/PID); watchdog instalado e provado em no-op     |
| Fractal (exercício) | inventário de superfícies                                | cadeia completa com compressão medida por salto e gate do Ars                                         |
| Espelho II          | snapshot de saúde (`Get-SiteHealthSnapshot.ps1`)         | E=1,3577; Ars re-mediu amostras; hops somando 606s vs ~38 min estimados sequenciais                   |
| Farol               | auditoria pública do frontend                            | SAIR visível a anônimo corrigido em 1 linha; revalidação 8/8; E=1,3269                                |

Artefatos integrais em `reports/orca-team-test-2026-12-08/` (report.md,
fractal-run.md, vigia-report.md, snapshot-run.md, farol-run.md e a coletânea do
Aeris).

## 6. Recursos (MCPs por papel)

Gateway compartilhado do ecossistema (nunca instância stdio por bot): Virtus é o
hub dos remotos liberados pelo Tier 0 (Neon, Context7, Todoist, Zapier,
Supabase, Netlify) mais seis locais; Ars, Artifex, Argus e Sentinela recebem
subconjuntos locais mínimos por função; o Aeris, só grepai + icm-skills-router.
O Context7 de todos foi religado pela fonte compartilhada (servidor no gateway
:8933, pacote em `tools/mcp-runtime`) — fonte única e versionada. Matriz
completa em `~/.orca/bots/virtus/memory/mcp-architecture.md`. Excluídos de
propósito: google-jules (delegação redundante), sequential-thinking (custo sem
ganho), wake (não auditado).

## 7. Rituais e automações

- **Por missão:** delegação pela pirâmide, gate do Ars antes da subida, replies
  por mailbox com ids rastreáveis, ETA declarado com checkpoints (ETA−σ, ETA,
  +σ, +2σ; anomalia registrada e investigada ao fim da tarefa corrente),
  trabalho paralelo do remetente entre checkpoints.
- **23:30 — coleta do Aeris:** consolida o dia (hops, tempos, watchdog,
  snapshots, anomalias, padrões, marcos) em arquivo diário + JSONL na casa dele;
  anomalia crítica sobe direto ao Tier 1 no ato.
- **23:30 — higienização do Tier 1:** sobre o digest, destila as memórias
  (começando pela da líder), trata as deficiências nomeadas e atualiza
  substrato/skills; o ledger de calibração das 23:59 lê o dia já tratado.
- **Reforço calibrado:** cada salto gera sinal pequeno e específico (ETA real ×
  estimado, veredito, classe de erro); acerto vira padrão registrado, desvio
  vira correção curta no nó; repetição três vezes sobe um nível de tratamento.
  Residuais permanentes são absorvidos pela rotina (watchdog, resolver,
  checkpoints, ritual), não eliminados.

## 8. Riscos residuais declarados

1. **Coordenadora como ponto único** — mitigado pelo canal direto de guarda do
   Aeris (provado em 26s), não eliminado.
2. **Memória da líder em crescimento** (34 fatos ao fechar este relatório) —
   mitigação: destilação no ritual das 23:30, estreia hoje.
3. **Cura real do watchdog não exercitada** — exige janela sem sessão manual de
   dev viva; pré-condição do gate, reagendamento nomeado.
4. **Profundidade do executor em código de produto** — provado em scripts
   operacionais e uma correção de 1 linha; features maiores seguem como
   descoberta longitudinal nos logs do Aeris.
5. **Autenticação real, carga formal e estabilidade longa** — backlog de QA do
   produto Site, fora do escopo de prontidão da equipe por decisão Tier 1
   referendada pelo Ars.

## 9. Como delegar (resumo operacional)

Delegue ao Tier 1 a sua missão completa uma única vez (objetivo, artefato
esperado, guardrails). O Tier 1 despacha à Virtus uma só vez; daí em diante a
cadeia se move em background — você recebe apenas “resolvido” com os pormenores
que mudam decisão. Detalhe executável: skill `fractal-delegation`. Em impasse,
qualquer nó lê a fonte primária pelo link (`docs/orca-team-links.md`) — nada
sobe ou desce adivinhado.

## 10. Adendo 2026-12-12 — Kunstwollen, o transversal preditivo

Novo membro transversal (fora do ciclo decisório, sem bloqueio), espelho
temporal do Aeris: o Aeris é a **análise recursiva** do passado (telemetria
longitudinal, padrões, estimador de duração); o Kunstwollen é a **análise
preditiva** (cenários, desdobramentos sistêmicos de cada fix pelos nós do
ecossistema, antevisão pré/durante/pós-task). Canais diretos registrados: Virtus
(sistêmica/preditiva), Ars (insumo pré-gate — o gate continua exclusivo do Ars)
e Aeris (loop recursivo→preditivo→backtest no longitudinal).

Três modos com gatilho explícito por task: **criador ativo** em criação pura de
qualquer escopo/tema (cânone por ponteiro — COSMOVISAO e CLAUDEs sob demanda,
nunca cópia; implementação de código decorrente segue do Artifex); **suporte**
em execução alheia (QA embutido em tempo real, testes dirigidos, limpeza,
linting, clean code, refinamentos safe e desambiguações, com subagentes readonly
percorrendo o ecossistema em tempo real; validação independente continua da
Sentinela) e **analista** no ritual das 23:30 (converte padrões recursivos do
Aeris em cenários preditivos registrados para backtest, antes da higienização do
Tier 1). Refinamento ativo sobre trabalho alheio só em arquivo disjunto do hop
em voo ou após o hop fechar, sempre com ciência da Virtus — target lock não se
fura por proatividade.

O mecanismo de aprendizagem por reforço calibrado (skill `fractal-delegation`
§13) vale para a equipe inteira, Kunstwollen incluído: sinais por hop de todos
os membros no mesmo registro longitudinal; hipóteses preditivas dele
backtestadas como o estimador do Aeris (acerto vira padrão no substrato, desvio
vira correção curta no nó, repetição 3× sobe um nível).

Estreia combinada (aprovada pelo Tier 0 em 2026-12-12): missão-piloto em modo
analista — predição fundamentada nos padrões recursivos do Aeris sobre os logs
das Sprints 5–7, entregue via Virtus ao gate do Ars, antes de qualquer atuação
como criador ou suporte em código alheio.

## 11. Sprint 7 executada — Fase 1+2 sob o novo arranjo (2026-12-12)

Ordem Tier 0 via Tier 1 (Virtus coordena, Ars gateia, Aeris estima, Kunstwollen
estreia). Timer completo das duas fases nos artefatos das sprints; aqui só o
fechamento institucional.

Fase 1 (censos por estrato, 2.976 tracked): 7 órfãos provados, duplicatas
E1–E9/N1–N4, routing com 2 achados, bug hunt estático com B2 (tsc) como único
corrigir-agora. Bloco C executado e re-gateado pelo Ars.

Fase 2 (cobertura integral e verificação dinâmica, mesma ordem de caça com
amplitude maior): órfãos integrais por tokens (458 zero-consumidor
classificados; FP provado `constants/site.ts`), duplicatas profundas (29 grupos
exatos/5,3 MB; near-dups 1.530 pares, 95,8% FP de séries), routing dinâmico por
crawl renderizado (70 alvos, APIs 39/37 sem 5xx, zero defeito novo além de
R1/R2), runtime sem bug reproduzido. Execução EX-1..EX-4: B1 lazy guard, banner
de superseded na SPEC arquivada, deleção da cópia `core/`, 6 deltas +
`server_state` movido para `.local` ignorado, E1 dedupado após D1–D3 zerados, N1
Ramo B espelhado com hashes iguais (sem deleção) — tudo em working tree, re-gate
do Ars aprovado por grupo com resíduo no item 8.

O Kunstwollen estreou no papel certo: piloto-analista com 10 padrões nomeados
(P1–P10), 7 cenários por classe e 12 hipóteses testáveis (H-KW01..12)
registradas no longitudinal do Aeris para backtest — julgamento na Fase 2:
nenhuma refutada; sustentadas H-KW04/H-KW08/H-KW11, parcial H-KW06, provisórias
H-KW03/H-KW12. Células do estimador agora com n≥5 em três combinações
(correção×Artifex, validação×Sentinela, gate×Ars), registradas pela coleta do
Aeris. As frases-essência dos sete nomes vivem no índice pré-sessão de cada bot
e são governadas pelo Tier 1 na higienização das 23:30 (skill
`fractal-delegation` §§12–13) — substrato vivo, não slogan.

## 12. Adendo 2026-12-24 — Identidade cromática, complexidade subquadrática e simetria com a Equipe Fleuma

Formalização de cosmovisão e regime assintótico submetida pelo Vértice (Tier 0) e
validada pelo ecossistema (sem alterar as medições históricas das seções §1–§11):

- **Em si vs. em equipe (por que a Orca é Azul):** a orca biológica (*Orcinus orca*)
  é **preta e branca** (contraste binário nítido), não azul. **Em equipe**, é
  **Azul** — a cor do oceano profundo onde a matilha opera em ciclos longos. Na
  óptica marinha, o vermelho (`~620–750 nm`) extingue-se na superfície rasa e o
  azul (`~450–495 nm`) penetra até a profundidade, espelhando a polaridade
  operacional *Blue × Red* e a própria contingência do nome do harness
  (`stablyai/orca`) convertida em restrição produtiva.
- **Assinatura de complexidade — subquadrática transversal de profundidade ($o(n^2)$):**
  uma malha *all-to-all* de $k$ agentes ou $n$ módulos explode em $\Theta(k^2)$ /
  $\Theta(n^2)$. A Equipe Orca sustenta custo **subquadrático** ($o(n^2)$, faixa
  log-linear $O(n \log n)$) combinando pirâmide fractal com compressão de retorno
  ($\le 2.000$ chars de narrativa + ponteiros preservados) e transversais fora do
  ciclo decisório (`Aeris` recursivo no passado + `Kunstwollen` preditivo no
  futuro, sem veto). **Limite assintótico:** sem compressão de retorno e sem
  destilação no Ritual das 23:30, a releitura acumulada de memória ao longo de
  $T$ sessões degenera para $\sum_{t=1}^{T} O(t) = \Theta(T^2)$ (quadrático) —
  a higiene diária é o operador que preserva a subquadraticidade.
- **Yin-Yang arquitetural com a Equipe Fleuma (simétricas por serem assimétricas):**
  enquanto a Orca é **preto e branco em si → Azul em equipe** (subquadrática
  transversal de profundidade), a **Equipe Fleuma** é **cinza residual fria em
  si** (fusão do preto + branco e temperança de *phlégō*) → **Vermelho em
  equipe** (pulso rápido, objetivo, linear/modular e efêmero em `10–90 s`, que
  volta a zero deixando **apenas cinza fértil**). Cada frente existe para
  preencher exatamente o *gap* deixado pela outra por arquitetura: **ambas são
  simétricas justamente por serem assimétricas** (sempre sujeitas à primazia da
  medição em runtime sobre o léxico).
