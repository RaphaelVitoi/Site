---
id: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
tipo: registro
escopo: Site -- elevacao typer 0.29.1, stubs types-psutil/types-PyYAML, knip 6.45.1 e harmonizacao requirements.txt
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-11T08:45:00-03:00'
atualizado_em: '2026-11-11T08:45:00-03:00'
classes: [interno, medido, governanca, dependencias]
config_medida:
  congelada_em: '2026-11-11'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: 2026-11-11
caminhos:
- package-lock.json
- package.json
- pyproject.toml
- reports/REGISTRO-2026-11-11-elevacao-typer-types-knip-harmonizacao.md
- requirements.txt
- uv.lock
verificado:
  - 'PyPI JSON API consultada para os 9 pacotes flagados pelo IDE: todos os pins existem; warnings No version found eram indice stale do uv-pypi'
  - 'uv lock: 269 pacotes, somente typer 0.29.0->0.29.1, types-psutil e types-PyYAML datados; uv sync --all-extras aplicado'
  - 'uv pip check: 232 pacotes compativeis; import typer 0.29.1 OK; knip 6.45.1 instalado via npm install'
  - 'pytest tests/test_auditoria_backend_remediation_2026_10.py tests/test_cwv_gate_cobertura_cve.py: 21 passed; test_pmev_engines_consumption: 5 passed apos restauracao dos extras'
nao_verificado:
  - 'knip 6.45.1 publicado em 2026-11-11 (mesmo dia): audit:entropy nao executado nesta sessao; risco de supply-chain recente aceito por pedido explicito do Tier 0'
---

# Registro — elevacao typer/types-*/knip + harmonizacao requirements (2026-11-11)

## Escopo

Diagnosticos `uv-pypi` do IDE + pedidos do Tier 0: `typer>=0.29.0` -> `>=0.29.1`,
`types-psutil` -> `7.2.2.20261111`, `types-PyYAML` -> `6.0.12.20261111` (nos dois canais
dev, mantidos identicos), `knip` `^6.44.2` -> `^6.45.1`. Auditoria dos nove pins com
"No version found" em requirements.txt: todos existem no PyPI — indice stale do
linter, nao erro de declaracao. requirements.txt resincronizado com pyproject.toml
(fastapi 0.162.4, google-genai 3.1.0, openai 3.49.0, anthropic 2.8.0, laya 0.4.31, typer 0.29.1).

## Reconciliacao de ancoras

60 registros vigentes ancorados nos caminhos tocados receberam
`revisoes_de_ancora` neste commit.

## Incidente de ambiente (declarado)

`uv sync --extra dev` removeu os extras opcionais (polars, prometheus-client, numba,
opentelemetry, torchvision) que o venv local mantinha; a suite reprovou em
`test_polars_game_tree_conversion`. Restaurado com `uv sync --all-extras` — 5/5
testes pmev verdes. O blueprint do Devin Cloud usa `--extra dev` de proposito
(paridade CI); o venv local deste clone exige `--all-extras` para a suite completa.
