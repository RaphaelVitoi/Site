---
id: registro-2026-12-18-fleuma-pulso-real-e-cascata
tipo: registro
escopo:
  "Site -- primeiro pulso real da Equipe Fleuma pelo bot Phlegma no Nod:
  hardening da cascata LLM (thinking local e nivel Gemini), allowlist de prova
  no CLI, setup idempotente do bot e elevacao de dependencias"
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-18T06:45:00-03:00"
classes:
  - interno
  - medido
verificado:
  - "39 passed em tests/test_fleuma_pulse.py, tests/test_fleuma_bridge.py,
    tests/test_fleuma_nod_setup.py e tests/test_unified_key_pool_and_client.py;
    ruff check e ruff format --check limpos nos 6 arquivos Python tocados"
  - "pulso real SUCESSO via ponte (CLI allowlist): 28301.5 ms, 1 arquivo, seis
    nos, prova pytest exit 0, rolled_back false"
  - "pulso real SUCESSO via ponte (setup do bot): 21308.2 ms, 1 arquivo, seis
    nos, prova 11 passed, rolled_back false"
  - "bot Phlegma no Nod: ensure_phlegma_bot convergiu ao vivo -- check PENDENTE,
    apply APLICADO, check pos-apply CONVERGIDO"
  - "bot Phlegma executou pulsos reais pelo MCP fleuma-bridge e entregou handoff
    automatico em todos os turnos, escalando sem repetir o pulso quando o
    veredito foi FALHOU"
  - "medido no prompt real de Scintilla (12,5k chars): qwen3.5:4b com think
    desligado 13,7-14,3 s; com o default devolveu content vazio (thinking_len
    227); gemini-3.5-flash-lite 3,5-6,4 s; gemini-3.8-flash rejeita minimal
    (HTTP 400) e estourou 25 s no default e no low"
nao_verificado:
  - "nenhum pulso disparado pelo bot terminou SUCESSO: as tentativas pelo Nod
    falharam por timeout do tier local (15 s), HTTP 503 do Gemini ou truncamento
    de JSON do Cauter; os dois SUCESSO acima rodaram pela mesma ponte via
    condutor"
  - CI remoto apos o push nao foi observado nesta sessao; push sera verificado
    por igualdade HEAD local == origin
  - "suite integral do Site: selada pelo pre-commit (suite_verde.py); a medicao
    focada desta sessao foi 39 passed"
  - avaliacao de impacto de sessao nao foi recalculada (skill arquivada em
    archive/nexus_v8)
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.15.3
  so: Windows
  interpretador: .venv/Scripts/python.exe 3.15.3
  pytest: 9.2.0
  harness: OpenCode
  modelo: tinsel-alpha-free
  suite_medida: Site/tests focados (39 passed)
  medido_em: "2026-12-18T06:45:00-03:00"
revisoes_de_ancora:
- registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: handoff-2026-12-07-tinsel-nascimento-soul-blindagens
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: handoff-2026-12-09-biblioteca-formato
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  - uv.lock
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca); elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: handoff-2026-12-17-fleuma-casa-nod-e-pulso
  caminhos:
  - llm/client.py
  - scripts/ops/fleuma_nod_setup.py
  - scripts/ops/fleuma_pulse.py
  - tests/test_fleuma_bridge.py
  - tests/test_fleuma_nod_setup.py
  - tests/test_unified_key_pool_and_client.py
  parecer: 'Revisao 2026-12-18: hardening da cascata LLM (think local desligado, teto de 6 s, thinkingLevel low) preservando interfaces; allowlist de prova aplicada no CLI do pulso, com teste de regressao; setup idempotente do bot Phlegma no Nod, com testes. O conteudo historico do registro segue valido no restante.'
