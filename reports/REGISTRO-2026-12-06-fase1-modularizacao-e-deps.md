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
revisoes_de_ancora:
- registro: spec-2026-12-06-code-mode-gateway
  caminhos:
  - pyproject.toml
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos
    em scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: plan-dependency-boundary-reconciliation-2026-09-01
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - data/INDICE_CANONICO_GOVERNANCA.json
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): sincronizado ponteiro de MODUS_OPERANDI.md para Site/scripts/cli/commands/agent_audit_routine.py:29
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: auditoria-2026-08-31-integridade-e-integracao-antigravity
  caminhos:
  - tests/test_quality_gate_contract.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): leitura de fonte do quality_gate apontada para scripts/cli/commands/ops.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
  caminhos:
  - memory_rag.py
  - requirements.txt
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1C extraiu embeddings/LanceDB para memory/rag/* e tornou chromadb
    opcional com failover para DeterministicHashEmbedding mantendo _post_ollama_embed e agent metadata; lancedb>=0.42.1,<1.0.0
    sincronizado com pyproject.toml e remocao de chromadb do runtime obrigatorio. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: auditoria-2026-10-08-integralidade-backend
  caminhos:
  - pyproject.toml
  - requirements.txt
  - worker/loop.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; Onda 1B acoplou fast-path deterministico L0_DET em _task_wrapper antes de
    execute_task_workflow sem alterar ciclo LLM padrao. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  caminhos:
  - do.ps1
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A adicionou avisos [DEPRECATED] nao-destrutivos apontando
    para nexus.ps1 nos switches redundantes preservando 9/9 do.test.ps1 e mcp-bridge. Invariantes, fechamento Dockerfile e
    suites de contrato preservados com 0 erros.'
- registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: handoff-2026-09-22-integracao-system1-llm-dashboard
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: handoff-2026-09-30-expurgo-de-modelos-obsoletos-harmonizacao-qwen-e-calibracao
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - worker/loop.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206; Onda 1B acoplou fast-path deterministico L0_DET em _task_wrapper antes
    de execute_task_workflow sem alterar ciclo LLM padrao. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - memory_rag.py
  - pyproject.toml
  - scripts/cli/nexus.py
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1C extraiu embeddings/LanceDB para memory/rag/* e tornou chromadb
    opcional com failover para DeterministicHashEmbedding mantendo _post_ollama_embed e agent metadata; packages inclui scripts.cli.commands,
    memory e memory.rag; ruff per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0,
    z3-solver>=5.5.0.0, types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; Onda 1A reduziu nexus.py para entrypoint
    fino (8 submodulos em scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes; lockfile atualizado
    apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes,
    fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
  caminhos:
  - worker/loop.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1B acoplou fast-path deterministico L0_DET em _task_wrapper
    antes de execute_task_workflow sem alterar ciclo LLM padrao. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  caminhos:
  - do.ps1
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A adicionou avisos [DEPRECATED] nao-destrutivos apontando
    para nexus.ps1 nos switches redundantes preservando 9/9 do.test.ps1 e mcp-bridge. Invariantes, fechamento Dockerfile e
    suites de contrato preservados com 0 erros.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - memory_rag.py
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1C extraiu embeddings/LanceDB para memory/rag/* e tornou chromadb
    opcional com failover para DeterministicHashEmbedding mantendo _post_ollama_embed e agent metadata; packages inclui scripts.cli.commands,
    memory e memory.rag; ruff per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0,
    z3-solver>=5.5.0.0, types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado
    com pyproject.toml e remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: handoff-2026-11-29-deps-calibracao-e-hub-files
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: handoff-2026-12-06-code-mode-e-turbo-2-11-14
  caminhos:
  - pyproject.toml
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos
    em scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: plano-frentes-abertas-2026-09-08
  caminhos:
  - requirements.txt
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e remocao
    de chromadb do runtime obrigatorio. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-09-01-resolucao-de-skill-e-referencia-por-ponto-de-partida
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-09-04-sanear-worker-loop-e-desambiguacao-lsp
  caminhos:
  - worker/loop.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1B acoplou fast-path deterministico L0_DET em _task_wrapper
    antes de execute_task_workflow sem alterar ciclo LLM padrao. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: registro-2026-09-05-fechamento-do-ciclo-de-calibracao
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-09-05-saneamento-nexus-ollama-e-auto-diagnostico
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-09-07-procedencia-do-timesfm-e-json-do-cli
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-09-08-alternancia-de-extensoes-no-portao-de-registro
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-09-08-ruff-format-e-o-ci-vermelho
  caminhos:
  - scripts/cli/nexus.py
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes; leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-09-09-remediacao-dependabot-httpx2
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-09-13-g2-so-bloqueia-registro-vigente
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
  caminhos:
  - requirements.txt
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e remocao
    de chromadb do runtime obrigatorio. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic
  caminhos:
  - do.ps1
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A adicionou avisos [DEPRECATED] nao-destrutivos apontando
    para nexus.ps1 nos switches redundantes preservando 9/9 do.test.ps1 e mcp-bridge; Onda 1A reduziu nexus.py para entrypoint
    fino (8 submodulos em scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento
    Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-09-17-integracao-dream-rsi-e-timesfm-autopoiese
  caminhos:
  - task_executor.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1B delegou _extract_dependencies e handlers DB/stats CLI para
    worker/routines.py preservando contratos e exit codes. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: registro-2026-09-18-dashboard-notificacoes-e-recomendacoes-acionaveis
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-09-18-interceptador-silencioso-par2-e-dream-rsi-sem-consumidor
  caminhos:
  - task_executor.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1B delegou _extract_dependencies e handlers DB/stats CLI para
    worker/routines.py preservando contratos e exit codes. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: registro-2026-09-18-saneamento-token-budget-e-harmonizacao-timesfm30
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
  caminhos:
  - memory_rag.py
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1C extraiu embeddings/LanceDB para memory/rag/* e tornou chromadb
    opcional com failover para DeterministicHashEmbedding mantendo _post_ollama_embed e agent metadata; Onda 1A reduziu nexus.py
    para entrypoint fino (8 submodulos em scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes,
    fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-09-24-correcao-markup-rich-e-wrappers-cli
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-09-24-refino-vram-atalhos-ceo-dashboard
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-09-24-retificacao-hardware-gpu-amd-vulkan
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-09-30-expurgo-de-modelos-obsoletos-e-reconciliacao-de-ancoras
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-10-04-remediacao-dependabot-pypdf
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
  caminhos:
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0,
    types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: registro-2026-10-06-strata-moe-125b-e-dashboard-nexus
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - worker/loop.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206; Onda 1B acoplou fast-path deterministico L0_DET em _task_wrapper antes
    de execute_task_workflow sem alterar ciclo LLM padrao. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: registro-2026-10-10-evolucao-malha-agentica-sota-v8-gold
  caminhos:
  - task_executor.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1B delegou _extract_dependencies e handlers DB/stats CLI para
    worker/routines.py preservando contratos e exit codes. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
  caminhos:
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0,
    types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  caminhos:
  - memory_rag.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1C extraiu embeddings/LanceDB para memory/rag/* e tornou chromadb
    opcional com failover para DeterministicHashEmbedding mantendo _post_ollama_embed e agent metadata. Invariantes, fechamento
    Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-10-19-saneamento-sonarqube-timesfm-e-a11y
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-10-19-verificacao-neural-timesfm-e-evolucao-ecossistema
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - do.ps1
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A adicionou avisos [DEPRECATED] nao-destrutivos apontando
    para nexus.ps1 nos switches redundantes preservando 9/9 do.test.ps1 e mcp-bridge. Invariantes, fechamento Dockerfile e
    suites de contrato preservados com 0 erros.'
- registro: registro-2026-10-20-saneamento-quality-gate-ascii-e-reconciliacao-de-ancoras
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-10-26-saneamento-tipagem-linters-e-reconciliacao-de-ancoras
  caminhos:
  - tests/test_guard_memoria.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): fixture nx atualizada para importar scripts.cli.nexus diretamente
    em vez de modulo isolado fora de sys.modules. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  caminhos:
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0,
    types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - pyproject.toml
  - scripts/cli/nexus.py
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos
    em scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes; lockfile atualizado apenas para lancedb
    0.42.1, z3-solver 5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile
    e suites de contrato preservados com 0 erros.'
- registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-08-integracao-sota-suite-antigravity-sdk-cli-acp
  caminhos:
  - scripts/cli/nexus.py
  - tests/test_quality_gate_contract.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes; leitura de fonte do quality_gate apontada
    para scripts/cli/commands/ops.py apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-09-automacao-modelos-locais-ollama-e-subagentes
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-10-google-genai-3-1-0
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-12-review-sweeps-endurecimento-sota
  caminhos:
  - memory/notepad_memory.py
  - memory_rag.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1C marcou modulo como FROZEN/ARCHIVED-CANDIDATE mantendo constantes
    de versao e fixture para test_memoria_de_trabalho.py; Onda 1C extraiu embeddings/LanceDB para memory/rag/* e tornou chromadb
    opcional com failover para DeterministicHashEmbedding mantendo _post_ollama_embed e agent metadata. Invariantes, fechamento
    Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-11-13-avisos-do-portao-e-saude-da-malha
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
  caminhos:
  - pyproject.toml
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-14-llama-cpp-b12387-router-9931
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
  caminhos:
  - memory_rag.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1C extraiu embeddings/LanceDB para memory/rag/* e tornou chromadb
    opcional com failover para DeterministicHashEmbedding mantendo _post_ollama_embed e agent metadata. Invariantes, fechamento
    Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-17-auditoria-fortificacao-backend-5-fases
  caminhos:
  - worker/loop.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1B acoplou fast-path deterministico L0_DET em _task_wrapper
    antes de execute_task_workflow sem alterar ciclo LLM padrao. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: registro-2026-11-17-elevacao-deps-google-genai-openai
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-17-fase-3-backend-estrutural-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - scripts/cli/nexus.py
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em scripts/cli/commands/)
    preservando arvore Typer e re-exportacoes de testes; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0,
    types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  caminhos:
  - do.ps1
  - pyproject.toml
  - task_executor.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A adicionou avisos [DEPRECATED] nao-destrutivos apontando
    para nexus.ps1 nos switches redundantes preservando 9/9 do.test.ps1 e mcp-bridge; packages inclui scripts.cli.commands,
    memory e memory.rag; ruff per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0,
    z3-solver>=5.5.0.0, types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; Onda 1B delegou _extract_dependencies
    e handlers DB/stats CLI para worker/routines.py preservando contratos e exit codes. Invariantes, fechamento Dockerfile
    e suites de contrato preservados com 0 erros.'
- registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
  caminhos:
  - pyproject.toml
  - requirements.txt
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0
    erros.'
- registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff
  caminhos:
  - worker/loop.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1B acoplou fast-path deterministico L0_DET em _task_wrapper
    antes de execute_task_workflow sem alterar ciclo LLM padrao. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  caminhos:
  - task_executor.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1B delegou _extract_dependencies e handlers DB/stats CLI para
    worker/routines.py preservando contratos e exit codes. Invariantes, fechamento Dockerfile e suites de contrato preservados
    com 0 erros.'
- registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - memory_rag.py
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1C extraiu embeddings/LanceDB para memory/rag/* e tornou chromadb
    opcional com failover para DeterministicHashEmbedding mantendo _post_ollama_embed e agent metadata; packages inclui scripts.cli.commands,
    memory e memory.rag; ruff per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0,
    z3-solver>=5.5.0.0, types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado
    com pyproject.toml e remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
  caminhos:
  - data/INDICE_CANONICO_GOVERNANCA.json
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): sincronizado ponteiro de MODUS_OPERANDI.md para Site/scripts/cli/commands/agent_audit_routine.py:29
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
  caminhos:
  - pyproject.toml
  - tests/test_record_index.py
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML
    6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-12-03-nexus-worker-read-only-cache-e-god-mode
  caminhos:
  - scripts/cli/nexus.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): Onda 1A reduziu nexus.py para entrypoint fino (8 submodulos em
    scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes. Invariantes, fechamento Dockerfile e suites
    de contrato preservados com 0 erros.'
- registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lockfile atualizado apenas para lancedb 0.42.1, z3-solver
    5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato
    preservados com 0 erros.'
- registro: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): packages inclui scripts.cli.commands, memory e memory.rag; ruff
    per-file-ignores cobre scripts/cli/**; chromadb movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0,
    types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206; lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e
    remocao de chromadb do runtime obrigatorio; lockfile atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil
    7.2.2.20261206 e types-PyYAML 6.0.12.20261206. Invariantes, fechamento Dockerfile e suites de contrato preservados com
    0 erros.'
- registro: validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
  caminhos:
  - tests/test_record_index.py
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): leitura de fonte da 13.C apontada para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A. Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - data/ESTADO_DA_MEMORIA_DE_TRABALHO.json
  - pyproject.toml
  - requirements.txt
  - scripts/cli/nexus.py
  - uv.lock
  parecer: 'Revisado em 2026-12-06 (Onda 1A/1B/1C + deps): sincronizado ponteiro de consumidor notepad_active.md para scripts/cli/commands/agent_audit_routine.py
    apos Onda 1A; packages inclui scripts.cli.commands, memory e memory.rag; ruff per-file-ignores cobre scripts/cli/**; chromadb
    movido para extra opcional legacy-chroma; lancedb>=0.42.1,<1.0.0, z3-solver>=5.5.0.0, types-psutil>=7.2.2.20261206 e types-PyYAML>=6.0.12.20261206;
    lancedb>=0.42.1,<1.0.0 sincronizado com pyproject.toml e remocao de chromadb do runtime obrigatorio; Onda 1A reduziu nexus.py
    para entrypoint fino (8 submodulos em scripts/cli/commands/) preservando arvore Typer e re-exportacoes de testes; lockfile
    atualizado apenas para lancedb 0.42.1, z3-solver 5.5.0.0, types-psutil 7.2.2.20261206 e types-PyYAML 6.0.12.20261206.
    Invariantes, fechamento Dockerfile e suites de contrato preservados com 0 erros.'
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
