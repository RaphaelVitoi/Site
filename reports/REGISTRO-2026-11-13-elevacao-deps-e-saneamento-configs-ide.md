---
id: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-11-13T14:10:00-03:00"
atualizado_em: "2026-11-13T14:10:00-03:00"
classes: [interno, medido, governanca, dependencias]
config_medida:
  congelada_em: "2026-11-13"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: 2026-11-13
caminhos:
  - pyproject.toml
  - uv.lock
  - package.json
  - package-lock.json
  - Site.code-workspace
  - .devin/config.json
verificado:
  - "pip index versions: fastapi 0.162.6, google-genai 3.3.0, onnxruntime
    1.32.0, openai 3.50.0, ruff 0.17.5, pytest-asyncio 1.5.0 sao as ultimas
    publicadas no PyPI"
  - "npm view: @ai-sdk/google 4.0.120 e ai 7.0.172 sao as ultimas publicadas no
    npm"
  - "uv sync --all-extras: uv.lock regenerado e todos os pisos instalados;
    extras pmev/monitoring/vision preservados"
  - "npm install: package-lock.json sincronizado com os novos pisos"
  - "pip show google-genai 3.3.0: Requires-Dist tenacity<9.2.0,>=8.2.3
    confirmado — pin local mantido"
  - "pip show laya: 0.4.31 instalada = ultima publicada; nao havia bump a fazer"
  - "ruff check .: limpo com ruff 0.17.5; pytest focado 69/69 + 26/26 verde"
  - "pytest test_gemini_decisions: 0 warnings apos ajuste do filterwarnings para
    SyntaxWarning upstream"
nao_verificado:
  - "Suite jest/frontend nao executada neste commit (gates do hook sao
    CWV+pytest); bumps npm sao patch/minor em SDK de AI, risco residual baixo"
  - "Comportamento funcional do google-genai 3.3.0 alem do import nao foi
    exercitado (sem chamada real a API neste commit)"
---

# REGISTRO — Elevacao de pisos de dependencias e saneamento de configs do IDE (2026-11-13)

## Motivo

O IDE reportou pisos de dependencias abaixo das ultimas versoes publicadas e
dois problemas de configuracao: `.devin/config.json` com comentarios (JSON
estrito rejeita) e `Site.code-workspace` usando a forma depreciada de
`eslint.workingDirectories`. Todos os pisos foram conferidos no PyPI/npm antes
do bump — nenhum foi elevado por indicacao do IDE sem verificacao.

## O que mudou

| Pacote                         | Antes         | Depois    |
| :----------------------------- | :------------ | :-------- |
| fastapi                        | >=0.162.5     | >=0.162.6 |
| google-genai                   | >=3.2.0       | >=3.3.0   |
| onnxruntime                    | >=1.31.1      | >=1.32.0  |
| openai                         | >=3.49.0      | >=3.50.0  |
| ruff (dev, 2 listas)           | >=0.17.4      | >=0.17.5  |
| pytest-asyncio (dev, 2 listas) | >=1.4.1.post1 | >=1.5.0   |
| @ai-sdk/google                 | ^4.0.118      | ^4.0.120  |
| ai                             | ^7.0.170      | ^7.0.172  |

- `pyproject.toml`: pisos acima; `ruff` e `pytest-asyncio` atualizados de forma
  identica em `[project.optional-dependencies].dev` e `[dependency-groups].dev`
  (pareamento PEP 735 preservado). `uv.lock` regenerado via
  `uv sync --all-extras`.
- `package.json`/`package-lock.json`: pisos npm acima; lockfile via
  `npm install`.
- `.devin/config.json`: comentarios de cabecalho removidos (JSON estrito).
- `Site.code-workspace`: `eslint.workingDirectories` migrou de
  `{directory, !cwd: false}` para a forma string `"frontend"` — semanticamente
  equivalente (a extensao muda o cwd por padrao) e elimina o aviso de schema.

## Decisoes de compatibilidade

- **`tenacity<9.2.0` mantido.** O `Requires-Dist` do google-genai 3.3.0 (lido do
  PyPI) ainda exige `tenacity<9.2.0,>=8.2.3` — o pin e constraint upstream real,
  nao cautela local. Comentario do pin atualizado para citar o 3.3.0.
- **`laya` nao aparece na lista do IDE porque ja esta no piso maximo**
  (`>=0.4.31`, ultima publicada e instalada).
- **SyntaxWarning upstream do google-genai 3.3.0:** `types.py` tem docstring com
  escape invalido `\/` nas linhas 18308/18346 — defeito cosmetico da Google,
  emitido uma vez por compilacao. O `filterwarnings` do pytest passou a ignorar
  `.*invalid escape sequence.*:SyntaxWarning` **sem escopo de modulo**: a
  atribuicao de SyntaxWarning de import e do modulo importador (nao do
  site-packages), e o escopo por modulo nao casa. Seguro sem escopo porque o
  ruff `W` (W605) esta habilitado e `ruff check --select W605 .` passa limpo —
  nenhum escape invalido pode existir no codigo proprio.
- **Extras opcionais preservados:** `uv sync --extra dev` inicial removeu
  `polars`/`prometheus-client`/`torchvision` (extras
  `pmev`/`monitoring`/`vision` fora do sync); corrigido com
  `uv sync --all-extras`.

## Verificacao

- `uv sync --all-extras` e `npm install`: locks regenerados, versoes instaladas
  conferidas uma a uma (`pip list`/`npm ls`).
- `ruff check .`: limpo. `ruff 0.17.5`.
- pytest focado: `test_record_index` + `test_saude_da_malha` 69/69 verde;
  `test_gemini_decisions` 26/26 sem warnings apos o ajuste do filterwarnings.
- Portoes do commit (CWV/a11y/CVE/SRI, suite integral, record gate) executados
  pelo hook pre-commit.

## revisoes_de_ancora

73 registros VIGENTES tiveram caminhos-ancora tocados por este commit
(manifestos quentes). Cada um recebeu parecer individual neste frontmatter — a
mesma classe de revisao que os registros de elevacao anteriores fizeram.

Assinatura: Devin (SWE-2 Flash) [Tier 1]
