---
id: registro-2026-12-11-hypothesis-61731
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-11T18:10:11-03:00
commit: b14d7243
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-11
verificado:
  - "diagnostico uv-pypi reproduzido por medicao: pisos em >=6.173.0 (linhas 154/265), lock e venv em 6.173.0, latest PyPI 6.173.1"
  - "uv lock: Updated hypothesis v6.173.0 -> v6.173.1; diff de 148 linhas com zero linhas fora do bloco hypothesis (wheels)"
  - "venv via uv pip: hypothesis 6.173.1 instalada, imports given/settings/strategies OK"
  - "pytest test_sota_deps_roi_2026_11 (consumidor direto unico) + test_requirements_sync: 20 passed"
nao_verificado:
  - "suite completa pos-bump (prova: hook pre-commit deste commit + CI pos-push)"
---

# REGISTRO — hypothesis 6.173.1

Diagnóstico uv-pypi pós-reboot: hypothesis desatualizado (latest 6.173.1)
contra pisos `>=6.173.0` nas linhas 154 e 265 do `pyproject.toml`, com lock
e venv em 6.173.0. Bump de patch aplicado aos dois pisos, lock regenerado
(280 pacotes; o diff de 148 linhas é a troca completa de wheels/Sources do
hypothesis, sem tocar nenhum outro pacote) e venv atualizado. O único
consumidor direto no código de teste é `test_sota_deps_roi_2026_11.py`
(usa `given`/`settings`/`strategies`), verde com o bump junto do
`test_requirements_sync` (hypothesis é dev-only, fora do mirror).

Evidência (comandos literais desta rodada):

```text
pyproject linhas 154/265 (antes)     -> hypothesis>=6.173.0 (x2); venv+lock 6.173.0
uv lock                              -> Updated hypothesis v6.173.0 -> v6.173.1
diff uv.lock auditado                -> zero linhas fora de hypothesis/6.173.x
uv pip install hypothesis>=6.173.1   -> - 6.173.0 + 6.173.1
pytest test_sota_deps_roi_2026_11 + test_requirements_sync -> 20 passed
```
