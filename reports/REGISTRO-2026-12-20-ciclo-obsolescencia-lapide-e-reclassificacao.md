---
id: registro-2026-12-20-ciclo-obsolescencia-lapide-e-reclassificacao
tipo: registro
escopo: Sistema automatizado de obsolescencia (retencao 7d, cofre archive/obsoletos/, lapide canonica de 1 linha, triagem
  Laya S1/Gemini Decision 2), reclassificacao de 100 sem_frontmatter e arquivamento de 26 OBSOLETO >= 7d
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T15:02:00-03:00'
atualizado_em: '2026-12-20T15:02:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- scripts/ops/ciclo_obsolescencia.py
- scripts/ops/record_gate.py
- tests/test_ciclo_obsolescencia.py
- docs/governanca/LAPIDE_OBSOLESCENCIA.md
- archive/obsoletos/README.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: b4bdc99e9dfd5a48387cf5c669eb70afd127dc6d
  session_id: f4cfd115-d1be-4dc8-b270-b8cfc548ffff
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-20'
verificado:
- 100 sem frontmatter -> 0 (25 reclassificados com frontmatter canonico; 75 legados/suites encerradas movidos para archive/obsoletos/)
- 129 OBSOLETO -> 103 retidos (<7d) + 26 arquivados (>=7d) em archive/obsoletos/
- 101 linhas append-only gravadas em docs/governanca/LAPIDE_OBSOLESCENCIA.md
- record_gate.py integrado a lapide canonica (caminhos arquivados/purgados nao geram falso positivo)
- ruff check e ruff format --check limpos nos 3 arquivos Python
nao_verificado:
- CI remoto pos-push em RaphaelVitoi/Site
pendencias: []
pendencias_resolvidas: []
revisoes_de_ancora:
- registro: registro-2026-12-09-python3153-sonar-automacoes
  caminhos:
  - reports/agent-calibration/daily/ritual-2330-2026-12-09.md
  parecer: Reclassificacao com frontmatter canonico (24 ativos) e integracao da lapide canonica docs/governanca/LAPIDE_OBSOLESCENCIA.md
    em record_gate.py; conteudo historico preservado.
- registro: registro-2026-12-17-elevacao-insumo-consumo-e-reconciliacao
  caminhos:
  - reports/agent-calibration/daily/ritual-2330-2026-12-17.md
  parecer: Reclassificacao com frontmatter canonico (24 ativos) e integracao da lapide canonica docs/governanca/LAPIDE_OBSOLESCENCIA.md
    em record_gate.py; conteudo historico preservado.
- registros:
  - registro-2026-12-07-recomendacoes-fechamento-e-impacto-avancado
  - registro-2026-12-08-review-findings-avaliador
  caminhos:
  - reports/impacto-sessao-2026-12-07-avancado.md
  parecer: Reclassificacao com frontmatter canonico (24 ativos) e integracao da lapide canonica docs/governanca/LAPIDE_OBSOLESCENCIA.md
    em record_gate.py; conteudo historico preservado.
- registros:
  - registro-2026-12-08-cwv-watchdog-curas
  - registro-2026-12-08-impacto-avancado
  - registro-2026-12-08-impacto-pos-handoff
  caminhos:
  - reports/impacto-sessao-2026-12-08-avancado.md
  parecer: Reclassificacao com frontmatter canonico (24 ativos) e integracao da lapide canonica docs/governanca/LAPIDE_OBSOLESCENCIA.md
    em record_gate.py; conteudo historico preservado.
- registro: registro-2026-12-09-pos-handoff-sonar-calibracao
  caminhos:
  - reports/impacto-sessao-2026-12-09-avancado.md
  parecer: Reclassificacao com frontmatter canonico (24 ativos) e integracao da lapide canonica docs/governanca/LAPIDE_OBSOLESCENCIA.md
    em record_gate.py; conteudo historico preservado.
- registro: analise-2026-12-15-processo-pmev-fase7-orca
  caminhos:
  - reports/pmev-regime-prior-2026-12-14/especificacao-aceite-virtus.md
  - reports/pmev-regime-prior-2026-12-14/premortem-kw.md
  parecer: Reclassificacao com frontmatter canonico (24 ativos) e integracao da lapide canonica docs/governanca/LAPIDE_OBSOLESCENCIA.md
    em record_gate.py; conteudo historico preservado.
- registros:
  - registro-2026-12-08-goldfish-biblioteca
  - registro-2026-12-08-goldfish-editorial
  - registro-2026-12-08-goldfish-fatia1
  - registro-2026-12-08-goldfish-fatia2
  - registro-2026-12-08-goldfish-fatia3
  - registro-2026-12-08-goldfish-fatia4
  caminhos:
  - reports/reviews/goldfish_review_20261208.md
  parecer: Reclassificacao com frontmatter canonico (24 ativos) e integracao da lapide canonica docs/governanca/LAPIDE_OBSOLESCENCIA.md
    em record_gate.py; conteudo historico preservado.
- registros:
  - auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  - auditoria-2026-09-29-elo-de-autonomia-entre-politica-e-runtime
  - handoff-2026-09-17-interceptacao-da-reincidencia-e-uniao-da-evidencia
  - registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
  - registro-2026-09-01-resolucao-de-skill-e-referencia-por-ponto-de-partida
  - registro-2026-09-08-alternancia-de-extensoes-no-portao-de-registro
  - registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
  - registro-2026-09-13-g2-so-bloqueia-registro-vigente
  - registro-2026-09-13-portoes-enxutos-e-horizontais
  - registro-2026-09-17-uniao-da-evidencia-aula12-com-o-motor-bayesiano
  - registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
  - registro-2026-09-19-refatoracao-sonar-python-e-icm
  - registro-2026-11-07-otimizacao-ux-portao-registro-e-congelamento-medicoes
  - registro-2026-11-13-avisos-do-portao-e-saude-da-malha
  - registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  - registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
  - registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint
  - registro-2026-12-20-helium-record-gate-deps-cwv-verde
  - taxonomia-canonica-de-documentacao-e-relatorios
  - validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
  caminhos:
  - scripts/ops/record_gate.py
  parecer: Reclassificacao com frontmatter canonico (24 ativos) e integracao da lapide canonica docs/governanca/LAPIDE_OBSOLESCENCIA.md
    em record_gate.py; conteudo historico preservado.
---

# Registro — Ciclo de obsolescência, lápide canônica e reclassificação (2026-12-20)

| Métrica | Antes | Depois |
| :--- | :--- | :--- |
| `sem frontmatter` | `100` | **`0`** (`25` reclassificados + `75` arquivados) |
| `OBSOLETO` ativos em `reports/` | `129` | **`103`** (todos `< 7d`; `26` `>= 7d` arquivados) |
| `VIGENTE` | `926` | **`951`** (`+25` reclassificados) |
| `SUSPEITO` (pós-commit) | `0` | **`0`** |
| Linhas na lápide (`docs/governanca/LAPIDE_OBSOLESCENCIA.md`) | `0` | **`101`** (`1` linha por item) |
