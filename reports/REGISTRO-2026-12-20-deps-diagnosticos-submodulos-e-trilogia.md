---
id: registro-2026-12-20-deps-diagnosticos-submodulos-e-trilogia
tipo: registro
escopo: Bump rimraf/vega-embed, saneamento Pyrefly/Pyright/SonarLint/markdownlint, leitura dinamica de .gitmodules em suite_verde.py e HEAD composto em hook_trilogy_post_compact.py
ecossistema: ambos
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T18:43:00-03:00'
atualizado_em: '2026-12-20T18:43:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- package.json
- package-lock.json
- engine/solver_portfolio.py
- patch/patch_otimizacao_homeostase_ecossistema_2026_12_19.md
- scripts/ops/fleuma_pulse.py
- scripts/ops/record_gate.py
- scripts/ops/ciclo_obsolescencia.py
- scripts/ops/suite_verde.py
- tests/test_ciclo_obsolescencia.py
- tests/test_suite_verde.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: eed8ceb1bd3403c2c1309fffdb0ea485294456da
  session_id: d302c219-f583-464a-aaa8-6cc4d5623042
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-20'
verificado:
- 'npm install: rimraf 6.1.6 e vega-embed 8.0.0 instalados (0 vulnerabilidades reportadas)'
- 'npm run typecheck e eslint src --max-warnings=0: exit 0'
- 'markdownlint patch/patch_otimizacao_homeostase_ecossistema_2026_12_19.md: exit 0'
- 'ruff check e ruff format --check nos 7 arquivos Python alterados no Site: All checks passed'
- 'pyright nos 5 modulos alterados (solver_portfolio, ciclo_obsolescencia, record_gate, suite_verde, fleuma_pulse): 0 errors, 0 warnings'
- 'pytest direcionado no Site: 154 passed (0 erros, 0 warnings) + revalidacao pos-ajuste de tipo: 70 passed'
- 'Root ../scripts/ops/hook_trilogy_post_compact.py: HEAD composto raiz@<sha>+site@<sha> e --repo-cwd (22 passed, ruff ok)'
nao_verificado:
- 'frontend/.test-types/src/components/analytics/ErrorBoundary.d.ts (pre-existente e gitignored) ainda falha se eslint . for rodado sem ignorar .test-types'
- 'Warning pre-existente em engine/pmev_hypothesis_solver_bridge.py:1046 (z3 unused import)'
- 'Sondas futuras de latencia de cauda do canario MCP (playwright/chrome-devtools/exa) e fiacao automatica de --fase no hook PostCompact fora do versionado'
pendencias: []
pendencias_resolvidas: []
revisoes_de_ancora:
- registros:
  - design-2026-12-06-roadmap-reestruturacao-e-paradigmas-pmev
  - registro-2026-12-12-laya-060-migracao-e-saneamento-lint
  - registro-2026-12-15-solvers-reconciliacao
  - registro-2026-12-16-integracao-total-dois-repositorios
  caminhos:
  - engine/solver_portfolio.py
  parecer: 'Imports dinamicos importlib.import_module para clarabel e scipy.sparse, narrowing explicito em _resolve_lp_bounds e remocao de bool()/int() redundantes preservam integralmente o comportamento numerico (paridade validada em test_solver_backends_parity.py) e zeram erros Pyrefly/Pyright sem supressores.'
- registro: registro-2026-12-20-ciclo-obsolescencia-lapide-e-reclassificacao
  caminhos:
  - scripts/ops/ciclo_obsolescencia.py
  - scripts/ops/record_gate.py
  - tests/test_ciclo_obsolescencia.py
  parecer: 'Extracao de helpers puros para reduzir complexidade cognitiva (S3776), validacao de --hoje (S3516), anotacao Mapping covariante em record_gate.py e igualdade inteira em test_ciclo_obsolescencia.py (7/7 passed) preservam integralmente o contrato do ciclo de obsolescencia e lapide.'
- registros:
  - handoff-2026-12-17-fleuma-casa-nod-e-pulso
  - handoff-2026-12-18-fleuma-pulso-real-e-cascata
  - registro-2026-12-17-fleuma-casa-nod-e-pulso
  - registro-2026-12-19-pulso-fleuma-smoke
  caminhos:
  - scripts/ops/fleuma_pulse.py
  parecer: 'Substituicao de Iterator[None] por Generator[None] em _stdio_utf8() corrige aviso depreciado do Pyrefly sem alterar comportamento em runtime.'
