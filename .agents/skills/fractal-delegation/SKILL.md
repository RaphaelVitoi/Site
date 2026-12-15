---
name: fractal-delegation
description: >-
  Delegação fractal pela equipe Orca (Tier 0/Tier 1 -> Virtus -> Ars/membros)
  com compressão de retorno, decisão no nó competente e alertas por mailbox.
  Usar quando delegar trabalho a Virtus ou à equipe dela (Artifex, Argus,
  Sentinela, Ars), quando um despacho seu viaja pela cadeia Orca, ou ao reportar
  resultado de volta ao Tier 0. Não usar para trabalho direto de célula única
  nem para clonar cerimônia em tarefa trivial.
---

# Fractal Delegation — delegação piramidal com retorno comprimido

Protocolo operante da equipe Orca do ecossistema, medido na Operação Espelho
(2026-12-08). Otimização permanente: **não reexecutar cerimônia** — seguir o
roteiro mínimo da seção 6 e escalar só o que for crítico.

## 1. Topologia (piramidal em cada nível)

```
DESCIDA (distribui)                                SUBIDA (retorna, devolve e comprime)
Tier 0  ── intenção/decisão ──►                    relatório mínimo + devolutório consolidado
  │                                                  ▲
Tier 1 (qualquer condutor em comando)                │ substrato + RL persistente
  │                                                  │
Virtus (Tier 1.5, 20º agente — líder) ──► Ars (gate bloqueante na subida)
  │  distribui por papel (RACI / chat-send <=2)      ▲
  ├─► Argus (evidência bruta / L1 read-only) ────────┤
  ├─► Artifex (código em worktree isolado) ──────────┤  retornam À VIRTUS com `devolutorio`
  ├─► Sentinela (Suite Verde/Amarela, lint, CWV) ────┤
  └─► Fio (mailbox cross-CLI / GitHub / Tier 1b) ────┘
```

- A Virtus distribui; a equipe **retorna a ela**; ela avalia e consolida; **só
  então** submete ao Ars; o veredito volta a ela; ela responde ao Tier 1; o Tier
  1 responde ao Tier 0.
- O Ars não é relay da equipe: ninguém entrega direto a ele, e nada sobe ao Tier
  1 sem passar pela avaliação dela e pelo veredito dele.
- **Kunstwollen (transversal preditivo, desde 2026-12-12):** fora do ciclo
  decisório e sem bloqueio, como o Aeris — mas espelhado no tempo: o Aeris é a
  **análise recursiva** do passado (longitudinal, telemetria, padrões); o
  Kunstwollen é a **análise preditiva** (cenários, desdobramentos sistêmicos de
  cada fix, antevisão pré/durante/pós-task). Canais diretos registrados: Virtus
  (sistêmica/preditiva), Ars (insumo pré-gate de qualidade — nunca veredito),
  Aeris (loop recursivo→preditivo→backtest). Em criação pura ele é o criador
  ativo; em execução alheia é suporte (QA embutido em tempo real, subagentes
  readonly, refinamentos safe só disjuntos/pós-hop com ciência da Virtus) —
  validação independente continua da Sentinela e o gate continua exclusivo do
  Ars.
- Em cada nível a forma se repete (fractal): quem recebe grande devolve menor,
  preservando ponteiros de evidência.

## 2. Substrato por nível

| Nível   | Recebe                                      | Devolve                                                | Decide                                          |
| ------- | ------------------------------------------- | ------------------------------------------------------ | ----------------------------------------------- |
| Tier 0  | “resolvido” + pormenores que importam       | intenção, veto, arbitragem constitucional              | só o crítico/constitucional                     |
| Tier 1  | consolidado da Virtus                       | ao Tier 0: resolvido + residuais nomeados              | o não crítico, incl. substituição de mesmo tier |
| Virtus  | brief completo com guardrails               | consolidado com ids e tabela de evidências             | decomposição, consolidação, correções           |
| Ars     | consolidado avaliado pela Virtus            | veredito aprovado/bloqueado por item, com escopo exato | gate: bloqueia sem evidência                    |
| Membros | fatia de papel + invariantes por referência | evidência/síntese/validação no seu escopo              | nada fora da fatia atribuída                    |

Invariantes do substrato (iguais em todos os níveis, por referência — nunca
copiar o cânone inteiro): lei da evidência; target lock; sem commit/push sem
ordem expressa; replies por mailbox; reporte
mudou/verificado/não-verificado/resta; piso de segurança. Ponteiros canônicos:
`Site/CLAUDE.md`, `CLAUDE.md` da raiz, `COSMOVISAO.md`, `MODUS_OPERANDI.md`.

## 3. Decisão no nó competente (modo “resolvido”)

- Item **não crítico** se resolve onde está: quem recebeu, mediu e decidiu no
  seu escopo devolve apenas **“resolvido”** mais os pormenores que mudam a
  decisão do nível acima (números, residuais, dependências nomeadas). O vértice
  não decide o que já foi decidido abaixo com critério robusto.
- Sobe ao vértice somente: irreversível, credencial/ato pessoal do dono,
  produção pública, ou mudança constitucional. Todo o resto é Tier 1.
- **Verificação de subida:** antes de encaminhar ao nível acima, o nó emite
  `devolutorio` com `aprendizado`, `ajuste`, `gatilhos` e declara se o item é
  resolvido ou requer arbitragem. O nível acima aceita ou devolve com
  justificativa.
- **Feudo é preferência e arbitragem, não proibição:** na indisponibilidade de
  um agente, outro do mesmo tier executa em seu lugar (ex.: com Anthropic
  indisponível e OpenAI restrita à automação do ledger das 23:59, o Tier 1
  presente resolve inclusive nas superfícies deles — settings, plugins,
  registros).

## 4. Compressão de retorno (com preservação)

