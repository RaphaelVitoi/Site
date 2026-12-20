---
id: registro-2026-12-20-onda-a-b-i4-higiene-e-politica-reports
tipo: registro
escopo: "Onda A (I4: sondagem passiva canario_mcp + arquivamento mcpbrowser) e Onda B (PR #1 security, reducao MODUS_OPERANDI, metrica LF e politica de retencao reports/)"
ecossistema: site
autor: "Gemini 4 Neon <noreply@google.com>"
criado_em: 2026-12-20T17:01:30-03:00
atualizado_em: 2026-12-20T17:01:30-03:00
classes:
  - interno
  - governanca
  - observabilidade
config_medida:
  python: "3.15.3"
  sessao: "f4cfd115-d1be-4dc8-b270-b8cfc548ffff"
  site_base: "6139aca0"
  raiz_onda_a: "539ace6"
  raiz_onda_b: "5eefb5d"
referencias_nao_resolviveis:
  - "scripts/ops/canario_mcp.py"
  - "scripts/ops/sincronizar_lapide_mcp.py"
  - "nucleo/overlays.json"
  - "nucleo/nucleo_compartilhado.json"
  - "nucleo/limites_de_contexto.json"
  - "MODUS_OPERANDI.md"
  - "docs/MODUS_OPERANDI_ANEXO.md"
  - "tests/test_canario_mcp.py"
  - "tests/test_nucleo_aditivo.py"
  - "tests/test_limites_de_contexto.py"
  - "reports/saude_mcp/estado_vivo.json"
  - "memoria/HERMES.md"
verificado:
  - "Onda A (raiz 539ace6): mcpbrowser removido da quarentena em nucleo/overlays.json e registrado em mcp.removidos + lapide MCP unica (80 servidores)"
  - "Onda A (raiz 539ace6): sondagem passiva concorrente em scripts/ops/canario_mcp.py baixou nao_sondavel de 41/54 para 0/53 (11 vivo, 15 handshake_ok, 3 alcancavel_auth, 4 binario_ok, 19 plugin_host, 1 falhando chrome-devtools)"
  - "Onda A: tests/test_nucleo_aditivo.py exclui mcp.removidos; pytest raiz 140 passed; ruff limpo"
  - "Onda B: PR #1 em RaphaelVitoi/security fundido via squash (0 PRs abertos; issues desabilitadas no repo)"
  - "Onda B (raiz 5eefb5d): MODUS_OPERANDI.md reduzido de 41118 -> 36833 chars LF (80,1% do teto) via relocacao verbatim para docs/MODUS_OPERANDI_ANEXO.md; metrica UTF-8 LF padronizada em tests/test_limites_de_contexto.py e nucleo/limites_de_contexto.json"
  - "Onda B (Site): politica de retencao/compactacao de reports/ e monitoramento de rotacao HAC (tinsel-alpha/architect) registrados em archive/obsoletos/README.md"
nao_verificado:
  - "Causa-raiz do timeout real de chrome-devtools list_pages (30084 ms) no gateway :8933"
  - "CI remoto pos-push em RaphaelVitoi/Site e RaphaelVitoi/raiz-multiprojeto para os commits desta rodada"
  - "Acumulo organico de despachos em data/orca_rl_ledger.jsonl (5/20) e sessoes em feedback-ledger.jsonl (1/3)"
revisoes_de_ancora:
  - registro: registro-2026-12-20-ciclo-obsolescencia-lapide-e-reclassificacao
    caminhos:
      - archive/obsoletos/README.md
    parecer: "Adicionada secao de politica de retencao/compactacao de reports/ (OBSOLETO 7d, trimestral >90d via --triar-s1 e monitoramento organico de auto-rotacao HAC em tinsel-alpha/architect), preservando todas as regras de blindagem."
---

# Registro — Onda A (I4), Onda B (Higiene) e politica de retencao de `reports/`

## Onda A — I4 (raiz `539ace6`)

- **Arquivamento formal de `mcpbrowser`:** removido de `quarentena`/`meta`/`navegador_cwv` em `nucleo/overlays.json`, registrado em `mcp.removidos` (`nucleo/nucleo_compartilhado.json`) e sincronizado na lapide MCP unica (`80` servidores) via `scripts/ops/sincronizar_lapide_mcp.py`.
- **Sondagem passiva leve em `scripts/ops/canario_mcp.py`:** `sondar_handshake_http()` e `sondar_stdio_local()` concorrentes (`ThreadPoolExecutor(max_workers=8)`) reduziram `nao_sondavel` de `41/54` para **`0/53`** (`11 vivo`, `15 handshake_ok`, `3 alcancavel_auth`, `4 binario_ok`, `19 plugin_host`, `1 falhando`).
- **Degradacao real detectada:** `chrome-devtools` (`list_pages`) sofreu `TimeoutError` (`30046 ms` no canario, `30084 ms` na re-sonda isolada) — capacidade `navegador_cwv` reportada degradada com fallback `playwright` vivo.
- **Testes:** `pytest` raiz `140 passed` (com `mcp.removidos` excluido em `tests/test_nucleo_aditivo.py`).

## Onda B — Higiene de piso (`security` + raiz `5eefb5d` + `Site`)

- **`RaphaelVitoi/security`:** PR `#1` (`bump cross-spawn 7.0.6 -> 7.1.2`) fundido via squash; `0` PRs abertos (issues desabilitadas no repositorio).
- **Folga de contexto:** `MODUS_OPERANDI.md` reduzido de `41.118 -> 36.833` chars LF (`80,1%` do teto `46.000`) por relocacao verbatim de `§1.1`, expansao `§1.4` e `§13.F.7–10` para `docs/MODUS_OPERANDI_ANEXO.md`. `GEMINI.md` mantido em `2.334 / 2.800` bytes (`466` B livres).
- **Padronizacao UTF-8 LF:** `tests/test_limites_de_contexto.py` normaliza `\r\n -> \n` e `nucleo/limites_de_contexto.json` declara `"normalizacao": "lf"` com ancoras LF atualizadas (`Site/CLAUDE.md` `34025`, `memoria/HERMES.md` `14172`, `Site/AGENTS.md` `2006`, `MODUS_OPERANDI.md` `36833`).
- **Politica de `reports/` (`Site`):** documentada em `archive/obsoletos/README.md` (retencao `7d` para `OBSOLETO`, revisao trimestral `>90d` via `--triar-s1`, acompanhamento organico de `rotacionar_memorias_agentes()` em `tinsel-alpha` `71,0%` e `architect` `72,3%`).
