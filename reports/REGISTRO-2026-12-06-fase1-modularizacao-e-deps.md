---

id: registro-2026-12-06-fase1-modularizacao-e-deps
tipo: registro
escopo: Site -- Fase 1 (Onda 1A CLI nexus.py + do.ps1, Onda 1B worker/routines L0_DET + 79.31% cov, Onda 1C LanceDB-first
  RAG + compactacao 2.41 GB + upgrade lancedb 0.42.1 / z3-solver 5.5.0.0)
ecossistema: nexus-sota
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-06T09:35:00-03:00'
atualizado_em: '2026-12-06T09:53:00-03:00'
commit: HEAD
classes:
- interno
- registro
- medido
- arquitetura
- dependencias
- governanca
caminhos:
- data/ESTADO_DA_MEMORIA_DE_TRABALHO.json
- data/INDICE_CANONICO_GOVERNANCA.json
- do.ps1
- memory/notepad_memory.py
- memory/rag/__init__.py
- memory/rag/embeddings.py
- memory/rag/lancedb_backend.py
- memory_rag.py
- pyproject.toml
- reports/REGISTRO-2026-12-06-fase1-modularizacao-e-deps.md
- requirements.txt
- scripts/cli/commands/__init__.py
- scripts/cli/commands/agent_audit_routine.py
- scripts/cli/commands/antigravity.py
- scripts/cli/commands/control_and_code_mode.py
- scripts/cli/commands/core.py
- scripts/cli/commands/db_stats.py
- scripts/cli/commands/ops.py
- scripts/cli/commands/timesfm.py
- scripts/cli/commands/web_triad.py
- scripts/cli/nexus.py
- task_executor.py
- tests/test_guard_memoria.py
- tests/test_onda1b_runtime_and_routines.py
- tests/test_onda1c_memory_rag.py
- tests/test_quality_gate_contract.py
- tests/test_record_index.py
- tests/test_suite_isolada.py
- tests/test_vram_vulkan.py
- uv.lock
- worker/loop.py
- worker/routines.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.15.3
  so: Windows
  condutor: Gemini 4 Neon
  veiculo: antigravity
  tier: '1'
  supervisao: assistida
  data_das_medicoes: '2026-12-06'
verificado:
- 'Onda 1A: scripts/cli/nexus.py modularizado em 8 submodulos sob scripts/cli/commands/; ruff check/format e pyright scripts/cli
  0 erros; Pester do.test.ps1 9/9; 177 passed nos testes de regressao CLI/guard/VRAM/record_index/quality_gate/Dockerfile.'
- 'Onda 1B: worker/routines.py (L0_DET, 137 linhas) e fast-path em worker/loop.py; cobertura combinada elevada de 52.82% para
  79.31% (65 passed, 0 failed, 0 warnings); ruff/pyright 0 erros.'
- 'Onda 1C: data/lancedb compactado de 2458.04 MB (20564 versoes) para 47.71 MB (1 versao, 22574 rows intactas); memory_rag.py
  modularizado em memory/rag/* com chromadb opcional; 103 passed, 0 warnings; ruff/pyright 0 erros.'
- 'Dependencias: upgrade lancedb 0.41.0 -> 0.42.1, z3-solver 5.4.1.0 -> 5.5.0.0, types-psutil e types-PyYAML 20261122 -> 20261206;
  67 passed, 0 warnings, pyright 0 erros.'
nao_verificado:
- Fases futuras (Fase 2 Extensoes e Fase 3 Frontend).
referencias_nao_resolviveis:
  - scripts/cli/nexus.py
  - worker/loop.py
  - worker/routines.py
---

# Registro Fase 1 -- Modularizacao Core, Daemon L0_DET, LanceDB-First e Dependencias

- **Onda 1A (CLI & Shell):** [`scripts/cli/nexus.py`](../scripts/cli/nexus.py) modularizado em 8 submodulos sob `scripts/cli/commands/`; [`do.ps1`](../do.ps1) harmonizado com avisos `[DEPRECATED]` apontando para `nexus.ps1`.
- **Onda 1B (Daemon Fino `L0_DET`):** [`worker/routines.py`](../worker/routines.py) criado para rotinas deterministicas sem LLM (`db_audit_dag`, `db_purge_orphans`, `db_vacuum`, `daily_stats`, `bus_health`), acoplado em [`worker/loop.py`](../worker/loop.py) e [`task_executor.py`](../task_executor.py); cobertura combinada elevada de **52,82% para 79,31%** (`65 passed`).
- **Onda 1C (RAG & Armazenamento):** `data/lancedb` compactado de **2.458,04 MB (20.564 versoes)** para **47,71 MB (1 versao, 22.574 linhas)**; [`memory_rag.py`](../memory_rag.py) modularizado em [`memory/rag/`](../memory/rag/__init__.py) com `chromadb` movido para extra `legacy-chroma`.
- **Dependencias:** `lancedb` **0.42.1**, `z3-solver` **5.5.0.0**, `types-psutil` e `types-PyYAML` **20261206** sincronizados em `pyproject.toml`, `requirements.txt`, `uv.lock` e `.venv` (`67 passed`, `pyright` 0 erros).
