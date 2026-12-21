---
id: registro-2026-12-15-solvers-reconciliacao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-15T18:07:44-03:00"
atualizado_em: "2026-12-15T18:07:44-03:00"
classes:
  - interno
  - medido
verificado:
  - "paridade dos tres backends novos medida nos testes staged (8 passed: LP n=40, CVaR seed 7, SMT AKQ em 2 pontos, probe vs realidade)"
nao_verificado:
  - "consumidores de producao alem dos prototipos de paridade: adocao por classe segue o roteamento do portfolio conforme demanda real"
caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - engine/solver_portfolio.py
  - pyproject.toml
  - tests/test_solver_backends_parity.py
  - uv.lock
---

# Registro 2026-12-15 — solvers @latest: reconciliacao de ancoras

Integracao cvc5/highspy/clarabel ao solver_portfolio com testes de
paridade; bitwuzla/ortools registrados bloqueados por wheel cp315.
