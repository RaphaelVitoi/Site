---
id: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
tipo: validacao
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-11-27T11:18:28-03:00'
atualizado_em: '2026-11-27T16:24:00-03:00'
classes:
- interno
- medido
- control-plane
- benchmark
caminhos:
- Dockerfile
- control_plane/__init__.py
- control_plane/benchmark_ab.py
- control_plane/cascade.py
- control_plane/config.py
- control_plane/crc.py
- control_plane/equivalence.py
- control_plane/mcp_tools.py
- control_plane/schema.sql
- control_plane/service.py
- control_plane/slow_loop.py
- control_plane/spectral.py
- control_plane/storage.py
- control_plane/thermostat.py
- control_plane/z3_gate.py
- core/sota_context_engine.py
- data/ESTADO_DA_MEMORIA_DE_TRABALHO.json
- docs/designs/SPEC_OMNIKERNEL_CONTROL_PLANE.md
- engine/skills_mcp_server.py
- pyproject.toml
- reports/VALIDACAO-2026-11-27-omnikernel-v1-1-ab-benchmark.md
- requirements.txt
- scripts/cli/nexus.py
- scripts/ops/autopoietic_daily_cycle.py
- scripts/setup/Setup-NexusProfile.ps1
- tests/control_plane/__init__.py
- tests/control_plane/test_benchmark_ab.py
- tests/control_plane/test_crc_and_slow_loop.py
- tests/control_plane/test_equivalence.py
- tests/control_plane/test_mcp_and_integration.py
- tests/control_plane/test_spectral_space.py
- tests/control_plane/test_storage_bitemporal.py
- tests/control_plane/test_thermostat_cascade.py
- tests/control_plane/test_z3_gate.py
- tests/fixtures/nexus_profile_template.ps1
- uv.lock
config_medida:
  congelada_em: '2026-11-27'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: HEAD
  host: Windows 11, i9-9900K, 31.8GB RAM, Python 3.14.9
  data_das_medicoes: '2026-11-27'
verificado:
- modo de execucao LIVE_GEMINI sobre 30 tarefas verificaveis
- Braço A (Baseline) entrega 28/30 (93.33%) a $0.000158/entrega
- Braço B (OmniKernel) entrega 30/30 (100.00%) a $0.000211/entrega
- razao de custo B/A = 1.3321x (economia -33.21%)
- latencia p95 do plano de controle = 3.691 ms e zero_regression_verified = True
- binding C z3-solver==5.4.1.0 (pip_audit 0 CVEs) verificado sobre contratos acoplados
  QF_LIA (engine=z3, p50=1.354 ms, p95=2.164 ms < 50 ms)
- concorrencia multi-worker SQLite WAL (BEGIN IMMEDIATE + backoff exponencial) --
  8 threads (80 escritas, 353.4 tx/s, p95=44.94 ms) e 4 processos spawn Windows (240
  tx, 173.6 tx/s, journal=wal, PRAGMA integrity_check=ok, 0 erros de lock)
- Dependencias elevadas e sincronizadas em uv.lock/.venv -- laya==0.5.6, hypothesis==6.170.22,
  schemathesis==4.34.4 e z3-solver==5.4.1.0 (pip_audit sem novos CVEs)
- Saneamento integral de 49 apontamentos SonarLint em control_plane/ (S3776, S1244,
  S3358, S8786, S5713, S107, S1192, S9152, S6663) com ruff check, ruff format e pyright
  0 erros/0 warnings
- Refatoracao adicional SonarLint em control_plane/benchmark_ab.py (S3776), control_plane/slow_loop.py
  (S3358) e control_plane/z3_gate.py (4x S3776) validada com ruff check/format 0 erros,
  25/25 tests/control_plane/ e suite_verde.py ensure verde (0 erros, 0 warnings, cobertura
  68.76%)
nao_verificado:
- execucao remota de CI GitHub Actions apos git push em origin/master
- replicacao distribuida multi-host sobre rede (fora do escopo local-first)
---

# Validacao A/B `NEXUS-OMNIKERNEL v1.1-EVOLVED` (30 Tarefas)

| Metrica | Braco A (Baseline) | Braco B (OmniKernel v1.1) | Delta / Razao |
| :--- | :---: | :---: | :---: |
| Entregas Verificadas | 28/30 (93.33%) | 30/30 (100.00%) | +6.67 p.p. |
| Chamadas LLM | 30 | 28 (L0_DET defletiu 2) | -2 |
| Custo / Entrega Verificada (USD) | \$0.000158 | \$0.000211 | 1.3321x (-33.21% economia) |
| Cache Hit no Prefixo | 0/1096 | 0.00% | medido via usage_metadata |
| Latencia Control Plane (p95) | N/A | 3.691 ms | meta <= 120 ms |
| Regressao Pos-Evolucao (Slow Loop) | N/A | 0.0% | `zero_regression_verified=True` |
| Solver SMT Binding C (`z3-solver==5.4.1.0`) | N/A | `p50=1.354 ms` / `p95=2.164 ms` | meta `< 50 ms`, 0 CVEs |
| Concorrencia SQLite WAL (8T / 4P spawn) | N/A | `353.4 tx/s` (8T) / `173.6 tx/s` (4P) | `journal=wal`, `integrity=ok`, 0 erros |
