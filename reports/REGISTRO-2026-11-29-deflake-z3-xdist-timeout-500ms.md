---
id: registro-2026-11-29-deflake-z3-xdist-timeout-500ms
tipo: registro
escopo: Site -- eliminacao dos flakes z3_gate e benchmark_ab sob pytest -n 6 por timeout do solver
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-29T02:35:00-03:00'
atualizado_em: '2026-11-29T02:35:00-03:00'
commit: HEAD
classes:
- interno
- registro
- testes
- control-plane
- deflake
caminhos:
- control_plane/benchmark_ab.py
- tests/control_plane/test_z3_gate.py
- reports/REGISTRO-2026-11-29-deflake-z3-xdist-timeout-500ms.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: '1'
  supervisao: assistida
  data_das_medicoes: '2026-11-29'
verificado:
- pytest tests/control_plane/test_z3_gate.py tests/control_plane/test_benchmark_ab.py -q -- 8/8 PASSED
- 'causa raiz: Z3ConstraintGate timeout_ms=50 retorna UNKNOWN sob saturacao de CPU do xdist; corrigido
  para 500ms nos testes de corretude e no ControlPlaneConfig do benchmark (teto do campo: 5000)'
- teste de latencia p95 mantem timeout_ms=50 — o SLO de 50ms e o contrato sob teste
nao_verificado:
- Suite completa -n 6 (rodada pelo portao pre-commit deste commit)
- Flake residual teorico do teste p95 wall-clock sob contencao extrema
revisoes_de_ancora:
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - control_plane/benchmark_ab.py
  - tests/control_plane/test_z3_gate.py
  parecer: 'Revisado em 2026-11-29 (Devin, SWE-2 Flash): o bump de z3_timeout_ms para 500ms no ControlPlaneConfig
    do braco B e nos testes de corretude do z3_gate nao altera metricas, KPIs nem oraculos do benchmark
    — remove apenas a nao-determinacao por contencao de CPU do xdist.'
---

# REGISTRO — Deflake Z3 sob xdist (2026-11-29)

## Causa raiz
`Z3ConstraintGate(timeout_ms=50)` devolve `UNKNOWN` quando o solver Z3
estoura o teto de 50ms. Sob `pytest -n 6` a contencao de CPU alonga o
tempo de parede do solver alem do orcamento mesmo para specs triviais:

- `tests/control_plane/test_z3_gate.py`: asserts de SAT/UNSAT/core
  falhavam quando o solver retornava UNKNOWN.
- `control_plane/benchmark_ab.py`: `ControlPlaneService` usa
  `z3_timeout_ms=50` (default do config); UNKNOWN no checkpoint
  desvia o termostato e a tarefa termina FAIL — observado 29/30 no
  braco B.

## Correcao
- Testes de corretude/validacao do gate: `timeout_ms=50 -> 500`
  (o teto nunca foi o objeto desses testes).
- Benchmark A/B: `ControlPlaneConfig(db_path=":memory:",
  z3_timeout_ms=500)` — o benchmark mede entrega de tarefas, nao o
  orcamento do solver; 500ms segue limitado (campo aceita <=5000).
- `test_z3_gate_coupled_solve_latency_p95_under_50ms` mantem
  `timeout_ms=50`: o SLO de latencia e o proprio contrato testado.

## Residual conhecido
O assert wall-clock `p95 < 50ms` do teste de latencia pode, em
tese, flakkar sob contencao extrema — e uma medida de SLO real e
foi mantida de proposito.
