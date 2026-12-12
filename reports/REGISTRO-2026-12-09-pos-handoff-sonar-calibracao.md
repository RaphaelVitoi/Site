---
id: registro-2026-12-09-pos-handoff-sonar-calibracao
tipo: registro
escopo:
  Site -- fechamento das recomendacoes do avaliador de impacto avancado -- lane
  serial da contra-prova CDP no suite_verde, allowlist opencode no provador de
  calibracao e registro do score 9.3 do Tier 0 no ledger
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-09T17:25:59-03:00"
atualizado_em: "2026-12-09T17:25:59-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - reports/agent-calibration/feedback-ledger.jsonl
  - scripts/ops/AgentCalibrationProvenance.ps1
  - scripts/ops/suite_verde.py
  - reports/impacto-sessao-2026-12-09-avancado.json
  - reports/impacto-sessao-2026-12-09-avancado.md
verificado:
  - tests/test_agent_calibration_provenance.py -- 86 passed apos a allowlist
    opencode nas duas listas do provador
  - ledger append -- sequencia 112, hash fe9f8330, cadeia valida com 113
    registros via Test-AgentCalibrationLedger.ps1 exit 0
  - contra-prova CDP serial -- executada verde com perfil Measure ativo (probe
    real, mediana de amostras) e pulo declarado sem instrumento
  - avaliador avancado -- fidelidade_commit conferida no HEAD, secao Handoff com
    4 itens, artefatos salvos em reports/impacto-sessao-2026-12-09-avancado
  - ruff check, C901 e format -- limpos em agents/, llm/ e scripts/ (131
    arquivos formatados, zero achados)
nao_verificado:
  - execucao autonoma das 23:30 e das 23:59 de hoje -- disparos manuais provados
    nas rodadas anteriores; a cadencia estreia hoje a noite
  - SonarLint em si (sem CLI no ambiente) -- S6845 suprimido com justificativa
    de acessibilidade, demais alertas corrigidos na fonte
  - CI remoto apos o push
revisoes_de_ancora: []
---

# REGISTRO 2026-12-09 — Pos-handoff: lane CDP serial, allowlist opencode e calibracao 9.3

Rodada posterior ao `HANDOFF-2026-12-09-biblioteca-formato`, executando as
recomendacoes ranqueadas do avaliador avancado (calibracao por ultimo, por ordem
do Tier 0).

## O que mudou

- **`suite_verde.py`**: lane serial `_contraprova_cdp_serial()` após a suite
  xdist — a contra-prova funcional de amostragem CDP (mediana do probe) rodava
  sempre pulada sob xdist; agora executa de verdade quando perfil Measure
  (:9226) e dev server (:3000) estao ativos, declara o pulo quando faltam, e
  reprova a suite se falhar. Validada nos dois estados (pulo declarado sem
  perfil; 1 passed com perfil ativo).
- **`AgentCalibrationProvenance.ps1`**: `opencode` adicionado à allowlist de
  veiculos e ao conjunto canonico derivado de `agent_identities.json`. Sem isso,
  todo feedback de condutor do harness OpenCode era inelegivel por construcao
  (motivos medidos: `unknown:conductor_vehicle` e
  `not_in_canonical_registry:conductor_model`).
- **Ledger de calibracao**: append da sequencia 112 com o score literal 9.3 do
  Tier 0 e o motivo verbatim (a automacao das 23:30 de ontem nao existia — ficou
  so codificada na skill com um nao_verificado do registrador; a tarefa foi
  criada e disparada hoje, resultado 0). Cadeia verificada: 113 registros.
- **Artefatos do avaliador avancado** (`impacto-sessao-2026-12-09-avancado.*`):
  payload completo com fidelidade de HEAD conferida (assinatura e sha da
  arvore), secao Handoff com 4 itens e ROI neutro declarado por baseline nao
  resolvido — ausencia de medicao comparativa, nao desempenho.

## Decisoes

- A lane serial reprova a suite quando o instrumento esta presente e a
  contra-prova falha — pulo so por ausencia declarada de instrumento, nunca por
  falha disfarcada.
- A allowlist ganha `opencode` nas duas camadas (veiculo e conjunto canonico)
  porque as duas respondem perguntas diferentes e as duas rejeitavam o condutor
  registrado; corrigir uma so manteria o registro inelegivel.
