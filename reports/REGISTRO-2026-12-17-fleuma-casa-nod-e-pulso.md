---
id: registro-2026-12-17-fleuma-casa-nod-e-pulso
tipo: registro
escopo: Site + raiz -- Equipe Fleuma com Nod como casa (skill fleuma-dispatch + conexao MCP local fleuma-bridge)
  e pulso efemero como braco (engine/fleuma_pulse.py, bridge, MCP server, CLI, setup Nod), roster canonico em llm/client.py,
  lapide MCP unica e saude da malha via COM
ecossistema: nexus-sota
autor: deepseek-v4.1-flash
criado_em: '2026-12-17T17:04:42-03:00'
classes:
- interno
- medido
verificado:
- 52 passed em tests/test_fleuma_pulse.py, tests/test_fleuma_bridge.py, tests/test_fleuma_nod_setup.py, tests/test_saude_da_malha.py
  e tests/test_unified_key_pool_and_client.py; ruff check e ruff format --check limpos nos 12 arquivos Python tocados
- 'smoke live do CLI Fleuma em repo temporario com LLM real: veredito SUCESSO em 8510.2 ms, seis nos chamados (phlegma,
  scintilla, acies, cauter, crux, cinis), mod.py corrigido, rolled_back false, stderr vazio (sem avisos de sessao
  aiohttp)'
- 'Nod live: fleuma_nod_setup.py --check convergido (conexao MCP fleuma-bridge conectada em mcp-ce3d2e40687ec068724ed5b3
  e skill fleuma-dispatch instalada com hash atual); gateway compartilhado :8933 reporta fleuma-bridge configured'
- 'raiz: 54 passed em tests/test_limites_de_contexto.py, tests/test_nucleo_compartilhado.py, tests/test_divida_declarada.py,
  tests/test_skills_hygiene_shield.py e tests/test_lapide_mcp.py; sync_rules_ssot --verificar OK; sincronizar_nucleo
  --verificar OK; enforce_skills_hygiene --check sem erros'
- 'test_comando_de_hook_nunca_usa_barra_invertida: ~/.claude/settings.json normalizado para barras / nos 16 hooks
  do Orca (backup em settings.json.bak-20261217-closeout); teste 1 passed'
- record_gate.py e record_anchor_gate.ps1 executados sobre o stage com revisoes_de_ancora validas; suite integral
  via suite_verde.py roda no pre-commit sobre a arvore deste commit
- 'raiz: 130 passed em tests/ excluindo tests/test_sota_agentic_engine.py (coleta interrompida por ausencia pre-existente
  do modulo duckdb)'
nao_verificado:
- CI remoto apos o push nao foi observado nesta sessao; o push sera verificado por igualdade HEAD local == origin
- 'suite integral do Site: resultado final e selado pelo pre-commit (suite_verde.py por arvore); a medicao focada
  desta sessao foi 52 passed'
- bot Phlegma opcional no Nod nao foi criado (arquitetura admite no maximo um, nao obrigatorio)
- modelo local qwen3.5:9b ausente no Ollama; no smoke os seis nos cairam para Gemini Flash-Lite via cascata, sem
  correcao de configuracao local nesta rodada
- avaliar_impacto_sessao.py esta arquivado em archive/nexus_v8; impacto de sessao nao foi recalculado
- chamadas LLM adicionais nao foram executadas alem do smoke unico de validacao
- suite completa da raiz nao coletou tests/test_sota_agentic_engine.py por ausencia do modulo duckdb (pre-existente,
  fora do pre-commit)
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.15.3
  so: Windows
  interpretador: .venv/Scripts/python.exe 3.15.3
  pytest: 9.2.0
  harness: WorkBuddy
  modelo: deepseek-v4.1-flash
  suite_medida: Site/tests focados + raiz tests/
  medido_em: '2026-12-17T17:04:42-03:00'