- registro: plan-dependency-boundary-reconciliation-2026-09-01
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-09-09-remediacao-dependabot-httpx2
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-04-remediacao-dependabot-pypdf
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-10-google-genai-3-1-0
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-17-elevacao-deps-google-genai-openai
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-17-fase-3-backend-estrutural-sota
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-06-fase1-modularizacao-e-deps
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-07-auditoria-quinzenal-integral
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-07-cosmovisao-agregacao-tinsel
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-07-identidade-tinsel-alpha-free
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-07-sonarlint-12achados-deps
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-coerencia-pmev
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-criterio-skill-metacognicao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-cwv-watchdog-curas
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-equipe-virtus-operacao-espelho
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-goldfish-biblioteca
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-google-genai-3-8-0
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-handoff-canonico
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-impacto-avancado
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-impacto-pos-handoff
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-padrao-radar-abas
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-painel-ponte
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-refinamento-pmev
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-reforco-calibrado
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-review-findings-avaliador
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-ritual-2330-aeris
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-skill-fractal-delegation
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-snapshot-saude-e-paralelismo
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-08-sonar-a11y-deps
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - uv.lock
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca); elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-09-python3153-sonar-automacoes
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - uv.lock
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca); elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-10-deps-hypothesis-tenacity
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-11-deps-bumps-guard-cp315
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-12-openai-3-68-0
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-12-reconciliacao-ancoras-agent-memory
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-12-reconciliacao-render-vegalite
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-13-sonarlint-deps-e-reconciliacao-ancoras
  caminhos:
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  - uv.lock
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca); elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-15-bumps2-reconciliacao
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-15-deps-md032-reconciliacao
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-15-equipe-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-15-feeder-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-15-formato-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-15-harness-ancoras-tinsel
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-15-links-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-15-memtrend-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-15-runbook-executado-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-15-s01-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-15-sintese-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-15-solvers-reconciliacao
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - uv.lock
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca); elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-16-auditoria-integral-quinzenal
  caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  parecer: 'Revisao 2026-12-18: consolidacao da memoria do condutor (poda de log, sem mudanca de decisao de governanca). O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-16-integracao-total-dois-repositorios
  caminhos:
  - llm/client.py
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato; hardening da cascata LLM (think local desligado, teto de 6 s, thinkingLevel low) preservando interfaces. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-16-reconciliacao-ancoras-fleuma
  caminhos:
  - llm/client.py
  - tests/test_unified_key_pool_and_client.py
  parecer: 'Revisao 2026-12-18: hardening da cascata LLM (think local desligado, teto de 6 s, thinkingLevel low) preservando interfaces. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-17-elevacao-insumo-consumo-e-reconciliacao
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-17-fleuma-casa-nod-e-pulso
  caminhos:
  - llm/client.py
  - scripts/ops/fleuma_nod_setup.py
  - scripts/ops/fleuma_pulse.py
  - tests/test_fleuma_bridge.py
  - tests/test_fleuma_nod_setup.py
  - tests/test_unified_key_pool_and_client.py
  parecer: 'Revisao 2026-12-18: hardening da cascata LLM (think local desligado, teto de 6 s, thinkingLevel low) preservando interfaces; allowlist de prova aplicada no CLI do pulso, com teste de regressao; setup idempotente do bot Phlegma no Nod, com testes. O conteudo historico do registro segue valido no restante.'
- registro: registro-2026-12-17-retomada-fleuma-e-arbitragem-orca
  caminhos:
  - llm/client.py
  parecer: 'Revisao 2026-12-18: hardening da cascata LLM (think local desligado, teto de 6 s, thinkingLevel low) preservando interfaces. O conteudo historico do registro segue valido no restante.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - uv.lock
  parecer: 'Revisao 2026-12-18: elevacao de dependencias Python sem mudanca de contrato. O conteudo historico do registro segue valido no restante.'
---

# Registro -- pulso Fleuma real pelo Nod e hardening da cascata (2026-12-18)

## Objetivo

Fechar o ciclo casa/braco da Equipe Fleuma: o bot lider `Phlegma` no Nod dispara
um pulso real pela ponte MCP, recebe o devolutorio e entrega o handoff
automaticamente ao dono. No caminho, corrigir as causas de falha dos tiers de
LLM e deixar o setup da casa idempotente e testado.

## O que mudou