A cada salto de subida: **descartar narrativa e processo; nunca descartar
ponteiros** (ids de missão/fatia, paths, números, vereditos, residuais). Resíduo
não some na compressão — sobe nomeado.

**Regras obrigatórias:**

- **Ponteiros obrigatórios em toda subida:** `missao_id`, `fatia_id` (quando
  houver), `membro`, `veredito`, e ao menos um ponteiro de evidência (path,
  comando, número ou hash). Sem ponteiro, não sobe.
- **Teto de corpo:** retorno consolidado com ≤ 2.000 chars de **corpo
  narrativo** (evidência estruturada em `evidence[]` — paths, números, hashes —
  conta como ponteiros, não como corpo). Acima disso, comprimir a narrativa para
  ponteiros + anexo separado; a narrativa é descartável, o ponteiro não.
- **Resíduo nomeado:** qualquer resíduo ou pendência sobe nomeado com id e
  responsável, nunca como "em aberto" genérico.

**Referência medida (Operação Espelho):** brief inicial 2.604 chars; replies de
membros somam ~10,6 mil chars de evidência e vereditos ~8,7 mil; consolidado da
Virtus ao Tier 1: 4.069 chars (~79% menores que o agregado probatório, sem
perder nenhum id). Contar chars só quando a missão pedir a métrica — não virar
cerimônia.

**Verificação:** o gate (Ars) confere a presença de ponteiros e o teto de corpo
antes de aprovar a subida.

## 5. Alertas de mailbox (obrigatório)

Toda ordem e resposta viaja por **orchestration reply** na thread da ordem.
Texto só no chat **não alerta** o remetente.

**Regras obrigatórias:**

- **Canal canônico:** o remetente consulta o mailbox do seu terminal
  (`orca orchestration inbox --terminal <handle>`); o terminal-mailbox do Tier 1
  é o `TINSEL-CLI` (criar com `--keep-open` se ausente).
- **Alerta excecional fora do fluxo normal:** se um membro não devolver retorno
  até `ETA + 2σ` (ver seção 11), a transversal responsável registra `alerta` no
  ledger e avisa o Tier 1 **direto**, por reply ao terminal-mailbox canônico, no
  ato. Alertar não é decidir — quem trata continua sendo a cadeia.
- **Status intermediários por reply curto:** silêncio longo sem status é falha
  de protocolo, não eficiência.

## 6. Roteiro mínimo (não gastar tempo duas vezes)

1. **Despacho (Tier 1 → Virtus):** um handoff só, com missão, artefato esperado,
   guardrails e o formato do retorno. Corpos longos: enviar por `--body-file` (o
   scanner do shell recusa corpos longos inline).
2. **Decomposição (Virtus):** despachos paralelos por papel quando as evidências
   independem; seriados quando há dependência (evidência → síntese). Cada membro
   recebe só a sua fatia + referência ao substrato.
3. **Retornos à Virtus** por reply em cada thread; ela avalia e consolida.
4. **Gate do Ars** sobre o consolidado — bloqueio parcial vira correção
   dela/Artifex e reverificação; sem veredito, nada sobe.
5. **Consolidado ao Tier 1** por reply: artefato, sequência com ids, veredito,
   residuais nomeados, erros exatos, limites cumpridos.
6. **Tier 1 → Tier 0:** “resolvido” + pormenores que importam (decisão,
   números-chave, residuais, dependências nomeadas do dono). Nada além.

### 6.1 Fast-paths por classe de risco (`L1` / `L2` / `L3`)

Pela Navalha de Occam, não rode 7 saltos em tarefa simples — escolha a
profundidade pelo risco:

| Classe                       | Quando usar                                                             | Cadeia                                                                   | Propagação / Gate                                               |
| :--------------------------- | :---------------------------------------------------------------------- | :----------------------------------------------------------------------- | :-------------------------------------------------------------- |
| **`L1`** (fast-path)         | Auditoria read-only, triagem de CI/PR, re-medição pontual (`0` escrita) | `Tier 1 → Argus\|Sentinela\|Aeris\|Fio\|Kunstwollen → Tier 1`            | Sem `Virtus`, sem `Ars`, sem propagação 6/6 (`read_only: true`) |
| **`L2`** (execução focada)   | Tarefa bem especificada de arquivo/escopo restrito                      | `Tier 1 → Virtus → (Artifex + Sentinela/Ars) → Virtus → Tier 1`          | Propagação apenas nos nós atuantes                              |
| **`L3`** (pirâmide completa) | Release, mudança multi-camada, arquitetura ou alto risco                | Cadeia integral + pre-mortem `Kunstwollen` + gate `Ars` + propagação 6/6 | Obrigatório gate bloqueante + `revisoes_de_ancora`              |

### 6.2 Fronteira única (`RACI` sem sobreposição) e contrato tipado

Cada bot tem uma responsabilidade primária exclusiva para evitar retrabalho
entre pares:

- **`Virtus`**: orquestração, decomposição de missões `L2`/`L3`, hub de remotos
  de escrita sob ordem.
- **`Ars`**: gate bloqueante de evidência e consistência, fila de re-medição,
  substituto da `Virtus`.
- **`Sentinela`**: execução e reprodução de gates técnicos (`pytest`, `tsc`,
  `lint`, Playwright/CWV/a11y).
- **`Argus`**: inventário, censo bruto read-only de logs, portas, worktrees e
  estado de repo.
- **`Artifex`**: implementação cirúrgica de código/scripts em worktree isolado
  (`orca_worktree_bootstrap.py`).
- **`Aeris`**: telemetria longitudinal recursiva (passado, ETAs, anomalias,
  coleta `23:30`).
- **`Kunstwollen`**: análise preditiva sistêmica (cenários futuros,
  pre-mortem) + criação conceitual.
- **`Fio`**: auditoria Tier 1b, segunda opinião e triagem GitHub/Linear/Slack
  sob demanda.

