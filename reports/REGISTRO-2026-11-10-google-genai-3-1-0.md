---
id: registro-2026-11-10-google-genai-3-1-0
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-10T18:20:00-03:00'
atualizado_em: '2026-11-10T18:20:00-03:00'
classes: [interno, medido, governanca, dependencias]
config_medida:
  congelada_em: '2026-11-10'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: 2026-11-10
caminhos:
- pyproject.toml
- uv.lock
verificado:
  - 'uv lock --upgrade-package google-genai: 269 pacotes resolvidos, somente google-genai 3.0.0->3.1.0; tenacity<9.2.0 segue satisfeito pelo google-genai 3.1.0'
  - 'uv lock --check verde: lockfile sincronizado com pyproject (preserva uv sync --frozen do CI/Dockerfile)'
  - 'uv sync --extra pmev --extra monitoring aplicado; import google.genai + google.genai.types OK no .venv'
  - 'pytest -k "genai or gemini or llm": 97 passed, 0 failed (inclui pools, registry, voice, adapters http)'
nao_verificado:
  - 'Chamada real a API Gemini nao executada (chaves revogadas por politica); compatibilidade avaliada por suite local'
---

# Registro — google-genai 3.1.0 (2026-11-10)

## Escopo

Bump pedido pelo hint `uv-pypi` do IDE: `google-genai>=3.0.0` estava com
lock em 3.0.0 e o PyPI ja serve 3.1.0. Piso elevado para `>=3.1.0` e
`uv.lock` regenerado — `uv lock --check` verde, ou seja `uv sync
--frozen` (CI/Dockerfile) nao diverge.

## Reconciliacao de ancoras

42 registros vigentes ancorados em `pyproject.toml`/`uv.lock` receberam
`revisoes_de_ancora` neste commit.
