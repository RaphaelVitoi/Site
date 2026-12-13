---
id: design-2026-12-06-roadmap-reestruturacao-e-paradigmas-pmev
tipo: design
escopo: Site
ecossistema: nexus-sota
autor: Codex / Antigravity
criado_em: '2026-12-06T10:12:00-03:00'
atualizado_em: '2026-12-06T14:37:00-03:00'
classes: [interno, design, roadmap, pmev, arquitetura]
caminhos:
  - docs/designs/ROADMAP_REESTRUTURACAO_E_PARADIGMAS_PMEV.md
  - scripts/cli/nexus.py
  - worker/routines.py
  - worker/loop.py
  - memory/rag/__init__.py
  - scripts/ops/sync-bus.py
  - scripts/ops/extension_audit.py
  - ../extensions/_shared/sota-bus/sota-bus.js
  - ../extensions/_shared/sota-bus/mesh-protocol.js
  - wasm-equity/equilibrium.rs
  - frontend/src/lib/matrixFreeEquilibrium.ts
  - frontend/src/lib/pbsContract.ts
  - engine/matrix_free_equilibrium.py
  - frontend/src/components/files/UniversalDocumentViewer.tsx
  - engine/pmev_mfg_1d.py
  - engine/pmev_kkt_implicit.py
  - tests/test_pmev_mfg_1d.py
  - tests/test_pmev_kkt_implicit.py
  - engine/pmev_egraph.py
  - engine/pmev_operators.py
  - engine/bayesian_range.py
  - engine/solver_portfolio.py
  - tests/test_pmev_egraph.py
  - tests/test_bayesian_epistemic.py
  - tests/test_solver_portfolio.py
verificado:
  - "Fase 1 comitada em master (commit 2e743ebf) e enviada para origin/master"
  - "Onda 1A: scripts/cli/nexus.py modularizado (5035 -> 338 linhas) em 8 submodulos + 177 testes de regressao passando"
  - "Onda 1B: worker/routines.py L0_DET + worker/loop.py fast-path (cobertura combinada 52.82% -> 79.31%, 65 passed)"
  - "Onda 1C: data/lancedb compactado (2458.04 MB -> 47.71 MB, 22574 rows), pacote memory/rag/ criado e lancedb 0.42.1 / z3-solver 5.5.0.0 atualizados"
  - "Fase 2 / Onda 2A: sota-bus.js e mesh-protocol.js unificados em _shared e sincronizados com 0 DRIFT nas 3 extensoes do Trio via sync-bus.py e extension_audit.py"
  - "Fase 2 / Onda 2B: sota_router.py (1705 -> 159 LOC), sota_orchestrator.py (2634 -> 169 LOC) e sota_voice_nexus.py modularizados em subpacotes com fachadas compativeis"
  - "Fase 3: comitada em master (commit fe25a602); kernels matrix-free OGDA/PDHG/CSR em Rust/WASM (13 cargo tests, vitoi_equity_engine_bg.wasm 100415 B), espelhos TS/Python (< 1e-12) e UniversalDocumentViewer modularizado (2956 -> 388 LOC em 7 submodulos)"
  - "Fase 4: comitada em master (commit b6bbcf67); engine/pmev_mfg_1d.py (HJB+FPK 1D implicito upwind, erro massa < 1e-10) e engine/pmev_kkt_implicit.py (IFT + calibracao L-BFGS-B offline, erro < 1e-6)"
  - "Fase 5: engine/pmev_egraph.py (equality saturation e ponte pmev_operators.py), engine/bayesian_range.py (termo epistemico EFE) e engine/solver_portfolio.py (sondagem real + HiGHS LP crosscheck) implementados e verificados"
nao_verificado:
  - "Solvers externos opcionais (cvc5, Bitwuzla, Clarabel, OR-Tools, highspy standalone) ausentes no .venv local e marcados honestamente como indisponiveis pelo roteador"
  - "Calibracao empirica em dados reais MDA / historico Tier 0 permanece como tarefa operacional offline"
---

# Roadmap Integrado: Reestruturacao do Ecossistema & Paradigmas Disruptivos PMev

