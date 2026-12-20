---
id: registro-2026-12-20-hardening-trilogia-submodulos-e-suite-verde
tipo: registro
escopo: "Refinamentos forenses (3/3): hook Trilogia com HEAD+TTL (raiz), desregistro de 3 submodulos arquivados + isencao por prefixo na lapide, e correcao de submodulo_sujo() para gitlink staged limpo"
ecossistema: site
autor: "Gemini 4 Neon <noreply@google.com>"
criado_em: 2026-12-20T17:51:00-03:00
atualizado_em: 2026-12-20T17:51:00-03:00
classes:
  - interno
  - governanca
  - autopoiese
config_medida:
  python: "3.15.3"
  sessao: "f4cfd115-d1be-4dc8-b270-b8cfc548ffff"
  site_base: "f30d2851"
  raiz_commit: "142bd03"
referencias_nao_resolviveis:
  - "scripts/ops/hook_trilogy_post_compact.py"
  - "tests/test_hook_trilogy_post_compact.py"
  - "data/trilogy_state.json"
verificado:
  - "raiz 142bd03: scripts/ops/hook_trilogy_post_compact.py vincula data/trilogy_state.json a git_head_sha e ttl_utc (padrao 8h) e invalida por ttl_expirado ou head_divergente; pytest raiz: 144 passed in 10.73s"
  - "Site: 3 submodulos arquivados no GitHub removidos de .gitmodules (skills/exa-mcp-server, skills/gemini-cli-jules, skills/gemini-deep-research) e registrados em docs/governanca/LAPIDE_OBSOLESCENCIA.md (motor curadoria-i8); core/vendor/eigen mantido (core/tensor_engine/.clangd)"
  - "Site: scripts/ops/record_gate.py (_na_lapide) isenta por prefixo entradas de diretorio/submodulo registradas na lapide canonica"
  - "Site: scripts/ops/suite_verde.py (submodulo_sujo) ignora gitlink staged limpo (coluna 2 vazia) e continua bloqueando submodulo com arvore modificada"
  - "ruff limpo; pytest test_record_index + test_ciclo_obsolescencia + test_patches_skills + test_suite_verde: 128 passed in 43.31s (0 erros, 0 warnings)"
  - "data/model_catalog.json: fonte de Exa atualizada de skills/exa-mcp-server para .agents/skills/exa-search-engine/SKILL.md; pytest tests/test_model_catalog.py: 8 passed in 0.20s"
nao_verificado:
  - "CI remoto pos-push em RaphaelVitoi/Site (SOTA CI + CodeQL) e RaphaelVitoi/raiz-multiprojeto @ 142bd03"
revisoes_de_ancora:
  - registros:
      - auditoria-2026-12-13-trilogia-tier1-e-realocacao-devin-1b
      - handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
      - handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
      - registro-2026-11-17-fase-4-governanca-estrutural-sota
      - registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
      - registro-2026-12-07-identidade-tinsel-alpha-free
      - registro-2026-12-12-identidade-virtusorca
      - registro-2026-12-13-devin-tier1b-e-trilogia-fronteira
      - registro-2026-12-13-ondas-0-3-pmev-tier15-orca
      - registro-2026-12-16-reconciliacao-ancoras-fleuma
      - registro-2026-12-20-helium-record-gate-deps-cwv-verde
    caminhos:
      - data/model_catalog.json
    parecer: "Atualizada somente a fonte do membro Exa (skills/exa-mcp-server arquivado -> .agents/skills/exa-search-engine/SKILL.md); todos os 8 testes de model_catalog passam."
  - registros:
      - registro-2026-09-12-preludio-o-instrumento-que-sabia-abrir-e-nao-fechar
      - registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
      - registro-2026-11-09-elevacao-dependencias-e-fork-eigen
    caminhos:
      - .gitmodules
    parecer: "Removidos os 3 submodulos arquivados no GitHub sem consumidor runtime no Site (exa-mcp-server, gemini-cli-jules, gemini-deep-research); core/vendor/eigen e demais 4 submodulos ativos permanecem intactos."
  - registro: registro-2026-12-20-ciclo-obsolescencia-lapide-e-reclassificacao
    caminhos:
      - docs/governanca/LAPIDE_OBSOLESCENCIA.md
      - scripts/ops/record_gate.py
      - tests/test_ciclo_obsolescencia.py
    parecer: "Extensao compativel da lapide canonica com 3 registros de submodulos arquivados e isencao por prefixo em _na_lapide(), coberta por teste unitario."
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
    parecer: "Helper _na_lapide() amplia apenas a checagem de itens formalmente registrados na lapide canonica para prefixos de diretorio/submodulo arquivado; contratos de ancora preservados."
  - registros:
      - registro-2026-09-19-refatoracao-sonar-python-e-icm
      - registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint
    caminhos:
      - scripts/ops/record_gate.py
      - scripts/ops/suite_verde.py
    parecer: "Ambas as mudancas sao cirurgicas e preservam contratos publicos e portoes fail-closed."
  - registros:
      - auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
      - registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
      - registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
    caminhos:
      - scripts/ops/record_gate.py
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer: "Elimina falso negativo de cache em bump/remocao limpa de gitlink staged (coluna 2 vazia) mantendo --ignore-submodules=none e bloqueio para submodulo sujo."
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
    parecer: "Correcao de 1 condicao em submodulo_sujo() (linha[1] != ' '), preservando flag --ignore-submodules=none e semantica de invalidacao."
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
    parecer: "Novo teste test_gitlink_staged_limpo_continua_cacheavel confirma que bump/remocao limpa de gitlink preserva o selo verde da arvore."
  - registros:
      - registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills
      - registro-2026-12-20-isolamento-venv-hooks-husky
    caminhos:
      - tests/test_suite_verde.py
    parecer: "Adicionado apenas 1 teste unitario sem alterar contratos de isolamento de venv ou testes existentes."
---

# Registro — Refinamentos forenses (Trilogia HEAD+TTL, submódulos arquivados e `suite_verde.py`)

1. **Risco 1 da Trilogia fechado (`raiz` `142bd03`):** `scripts/ops/hook_trilogy_post_compact.py` agora grava `git_head_sha` + `ttl_utc` (`8h`) em `data/trilogy_state.json` e invalida automaticamente checkpoints obsoletos (`ttl_expirado` / `head_divergente`). `pytest` raiz: **`144 passed`**.
2. **Desregistro de 3 submódulos arquivados (`Site`):** `skills/exa-mcp-server`, `skills/gemini-cli-jules` e `skills/gemini-deep-research` removidos de `.gitmodules` e registrados em `docs/governanca/LAPIDE_OBSOLESCENCIA.md`. `core/vendor/eigen` permaneceu pinado (`core/tensor_engine/.clangd`).
3. **Isenção por prefixo na lápide (`scripts/ops/record_gate.py`):** `_na_lapide()` agora isenta caminhos internos de diretórios/submódulos formalmente registrados na lápide, mantendo fail-closed local sem `RAIZ.parent`.
4. **Selo cacheável em bump/remoção limpa de gitlink (`scripts/ops/suite_verde.py`):** `submodulo_sujo()` passou a exigir `linha[1] != " "`, evitando falso positivo de submódulo sujo durante `pre-commit` de gitlinks limpos (`M  skills/...`, `D  skills/...`).
5. **Reconciliação de `data/model_catalog.json`:** `Exa.fonte` atualizada de `skills/exa-mcp-server` (arquivado) para `.agents/skills/exa-search-engine/SKILL.md` (`test_model_catalog.py`: **`8 passed`**).
