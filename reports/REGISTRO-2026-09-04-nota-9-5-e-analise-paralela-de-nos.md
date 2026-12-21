---
id: registro-2026-09-04-nota-9-5-e-analise-paralela-de-nos
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: claude@opus-5
criado_em: 2026-09-04T22:15:00-03:00
atualizado_em: 2026-09-04T22:15:00-03:00
classes: [interno, medido, calibracao]
caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
verificado:
  - feedback 9.5 gravado literal na sequencia 13, hash fe179235416c58b3
  - ledger com 14 registros e 10 sessoes distintas, cadeia SHA-256 integra
  - condutor claude-opus-5 e regime assistida declarados no registro
nao_verificado:
  - se as 8 vulnerabilidades reportadas pelo Dependabot no push de hoje decorrem da volta dos submodulos ao HEAD publico
supersede: null
---

# Registro — nota 9.5 e a análise paralela de nós

## O feedback, literal

> *"Feedback 9.5/10, excelente. Faltou um pouco de análise paralela de nós, sem
> sair assumindo apressadamente um caminho ou rotina única e definitiva quando há
> várias opções."*

## Por que ele é procedente, com três evidências da própria sessão

| Nó de decisão | O que assumi | O que a análise paralela mostraria |
| :--- | :--- | :--- |
| O Jules é delegável? | Testei POST+OAuth2 e GET+API key, concluí "não é delegável" | Havia **quatro** combinações (POST/GET × API key/OAuth2). A não testada era a que funciona. |
| O `if` do Stitch é bug? | Assumi que o `if` estava errado | Duas leituras concorrentes; a pesquisa mostrou que o `if` está certo e as **constantes** é que não eram valores de API. |
| Qual submódulo quebrou? | Corrigi `gemini-cli-jules` e ia esperar a próxima noite | O nó não era *qual* quebrou, era *quantos*. Varrer os 9 custou o mesmo que corrigir 1 — e eram **quatro**. |

## O ajuste, e por que ele não é "testar tudo sempre"

**Ao chegar a um nó de decisão, enumerar as ramificações antes de descer por uma.**

O discriminante é o **custo relativo**: quando testar todas as ramificações custa
perto do que custa testar uma — como na varredura dos submódulos e na matriz de
credenciais — testar todas é o caminho **barato**, não o caro. A hipótese única só
se justifica quando cada teste é caro. E mesmo aí, ela se declara como *hipótese*,
não como conclusão.

Isso convive com o **zoom out preditivo** calibrado na sessão anterior, e os dois
se completam: aquele manda antecipar os próximos nós descendo a árvore; este
proíbe **podar ramos irmãos** antes de medi-los.

## Contexto de amostra

O padrão desta sessão é **distinto** do que as sessões de 02 e 03/09 registraram
(subutilização de capacidade disponível, com duas confirmações independentes).
Nenhum anula o outro. Este é o primeiro registro deste padrão; uma segunda
confirmação independente ainda não existe, e sem ela não há promoção a padrão
consolidado — a §8.3 é explícita nisso.
