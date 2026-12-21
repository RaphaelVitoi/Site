---
id: registro-2026-12-13-sonarlint-deps-e-reconciliacao-ancoras
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T01:25:23-03:00'
atualizado_em: '2026-12-13T01:25:23-03:00'
classes:
- interno
- medido
verificado:
- 'npx tsc --noEmit em frontend/ com exactOptionalPropertyTypes=true: exit 0 apos correcao typescript:S4782 em gemma/page.tsx'
- 'py_compile e ruff check em scripts/ops/orca_worktree_housekeeping.py e scripts/utils/ingest_rag.py: exit 0'
- uv lock resolveu 281 pacotes (vl-convert-python==1.9.0.post1; google-genai==3.9.0 mantem teto tenacity<9.2.0, piso >=9.1.4
  preservado)
- npm ls rimraf --depth=0 confirmou rimraf@6.1.5 com package-lock.json sincronizado
nao_verificado:
- execucao completa da suíte Playwright/SSR em frontend/ e execucao viva de scripts/utils/ingest_rag.py contra chromadb externo
caminhos:
- .claude/agent-memory/tinsel-alpha/NOTEPAD.md
- frontend/src/app/(lab)/templo/gemma/page.tsx
- package-lock.json
- package.json
- pyproject.toml
- requirements.txt
- scripts/ops/orca_worktree_housekeeping.py
- scripts/utils/ingest_rag.py
- uv.lock
---

# Registro — Saneamento SonarLint, Bumps de Dependências e Reconciliação de Âncoras

## Escopo entregue
1. **SonarLint (`Site`):**
   - `frontend/src/app/(lab)/templo/gemma/page.tsx` (`typescript:S4782`): removido `| undefined` redundante nas interfaces `ChatAttachment` e `Message`, com spread condicional compativel com `exactOptionalPropertyTypes`.
   - `scripts/ops/orca_worktree_housekeeping.py` (`python:S3516`): retorno dinamico (`1 if failures else 0`) rastreando falhas de `orca worktree rm`.
   - `scripts/utils/ingest_rag.py` (`python:S117`/`S1481`): removido o import nao utilizado `Metadata` de `_load_chromadb()`.
2. **Dependências (`Site`):**
   - `pyproject.toml`, `requirements.txt` e `uv.lock`: `vl-convert-python>=1.9.0.post1` e re-medicao de `tenacity>=9.1.4` (`google-genai==3.9.0` mantem `<9.2.0`).
   - `package.json` e `package-lock.json`: bump de `rimraf` `6.1.4 -> 6.1.5`.
3. **Memórias & Calibração 2026-12-12:** consolidados no mesmo commit os registros e anexos de `tinsel-alpha` e auditoria/ritual de `2026-12-12`.