- registros:
  - auditoria-2026-09-29-elo-de-autonomia-entre-politica-e-runtime
  - handoff-2026-09-17-interceptacao-da-reincidencia-e-uniao-da-evidencia
  - registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
  - registro-2026-09-01-resolucao-de-skill-e-referencia-por-ponto-de-partida
  - registro-2026-09-08-alternancia-de-extensoes-no-portao-de-registro
  - registro-2026-09-13-g2-so-bloqueia-registro-vigente
  - registro-2026-09-13-portoes-enxutos-e-horizontais
  - registro-2026-09-17-uniao-da-evidencia-aula12-com-o-motor-bayesiano
  - registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
  - registro-2026-11-07-otimizacao-ux-portao-registro-e-congelamento-medicoes
  - registro-2026-11-13-avisos-do-portao-e-saude-da-malha
  - registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  - registro-2026-12-20-helium-record-gate-deps-cwv-verde
  - registro-2026-12-20-vetorizacao-citacoes-remocao-record-gate
  - taxonomia-canonica-de-documentacao-e-relatorios
  - validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
  caminhos:
  - scripts/ops/record_gate.py
  parecer: 'Anotacao Mapping[str, str | None] | None em _resolver_textos_lote e referencias_mortas_em_lote e extracao de helpers puros (S3776) preservam a semantica exata das regras G1-G6b e foram validados por test_record_index.py.'
- registros:
  - registro-2026-09-19-refatoracao-sonar-python-e-icm
  - registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint
  caminhos:
  - scripts/ops/record_gate.py
  - scripts/ops/suite_verde.py
  parecer: 'Refatoracoes puras de complexidade cognitiva e leitura dinamica de .gitmodules em submodulo_sujo() preservam os contratos de portao e cache.'
- registros:
  - auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  - registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
  - registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
  caminhos:
  - scripts/ops/record_gate.py
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Endurecimento de submodulo_sujo() para ler todos os path de .gitmodules (incluindo core/vendor/eigen), correcao S6659 e extracao em _aplicar_workers_cmd preservam integralmente a politica de cache e sao cobertos por novo teste de regressao.'
- registros:
  - handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade
  - registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
  - registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  - registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  - registro-2026-11-17-suite-verde-loadfile-contra-flake-write-tree
  - registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  - registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  - registro-2026-12-09-pos-handoff-sonar-calibracao
  - registro-2026-12-09-suite-verde-gitcommon
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Leitura dinamica de .gitmodules via _caminhos_submodulos() fecha o ponto cego de core/vendor/eigen sem alterar a chave de arvore nem o protocolo de failover de workers.'
- registros:
  - agent-calibration-daily-2026-12-02
  - handoff-2026-09-23-ci-ram-e-rustfmt-staged
  - handoff-2026-09-23-nucleo-mcp-curadoria-codex
  - registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo
  - registro-2026-09-25-fechamento-pendencia-ci-ram
  - registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  - registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Ampliacao da deteccao de submodulos sujos para cobrir todos os paths declarados em .gitmodules com teste especifico para core/vendor/eigen; comportamento existente preservado.'
- registros:
  - registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills
  - registro-2026-12-20-isolamento-venv-hooks-husky
  caminhos:
  - tests/test_suite_verde.py
  parecer: 'Novo teste test_submodulo_eigen_sujo_nao_pode_passar_por_arvore_limpa cobre core/vendor/eigen sem alterar testes de isolamento de venv.'
---

# Registro — Deps, Diagnósticos Estáticos, Submódulos e Trilogia Composta

## Resumo

1. **Dependências npm (`Site`):** `rimraf` `6.1.5` -> `6.1.6` e `vega-embed` `^7.5.0` -> `^8.0.0` (`npm install`, 0 vulnerabilidades).
2. **Saneamento estático zero-supressores (`Site`):**
   - `engine/solver_portfolio.py`: `importlib.import_module` para `clarabel` e `scipy.sparse`, narrowing limpo em `_resolve_lp_bounds`, `val_a`/`val_c: Any` no caminho `z3`, remoção de `bool()`/`int()` redundantes.
   - `patch/patch_otimizacao_homeostase_ecossistema_2026_12_19.md`: correções `MD031` e `MD032`.
   - `scripts/ops/fleuma_pulse.py`: `Iterator[None]` -> `Generator[None]` em `_stdio_utf8()`.
   - `scripts/ops/record_gate.py`: `Mapping[str, str | None] | None` covariante e helpers puros para reduzir complexidade cognitiva (`S3776`).
   - `scripts/ops/ciclo_obsolescencia.py`: helpers puros (`S3776`) e tratamento de `--hoje` inválido (`S3516`).
   - `scripts/ops/suite_verde.py` + `tests/test_suite_verde.py`: `_caminhos_submodulos()` lendo `.gitmodules` (cobrindo `core/vendor/eigen` além de `skills/*`), `S6659`, `_passo_flag_paralelismo` (`S3776`) e teste de regressão.
   - `tests/test_ciclo_obsolescencia.py`: `assert co.RETENCAO_OBSOLETO_DIAS == 7` (remove conflito entre `SIM300` e `S3415` e import não usado de `pytest`).
3. **Checkpoint composto (`raiz`):** `../scripts/ops/hook_trilogy_post_compact.py` agora registra `raiz@<sha>+site@<sha>` por padrão e aceita `--repo-cwd` para isolar um repositório único (com testes em `../tests/test_hook_trilogy_post_compact.py`).
