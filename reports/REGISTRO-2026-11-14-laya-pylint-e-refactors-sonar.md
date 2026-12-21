---
id: registro-2026-11-14-laya-pylint-e-refactors-sonar
tipo: registro
escopo: Site -- elevacao laya 0.4.32 e pylint 4.1.4 e refatoracoes estruturais S3776 nos modulos Python
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-11-14T23:52:00-03:00'
atualizado_em: '2026-11-14T23:52:00-03:00'
classes:
- interno
- medido
- governanca
- dependencias
config_medida:
  congelada_em: '2026-11-14'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-14'
caminhos:
- core/subagents_mesh.py
- llm/antigravity_sdk_bridge.py
- llm/routing_policy.py
- llm/system2_local.py
- pyproject.toml
- reports/REGISTRO-2026-11-14-laya-pylint-e-refactors-sonar.md
- scripts/ops/get_dashboard_telemetry.py
- uv.lock
verificado:
  - uv lock --upgrade-package laya --upgrade-package pylint + uv sync --inexact (laya 0.4.32, pylint 4.1.4)
  - ruff format --check e ruff check . nos modulos Python -- All checks passed
  - pyright nos 5 modulos Python -- 0 errors, 0 warnings, 0 informations; pylint 10.00/10 em llm/antigravity_sdk_bridge.py
  - scripts/ops/suite_verde.py apos edicao final -- exit 0 (0 erros, 0 warnings, arvore e1f41b12)
  - npm run sota:audit (cwv_gate.ps1 em http://localhost:3000) -- 0 erros, 2 warnings de cobertura CDP (9222/9223/9226 indisponivel apos edicao final; fases CVE, SRI/SHA-512 e Higiene PASS)
nao_verificado:
  - Re-execucao de CWV/Axe no npm run sota:audit apos a edicao final de _execute_cli_prompt por ausencia do runtime CDP em 9222/9223/9226 (medicao verde de 5 fases obtida antes dessa extracao)
  - Execucao em nuvem externa dos workflows GitHub Actions apos git push
referencias_nao_resolviveis:
  - core/subagents_mesh.py
  - llm/antigravity_sdk_bridge.py
  - llm/routing_policy.py
---

# Registro -- Elevacao laya 0.4.32, pylint 4.1.4 e Refatoracoes S3776

## O que mudou
- Dependencias Python em `pyproject.toml` e `uv.lock`: `laya >= 0.4.32` e `pylint >= 4.1.4` com pareamento preservado entre `[project.optional-dependencies].dev` e `[dependency-groups].dev`.
- Refatoracao modular em `core/subagents_mesh.py`, `llm/antigravity_sdk_bridge.py`, `llm/routing_policy.py`, `llm/system2_local.py` e `scripts/ops/get_dashboard_telemetry.py` com extracao de helpers de menor complexidade cognitiva (`S3776 <= 15`), `_execute_cli_prompt` + `_main` isolado, cache de `is_port_open` em telemetria e normalizacao simetrica de `:` em `_match_cached_llama_model`.
- Reconciliacao de 77 ancoras vigentes em `reports/` e `docs/superpowers/plans/`.

## Verificacao e portoes
- `ruff check .`, `ruff format --check` e `pyright` com 0 erros; `pylint` sem `W0621` e `10.00/10` em `llm/antigravity_sdk_bridge.py`.
- `scripts/ops/suite_verde.py`: 0 erros, 0 warnings.
- `npm run sota:audit`: 0 erros, 2 warnings de cobertura CDP apos edicao final (CVE, SRI/SHA-512 e Higiene aprovados).
