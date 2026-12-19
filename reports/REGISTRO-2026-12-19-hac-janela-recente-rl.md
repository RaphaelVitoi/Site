---
id: registro-2026-12-19-hac-janela-recente-rl
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-19T12:15:00-03:00"
atualizado_em: "2026-12-19T12:15:00-03:00"
classes:
  - interno
verificado:
  - "tests/test_autopoietic_hac.py 5 passed: legado nulo nao trava a janela,
    janela nula bloqueia, janela curta exige o minimo de validos, memoria acima
    do teto bloqueia, teste vermelho bloqueia"
  - "ruff check e ruff format --check limpos em
    scripts/ops/autopoietic_daily_cycle.py e tests/test_autopoietic_hac.py"
nao_verificado:
  - "ciclo real com 20 despachos carimbados: a janela so vira verde quando >=16
    dos ultimos 20 eventos tiverem actual_s medido"
  - "feedback-ledger.jsonl (congelado em 2026-12-13) e MEMORY.md acima do teto
    seguem sem correcao neste commit"
caminhos:
  - scripts/ops/autopoietic_daily_cycle.py
  - tests/test_autopoietic_hac.py
revisoes_de_ancora:
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - scripts/ops/autopoietic_daily_cycle.py
    parecer:
      "Mudanca aditiva no HAC: a avaliacao do ledger RL passa a usar a janela
      dos 20 eventos mais recentes, mantendo total/validos globais no relatorio.
      Nenhum contrato, campo ou limiar existente mudou; a afirmacao do registro
      sobre o ciclo segue valida."
  - registro: registro-2026-09-04-refinamento-sota-radar-telemetria-scanner-e-mcps
    caminhos:
      - scripts/ops/autopoietic_daily_cycle.py
    parecer:
      "Mudanca aditiva no HAC: a avaliacao do ledger RL passa a usar a janela
      dos 20 eventos mais recentes, mantendo total/validos globais no relatorio.
      Nenhum contrato, campo ou limiar existente mudou; a afirmacao do registro
      sobre o ciclo segue valida."
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
      - scripts/ops/autopoietic_daily_cycle.py
    parecer:
      "Mudanca aditiva no HAC: a avaliacao do ledger RL passa a usar a janela
      dos 20 eventos mais recentes, mantendo total/validos globais no relatorio.
      Nenhum contrato, campo ou limiar existente mudou; a afirmacao do registro
      sobre o ciclo segue valida."
  - registro: registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
    caminhos:
      - scripts/ops/autopoietic_daily_cycle.py
    parecer:
      "Mudanca aditiva no HAC: a avaliacao do ledger RL passa a usar a janela
      dos 20 eventos mais recentes, mantendo total/validos globais no relatorio.
      Nenhum contrato, campo ou limiar existente mudou; a afirmacao do registro
      sobre o ciclo segue valida."
  - registro: registro-2026-12-16-integracao-total-dois-repositorios
    caminhos:
      - scripts/ops/autopoietic_daily_cycle.py
    parecer:
      "Mudanca aditiva no HAC: a avaliacao do ledger RL passa a usar a janela
      dos 20 eventos mais recentes, mantendo total/validos globais no relatorio.
      Nenhum contrato, campo ou limiar existente mudou; a afirmacao do registro
      sobre o ciclo segue valida."
  - registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
    caminhos:
      - scripts/ops/autopoietic_daily_cycle.py
    parecer:
      "Mudanca aditiva no HAC: a avaliacao do ledger RL passa a usar a janela
      dos 20 eventos mais recentes, mantendo total/validos globais no relatorio.
      Nenhum contrato, campo ou limiar existente mudou; a afirmacao do registro
      sobre o ciclo segue valida."
---

# Registro 2026-12-19 — HAC com janela recente no ledger RL

O ledger `data/orca_rl_ledger.jsonl` e append-only e carrega 70 registros
legados sem `actual_s`. Avaliar o historico inteiro fazia cada evento novo
herdar esse passivo: o `--promote` do `autopoietic_daily_cycle.py` ficava
bloqueado para sempre, mesmo com o emissor corrigido.

O HAC passa a medir `null_rate` e o piso de validos sobre os **20 eventos mais
recentes** (`ORCA_RL_JANELA_RECENTE`), mantendo `ledger_total` e `ledger_valid`
no relatorio para visibilidade do passivo. O selo de despacho (`5dd525bc`)
alimenta `actual_s` dos novos registros; a janela fica verde quando ao menos 16
dos ultimos 20 tiverem medicao (teto de 20% de nulos).

Estado atual medido: os ultimos 20 eventos ainda sao nulos, entao o HAC continua
bloqueando `--promote` hoje. Nao fabriquei medicao para destravar o portao; o
desbloqueio depende de despachos reais carimbados.
