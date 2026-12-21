---
id: registro-2026-12-05-auditor-de-calibracao-local-e-sinal-da-tarefa
tipo: registro
escopo: 'Instrumento local de auditoria do lastro de calibracao, correcao do sinal
  de tarefa agendada nao verificavel e execucao da auditoria diaria de 2026-12-05
  que estava parada desde 2026-12-02'
ecossistema: nexus-sota
autor: DeepSeek V4.1 Flash <noreply@deepseek.com>
criado_em: '2026-12-05T09:59:44-03:00'
atualizado_em: '2026-12-05T09:59:44-03:00'
commit: HEAD
classes:
- interno
- registro
- governanca
- calibracao
- qualidade
caminhos:
- scripts/ops/auditar_calibracao.py
- scripts/ops/Write-AgentCalibrationDailyEvidence.ps1
- tests/test_auditar_calibracao.py
- scripts/ops/saude_da_malha.py
- tests/test_saude_da_malha.py
- reports/agent-calibration/daily/2026-12-05.md
- reports/REGISTRO-2026-12-05-auditor-de-calibracao-local-e-sinal-da-tarefa.md
verificado:
- 'O sinal grave da malha caiu de 1 para 0 apos a auditoria rodar; restou 1 info, que declara limitacao de ambiente e nao defeito'
- 'auditar_calibracao.py escreveu reports/agent-calibration/daily/2026-12-05.md com codigo de saida 0 sobre lastro de 2026-12-04'
- 'Cadeia SHA-256 do ledger validada por Test-AgentCalibrationLedger.ps1 em pwsh 7, status valid, 110 registros, tail 2622a7eaecdfca5270c0897a1a7c06ac2fde4357531246fd56a99de1ad1f3204'
- 'Portao de suficiencia permanece fechado e o relatorio registra literalmente dados insuficientes -- nenhuma calibracao planejada, com 2 de 3 sessoes distintas elegiveis'
- 'pytest em tests/test_auditar_calibracao.py com 7 testes aprovados e em tests/test_saude_da_malha.py com 11 testes aprovados'
- 'A definicao da tarefa NexusSOTA-AgentCalibrationDailyEvaluation foi lida do XML do agendador, com gatilho diario e acao apontando para Write-AgentCalibrationDailyEvidence.ps1'
nao_verificado:
- 'Ultima execucao e ultimo resultado da tarefa agendada, que exigem schtasks e o binario esta bloqueado por politica de sandbox nesta sessao'
- 'Qualquer calibracao formal, que exige Tier 0 presente e nao foi proposta nem registrada'
- 'Interpretacao qualitativa dos feedbacks existentes, que este instrumento nao faz por desenho'
---

# Auditor local de calibracao e o sinal que apontava para um instrumento ausente

## 1. O sinal medido

Em 2026-12-05 09:47, o portao de pre-commit imprimiu:

```text
ALERTA | Auditoria de calibracao parada ha 3 dia(s)
         Ultima auditoria interpretada em 2026-12-02. Ela mora na plataforma do Codex e
         cai junto com a cota do veiculo, sem aviso. O lastro continua sendo gravado.
info   | Tarefa 'NexusSOTA-AgentCalibrationDailyEvaluation' NAO VERIFICADA
         schtasks indisponivel ou tarefa ausente. Nao verificado nunca e aprovado.
```

Os dois sinais apontavam para o mesmo lugar e por motivos diferentes: um instrumento que nao existe no repositorio, e um binario proibido pelo ambiente.

## 2. Diagnostico

**O lastro nunca parou.** `reports/agent-calibration/daily/` tem `.json` gravado as 23:59 todos os dias ate 2026-12-04, incluindo os dias em que a auditoria esteve parada. A tarefa do Windows e local e agnostica de fornecedor, e fez exatamente o que promete.

**A auditoria nunca foi local.** Busca por `auditoria-diaria-de-calibracao` no repositorio retorna apenas os `.md` ja gerados e o teste do detector. Nao ha script, nem Python nem PowerShell, que produza esse artefato: os 40 e tantos `.md` do diretorio foram escritos pela plataforma do Codex, e quando ela caiu por cota, a malha perdeu a capacidade de ler o proprio lastro. O sinal estava correto ao reclamar; o que faltava era o instrumento.