**Principio reitor (+ROI & YAGNI):** Evoluir o ecossistema em ondas verificaveis. Cada paradigma matematico disruptivo so entra na fase onde resolve um gargalo medido e substitui complexidade real por uma formulacao menor, mais rapida ou verificavel.

---

## Fase 1 — Nucleo CLI, Worker Deterministico e Memoria Vetorial (CONCLUIDA: `2e743ebf`)

- **Onda 1A (CLI & Gates):** `scripts/cli/nexus.py` modularizado de `5.035` para `338` linhas em 8 submodulos sob `scripts/cli/commands/`; `do.ps1` harmonizado; 6 suites de regressao (`test_guard_memoria.py`, `test_vram_vulkan.py`, `test_cli_nexus_sonar.py`, `test_record_index.py`, `test_suite_isolada.py`, `test_quality_gate_contract.py`) corrigidas (`177 passed`).
- **Onda 1B (Worker Fast-Path):** Extracao de `worker/routines.py` (`L0_DET`), otimizacao fast-path em `worker/loop.py` e enxugamento de `worker/task_executor.py`; cobertura combinada elevada de `52.82%` para `79.31%` (`65 passed`).
- **Onda 1C (RAG & Dependencias):** Compactacao de `data/lancedb` (`2458.04 MB` / `20564` versoes -> `47.71 MB` / `1` versao, `22574` linhas preservadas); criacao do pacote modular `memory/rag/`; `chromadb` isolado como extra opcional `legacy-chroma`; `memory/notepad_memory.py` congelado; upgrades aplicados (`lancedb 0.42.1`, `z3-solver 5.5.0.0`, `types-psutil 7.2.2.20261206`, `types-PyYAML 6.0.12.20261206`).

---

## Fase 2 — Trio & Malha de Extensoes Chrome (`extensions/`) (CONCLUIDA)

### Onda 2A — SSOT de Barramento e Auditoria de Malha (CONCLUIDA)

- Promover para `_shared/sota-bus/sota-bus.js` as adicoes de protocolo ja validadas no cockpit (`EXA_SEARCH`, `GROUNDED_SEARCH`, `IMAGE_GENERATE`, parametro `'mod'` em `VOICE_TTS`) e `safeWebMcpCall` em `_shared/sota-bus/mesh-protocol.js`.
- Sincronizar `sota-chrome-cockpit`, `tab-autocomplete-nano` e `promptive-sentry-1.1.20` para `0 DRIFT` nos dois arquivos compartilhados (`sync-bus.py --check` + `extension_audit.py`).

### Onda 2B — Modularizacao do Backend Cockpit & Hardening SSOT (CONCLUIDA)

- Fatiar os tres monolitos de `sota-chrome-cockpit/python-backend/` em subpacotes com fachadas retrocompativeis (`sota_router_mod/`, `sota_orchestrator_mod/`, `sota_voice_nexus_mod/`), preservando contratos HTTP/WebSocket e cobertura de testes.
- Decisao YAGNI/+ROI: manter `promptive-sentry-1.1.20` (`net-core.js` / `sentryMemory.js`) como content scripts classicos sem bundler, sincronizados apenas via `_shared/sota-bus`.

---

## Fase 3 — Frontend, Engine Matrix-Free WASM (`OGDA/PDHG`) e Contrato `PBS` (CONCLUIDA)

- **Modularizacao Frontend:** Consolidar componentes React/Next.js, hooks e stores garantindo CWV verdes (`cwv_gate.ps1`) e zero regressao de bundle.
- **Paradigma 5 — Solvers Matrix-Free & Last-Iterate (`OGDA` / `PDHG`) em Rust/WASM:**
  - *Problema alvo:* Gargalo de memoria de CFR tradicional (armazenamento de medias historicas extensas) e fatoracoes $O(n^3)$ no browser.
  - *Intervencao:* Implementar nucleos esparsos $O(\text{nnz})$ em Rust/WASM com Gradiente Otimista (`OGDA`) e Primal-Dual Hybrid Gradient (`PDHG`) de convergencia no ultimo iterado, mantidos leves sem runtime pesado no cliente.
