---
id: registro-2026-12-19-selo-de-despacho-actual-s
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: antigravity
criado_em: "2026-12-19T11:40:00-03:00"
atualizado_em: "2026-12-19T12:10:00-03:00"
classes:
  - interno
verificado:
  - "tests/test_orca_rl.py: teste do selo
    (register_dispatch_stamp/elapsed_since_dispatch) vermelho antes, verde
    depois"
  - "fechamento por Tinsel Alpha Free em 2026-12-19: ruff check e ruff format
    --check limpos nos 3 arquivos; suite test_orca_rl.py verde;
    revisoes_de_ancora recompostas para os 12 registros medidos pelo portao"
nao_verificado:
  - "despacho real via Orca: o selo so e exercido no proximo dispatch; ledger
    historico (20 stamp_unavailable) nao reescrito"
caminhos:
  - scripts/ops/orca_rl.py
  - scripts/ops/orca_bridge.py
  - tests/test_orca_rl.py
revisoes_de_ancora:
  - registro: doc-2026-12-13-orca-arcabouco-registros
    caminhos:
      - scripts/ops/orca_bridge.py
      - scripts/ops/orca_rl.py
    parecer:
      "Adicao aditiva do selo de despacho (data/hm2/orca_dispatch_stamps.jsonl)
      que deriva actual_s no rl-record: nenhum contrato, campo obrigatorio ou
      peso existente mudou, entao nenhuma afirmacao deste registro perde
      validade."
  - registro: auditoria-2026-12-13-equipe-orca-e-evolucao-pmev
    caminhos:
      - scripts/ops/orca_bridge.py
    parecer:
      "Adicao aditiva do selo de despacho (data/hm2/orca_dispatch_stamps.jsonl)
      que deriva actual_s no rl-record: nenhum contrato, campo obrigatorio ou
      peso existente mudou, entao nenhuma afirmacao deste registro perde
      validade."
  - registro: auditoria-2026-12-15-fecho-sessao-duplo-repo
    caminhos:
      - scripts/ops/orca_bridge.py
      - scripts/ops/orca_rl.py
    parecer:
      "Adicao aditiva do selo de despacho (data/hm2/orca_dispatch_stamps.jsonl)
      que deriva actual_s no rl-record: nenhum contrato, campo obrigatorio ou
      peso existente mudou, entao nenhuma afirmacao deste registro perde
      validade."
  - registro: registro-2026-12-13-estreia-cross-harness-roi-calibracao
    caminhos:
      - scripts/ops/orca_bridge.py
    parecer:
      "Adicao aditiva do selo de despacho (data/hm2/orca_dispatch_stamps.jsonl)
      que deriva actual_s no rl-record: nenhum contrato, campo obrigatorio ou
      peso existente mudou, entao nenhuma afirmacao deste registro perde
      validade."
  - registro: registro-2026-12-13-fio-mailbox-cross-cli-e-reasoning-max
    caminhos:
      - scripts/ops/orca_bridge.py
    parecer:
      "Adicao aditiva do selo de despacho (data/hm2/orca_dispatch_stamps.jsonl)
      que deriva actual_s no rl-record: nenhum contrato, campo obrigatorio ou
      peso existente mudou, entao nenhuma afirmacao deste registro perde
      validade."
  - registro: registro-2026-12-13-ondas-0-3-pmev-tier15-orca
    caminhos:
      - scripts/ops/orca_bridge.py
    parecer:
      "Adicao aditiva do selo de despacho (data/hm2/orca_dispatch_stamps.jsonl)
      que deriva actual_s no rl-record: nenhum contrato, campo obrigatorio ou
      peso existente mudou, entao nenhuma afirmacao deste registro perde
      validade."
  - registro: registro-2026-12-13-orcamento-orca-1-4-309-chat-e-github
    caminhos:
      - scripts/ops/orca_bridge.py
    parecer:
      "Adicao aditiva do selo de despacho (data/hm2/orca_dispatch_stamps.jsonl)
      que deriva actual_s no rl-record: nenhum contrato, campo obrigatorio ou
      peso existente mudou, entao nenhuma afirmacao deste registro perde
      validade."
  - registro: registro-2026-12-13-otimizacao-harness-orca-subagentes
    caminhos:
      - scripts/ops/orca_bridge.py
    parecer:
      "Adicao aditiva do selo de despacho (data/hm2/orca_dispatch_stamps.jsonl)
      que deriva actual_s no rl-record: nenhum contrato, campo obrigatorio ou
      peso existente mudou, entao nenhuma afirmacao deste registro perde
      validade."
  - registro: registro-2026-12-13-suite-amarela-e-rl-arcabouco-orca
    caminhos:
      - scripts/ops/orca_bridge.py
      - scripts/ops/orca_rl.py
      - tests/test_orca_rl.py
    parecer:
      "Adicao aditiva do selo de despacho (data/hm2/orca_dispatch_stamps.jsonl)
      que deriva actual_s no rl-record: nenhum contrato, campo obrigatorio ou
      peso existente mudou, entao nenhuma afirmacao deste registro perde
      validade."
  - registro: registro-2026-12-13-upgrade-equipe-orca-5-pontos
    caminhos:
      - scripts/ops/orca_bridge.py
    parecer:
      "Adicao aditiva do selo de despacho (data/hm2/orca_dispatch_stamps.jsonl)
      que deriva actual_s no rl-record: nenhum contrato, campo obrigatorio ou
      peso existente mudou, entao nenhuma afirmacao deste registro perde
      validade."
  - registro: registro-2026-12-16-integracao-total-dois-repositorios
    caminhos:
      - scripts/ops/orca_bridge.py
    parecer:
      "Adicao aditiva do selo de despacho (data/hm2/orca_dispatch_stamps.jsonl)
      que deriva actual_s no rl-record: nenhum contrato, campo obrigatorio ou
      peso existente mudou, entao nenhuma afirmacao deste registro perde
      validade."
  - registro: dossie-calibracao-pos-seq107-2026-12-13
    caminhos:
      - scripts/ops/orca_bridge.py
    parecer:
      "Adicao aditiva do selo de despacho (data/hm2/orca_dispatch_stamps.jsonl)
      que deriva actual_s no rl-record: nenhum contrato, campo obrigatorio ou
      peso existente mudou, entao nenhuma afirmacao deste registro perde
      validade."
---

# Registro 2026-12-19 — selo de despacho elimina stamp_unavailable na origem

20 de 112 eventos do ledger RL traziam
`actual_unknown_reason=stamp_unavailable`: o bridge nao persistia o instante do
despacho, entao `rl-record` nao tinha de onde derivar `actual_s`.
`dispatch_to_bot` agora grava o selo por `request_id`
(`data/hm2/orca_dispatch_stamps.jsonl`, sob data/hm2, ja ignorado pelo git) e
`rl-record` deriva `actual_s` quando o chamador omite o valor ou declara
`stamp_unavailable`. Historico preservado (ledger append-only).

Trabalho iniciado por Claude Opus 5.5 e concluido por Tinsel Alpha Free em
2026-12-19: ajustes de lint (contextlib.suppress, ordem de imports, LF do teste)
e recomposicao das ancoras declaradas.