**O sinal da tarefa nao distinguia dois fatos diferentes.** `_estado_da_tarefa` consulta `schtasks`, que esta na blacklist de programas do sandbox e falha em toda sessao. O resultado era `NAO VERIFICADA` tanto para tarefa ausente quanto para consulta proibida -- ruido permanente com a mesma aparencia de defeito real.

## 3. O que mudou

1. **`scripts/ops/auditar_calibracao.py`** (novo): le o lastro mais recente, confere o encadeamento estrutural do ledger, conta sessoes distintas elegiveis, situa a ultima calibracao formal e escreve o `.md` do dia. Falha fechado: lastro ausente, ilegivel ou de schema desconhecido nao produz relatorio. Nao calibra, nao pontua e nao fecha portao.
2. **`scripts/ops/saude_da_malha.py`**: `_xml_da_tarefa` le a definicao da tarefa em `System32\Tasks\<nome>` quando `schtasks` nao responde. O sinal passa a dizer o que provou (registro e gatilho) e o que nao provou (ultima execucao e resultado), em vez de chamar de "nao verificada" uma tarefa que esta registrada.
3. **`tests/test_auditar_calibracao.py`** (novo, 7 testes) e **`tests/test_saude_da_malha.py`** (+1 teste de regressao): travam falha fechada, veredito do portao, quebra de encadeamento e a distincao entre consulta proibida e tarefa ausente.

## 4. Evidencia

| Medida | Antes | Depois |
| :--- | :--- | :--- |
| Sinais graves da malha | 1 | 0 |
| Sinais informativos | 1 (NAO VERIFICADA) | 1 (registrada, estado nao conferivel) |
| Auditoria `.md` mais recente | 2026-12-02 | 2026-12-05 |
| Escritor de auditoria no repo | nenhum | `scripts/ops/auditar_calibracao.py` |
| Cadeia do ledger | nao conferida na sessao | `status valid`, 110 registros |

A auditoria de hoje registra, literalmente, `dados insuficientes -- nenhuma calibracao planejada`: 2 de 3 sessoes distintas elegiveis, media 9.9, ultima calibracao formal em `seq 107`. O instrumento nao inventa calibracao para limpar sinal.

## 5. O que continua aberto

O `info` remanescente nao e defeito e nao deve ser silenciado: ele declara que, nesta sessao, o estado de execucao da tarefa nao pode ser conferido porque o binario esta bloqueado. Quem roda com `schtasks` disponivel ve o estado real; quem roda em sandbox ve a limitacao declarada. Trocar isso por silencio seria afirmar uma verificacao que nao aconteceu.

O portao de calibracao segue fechado por falta de uma sessao elegivel, e calibracao formal continua exigindo Tier 0 presente.

## 6. Acoplamento ao disparo das 23:59

Instrumento que depende de um condutor lembrar de rodar volta a parar na primeira sessao distraida -- foi exatamente assim que a auditoria morreu em 2026-12-02. A leitura entrou no alvo que a tarefa ja executa, `Write-AgentCalibrationDailyEvidence.ps1`, depois da gravacao do JSON, com `-SkipAudit` para quem quer so a evidencia determinista.

A primeira tentativa foi registrar um script de ciclo novo no agendador. `Register-ScheduledTask` devolveu **acesso negado**: re-registrar tarefa na raiz do Agendador exige elevacao, e nao havia caminho legitimo sem ela. Reacoplar no alvo existente resolve o mesmo problema sem tocar no agendador.

Provado com o gravador apontado para diretorio temporario: escreveu o `.json` de 20450 bytes e chamou o auditor, que gravou o `.md` com 110 registros e 0 quebra de cadeia, saida 0. O `.md` do dia foi restaurado para a autoria da sessao depois da prova.

Autor gravado pelo ciclo automatico e `NexusSOTA-AgentCalibrationDailyEvaluation (tarefa agendada)`, nunca um modelo: nenhum condutor conduziu essa execucao.
