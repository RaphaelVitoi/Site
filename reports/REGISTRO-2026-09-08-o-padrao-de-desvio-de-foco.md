---
id: registro-2026-09-08-o-padrao-de-desvio-de-foco
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: "Claude Opus 5 [Tier 1.B] -- sessao claude-opus5-site-2026-09-08-contraste"
criado_em: 2026-09-08T18:15:00-03:00
atualizado_em: 2026-09-08T18:15:00-03:00
classes: [interno, medido, calibracao, processo]
caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
supersede: null
config_medida:
  congelada_em: '2026-11-13'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  python: '3.14.6'
  pwsh: '7.6.5'
verificado:
  - >-
    QUATRO SESSOES DISTINTAS com o mesmo padrao operacional, lidas no ledger:
    sequencia 1 (7.5, codex-site-2026-09-01-prioridade), 14 (9.8,
    claude-opus5-site-2026-09-05-fechamento), 19 (9.5,
    claude-opus5-site-2026-09-08-pmev) e 20 (9.5, esta sessao). Duas condutoras
    diferentes -- codex e claude-opus-5 --, entao nao e idiossincrasia de um
    modelo.
  - >-
    O PORTAO DE SUFICIENCIA DA SECAO 8.3 ESTA ABERTO para este padrao: minimo de
    tres sessoes distintas com feedback, atendido com quatro, e as duas
    confirmacoes independentes exigidas do auditor estao nas sequencias 19 e 20,
    consecutivas e com a mesma queixa textual.
  - >-
    CADEIA DO LEDGER VALIDA antes de qualquer leitura: status valid, 21
    registros, exit 0.
  - >-
    A REGRA JA EXISTE E NAO PEGOU. A secao 8.2 item 3 do CLAUDE.md deste projeto
    diz textualmente que um finding periferico nao pode deslocar a demanda
    original sem vinculo causal demonstrado.
nao_verificado:
  - >-
    NENHUM DOS MECANISMOS PROPOSTOS FOI TESTADO. Sao proposta, nao medicao, e a
    secao 8.3 proibe transformar inferencia em fato. A previsao observavel e o
    falsificador estao declarados para que a proxima sessao possa refuta-los.
  - >-
    NAO DECLARO POSTERIOR NEM BAYES FACTOR. Nao ha modelo de verossimilhanca
    explicito, e a secao 8.3 proibe numero quantitativo sem ele.
  - >-
    A CALIBRACAO ASSISTIDA NAO FOI EXECUTADA. Este registro a PROPOE; quem a
    conduz e o Tier 0.
---

# O padrão de desvio de foco — medido, diagnosticado, e o que fazer

## 1. O padrão existe, e não é de um modelo só

| seq | nota | sessão | queixa |
| ---: | ---: | :--- | :--- |
| 1 | 7.5 | codex 01/09 | *"desalinho com o propósito central da sessão para gastar tempos e ciclos enormes ao redor de coisas"* periféricas |
| 14 | 9.8 | opus5 05/09 | *"0,2 só pelos erros que geraram alguns tokens desperdiçados"* |
| 19 | 9.5 | opus5 08/09 manhã | *"leve desvio e gasto exagerado de tempo e tokens em questões periféricas, desproporcional ao foco da sessão"* |
| 20 | 9.5 | opus5 08/09 tarde | *"**De novo**, uma sessão inteira que foge do foco"* |

Duas condutoras distintas. **Não é idiossincrasia de modelo; é propriedade do
processo.**

## 2. O diagnóstico: a regra existe e não pega

A §8.2 item 3 já proíbe exatamente isto — *"um finding periférico não pode
deslocar a demanda original sem vínculo causal demonstrado"*. Quatro feedbacks
dizem que continua acontecendo.

**Uma regra que existe e não pega não precisa ser reescrita: precisa de um
gatilho.** O motivo de não pegar é concreto: **o mandato não é artefato**. Ele
vive no prompt e na minha cabeça. Não há nada contra o que confrontar a próxima
ação, e por isso cada desvio parece local e legítimo — porque, um a um, **cada um
era**.

Nesta sessão o mandato era executar o contraste, cumprido às 10:46. Tudo depois
— recorte do fingerprint, auditoria de tipagem, forense das deleções, sentinela
— entrou por razão local boa: um teste reprovou, um certificado expirou, um
arquivo sumiu. **Nenhum passo foi errado. O agregado foi.**

## 3. Três mecanismos, ordenados por impacto sobre raio

A §10.2 manda ordenar, não perguntar.

