---
id: registro-2026-12-13-estreia-cross-harness-roi-calibracao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T08:12:00-03:00'
atualizado_em: '2026-12-13T08:12:00-03:00'
classes:
- codigo
- governanca
- medido
verificado:
- 'Prova viva cross-harness chat-send em 4 familias Orca 1.4.309: Argus (hy4-flash-free high, 85.62s, pass), Kunstwollen (muse-ember-1.1-free max, 86.44s, pass), Sentinela (nemotron-3.5-super-vl-free xhigh, 38.37s, pass) e Ars (deepseek-v4.1-flash-free max, 209.29s, pass) — todos contract_valid=true'
- 'Fallback de espera chat-send (_wait_and_read_chat em orca_bridge.py) e trava ensure_safe_output_path (orca_roi_telemetry.py) implementados e cobertos por testes'
- 'ruff check e ruff format --check aprovados (0 erros); pytest -q tests/test_orca_upgrade.py tests/test_orca_roi_telemetry.py -o addopts="" -> 23 passed in 0.44s (0 erros, 0 warnings)'
- 'orca_bridge.py memory-audit --json -> status=ok, 8 bots, warnings=0; harness-audit --json -> status=ok, warnings=[], app_version=1.4.309, 7 plugins'
- 'feedback-ledger.jsonl preservado read-only (113 registros, tail_hash SHA-256 fe9f8330ba967917ba9903e9568f8957e872bf77deab1f6a32452d52e8cb918f, mtime intacto)'
nao_verificado:
- 'fechamento formal da calibracao seq 107 em feedback-ledger.jsonl (aguarda decisao do Tier 0)'
- 'evento vivo de watch-pr disparado por novo pull request real'
caminhos:
- scripts/ops/orca_bridge.py
- tests/test_orca_upgrade.py
- scripts/ops/orca_roi_telemetry.py
- tests/test_orca_roi_telemetry.py
- reports/agent-calibration/dossie-calibracao-pos-seq107-2026-12-13.md
- reports/agent-calibration/dossie-calibracao-pos-seq107-2026-12-13.json
revisoes_de_ancora:
- registro: registro-2026-12-13-upgrade-equipe-orca-5-pontos
  caminhos:
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente: estreia cross-harness amplia chat-send com chat_fanout (teto <=2), fallback unproven e telemetria read-only.'
- registro: registro-2026-12-13-otimizacao-harness-orca-subagentes
  caminhos:
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente: auditorias de harness e memoria seguem intactas com status ok e 0 warnings apos limpeza de caches residuais.'
- registro: registro-2026-12-13-fio-mailbox-cross-cli-e-reasoning-max
  caminhos:
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente: frota em 4 familias com reasoning no teto efetivo preservada e quantificada (H_norm=0.6038).'
- registro: registro-2026-12-13-orcamento-orca-1-4-309-chat-e-github
  caminhos:
  - scripts/ops/orca_bridge.py
  - tests/test_orca_upgrade.py
  parecer: 'Mantido vigente: corrige o nao_verificado anterior ao validar chat-send vivo em 4 familias Orca 1.4.309 e adicionar fallback unproven.'
---

# Estreia Cross-Harness (Neon High + Hydrogen High + Frota Orca em 4 Famílias)

1. **Ponte Orca (`scripts/ops/orca_bridge.py`):** `chat-send` passa a instruir resposta direta no chat (`reply_mode="chat"`), ignora entradas `kind == "tool"` com filtro por `expected_request_id`, tolera retorno `unproven` de `orca agent wait` via polling limitado (`_wait_and_read_chat`), e expõe `chat_fanout()` respeitando teto máximo de `2` execuções paralelas (`§6.3`).
2. **Telemetria Permanente & Dossiê Pós-`seq 107` (`scripts/ops/orca_roi_telemetry.py`):** coletor read-only (`sqlite3` `?mode=ro`, zero `subprocess`, zero escrita em `feedback-ledger.jsonl` protegida por `ensure_safe_output_path`) consolida ledger de calibração (`113` registros até `seq 112`, `4/3` sessões elegíveis, média `9,76 >= 9,70`), `orchestration.db` (`16` runs, `78` tasks, `1283` mensagens), `Aeris` longitudinal (`11` hops) e diversidade da frota (`H_norm = 0,6038` em `4` famílias).
3. **Execução & Gate Independente em 4 Famílias:** `Argus` (`Hy4 high`, `85.62s`), `Kunstwollen` (`Muse max`, `86.44s`), `Sentinela` (`Nemotron xhigh`, `38.37s`) e `Ars` (`DeepSeek max`, `209.29s`) entregaram contratos JSON `1.0` válidos com veredito `pass`, gerando o dossiê executivo [dossie-calibracao-pos-seq107-2026-12-13.md](agent-calibration/dossie-calibracao-pos-seq107-2026-12-13.md) e par `.json` para arbitragem presencial do Tier 0.