- **Paradigma 6 — Contrato `PBS` (Public Belief States) para Busca Rasa:**
  - *Problema alvo:* Explosao de blueprints estaticos em subgames com informacao oculta.
  - *Intervencao:* Definir o contrato tipado de `PBS` (crenca publica sobre ranges + ponteiros de subgame) preparado para `test-time search` em profundidade rasa.
  - *Guardrail YAGNI:* Nao embarcar runtimes neurais pesados (`Burn`/modelos grandes em ONNX) no navegador antes de provar ganho de latencia P95 e orcamento de bundle.

---

## Fase 4 — PMev v2: Mean-Field Games 1D (`MFG`) e Diferenciacao Implicita Offline (`KKT`) (CONCLUIDA)

- **Paradigma 3 — Mean-Field Games (`MFG`) 1D (`HJB + Fokker-Planck`):**
  - *Problema alvo:* Intratabilidade combinatorial $O(N!)$ de Malmuth-Harville / ICM classico em torneios com dezenas/centenas de jogadores e transicoes continuas de stack.
  - *Intervencao:* Aproximar a dinamica macro de torneio por densidade continua de stacks $\mu_t(s)$ via sistema acoplado 1D Hamilton-Jacobi-Bellman (valor marginal por stack) + Fokker-Planck (evolucao da distribuicao), calibrado em grade numerica enxuta.
- **Paradigma 2 — Diferenciacao Implicita Offline sobre Equilibrio (`KKT`):**
  - *Problema alvo:* Ajuste empirico manual dos parametros $\theta$ da funcao de utilidade e premio de risco PMev.
  - *Intervencao:* Usar derivacao implicita das condicoes KKT ($\partial \pi^* / \partial \theta = -(\partial F / \partial \pi)^{-1} (\partial F / \partial \theta)$) em pipeline **offline** (batch contra bases MDA/Monte Carlo) para otimizar $\theta$ sem acoplar autodiff pesado ao caminho critico online.
  - *Guardrail YAGNI:* Comecar com KKT implicito em lote (JAX/SciPy/Clarabel) antes de considerar compilacao customizada LLVM/Enzyme.

---

## Fase 5 — PMev v3 Seletivo: E-Graphs (`egg`), Termo Epistemico e Portfolio de Solvers (CONCLUIDA)

- **Paradigma 1 — Equality Saturation (`egg`) em `pmev_operators.py`:**
  - *Problema alvo:* Sensibilidade de simplificadores sequenciais e explosao de subexpressoes antes da compilacao/avaliacao matematica.
  - *Intervencao cirurgica:* Empregar `egg` (Rust) de forma estritamente encapsulada para reduzir expressoes de operadores PMev (`pmev_operators.py`) para a forma de menor custo computacional antes de emitir kernels vetorizados/WASM.
  - *Guardrail YAGNI:* Nao introduzir motor `egglog`/Datalog global nos loops de agentes enquanto o fluxo deterministico `L0_DET` e validacoes tipadas resolverem.
- **Paradigma 4 — Inferencia Ativa (Termo Epistemico Explicito em `bayesian_range.py`):**
  - *Problema alvo:* Valoracao puramente miope de EV instantaneo sem capturar valor informacional de acoes exploratorias em sequencias multi-street.
  - *Intervencao cirurgica:* Adicionar termo explicito de ganho de informacao / reducao de entropia (parcela epistemica da Energia Livre Esperada $G$) diretamente sobre `bayesian_range.py`, evitando reescrever toda a infraestrutura de agentes em grafos de fatores completos.
- **Arquitetura de Portfolio de Solvers por Classe de Problema (Complementar):**
  - *SMT/Verificacao Formal:* Portfolio paralelo leve quando necessario entre `z3-solver` (ja atualizado `5.5.0.0`), `cvc5` e `Bitwuzla`.
  - *Otimizacao Numerica / Discreta:* Especializacao via `HiGHS` (LP/MIP/QP), `Clarabel` (conica/QP em Rust) e `OR-Tools CP-SAT` apenas nas frentes com benchmark comprovado.
  - *Analitica Colunar/Vetorial:* Interoperabilidade Arrow zero-copy entre `LanceDB 0.42.1`, `DuckDB 2.0.1+` e `Polars 2.2.0+`.

