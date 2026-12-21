---
id: registro-2026-12-12-laya-060-migracao-e-saneamento-lint
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-12T05:52:00-03:00
commit: 671d8b95
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - ".claude/goldfish/modus-operandi-codebase.md"
  - "engine/solver_portfolio.py"
  - "llm/laya_bridge.py"
  - "tests/test_laya_bridge.py"
verificado:
  - "markdownlint no brief goldfish: 147 issues (142 MD004, 3 MD012, MD003+MD022
    do bloco YAML colado) -> 0; diff reconcilia 144+/145- (142 marcadores, 2
    blanks inseridos, 3 removidos) e o unico '-' restante esta dentro do fence
    YAML"
  - "pyrefly nos 3 arquivos Python: 0 errors (11 suppressed); pyright: 0 errors
    0 warnings; ruff check + format --check limpos"
  - "migracao laya 0.6.0 medida antes/depois: compute_jev_confidence em [0.6,
    0.4] 0.029049 (fallback Shannon) -> 0.2 (formula Jev choice); [0.9, 0.1]
    0.531004 -> 0.8; thresholds historicos [1,0,0]>=0.99 e [0.33,0.33,0.34]<0.2
    seguem verdes sob a formula Jev (1.0 e 0.01)"
  - "shortlist embedding de ponta a ponta com agente real (snapshot cacheado,
    CPU autorizado): selected icm_solver, cosine 0.725905, fallback_used=False,
    weights_loaded=True; pos-refactor S3776 o score repete identico (0.725905)"
  - "complexidade cognitiva medida com a lib cognitive-complexity: laya_predict
    19 -> 6; laya_shortlist_choice 24 -> 7; helpers novos entre 2 e 7"
  - "tests/test_laya_bridge.py: 26 passed (24 historicos intactos + 2 novos da
    migracao 0.6.0 escritos em RED antes do GREEN)"
  - "record_anchor_gate aprovado pos-stage; suite_verde e sota:audit rodam nos
    hooks deste commit"
nao_verificado:
  - "reanalise do SonarLint na IDE para os dois S3776 (sem sonar-scanner local;
    medicao equivalente via lib cognitive-complexity)"
  - "arquivos irmaos .claude/goldfish/modus-operandi-style.md e
    modus-operandi-structural.md tem o mesmo padrao markdown e ficam fora deste
    commit"
  - "diagnosticos de IDE (Pyrefly/Pyright/Sonar) ate o re-scan pos-pull; CI
    pos-push em watch"
---

# Migracao laya 0.6.0 do bridge + saneamento de lint (2026-12-12)

Registro central do commit que fecha quatro frentes diagnosticadas em IDE nesta
sessao: markdownlint do brief goldfish `codebase`, import sem stubs em
`solver_portfolio`, migracao das chamadas laya 0.5.4 para a API 0.6.0 no bridge
(pendencia latente declarada em `nao_verificado` do registro do sidecar de
2026-12-11) e refactor S3776 das duas funcoes mais complexas do bridge.

## O que mudou

- `modus-operandi-codebase.md`: 147 issues de markdownlint zeradas (marcadores
  de lista para `*`, blanks excedentes removidos, e blanks ao redor dos `---` do
  bloco YAML para anular o titulo Setext acidental); nenhum texto alterado e
  fences intactos.
- `engine/solver_portfolio.py`: comentario de supressao de stubs na linha do
  import de `scipy.optimize`, no mesmo padrao dos outros imports scipy do repo,
  sem dependencia nova.
- `llm/laya_bridge.py` (jev): `compute_jev_confidence` monta o `answer` que a
  0.6.0 exige (`type=choice` + dict de probabilities); `None` do Jev cai no
  fallback Shannon preservado. Mudanca de semantica medida e assumida: a formula
  Jev choice substitui a entropia que rodava por fallback desde o bump.
- `llm/laya_bridge.py` (shortlist): caminho embedding real via
  `embed_fn_from_agent` sobre o agente do Router, com `cached_embed_fn`
  memoizado por agente; contrato de retorno e provenia preservados, com escopo
  honesto (rerank por cosine, nao decision head).
- `llm/laya_bridge.py` (S3776): extracao de helpers em `laya_predict` e
  `laya_shortlist_choice` com comportamento preservado (smoke real pos-refactor
  com score identico, 0.725905).
- `tests/test_laya_bridge.py`: 2 testes novos escritos em RED antes do GREEN
  (formula Jev por valor exato; caminho embedding com embedder stubado e
  provenia sem fallback).

## Revisao de ancoras

O `record_gate` bloqueou o commit por 20 registros vigentes com ancora nos
caminhos tocados. Cada um foi relido contra o diff e buscado por `jev`,
`shortlist`, `linprog`, `pyrefly` e `S3776`: nenhum cobre jev/shortlist (os tres
registros de programa Sonar sao reconciliados como continuacao do mesmo programa
S3776), e os de `tests/test_laya_bridge.py` recebem apenas testes append-only.
As reconciliacoes vem como `revisoes_de_ancora` neste registro central, sem
reescrever registros historicos publicados.
