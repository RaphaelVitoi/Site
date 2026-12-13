---
id: doc-2026-12-13-orca-arcabouco-registros
title: "Arcabouço Oficial de Registros da Equipe Orca (Sob Demanda)"
tipo: doc
escopo: Site — Equipe Orca Tier 1.5 e todos os condutores Tier 1
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T12:45:00-03:00'
atualizado_em: '2026-12-13T12:45:00-03:00'
verificado:
- Todos os ponteiros verificados existentes no repositorio e homes Orca em 2026-12-13
nao_verificado:
- Cobertura de carga futura de H-KW-01..03 em rajadas >=10x e 8x4 subagentes
caminhos:
- docs/orca-arcabouco-registros.md
- docs/orca-team-links.md
- data/orca_rl_ledger.jsonl
- scripts/ops/orca_rl.py
- scripts/ops/orca_bridge.py
- schemas/orca_handoff_contract.schema.json
- .agents/skills/fractal-delegation/SKILL.md
- .agents/skills/marionetista/SKILL.md
---

# Arcabouço Oficial de Registros da Equipe Orca

> **REGRA DE CARGA SOB DEMANDA (OBRIGATÓRIA):** este arcabouço existe para ser **consultado exclusivamente sob arbitragem, demanda explícita, gatilho/palavra-chave ou pesquisa pontual**. É proibido carregá-lo integralmente na abertura de sessão — use `python scripts/ops/orca_bridge.py registry-query --keyword <termo> --json` ou navegue diretamente pela linha exata do índice abaixo.

## 1. Protocolo de Busca, Subida e Descida (Fractalismo)

1. **Na descida (Tier 0/Tier 1 → Virtus → Especialistas):** despache apenas o envelope enxuto e os **gatilhos relevantes**. Nunca copie documentos inteiros no prompt nem para `~/.orca/bots/*/MEMORY.md`.
2. **Na execução (sob arbitragem, dúvida, palavra-chave ou pesquisa):** o bot consulta `memory/arcabouco-orca.md` (ou `orca_bridge.py registry-query`) e lê somente a fonte primária correspondente.
3. **Na subida (Devolutório Obrigatório):** toda entrega retorna com bloco JSON validado pelo `schemas/orca_handoff_contract.schema.json` contendo `devolutorio` (`aprendizado`, `ajuste_sugerido`, `propagacao_memoria`, `gatilhos_arcabouco`). O aprendizado e os ajustes alimentam o **Sistema de RL Persistente** (`scripts/ops/orca_rl.py` → `data/orca_rl_ledger.jsonl`), geram `memory/rl-profile.md` em cada casa e sobem comprimidos até Tier 1/Tier 0 — de onde novas calibrações redesçam adaptadas a cada nó.

## 2. Indice Estruturado (consulta por `orca_bridge.py registry-query`)

