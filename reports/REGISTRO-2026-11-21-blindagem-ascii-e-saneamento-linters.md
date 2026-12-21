---
id: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
tipo: registro
escopo: Site -- Blindagem ASCII em 26 modulos Python e saneamento Pyright/Pyrefly/SonarLint/CodeRabbit
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-11-21T09:14:00-03:00'
atualizado_em: '2026-11-21T09:14:00-03:00'
commit: HEAD
verificado:
- 'nexus ops check-ascii: 0 erros, 0 warnings nos modulos Python'
- 'ruff check nos 27 arquivos Python alterados: All checks passed'
- 'pytest em 11 suites de teste afetadas: 206 passed em 62.92s'
- 'cd frontend && npx tsc --noEmit: exit code 0'
- 'yaml.safe_load em .coderabbit.yaml: YAML OK'
nao_verificado:
- Execucao do Pyrefly CLI local fora do editor
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-11-21'
  toolchain: nexus ops check-ascii + ruff + pytest + tsc + record_gate.py
  so: Windows
classes:
- interno
- medido
- governanca
- registro
- ascii
- integridade
caminhos:
- .agents/skills/key-pool-audit/scripts/render_key_audit.py
- .coderabbit.yaml
- api/v1/handler_support.py
- api/v1/handlers.py
- cli/commands.py
- engine/canonical_poker_theory.py
- engine/gemma_server.py
- frontend/src/app/(user)/dashboard/files/page.tsx
- llm/gemini_decisions.py
- llm/key_observatory.py
- llm/model_registry.py
- llm/routing_policy.py
- llm/session.py
- llm/translategemma.py
- main.py
- reports/REGISTRO-2026-11-21-blindagem-ascii-e-saneamento-linters.md
- scripts/ops/record_index.py
- scripts/ops/suite_verde.py
- task_executor.py
- tests/test_gemini_decisions.py
- tests/test_gpt6_astra.py
- tests/test_hook_commit_msg.py
- tests/test_lancedb_chroma_dual_rag.py
- tests/test_model_catalog.py
- tests/test_requirements_sync.py
- tests/test_session_impact_evaluator.py
- tests/test_sota_deps_roi_2026_11.py
- tests/test_system2_local.py
- tests/test_task_dispatch_contract.py
- tests/test_translategemma.py
---

# Registro 2026-11-21: Blindagem ASCII e Saneamento de Linters

1. **Blindagem ASCII (26 modulos Python):**
   - Comentarios, docstrings e prosa normalizados para ASCII puro (--, secao, sem acentuacao).
   - Literais de runtime com semantica Unicode (UI Rich em 
ender_key_audit.py, regexes de llm/translategemma.py, testes Unicode e split em 	ests/test_model_catalog.py) convertidos para escapes Unicode com preservacao integral de AST e comportamento.
2. **Saneamento de Tipagem, Linters e Schema:**
   - 	ests/test_task_dispatch_contract.py: guarda 	yper_inst is None para resolver 
eportOptionalMemberAccess do Pyright.
   - llm/model_registry.py: extraida constante _MOTIVO_DESCONTINUADO_GEMINI_31_PRO (python:S1192).
   - engine/canonical_poker_theory.py: # type: ignore[import-untyped] no import opcional de scipy.optimize.linprog (Pyrefly untyped-import).
   - rontend/src/app/(user)/dashboard/files/page.tsx: substituicao de ternario aninhado por if / else if / else (	ypescript:S3358).
   - .coderabbit.yaml: migracao de 
eviews.instructions para 
eviews.path_instructions (path: **/*).
