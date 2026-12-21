---
id: registro-2026-11-14-stitch-skills-tsconfig-e-refatoracoes-sonar
tipo: registro
escopo: Site -- tsconfig/tipagem .agents/skills, remocao de exclude **/skills/** em settings.json e refatoracoes Sonar/Pyrefly
ecossistema: nexus-sota
autor: Gemini 3.8 Flash <noreply@google.com>
criado_em: '2026-11-14T14:01:00-03:00'
atualizado_em: '2026-11-14T14:01:00-03:00'
classes:
  - interno
  - medido
  - governanca
  - otimizacao
config_medida:
  congelada_em: '2026-11-14'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-14'
caminhos:
  - .agents/skills/tsconfig.json
  - .agents/skills/types/skill-targets.d.ts
  - .agents/skills/types/stubs-remotion/examples/ScreenSlide.d.ts
  - .agents/skills/types/stubs-remotion/screens.d.json.ts
  - .agents/skills/types/stubs-rn/src/theme.d.ts
  - .vscode/settings.json
  - llm/laya_bridge.py
  - llm/system2_local.py
  - reports/REGISTRO-2026-11-14-stitch-skills-tsconfig-e-refatoracoes-sonar.md
  - tests/test_ollama_cloud.py
verificado:
  - ruff check, ruff format --check e pyright (0 erros, 0 warnings) em llm/laya_bridge.py, llm/system2_local.py e tests/test_ollama_cloud.py
  - prettier --check aprovado em .agents/skills/tsconfig.json, .agents/skills/types/skill-targets.d.ts, types/stubs-remotion e types/stubs-rn
  - tsc -p .agents/skills/tsconfig.json com 0 erros e npm run typecheck (frontend) com saida 0
  - pytest tests/test_laya_bridge.py tests/test_system2_local.py tests/test_ollama_cloud.py -- 47 passed in 23.10s (0 erros, 0 warnings)
nao_verificado:
  - Suite integral (executada via pre-commit/pre-push via suite_verde.py e npm run sota:audit) antes deste registro ser gravado
referencias_nao_resolviveis:
  - tests/test_ollama_cloud.py
---

# Reconciliacao de Ancoras, Tipagem `.agents/skills` e Refatoracoes Sonar

1. **`.agents/skills/` (TypeScript isolado):** Criados `.agents/skills/tsconfig.json` e `.agents/skills/types/` (`skill-targets.d.ts`, `stubs-remotion/` e `stubs-rn/`) para tipar exemplos/templates multi-stack sem poluir `frontend/package.json`.
2. **`.vscode/settings.json`:** Removido `**/skills/**` dos excludes do SonarLint (mantendo `skills/**`) e calibrado `files.autoSave` para `off`.
3. **`llm/laya_bridge.py`, `llm/system2_local.py`, `tests/test_ollama_cloud.py`:** Extraidos helpers privados para reduzir complexidade cognitiva (`S3776`), constante `_CONTENT_TYPE_JSON` (`S1192`), remocao de `int()` redundante (Pyrefly) e isolamento das chamadas em `pytest.raises` (`S5778`).
4. **Reconciliacao:** Reconcilia as 42 ancoras vigentes sobre `.vscode/settings.json`, `llm/laya_bridge.py`, `llm/system2_local.py` e `tests/test_ollama_cloud.py`.
