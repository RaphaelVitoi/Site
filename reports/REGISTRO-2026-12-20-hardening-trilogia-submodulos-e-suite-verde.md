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
---

# Registro — Refinamentos forenses (Trilogia HEAD+TTL, submódulos arquivados e `suite_verde.py`)

1. **Risco 1 da Trilogia fechado (`raiz` `142bd03`):** `scripts/ops/hook_trilogy_post_compact.py` agora grava `git_head_sha` + `ttl_utc` (`8h`) em `data/trilogy_state.json` e invalida automaticamente checkpoints obsoletos (`ttl_expirado` / `head_divergente`). `pytest` raiz: **`144 passed`**.
2. **Desregistro de 3 submódulos arquivados (`Site`):** `skills/exa-mcp-server`, `skills/gemini-cli-jules` e `skills/gemini-deep-research` removidos de `.gitmodules` e registrados em `docs/governanca/LAPIDE_OBSOLESCENCIA.md`. `core/vendor/eigen` permaneceu pinado (`core/tensor_engine/.clangd`).
3. **Isenção por prefixo na lápide (`scripts/ops/record_gate.py`):** `_na_lapide()` agora isenta caminhos internos de diretórios/submódulos formalmente registrados na lápide, mantendo fail-closed local sem `RAIZ.parent`.
4. **Selo cacheável em bump/remoção limpa de gitlink (`scripts/ops/suite_verde.py`):** `submodulo_sujo()` passou a exigir `linha[1] != " "`, evitando falso positivo de submódulo sujo durante `pre-commit` de gitlinks limpos (`M  skills/...`, `D  skills/...`).
5. **Reconciliação de `data/model_catalog.json`:** `Exa.fonte` atualizada de `skills/exa-mcp-server` (arquivado) para `.agents/skills/exa-search-engine/SKILL.md` (`test_model_catalog.py`: **`8 passed`**).
