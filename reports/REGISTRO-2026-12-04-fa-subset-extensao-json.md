---
id: registro-2026-12-04-fa-subset-extensao-json
tipo: registro
escopo:
  Site -- blindagem do gerador de subconjunto Font Awesome. A constante
  EXTENSOES passa a incluir .json para que catalogos como
  constants/s1-question-packs.json (campo icon com valor fa-...) sejam varridos;
  subset regenerado com scale-balanced (171 icones) e guarda jest atualizada em
  sincronia
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-12-04T06:05:00-03:00"
atualizado_em: "2026-12-04T06:05:00-03:00"
commit: HEAD
classes:
  - interno
  - registro
  - frontend
caminhos:
  - frontend/scripts/fontawesome-subset.py
  - frontend/src/tests/styles/fontawesomeSubset.test.ts
  - frontend/src/styles/fontawesome/fa-solid-900.woff2
  - frontend/src/styles/fontawesome/fontawesome-subset.css
  - frontend/src/styles/fontawesome/manifest.json
  - reports/REGISTRO-2026-12-04-fa-subset-extensao-json.md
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
  - "Causa do bug latente confirmada: s1-question-packs.json declara 8 icones
    pack.icon; scale-balanced estava ausente do manifesto (170 icones)."
  - "EXTENSOES do gerador e da guarda jest estendidas com .json em sincronia;
    IGNORAR_DIRS (coverage, tests, interativo, fontawesome) ja exclui os demais
    JSONs de frontend/src -- nenhum token espurio entra."
  - "fontawesome-subset.py regenerado: 171 icones, 9 marcas; fa-solid-900.woff2
    116KB->15KB (171 glifos); manifest.json e fontawesome-subset.css atualizados
    deterministicamente."
  - "jest src/tests/styles/fontawesomeSubset.test.ts: 3 passed -- guarda
    manifest<->codigo verde com .json incluido."
nao_verificado:
  - "Uso real do fallback pack.icon na UI nao exercitado (PACK_ICONS cobre os 8
    packs); a blindagem e preventiva para quando o fallback for usado."
pendencias_resolvidas: []
revisoes_de_ancora:
  - registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome
      regenerado apos extensao de EXTENSOES com .json no gerador (catalogos JSON
      como s1-question-packs.json passam a contribuir icones; scale-balanced
      adicionado, 171 icones). Artefatos determinísticos, guarda jest
      fontawesomeSubset.test.ts verde (3 passed). Ancora e invariantes
      preservados."
  - registro: handoff-2026-12-01-remediacao-sonar-pyrefly-s1
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome
      regenerado apos extensao de EXTENSOES com .json no gerador (catalogos JSON
      como s1-question-packs.json passam a contribuir icones; scale-balanced
      adicionado, 171 icones). Artefatos determinísticos, guarda jest
      fontawesomeSubset.test.ts verde (3 passed). Ancora e invariantes
      preservados."
  - registro: registro-2026-09-18-refinamento-estetico-master-simulator
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome
      regenerado apos extensao de EXTENSOES com .json no gerador (catalogos JSON
      como s1-question-packs.json passam a contribuir icones; scale-balanced
      adicionado, 171 icones). Artefatos determinísticos, guarda jest
      fontawesomeSubset.test.ts verde (3 passed). Ancora e invariantes
      preservados."
  - registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
    caminhos:
      - frontend/scripts/fontawesome-subset.py
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): fontawesome-subset.py teve
      apenas EXTENSOES estendido com .json para varrer catalogos de icones em
      JSON; regra de extracao, BLOCO_ICONE e saidas inalteradas, guarda jest
      sincronizada. Ancora e invariantes preservados."
  - registro: registro-2026-09-29-saneamento-lint-e-calibracao
    caminhos:
      - frontend/src/styles/fontawesome/fontawesome-subset.css
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): fontawesome-subset.css
      regenerado deterministicamente apos extensao de EXTENSOES com .json no
      gerador (scale-balanced adicionado ao nucleo). Guarda jest verde. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-13-saneamento-diagnosticos-ide-e-compatibilidade
    caminhos:
      - frontend/src/styles/fontawesome/fontawesome-subset.css
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): fontawesome-subset.css
      regenerado deterministicamente apos extensao de EXTENSOES com .json no
      gerador (scale-balanced adicionado ao nucleo). Guarda jest verde. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome
      regenerado apos extensao de EXTENSOES com .json no gerador (catalogos JSON
      como s1-question-packs.json passam a contribuir icones; scale-balanced
      adicionado, 171 icones). Artefatos determinísticos, guarda jest
      fontawesomeSubset.test.ts verde (3 passed). Ancora e invariantes
      preservados."
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome
      regenerado apos extensao de EXTENSOES com .json no gerador (catalogos JSON
      como s1-question-packs.json passam a contribuir icones; scale-balanced
      adicionado, 171 icones). Artefatos determinísticos, guarda jest
      fontawesomeSubset.test.ts verde (3 passed). Ancora e invariantes
      preservados."
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome
      regenerado apos extensao de EXTENSOES com .json no gerador (catalogos JSON
      como s1-question-packs.json passam a contribuir icones; scale-balanced
      adicionado, 171 icones). Artefatos determinísticos, guarda jest
      fontawesomeSubset.test.ts verde (3 passed). Ancora e invariantes
      preservados."
  - registro: registro-2026-12-04-fa-subset-icones-e-suite-inerte
    caminhos:
      - frontend/src/styles/fontawesome/fa-solid-900.woff2
      - frontend/src/styles/fontawesome/fontawesome-subset.css
      - frontend/src/styles/fontawesome/manifest.json
    parecer:
      "Revisado em 2026-12-04 (Devin SWE-2 Flash): subconjunto Font Awesome
      regenerado apos extensao de EXTENSOES com .json no gerador (catalogos JSON
      como s1-question-packs.json passam a contribuir icones; scale-balanced
      adicionado, 171 icones). Artefatos determinísticos, guarda jest
      fontawesomeSubset.test.ts verde (3 passed). Ancora e invariantes
      preservados."
---

# Registro — Font Awesome subset: extensao .json

## Contexto

Aprovacao do Tier 0 sobre a sugestao deixada no commit 5199690c: estender a
varredura do gerador de subconjunto para .json, blindando o fallback `pack.icon`
dos catalogos JSON.

## Mudancas

- `frontend/scripts/fontawesome-subset.py`: `.json` em EXTENSOES.
- `frontend/src/tests/styles/fontawesomeSubset.test.ts`: mesma extensao na
  guarda (regra de extracao compartilhada).
- Assets regenerados: `scale-balanced` adicionado (171 icones no manifesto).

## Verificacao

jest fontawesomeSubset 3/3; portoes do pre-commit executados pelo hook.
