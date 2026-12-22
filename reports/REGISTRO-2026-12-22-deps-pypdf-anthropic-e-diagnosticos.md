---
id: registro-2026-12-22-deps-pypdf-anthropic-e-diagnosticos
tipo: registro
escopo:
  Eleva pypdf 7.4.2, anthropic 2.24.0 e hypothesis 6.177.3; corrige consumidores
  (RAG, CLI, UI e skill Stitch) e diagnosticos SonarLint/Pyright da sessao
ecossistema: site
autor: Tinsel Alpha Free <noreply@opencode.ai>
criado_em: "2026-12-22T08:10:00-03:00"
atualizado_em: "2026-12-22T08:10:00-03:00"
classes:
  - interno
  - medido
  - dependencias
  - qualidade
caminhos:
  - .agents/skills/google-stitch-design/scripts/upload_to_stitch.py
  - cli/commands.py
  - frontend/src/app/(lab)/simulador/MasterSimulatorLoader.tsx
  - frontend/src/app/api/v1/rag/route.ts
  - frontend/src/components/home/HomeVideo.tsx
  - frontend/src/components/simulator/CanonicalLabContent.tsx
  - frontend/src/components/simulator/MasterSimulator.tsx
  - memory_rag.py
  - pyproject.toml
  - requirements.txt
  - scripts/ops/orca_bridge.py
  - scripts/ops/runtime_quality_probe.mjs
  - tests/test_sota_deps_roi_2026_11.py
  - uv.lock
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: c00bc37c364751de7be0b6227403063b979c0826
  session_id: ses_d62c41f48ffejmm5HilfW641bu
  condutor: Tinsel Alpha Free <noreply@opencode.ai>
  modelo: tinsel-alpha-free
  veiculo: opencode
  tier: "1"
  supervisao: assistida
  data_das_medicoes: "2026-12-22"
verificado:
  - "pypdf>=7.4.2,<8.0.0 e anthropic>=2.24.0 em pyproject.toml/requirements.txt;
    uv lock --upgrade-package pypdf --upgrade-package anthropic (pypdf
    7.4.0->7.4.2, anthropic 2.23.0->2.24.0, hypothesis 6.177.1->6.177.3); uv
    lock --check exit 0"
  - "pytest: 28 passed (test_file_slicing, test_sota_deps_roi_2026_11,
    test_requirements_sync, test_vscode_editor_config) + 30 passed
    (test_chunking_rag, test_indice_canonico, test_ingestao_superseded,
    test_etapa3_consumers_migration)"
  - "ruff check/format e pyright: 0 erros em memory_rag.py, cli/commands.py,
    tests/test_sota_deps_roi_2026_11.py e upload_to_stitch.py"
  - "npm run typecheck exit 0; eslint nos 4 TSX exit 0; prettier --check OK;
    jest 2 suites/15 testes passed"
  - "uv pip check e git diff --check limpos; sem ocorrencias de pypdf>=7.3.1 ou
    anthropic>=2.23.0 nos manifestos"
nao_verificado:
  - CI remoto pos-push em RaphaelVitoi/Site
pendencias: []
pendencias_resolvidas: []
---

# Elevações pypdf/anthropic/hypothesis e diagnósticos (2026-12-22)

Registro de reconciliação de âncoras para o commit que eleva `pypdf` a 7.4.2
(teto `<8.0.0` mantido), `anthropic` a 2.24.0 e `hypothesis` a 6.177.3, corrige
consumidores e resolve diagnósticos de editores na mesma árvore.

## Decisões

- `pypdf` 7.4.x: sem mudança de API para os consumidores (`PdfReader`,
  `PdfWriter`, `page.images`, `extract_text`, `outline`); o carregamento lazy de
  imagens do 7.4 só enumera IDs em `len(page.images)`.
- `anthropic` 2.24.0: novos modelos `claude-opus-5-6`/`claude-sonnet-5-6`
  **não** foram promovidos automaticamente ao `llm/model_registry.py` — exigem
  preço e capacidade verificados e arbitragem do Tier 0. O endpoint removido de
  Admin API keys não é usado pelo repositório.
- `memory_rag.py::_extract_pdf` passa a chamar `extract_text()` uma única vez
  por página; `cli/commands.py` corrige o model ID do probe Anthropic para
  `claude-haiku-5-5`.
- `upload_to_stitch.py`: `import urllib.error` e tipagem de `urlopen_kwargs`
  resolvem os dois achados do Pyright; o `# noqa: S310` do
  `urllib.request.Request` cita este registro (esquema http(s) validado antes da
  chamada, nunca `file:`).

## Evidências

- `uv lock --check` → `Resolved 271 packages`, exit 0
- `.venv\Scripts\python.exe -m pytest -q` → 28 + 30 passed (suites citadas)
- `npm run typecheck` → exit 0; `npx eslint` → exit 0; `npx prettier --check` →
  OK
- `npm --workspace frontend exec -- jest --runTestsByPath ...` → 15 passed
- `git diff --check` → exit 0