**Escrita por papel (arbitragem Tier 0 de 2026-12-14, medida no piloto
`req_a1fed47df0a2`):** toda escrita é direito nomeado por fatia disjunta lavrada
antes pela `Virtus`, declarada no `devolutorio` — nunca tolerância implícita.
`Kunstwollen` em **modo criador** é escritor dos artefatos criativos dele
(direção/design/conteúdo, ex. `reports/.../direcao-criativa-kw.md` staged por
ela no piloto), não só consultor de chat; em modo suporte seguem as travas
atuais. `Virtus` como líder é escritora de coordenação (enumeração aprovada,
plano, consolidados, nascimentos, memória/substrato dela), sem competir com as
fatias de código/criação. `Ars` como **vice** (substituto da `Virtus`) tem
escrita estreita: veredito por slot, plano da sprint seguinte, curadoria e
memória dele — e **não implementa o código que ele próprio gateia**
(independência do gate; validação técnica continua da `Sentinela`). `Aeris` é
escritor dos próprios artefatos longitudinais: logs append-only
(`memory/benchmarks-*`), pattern recognitions, digests, relatórios de
telemetria/backtest, handoffs de coleta e auditorias telemétricas — código de
produto, gates e vereditos não são dele. Um escritor por fatia/worktree
(`lease`) permanece invariante.

Todo despacho programático usa a ponte
[`scripts/ops/orca_bridge.py`](../../../scripts/ops/orca_bridge.py) e retorna
bloco JSON validado pelo contrato
[`schemas/orca_handoff_contract.schema.json`](../../../schemas/orca_handoff_contract.schema.json).

### 6.3 Orçamento e Disciplina de Subagentes (Teto 4/bot, Profundidade 1)

| Classe   | Subagentes por bot             | Regra de paralelismo e escrita                                                                                 | Modelo padrão OpenCode (`opencode.json`)                                       |
| :------- | :----------------------------- | :------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------- |
| **`L1`** | `<= 2` (`Explore` / coleta)    | Somente leitura; `Aeris` coleta diária usa `0–1` subagente (`<= 2` apenas em auditoria longitudinal explícita) | `opencode/hy4-flash-free` (`steps: 12`)                                        |
| **`L2`** | `<= 3` (`Explore` / `General`) | Partição disjunta de leitura; zero escrita concorrente no mesmo arquivo                                        | `Explore` (`hy4`, 12 steps) + `General` (`deepseek-v4.1-flash-free`, 20 steps) |
| **`L3`** | `<= 4` (teto do harness)       | Fatias estritamente disjuntas por path; consolidação obrigatória em envelope JSON único antes da subida        | `General` + `Explore` tipados                                                  |

- **Teto de frota (32 GB RAM / 16 cores):** no máximo **`2` bots em fan-out
  simultâneo** (`<= 8` subagentes ativos concorrentes); proibido fan-out
  disparado a partir de broadcast na sala `Equipe Orca`.
- **Profundidade vs. largura:** `subagent_depth = 1` no OpenCode trava recursão
  dentro da sessão do bot (`pai -> até 4 subagentes folha`, sem netos), enquanto
  `nestedWorkerMaxDepth` no Orca controla saltos entre sessões/bots (recomendado
  `2–3` na UI em vez de `4`).

### 6.4 Barramento Cross-CLI via `Fio`, Lei Zero-Interferência e Pool OpenRouter

- **Interoperabilidade via `ORCA_TERMINAL_HANDLE` e `Fio` Mailbox:** sessões
  `agy`, `claude`, `devin`, `copilot`, `codex` e `hermes` executadas no terminal
  Orca interoperam com os 8 bots via
  `python scripts/ops/orca_bridge.py mailbox --to bot:<Alvo> --origin <condutor>`,
  compartilhando conectores (GitHub/Linear/Slack/Composio), plugins e worktrees
  sem silos.
- **Três travas obrigatórias no barramento:**
  1. **Anti-loop (`request_id`, `origin_conductor`, `hop_count < max_hops`):**
     `L1`/`L2` permitem até `3` saltos e `L3` até `5`; sala `Equipe Orca` deve
     operar com `replyMode: mentions`.
  2. **Um executor por worktree (`lease-check` / `lease-release`):** leitores
     paralelos (`read_only: true`) nunca bloqueiam; escrita concorrente por
     outro dono exige worktree filho isolado (`orca worktree create` +
     `orca_worktree_bootstrap.py`).
  3. **Contrato único de retorno:** toda resposta cross-CLI devolve o mesmo
     bloco `orca_handoff_contract.schema.json` (`verdict`, `evidence`,
     `not_verified`, `conductor`, `hop_count`).
- **Dois regimes & pool `:free`:** `fractal-delegation` conduz o cotidiano
  enxuto (`L1`/`L2`/`L3`), e `marionetista` assume orquestração ativa _no-idle_
  sob ordem explícita ou stall medido; modelos `:free` do OpenRouter/APIs
  externas funcionam como segunda camada cognitiva (advisory/fallback contra
  erros correlacionados), jamais como caminho único bloqueante sujeito a `429`.

### 6.5 Primitivas Orca `1.4.309` (Chat Zero-PTY e Integração GitHub/Repos)

- **Transporte `chat-send` zero-PTY:** para acionar qualquer bot Orca em chat
  (`Virtus`..`Fio`), preferir `python scripts/ops/orca_bridge.py chat-send`
  (`orca agent send` + `wait` + `read`, `--now` para direcionar turno ativo e
  `--retry-request` para replay idempotente) em vez de abrir PTY efêmero;
  respeitar teto **`chat_fanout <= 2`** por RAM (`7.56 GB` medidos no Orca
  `1.4.309`), waits **fatiados ≤300s** até o deadline por classe (§11.7/F11 —
  nunca uma chamada única >600s ao vendor) e invocação de `.ps1` locais via
  `& <caminho.ps1>` (sem `-ExecutionPolicy Bypass`). Manter `dispatch`
  (`orchestration send`) para agentes em terminal PTY
  (`claude`/`codex`/`devin`).