caminhos:
- .agents/skills/fleuma-dispatch/SKILL.md
- .claude/GOVERNANCA/COSMOVISAO.md
- CLAUDE.md
- engine/fleuma_bridge.py
- engine/fleuma_mcp_server.py
- engine/fleuma_pulse.py
- llm/client.py
- scripts/ops/fleuma_nod_setup.py
- scripts/ops/fleuma_pulse.py
- scripts/ops/saude_da_malha.py
- tests/test_fleuma_bridge.py
- tests/test_fleuma_nod_setup.py
- tests/test_fleuma_pulse.py
- tests/test_saude_da_malha.py
- tests/test_unified_key_pool_and_client.py
- reports/REGISTRO-2026-12-17-fleuma-casa-nod-e-pulso.md
- reports/HANDOFF-2026-12-17-fleuma-casa-nod-e-pulso.md
supersede: null
referencias_nao_resolviveis:
- docs/designs/SPEC_FLEUMA_CASA_NOD_PULSO_E_LAPIDE_MCP.md
- nucleo/limites_de_contexto.json
---

# Registro oficial — Equipe Fleuma: Nod como casa, pulso como braço (2026-12-17)

## Ordem e escopo

Ordem do Tier 0 (2026-12-17): revisar, corrigir, otimizar, harmonizar, envelopar e validar a arquitetura da Equipe Fleuma (Nod como casa, pulso efêmero como braço), executar o protocolo de handoff, criar o relatório oficial, harmonizar a Equipe Fleuma na documentação canônica, memorizar e salvar; se ok, commit; se ok, push. Na raiz, o mesmo fechamento encerra a refatoração da lápide MCP única e o ajuste de sinal da saúde da malha.

## Entregue

| Arquivo | Mudança |
| :--- | :--- |
| `engine/fleuma_pulse.py` | motor de pulso efêmero: Target Lock 1-4 arquivos, orçamento 10-90 s, preservação de assinaturas Python, escrita atômica, rollback, lock por repo, Tri-State, cinza fértil e devolutório; `diagnosis` blindado contra tipos inesperados |
| `engine/fleuma_bridge.py` | política da ponte: repo fixo no Site, allowlist de prova (pytest, python -m pytest, ruff check, python -m ruff check, sem shell), contrato e status sem LLM |
| `engine/fleuma_mcp_server.py` | servidor MCP stdio com `fleuma_status`, `fleuma_contract` e `fleuma_pulse` |
| `scripts/ops/fleuma_pulse.py` | CLI com `--check`/`--json` e fechamento de sessões HTTP no fim do pulso (elimina avisos aiohttp) |
| `scripts/ops/fleuma_nod_setup.py` | setup idempotente da casa Nod: conexão MCP local `fleuma-bridge` e skill `fleuma-dispatch` |
| `llm/client.py` | roster canônico dos seis nós; papéis legados rejeitados com `ValueError` explícito |
| `scripts/ops/saude_da_malha.py` | leitura da tarefa agendada via COM `Schedule.Service` com fallback opt-in |
| `tests/test_fleuma_*.py`, `tests/test_saude_da_malha.py`, `tests/test_unified_key_pool_and_client.py` | testes herméticos dos contratos acima |

## Harmonização canônica

- `Site/CLAUDE.md` §0: a bullet da Equipe Fleuma ganhou "Casa e braço (2026-12-17)" (Nod, `fleuma-bridge`, motor, CLI, ponte, roster, política).
- `.claude/GOVERNANCA/COSMOVISAO.md`: emenda 2026-12-17 na voz do documento (casa e braço, sem seis bots persistentes).
- `CLAUDE.md` da raiz §2: linha da Equipe Fleuma na tabela de endereços canônicos.
- `COSMOVISAO_MALHA_SOTA_v8_GOLD.md`: linha da Fleuma na topologia aponta casa Nod e ponte MCP.
- `docs/designs/SPEC_FLEUMA_CASA_NOD_PULSO_E_LAPIDE_MCP.md`: spec da raiz para os módulos novos/diff grande.
- `nucleo/limites_de_contexto.json`: âncoras de tamanho remeçadas para `CLAUDE.md`, `Site/CLAUDE.md` e `COSMOVISAO_MALHA_SOTA_v8_GOLD.md`.

## Revisões de âncora

Os registros históricos ainda VIGENTES cujos `caminhos` foram tocados neste lote foram reconciliados por `revisoes_de_ancora` no frontmatter deste registro (84 registros), sem reescrever os históricos. Os não vigentes (SUSPEITO/OBSOLETO) seguem apenas como aviso do portão.

## Declaração de verificação

Resultados medidos nesta sessão estão em `verificado`; o que não rodou ou está fora de alcance está em `nao_verificado`. A suite integral é selada no pre-commit por `suite_verde.py` sobre a árvore deste commit; o CI remoto só pode ser observado após o push.
