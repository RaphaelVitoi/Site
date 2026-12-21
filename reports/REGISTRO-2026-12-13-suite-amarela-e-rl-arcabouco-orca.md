---
id: registro-2026-12-13-suite-amarela-e-rl-arcabouco-orca
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T12:50:00-03:00'
atualizado_em: '2026-12-13T12:50:00-03:00'
classes:
- codigo
- governanca
- ci
- medido
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-12-13'
caminhos:
- .agents/skills/fractal-delegation/SKILL.md
- .agents/skills/marionetista/SKILL.md
- data/orca_rl_ledger.jsonl
- docs/orca-arcabouco-registros.md
- docs/orca-team-links.md
- reports/AUDITORIA-2026-12-13-equipe-orca-e-evolucao-pmev.md
- reports/HANDOFF-2026-12-13-ondas-0-3-suite-amarela-orca-rl.md
- reports/agent-calibration/feedback-ledger.jsonl
- schemas/orca_handoff_contract.schema.json
- scripts/ops/orca_bridge.py
- scripts/ops/orca_rl.py
- tests/test_orca_rl.py
verificado:
- Suite Amarela isolada fora da Suite Verde (-m "not suite_amarela") e executada em
  serie no .husky/pre-push apos check-head; validada no push 46bcbe68 em 25.0s (1
  passed, 6 skipped esperados Rust/SIMD/Measure, 0 erros, 0 warnings, selo verde c1b89941
  preservado)
- 'tests/test_suite_verde.py: 50 passed in 2.65s cobrindo exclusao, serialidade da
  Suite Amarela e ordem do .husky/pre-push'
- 'RL persistente personalizado (orca_rl.py + data/orca_rl_ledger.jsonl com 5 eventos
  reais de 2026-12-13), devolutorio no contrato JSON e Arcabouco sob demanda propagados
  aos 8 bots (memory-audit --clean-caches: status=ok, warnings=0)'
nao_verificado:
- Carga concorrente H-KW-01..03 e compilacao local de nexus_core_rust / quantum_tensor_engine
  (6 testes skipped da Suite Amarela permanecem declarados como nao executados)
- Nova rodada RL/devolutorio/skills/relatorios ainda nao commitada/pushed aguardando
  ordem expressa do Tier 0
---
# Registro Oficial: Suite Amarela no Pre-Push, RL Persistente e Arcabouco Orca

## 1. Suite Amarela (Isolamento Pos-Suite Verde no `.husky/pre-push`)

1. **Motivacao:** evitar reruns completos da Suite Verde (`-n 6 --dist loadfile`) por sensibilidade a jitter paralelo de CPU no teste acoplado de latencia Z3 ou pelos 6 testes condicionais a binarios Rust/SIMD nao compilados e perfil Chrome Measure `:9226`.
2. **Testes migrados para `@pytest.mark.suite_amarela` (7 testes):**
   - `tests/control_plane/test_z3_gate.py::test_z3_gate_coupled_solve_latency_p95_under_50ms` (executado e aprovado em serie)
   - `tests/test_arbitrator.py::test_rust_core_available` (`skipped`: `nexus_core_rust` nao compilado)
   - `tests/test_arbitrator.py::test_nexus_core_rust_direct_execution` (`skipped`: `nexus_core_rust` nao compilado)
   - `tests/test_cwv_gate_amostragem_ttfb.py::test_mediana_e_exata_e_todas_as_amostras_sao_publicadas` (`skipped`: perfil `:9226` ausente)
   - `tests/test_tensor_engine.py::test_perspective_simd_isometry` (`skipped`: `quantum_tensor_engine` nao compilado)
   - `tests/test_tensor_engine.py::test_icm_distortion_simd_isometry` (`skipped`: `quantum_tensor_engine` nao compilado)
   - `tests/test_tensor_engine.py::test_avx512_wide_lane_isometry` (`skipped`: `quantum_tensor_engine` nao compilado)
3. **Contrato CI implementado em `pyproject.toml`, `scripts/ops/suite_verde.py` e `.husky/pre-push`:**
   - Suite Verde exclui `-m "not suite_amarela"` por padrao em `rodar_suite` e `rodar_bucket_core`, selando `.git/sota-suite-verde` no `pre-commit` (`70.68%` cobertura, `0` erros, `0` skipped no commit `46bcbe68`).
   - `.husky/pre-push` executa `git lfs pre-push "$@"`, `suite_verde.py check-head` e em seguida `suite_verde.py amarela` em serie (`-p no:xdist --no-cov -m suite_amarela`, cache em `buckets.amarela`); falha da Suite Amarela nao apaga `.git/sota-suite-verde`.

## 2. Sistema de RL Persistente, Devolutorio e Arcabouco Sob Demanda (Equipe Orca Tier 1.5)

1. **Aprendizado por Reforco Persistente (`scripts/ops/orca_rl.py` + `data/orca_rl_ledger.jsonl`):**
   - Pesos personalizados por papel somando `1.0` (`Ars`, `Sentinela`, `Argus`, `Artifex`, `Kunstwollen`, `Aeris`, `Virtus`, `Fio` -> pasta `tinsel`), recompensa proporcional `[-1.0, +1.0]`, EMA (`alpha=0.30`) e escalonamento automatico (`3x` -> `Virtus`, `6x` -> `Tier 1 23:30`), agnostico ao `origin_conductor` em comando.
   - Semeado exclusivamente com os `5` eventos reais medidos em `2026-12-13` e espelhado para `C:\Users\rapha\.orca\bots\*\memory\rl-profile.md` nos `8` bots via `orca_bridge.py rl-sync`.
2. **Devolutorio Obrigatorio e Fix de Parser (`schemas/orca_handoff_contract.schema.json` + `scripts/ops/orca_bridge.py`):**
   - Adicionado `$defs.devolutorio` (`aprendizado`, `ajuste_sugerido`, `propagacao_memoria`, `gatilhos_arcabouco`), corrigido `_FENCED_JSON_RE` (`\{.*?\}`) para suportar JSON aninhado e expostos `rl-record`, `rl-status`, `rl-sync`, `registry-query` e `--require-devolutorio`.
3. **Arcabouco Oficial Sob Demanda & Skills:**
   - Oficializado `docs/orca-arcabouco-registros.md` (carregado apenas sob arbitragem, demanda, palavra-chave ou pesquisa), propagado aos `8` bots em `C:\Users\rapha\.orca\bots\*` (`SOUL.md`, `arcabouco-orca.md`, `rl-profile.md`, linha `<= 240` chars em `MEMORY.md` preservando `· from:`), e atualizadas `fractal-delegation`, `marionetista` e `orchestration`.