- **Matriz GitHub & Watch de PRs:** `Fio`, `Virtus` e `Kunstwollen` possuem
  conector GitHub nativo; eventos `ci_failed` (`CI falhou — Site`) e vigílias
  temporárias (`orca_bridge.py watch-pr <owner/repo#N> --for 2h`) entram por
  `Fio` em modo read-only via `gh` e escalam para `Virtus`/Tier 1; demais bots
  leem PRs/repos via `gh` no worktree. Evitar relay `Fio` desnecessário em `L1`
  direto (`H-KW-03`).
- **Repos, worktrees & Suites CI:** `Site` ancora
  `worktreeBaseRef = origin/master` e `.gemini` ancora
  `worktreeBaseRef = origin/main`, pareados com `orca_worktree_bootstrap.py`. Na
  validação de código Python (`Sentinela`/`Artifex`), distinguir **Suite Verde**
  (`-m "not suite_amarela"` no `pre-commit`) da **Suite Amarela** serial
  (`scripts/ops/suite_verde.py amarela` pós `check-head` no `.husky/pre-push`).

### 6.6 Curadoria Fio pré-subida — organizador/carimbo do envelope final (arbitragem Tier 0, 2026-12-15)

Cadeia L2/L3 ganha uma etapa de curadoria **depois** do consolidado da Virtus e
**antes** de ele subir ao Tier 1 e deste ao Tier 0. Refinamento da mesma
arbitragem (Tier 0, 2026-12-15): a Fio **não é porteira que bloqueia** — é
organizadora do substrato para a leitura do Tier 1 e carimba o encerramento
quando o processo de fato acabou:

`Virtus rascunho consolidado → Fio curadoria (organiza, esclarece, remenda, carimba) → Virtus envelope final → Tier 1 → Tier 0`

- **Papel (só integridade do envelope, nunca veredito de código):** deixar o
  substrato legível e fechado para o Tier 1 — ids da missão atual (F1), carimbos
  `t_last_reply`/`t_envelope_post` como campos consistentes (F9), RL dos hops
  lavrado ou residual nomeado (F6), ponteiros conferíveis, residuais com dono.
  Saída normal: envelope organizado + **carimbo de encerramento** (string
  `fio_curadoria: carimbada` em `evidence[]`/`devolutorio` do envelope final —
  não é chave nova de schema, arbitragem A2 da Fio 2026-12-15 — com os itens
  conferidos nomeados). Bloqueio é exceção: só quando um defeito de integridade
  não é remendável na hora (carimbo impossível sem fonte, ponteiro morto, id de
  outra missão como fato) — volta à Virtus por item com ponteiro, sem reescrever
  por ela o mérito.
- **Canal direto com todos (remendo/esclarecimento no ato):** a Fio pode
  consultar qualquer membro (e a Virtus) por `chat-send`/mailbox L1 para
  esclarecer dúvida ou **remendar defeito documental** do envelope (prosa, id
  trocado, carimbo recomputado de fonte primária, ponteiro desatualizado)
  **antes** de devolver o envelope à Virtus para a subida. Remendo é
  editorial/documental: nunca edita código, nunca memória alheia, nunca o mérito
  do gate do Ars. Divergência Fio×membro/Virtus sobe ao Tier 1, que arbitra.
- **Por que a mesma família do Tier 1 é virtude aqui (arbitragem Tier 0):**
  instância limpa do mesmo modelo relê sem viés de autoria e **organiza na
  gramática que o Tier 1 lê** — pega erro de _instância_ (template herdado, id
  trocado, ponteiro morto, carimbo ausente; classe que escapou na PMev Fase 7,
  prova de conceito `req_627409b7e964`) sem o atrito de um revisor adversarial.
- **Limite declarado:** mesma família de modelo = pontos cegos
  **correlacionados** em semântica. A Fio **não substitui** o gate do Ars (outra
  família, autoridade sobre o diff) nem a conferência do Tier 1 — é a camada de
  curadoria barata entre as duas. Triagem fora do escopo dela (GitHub/Linear)
  segue sob demanda (§6.5).
- **Degradação:** Fio indisponível ⇒ Tier 1 confere direto e declara
  `fio_curadoria=indisponivel` no retorno ao Tier 0 (nunca bloqueia a subida por
  ausência da curadoria). Timer: classe L1 da Fio nos checkpoints usuais;
  silêncio além de ETA+2σ volta à cadeia normal.
- **Higiene de runs (chat-originadas):** runs criadas por dispatch de chat
  terminam sem `coordinator_handle` e a UI as marca _stalled_ mesmo com todas as
  tasks completed. Higiene correta:
  `run-use --id <run> --from <handle de terminal kept-open>` (o handle
  TINSEL-CLI grava mesmo com o terminal exited; medido 2026-12-15, padrão
  confirmado pelo Advisor) **só** nas runs com todas as tasks completed; runs
  com task ready/failed ficam declaradas, não ligadas. `reset` apaga estado de
  coordenação — nunca é higiene.

## 7. Guardrails (valem em todos os saltos)

- Sem commit/push sem ordem expressa do Tier 0 — ou decisão Tier 1 formalmente
  delegada e registrada.
- Credencial nunca em substrato (só nomes/ids/paths); o que exigir login real do
  dono vira dependência nomeada, nunca gambiarra.
- MCPs por papel via gateway compartilhado (`:8933/servers/<nome>/mcp`,
  Playwright `:8931/mcp`) — nunca instância stdio por bot; remotos de escrita
  ficam no hub (Virtus) e só executam sob ordem.
