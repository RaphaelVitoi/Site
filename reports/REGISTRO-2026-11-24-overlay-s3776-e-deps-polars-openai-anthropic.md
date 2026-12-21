---

id: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
tipo: registro
escopo: Site -- refatoracao SonarLint S3776 e YAML multilinha em sync_local_skills_overlay.py,
  testes de roteamento ICM em test_skills_library_icm.py e elevacao de polars>=2.2.0,
  openai>=3.59.0 e anthropic>=2.13.0 em pyproject.toml, uv.lock e test_pmev_engines_consumption.py
ecossistema: nexus-sota
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-11-24T18:05:00-03:00'
atualizado_em: '2026-11-24T18:05:00-03:00'
commit: HEAD
classes:
- interno
- registro
- infraestrutura
- governanca
caminhos:
- pyproject.toml
- reports/REGISTRO-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic.md
- scripts/ops/sync_local_skills_overlay.py
- tests/test_pmev_engines_consumption.py
- tests/test_skills_library_icm.py
- uv.lock
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.15.3
  so: Windows
  condutor: Gemini 4 Neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-11-24'
verificado:
- uv lock --upgrade-package polars openai anthropic e uv sync --all-extras -- 279
  pacotes resolvidos, polars 2.2.0, openai 3.59.0 e anthropic 2.13.0 ativos
- ruff check em scripts/ops/sync_local_skills_overlay.py, tests/test_skills_library_icm.py
  e tests/test_pmev_engines_consumption.py -- 0 erros
- pyright em scripts/ops/sync_local_skills_overlay.py, tests/test_skills_library_icm.py
  e tests/test_pmev_engines_consumption.py -- 0 erros, 0 warnings
- scripts/ops/sync_local_skills_overlay.py e scripts/ops/sync_skills_library.py --check
  -- OK (25 skills locais, 7 dominios, 7 cookbooks)
- pytest em test_skills_library_icm.py, test_governanca_skills.py, test_pmev_engines_consumption.py
  e testes das skills externas -- 43 passed, 0 erros, 0 warnings
- Smoke import Python -- polars==2.2.0, openai==3.59.0, anthropic==2.13.0
nao_verificado:
- Reexecucao remota dos workflows de CI no GitHub Actions apos push para origin/master
referencias_nao_resolviveis:
  - tests/test_skills_library_icm.py
---

# Registro -- Refatoracao S3776 no Overlay ICM e Elevacao polars/openai/anthropic

## Sintese

1. **Overlay ICM (`scripts/ops/sync_local_skills_overlay.py` e `tests/test_skills_library_icm.py`):**
   - Eliminado alerta SonarLint `python:S3776` em `_parse_frontmatter` via extracao dos helpers puros `_clean_scalar`, `_parse_frontmatter_yaml` e `_parse_frontmatter_lines_fallback` (complexidade cognitiva <= 5 por funcao).
   - Adicionada leitura segura via `yaml.safe_load` para campos `description` multilinha (`>-`), descoberta em escopo de usuario e testes de regressao cobrindo YAML dobrado, fallback malformado e isolamento de roteamento.
2. **Dependencias SOTA (`pyproject.toml`, `uv.lock` e `tests/test_pmev_engines_consumption.py`):**
   - Elevadas e travadas as versoes `polars>=2.2.0`, `openai>=3.59.0` e `anthropic>=2.13.0` nos extras espelhados (`pmev`, `llm-sdks`, `all`) e atualizada a docstring correspondente.
   - Reconciliadas 76 ancoras vigentes via `revisoes_de_ancora`.