- `llm/client.py`: tier local passa a enviar `think: false` ao Ollama (o
  `qwen3.5` gastava o teto de tokens em raciocinio e devolvia `content` vazio) e
  ganha teto de 6 s dentro da cascata (`LOCAL_TIER_MAX_S`), para nao consumir o
  no inteiro e impedir a tentativa do Gemini. O Gemini 3.x passa a declarar
  `thinkingLevel: low` (`gemini-3.5-flash-lite` e `gemini-3.8-flash`), unico
  nivel explicito aceito pelos dois modelos.
- `scripts/ops/fleuma_pulse.py`: o CLI passa a validar `--proof-cmd` com
  `engine.fleuma_bridge.validate_proof_argv` usando o `--repo`, tratando
  `BridgePolicyError` como contrato invalido (exit 4). Antes, o CLI aceitava
  `bash -c` enquanto a ponte recusava -- bypass fechado com teste de regressao.
- `scripts/ops/fleuma_nod_setup.py`: nova `ensure_phlegma_bot` com constantes
  `PHLEGMA_JOB`/`PHLEGMA_INSTRUCTIONS`, incluida em `run_setup`; converge o bot
  existente por `PATCH /api/bots/:id` somente com job e instructions, sem tocar
  nome, avatar ou modelo, e reporta `ausente` quando o bot nao existe.
- Dependencias elevadas nesta sessao: `fastapi 0.168.3`, `ruff 0.17.8`,
  `openai 3.73.0`, `@typescript/native` -> `npm:typescript@^7.1.2`, `ws 8.23.3`,
  `markdownlint-cli2 0.25.0`; `tenacity` mantido em `>=9.1.4` porque
  `google-genai` exige `<9.2.0`.
- Memoria do condutor consolidada (`MEMORY.md` 1282 -> 1219 linhas; `NOTEPAD.md`
  382 -> 64 linhas), com backups `*.bak-20261218-pre-poda`.

## Protocolo de handoff do bot Phlegma

Ao final de todo pulso -- sucesso, fragil, falha ou demora -- o bot entrega ao
dono, sem que ele precise pedir:

1. `verdict` Tri-State: `SUCESSO` / `FRAGIL` / `FALHOU`;
2. `mudou`: arquivos efetivamente alterados;
3. `verificado`: o que a prova deterministica cobriu;
4. `nao verificado`: lacunas declaradas (fora do Target Lock, rollback, prova
   nao executada);
5. `resta`: o que segue aberto e para onde escalar;
6. `cinza_fertil`: aprendizado estrutural e arquivo sugerido;
7. `rolled_back`: se a incisao foi revertida.

Em `FRAGIL`/`FALHOU` o bot escala para a Equipe Orca (Azul) ou Tier 1 e nao
dispara um segundo pulso sem ordem.

## Evidencia medida

- Pulsos reais via ponte: `SUCESSO` em 28,3 s (CLI allowlist) e em 21,3 s (setup
  do bot), seis nos em ambos, prova verde e `rolled_back=false`.
- Bot no Nod: pulsos reais executados pelo MCP `fleuma-bridge`; handoff entregue
  em todos os turnos. As tentativas pelo bot retornaram `FALHOU` por
  disponibilidade da cascata (timeout local de 15 s; Gemini 503; JSON truncado
  do Cauter), nunca por violacao de contrato ou de Target Lock.
- Nod ao vivo: `fleuma_nod_setup.py --check` -> PENDENTE; `--apply` -> APLICADO;
  `--check` -> CONVERGIDO para conexao MCP, skill e bot.

## Limites

O caminho bot -> Nod -> gateway -> ponte esta provado ponta a ponta para
ferramenta e handoff; a incisao bem sucedida pelo bot ainda depende da
disponibilidade dos tiers e do modelo do bot (Nemotron free). Enquanto isso, o
condutor usa a mesma ponte com fast-fail local para fechar as incisoes.

## Arquivos

`llm/client.py`, `scripts/ops/fleuma_pulse.py`,
`scripts/ops/fleuma_nod_setup.py`, `tests/test_fleuma_bridge.py`,
`tests/test_fleuma_nod_setup.py`, `tests/test_unified_key_pool_and_client.py`,
`reports/REGISTRO-2026-12-18-fleuma-pulso-real-e-cascata.md`,
`reports/HANDOFF-2026-12-18-fleuma-pulso-real-e-cascata.md`.
