---
id: registro-2026-12-07-auditoria-quinzenal-integral
tipo: registro
escopo:
  Site -- desenho e criação do schedule agêntico quinzenal de auditoria integral
  do ecossistema (consumidores, referências e documentos vivos), por ordem do
  Tier 0
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T13:15:56-03:00"
atualizado_em: "2026-12-07T13:15:56-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - reports/REGISTRO-2026-12-07-auditoria-quinzenal-integral.md
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
verificado:
  - automation.create retornou status active e automation.list confirmou com
    nextDueAt 2026-12-16T09:00-03:00
  - scripts e testes citados no prompt confirmados no disco (saude_da_malha,
    record_gate, guards de governanca rodados hoje)
  - defeitos motivadores medidos em 2026-12-07 (snapshot congelado injetado,
    manifesto pre-piramide injetado, guard sobre arquivo morto, alvo de fallback
    inexistente)
nao_verificado:
  - primeira execucao agendada (baseline em 2026-12-16T09:00-03:00)
  - comportamento do disparo com a maquina desligada no horario (semantica do
    harness nao medida)
  - suite completa e portoes reais de pre-commit (executam no commit, sob
    demanda do Tier 0)
---

# REGISTRO 2026-12-07 — Schedule agêntico quinzenal de auditoria integral

Ordem do Tier 0: "precisamos automatizar um schedule agêntico de 15 em 15 dias
para fazer a auditoria completa e integral de cada linha, consumidor e documento
de referência de todo o ecossistema" — após os defeitos medidos nesta sessão
(snapshot congelado sendo injetado em prompts, manifesto pré-pirâmide vivo,
guard sobre arquivo morto, alvo de fallback inexistente).

## Desenho

| campo            | valor                                                              |
| :--------------- | :----------------------------------------------------------------- |
| Automação        | `aut_2514a42650013X5bW5fvDN68sL` (store do harness OpenCode)       |
| Nome             | Auditoria integral quinzenal do ecossistema                        |
| Gatilho          | cron `0 9 1,16 * *`, tz `America/Sao_Paulo` (dias 1 e 16, 09:00)   |
| Próxima execução | 2026-12-16T09:00:00-03:00 (baseline)                               |
| Ação             | prompt autosuficiente (o condutor em turno declara veículo+modelo) |

A automação vive no harness, fora dos repositórios — **este registro é o desenho
versionado**: se o harness ou a automação se perderem, o schedule se recria a
partir daqui (nome, gatilho e bateria abaixo). Pausar/remover pelas ferramentas
de automação do OpenCode; nada aqui audita a si mesmo em silêncio — cada
execução produz relatório no repo.

## O prompt executa (bateria integral)

Pré-voo `seq 101` completo (Hermes → CLAUDEs → COSMOVISAO → GLOBAL → M.O. →
identidades), confirmação de monocracia (outro condutor ativo ⇒ só audita), e
então, medindo — nunca declarando sem rodar:

1. `record_gate.py` + `record_anchor_gate.ps1` (âncoras e referências mortas);
2. testes de teto/SSOT na raiz (`test_limites_de_contexto`, `test_rules_ssot`);
3. guards de governança no Site (catálogo, ponteiros, corpus sem repo irmão);
4. `saude_da_malha.py` + daily de calibração mais recente;
5. **consumidores**: para cada documento de governança vivo, quem o lê em
   runtime (`*.py`) e a classificação vivo/parcial/morto — com atenção ao padrão
   do defeito de 2026-12-07 (fonte superada injetada em prompt);
6. **referências**: toda citação de caminho em documento vivo resolve?;
7. **catálogos**: identidades × catálogo × manifesto e arquivos gerados ×
   manifesto;
8. **pendências** abertas e degrau da escada (§8.6) para cada achado novo, com
   prova (origem/alimentação/destinatário).

## Saída e guardas

Um `REGISTRO-<data>-auditoria-integral-quinzenal.md` por execução (frontmatter
integral do M.O. §13.B, `nao_verificado` obrigatório), tabela
achado→evidência→degrau→proposta e diff contra a quinzena anterior
(resolvidos/novos/reincidentes). Proibido commitar/empurrar (só sob demanda do
Tier 0), editar feudo alheio e promover fato MEDIDO a estrutura. Ao fechar:
resumo executivo ao Tier 0 e uma entrada na memória do executor. Falso-verde é o
pior resultado: o que não rodou se declara, não se maquia.
