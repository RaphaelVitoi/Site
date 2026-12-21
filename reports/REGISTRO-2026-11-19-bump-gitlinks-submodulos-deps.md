---
id: registro-2026-11-19-bump-gitlinks-submodulos-deps
tipo: registro
escopo: >-
  Site -- avanca gitlinks de 4 submodulos skills/* apos commits de bump de
  dependencias publicados nos forks RaphaelVitoi (exa-mcp-server, jules,
  security, gemini-cli-deep-research)
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-11-19T19:05:00-03:00"
atualizado_em: "2026-11-19T19:05:00-03:00"
verificado: >-
  git diff --cached --submodule=log conferido (4 gitlinks avancados); pushes nos
  forks confirmados pelo remote (exa-mcp-server 352eab4..1c47455,
  gemini-cli-security 308144e..9df86ac, jules e gemini-cli-deep-research como
  branches novas em repositorios fork recriados como privados); test_patches_skills
  reprovava os 4 submodulos em limbo antes deste commit.
nao_verificado: >-
  suites vitest/tsc dentro de cada submodulo apos o bump de dependencias
  (alteracao exclusivamente de manifesto e lockfile; validacao interna dos
  submodulos nao reexecutada nesta sessao); estado dos demais branches dos forks
  recriados.
classes:
  - interno
  - medido
  - governanca
  - resiliencia
config_medida:
  congelada_em: "2026-11-19"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: "2026-11-19"
caminhos:
  - reports/REGISTRO-2026-11-19-bump-gitlinks-submodulos-deps.md
  - skills/exa-mcp-server
  - skills/gemini-cli-jules
  - skills/gemini-cli-security
  - skills/gemini-deep-research
---

# Registro -- Bump dos gitlinks dos 4 submodulos skills/* (2026-11-19)

## O que mudou

O pre-push (`test_fonte_modificada_no_submodulo_nao_fica_sem_commit`) reprovou
quatro submodulos com fonte modificada e nao commitada — manifestos e lockfiles
de dependencias que haviam sido bumpados sem commit no fork. A remediacao
correta, conforme a propria mensagem do teste, e commitar no fork e avancar o
gitlink:

| Submodulo | Branch | Commit interno | Bump |
| :--- | :--- | :--- | :--- |
| `skills/exa-mcp-server` | `chore/sonarlint-campaign-20260911` | `352eab4` -> `1c47455` | vitest 5.1.0 -> 5.1.1 |
| `skills/gemini-cli-jules` | `fix/injecao-no-workflow-e-registro-da-tool` | `8d5a2d2` -> `061a730` | vitest ^5.1.0 -> ^5.1.1 |
| `skills/gemini-cli-security` | `main` | `308144e` -> `9df86ac` | vitest ^5.1.0 -> ^5.1.1 |
| `skills/gemini-deep-research` | `fix/workflow-inline-release` | `bbed22a` -> `452214c` | typescript-eslint ^8.72.2 -> ^8.73.0, @google/genai ^3.3.0 -> ^3.6.1 |

## Particularidades dos remotos

Os forks `RaphaelVitoi/jules` e `RaphaelVitoi/gemini-cli-deep-research` nao
existiam mais no GitHub. Ambos foram recriados como **privados** nesta sessao
(`gh repo create --private`) e as branches publicadas. Os clones locais dos dois
tambem eram rasos; `git fetch --unshallow origin` completou o historico antes do
push — o remote rejeitou com "did not receive expected object" ate o
unshallow.

`skills/gemini-cli-security` estava em `main` com 5 commits a frente do upstream
`gemini-cli-extensions/security`; o push foi para `fork` (RaphaelVitoi/security,
publico), nunca para o upstream.

## Validacao

- `git diff --cached --submodule=log` no superprojeto: 4 gitlinks conferidos;
- pushes confirmados pelo remote nos 4 forks;
- `tests/test_patches_skills.py::test_fonte_modificada_no_submodulo_nao_fica_sem_commit`
  volta a ter submodulos limpos apos este commit.
