---
id: registro-2026-12-19-pulso-producao-selo-rotacao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-19T12:55:00-03:00"
atualizado_em: "2026-12-19T12:55:00-03:00"
classes:
  - interno
verificado:
  - "1o pulso Fleuma em producao no Site: verdict SUCESSO em 30.303,5 ms, seis nos chamados, prova exit 0, changed_files=[scripts/ops/orca_rl.py], rolled_back=false"
  - "acabamento: rotacao por constantes nomeadas e escrita atomica (tmp + replace), clamp max(0.0) e 2 testes novos; tests/test_orca_rl.py verde e ruff check/format limpos"
nao_verificado:
  - "corrida entre despachos concorrentes na rotacao do selo: escrita e atomica, mas um append simultaneo pode perder o selo daquele instante (telemetria, nao fonte de verdade)"
  - "janela do HAC segue bloqueada por RL (5/20 validos) ate despachos reais carimbados"
caminhos:
  - scripts/ops/orca_rl.py
  - tests/test_orca_rl.py
revisoes_de_ancora:
  - registro: doc-2026-12-13-orca-arcabouco-registros
    caminhos:
      - scripts/ops/orca_rl.py
    parecer:
      "Acabamento do selo de despacho (clamp max(0.0) e rotacao atomica do arquivo de telemetria): comportamento aditivo, sem mudar contrato, campo ou assinatura. Nenhuma afirmacao deste registro perde validade."
  - registro: auditoria-2026-12-15-fecho-sessao-duplo-repo
    caminhos:
      - scripts/ops/orca_rl.py
    parecer:
      "Acabamento do selo de despacho (clamp max(0.0) e rotacao atomica do arquivo de telemetria): comportamento aditivo, sem mudar contrato, campo ou assinatura. Nenhuma afirmacao deste registro perde validade."
  - registro: registro-2026-12-13-suite-amarela-e-rl-arcabouco-orca
    caminhos:
      - scripts/ops/orca_rl.py
      - tests/test_orca_rl.py
    parecer:
      "Acabamento do selo de despacho (clamp max(0.0) e rotacao atomica do arquivo de telemetria): comportamento aditivo, sem mudar contrato, campo ou assinatura. Nenhuma afirmacao deste registro perde validade."
  - registro: registro-2026-12-19-selo-de-despacho-actual-s
    caminhos:
      - scripts/ops/orca_rl.py
      - tests/test_orca_rl.py
    parecer:
      "Acabamento do selo de despacho (clamp max(0.0) e rotacao atomica do arquivo de telemetria): comportamento aditivo, sem mudar contrato, campo ou assinatura. Nenhuma afirmacao deste registro perde validade."

---

# Registro 2026-12-19 - pulso Fleuma em producao e acabamento do selo

Primeiro pulso Fleuma SUCESSO em producao no Site (`fleuma_pulse.py`, casa Nod):
objetivo real de clampar `elapsed_since_dispatch` em `max(0.0, ...)` e rotacionar
`data/hm2/orca_dispatch_stamps.jsonl`. O pulso editou apenas
`scripts/ops/orca_rl.py`, a prova `pytest tests/test_orca_rl.py` passou e nao
houve rollback.

A incisao do Cauter deixou a rotacao com numeros magicos e `write_text` nao
atomico. Acabamento: constantes `DISPATCH_STAMPS_MAX_BYTES`/`_MAX_LINES`,
helper `_rotate_dispatch_stamps` com escrita tmp + replace e comentario sobre a
corrida limitada, clamp documentado e dois testes (salto negativo de relogio e
rotacao preservando os recentes).

`data/hm2/` ja e ignorado pelo git (`.gitignore` linha 77): o selo e telemetria
local e nao vira vetor de bloat no historico.
