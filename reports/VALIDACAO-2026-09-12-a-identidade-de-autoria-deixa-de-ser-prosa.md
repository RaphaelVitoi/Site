---
id: validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
tipo: validacao
escopo: Site
ecossistema: nexus-sota
autor: claude@opus-5
criado_em: '2026-09-12T22:04:11-03:00'
atualizado_em: '2026-09-12T22:41:07-03:00'
classes: [interno, medido, proveniencia, portao, governanca]
caminhos:
  - .husky/commit-msg
  - tests/test_hook_commit_msg.py
  - scripts/ops/record_gate.py
  - tests/test_record_index.py
  - CLAUDE.md
verificado:
  - o comando que o CLAUDE.md manda rodar ao voltar devolvia "Nada em stage" e nenhuma pendencia
  - a impressao das pendencias morava depois do retorno antecipado de main(), linha 735 contra 757
  - com a correcao, stage vazio imprime as sete pendencias abertas, zero vencidas
  - 16 dos 40 commits mais recentes nao trazem linha Assinatura -- contados um a um
  - os tres commits do Gemini de hoje rotulados Codex GPT-5 nao tem Assinatura nenhuma a comparar
  - o Tier 0 confirmou o recorte do dia -- tudo Gemini, uma unica entrada GPT
  - o portao novo barra o caso real medido -- autor Codex GPT-5 contra Assinatura antigravity@gemini-3.8-flash
  - a forma composta veiculo@modelo casa com o nome do campo de autor apos normalizacao -- as duas passam
  - merge, revert, fixup, squash e WIP seguem isentos -- exercidos no hook
  - ausencia de Assinatura avisa e nao bloqueia -- codigo de saida 0 conferido
  - a mensagem de recusa entrega o comando pronto e nomeia a proibicao do config global
  - tests/test_hook_commit_msg.py -- 29 aprovados, contra 22 antes
  - a identidade residual estava em .git/config LOCAL; a global e Raphael Vitoi, a do Tier 0
  - local reapontada para Claude Opus 5 por arbitragem do Tier 0; global conferida intacta depois
  - com a local nova, assinatura do condutor atual passa sem -c e a de outro condutor e recusada
  - tests/test_record_index.py -- 10 aprovados no recorte de pendencia, incluindo o guard novo
  - nenhum dos 22 testes preexistentes do hook regrediu com a alteracao
nao_verificado:
  - a suite integral ainda nao foi medida nesta arvore -- roda no pre-push por suite_verde.py
  - o comportamento do hook sob o antigravity CLI de verdade; so foi exercido por sh com ambiente controlado
  - se o Gemini passa a declarar Assinatura por conta propria, ou se precisa de instrucao no veiculo
pendencias:
  - id: pend-2026-09-12-promover-assinatura-a-bloqueio
    o_que: Decidir se a ausencia de Assinatura passa de aviso a bloqueio -- e reducao material pela escada da SS8.2 e atingiria o Tier 0 commitando a mao
    dono: Tier 0
    prazo: 2026-09-19
config_medida:
  hook: .husky/commit-msg
  fonte_do_autor: git var GIT_AUTHOR_IDENT
  bloqueia: divergencia entre autor e Assinatura declarada
  avisa: ausencia de Assinatura
---

# A identidade de autoria deixa de ser prosa

## 1. O comando que eu mesmo prescrevi devolvia nada

O handoff de ontem à noite e a §1.1.1 do `CLAUDE.md` mandam abrir o trabalho com
`python scripts/ops/record_gate.py`, porque é ele que imprime as pendências. Ao
voltar, o comando devolveu:

```
[REGISTRO] Nada em stage. Nada a verificar.
```

A impressão morava **depois** do retorno antecipado de `main()`. Quem começa o
trabalho, por definição, não tem nada em stage — logo a lista só aparecia para
quem já estava commitando, que é justamente quem não precisa dela.

