---
id: registro-2026-12-21-guards-precommit-sonar-deps-uv
tipo: registro
escopo: Liga guards LaTeX e Ruff no .husky/pre-commit, corrige SonarLint S3776/S1075,
  eleva fastapi/pyarrow em pyproject.toml/uv.lock e inclui memoria tinsel-alpha autorizada
  pelo Tier 0
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-21T13:22:00-03:00'
atualizado_em: '2026-12-21T13:22:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- .claude/agent-memory/tinsel-alpha/MEMORY.md
- .claude/agent-memory/tinsel-alpha/NOTEPAD.md
- .husky/pre-commit
- pyproject.toml
- requirements.txt
- scripts/maintenance/update_profiles.py
- scripts/ops/check_latex_integridade.py
- uv.lock
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 1d060b8c7ceea302ed427b3231fafa73113c4059
  session_id: abbd8855-61b3-4aea-9f74-bf5bf8e083bf
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-21'
verificado:
- 'Guards #2b (check_latex_integridade.py em .md staged) e #2c (ruff check em .py
  staged) adicionados a .husky/pre-commit; sintaxe validada via Git sh -n (exit 0).'
- SonarLint python:S3776 resolvido em scripts/ops/check_latex_integridade.py (main
  refatorada com _coletar_arquivos, _verificar_caminhos e _verificar_stage).
- SonarLint python:S1075 resolvido em scripts/maintenance/update_profiles.py (paths
  parametrizados via Path/argparse e variaveis WSL_ROOT_HOME/WSL_USER_HOME).
- fastapi>=0.168.4 e pyarrow>=27.0.0 resolvidos em pyproject.toml/uv.lock e sincronizados
  no .venv (extras all, pmev, control-plane restaurados; legacy-chroma omitido).
- ruff check . (All checks passed!), pytest tests/test_check_latex_integridade.py
  (9 passed), check_latex_integridade.py ([LATEX] integro.) e update_profiles.py --help
  (exit 0).
nao_verificado:
- CI remoto pos-push em RaphaelVitoi/Site
pendencias: []
pendencias_resolvidas: []
---

# Guards LaTeX/Ruff no pre-commit, correções SonarLint e bumps `uv` (2026-12-21)

Registro de reconciliação de âncoras para o commit de endurecimento do `.husky/pre-commit`,
refatorações `python:S3776`/`python:S1075`, elevação de `fastapi>=0.168.4` e `pyarrow>=27.0.0`
(com `tenacity>=9.1.4` mantido devido ao teto upstream `tenacity<9.2.0` de `google-genai 3.12.0`)
e inclusão autorizada pelo Tier 0 da memória tracked de `tinsel-alpha`.

## Evidências

- `Git\bin\sh.exe -n .husky/pre-commit` → `exit 0`
- `ruff check .` → `All checks passed!`
- `pytest tests/test_check_latex_integridade.py -q` → `9 passed in 0.61s`
- `check_latex_integridade.py` → `[LATEX] integro.`
- `scripts/maintenance/update_profiles.py --help` → `exit 0`
- `revisoes_de_ancora`: 117 registros reconciliados em grupos por conjunto exato de caminhos.
