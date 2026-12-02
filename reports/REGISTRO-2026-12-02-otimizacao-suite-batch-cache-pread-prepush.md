---
id: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
tipo: registro
escopo: Site
autor: Gemini 4 Hydrogen
criado_em: '2026-12-02'
commit: pending
classes:
- interno
caminhos:
- .husky/pre-commit
- .husky/pre-push
- scripts/ops/record_gate.py
- scripts/ops/record_index.py
- scripts/ops/suite_verde.py
- tests/conftest.py
- tests/test_hook_commit_msg.py
- tests/test_record_index.py
- tests/test_suite_verde.py
revisoes_de_ancora:
- registro: agent-calibration-daily-2026-12-02
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  caminhos:
  - .husky/pre-push
  - scripts/ops/record_gate.py
  - scripts/ops/suite_verde.py
  - tests/test_record_index.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: auditoria-2026-09-29-elo-de-autonomia-entre-politica-e-runtime
  caminhos:
  - scripts/ops/record_gate.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: handoff-2026-09-17-interceptacao-da-reincidencia-e-uniao-da-evidencia
  caminhos:
  - scripts/ops/record_gate.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: handoff-2026-09-22-integracao-system1-llm-dashboard
  caminhos:
  - tests/test_record_index.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: handoff-2026-09-23-nucleo-mcp-curadoria-codex
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
  caminhos:
  - tests/test_hook_commit_msg.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
  caminhos:
  - scripts/ops/record_gate.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-01-cobertura-nao-executada-declarada
  caminhos:
  - tests/conftest.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-01-resolucao-de-skill-e-referencia-por-ponto-de-partida
  caminhos:
  - scripts/ops/record_gate.py
  - scripts/ops/record_index.py
  - tests/test_record_index.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-05-fechamento-do-ciclo-de-calibracao
  caminhos:
  - tests/test_record_index.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-08-alternancia-de-extensoes-no-portao-de-registro
  caminhos:
  - scripts/ops/record_gate.py
  - tests/test_record_index.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-08-ruff-format-e-o-ci-vermelho
  caminhos:
  - tests/test_record_index.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-12-a-identidade-do-antigravity-e-o-catalogo-que-faltava
  caminhos:
  - tests/test_hook_commit_msg.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
  caminhos:
  - .husky/pre-push
  - scripts/ops/record_gate.py
  - scripts/ops/suite_verde.py
  - tests/test_record_index.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-13-g2-so-bloqueia-registro-vigente
  caminhos:
  - scripts/ops/record_gate.py
  - scripts/ops/record_index.py
  - tests/test_record_index.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-13-portoes-enxutos-e-horizontais
  caminhos:
  - .husky/pre-push
  - scripts/ops/record_gate.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - tests/test_hook_commit_msg.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills
  caminhos:
  - tests/test_record_index.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-17-uniao-da-evidencia-aula12-com-o-motor-bayesiano
  caminhos:
  - scripts/ops/record_gate.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
  caminhos:
  - tests/conftest.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
  caminhos:
  - scripts/ops/record_gate.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
  caminhos:
  - scripts/ops/record_gate.py
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo
  caminhos:
  - .husky/pre-push
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-09-25-fechamento-pendencia-ci-ram
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-10-05-regua-de-tier-efetivo-no-catalogo-de-identidade
  caminhos:
  - tests/test_hook_commit_msg.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - .husky/pre-commit
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  caminhos:
  - scripts/ops/record_index.py
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  caminhos:
  - .husky/pre-commit
  - .husky/pre-push
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-10-20-saneamento-quality-gate-ascii-e-reconciliacao-de-ancoras
  caminhos:
  - tests/test_hook_commit_msg.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - .husky/pre-commit
  - .husky/pre-push
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-01-saneamento-ascii-e-higiene-testes-timesfm
  caminhos:
  - tests/conftest.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
  caminhos:
  - .husky/pre-commit
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - tests/test_hook_commit_msg.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-07-otimizacao-ux-portao-registro-e-congelamento-medicoes
  caminhos:
  - scripts/ops/record_gate.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-11-powershell-77-preview-e-perfil-fundido
  caminhos:
  - .husky/pre-commit
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-12-governanca-identidades-e-assinaturas
  caminhos:
  - tests/test_hook_commit_msg.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-12-review-sweeps-endurecimento-sota
  caminhos:
  - tests/test_hook_commit_msg.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-13-avisos-do-portao-e-saude-da-malha
  caminhos:
  - scripts/ops/record_gate.py
  - tests/test_record_index.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - scripts/ops/record_gate.py
  - scripts/ops/record_index.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-17-suite-verde-loadfile-contra-flake-write-tree
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
  caminhos:
  - scripts/ops/record_index.py
  - scripts/ops/suite_verde.py
  - tests/test_hook_commit_msg.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-24-ci-verde-e-otimizacao-suites
  caminhos:
  - .husky/pre-commit
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  caminhos:
  - scripts/ops/suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
  caminhos:
  - tests/test_record_index.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
  caminhos:
  - scripts/ops/suite_verde.py
  - tests/test_suite_verde.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: taxonomia-canonica-de-documentacao-e-relatorios
  caminhos:
  - scripts/ops/record_gate.py
  - scripts/ops/record_index.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: validacao-2026-09-12-a-grade-que-nao-cabia-e-o-aviso-que-virou-bloqueio
  caminhos:
  - tests/test_hook_commit_msg.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