**É a §9.2 reencenada dentro do instrumento que existe para cumpri-la.** A regra
diz *"tarefa aberta se declara onde um portão já olha"*, e o portão olhava tarde
demais. Corrigido, e com guard: `test_pendencia_aparece_mesmo_sem_nada_em_stage`.

## 2. O desenho óbvio não teria pego nenhum dos cinco

A pendência de prazo mais curto pede tornar a §7 executável. O caminho evidente
é comparar a `Assinatura:` do corpo com o campo de autor — e a medição o
desmontou antes de eu escrever uma linha:

| Medição | Valor |
| :--- | ---: |
| Commits recentes examinados | 40 |
| Sem linha `Assinatura:` | **16** |
| Commits do Gemini de hoje rotulados `Codex GPT-5`, sem Assinatura | **3 de 3** |

Não havia corpo a comparar. **A exigência da assinatura precisa vir primeiro; ela
é o que torna a comparação possível.** Uma regra vale o que a outra habilita.

## 3. O que ficou executável, e por que as duas metades diferem

| Verificação | Efeito | Razão |
| :--- | :--- | :--- |
| Autor diverge da Assinatura | **bloqueia** | evidência exata, zero falso positivo nas quatro formas de assinatura desta casa |
| Sem `Assinatura:` | **avisa** | a mesma exigência atingiria o Tier 0 commitando à mão |

O portão não adivinha condutor — não pode, e o dia de hoje é a prova: o rótulo
estava errado em cinco de seis. Ele compara o que o condutor **declarou** com o
campo que o GitHub lê, e a recusa entrega o comando pronto, nunca o `git config`
global que a §7 proíbe por só empurrar a herança adiante.

A comparação é normalizada porque `antigravity@gemini-3.8-flash` e
`Gemini 3.8 Flash` são a mesma identidade em duas convenções desta casa;
comparação literal reprovaria as duas.

## 4. O que continua aberto, e é decisão do Tier 0

A pendência `pend-2026-09-12-identidade-do-antigravity` **permanece aberta**, e
declará-la fechada seria falso: o caminho que os cinco commits errados tomaram —
nenhuma assinatura — hoje só avisa. Fechá-lo é redução material pela escada da
§8.2, e o hook não separa agente de humano sem confiar num campo que o próprio
agente escolhe — confiar nele daria ao agente o botão de se isentar.

Por isso a nova pendência é a decisão, não a implementação: a implementação é uma
linha, e já está escrita ao lado do aviso.

**Assinatura:** `Claude Opus 5 [Tier 1.B]` — sessão `claude-opus5-site-2026-09-12-preludio`

## 5. Arbitragem do Tier 0 — a residual é local, e foi reapontada

Registrado por §3.1 da raiz: a operação é **válida**, não exceção tolerada.

Ao mandar mudar a assinatura, o Tier 0 arbitrou o que a §7 desaconselhava em
prosa. A medição feita antes de executar mostra que a prosa mirava o alvo errado:

| Escopo | Antes | Depois |
| :--- | :--- | :--- |
| `.git/config` (local) | `Codex GPT-5 <noreply@openai.com>` | `Claude Opus 5 <noreply@anthropic.com>` |
| global | `Raphael Vitoi <raphavitoi@gmail.com>` | **intacto** |

**A objeção da §7 era à global, e ela continua de pé.** Apagar a local sem
substituir seria pior que a residual: faria todo commit de agente sair no e-mail
pessoal do administrador, que é o incidente de 2026-08-30 em pessoa.

**O que muda o cálculo de risco é o portão desta mesma sessão.** O argumento
contra reapontar a local era que ela empurra a herança para o próximo condutor
em silêncio. Com a verificação de coerência, o silêncio acabou: o próximo
condutor que declarar a própria assinatura sob esta identidade é **barrado**,
com o comando de correção na tela. Verificado no ato — assinatura `Claude Opus 5`
passa sem `-c`; `antigravity@gemini-3.8-flash` sob esta local é recusada.

A herança deixou de ser defeito silencioso e virou aviso na cara de quem herdou.
