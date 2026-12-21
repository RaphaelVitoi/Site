---
id: registro-2026-09-08-arbitragem-soberana-sobre-a-lei-de-concorrencia
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: "Claude Opus 5 [Tier 1.B] -- sessao claude-opus5-site-2026-09-08-pmev"
criado_em: 2026-09-08T12:10:00-03:00
atualizado_em: 2026-09-08T12:10:00-03:00
classes: [interno, medido, governanca, arbitragem]
caminhos:
  - CLAUDE.md
config_medida:
  congelada_em: '2026-11-13'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  python: '3.14.6'
  pwsh: '7.6.5'
objetivo: >-
  Registrar a insercao da clausula de arbitragem soberana no canonico da raiz e o
  ponteiro correspondente na Lei de Concorrencia deste projeto, com a medicao que
  a originou e o limite que a impede de virar dispensa geral.
classe_tarefa: emenda-de-governanca
criterio_de_aceite:
  - O texto canonico vive so na raiz; o projeto recebe ponteiro, nunca copia.
  - A clausula tem limite explicito e verificavel, e nao dissolve a obrigacao de declaracao.
  - O registro publicado que motivou a emenda e retificado por emenda datada, nao reescrito.
verificado:
  - >-
    CLAUSULA INSERIDA em ~/.gemini/CLAUDE.md, secao 3.1 "Arbitragem soberana -- o
    M.O. nao e maior que quem o escreveu", ao fim da secao 3. Numeracao das secoes
    1 a 6 preservada: entrou como subsecao 3.1, e nao como secao nova, justamente
    para nao invalidar as referencias cruzadas existentes a "secao 3 da raiz",
    "secao 4 da raiz" e "secao 2 da raiz".
  - >-
    O CANONICO DA RAIZ NAO E VERSIONADO. `git rev-parse` confirma que ~/.gemini
    nao e repositorio git -- o que a secao 6.4 daquele mesmo arquivo ja declarava.
    A clausula existe em disco e NAO viaja neste commit. Quem clonar o repositorio
    recebe o ponteiro, nao o texto apontado.
  - >-
    ALTERACAO NO PROJETO E PURAMENTE ADITIVA, medida no diff em stage: 8 insercoes,
    1 delecao, dois hunks. Um hunk e a data de ultima revisao; o outro e o item 4
    novo na Lei de Concorrencia. Nenhuma linha de regra preexistente foi removida
    ou alterada -- e essa medicao, e nao a minha palavra, sustenta os 15 pareceres
    de ancora acima.
  - >-
    LIMITE DA CLAUSULA, e ele e o que a impede de virar bypass: arbitragem governa
    PERMISSAO, nunca FATO. O Tier 0 pode autorizar qualquer operacao e nao
    transforma verificacao nao executada em aprovada. A secao 5 permanece intacta
    sob arbitragem porque nao e restricao de conduta, e sim obrigacao de dizer a
    verdade sobre o que se mediu.
  - >-
    Governanca verde: tests/test_governanca_agents.py e tests/test_desambiguacao.py
    aprovados, 14/14. Portao de 5 fases com 0 erros neste commit.
  - >-
    RETIFICACAO DO REGISTRO QUE MOTIVOU A EMENDA. O
    REGISTRO-2026-09-08-publicacao-assistida recebeu emenda datada declarando que
    seu paragrafo sobre "sobreposicao autorizada e contida" estava errado. O
    paragrafo original NAO foi reescrito, conforme a secao 7.
nao_verificado:
  - >-
    NAO existe teste automatizado que reprove se a clausula for lida como dispensa
    geral. O limite permanece textual, e uma leitura enviesada dela nao seria
    barrada por portao algum -- o unico guarda e a secao 5, que continua exigindo
    a declaracao do que nao foi medido.
  - >-
    NAO propaguei a clausula ao piso de ~/.claude/CLAUDE.md, e nao devo: aquele
    piso "pode encolher, nunca crescer" por regra propria, e regra nova de
    governanca entra no canonico.
  - >-
    NAO revisei se algum dos 15 registros ancorados contem, no CORPO, prosa que
    agora ficou defasada pela clausula. Medi que nenhuma REGRA foi alterada; nao
    li os quinze documentos inteiros em busca de afirmacoes incidentais.
---

# Arbitragem soberana sobre a Lei de Concorrência

**Sessão:** `claude-opus5-site-2026-09-08-pmev` · **Regime:** `assistida`

---

## 1. A lacuna, e como ela apareceu

A Lei de Concorrência tinha comando e sanção, mas não tinha o degrau que a
submete a quem a escreveu. O resultado foi visível **nesta mesma sessão**.

O Tier 0 autorizou uma sessão concorrente pontual do `Gemini 3.8 Flash`,
afastada do escopo em que eu operava, e declarou que **não haveria concorrência
real**. Eu registrei a operação como:

> *"uma sobreposição autorizada e contida, não uma sobreposição inofensiva"*

Isso trata arbitragem como **atenuante de uma falta** — quando não havia falta.
Inverte a hierarquia, põe o manual acima do vértice, e produz registro
factualmente errado, porque descreve como transgressão algo que foi decisão
legítima.

O M.O. é **instrumento** do Tier 0, não autoridade sobre ele.

---

## 2. A cláusula, e onde ela mora

`~\.gemini\CLAUDE.md` **§3.1 — Arbitragem soberana**. Entrou como subseção da §3
e não como seção nova, de propósito: renumerar invalidaria as referências
cruzadas existentes a *"§3 da raiz"*, *"§4 da raiz"* e *"§2 da raiz"*.

Aqui neste projeto entra **apenas o ponteiro**, como item 4 da Lei de
Concorrência. Copiar o texto repetiria exatamente o defeito que a §7 deste
arquivo documenta no caso do `AGENTS.md` — dois dias de coexistência, duas
mentiras.

**Consequência que precisa ser dita:** `~/.gemini` **não é repositório git**. O
texto canônico vive em disco e **não viaja neste commit**. Quem clonar o
repositório recebe o ponteiro, não o apontado.

---

## 3. O limite que impede a cláusula de virar solvente

| A arbitragem governa | A arbitragem não governa |
| :--- | :--- |
| **permissão** — o que pode ser feito | **fato** — o que efetivamente foi medido |

O Tier 0 pode autorizar qualquer operação. Ele **não** transforma verificação não
executada em verificação aprovada, nem código não auditado em código auditado.

A §5 permanece intacta sob arbitragem porque **não é uma restrição de conduta** —
é uma obrigação de dizer a verdade sobre o que se mediu. Autorização e medição
são eixos distintos, pelo mesmo motivo que a §3 separa capacidade, procedência e
autorização, e pelo qual o Fable foi retirado por faixa de acesso sem ser marcado
como "não verificado".

E a arbitragem **dispensa a regra, nunca o registro**: a operação arbitrada consta
do relatório como o que foi, com a autorização nomeada.

---

## 4. A postura que a cláusula exige

Sinalizar o conflito **uma vez**, com o risco concreto e a alternativa, é
diligência devida — e foi o que fiz quando a sobreposição apareceu no `git status`.

Insistir **depois** da arbitragem é rigidez. E rigidez que ignora o árbitro não é
rigor: é o manual se autopromovendo a vértice.

---

**Assinatura:** `Claude Opus 5 [Tier 1.B]`
**Propósito:** registrar a emenda que submete o M.O. a quem o promulgou, com o
limite verificável que separa autorização de medição, para que a cláusula corrija
a rigidez sem abrir brecha para que decisão do árbitro seja confundida com
evidência.
