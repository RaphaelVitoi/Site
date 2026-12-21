---
id: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
tipo: registro
escopo: Site
autor: Gemini 4 Hydrogen
criado_em: '2026-12-02'
commit: pending
classes:
- interno
caminhos:
- .husky/pre-commit
- .husky/pre-push
- scripts/ops/record_gate.py
- scripts/ops/record_index.py
- scripts/ops/suite_verde.py
- tests/conftest.py
- tests/test_hook_commit_msg.py
- tests/test_record_index.py
- tests/test_suite_verde.py
verificado:
- 'ruff format --check, ruff check e pyright: 0 erros nos 7 arquivos Python alterados'
- 'sh -n .husky/pre-commit .husky/pre-push: saida 0'
- 'pytest tests/test_record_index.py: 54 passed em 43.37s (0 erros, 0 warnings; setup construir 9.78s)'
- 'pytest -n 6 --dist loadfile tests/test_suite_verde.py tests/test_hook_commit_msg.py: 0 erros, 0 warnings'
- 'scripts/ops/suite_verde.py outliers: 110.0s, 0 erros, 0 warnings'
- 'scripts/ops/suite_verde.py ensure (SOTA_SUITE_WORKERS=4, --cov, --dist loadfile): 241.49s (4m01s), Total de Erros
  0, Total de Warnings 0, Nao Executados 0, cobertura 68.43%, arvore 43b6eec2'
nao_verificado:
- Record-AgentCalibration.ps1 nao executado (ciclo de calibracao segue em 2/3 sessoes)
- Modernizacao dos labels historicos (Claude Opus 5 / Gemini 3.8 Flash) em tests/test_hook_commit_msg.py adiada
  fora de escopo
---

# Registro — Otimizacao da Suite (Batch, Cache, Isomorfismo, Pread) & Pre-Push Essencial

## Resumo Executivo

- **Batching, cache e isomorfismo em `scripts/ops/record_gate.py` e `scripts/ops/record_index.py`:** substitui milhares de spawns `git.exe` por `git cat-file --batch`, `git check-ignore -z --stdin`, `git rev-list HEAD` + `git rev-list --all` com memoizacao, cache por classe de equivalencia `(limpo, dir)` e fixtures `scope="module"` em `tests/test_record_index.py` (`~450s+ -> 43.37s`).
- **Isolamento lock-free em `tests/test_hook_commit_msg.py`:** cada teste copia o indice git via `GIT_INDEX_FILE` em `tmp_path`, eliminando corridas em `.git/index.lock`.
- **Guarda Windows xdist para `safetensors` em `tests/conftest.py`:** aplica `backend="pread"` sob `PYTEST_XDIST_WORKER` no Windows para evitar `access violation` de `mmap` em `torch.storage`.
- **Bucketing e pre-push essencial em `scripts/ops/suite_verde.py`, `.husky/pre-commit` e `.husky/pre-push`:** adiciona `lock-core`, `outliers`, `buckets` e `check-head` (<0,35s), concentrando as verificacoes integrais no `pre-commit` com cobertura total (`241.49s`, `68.43%`).
- **Higiene de lint/tipagem:** corrige `Pyrefly unsupported-operation` em `scripts/ops/suite_verde.py` e `SonarLint S1192`/`S3776` em `scripts/ops/record_gate.py`.
