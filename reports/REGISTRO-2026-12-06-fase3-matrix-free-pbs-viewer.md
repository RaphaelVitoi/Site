---
id: registro-2026-12-06-fase3-matrix-free-pbs-viewer
tipo: registro
escopo: Site -- Fase 2A (sync-bus/extension_audit Trio) e Fase 3 (OGDA/PDHG/CSR Rust/WASM+TS+Python, contrato
  PBS, UniversalDocumentViewer modularizado)
ecossistema: nexus-sota
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-06T10:55:00-03:00'
atualizado_em: '2026-12-06T10:58:00-03:00'
commit: HEAD
classes:
- interno
- registro
- medido
- arquitetura
- governanca
caminhos:
- core/game_theory_schemas.py
- data/engine_capabilities.json
- docs/designs/ROADMAP_REESTRUTURACAO_E_PARADIGMAS_PMEV.md
- engine/matrix_free_equilibrium.py
- frontend/public/wasm/vitoi_equity_engine_bg.wasm
- frontend/src/components/files/UniversalDocumentViewer.tsx
- frontend/src/components/files/viewer/FileEditorPanel.tsx
- frontend/src/components/files/viewer/JsonAndHtmlViewers.tsx
- frontend/src/components/files/viewer/MarkdownAndReaderViewers.tsx
- frontend/src/components/files/viewer/PdfVisualViewer.tsx
- frontend/src/components/files/viewer/StructuredAndDataViewers.tsx
- frontend/src/components/files/viewer/ViewerChromeAndHooks.tsx
- frontend/src/components/files/viewer/types.tsx
- frontend/src/lib/engine/generated/vitoi_equity_engine.d.ts
- frontend/src/lib/engine/generated/vitoi_equity_engine.js
- frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm
- frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm.d.ts
- frontend/src/lib/equilibriumWasmRuntime.browser.ts
- frontend/src/lib/equilibriumWasmRuntime.node.ts
- frontend/src/lib/matrixFreeEquilibrium.ts
- frontend/src/lib/pbsContract.ts
- frontend/src/tests/simulator/matrixFreeEquilibriumWasmParity.test.ts
- reports/REGISTRO-2026-12-06-fase3-matrix-free-pbs-viewer.md
- scripts/ops/extension_audit.py
- scripts/ops/sync-bus.py
- tests/test_matrix_free_equilibrium.py
- wasm-equity/equilibrium.rs
- wasm-equity/lib.rs
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: Gemini 4 Neon
  veiculo: antigravity
  tier: '1'
  supervisao: assistida
  data_das_medicoes: '2026-12-06'
verificado:
- 'Rust/WASM: cargo test 13 passed, 0 failed; wasm:build gerou vitoi_equity_engine_bg.wasm (72172 -> 100415
  B).'
- 'Frontend Jest + TypeScript + Lint: 4 suites / 26 passed (0 erros, 0 warnings); tsc typecheck e eslint
  com saida 0; UniversalDocumentViewer.tsx reduzido de 2956 para 388 LOC em 7 submodulos.'
- 'Python e Qualidade CWV: ruff check e pyright 0 erros/0 warnings; pytest 84 passed (0 erros, 0 warnings);
  cwv_gate.ps1 verde nas 5 fases.'
nao_verificado:
- Fases futuras (Fase 4 MFG 1D + KKT offline e Fase 5 egg + termo epistemico).
revisoes_de_ancora:
- registro: auditoria-2026-09-24-laya-multilingual-s1
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: auditoria-2026-10-08-integralidade-frontend
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Frontend: UniversalDocumentViewer.tsx modularizado
    (2956 -> 388 LOC) em 7 submodulos sob viewer/, preservando exports publicos, CodeMirrorPane dinamico,
    CSP/PDF e CWV verdes.'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - data/engine_capabilities.json
  - frontend/public/wasm/vitoi_equity_engine_bg.wasm
  - frontend/src/lib/engine/generated/vitoi_equity_engine.d.ts
  - frontend/src/lib/engine/generated/vitoi_equity_engine.js
  - frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm
  - frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm.d.ts
  - wasm-equity/lib.rs
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 WASM: exports existentes preservados; adicionados
    kernels aditivos OGDA/PDHG/CSR em wasm-equity/equilibrium.rs com rebuild 100415 B, cargo test 13/13
    e paridade TS/WASM < 1e-12. Fase 3 Capacidades e Schemas: entradas e contratos existentes preservados;
    adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter e schemas aditivos
    MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Frontend: UniversalDocumentViewer.tsx modularizado
    (2956 -> 388 LOC) em 7 submodulos sob viewer/, preservando exports publicos, CodeMirrorPane dinamico,
    CSP/PDF e CWV verdes.'
