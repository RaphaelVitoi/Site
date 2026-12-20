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
revisoes_de_ancora:
  - registros:
      - auditoria-2026-09-29-elo-de-autonomia-entre-politica-e-runtime
      - handoff-2026-09-17-interceptacao-da-reincidencia-e-uniao-da-evidencia
      - registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
      - registro-2026-09-13-portoes-enxutos-e-horizontais
      - registro-2026-09-17-uniao-da-evidencia-aula12-com-o-motor-bayesiano
      - registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
      - registro-2026-09-19-refatoracao-sonar-python-e-icm
      - registro-2026-11-07-otimizacao-ux-portao-registro-e-congelamento-medicoes
      - registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
      - registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint
      - registro-2026-12-20-ciclo-obsolescencia-lapide-e-reclassificacao
      - registro-2026-12-20-helium-record-gate-deps-cwv-verde
      - registro-2026-12-20-vetorizacao-citacoes-remocao-record-gate
      - taxonomia-canonica-de-documentacao-e-relatorios
    caminhos:
      - scripts/ops/record_gate.py
    parecer: "Remocao cirurgica de RAIZ.parent em _referencia_existe() torna o portao local fail-closed em paridade com o clone de CI; contratos de ancora, frontmatter e gravacao preservados."
  - registros:
      - auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
      - registro-2026-09-01-resolucao-de-skill-e-referencia-por-ponto-de-partida
      - registro-2026-09-08-alternancia-de-extensoes-no-portao-de-registro
      - registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
      - registro-2026-09-13-g2-so-bloqueia-registro-vigente
      - registro-2026-11-13-avisos-do-portao-e-saude-da-malha
      - registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
      - validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
    caminhos:
      - scripts/ops/record_gate.py
      - tests/test_record_index.py
    parecer: "Alinhamento definitivo com o invariante sem-irmao: record_gate.py deixa de aprovar por vizinhanca e novo teste unitario prova o bloqueio de caminhos apenas em RAIZ.parent."
  - registros:
      - registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
      - registro-2026-10-28-homologacao-pr103-jules-e-selagem-montecarlo
      - registro-2026-11-09-saneamento-sonarlint-e-mcp-skills-vulnerabilidades
      - registro-2026-11-11-bump-deps-submodulos-skills
      - registro-2026-11-14-submodulos-skills-sonar-e-gitlinks
      - registro-2026-11-19-bump-gitlinks-submodulos-deps
    caminhos:
      - skills/gemini-cli-security
    parecer: "Gitlink avancado em fast-forward (98d9e2ed5c -> 23c283788d) incorporando o merge do PR #1 (bump cross-spawn 7.0.6 -> 7.1.2) em RaphaelVitoi/security."
  - registros:
      - handoff-2026-09-22-integracao-system1-llm-dashboard
      - registro-2026-09-05-fechamento-do-ciclo-de-calibracao
      - registro-2026-09-08-ruff-format-e-o-ci-vermelho
      - registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills
      - registro-2026-12-06-fase1-modularizacao-e-deps
      - registro-2026-12-16-reconciliacao-ancoras-fleuma
    caminhos:
      - tests/test_record_index.py
    parecer: "Adicionado apenas 1 teste de regressao (test_referencia_existe_nao_resolve_no_repositorio_irmao); os 60 testes anteriores seguem verdes (61 passed)."
---

# Registro — Backlog cirurgico residual (4/4)

1. **`canario_mcp.py` (`raiz` `5509065`):** `motivos[nome]` agora reporta `"quarentena"` quando em quarentena (`"parallel-search": "quarentena"` em `reports/saude_mcp/capacidades_vivas.json`).
2. **Horizonte RL:** `reports/HANDOFF-2026-12-20-encerramento-ondas-ab-gateway-e-calibracao.md` atualizado de `>= 11` para `>= 16 despachos válidos consecutivos` (enquanto os 10 últimos registros de `data/orca_rl_ledger.jsonl` seguirem nulos).
3. **Submódulo & branches:** `skills/gemini-cli-security` avançado de `98d9e2ed5c → 23c283788d` (`fork/main`); branches divergentes obsoletas `raiz:fix/orca-vercel-recipe-doctor` e `Site:feat/n8n-cloud-mesh-activation` deletadas local e remotamente.
4. **Endurecimento da Trilogia (`seq 117`):**
   - `Site`: `scripts/ops/record_gate.py` (`_referencia_existe`) não consulta mais `RAIZ.parent` (fail-closed local em paridade com o CI); `tests/test_record_index.py` (`61 passed`).
   - `raiz`: `scripts/ops/hook_trilogy_post_compact.py` persiste/exibe checkpoint mínimo em `data/trilogy_state.json` (ignorado no `.gitignore`).
