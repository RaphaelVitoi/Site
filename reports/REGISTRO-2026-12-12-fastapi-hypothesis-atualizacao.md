---
id: registro-2026-12-12-fastapi-hypothesis-atualizacao
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-12T00:04:07-03:00
commit: 21da6d7d
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
verificado:
  - "diagnosticos uv-pypi reproduzidos por medicao: fastapi>=0.167.0 (pyproject:18 + requirements.txt:11) e hypothesis>=6.173.1 (pyproject:154/265) contra latest 0.168.0/6.173.2"
  - "uv lock: Updated fastapi v0.167.0 -> v0.168.0 e hypothesis v6.173.1 -> v6.173.2; diff auditado com apenas as duas trocas de versao (zero transitivas novas)"
  - "venv via uv pip nas duas versoes; api.v1.server importa no fastapi 0.168.0; pytest test_requirements_sync + test_sota_deps_roi_2026_11 + test_cli_nexus: 68 passed"
nao_verificado:
  - "diagnosticos uv-pypi na IDE ate o re-scan pos-pull; instancia Nexus em execucao adota o fastapi novo no proximo reinicio natural"
---

# REGISTRO — fastapi 0.168.0 e hypothesis 6.173.2

Dois bumps de piso guiados pelos diagnósticos uv-pypi, com lock cirúrgico:
o diff do `uv.lock` contém exclusivamente as trocas de versão do fastapi
(0.167.0 → 0.168.0, sem novas transitivas) e do hypothesis
(6.173.1 → 6.173.2, troca de wheels), 280 pacotes resolvidos. O fastapi é
espelhado em `requirements.txt` (guarda `test_requirements_sync` verde);
o hypothesis é dev-only e corretamente ausente do mirror. Superfície
FastAPI validada por import do app (`api.v1.server`) e pela suíte do
Nexus (`test_cli_nexus`), junto do único consumidor direto de hypothesis.

Evidência (comandos literais desta rodada):

```text
uv lock                              -> Updated fastapi v0.167.0 -> v0.168.0; Updated hypothesis v6.173.1 -> v6.173.2
git diff uv.lock (versoes alteradas) -> somente 0.167.0/6.173.1 -> 0.168.0/6.173.2
uv pip install (venv)                -> - fastapi==0.167.0 + fastapi==0.168.0; - hypothesis==6.173.1 + 6.173.2
pytest requirements_sync + roi + cli_nexus -> 68 passed
```
