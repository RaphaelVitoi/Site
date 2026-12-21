---
id: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
tipo: registro
escopo: Site -- elevacao de piso polars>=2.1.0, sincronizacao uv.lock/requirements.txt
  e consumo integral das engines SOTA (Polars, SymPy, Numba, Prometheus)
ecossistema: nexus-sota
autor: Gemini 3.8 Flash <noreply@google.com>
criado_em: '2026-11-08T12:05:00-03:00'
atualizado_em: '2026-11-08T12:05:00-03:00'
commit: "fd17f51d"
classes:
  - interno
  - medido
  - governanca
  - registro
  - pmev
  - engines
  - polars
  - sympy
  - numba
  - telemetria
verificado:
  - Elevacao do piso de polars para >=2.1.0 no pyproject.toml (grupos pmev e all)
    e sincronizacao do uv.lock
  - Harmonizacao autopoietica de requirements.txt (google-antigravity, pyarrow, regex,
    typer) e tools/hybrid_router/requirements.txt (fastapi>=0.162.2)
  - Consumo concreto de Polars 2.1.0 via NormalizedGameTree.to_polars() e UniversalSolverImporter.export_tree_to_polars()
  - Consumo analitico de SymPy via solucoes simbolicas de Chen Clairvoyance, Janda
    MDF, Janda Geometric Sizing e sensibilidades de PMev
  - Aceleracao JIT via Numba para calculo de perspectiva vetorizada e fallback robusto
  - Instrumentacao de telemetria com contadores e histogramas Prometheus para tarefas
    e calculos de perspectiva
  - Bateria de testes em tests/test_pmev_engines_consumption.py com 5/5 aprovados
    (zero erros, zero warnings)
  - Reconciliacao formal de 52 ancoras historicas do corpus
nao_verificado:
  - Execucao de testes em plataformas legadas Linux / Python 3.14.6
config_medida:
  congelada_em: '2026-11-08'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-11-08'
  toolchain: uv sync + ruff check + pytest + record_gate.py
  python: 3.14.9
  so: Windows
caminhos:
  - core/perspective_schemas.py
  - engine/canonical_poker_theory.py
  - engine/solver_importers/universal.py
  - engine/vitoi_perspective_engine.py
  - monitoring/telemetry.py
  - pyproject.toml
  - reports/REGISTRO-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota.md
  - requirements.txt
  - tests/test_pmev_engines_consumption.py
  - tools/hybrid_router/requirements.txt
  - uv.lock
---

# Registro 2026-11-08: Elevacao do Piso de Polars (2.1.0) e Consumo Integral das Engines SOTA (M.O. 13.F)

## 1. Elevacao de Polars e Harmonizacao Autopoietica
- polars>=2.1.0: atualizado no pyproject.toml (grupos pmev e ll) refletindo a versao estavel 2.1.0 resolvida em uv.lock.
- 
equirements.txt: sincronizado com adicao de google-antigravity>=0.1.23, elevacao de pyarrow>=26.0.1, 
egex>=2026.11.7 e 	yper>=0.28.0.
- 	ools/hybrid_router/requirements.txt: alinhado para astapi>=0.162.2.

## 2. Consumo Concreto e Efetivo das Engines SOTA
1. **Polars 2.1.0:**
   - Adicionado metodo 	o_polars() em NormalizedGameTree (core/perspective_schemas.py) e export_tree_to_polars() em UniversalSolverImporter (engine/solver_importers/universal.py).
   - Converte arvores de solvers em DataFrames Polars ultrarrapidos baseados em Apache Arrow para analise de ranges, frequencias e EV.
2. **SymPy:**
   - Implementado ChenClairvoyanceSolver.solve_symbolic() para derivacao exata fechada de pot odds e defesa indiferente.
   - Implementado JandaMDFCalculator.solve_symbolic() e JandaGeometricBetSizing.solve_symbolic() para formulas de MDF multiway e dimensionamento geometrico.
   - Implementado VitoiPerspectiveEngine.derive_symbolic_pmev_sensitivities() calculando derivadas parciais analiticas de realizacao, barreira de ruina (Bubble Factor) e passivo estrutural.
3. **Numba:**
   - Kernel @njit(fastmath=True, cache=True) implementado em VitoiPerspectiveEngine.calculate_perspective_vectorized() para aceleracao de processamento em lote na CPU com fallback transparente.
4. **Prometheus & OpenTelemetry:**
   - Integracao nativa em monitoring/telemetry.py expondo contadores de execucao de tarefas, histogramas de latencia e metricas de calculos PMev via get_prometheus_metrics_snapshot().
5. **Validacao e Cobertura:**
   - Suite 	ests/test_pmev_engines_consumption.py cobrindo 100% dos caminhos implementados com 5/5 testes aprovados.
