---
id: registro-2026-12-20-backlog-cirurgico-canario-trilogia-submodulo
tipo: registro
escopo: "Backlog cirurgico residual (4/4): motivo quarentena no canario, horizonte RL >=16, submodulo gemini-cli-security + limpeza branches, fail-closed RAIZ.parent e estado persistido da Trilogia"
ecossistema: site
autor: "Gemini 4 Neon <noreply@google.com>"
criado_em: 2026-12-20T17:36:30-03:00
atualizado_em: 2026-12-20T17:36:30-03:00
classes:
  - interno
  - governanca
  - seguranca
config_medida:
  python: "3.15.3"
  sessao: "f4cfd115-d1be-4dc8-b270-b8cfc548ffff"
  site_base: "1dfc3664"
  raiz_commit: "5509065"
  security_gitlink_antes: "98d9e2ed5c"
  security_gitlink_depois: "23c283788d"
referencias_nao_resolviveis:
  - "scripts/ops/canario_mcp.py"
  - "scripts/ops/hook_trilogy_post_compact.py"
  - "tests/test_canario_mcp.py"
  - "tests/test_hook_trilogy_post_compact.py"
  - "reports/saude_mcp/capacidades_vivas.json"
  - "data/trilogy_state.json"
verificado:
  - "raiz 5509065: scripts/ops/canario_mcp.py reporta 'quarentena' em motivos[nome] (parallel-search -> 'quarentena' em reports/saude_mcp/capacidades_vivas.json; 0 capacidades degradadas)"
  - "raiz 5509065: scripts/ops/hook_trilogy_post_compact.py persiste/exibe checkpoint minimo em data/trilogy_state.json (--fase/--sessao/--nota/--nos-descartados); pytest raiz: 142 passed in 12.61s"
  - "Site: scripts/ops/record_gate.py (_referencia_existe) removido RAIZ.parent para fail-closed local igual ao CI; tests/test_record_index.py: 61 passed in 39.44s"
  - "Site: horizonte RL em reports/HANDOFF-2026-12-20-encerramento-ondas-ab-gateway-e-calibracao.md corrigido de >= 11 para >= 16 despachos validos consecutivos"
  - "Site: submodulo skills/gemini-cli-security avancado de 98d9e2ed5c -> 23c283788d (fork/main apos merge do PR #1 cross-spawn 7.1.2)"
  - "Branches obsoletas deletadas local e remotamente: raiz fix/orca-vercel-recipe-doctor e Site feat/n8n-cloud-mesh-activation"
nao_verificado:
  - "CI remoto pos-push em RaphaelVitoi/Site para este commit"
  - "CI remoto de RaphaelVitoi/raiz-multiprojeto @ 5509065"
  - "Acumulo organico futuro em data/orca_rl_ledger.jsonl (>= 16 despachos validos consecutivos)"
---

# Registro — Backlog cirurgico residual (4/4)

1. **`canario_mcp.py` (`raiz` `5509065`):** `motivos[nome]` agora reporta `"quarentena"` quando em quarentena (`"parallel-search": "quarentena"` em `reports/saude_mcp/capacidades_vivas.json`).
2. **Horizonte RL:** `reports/HANDOFF-2026-12-20-encerramento-ondas-ab-gateway-e-calibracao.md` atualizado de `>= 11` para `>= 16 despachos válidos consecutivos` (enquanto os 10 últimos registros de `data/orca_rl_ledger.jsonl` seguirem nulos).
3. **Submódulo & branches:** `skills/gemini-cli-security` avançado de `98d9e2ed5c → 23c283788d` (`fork/main`); branches divergentes obsoletas `raiz:fix/orca-vercel-recipe-doctor` e `Site:feat/n8n-cloud-mesh-activation` deletadas local e remotamente.
4. **Endurecimento da Trilogia (`seq 117`):**
   - `Site`: `scripts/ops/record_gate.py` (`_referencia_existe`) não consulta mais `RAIZ.parent` (fail-closed local em paridade com o CI); `tests/test_record_index.py` (`61 passed`).
   - `raiz`: `scripts/ops/hook_trilogy_post_compact.py` persiste/exibe checkpoint mínimo em `data/trilogy_state.json` (ignorado no `.gitignore`).
