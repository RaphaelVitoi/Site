---
id: registro-2026-12-12-conftest-isolamento-git-hook
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: "2026-12-12T23:59:00-03:00"
atualizado_em: "2026-12-12T23:59:00-03:00"
classes:
  - interno
  - medido
verificado:
  - "pytest tests/test_record_gate_merge.py com GIT_DIR=Site/.git (simulando hook .husky): 3 passed; Site/.git/config preservado com core.bare=false e core.worktree ausente"
  - "pytest tests/test_record_gate_merge.py tests/test_portao_le_o_indice.py tests/test_record_gate_remocao_citada.py: 10 passed, 0 warnings"
nao_verificado:
  - "hooks externos fora de .husky que injetem variaveis de ambiente fora da familia GIT_*"
caminhos:
  - tests/conftest.py
revisoes_de_ancora:
  - registro: registro-2026-09-01-cobertura-nao-executada-declarada
    caminhos:
      - tests/conftest.py
    parecer: "Mantido vigente: adicao da fixture autouse _isola_env_git_hook em tests/conftest.py nao altera cobertura declarada nem fixtures existentes; apenas limpa variaveis GIT_* herdadas de hooks."
  - registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
    caminhos:
      - tests/conftest.py
    parecer: "Mantido vigente: isolamento de ambiente GIT_* em tests/conftest.py preserva integralmente fixtures e comportamento de dream/RSI."
  - registro: registro-2026-11-01-saneamento-ascii-e-higiene-testes-timesfm
    caminhos:
      - tests/conftest.py
    parecer: "Mantido vigente: fixture _isola_env_git_hook em tests/conftest.py nao altera regras ASCII, limites de threads nem fixtures TimesFM."
  - registro: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
    caminhos:
      - tests/conftest.py
    parecer: "Mantido vigente: guarda safetensors pread no Windows xdist e estrategia de execucao da suite em tests/conftest.py permanecem intactos; _isola_env_git_hook blinda a execucao dentro de .husky/pre-commit."
---

# Registro — Isolamento de variáveis `GIT_*` de hooks em `tests/conftest.py`

## Causa raiz medida
Testes da suíte do `Site` que executam `git init` em `tmp_path` (como `tests/test_record_gate_merge.py`) podiam herdar `GIT_DIR` e demais variáveis `GIT_*` quando disparados a partir de hooks `.husky`, corrompendo `Site/.git/config` com `core.bare=true` + `core.worktree` apontando para diretório temporário e criando branches sintéticas (`outro`, `side`).

## Correção aplicada
- Reparo de `Site/.git/config` (`core.worktree` removido, `core.bare=false`) e limpeza das branches sintéticas `outro` e `side`.
- Adicionada a fixture `autouse=True` `_isola_env_git_hook` em `tests/conftest.py`, removendo `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_COMMON_DIR`, `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`, `GIT_PREFIX`, `GIT_SUPER_PREFIX` e `GIT_QUARANTINE_PATH` antes de cada teste.
