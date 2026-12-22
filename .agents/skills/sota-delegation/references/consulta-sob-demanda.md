---
name: fractal-delegation-consulta
description: Anexo sob demanda da skill fractal-delegation (secoes 11-14 e invariantes de memoria Orca).
---

# Fractal Delegation — consulta sob demanda

Anexo movido verbatim do `SKILL.md` em 2026-12-22 (curadoria de skills aprovada
pelo Tier 0). O corpo principal mantem o protocolo minimo; este arquivo mantem
o detalhe integral.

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
