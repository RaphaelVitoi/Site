---
id: registro-2026-09-02-correcao-de-escala-e-timestamp-no-ledger
tipo: relatorio
escopo: Site
ecossistema: nexus-sota
autor: claude@opus-5
criado_em: 2026-09-02T21:40:00-03:00
atualizado_em: 2026-09-02T21:40:00-03:00
classes: [interno, medido, calibracao, retificacao]
caminhos:
  - CLAUDE.md
  - reports/agent-calibration/feedback-ledger.jsonl
  - scripts/ops/Test-AgentCalibrationLedger.ps1
  - scripts/ops/New-AgentCalibrationDailyEvidence.ps1
  - scripts/ops/Record-AgentCalibrationCorrection.ps1
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  pwsh: 7.6.5
verificado:
  - a cadeia do ledger voltou a `valid` com 5 registros apos a correcao do verificador
  - a hipotese inicial (score inteiro quebrando o hash) foi TESTADA e REFUTADA antes de qualquer alteracao
  - o portao de calibracao abriu com 3 sessoes distintas, e o campo `structural_gate_passed` marcou verdadeiro
  - a correcao de escala e consumida pela automacao, nao so exibida -- `correcoes_aplicadas` marcou 1, e `score_min` saiu de 0.8 para 7.5
  - BOM UTF-8 unico preservado nos tres `.ps1` tocados, e CRLF preservado no gerador
  - backups datados dos dois scripts alterados em `~/.gemini/remediacao_backup_aplicado/`
nao_verificado:
  - "3 testes de tests/test_cwv_gate_truthfulness.py reprovam, e NAO por esta alteracao -- reproduzem identicos no HEAD limpo via git stash. Sao os tres `sem_cdp`, e ha CDP escutando em 127.0.0.1:9223. Hipotese de acoplamento com o ambiente NAO foi confirmada: confirmar exigiria derrubar o CDP do administrador, o que nao foi feito"
  - comportamento dos scripts sob Windows PowerShell 5.1 -- so o pwsh 7.6.5 foi exercitado nesta sessao
  - se outros consumidores do ledger fora de `scripts/ops/` precisam aplicar correcoes
  - suite Python e portao de 5 fases nao foram executados ate o momento deste registro
supersede: null
---

# Correção de escala no ledger, e o timestamp que quebrava a cadeia

## 1. A nota 8 gravada como 0.8

O Tier 0 informou a série completa das três notas — **7.5, 8, 9** — e o ledger
guardava `7.5`, **`0.8`** e `9.0`. A segunda entrou dividida por dez.

**A ironia é estrutural:** a §8.3 do `CLAUDE.md` proíbe conversão de escala e
citava justamente esse `0.8` como exemplo de nota *"gravada literal, sem
arredondamento e sem conversão de escala"*. A regra foi ilustrada com o produto
do defeito que ela proíbe. O valor errado propagou para a prosa da governança e
para a memória persistente do agente antes que alguém o notasse.

**Ledger é append-only: o registro não foi reescrito.** Criou-se
`Record-AgentCalibrationCorrection.ps1`, que anexa um registro `correction`
apontando o `event_id` do alvo, com valor anterior, valor correto, motivo e
autoridade — e que **recusa** correção cujo alvo não exista ou seja ambíguo,
porque correção que aponta para nada parece reparo e não repara.

**E a automação aplica.** `New-AgentCalibrationDailyEvidence.ps1` passou a
sobrepor as correções aos feedbacks alvo **antes de qualquer contagem**, e a
declarar `correcoes_no_ledger` e `correcoes_aplicadas` na saída. Sem isso a
correção seria decoração: o valor errado seguiria alimentando média, densidade e
hipótese. A prova de que é consumida: `score_min` saiu de `0.8` para `7.5`.

## 2. O timestamp que quebrava a cadeia

Ao gravar o feedback desta sessão, a verificação acusou `Hash mismatch at line 4`.

**Minha primeira hipótese estava errada, e o teste a derrubou** antes de virar
alteração: supus que um `score` inteiro (`9`) serializasse diferente de `9.0`.
Medido em pwsh — `9.0` atravessa o ciclo intacto, `Double`, mesma representação.

A causa estava no comentário do próprio verificador, que documenta que o
PowerShell 7 converte string ISO 8601 em `DateTime` e que hashear o valor
convertido faria um ledger íntegro reprovar. A proteção existia **só para
`recorded_at`**. O portão por sessão acrescentou `session_started_at` ao
escritor e não a estendeu. Os registros 1 a 3 não têm o campo; o meu é o
**primeiro** a carregá-lo.

Corrigido por **generalização**, não por segundo caso especial: toda propriedade
que o parser converta em `DateTime` tem seu literal recuperado do texto cru da
linha. Campo de data futuro fica coberto sozinho.

## 3. Chico é o grupo; a assinatura é individual

Emenda na §7, com medição: o exemplo do campo `Assinatura` trazia
`Chico v8.0 GOLD [Tier 1.B]` — o grupo ocupando o lugar do autor — enquanto duas
linhas abaixo a seção exige distinção individual. **Oito registros seguiram o
exemplo** e estão assinados `chico` ou `chico@v8-gold`, sem linhagem; os outros
59 discriminam. Os oito não se reescrevem: histórico publicado não retroage.

## 4. O que isto não autoriza

O portão de suficiência abriu — três sessões distintas, cadeia válida. **Isso não
é calibração.** Faltam duas confirmações independentes do mesmo padrão
operacional, e isso é obrigação do auditor, não medição do script. Até lá o
registro literal exigido permanece: **dados insuficientes — nenhuma calibração
planejada.**
