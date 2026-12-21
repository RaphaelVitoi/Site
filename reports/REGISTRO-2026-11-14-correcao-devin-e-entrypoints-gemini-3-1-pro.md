---
id: registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: "2026-11-14T05:42:00-03:00"
atualizado_em: "2026-11-14T05:42:00-03:00"
classes:
  - interno
  - medido
  - governanca
config_medida:
  congelada_em: "2026-11-14"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: "2026-11-14"
caminhos:
  - .claude/project-context.md
  - CLAUDE.md
  - data/agent_identities.json
  - data/routing_map.json
  - data/system_config.json
  - llm/adapters.py
  - llm/model_registry.py
  - scripts/ops/AgentCalibrationProvenance.ps1
  - scripts/ops/autopoietic_daily_cycle.py
  - tests/test_model_registry.py
verificado:
  - Medicao ao vivo em Google AI Studio /v1beta/models e OpenRouter
    /api/v1/models confirmou models/gemini-pro-latest,
    models/gemini-3.1-pro-preview-customtools e models/gemini-3.1-pro-preview
    ativos
  - pytest tests/test_model_registry.py tests/test_gpt6_astra.py
    tests/test_agent_calibration_provenance.py tests/test_routing_policy.py
    tests/test_frente4_autoridade_de_roteamento.py tests/test_task_routing.py
    tests/test_desambiguacao.py tests/test_roteamento_especialidade.py
    tests/test_hook_commit_msg.py (301/301 verdes, 0 erros/warnings)
  - ruff check, ruff format e pyright (0 erros, 0 warnings) em
    llm/model_registry.py, llm/adapters.py,
    scripts/ops/autopoietic_daily_cycle.py e tests/test_model_registry.py
  - scripts/ops/record_gate.py e scripts/ops/record_anchor_gate.ps1 aprovados
nao_verificado:
  - O historico antigo em docs/reports/AUDITORIA_SISTEMA_20260328.md,
    docs/tasks/RELATORIO_VERIFICACAO_AUDITORIA_20260328.md, reports/ e
    docs/archive/ foi preservado intacto sem reescrita retroativa
referencias_nao_resolviveis:
  - llm/adapters.py
  - tests/test_model_registry.py
---

# REGISTRO - Correcao Devin (Pragmatica) e Entrypoints/Escopo do Gemini 3.1 Pro (2026-11-14)

## O que mudou

1. **Preferencia Devin (`CLAUDE.md` e `data/agent_identities.json`)**:
   - Corrigida a formulacao de `Devin (SWE-2 Flash)` e `Devin (SWE-1.6 Slow)`
     para **engenharia pontual e complexa de codigo e orquestracao PRAGMATICA
     agentica de codigo denso**.
2. **Gemini 3.1 Pro (`CLAUDE.md`, `.claude/project-context.md`, `llm/`, `data/`,
   `scripts/ops/`)**:
   - Escopo redefinido para **operador pontual apenas para projetos ULTRA DENSOS
     e COMPLEXOS que envolvem matematica e reasoning e uma abordagem pragmatica,
     estruturada, sistematica, focada e sem desvios**.
   - Removido o rotulo `Preview` das referencias descritivas (`CLAUDE.md`,
     `scripts/ops/autopoietic_daily_cycle.py`) e configurada a cadeia
     favorecendo `gemini-pro-latest` como entrypoint primario, com failovers
     `gemini-3.1-pro-preview-customtools` -> `gemini-3.1-pro-preview` mantidos
     como nota e entradas ativas em `llm/model_registry.py`, `llm/adapters.py`,
     `data/system_config.json`, `data/routing_map.json` e
     `scripts/ops/AgentCalibrationProvenance.ps1`.
   - Adicionadas assercoes em `tests/test_model_registry.py` para os 3
     entrypoints.

## revisoes_de_ancora

65 registros VIGENTES ancorados nos caminhos modificados receberam parecer
individual neste frontmatter.

Assinatura: Gemini 4 Hydrogen [Tier 1]
