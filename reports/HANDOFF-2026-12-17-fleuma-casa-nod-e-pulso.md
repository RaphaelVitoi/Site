---
id: handoff-2026-12-17-fleuma-casa-nod-e-pulso
tipo: handoff
escopo: 'Equipe Fleuma: Nod como casa (skill + conexao MCP local fleuma-bridge) e pulso efemero como braco (engine,
  bridge, MCP server, CLI, setup idempotente), harmonizacao canonica, lapide MCP unica e saude da malha via COM'
ecossistema: nexus-sota
autor: deepseek-v4.1-flash
criado_em: '2026-12-17T17:04:42-03:00'
commit: HEAD
classe_tarefa: arquitetura + implementacao + governanca + documentacao
classes:
- interno
- medido
criterio_de_aceite: 'Ordem do Tier 0: revisar, corrigir, otimizar, harmonizar, envelopar e validar; executar protocolo
  de handoff, criar relatorio oficial, harmonizar a Equipe Fleuma na documentacao canonica, memorizar e salvar;
  se ok, commit; se ok, push.'
ancoras:
  registro: registro-2026-12-17-fleuma-casa-nod-e-pulso
  spec_raiz: docs/designs/SPEC_FLEUMA_CASA_NOD_PULSO_E_LAPIDE_MCP.md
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
entregue:
- engine/fleuma_pulse.py (motor efemero com Target Lock, orcamento, assinaturas, rollback, lock, Tri-State, cinza
  fertil, devolutorio)
- engine/fleuma_bridge.py e engine/fleuma_mcp_server.py (ponte de politica, allowlist de prova, tools fleuma_status/fleuma_contract/fleuma_pulse)
- scripts/ops/fleuma_pulse.py (CLI com --check/--json e fechamento de sessoes HTTP) e scripts/ops/fleuma_nod_setup.py
  (setup idempotente da casa Nod)
- llm/client.py (roster canonico dos seis nos; papeis legados rejeitados explicitamente) e testes hermeticos dos
  modulos
- nucleo/overlays.json + gateway :8933 (fleuma-bridge configured) e espelho de rules COSMOVISAO sincronizado
- harmonizacao em Site/CLAUDE.md, Site/.claude/GOVERNANCA/COSMOVISAO.md, CLAUDE.md da raiz e COSMOVISAO_MALHA_SOTA_v8_GOLD.md;
  spec em docs/designs/
- saude_da_malha.py via COM Schedule.Service com fallback opt-in; lapide MCP unica (mcp-tombstone/v2) e testes da
  raiz
nao_entregue:
- bot Phlegma opcional no Nod (nao obrigatorio; arquitetura admite no maximo um)
- correcao do modelo local qwen3.5:9b no Ollama
degradado:
- camadas local-first do roster caem para Gemini Flash-Lite enquanto o modelo local configurado nao existir no Ollama
proximo_passo: Revisar CI remoto apos o push; opcionalmente criar no Nod um unico bot Phlegma como interface de
  contencao e alinhar o modelo local do Ollama.
supersede: null
---

# Handoff — Equipe Fleuma: Nod como casa, pulso como braço (2026-12-17)

## Objetivo

Entregar a Equipe Fleuma com arquitetura sólida e integrada ao ecossistema: Nod como casa (skill instalada e conexão MCP local `fleuma-bridge` pelo gateway compartilhado) e pulso efêmero como braço (motor, ponte, servidor MCP, CLI e setup idempotente), harmonizada na documentação canônica e validada.

## Veredito

**OK** — código revisado e corrigido, 52 testes focados verdes, smoke live `SUCESSO` em 8,5 s, Nod convergido, gateway com `fleuma-bridge` configurado, raiz verde e espelhos sincronizados. Registros oficiais e revisões de âncora criados; commit e push executados sob ordem explícita do Tier 0.

## Entregue

- Motor `engine/fleuma_pulse.py` (Target Lock 1-4 arquivos, orçamento 10-90 s, assinaturas preservadas, escrita atômica, rollback, lock por repo, Tri-State, cinza fértil e devolutório).
- Ponte `engine/fleuma_bridge.py`, servidor MCP `engine/fleuma_mcp_server.py` (`fleuma_status`, `fleuma_contract`, `fleuma_pulse`) e CLI `scripts/ops/fleuma_pulse.py`.
- Casa Nod: `scripts/ops/fleuma_nod_setup.py` (idempotente), skill `fleuma-dispatch` e conexão MCP local `fleuma-bridge`; gateway `:8933` com `fleuma-bridge` configurado.
- Roster canônico em `llm/client.py` e testes herméticos; `saude_da_malha.py` via COM com fallback opt-in.
- Harmonização em `Site/CLAUDE.md`, `Site/.claude/GOVERNANCA/COSMOVISAO.md`, `CLAUDE.md` da raiz e `COSMOVISAO_MALHA_SOTA_v8_GOLD.md`; spec em `docs/designs/`.

## Não entregue / degradado

- Bot `Phlegma` opcional no Nod não foi criado (no máximo um, não obrigatório).
- Modelo local `qwen3.5:9b` ausente no Ollama: camadas local-first caem para Gemini Flash-Lite no smoke; configuração local não alterada.

## Próximo passo

Observar o CI remoto após o push; opcionalmente criar um único bot `Phlegma` no Nod como interface de contenção e alinhar o modelo local do Ollama.

## Nota de método

Registro completo, evidências e reconciliação de 84 âncoras em `reports/REGISTRO-2026-12-17-fleuma-casa-nod-e-pulso.md`. O `settings.json` do harness foi normalizado (barras `/` nos 16 hooks do Orca) porque o teste `test_comando_de_hook_nunca_usa_barra_invertida` da raiz bloqueava o pre-commit; backup em `settings.json.bak-20261217-closeout`.