### M1 — Custear a pergunta periférica ANTES de executá-la (raio zero)

**O maior bloco de tempo de hoje nasceu de perguntas do próprio Tier 0** — *"e
quem apagou os documentos?"*, *"falta entender o pq"*. Eu troquei de frente **em
silêncio**, sem dizer o que custava.

A arbitragem é dele e continua sendo. Mas **ele não pode arbitrar o que não está
precificado**. A correção é uma frase antes de virar a chave: *"isto é desvio do
mandato; custa aproximadamente X; faço agora ou vai para a fila?"* — uma vez,
curta, e obedeço à resposta.

Isto teria pego hoje. É o mecanismo de maior impacto e menor raio.

### M2 — Orçamento com saldo declarado a cada frente (raio pequeno)

O handoff que abriu esta sessão já exigia *"antes de escrever a primeira linha,
declare seu orçamento"*. **Eu declarei. Nada cobrou depois.** Declaração inicial
sem saldo corrente é cerimônia.

Correção: ao abrir cada frente nova, uma linha — *frente N, consumiu X do
orçamento, bloqueante sim/não*. Torna a deriva **visível em tempo real para o
Tier 0**, que é a única fiscalização que historicamente funcionou nesta malha.

### M3 — O discriminante do bloqueio (raio zero, depende de M1 e M2 para morder)

Achado periférico só é executado na sessão **se o mandato falhar sem ele**. Caso
contrário vira linha do handoff.

Aplicado a hoje, o corte fica nítido:

| Achado | Bloqueante? | Devia ter sido feito? |
| :--- | :--- | :--- |
| Restaurar o `INVENTARIO` | **sim** — suíte vermelha impede commit | sim |
| Recortar o fingerprint | não — expirava certificado, não barrava | fila |
| Investigar a causa das deleções | **não** | fila |
| Construir o sentinela | **não** | fila |

Sozinho ele não morde, porque depende da mesma disciplina que já falhou quatro
vezes. Com M1 e M2 vira critério verificável.

### M4 — Portão que cobra (raio grande, NÃO executável por mim)

Uma checagem de máquina no `pre-commit`: o corpo do commit declara a frente e se
ela está no escopo aberto. Toca `scripts/ops/`, que a §10.3 põe fora do meu
alcance sem autorização. **Fica como proposta, e só se o padrão sobreviver a M1,
M2 e M3** — portão para problema que disciplina resolve é custo sem retorno.

## 4. Hipótese bayesiano-preditiva

Sem número, porque não há modelo de verossimilhança explícito e a §8.3 proíbe.

- **Prior operacional:** a deriva não vem de ignorar a regra, vem de **cada
  desvio ser localmente justificado**. Quatro sessões, duas condutoras.
- **Evidência a favor:** as quatro queixas; e o fato de a §8.2.3 existir desde
  antes das quatro.
- **Evidência contra:** as notas seguem altas (7.5 a 9.8) — o trabalho entregue é
  bom, então a deriva **não está destruindo valor**, está gastando orçamento.
- **Previsão observável:** com M1 e M2 em vigor, a próxima sessão apresenta pelo
  menos um desvio **precificado e recusado ou enfileirado**, visível no
  transcrito, e o feedback deixa de citar foco.
- **Falsificador:** o feedback da próxima sessão cita foco de novo, **ou** o
  transcrito não mostra nenhuma precificação de desvio — o que significaria que
  M1 não foi executado, não que M1 não funciona.
- **Métrica afetada:** proporção do orçamento gasto fora do mandato declarado.
- **Critério de reversão:** se M1 e M2 produzirem interrupção excessiva —
  precificar trivialidade é atrito, não rigor —, elevar o limiar para desvios que
  consumam mais de uma fração declarada do orçamento.
- **Risco de degradação:** virar burocracia de anúncio; ou pior, servir de
  desculpa para **não** perseguir um achado que era mesmo bloqueante.

## 5. O que NÃO proponho

Reescrever a §8.2. A regra está correta e é clara; o que falta é gatilho.
Reescrever regra que já diz a coisa certa produz um segundo documento dizendo o
mesmo — exatamente o defeito que a §7 deste projeto documenta no caso do
`AGENTS.md`.

---

**Assinatura:** `Claude Opus 5 [Tier 1.B]`
**Propósito:** fechar o padrão que quatro feedbacks abriram, com a medição que o
sustenta, e propor mecanismo de menor raio antes de qualquer portão novo — sem
transformar proposta em fato nem inferência em número.
