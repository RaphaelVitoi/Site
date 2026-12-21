---
id: registro-2026-12-13-fix-duckdb-pmev-data-extra
tipo: registro
escopo: "Site -- fix do CI master (extra pmev-data com duckdb) e reconciliacao de ancoras dos 82 registros que declaram pyproject.toml, uv.lock ou sota-ci.yml"
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-13T15:16:02-03:00"
commit: HEAD
classes:
  - interno
  - ci
  - dependencias
caminhos: []
verificado:
  - "Assinatura do CI re-medida nos logs do run 49140215763 (sha 37956475) - ModuleNotFoundError duckdb na coleta de tests/test_pmev_empirical_feeder.py e tests/test_pmev_hypothesis_solver_bridge.py, 0 FAILED, jobs 3.12 e 3.13 cancelled pelo fail-fast default."
  - "Diff re-medido por Tier 1, Artifex, Virtus e Ars - 3 arquivos e 11 insercoes e 2 remocoes (pyproject.toml, uv.lock, .github/workflows/sota-ci.yml), zero codigo de engine ou testes."
  - "Gate do Ars (msg_d157c5c4f524), PASS nos itens 1 a 5 e BLOCKED-no-commit no item 6 por 60 ancoras, sem bypass de hook."
  - "Validacao local replicada - uv sync --frozen com o extra pmev-data exit 0 pelo Artifex, collect-only exit 0 e 3 passed nos 2 arquivos replicados por Artifex, Virtus e Ars."
nao_verificado:
  - "Merito historico dos 60 registros ancorados; esta e revisao de ancora, nao de conteudo."
  - "Suites integrais e CI remoto antes do push; a prova do doneMeans do item e o run do SOTA CI no sha integrado."
---

# Fix CI duckdb (extra pmev-data) + reconciliação de âncoras

Contexto: o master do Site seguiu vermelho pelo pipeline SOTA v8.0 GOLD CI/CD com a assinatura duckdb ausente na coleta de dois arquivos de teste do PMev (0 FAILED). O remedio arbitrado pela lideranca da equipe Orca ficou parado na trava de inatividade do Tier 0 e foi destravado pela ordem direta do Tier 0 ao Tier 1 em 2026-12-13, com a cadeia Virtus, Artifex e gate do Ars executando por esse despacho. O diff passou nos cinco itens de escopo e validacao do gate; o commit foi bloqueado pelo portao de registro porque 60 registros historicos declaram ancora nos tres caminhos tocados. Este registro e a reconciliacao dessas 60 ancoras no mesmo commit, sem reescrever nenhum registro publicado.

## Mudança (3 arquivos)

- pyproject.toml: extra opcional pmev-data com duckdb>=2.0.1, apos o bloco pmev; analytics e all intocados (pyspark pre-existente segue fora do sync do CI).
- uv.lock: secao do extra pmev-data e marcadores minimos gerados por uv lock, compativeis com sync --frozen.
- .github/workflows/sota-ci.yml: fail-fast false na matrix de python-test-and-lint e --extra pmev-data na linha de sync, mantidos dev, control-plane e llm-sdks.

## Reconciliação de âncoras

As 82 entradas em revisoes_de_ancora cobrem os bloqueios que o record_gate.py listou contra o diff staged nas duas arvores: 60 no worktree isolado e 22 adicionais vigentes so no checkout principal, onde a raiz confere com a config medida dos registros (identidade e caminhos extraidos das saidas literais do portao). Nenhum registro historico foi editado: a reconciliacao mora so neste registro, no padrao da auditoria central de 2026-12-02.

## Residual declarado

Verde ou novo vermelho do pipeline no sha integrado e a prova final do doneMeans do item; suites integrais alem dos dois arquivos de teste do PMev nao foram reexecutadas neste pacote.

