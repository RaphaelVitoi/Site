---
id: registro-2026-12-07-sonarlint-12achados-deps
tipo: registro
escopo:
  Site -- correcao dos 12 achados SonarLint (JS/TS/Python) e bumps
  openai/anthropic com validacao por baseline, por ordem do Tier 0
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-07T22:15:54-03:00"
atualizado_em: "2026-12-07T22:15:54-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - medido
caminhos:
  - frontend/scripts/check-routes-parity.mjs
  - frontend/src/components/simulator/ui/ToolContent.tsx
  - frontend/src/components/ui/layout/SiteShell.tsx
  - frontend/src/components/ui/layout/SotaButton.tsx
  - frontend/src/lib/montecarlo.ts
  - frontend/src/lib/icmWorkerPool.ts
  - frontend/src/proxy.ts
  - scripts/ops/avaliar_impacto_sessao.py
  - pyproject.toml
  - uv.lock
  - reports/REGISTRO-2026-12-07-sonarlint-12achados-deps.md
verificado:
  - baselines antes das edicoes (npm run check:routes verde; saida do avaliador
    de impacto capturada)
  - npm run typecheck verde apos a contrapartida no chamador
    (exactOptionalPropertyTypes do tsconfig.audit)
  - jest focado verde (montecarlo reprodutibilidade, fallback e operatorProxy;
    20 testes)
  - pytest focado verde (test_s1_mesh_universal importa o modulo refatorado; 6
    testes)
  - ruff check limpo no script refatorado apos fix de formatacao do bloco de
    imports
  - diff de saida do avaliador antes/depois somente com volatilidade ambiental
    (contagem de dirty, latencias medidas, marcador de suite)
  - uv lock cirurgico (openai 3.65.0 para 3.66.0; anthropic 2.17.0 para 2.18.0)
    com uv sync e pip-audit sem vulnerabilidades conhecidas
nao_verificado:
  - suite jest completa (somente alvos rodaram; o pre-commit cobre o restante no
    commit)
  - re-scan do SonarLint no IDE (a validacao local foi typecheck, eslint nos
    tocados e jest focado)
  - execucao sob ANALYZE=true (bundle-analyzer nao declarado nem instalado;
    lazy-require do O1 mantido por desenho)
---

# REGISTRO 2026-12-07 — 12 achados SonarLint corrigidos e deps bumpeadas

Diagnósticos SonarLint (severidade 4) apresentados pelo Tier 0, tratados um a um
com análise, correção mínima e validação por baseline anterior. Nenhum achado
foi aplicado às cegas: dois exigiam contrapartida ou avaliação (S4782 sob
`exactOptionalPropertyTypes`; bundle-analyzer).

## Disposição por achado

| achado                                                 | disposição                                                                                                                                                                                                                                                                                                                                       |
| :----------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `check-routes-parity.mjs` S6594 (`RegExp.exec`)        | corrigido — `exec()` com variável nomeada                                                                                                                                                                                                                                                                                                        |
| `check-routes-parity.mjs` S7776 (Set)                  | corrigido — `nonPhysicalSlugs` vira `Set`, leitura via `.has()`                                                                                                                                                                                                                                                                                  |
| `check-routes-parity.mjs` S2871 ×3 (sort)              | corrigido — `localeCompare` consistente nos três sorts (paridade comparada pelo mesmo comparador)                                                                                                                                                                                                                                                |
| `ToolContent.tsx` S6759 (readonly)                     | corrigido — props de `LoadingFallback` como `Readonly<>`                                                                                                                                                                                                                                                                                         |
| `SiteShell.tsx` S3358 (ternário aninhado)              | corrigido — `if/else` em statements, semântica idêntica                                                                                                                                                                                                                                                                                          |
| `SotaButton.tsx` S4524 (default)                       | corrigido — `default` movido ao fim; fallthrough preservado                                                                                                                                                                                                                                                                                      |
| `montecarlo.ts` S4782 ×4 (`\| undefined` redundante)   | corrigido com contrapartida — removido o `\| undefined` sob `exactOptionalPropertyTypes` do `tsconfig.audit`; o único chamador afetado (`icmWorkerPool.ts:293`) passou a omitir `seed` condicionalmente, que é a semântica documentada (“omitir = sorteie”). Hot loop intocado (target lock do Bolt respeitado: só tipos e um literal de config) |
| `proxy.ts` S3358 ×2 (ternário aninhado)                | corrigido — `devEval` extraído; CSP byte-idêntica nos dois ramos                                                                                                                                                                                                                                                                                 |
| `avaliar_impacto_sessao.py` S3776 (complexidade 17→15) | corrigido — helpers `_pontuar_direcao`, `_classificar_roi`, `_nivel_governanca`                                                                                                                                                                                                                                                                  |
| `avaliar_impacto_sessao.py` S3776 (complexidade 37→15) | corrigido — sete helpers `_rec_*` + `_normalizar_recomendacoes`; orquestrador fino, ordem e dicionários idênticos                                                                                                                                                                                                                                |
| `avaliar_impacto_sessao.py` S107 (14 parâmetros)       | corrigido — quatro parâmetros `devin_*` agrupados em um `dict` (14→11); CLI atualizado no mesmo gesto                                                                                                                                                                                                                                            |
| `avaliar_impacto_sessao.py` S1192 (literal duplicado)  | corrigido — constante `_MD_SEP_3COL`                                                                                                                                                                                                                                                                                                             |

## Dependências

- `openai>=3.65.0` → `>=3.66.0` e `anthropic>=2.17.0` → `>=2.18.0` nos dois
  grupos do `pyproject.toml` (`llm-sdks` e `all`); `uv lock` cirúrgico (só os
  dois pacotes), `uv sync --all-groups --all-extras`, imports confirmados nas
  versões novas e `pip-audit` sem vulnerabilidades.
- `@next/bundle-analyzer` avaliado **sem ação**: não está declarado no
  `package.json` nem instalado (o `next.config.js` o requer sob demanda com
  `ANALYZE=true`, decisão O1 sem devDep permanente) — não há versão no
  repositório para bumpar até que o Tier 0 decida declará-lo.