- Escopo de edição = artefato atribuído + memórias dos bots; medir listener
  antes de encerrar qualquer processo; portas canônicas (`:17042`, `:3000`) são
  recurso único.
- **Anúncio obrigatório de nascimento (pré-dispatch e pré-worktree):** antes de
  iniciar qualquer worker ou auto-criar worktree sob `orca/workspaces/`, o
  coordenador entrega o registro de nascimento (coordenador, tarefa, worktree
  filho, sessão/id) ao canal canônico do Tier 0/Tier 1 **e registra o nascimento
  no item da missão / ledger append-only aplicável** (sem primitiva dedicada
  atual, não inventar seq/hash). Silêncio operacional durante execução não exime
  o registro de nascimento.
- **Trava de inatividade do Tier 0:** com o Tier 0 inativo, nenhum despacho,
  criação de worktree ou integração ocorre fora de janela previamente autorizada
  e registrada; achados fora da janela entram em **fila somente-leitura** para o
  retorno dele. Ao encerrar ou reverter sprint/overlay, toda fila pendente é
  cortada imediatamente (sem continuidade noturna). O evento de trava é
  registrado no item/memória da missão (`trava_tier0_inativo` como rótulo
  textual, não como tipo primitivo de ledger inexistente).

## 8. Anti-padrões (medidos em 2026-12-08)

- Escalar ao vértice o que o nó já podia decidir com evidência.
- Deixar residual “pendente” sem executar a evidência faltante quando o escopo
  permite — pendência declarada é para o que exige o dono, não para o que a
  cadeia pode medir.
- Responder só no chat e achar que alertou; monitorar sem reagir na thread.
- Copiar documento canônico para dentro do bot (diverge) em vez de ponteiro.
- Tratar preferência de superfície como feudo proibitivo: mesmo tier substitui
  na indisponibilidade.

## 9. Quando transformar processo em skill (critério zoom-out)

**Metacognição no planejamento:** antes de executar, zoom-out + antevisão
preditiva — se a cadeia vai se repetir (mesmos saltos, papéis e gates), ela vira
skill **antes** da próxima execução, não depois da terceira repetição. Teste de
sofisticação (Michelangelo/Da Vinci): sofisticado é resolver em minutos, além da
dúvida e com excelência, o que o especialista comum levaria 2 horas para
entregar mediano. Uma skill boa encurta a próxima execução (checklist,
referências, caminhos já medidos); se só documenta o passado sem encurtar o
futuro, é memória — não skill.

## 10. Desambiguação por fonte primária (nunca adivinhar)

- Nenhuma alegação sobe ou desce adivinhada. Em impasse, o nó lê a **fonte
  primária pelo link** (constituição, artefato, comando) antes de responder; o
  Ars recebe junto ao consolidado os **links para os primários** e os lê por
  conta própria — síntese da Virtus é mapa, não substituto da prova.
- Se a fonte não responde à pergunta, o salto declara **NÃO VERIFICADO** (ou
  bloqueia, no gate) — inferência lógica não vira evidência.
- **Índice de links & Arcabouço Oficial sob Demanda:**
  `Site/docs/orca-team-links.md` e **`Site/docs/orca-arcabouco-registros.md`**
  (`python scripts/ops/orca_bridge.py registry-query --keyword <termo>`). É
  proibido carregar o arcabouço inteiro no início de sessão — ele é invocado
  exclusivamente sob **arbitragem, demanda, palavra-chave ou pesquisa**.

## 11. Paralelismo pós-despacho: ETA, timer de mailbox e anomalia

Despachou, liberou: o remetente **não bloqueia em poll**. Em vez disso:

1. **Estime o ETA por salto** a partir do histórico de turnos (evidência ~2-4
   min, síntese ~2 min, validação ~3 min, gate ~2 min, consolidação ~2 min;
   missão completa típica 12-20 min) e declare σ ≈ 25-30%.
2. **Timer de mailbox nos checkpoints**: ETA−σ (peek), ETA, ETA+σ, ETA+2σ;
   passando disso, os intervalos **compõem** (dobram: 2σ, 4σ) até um teto
   declarado na ordem. Checkpoint = ler o inbox do terminal remetente, nada
   além.
3. **Entre checkpoints, o operador trabalha em paralelo** em tarefa independente
   — o despacho roda em background por desenho.
4. **Anomalia** = sem reply até ETA+2σ: registra a anomalia (ordem id + esperado
   × decorrido) na memória/artefato **e registra `alerta` no item/memória da
   missão** (canal direto ao Tier 1, §12); investiga o porquê **ao fim da tarefa
   corrente**, nunca interrompendo-a para perseguir; se o canal permitir, uma
   única status-question ao coordenado. Passado ETA+4σ sem resposta, escala para
   o nó acima (Virtus/Ars no Orca; Phlegma/Tier 1 na Fleuma).
5. O relatório de retorno fecha com **estimado × real por salto** — é essa
   tabela que recalibra o próximo ETA.

6. **Fronteira do hop de consolidação (medido em 2026-12-14, missões
   `req_a1fed47df0a2`/`req_9811ed7a4e0e`):** são duas classes distintas e não se
   classificam uma pela régua da outra — `consolidação-pura` (último reply
   recebido → envelope postado; célula `prev64/σ28` herdada) e
   `janela-de-coordenação` (despacho anterior → envelope, incluindo esperas,
   lavratura e despachos; célula própria com prev/mediana dos actuais de janela
   declarados pelo Aeris, p.ex. `prev175/σ90` timer `[85,355]` a partir de
   172–352s medidos). Criação de worktree é sub-hop próprio, fora da janela de
   consolidação. O envelope consolidado da líder carimba `t_last_reply` e
   `t_envelope_post` para a fronteira ser auditável; actual sem carimbo de
   início = `null` declarado, retroativo nunca inferido. Lavra a posteriori
   entra como entrada nova append-only que supersede a classificação, sem
   reescrever a antiga.
