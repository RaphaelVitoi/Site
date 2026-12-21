---
id: registro-2026-12-12-openai-3-68-0
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-12T06:57:22-03:00
commit: 5fcebbde
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - "pyproject.toml"
  - "uv.lock"
verificado:
  - "pisos openai>=3.67.0 -> >=3.68.0 nas extras llm-sdks e all do pyproject.toml (2 declaracoes); requirements.txt nao espelha extras, sem mudanca"
  - "uv lock: Resolved 280 packages; diff do uv.lock auditado com somente openai 3.67.0 -> 3.68.0 (zero transitivas novas)"
  - "venv atualizado via uv pip para openai==3.68.0 e import validado: openai.__version__ == 3.68.0"
  - "record_gate: 70 registros vigentes ancorados em pyproject.toml/uv.lock reconciliados pelas revisoes_de_ancora deste registro central"
nao_verificado:
  - "diagnosticos uv-pypi na IDE ate re-scan pos-pull; consumidores em execucao adotam a 3.68.0 no proximo reinicio natural; CI pos-push em watch"
---

# Bump openai 3.67.0 -> 3.68.0 (2026-12-12)

Registro central do bump do SDK `openai` nas extras opcionais `llm-sdks`/`all` do `pyproject.toml`, com `uv.lock` regenerado (diff auditado: somente openai) e venv atualizado e validado por import. Os 70 registros vigentes ancorados em `pyproject.toml`/`uv.lock` sao reconciliados pelas `revisoes_de_ancora` acima: o bump supera as versoes historicas de deps que eles registram, sem afetar suas demais afirmacoes.
