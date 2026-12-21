---
id: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
tipo: registro
escopo: Site -- elevacao de pypdf para 7.0.0, atualizacao de torchvision para 0.29.2
  e modernizacao do ecossistema npm (concurrently, knip, markdownlint-cli, @ai-sdk/google,
  ai)
ecossistema: nexus-sota
autor: Gemini 3.8 Flash <noreply@google.com>
criado_em: '2026-11-08T12:28:00-03:00'
atualizado_em: '2026-11-08T12:28:00-03:00'
commit: "f964572c"
classes:
  - interno
  - medido
  - governanca
  - registro
  - dependencias
  - npm
  - pypdf
  - torchvision
verificado:
  - 'Auditoria e esclarecimento dos alertas no pyproject.toml: pyarrow (26.0.1), regex
    (2026.11.7), matplotlib (3.11.2), pyright (1.1.414), cmake (4.4.4) e ninja (1.13.2)
    ja estao rigorosamente no apice das releases publicadas no PyPI'
  - Elevacao do piso de pypdf para >=7.0.0,<8.0.0 no pyproject.toml e requirements.txt,
    com resolucao de pypdf 7.0.0 no uv.lock
  - Alinhamento de torchvision para >=0.29.2 no pyproject.toml (grupos vision e all)
  - 'Elevacao de pacotes npm no package.json e frontend/package.json: concurrently
    10.0.7, knip ^6.44.2, markdownlint-cli ^0.50.0, @ai-sdk/google ^4.0.114 e ai ^7.0.165'
  - Sincronizacao limpa do package-lock.json e validacao de zero erros em typecheck
    (tsc), eslint e jest (111 test suites passed)
  - Reconciliacao formal de 60 ancoras historicas do corpus
nao_verificado:
  - Execucao de testes em plataformas legadas Linux / Python 3.14.6
config_medida:
  congelada_em: '2026-11-08'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-11-08'
  toolchain: npm install + uv lock + jest + tsc + record_gate.py
  python: 3.14.9
  so: Windows
caminhos:
  - frontend/package.json
  - package-lock.json
  - package.json
  - pyproject.toml
  - reports/REGISTRO-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm.md
  - requirements.txt
  - uv.lock
---

# Registro 2026-11-08: Elevacao do pypdf 7.0.0, torchvision 0.29.2 e Modernizacao do Ecossistema NPM (M.O. 13.F)

## 1. Auditoria de Diagnostico: Indicacoes de Versao no pyproject.toml
- As dependencias `pyarrow>=26.0.1`, `regex>=2026.11.7`, `matplotlib>=3.11.2`, `pyright>=1.1.414`, `cmake>=4.4.4` e `ninja>=1.13.2` foram verificadas diretamente contra a API oficial do PyPI (`https://pypi.org/pypi/<pkg>/json`).
- **Constatacao Tecnica:** Todas as seis dependencias ja estao na versao maxima e mais recente disponivel no PyPI. Extensoes de IDE (como Version Lens) exibem a indicacao 'no versions found' (ou 'no newer version found') justamente porque a consulta por versoes estritamente superiores a versao mais recente retorna conjunto vazio no registry upstream.
- **torchvision:** Atualizado de `>=0.20.0` para `>=0.29.2` (nos grupos `vision` e `all`), correspondendo a versao mais recente instalada e compativel com o PyTorch no ecossistema.

## 2. Elevacao de Ingestao de Documentos (pypdf 7.0.0)
- O limitador historico `<7.0.0` foi superado com a publicacao oficial da versao `7.0.0`.
- Elevados os pisos em `pyproject.toml` e `requirements.txt` para `pypdf>=7.0.0,<8.0.0`.
- `uv.lock` atualizado via `uv lock --upgrade-package pypdf` (v6.21.4 -> v7.0.0).

## 3. Modernizacao do Ecossistema NPM
- `concurrently`: `10.0.6` -> `10.0.7`
- `knip`: `^6.44.1` -> `^6.44.2`
- `markdownlint-cli`: `^0.49.1` -> `^0.50.0` (em `package.json` devDependencies/overrides e `frontend/package.json` overrides)
- `@ai-sdk/google`: `^4.0.112` -> `^4.0.114`
- `ai`: `^7.0.163` -> `^7.0.165`
- `package-lock.json` sincronizado com sucesso via `npm install`.

## 4. Validacao Integral
- `tsc --build`: 100% aprovado (zero erros de tipagem).
- `eslint .`: 100% aprovado.
- `jest`: 111 suites aprovadas (739 testes verdes).
- `pytest`: 5/5 testes em `test_pmev_engines_consumption.py` verdes.
