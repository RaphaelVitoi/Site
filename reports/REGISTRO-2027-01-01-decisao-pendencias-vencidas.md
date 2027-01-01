---
id: registro-2027-01-01-decisao-pendencias-vencidas
tipo: registro
escopo:
  Site -- decisao do Tier 0 (2027-01-01) sobre as 4 pendencias vencidas e
  encerramento de hermes-md-headroom por medicao
ecossistema: nexus-sota
autor: "Hy4 Flash <noreply@tencent.com>"
criado_em: "2027-01-01T11:50:00-03:00"
atualizado_em: "2027-01-01T11:50:00-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - reports/REGISTRO-2027-01-01-decisao-pendencias-vencidas.md
verificado:
  - "hermes-md-headroom -- .hermes.md medido em 2027-01-01: 6149 bytes UTF-8 = 76,9% do teto de 8000 B (tests/test_governanca_agents.py); folga de 1851 B. O texto da pendencia (7461 B / 93%) e de 2026-12-03 (commit 861907dc), anterior a compressao de 2026-12-05 (49026dcf, 7461->7021). O bloco [PENDENCIAS] apenas imprime o texto declarado; nao mede o arquivo."
  - "pend-2026-09-13-frontend-src-projects -- decisao ja executada em 2026-09-18: o commit 9e1ae8c0 removeu os 125 arquivos de frontend/src/projects (8352 delecoes); o diretorio nao existe mais e git ls-files frontend/src/projects retorna 0 em 2027-01-01. A pendencia ficou aberta apenas porque a resolucao nunca foi declarada em pendencias_resolvidas."
  - "pend-2026-09-13-benchmark-cruzamento-hh, pend-2026-09-13-formato-ipoker-888 e pend-2026-09-13-recaptura-aula12 -- seguem sem execucao (auditoria quinzenal 2027-01-01, B1); re-prazadas por decisao do Tier 0 para a proxima rodada quinzenal (2027-01-15), donos mantidos."
nao_verificado:
  - "execucao das tres pendencias re-prazadas -- dependem de dados do Drive/HRC/GTO Wizard e de trabalho do dono; este registro apenas re-praza."
pendencias_resolvidas:
  - hermes-md-headroom
  - pend-2026-09-13-frontend-src-projects
pendencias_reprazadas:
  - id: pend-2026-09-13-benchmark-cruzamento-hh
    dono: Proximo condutor PMev
    prazo: 2027-01-15
    motivo: "Decisao do Tier 0 em 2027-01-01: sem execucao desde 2026-09; re-prazada para a proxima rodada quinzenal, dono mantido."
  - id: pend-2026-09-13-formato-ipoker-888
    dono: Proximo condutor PMev
    prazo: 2027-01-15
    motivo: "Decisao do Tier 0 em 2027-01-01: sem execucao desde 2026-09; re-prazada para a proxima rodada quinzenal, dono mantido."
  - id: pend-2026-09-13-recaptura-aula12
    dono: Tier 0
    prazo: 2027-01-15
    motivo: "Decisao do Tier 0 em 2027-01-01: 0 de 7 pares reproduziveis; recaptura exige HRC/GTO Wizard; re-prazada para a proxima rodada quinzenal."
---

# REGISTRO 2027-01-01 — decisão sobre as pendências vencidas

Decisão do Tier 0 registrada na sessão de 2027-01-01 (condutor Hy4 Flash, harness WorkBuddy,
sessão `be13fd28-aff8-4eb9-8351-fd9d6fd9df06`): encerrar o que já está resolvido por medição e
re-prazar o que segue aberto, para a próxima rodada quinzenal (2027-01-15).

## Encerradas

| id | base da decisão |
| :--- | :--- |
| `hermes-md-headroom` | `.hermes.md` = 6.149 B de 8.000 B = **76,9%**, folga 1.851 B (medido 2027-01-01). O número 7.461 B (93%) era o tamanho de 2026-12-03, superado pela compressão de 2026-12-05 (`49026dcf`). O gate de tamanho continua ativo em `tests/test_governanca_agents.py`. |
| `pend-2026-09-13-frontend-src-projects` | Decisão já executada: o commit `9e1ae8c0` (2026-09-18) removeu os 125 arquivos de `frontend/src/projects` (8.352 deleções); diretório ausente, 0 arquivos versionados em 2027-01-01. Faltava apenas declarar o encerramento. |

## Re-prazadas para 2027-01-15 (donos mantidos)

| id | dono | por que segue aberta |
| :--- | :--- | :--- |
| `pend-2026-09-13-benchmark-cruzamento-hh` | Próximo condutor PMev | exige cruzar ids de torneio dos HandsExport com os resumos do Drive; sem execução desde 2026-09 |
| `pend-2026-09-13-formato-ipoker-888` | Próximo condutor PMev | exige reconhecer o formato das mãos iPoker e 888 no Drive; sem execução desde 2026-09 |
| `pend-2026-09-13-recaptura-aula12` | Tier 0 | 0 de 7 pares reproduzíveis; recaptura exige HRC e GTO Wizard |

O re-prazo usa o campo novo `pendencias_reprazadas:` do `record_gate` (id, prazo, dono opcional,
motivo) — append-only como `pendencias_resolvidas:`; a declaração original de 2026-09-13
permanece intacta no handoff de origem. Sem esse caminho, a dívida vencida só tinha duas saídas:
encerrar sem ter resolvido (falso verde) ou ficar vermelha para sempre (ruído).