- registro: handoff-2026-09-24-laya-gpu-homologacao-e-solver-bridge
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: handoff-2026-09-24-laya-multilingual-s1-integracao
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: handoff-2026-10-08-remediacao-e-evolucao-frontend
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Frontend: UniversalDocumentViewer.tsx modularizado
    (2956 -> 388 LOC) em 7 submodulos sob viewer/, preservando exports publicos, CodeMirrorPane dinamico,
    CSP/PDF e CWV verdes.'
- registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: handoff-2026-11-28-dashboard-files-ecossistema-cloud
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Frontend: UniversalDocumentViewer.tsx modularizado
    (2956 -> 388 LOC) em 7 submodulos sob viewer/, preservando exports publicos, CodeMirrorPane dinamico,
    CSP/PDF e CWV verdes.'
- registro: plano-frentes-abertas-2026-09-08
  caminhos:
  - frontend/src/lib/engine/generated/vitoi_equity_engine.js
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 WASM: exports existentes preservados; adicionados
    kernels aditivos OGDA/PDHG/CSR em wasm-equity/equilibrium.rs com rebuild 100415 B, cargo test 13/13
    e paridade TS/WASM < 1e-12.'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - data/engine_capabilities.json
  - frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm.d.ts
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 WASM: exports existentes preservados; adicionados
    kernels aditivos OGDA/PDHG/CSR em wasm-equity/equilibrium.rs com rebuild 100415 B, cargo test 13/13
    e paridade TS/WASM < 1e-12. Fase 3 Capacidades e Schemas: entradas e contratos existentes preservados;
    adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter e schemas aditivos
    MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: registro-2026-09-08-bindings-wasm-defasados
  caminhos:
  - frontend/public/wasm/vitoi_equity_engine_bg.wasm
  - frontend/src/lib/engine/generated/vitoi_equity_engine.js
  - frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 WASM: exports existentes preservados; adicionados
    kernels aditivos OGDA/PDHG/CSR em wasm-equity/equilibrium.rs com rebuild 100415 B, cargo test 13/13
    e paridade TS/WASM < 1e-12.'
- registro: registro-2026-09-12-ativacao-solvers-teoria-dos-jogos-e-multiway-pmev
  caminhos:
  - core/game_theory_schemas.py
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
  caminhos:
  - core/game_theory_schemas.py
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - core/game_theory_schemas.py
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: registro-2026-09-19-loopback-e-visualizador-pdf-chrome
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Frontend: UniversalDocumentViewer.tsx modularizado
    (2956 -> 388 LOC) em 7 submodulos sob viewer/, preservando exports publicos, CodeMirrorPane dinamico,
    CSP/PDF e CWV verdes.'
- registro: registro-2026-09-19-universal-document-viewer-e-seguranca-csp-pdf
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Frontend: UniversalDocumentViewer.tsx modularizado
    (2956 -> 388 LOC) em 7 submodulos sob viewer/, preservando exports publicos, CodeMirrorPane dinamico,
    CSP/PDF e CWV verdes.'
- registro: registro-2026-09-24-harmonizacao-arquitetura-hibrida-vulkan-pytorch
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: registro-2026-09-24-laya-gpu-homologacao-e-solver-bridge
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: registro-2026-09-24-laya-multilingual-s1-integracao
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: registro-2026-10-08-auditoria-e-evolucao-frontend
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Frontend: UniversalDocumentViewer.tsx modularizado
    (2956 -> 388 LOC) em 7 submodulos sob viewer/, preservando exports publicos, CodeMirrorPane dinamico,
    CSP/PDF e CWV verdes.'
- registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
  caminhos:
  - frontend/public/wasm/vitoi_equity_engine_bg.wasm
  - frontend/src/lib/engine/generated/vitoi_equity_engine.d.ts
  - frontend/src/lib/engine/generated/vitoi_equity_engine.js
  - frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm
  - frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm.d.ts
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 WASM: exports existentes preservados; adicionados
    kernels aditivos OGDA/PDHG/CSR em wasm-equity/equilibrium.rs com rebuild 100415 B, cargo test 13/13
    e paridade TS/WASM < 1e-12.'