---

## Fase 6 — Integracao Empirica Solvers <-> Hipoteses H1–H12 & Estratificacao por Regimes HM2 (CONCLUIDA)

- **Feeder Empirico Ortogonal (`engine/pmev_empirical_feeder.py`):** Varredura vetorizada em C++ via `DuckDB` sobre **100% dos torneios NLHE elegiveis** no corpus HM2 (`18.476` torneios distintos -> `9.163` nao-NLHE excluidos -> `9.313` NLHE elegiveis -> `9.268` com finish -> `1.995.047` maos escaneadas -> `1.114.201` maos pareadas), estratificada em `speed_bucket` x `format_bucket` x `field_bucket` com split temporal estrito 70/30 por `tournament_id` e garantia Zero-PII (`digest_amostra: d55f93da69c8e4e6387ee821d8b86c1f81ad4a4805eb856752205a6a1feda2b5`).
- **Ponte Cientifica Solvers <-> Hipoteses (`engine/pmev_hypothesis_solver_bridge.py` + `scripts/validation/executar_evidencia_pmev.py`):** Confronto reproduzivel de todos os solvers das Fases 3–5 (`pmev_mfg_1d`, `pmev_kkt_implicit`, `matrix_free_equilibrium`, `solver_portfolio` HiGHS, `bayesian_range`, `pmev_egraph`, `pmev_operators`, `pmev_falsification`, `pmev_late_registration`, `pmev_h8_drift`, `z3-solver`) com regressao logistica L2-regularizada OOS real para `H1-HM2` (alvo livre de bounty em PKO) e `H12` (`k=3` vs `k=6`), gerando `data/pmev_evidence_bundle.v1.json` (`bundle_sha256: 0e64737125d343163fe08e2deccb1a694baf67e2ca13a98e8091d14e2bdd3d22`, corrida limpa em `35.5s`) com sincronizacao SSOT para `data/pmev_hypotheses.json` e `ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md`.
- **Vereditos Medidos em Dados Reais (sem fabricacao):**
  - `Corroboradas`: `H5`, `H6`, `H7`, `H9` (com prova formal `z3` UNSAT de nao-conservacao em utilidade + conservacao exata em fichas).
  - `Parciais por Regime`: `H1` (`turbo|vanilla_freezeout` corroborada `-0.000965` e canal canonico non-WTA `-0.047287`, `hyper_turbo|vanilla_freezeout` falsificada `+0.000988`; 1 corroborada, 1 falsificada e 14 inconclusivas em 16 celulas HM2; controle negativo `spin_wta` aprovado com `erro2_premio=0.0` e `structural_collapse_wta` no HM2), `H3` (erosao temporal em `t-3`), `H10` (pacto silencioso em FT).
  - `Falsificadas Honestamente`: `H4` (defesa empirica no river excede `MDF_linear` em 7 celulas `SPR <= 1.5`), `H8` (recorte Aula 1.2 + canais HM2 sem queda monotona de sizings >= 50%), `H12` (em torneios HM2 nao-WTA `n_train=6.431`, `n_test=2.761`, a expansao `PMev-F` `k=6` superou a penalidade BIC: `delta_bic = -38.8555`, `log_likelihood_gain = 62.6256 > complexity_penalty = 23.77`).
  - `Sem Evidencia Externa (Intactas)`: `H2` (residuo Kim 2025) e `H11` (estudo cego controlado com pros).
- **Consumidores de Runtime e UI Publica:** Endpoints REST `GET /api/v1/pmev/evidence` e `POST /api/v1/pmev/falsify` em `api/v1/handlers_pmev_frontier.py` (removendo os selos legados de motor sem consumidor em `pmev_hypotheses.py`, `pmev_falsification.py` e `pmev_late_registration.py`), contrato tipado `frontend/src/lib/pmevEvidenceContract.ts` e secao V ao vivo em `/benchmark-pmev`.
