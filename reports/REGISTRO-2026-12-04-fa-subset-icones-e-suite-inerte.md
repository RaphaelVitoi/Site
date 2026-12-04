---
id: registro-2026-12-04-fa-subset-icones-e-suite-inerte
tipo: registro
escopo:
  Site -- regeneracao do subconjunto Font Awesome (icones coins, database,
  palette para os packs roi-curation, memory-rag e design-ui do
  /templo/s1-cascade) e classificacao de artefatos estaticos do subset como
  inertes para a suite Python em scripts/ops/suite_verde.py
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-12-04T05:40:00-03:00"
atualizado_em: "2026-12-04T05:40:00-03:00"
commit: HEAD
classes:
  - interno
  - registro
  - frontend
  - testes
caminhos:
  - frontend/src/styles/fontawesome/fa-solid-900.woff2
  - frontend/src/styles/fontawesome/fontawesome-subset.css
  - frontend/src/styles/fontawesome/manifest.json
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  - reports/REGISTRO-2026-12-04-fa-subset-icones-e-suite-inerte.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Devin (SWE-2 Flash)
  veiculo: devin-desktop
  tier: 1
  supervisao: assistida
  data_das_medicoes: "2026-12-04"
verificado:
  - "Causa raiz: PACK_ICONS do page.tsx usa fa-coins/fa-database/fa-palette,
    ausentes do subconjunto Font Awesome gerado (script varre .ts/.tsx/.js/
    .jsx/.md, nao .json; icones entraram no rewrite do s1-cascade apos a
    ultima geracao). Regenerado via fontawesome-subset.py: 170 icones,
    fa-solid-900.woff2 170 glifos; fa-regular/fa-brands inalterados."
  - "jest src/tests/styles/fontawesomeSubset.test.ts: 3 passed (guarda
    manifest<->codigo verde)."
  - "suite_verde.py: _apenas_documentacao_mudou agora aceita prefixo
    frontend/src/styles/fontawesome/ como inerte para a suite Python
    (artefato estatico com guarda jest propria, incapaz de afetar pytest);
    novo teste test_artefato_estatico_fontawesome_preserva_cache.
    pytest tests/test_suite_verde.py: 43 passed."
nao_verificado:
  - "Suite integral nao reexecutada neste commit por decisao do Tier 0
    (alteracao restrita a assets estaticos de UI + classificador do
    suite_verde coberto por teste dedicado); ultimo selo verde da arvore
    anterior (7c7302f8) segue valido para o codigo Python inalterado."
