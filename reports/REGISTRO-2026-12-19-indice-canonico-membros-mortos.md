---
id: registro-2026-12-19-indice-canonico-membros-mortos
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-19T10:55:00-03:00"
atualizado_em: "2026-12-19T10:55:00-03:00"
classes:
  - interno
verificado:
  - "tests/test_indice_canonico.py 11 passed; JSON valido; os dois caminhos
    removidos do indice nao existem mais no HEAD (git cat-file -e reprova)"
nao_verificado:
  - "run do GitHub Actions apos o push: o CI so confirma com o commit remoto"
caminhos:
  - data/INDICE_CANONICO_GOVERNANCA.json
revisoes_de_ancora:
  - registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
    caminhos:
      - data/INDICE_CANONICO_GOVERNANCA.json
    parecer:
      "Remocao de dois membros mortos do indice canonico (arquivos desindexados
      em 90d5d132). Nenhuma afirmacao do registro sobre o indice perde validade,
      porque os caminhos removidos deixaram de existir no repositorio."
  - registro: plano-2b-painel-de-estado
    caminhos:
      - data/INDICE_CANONICO_GOVERNANCA.json
    parecer:
      "Remocao de dois membros mortos do indice canonico (arquivos desindexados
      em 90d5d132). Nenhuma afirmacao do registro sobre o indice perde validade,
      porque os caminhos removidos deixaram de existir no repositorio."
  - registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
    caminhos:
      - data/INDICE_CANONICO_GOVERNANCA.json
    parecer:
      "Remocao de dois membros mortos do indice canonico (arquivos desindexados
      em 90d5d132). Nenhuma afirmacao do registro sobre o indice perde validade,
      porque os caminhos removidos deixaram de existir no repositorio."
  - registro: registro-2026-12-06-fase1-modularizacao-e-deps
    caminhos:
      - data/INDICE_CANONICO_GOVERNANCA.json
    parecer:
      "Remocao de dois membros mortos do indice canonico (arquivos desindexados
      em 90d5d132). Nenhuma afirmacao do registro sobre o indice perde validade,
      porque os caminhos removidos deixaram de existir no repositorio."
  - registro: registro-2026-12-16-reconciliacao-ancoras-fleuma
    caminhos:
      - data/INDICE_CANONICO_GOVERNANCA.json
    parecer:
      "Remocao de dois membros mortos do indice canonico (arquivos desindexados
      em 90d5d132). Nenhuma afirmacao do registro sobre o indice perde validade,
      porque os caminhos removidos deixaram de existir no repositorio."
---

# Registro 2026-12-19 — indice canonico sem membros mortos

O commit 90d5d132 desindexou 36 blobs de `.claude` (`.ARQUIVE`, `.cache`,
`goldfish`). `data/INDICE_CANONICO_GOVERNANCA.json` continuava declarando dois
membros que deixaram de ser rastreados:

- `Site/.claude/.ARQUIVE/contexto-2026-09-22/MODUS_OPERANDI.md`
- `Site/.claude/.ARQUIVE/contexto-2026-09-22/GEMINI.md`

No checkout do CI os arquivos nao existem, e
`tests/test_indice_canonico.py::test_membros_dentro_do_repositorio_existem`
reprovou identicamente nas matrizes Python 3.12, 3.13 e 3.15 do run 50493832181,
impedindo o PMev Solvers Parity Gate de rodar e pulando o Security Gate.

Localmente o teste passava porque as copias continuam no disco (a remocao foi so
do indice do git). A correcao remove exclusivamente as duas entradas mortas;
nenhum outro membro declarado ficou ausente do HEAD.