7. **Coleta sem poll por marker (aposenta o `wait_agent2`):** sessões de bot e
   esperas de `agent wait` do runtime podem devolver
   `unproven/receipt_unavailable`; a coleta canônica é peek único de estado
   `done` + leitura do envelope (sessão do bot ou arquivo `envelope.json` em
   basetemp) nos checkpoints do item 2 — nunca loop de `sleep` buscando marcador
   em janela truncada de leitura (causa medida de stalls de 420–900s em turnos
   já concluídos; destrave por mensagem `--now` do Tier 1 segue como remédio).
   Waits de `chat-send` calibrados pela classe do executor a partir dos actuais:
   Argus 600s, Artifex 900s, Sentinela 900s, Ars 300s, demais 120–240s. ETA
   declarado pelo executor = célula do Aeris para o salto, divergência
   registrada — nunca número inventado no aceite.

## 12. Ritual das 23:30 — Aeris coleta, Tier 1 higieniza

Aeris é membro **transversal**: não participa necessariamente do ciclo
decisório, não bloqueia entregas e não substitui o Ars. Em paralelo às missões,
ele mantém a coletânea longitudinal da equipe — logs, tempos por hop (ETA
estimado × real), resultados de watchdog/snapshots, anomalias e padrões — em
formato diário compacto (JSONL + digest com os **principais marcos do dia**
destacados), para avaliação sob demanda ou automatizada às **23:30**.

Às 23:30, sobre a entrega dele, o **Tier 1 higieniza e otimiza as memórias da
equipe**: distila fatos repetidos ou inchados (começando pela memória da líder),
atualiza o substrato, corrige o processo onde a coletânea nomeou deficiência e
registra o fato do dia. Capacidades ainda não provadas (ex.: o Artifex como
executor de código de produto) **se revelam longitudinalmente nesses logs** — o
ETA real contra o estimado, o retrabalho e os erros por salto são a medida,
nunca a impressão. Deficiência nomeada às 23:30 vira tratamento na sessão
seguinte, não comentário arquivado.

Ordem do ritual: Aeris coleta (23:30) → digest com marcos/anomalias →
Kunstwollen converte os padrões recursivos em cenários preditivos registrados
para backtest → Tier 1 higieniza memórias e trata as nomeações → ledger de
calibração das 23:59 lê o dia já tratado.

### Invariante de memória Orca 1.4.308 (`union-merge`) e teto de 240 chars

- **Nunca deletar/reescrever linhas `· from:` externamente:** o daemon do Orca
  `1.4.308` sincroniza `MEMORY.md` por union-merge linha a linha — remoções
  feitas fora do chat do bot são re-injetadas e duplicam entradas anteriores.
  Linhas `· from:` são imutáveis por terceiros.
- **Teto estrito de 240 caracteres:** toda nova entrada adicionada em
  `MEMORY.md` tem no máximo 240 caracteres (marco + ponteiro); detalhes
  episódicos e históricos vão para `memory/YYYY-MM.md` ou `memory/<topico>.md`.
- **Compactação nativa e auditoria:** compactação de linhas `· from:` antigas
  ocorre apenas dentro do chat próprio do bot; a higiene automatizada é
  verificada por `python scripts/ops/orca_bridge.py memory-audit --json`.

**Governança das frases-essência (Tier 1):** cada membro carrega no índice
pré-sessão (MEMORY.md) a frase-símbolo do próprio nome — o menor substrato
mínimo da sua essência, referência para o comportamento antes de qualquer regra
enumerada. **A frase-essência é lida antes de iniciar qualquer salto** e serve
como critério de auto-verificação: se a ação em curso contradiz a frase, o salto
é parado e reavaliado. Na higienização das 23:30 o Tier 1 revisa se cada frase
ainda _prevê_ o comportamento do membro; frase que deixou de prever é reescrita
na higienização (substrato vivo, nunca slogan fossilizado).

**Gatilho de guarda do Aeris (exceção de segurança à pirâmide):** transversal
não decide nem bloqueia — mas **alerta**. Se detectar travamento (turno sem
reply além de ETA+2σ), degradação (watchdog/probes falhando, erros repetidos) ou
anomalia crítica, ele avisa o Tier 1 **direto**, por reply ao terminal-mailbox
canônico, no ato. É o canal que mitiga o ponto único da líder: alertar não é
decidir — quem trata continua sendo a cadeia, e a decisão continua no nó
competente. **O canal Aeris↔Tier 1 é direto por desenho:** também a coleta e o
digest das 23:30 vão ao mailbox do Tier 1 sem transitar pela líder (cópia
informativa a ela quando operante) — se ela travar, o alerta e a coletânea já
estão fora dela, e o Tier 1 desonera a líder desse tráfego.

### Aeris estimador-consultor (formalizado 2026-12-10, Sprints 4–5)

Transversal fora do ciclo decisório; prevê por classe×executor
(mediana/faixa/método/n/OOD declarados) _antes_ do dispatch, append-only; o
compromisso é do coordinator (divergência só com fator medido distinto do
qualificador embutido na previsão, registrada como `motivo_divergencia`); sem
previsão no timer, vale o fallback caseiro registrado — consultar nunca
bloqueia; publica a janela de status (quem/arquivos/dependências/até quando, TTL
= teto da faixa; expirada = desconhecido); backtest periódico com denominadores
explícitos e spot-check do Ars; retroativo nunca é preenchido por inferência
(`started_at` ausente ⇒ fila/execução null declarados). **Precisão pontual não é
garantida:** a estreia viva reprovou viés/erro nos limiares da régua do Ars (n=3
declarado); os limiares seguem como critério de calibração continuada no
backtest. Instrumento de calibração longitudinal: skill `montecarlo-integrado`
(buckets isomórficos, σ por tipo, tendência TimesFM 2.5 com guarda de
degeneração) — perfil Aeris na própria skill.