- registro: registro-2026-11-01-elevacao-estetica-sota-otimizacao-endpoints-e-reconciliacao
  caminhos:
  - scripts/ops/extension_audit.py
  - scripts/ops/sync-bus.py
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 2A: sync-bus.py e extension_audit.py unificaram
    sota-bus.js e mesh-protocol.js para _shared com 0 DRIFT nas 3 extensoes do Trio.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - scripts/ops/extension_audit.py
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 2A: sync-bus.py e extension_audit.py unificaram
    sota-bus.js e mesh-protocol.js para _shared com 0 DRIFT nas 3 extensoes do Trio.'
- registro: registro-2026-11-08-refinamento-sonarlint-e-code-review-triage
  caminhos:
  - scripts/ops/extension_audit.py
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 2A: sync-bus.py e extension_audit.py unificaram
    sota-bus.js e mesh-protocol.js para _shared com 0 DRIFT nas 3 extensoes do Trio.'
- registro: registro-2026-11-08-saneamento-code-review-triage
  caminhos:
  - scripts/ops/extension_audit.py
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 2A: sync-bus.py e extension_audit.py unificaram
    sota-bus.js e mesh-protocol.js para _shared com 0 DRIFT nas 3 extensoes do Trio.'
- registro: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: registro-2026-11-12-pool-multimodal-e-refactors-sonar
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: registro-2026-11-14-llama-cpp-b12387-router-9931
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
  caminhos:
  - data/engine_capabilities.json
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Capacidades e Schemas: entradas e contratos
    existentes preservados; adicionados matrix-free-equilibrium-solver, suporte typescript em rebel-pbs-adapter
    e schemas aditivos MatrixFreeEquilibrium*/PbsSubgamePayoffRequest.'
- registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Frontend: UniversalDocumentViewer.tsx modularizado
    (2956 -> 388 LOC) em 7 submodulos sob viewer/, preservando exports publicos, CodeMirrorPane dinamico,
    CSP/PDF e CWV verdes.'
- registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Frontend: UniversalDocumentViewer.tsx modularizado
    (2956 -> 388 LOC) em 7 submodulos sob viewer/, preservando exports publicos, CodeMirrorPane dinamico,
    CSP/PDF e CWV verdes.'
- registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
  caminhos:
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 Frontend: UniversalDocumentViewer.tsx modularizado
    (2956 -> 388 LOC) em 7 submodulos sob viewer/, preservando exports publicos, CodeMirrorPane dinamico,
    CSP/PDF e CWV verdes.'
- registro: validacao-2026-09-07-findings-do-astra-contra-o-codigo
  caminhos:
  - wasm-equity/lib.rs
  parecer: 'Revisado em 2026-12-06 (Fase 2A + Fase 3): Fase 3 WASM: exports existentes preservados; adicionados
    kernels aditivos OGDA/PDHG/CSR em wasm-equity/equilibrium.rs com rebuild 100415 B, cargo test 13/13
    e paridade TS/WASM < 1e-12.'
---

# Registro Consolidado -- Fase 2A (Trio Bus/Audit) e Fase 3 (OGDA/PDHG, PBS e UniversalDocumentViewer)

Este registro documenta as entregas medidas da Fase 2A e da Fase 3 e reconcilia todas as ancoras historicas atingidas pelos caminhos alterados neste commit.

## Resumo das Entregas

1. **Fase 2A (Scripts Trio):** Unificacao do barramento e protocolo de malha em scripts/ops/sync-bus.py e scripts/ops/extension_audit.py.
2. **Fase 3 (Pilar A -- Solvers Matrix-Free e Contrato PBS):** Kernels OGDA, PDHG denso e PDHG esparso CSR (wasm-equity/equilibrium.rs, wasm-equity/lib.rs), espelhos Zero-Any em TypeScript (matrixFreeEquilibrium.ts, pbsContract.ts) e Python (engine/matrix_free_equilibrium.py), schemas em core/game_theory_schemas.py e registro em data/engine_capabilities.json.
3. **Fase 3 (Pilar B -- Frontend Viewer):** Modularizacao de rontend/src/components/files/UniversalDocumentViewer.tsx (2956 -> 388 LOC) em 7 submodulos coesos mantendo exportacoes publicas e carregamento dinamico do editor.
