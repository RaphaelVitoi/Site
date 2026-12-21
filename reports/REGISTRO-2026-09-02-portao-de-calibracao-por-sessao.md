---
id: registro-2026-09-02-portao-de-calibracao-por-sessao
tipo: relatorio
escopo: Site
ecossistema: nexus-sota
autor: claude@opus-5
criado_em: 2026-09-02T06:20-03:00
atualizado_em: 2026-09-02T06:20-03:00
commit_inicio_auditoria: 6ab62bf33183d444da898710f1df0fc5bcd3fdfd
classes: [interno, medido, governanca]
caminhos:
  - CLAUDE.md
  - reports/agent-calibration/README.md
  - .claude/agent-memory/chico/HANDOFF_LATEST.md
  - scripts/ops/New-AgentCalibrationDailyEvidence.ps1
  - scripts/ops/Register-AgentCalibrationFeedback.ps1
  - scripts/ops/Register-AgentCalibrationDailyTask.ps1
  - tests/test_calibracao_portao_por_sessao.py
config_medida:
  congelada_em: '2026-11-13'
  raiz: /home/user/Site
  branch: master
  so: Linux
  distribuicao: Ubuntu 24.04.4 LTS (container remoto, nao a maquina do operador)
  python_da_suite: '3.12.3'
  pwsh: 7.x
  suite_antes: 778 passed, 7 skipped, 0 failed
  suite_depois: 785 passed, 7 skipped, 0 failed
  estado_real_do_portao: 2 de 3 sessoes com feedback; falta 1
verificado:
  - >-
    Decisao do Tier 0, literal: a unidade de contagem do portao de suficiencia
    era o DIA e passou a ser a SESSAO. A metrica que autoriza avaliacao e o
    numero de SESSOES DISTINTAS com feedback, minimo tres. Tres feedbacks numa
    mesma sessao permanecem sendo DADO -- retidos e reportados como densidade
    -- mas nao abrem o portao sozinhos.
  - >-
    Definicao operativa de sessao, tambem do Tier 0: do inicio ao fim de um
    trabalho. Compactacao de contexto NAO encerra sessao, e sessao pode
    atravessar a meia-noite. Isso deixou de ser semantica e virou integridade
    do portao: sob contagem por sessao, uma sessao partida ao meio vira DUAS na
    contagem e abriria calibracao com evidencia de uma origem so.
  - >-
    A deteccao de sessao partida foi implementada e medida: cada feedback pode
    declarar `session_started_at`, e um mesmo session_id com mais de um valor
    declarado marca a sessao como inconsistente, que entao NAO conta para o
    limiar. Campo opcional, para nao invalidar os registros ja gravados.
  - >-
    A contagem e acumulativa e nao expira, conforme a instrucao "dados nao
    morrem por ausencia de sessao no dia". O universo e o ledger inteiro desde
    a ultima calibracao; o dia apenas seleciona quais sessoes tiveram atividade
    para o relatorio daquela corrida. Guard cobre tres sessoes espalhadas por
    tres dias diferentes: o portao abre.
  - >-
    Gatilho definido pelo Tier 0: aviso PROATIVO no instante em que o limiar e
    atingido, se nao houver tarefa em andamento; a corrida diaria das 23:59 e
    LASTRO de auditoria, nao gatilho, e grava a evidencia do dia inclusive
    quando insuficiente.
  - >-
    Sete guards herméticos em tests/test_calibracao_portao_por_sessao.py, todos
    verdes, cobrindo: tres sessoes abrem; uma sessao com tres feedbacks nao
    abre mas registra densidade; sessoes de dias diferentes acumulam; sessao
    que atravessa a meia-noite continua sendo uma; sessao partida nao conta;
    feedback sem session_id nao conta; dia sem sessao nao apaga evidencia.
  - >-
    Bug real encontrado e corrigido durante a construcao, achado pelo proprio
    guard: `$records = if (...) { ... }` desembrulha array vazio para $null em
    PowerShell, e sob StrictMode `.Count` em $null estoura. O caso "dia sem
    feedback" quebrava com "The property 'Count' cannot be found on this
    object". Corrigido com @() externo, com o motivo escrito no codigo.
  - >-
    Estado real medido apos a mudanca: DUAS sessoes com feedback
    (codex-site-2026-09-01-prioridade e
    claude-opus5-site-2026-09-02-integridade), falta UMA para o limiar. O
    registro literal exigido permanece "dados insuficientes -- nenhuma
    calibracao planejada".
  - >-
    Divergencia de texto resolvida por decisao do Tier 0 no mesmo dia: o
    CLAUDE.md SS8.3 e o README diziam "nota inteira de 0 a 10", enquanto o
    script sempre validou [decimal] e o ledger ja guardava 7.5 e 0.8 sem
    arredondamento. Era a PROSA que estava errada, nao o comportamento. Os dois
    textos foram alinhados ao medido: nota aceita decimal e e gravada literal,
    sem arredondamento e sem conversao de escala. Nenhuma linha de codigo
    precisou mudar, porque o codigo ja estava certo.
  - Suite completa em 785 aprovados, 7 pulados, zero falhas; ruff check limpo.
