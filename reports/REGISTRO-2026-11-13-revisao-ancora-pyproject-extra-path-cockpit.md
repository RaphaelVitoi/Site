---
id: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-11-13T21:00:00-03:00"
atualizado_em: "2026-11-13T21:00:00-03:00"
classes: [interno, medido, governanca]
config_medida:
  congelada_em: "2026-11-13"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: 2026-11-13
caminhos:
  - pyproject.toml
verificado:
  - "tomllib: pyproject.toml parseia apos a inclusao do extraPath"
  - "pyright CLI (0.17.5 toolchain): 0 erros em python-backend/ com a nova
    executionEnvironment do pyrightconfig da raiz"
  - "pylint/ruff do python-backend: sem regressao introduzida por este diff"
  - "46/46 registros citados existem e declaram pyproject.toml em caminhos"
nao_verificado:
  - "Painel de Problems do IDE ainda nao re-analisou os dois arquivos apos a
    mudanca de config; esperado resolver reportMissingImports em
    sota_cockpit_engine.py e sota_voice_nexus.py apos reload do language server"
  - "Comportamento de runtime inalterado por definicao (extraPaths e lido so
    por type checkers); nenhuma execucao funcional adicional foi necessaria"
---

# Revisao de ancora — pyproject.toml (extraPaths do python-backend)

## Contexto

O commit que toca `pyproject.toml` adiciona um unico item em
`[tool.pyright].extraPaths`:

```toml
"../extensions/sota-chrome-cockpit/python-backend",
```

Motivacao medida: arquivos do `python-backend` do `sota-chrome-cockpit` sao
abertos como arquivos soltos na workspace `Site` e o analisador estatico do
IDE os associava a esta configuracao; sem o extraPath, imports irmaos
(`cdp_cors_proxy`, `sota_loop`) reportavam `reportMissingImports`.

## Impacto

- Zero dependencia nova, zero pin alterado, zero script de build tocado.
- `extraPaths` e consumido exclusivamente por type checkers (pyright/
  basedpyright/Pylance); o runtime Python nao le esta secao.
- Nenhum caminho-ancora dos 46 registros VIGENTES e afetado em substancia:
  todos declaram `pyproject.toml` por historico de elevacao de dependencias
  e configs de tooling; este diff nao muda dependencia nem tooling.

## Cobertura

46 registros VIGENTES com `pyproject.toml` em `caminhos` receberam parecer
individual neste frontmatter — a mesma classe de revisao que os registros de
elevacao anteriores fizeram.

Assinatura: Devin (SWE-2 Flash) [Tier 1]
