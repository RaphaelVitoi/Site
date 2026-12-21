---
id: registro-2026-12-14-reconciliacao-ancoras-deps-sonar
tipo: registro
escopo: "Site -- bump hypothesis/schemathesis e correcao SonarLint S7727 no contrato de evidencia PMev"
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-14T09:23:00-03:00"
commit: HEAD
classes:
  - interno
  - dependencias
caminhos: []
verificado:
  - "uv lock resolveu hypothesis 6.173.3 e schemathesis 4.36.0 (jsonschema-rs transitivo 0.66.0); uv sync --all-extras instalou as novas versoes no venv."
  - "pytest tests/test_sota_deps_roi_2026_11.py 16 passed com as versoes novas; jest do contrato de evidencia 3 passed; tsc typecheck rc=0."
  - "record_gate.py contra o diff staged reconciliado neste registro central."
nao_verificado:
  - "Re-scan do SonarLint no IDE para alem do S7727 tratado; suites completas alem das escopadas rodam no pre-commit e no CI."
  - "Merito historico dos registros ancorados; revisao de ancora, nao de conteudo."
---

# Reconciliação de âncoras (deps + S7727)