pendencias_resolvidas: []
revisoes_de_ancora:
  - registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome regenerado deterministicamente por frontend/scripts/fontawesome-subset.py (manifest com 170 icones; adicionados coins, database e palette referenciados por PACK_ICONS do /templo/s1-cascade). woff2/css/manifest sao artefatos gerados, cobertos pela guarda jest fontawesomeSubset.test.ts (3 passed). Ancora e invariantes preservados."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: handoff-2026-09-23-nucleo-mcp-curadoria-codex
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: handoff-2026-12-01-remediacao-sonar-pyrefly-s1
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome regenerado deterministicamente por frontend/scripts/fontawesome-subset.py (manifest com 170 icones; adicionados coins, database e palette referenciados por PACK_ICONS do /templo/s1-cascade). woff2/css/manifest sao artefatos gerados, cobertos pela guarda jest fontawesomeSubset.test.ts (3 passed). Ancora e invariantes preservados."
  - registro: registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills
    caminhos:
      - tests/test_suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-09-18-refinamento-estetico-master-simulator
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome regenerado deterministicamente por frontend/scripts/fontawesome-subset.py (manifest com 170 icones; adicionados coins, database e palette referenciados por PACK_ICONS do /templo/s1-cascade). woff2/css/manifest sao artefatos gerados, cobertos pela guarda jest fontawesomeSubset.test.ts (3 passed). Ancora e invariantes preservados."
  - registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-09-25-fechamento-pendencia-ci-ram
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-09-29-saneamento-lint-e-calibracao
    caminhos:
      - frontend/src/styles/fontawesome/fontawesome-subset.css
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome regenerado deterministicamente por frontend/scripts/fontawesome-subset.py (manifest com 170 icones; adicionados coins, database e palette referenciados por PACK_ICONS do /templo/s1-cascade). woff2/css/manifest sao artefatos gerados, cobertos pela guarda jest fontawesomeSubset.test.ts (3 passed). Ancora e invariantes preservados."
  - registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade
    caminhos:
      - frontend/src/styles/fontawesome/fontawesome-subset.css
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome regenerado deterministicamente por frontend/scripts/fontawesome-subset.py (manifest com 170 icones; adicionados coins, database e palette referenciados por PACK_ICONS do /templo/s1-cascade). woff2/css/manifest sao artefatos gerados, cobertos pela guarda jest fontawesomeSubset.test.ts (3 passed). Ancora e invariantes preservados."
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-11-17-suite-verde-loadfile-contra-flake-write-tree
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome regenerado deterministicamente por frontend/scripts/fontawesome-subset.py (manifest com 170 icones; adicionados coins, database e palette referenciados por PACK_ICONS do /templo/s1-cascade). woff2/css/manifest sao artefatos gerados, cobertos pela guarda jest fontawesomeSubset.test.ts (3 passed). Ancora e invariantes preservados."
  - registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-11-24-ci-verde-e-otimizacao-suites
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome regenerado deterministicamente por frontend/scripts/fontawesome-subset.py (manifest com 170 icones; adicionados coins, database e palette referenciados por PACK_ICONS do /templo/s1-cascade). woff2/css/manifest sao artefatos gerados, cobertos pela guarda jest fontawesomeSubset.test.ts (3 passed). Ancora e invariantes preservados."
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome regenerado deterministicamente por frontend/scripts/fontawesome-subset.py (manifest com 170 icones; adicionados coins, database e palette referenciados por PACK_ICONS do /templo/s1-cascade). woff2/css/manifest sao artefatos gerados, cobertos pela guarda jest fontawesomeSubset.test.ts (3 passed). Ancora e invariantes preservados."
  - registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
  - registro: agent-calibration-daily-2026-12-02
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): suite_verde.py teve apenas a inclusao do prefixo frontend/src/styles/fontawesome/ como artefato inerte no classificador _apenas_documentacao_mudou, com teste dedicado test_artefato_estatico_fontawesome_preserva_cache em test_suite_verde.py (43 passed). Contrato do portao, marcador de arvore e criterios de invalidacao de cache para codigo inalterados. Ancora e invariantes preservados."
---

# Registro — Font Awesome subset + suite inerte para artefatos estaticos

## Contexto

Report do Tier 0: icones simbolicos ausentes nos botoes "Curadoria +ROI",
"Memoria & RAG Triage" e "Design & UI Audit" da bancada S1 Cascade.

## Causa raiz

O frontend usa subconjunto Font Awesome (nao o `all.min.css`). O gerador
`frontend/scripts/fontawesome-subset.py` varre apenas extensoes de codigo/
doc — os icones dos packs vivem em `PACK_ICONS` (page.tsx) e foram
introduzidos depois da ultima geracao do subset.

## Mudancas

- Regenerado subset: manifest 170 icones (+coins, +database, +palette),
  woff2/css atualizados.
- `scripts/ops/suite_verde.py`: prefixo `frontend/src/styles/fontawesome/`
  classificado como inerte para a suite Python (mesmo criterio de
  documentacao) — commits de icones nao devem pagar ~8 min de pytest.
- `tests/test_suite_verde.py`: cobertura do novo caso.

## Verificacao

jest fontawesomeSubset 3/3; pytest test_suite_verde 43/43; portoes do
pre-commit executados pelo hook neste commit.