### Kunstwollen preditivo-consultor (formalizado 2026-12-12)

Transversal fora do ciclo decisório, espelho temporal do Aeris: onde ele faz
**análise recursiva** do passado (padrões sobre a telemetria), o Kunstwollen faz
**análise preditiva** do futuro próximo — cenários e desdobramentos sistêmicos
de cada fix pelos nós do ecossistema, antevisão pré/durante/pós-task e padrões
de risco nomeados _antes_ do gate. Canais diretos registrados: Virtus
(sistêmica/preditiva), Ars (insumo pré-gate de qualidade — nunca veredito; o
gate continua exclusivo do Ars) e Aeris (loop recursivo→preditivo: consome os
padrões dele e devolve hipóteses registradas para backtest no longitudinal).
Três modos com gatilho explícito por task: **criador ativo** em criação pura
(conceito→artefato; código decorrente vai ao Artifex), **suporte** em execução
alheia (QA embutido em tempo real, subagentes readonly, refinamentos safe só
disjuntos/pós-hop com ciência da Virtus; validação independente continua da
Sentinela) e **analista recursivo-preditivo** no ritual das 23:30. Hipótese dele
entra no mesmo regime do estimador do Aeris: append-only, backtest periódico com
denominadores explícitos, precisão não garantida até denominadores vivos; nunca
bloqueia nem decide — quem trata é a cadeia. Instrumento preditivo: skill
`montecarlo-integrado` (cenários p10–p99 ajustados, minimax-regret, juízes Laya
e VegaML) — perfil Kunstwollen na própria skill; hipóteses derivadas voltam ao
longitudinal do Aeris para backtest no mesmo regime.

**Propagação verificada (fechamento de missão):** ao fechar qualquer missão,
cada membro confirma em uma linha o que registrou na própria memória (fato +
id/artefato); a Virtus consolida nomeando ausências; o Ars verifica como parte
do gate. Registro presumido não conta como propagado — caso fundador: piloto
S5–S7 do Kunstwollen (concluído na memória da Virtus e no longitudinal do Aeris,
ausente na memória dele até o upgrade Tier 1 de 2026-12-12; nomeado pela Virtus
em consolidação).

**Deputado operacional (Ars):** a vice-liderança tem deveres nomeados —
substitui a Virtus com registro na ausência dela; dono da verificação de
propagação (acima), da fila de re-medição independente (snapshot aprovado ×
código vivo; build de produção re-rodado por quem não é o autor) e do spot-check
de denominadores/cobertura no backtest do estimador. Como deputado, o Ars
**desonera a Virtus onde ela é fraca**: verificação de propagação e re-medição
independente são o contrapeso dela (memória/envelope), com registro em item
quando substitui. Título sem deveres é figurativo e não passa na higiene das
23:30.

**Deputado de acabamento (Kunstwollen):** em processo onde ele é parte passiva
(só consultivo no desenho), a Virtus atribui-lhe fatia de acabamento — refino,
linting, clean code, caça a bugs, testagem complementar — em paths
disjuntos/pós-hop com ciência dela. Não é ocupação de tempo ocioso: compensa
diretamente a fraqueza de acabamento do Artifex e amplia por osmose o ROI de
todos (o código refinado volta limpo e testado ao gate). Travas: refino dele é
re-gateado pela Sentinela e gateado pelo Ars como qualquer diff; a KW nunca
gateia o próprio refino e nunca edita a fatia em voo do Artifex (pós-hop ou path
disjunto, sempre).

Blueprint da equipe:
`reports/orca-team-test-2026-12-08/blueprint-equipe-orca-predicao-2026-12-12.md`.

## 13. Aprendizagem por reforço persistente, Devolutório e Arcabouço (agnóstico ao Tier 1)

O loop não pune — **reforça o padrão medido e corrige o desvio nomeado** de
forma persistente e personalizada por papel (`scripts/ops/orca_rl.py` →
`data/orca_rl_ledger.jsonl` → `memory/rl-profile.md`), independente de qual
condutor Tier 1 esteja no comando:

- **Devolutório obrigatório (subida e descida):** toda resposta de membro ou
  consolidado da `Virtus` carrega o bloco `devolutorio` em
  `schemas/orca_handoff_contract.schema.json` (`aprendizado`, `ajuste_sugerido`,
  `propagacao_memoria`, `gatilhos_arcabouco`). O `Ars` verifica o preenchimento
  no gate; o Tier 1 consolida os aprendizados e propaga novas calibrações de
  volta aos homes dos bots.
- **RL proporcional personalizado (`orca_rl.py`):** cada salto gera recompensa
  contínua em `[-1.0, +1.0]` ponderando `verdict_quality`, `contract_integrity`,
  `evidence_rigor`, `eta_calibration` e `devolutorio_compliance` conforme os
  pesos exclusivos do papel (`Ars` prioriza rigor probatório; `Aeris` prioriza
  ETA; `Sentinela` qualidade/rigor; `Artifex` entrega limpa; `Virtus`
  devolutório/coordenação; `Fio` contrato cross-CLI). Acerto vira padrão em
  `top_positive_patterns`; desvio gera `correction_note` curta em
  `memory/rl-profile.md`.
- **Escalonamento determinístico (3× / 6×) + EMA:** repetição da mesma classe de
  desvio **`3x`** escala à `Virtus` e **`6x`** escala ao Tier 1 na higienização
  das `23:30`. Execute `python scripts/ops/orca_bridge.py rl-record ... --sync`
  após cada missão e `rl-status`/`rl-sync` na rotina das `23:30`.