| Gatilhos / Palavras-Chave | Categoria | Fonte Primária | Escopo | Dono |
| :--- | :--- | :--- | :--- | :--- |
| excelencia, cosmovisao, occam, e_eff, snr, etica | constituicao | Site/.claude/GOVERNANCA/COSMOVISAO.md | Indice E, pureza sinal/massa eta_SNR e veto etico | Tier 0 / Ars |
| governanca, soberania, raiz, metacognicao, c1-c9, target_lock | governanca | CLAUDE.md | Governanca multiprojeto raiz (~/.gemini/CLAUDE.md) | Tier 0 / Tier 1 |
| identidade, tier15, virtus, manifest, catalogo, routing | governanca | Site/data/agents_manifest.json | Registro dos 20 agentes incl. @virtus Tier 1.5 | Tier 1 / Virtus |
| fractal, delegacao, piramide, fast-path, l1, l2, l3, raci, chat-send, watch-pr | protocolo | Site/.agents/skills/fractal-delegation/SKILL.md | Protocolo fractal, 4 subagentes, Fio mailbox e 1.4.309 | Virtus / Fio |
| marionetista, pipeline-3, sprint, stall, worker-start, anti-idle | protocolo | Site/.agents/skills/marionetista/SKILL.md | Overlay temporario para sprints longas e destrave | Virtus / Tier 1 |
| orchestration, cli, workers, orca-cli, terminal, worktree | protocolo | C:/Users/rapha/.agents/skills/orchestration/SKILL.md | Stub versionado `ORCA skills get orchestration` + ponte CHICO | Todos Tier 1 / Orca |
| devolutorio, schema, envelope, contrato, handoff_contract, json | contrato | Site/schemas/orca_handoff_contract.schema.json | Schema JSON de envio/retorno e objeto `devolutorio` | Ars / Virtus |
| rl, reforco, reward, ema, desvio, escalonamento, rl-profile | aprendizagem | Site/scripts/ops/orca_rl.py | Motor RL proporcional personalizado por papel e EMA | Tier 1 / Aeris / Virtus |
| rl_ledger, historico_rl, episodios_orca, recompensas | aprendizagem | Site/data/orca_rl_ledger.jsonl | Ledger append-only persistente (agnostico ao Tier 1) | Aeris / Tier 1 |
| bridge, mailbox, lease, chat_fanout, memory-audit, harness-audit, registry-query | ferramenta | Site/scripts/ops/orca_bridge.py | CLI programatica Tier 1 <-> Equipe Orca | Virtus / Fio |
| suite_verde, suite_amarela, pre-commit, pre-push, check-head, z3, skipped | ci_gates | Site/scripts/ops/suite_verde.py | Isolamento Suite Amarela serial pos check-head | Sentinela / Artifex |
| feedback, ledger, calibracao, seq_107, seq_113, portao_calibracao | calibracao | Site/reports/agent-calibration/feedback-ledger.jsonl | Cadeia SHA-256 de notas Tier 0 e portao de calibracao | Tier 0 / Ars |
| telemetria, roi, h_norm, aeris, longitudinal, orchestration_db | telemetria | Site/scripts/ops/orca_roi_telemetry.py | Telemetria read-only (?mode=ro) e diversidade de frota | Aeris / Tier 1 |
| predicao, h-kw, montecarlo, blueprint, laya, timesfm, vagaml | predicao | Site/reports/orca-team-test-2026-12-08/blueprint-equipe-orca-predicao-2026-12-12.md | Arquitetura preditiva Kunstwollen + Aeris | Kunstwollen / Aeris |
| pmev, feeder, hm2, buckets, evidencia, falsificacao, h1-h12, benchmark | pesquisa_pmev | Site/data/pmev_evidence_bundle.v1.json | Corpus 100% HM2 (9.313 torneios, 1.11M maos) e H1-H12 | Tier 1 / Ars |
| espelho, vigia, fractal-run, operacoes_orca | historico | Site/reports/orca-team-test-2026-12-08/report.md | Evidencia fundadora da Equipe Orca (2026-12-08) | Virtus / Argus |
| memoria_virtus, substrato_minimo, mcp_architecture, mailbox_protocol | casas_bots | C:/Users/rapha/.orca/bots/virtus/memory/substrato-minimo.md | Substrato minimo fractal e topologia de MCPs compartilhados | Virtus |
| portao_registro, record_gate, ancoras, revisoes_de_ancora, cwv_gate | portoes | Site/scripts/ops/record_gate.py | Portoes obrigatorios de registro e ancoras vigentes | Ars / Sentinela |
| trilogia-sessao, preludio, antevisao, interludio, zoom-out, metacognicao, checkpoint, handoff, analise-recursiva, pattern-recognition, compact | protocolo | nucleo/rules_ssot/modules/session-trilogy-protocol.md | Trilogia 33/33/33% (W_eff), reativacao /compact e janelas Tier 1 | Todos Tiers / Tier 0 |

## 3. Regra de Higienização Longitudinal (`23:30`)

- Toda atualização em `data/orca_rl_ledger.jsonl` é refletida nas casas via `python scripts/ops/orca_bridge.py rl-sync --json`.
- Novas entradas em `docs/orca-arcabouco-registros.md` exigem verificação de existência física dos alvos e manutenção das colunas da tabela acima para manter `registry-query` determinístico.