- registro: validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
  caminhos:
  - scripts/ops/record_gate.py
  - tests/test_hook_commit_msg.py
  - tests/test_record_index.py
  parecer: 'Mantido vigente: otimizacao de batching/cache/isomorfismo em record_gate e record_index, isolamento
    GIT_INDEX_FILE em test_hook_commit_msg, guarda safetensors backend=pread no Windows xdist, bucketing lock-core/outliers
    e pre-push enxuto via check-head preservam intactos os contratos ancorados.'
verificado:
- 'ruff format --check, ruff check e pyright: 0 erros nos 7 arquivos Python alterados'
- 'sh -n .husky/pre-commit .husky/pre-push: saida 0'
- 'pytest tests/test_record_index.py: 54 passed em 43.37s (0 erros, 0 warnings; setup construir 9.78s)'
- 'pytest -n 6 --dist loadfile tests/test_suite_verde.py tests/test_hook_commit_msg.py: 0 erros, 0 warnings'
- 'scripts/ops/suite_verde.py outliers: 110.0s, 0 erros, 0 warnings'
- 'scripts/ops/suite_verde.py ensure (SOTA_SUITE_WORKERS=4, --cov, --dist loadfile): 241.49s (4m01s), Total de Erros
  0, Total de Warnings 0, Nao Executados 0, cobertura 68.43%, arvore 43b6eec2'
nao_verificado:
- Record-AgentCalibration.ps1 nao executado (ciclo de calibracao segue em 2/3 sessoes)
- Modernizacao dos labels historicos (Claude Opus 5 / Gemini 3.8 Flash) em tests/test_hook_commit_msg.py adiada
  fora de escopo
---

# Registro — Otimizacao da Suite (Batch, Cache, Isomorfismo, Pread) & Pre-Push Essencial

## Resumo Executivo

- **Batching, cache e isomorfismo em `scripts/ops/record_gate.py` e `scripts/ops/record_index.py`:** substitui milhares de spawns `git.exe` por `git cat-file --batch`, `git check-ignore -z --stdin`, `git rev-list HEAD` + `git rev-list --all` com memoizacao, cache por classe de equivalencia `(limpo, dir)` e fixtures `scope="module"` em `tests/test_record_index.py` (`~450s+ -> 43.37s`).
- **Isolamento lock-free em `tests/test_hook_commit_msg.py`:** cada teste copia o indice git via `GIT_INDEX_FILE` em `tmp_path`, eliminando corridas em `.git/index.lock`.
- **Guarda Windows xdist para `safetensors` em `tests/conftest.py`:** aplica `backend="pread"` sob `PYTEST_XDIST_WORKER` no Windows para evitar `access violation` de `mmap` em `torch.storage`.
- **Bucketing e pre-push essencial em `scripts/ops/suite_verde.py`, `.husky/pre-commit` e `.husky/pre-push`:** adiciona `lock-core`, `outliers`, `buckets` e `check-head` (<0,35s), concentrando as verificacoes integrais no `pre-commit` com cobertura total (`241.49s`, `68.43%`).
- **Higiene de lint/tipagem:** corrige `Pyrefly unsupported-operation` em `scripts/ops/suite_verde.py` e `SonarLint S1192`/`S3776` em `scripts/ops/record_gate.py`.
