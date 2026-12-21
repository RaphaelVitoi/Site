---
id: registro-2026-12-11-deps-bumps-guard-cp315
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: "Tinsel Alpha Free [Tier 1] -- modelo=tinsel-alpha-free condutor=opencode"
criado_em: 2026-12-11T10:01:22-03:00
atualizado_em: 2026-12-11T10:01:22-03:00
classes: [interno, medido]
verificado:
  - "bumps resolvidos no uv.lock e instalados na .venv: fastapi 0.167.0, regex 2026.12.10, ruff 0.17.7, pytest-xdist 3.9.0, hypothesis 6.173.0, playwright 1.66.0, anthropic 2.20.0; espelhos dev (extra+grupo), computer-use/all e llm-sdks/all harmonizados"
  - "tenacity mantido em 9.1.4: google-genai 3.9.0 (latest PyPI medido em 2026-12-11) declara Requires-Dist tenacity<9.2.0,>=8.2.3"
  - "guard python_version < '3.15' no chromadb do extra legacy-chroma; uv sync --all-groups --all-extras concluido no venv CPython 3.15.3 (onnxruntime 1.32.0 nao publica wheel cp315; lock universal mantem chromadb 1.5.9 para <=3.14)"
  - "requirements.txt sincronizado com [project.dependencies] (fastapi/regex); tests/test_requirements_sync.py 4 passed"
  - "ruff 0.17.7 check . limpo; pytest -n 2 tests/test_gemma_server_sota.py 8 passed sob fastapi 0.167.0 e starlette 1.10.0"
  - "uv pip check: todos os pacotes instalados compativeis com o lock (238 conferidos)"
  - "orjson 3.13.0 sem correcao publicada (latest PyPI; faixas OSV terminam em last_affected 3.13.0): PYSEC-2026-4403 a 4406 aceitos em data/python_cve_acceptances.json com alcance medido"
  - "loads sobre entrada nao autenticada migrados de orjson para o json da stdlib: api/v1/middleware.py (header e payload JWT) e api/v1/handler_support.py (corpo de requisicao); testes de hardening, claims opcionais e files ecosystem verdes (60 passed)"
nao_verificado:
  - "suite integral nao pre-executada nesta sessao: roda no pre-commit deste commit via suite_verde (cache por arvore de conteudo)"
  - "browsers do playwright 1.66.0 nao baixados (playwright install pendente para uso); pacote importado e medido, lancamento de browser nao exercitado"
  - "CI/remoto pos-push nao verificado nesta sessao"
config_medida:
  congelada_em: "2026-12-11"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  python_da_suite: "3.15.3"
caminhos:
  - pyproject.toml
  - uv.lock
  - requirements.txt
---

# Registro — bumps de dependencias de 2026-12-11, guard cp315 e sincronia do requirements.txt

## O que mudou

Sete pisos elevados em `pyproject.toml` com lock re-resolvido e pacotes instalados na `.venv`:

| dependencia | antes (lock) | agora | onde declara |
|---|---|---|---|
| fastapi | 0.166.0 | 0.167.0 | `[project.dependencies]` + `requirements.txt` |
| regex | 2026.12.8 | 2026.12.10 | `[project.dependencies]` + `requirements.txt` |
| ruff | 0.17.6 | 0.17.7 | extra `dev` e grupo `dev` (espelhos identicos) |
| pytest-xdist | 3.8.0 | 3.9.0 | extra `dev` e grupo `dev` |
| hypothesis | 6.170.40 | 6.173.0 | extra `dev` e grupo `dev` |
| playwright | 1.65.3 | 1.66.0 | extras `computer-use` e `all` |
| anthropic | 2.19.0 | 2.20.0 | extras `llm-sdks` e `all` |

O `ws` nao mudou: o override `^8.23.2` em `package.json` e o lock npm ja estavam em 8.23.2.

## Tenacity: bloqueio upstream medido

O diagnostico `tenacity is outdated (9.2.1)` nao foi aplicado: o `google-genai` 3.9.0,
ultima versao no PyPI em 2026-12-11, declara `Requires-Dist: tenacity<9.2.0,>=8.2.3`.
Elevar o piso para `>=9.2.1` tornaria a resolucao insoluvel; o piso `>=9.1.4` fica, com
o comentario datado no `pyproject.toml`. O diagnostico persiste por desenho ate o
upstream afrouxar o teto.

## Guard cp315 do legacy-chroma

O `chromadb` 1.5.9 (ultima versao no PyPI) exige `onnxruntime>=1.14.1` sem marcador e
o `onnxruntime` 1.32.0 nao publica wheel cp315 (tags cp311-cp314). Sem o guard, qualquer
`uv sync --all-extras` em CPython 3.15 falhava na instalacao. O extra `legacy-chroma`
recebeu o mesmo marcador `python_version < '3.15'` ja usado na dependencia direta.
Em 3.15 o extra nao instala nada; em <=3.14 nada muda e o lock universal mantem o
chromadb 1.5.9. Com o guard, o sync completo passou a concluir no venv 3.15.3.

## requirements.txt

O `requirements.txt` espelha apenas `[project.dependencies]` (fonte canonica:
`pyproject.toml`). Os bumps de runtime (`fastapi`, `regex`) foram espelhados nele no
mesmo commit; `tenacity` permanece `>=9.1.4` nos dois arquivos.

## orjson: CVE sem correcao, aceites registrados e loads migrados

O `sota:audit` mediu quatro advisories novas sobre o orjson 3.13.0 (ultima versao no
PyPI, sem correcao publicada): PYSEC-2026-4403 (colisao de hash de chaves em loads,
com substituicao de campo), PYSEC-2026-4404 e PYSEC-2026-4406 (heap overflow em
dumps) e PYSEC-2026-4405 (use-after-free com memoryview liberada). Resposta em duas
frentes: (1) os loads sobre entrada nao autenticada migraram para o `json` da stdlib
— `api/v1/middleware.py` (header e payload JWT) e `api/v1/handler_support.py` (corpo
de requisicao); (2) o resíduo interno sob orjson foi aceito em
`data/python_cve_acceptances.json` com vetor, alcance medido, consumo real e
autoridade — aceite que expira quando a correcao for publicada. O portao continua
contando as CVEs; nada foi suprimido.

## Artefatos versionados neste commit

- `reports/agent-calibration/daily/ritual-2330-2026-12-10.jsonl` e `.md` (ritual das 23:30)
- `reports/agent-calibration/daily/2026-12-10.json` e `.md` (calibracao diaria das 23:59)

## Validacao

Executada e medida nesta sessao: `uv lock --check`; `uv pip check` (238 pacotes);
`uv sync --all-groups --all-extras` concluido; smoke de imports com `TestClient` do
FastAPI 0.167.0; `ruff check .` limpo na 0.17.7; `tests/test_requirements_sync.py`
4 passed; `tests/test_gemma_server_sota.py` 8 passed com `-n 2` (pytest-xdist 3.9.0);
testes de hardening/claims/files ecosystem 60 passed apos a migracao para a stdlib;
`pip-audit -r requirements.txt` com as quatro CVEs do orjson aceitas e nenhuma outra
aberta. Nao executado: suite integral (roda no pre-commit via suite_verde) e download
dos browsers do playwright 1.66.0.

