---
id: registro-2026-12-08-sonar-s1940-bundle-analyzer-16-5-1
tipo: registro
escopo:
  Site -- dois achados SonarLint python:S1940 no avaliador de impacto e bump
  @next/bundle-analyzer 16.5.0 para 16.5.1, por ordem do Tier 0
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T06:39:38-03:00"
atualizado_em: "2026-12-08T06:39:38-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - scripts/ops/avaliar_impacto_sessao.py
  - package.json
  - package-lock.json
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - S1940 x2 resolvidos -- `not _int_ou_zero(...) > 0` vira `<= 0` nas linhas
    1477 e 1494, equivalencia exata para inteiros; py_compile e ruff verdes
  - pytest tests/test_session_impact_evaluator.py verde (12 testes)
  - pacote @next/bundle-analyzer 16.5.1 instalado (range ^16.5.1 no package.json
    raiz), lock cirurgico de 8 linhas, npm ls limpo com 0 vulnerabilidades
  - smoke de carga do analyzer via require a partir de frontend/ (mesmo caminho
    do next.config.js lazy sob ANALYZE=true)
nao_verificado:
  - next permanece 16.5.0 pinado no lock (fora do escopo citado; analyzer 16.5.1
    carrega e resolve sem erro de peer)
  - build completo com ANALYZE=true nao rodado (analyzer e lazy e opcional por
    desenho O1; pre-commit cobre o build normal)
referencias_nao_resolviveis:
  - scripts/ops/avaliar_impacto_sessao.py
---

# REGISTRO 2026-12-08 — S1940 x2 e @next/bundle-analyzer 16.5.1

Ordem do Tier 0: dois achados SonarLint `python:S1940` em
`scripts/ops/avaliar_impacto_sessao.py` e bump do `@next/bundle-analyzer` para
16.5.1.

## S1940 — operador oposto

`_rec_working_tree` (linha 1477) e `_rec_memoria` (linha 1494) usavam
`if not _int_ou_zero(...) > 0`, que o Sonar pede invertido. Trocado por `<= 0`
nos dois pontos -- para o inteiro retornado por `_int_ou_zero`, `not (x > 0)` e
`x <= 0` sao identicos; nenhum caminho de execucao muda (contrato coberto pelos
12 testes do avaliador).

## @next/bundle-analyzer 16.5.0 para 16.5.1

O pacote e declarado no `package.json` raiz (devDependencies) e carregado lazy
pelo `next.config.js` apenas sob `ANALYZE=true` (decisao O1 do Goldfish). Range
ajustado para `^16.5.1` e lock atualizado de forma cirurgica (8 linhas: versao,
integridade e o descriptor raiz). O `next` segue 16.5.0 no lock -- fora do
escopo, e o analyzer 16.5.1 carrega sem erro de peer nesse pareamento.
