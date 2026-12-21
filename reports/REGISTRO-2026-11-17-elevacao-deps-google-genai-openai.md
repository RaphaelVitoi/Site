---
id: registro-2026-11-17-elevacao-deps-google-genai-openai
tipo: registro
escopo: "Site -- elevacao de pisos google-genai 3.4.0 e openai 3.52.0 em pyproject.toml/requirements.txt/uv.lock"
ecossistema: nexus-sota
autor: "Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>"
criado_em: "2026-11-17T07:23:18-03:00"
atualizado_em: "2026-11-17T07:23:18-03:00"
commit: HEAD
classes:
  - interno
  - medido
  - governanca
  - registro
  - dependencias
  - uv
caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - reports/REGISTRO-2026-11-17-elevacao-deps-google-genai-openai.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-11-17
verificado:
  - "uv lock re-resolvido: google-genai 3.3.0->3.4.0, openai 3.51.0->3.52.0 (269 pacotes, sem conflitos)"
  - "uv sync --all-extras aplicado: somente os dois pacotes atualizados, nenhum extra removido"
  - "uv pip check: 241 pacotes compativeis"
  - "Smoke test de imports google.genai 3.4.0 e openai 3.52.0: OK"
nao_verificado:
  - "Suite pytest completa nao rodada neste bump; suites dos commits anteriores verdes e diff restrito a pisos de dependencia"
---

# Elevacao de dependencias google-genai/openai

## Contexto

Diagnostico `uv-pypi` apontou `google-genai` (latest 3.4.0) e `openai`
(latest 3.52.0) desatualizados. Pisos elevados em `pyproject.toml` e
`requirements.txt`; `uv.lock` re-resolvido e `uv sync --all-extras` aplicado
sem remocao de extras.

## Verificacao

- `uv lock`: 269 pacotes, sem conflitos de constraint (incluindo o teto
  `tenacity<9.2.0` imposto pelo google-genai).
- `uv pip check`: 241 pacotes compativeis.
- Imports `google.genai` 3.4.0 e `openai` 3.52.0 confirmados no venv.