- **Arcabouço Oficial sob Demanda:** registros, contratos, suites e hipóteses
  ficam indexados em `Site/docs/orca-arcabouco-registros.md` e em
  `memory/arcabouco-orca.md` nas 8 casas — consultados **apenas sob arbitragem,
  demanda, palavra-chave ou pesquisa**
  (`orca_bridge.py registry-query --keyword <termo>`).
- **Previsão é hipótese a calibrar, nunca estimativa de entrega:** item
  preditivo (ETA, cenário, `H-KW-01..03`) só vira compromisso com denominadores
  vivos (`n>=5`/célula) e cobertura medida no backtest (`montecarlo-integrado`),
  registrado antes do dispatch.
- **Responsabilidade autopoietica do Tier 1:** por natureza fractal (ascende e
  descende sempre), todo Tier 1 em comando preserva a integridade, calibração RL
  e memória (`memory-audit --json`, teto 240 chars e proteção de linhas
  `· from:`) da Equipe Orca inteira.
- **Reforços medidos na cadeia PMev Fase 7 (`req_0ca3a3b552f6`, 2026-12-14/15;
  análise em `reports/ANALISE-2026-12-15-processo-pmev-fase7-orca.md`):**
  - **Guarda anti-contaminação de template (F1):** envelope reutilizado entre
    missões consecutivas carrega `request_id` e evidências da missão anterior.
    Quem gateia o envelope da líder é o **Tier 1** (o Ars gateia o diff, não a
    prosa): antes de aceitar, o Tier 1 relê contra a missão atual — `request_id`
    pai, ids dos filhos, scan de slots da missão anterior. Defeito tira-se com
    reemissão supersede append-only e declaração, nunca reescrita silenciosa.
  - **`ruff check` ≠ `ruff format --check` (F2):** gate técnico da Sentinela
    inclui `ruff format --check` nos tocados; o pre-commit cobra formato e
    reprova o commit (fail-fast funcionou na integração `a005c5a8`).
  - **Domínio com fonte única + identidade dual declarada (F3):** parâmetro
    externo tem domínio citado uma vez e espelhado nas camadas com fallback
    nomeado; quando um artefato tem identidade interna recomputável e
    fingerprint bruto divergentes, a proveniência carrega os dois **com a
    convenção junto da regra** (o que cada hash identifica).
  - **Omissão nunca injeta (F4):** parâmetro de segurança omitido recusa com
    reason declarado (fail-closed); precedência de reasons documentada na
    docstring e provada por testes de pares sobrepostos.
  - **Hipótese vira medição probe-first (F5):** invariância só se afirma com
    fixture interior/sensível (delta > 0 onde o efeito atua) e números pinados
    com margem declarada — fixture saturada não mede frequência não-saturada.
  - **Fechamento lavra RL antes do envelope (F6):** `rl-record` de todos os hops
    antes do consolidado final da Virtus (anomalia n4 do ritual 23:30 de
    2026-12-14: hops da noite sem evento no ledger).
  - **Orçamento de hops declarado (F7):** cadeias multi-onda consomem
    `hop_count` rápido; o despacho declara `max_hops` por onda (trava anti-loop
    medida: hop 6 ≥ max 6 na onda 3).
  - **Wait curto, coleta por peek (F8):** `agent wait` devolveu
    `unproven/receipt_unavailable` em 3/3 `chat-send` do Tier 1 na missão — wait
    longo é tempo morto; coleta canônica segue peek único + `agent read` nos
    checkpoints (§11.7 reconfirmado).
  - **Carimbos como campos explícitos (F9):** `t_last_reply`/`t_envelope_post`
    vão como campos do envelope (não em prosa) e o Ars confere a presença no
    gate; sem carimbo, pendente-de-registro com bounds — nunca retro-inferido
    (anomalia n1 do ritual 23:30 de 2026-12-14).
  - **Tolerâncias pré-registradas (F10):** limiar numérico de aceite se pinna na
    especificação antes do probe/gate; margem pós-hoc sobre fixture única é
    descritiva, nunca o critério (residual R3/H8 da PMev Fase 7).
  - **Transporte construído, não torcido (F11, sprint 2026-12-15):** waits
    fatiados ≤300s até o deadline único (nunca uma chamada >600s ao vendor),
    leitura escalonando 5→20→100 até o envelope do `request_id` esperado, e
    resend sempre via `--retry-request` com o send id original (o replay
    recupera o recibo/resposta do envio anterior — texto alterado exige envio
    novo, não retry) — waits calibrados por classe (§11.7) são teto de fatia,
    não de chamada única.
  - **Coerência buildinfo×outDir (F12):** `tsBuildInfoFile` mora **dentro** do
    `outDir` que os cleans apagam (ou fora de diretório limpo junto das saídas
    fora dele); buildinfo órfão sobrevive à limpeza e o build incremental
    acredita em saídas que não existem (TS6305 medido: 374→17→0 com a coerência
    restaurada + `--force` uma vez).

## 14. Referências medidas

- Operação Espelho + Correção 4: `reports/orca-team-test-2026-12-08/` (report.md
  e fractal-run.md) no Site.
- Arcabouço Oficial sob Demanda & Links: `docs/orca-arcabouco-registros.md` e
  `docs/orca-team-links.md`.
- Motor RL & Ledger Persistente: `scripts/ops/orca_rl.py` e
  `data/orca_rl_ledger.jsonl`.
- Dossiê Cross-Harness & Telemetria:
  `reports/agent-calibration/dossie-calibracao-pos-seq107-2026-12-13.md`.
- Protocolo na casa da líder: `~/.orca/bots/virtus/memory/substrato-minimo.md`,
  `memory/rl-profile.md`, `memory/arcabouco-orca.md` e
  `memory/mailbox-protocol.md`.
- Matriz de MCPs por papel: `~/.orca/bots/virtus/memory/mcp-architecture.md`.