nao_verificado:
  - >-
    INFERENCIA MINHA, DECLARADA PARA PODER SER VETADA: contar as sessoes
    "desde a ultima calibracao registrada" nao foi pedido explicitamente. Sem
    algum criterio de reinicio, porem, o portao ficaria permanentemente aberto
    a partir da terceira sessao, o que contradiz a intencao de calibrar a cada
    tres. Implementei o reinicio por marco de calibracao e deixei o filtro
    isolado numa variavel para ser removido em uma linha. Nenhum registro de
    tipo `calibration` existe ainda no ledger, entao hoje o comportamento e
    identico ao de contagem absoluta.
  - >-
    Register-AgentCalibrationDailyTask.ps1 NAO foi registrado: Register-ScheduledTask
    exige Windows e nao existe neste host. Rodado em -WhatIf, ele descreve o
    plano e sai com status "NAO REGISTRADO", em vez de fingir agendamento. A
    tarefa das 23:59 portanto NAO esta ativa -- precisa ser registrada na
    maquina do operador.
  - >-
    Por ser TAREFA AGENDADA, esse script exige revalidacao em Windows
    PowerShell 5.1 real antes de release, conforme CLAUDE.md SS1.1. A bateria
    substituta cobre bytes, parse no 7 e construtos exclusivos do 7, mas nao
    alcanca cmdlet ou parametro inexistente na 5.1 -- e New-ScheduledTaskAction,
    New-ScheduledTaskTrigger e Register-ScheduledTask sao exatamente essa
    classe de risco.
  - >-
    O aviso proativo esta especificado na governanca como obrigacao do agente,
    e NAO como automacao verificavel. Nao ha guard que reprove um agente que
    deixe de avisar. E norma, nao mecanismo.
  - >-
    Os registros ja gravados no ledger nao tem `session_started_at`, entao a
    deteccao de sessao partida nao se aplica retroativamente a eles. A
    propriedade so vale para o que for gravado daqui em diante.
  - >-
    O aviso proativo depende de o agente perceber o limiar. Se a proxima sessao
    nao consultar New-AgentCalibrationDailyEvidence.ps1, ela pode fechar as tres
    sessoes sem que ninguem avise. O HANDOFF_LATEST abre com essa instrucao,
    mas instrucao lida por humano ou agente nao e garantia executavel.
---

# O portão de calibração passa a contar sessões

## O que mudou, e por decisão de quem

A regra anterior exigia **três feedbacks no mesmo dia, em duas ou mais
sessões**. O Tier 0 trocou a unidade:

> a métrica pra avaliação são ao menos 3 sessões com feedback/nota

Três feedbacks numa mesma sessão **também são dado** — ficam retidos e
reportados como densidade —, mas não abrem o portão sozinhos. Uma origem só não
é recorrência.

## A definição que virou integridade

Sessão vai do **início ao fim de um trabalho**, e **compactação de contexto não
a encerra**. Sob a regra antiga isso era semântica; sob contagem por sessão
virou risco direto:

> uma sessão partida ao meio vira **duas** na contagem, e abriria calibração com
> evidência de uma origem só.

Por isso cada feedback pode declarar `session_started_at`. Dois valores
distintos sob o mesmo `session_id` marcam a sessão como partida, e **ela não
conta** até a origem ser reconciliada. Campo opcional, para não invalidar o que
já está gravado.

## Dados não morrem

A contagem **acumula e não expira**. O universo é o ledger inteiro desde a
última calibração; o dia apenas seleciona quais sessões tiveram atividade
naquela corrida. Três sessões espalhadas por três dias diferentes abrem o
portão — há guard para exatamente isso.

## O gatilho

| Papel | Mecanismo |
| :--- | :--- |
| **Gatilho** | aviso proativo no instante em que o limiar bate, se não houver tarefa em andamento |
| **Lastro** | corrida diária às 23:59, que grava a evidência inclusive quando insuficiente |

O aviso pega o contexto quente; o agendamento garante trilha nos dias em que
nada abre.

## O guard achou um defeito de verdade

Escrevi o teste do caso "dia sem feedback" e ele reprovou com *"The property
'Count' cannot be found on this object"*. Não era o teste: `$x = if (...) { @() }`
**desembrulha array vazio para `$null`** em PowerShell, e sob `StrictMode` o
`.Count` estoura. O motivo ficou escrito no código, ao lado do `@()` que
corrige.

## Estado real, agora

Duas sessões com feedback — `codex-site-2026-09-01-prioridade` e
`claude-opus5-site-2026-09-02-integridade`. **Falta uma.** O registro literal
exigido continua sendo `dados insuficientes — nenhuma calibração planejada`.

E a tarefa das 23:59 **não está ativa**: `Register-ScheduledTask` exige Windows.
Rodado em `-WhatIf`, o script descreve o plano e sai com `NAO REGISTRADO`, em
vez de fingir que agendou.
