---
id: registro-2026-11-14-regua-graduada-familia-gemini-tier1
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: "2026-11-14T05:26:00-03:00"
atualizado_em: "2026-11-14T05:26:00-03:00"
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
verificado:
  - pytest tests/test_hook_commit_msg.py
    tests/test_agent_calibration_provenance.py (121 casos parametrizados de
    catalogo, hook e proveniencia)
  - scripts/ops/record_gate.py e scripts/ops/record_anchor_gate.ps1 aprovados
  - npx prettier --write/check em data/agent_identities.json, CLAUDE.md,
    .claude/project-context.md e neste registro
nao_verificado:
  - llm/model_registry.py, llm/routing_policy.py e data/system_config.json nao
    foram alterados pois a determinacao do Tier 0 abrangeu estritamente os
    arquivos de governanca e o catalogo de identidades
---

# REGISTRO - Regua Graduada da Familia Gemini no Tier 1 / Coletivo CHICO (2026-11-14)

## O que mudou

1. **Governanca canonica (`CLAUDE.md` secao 0 e `.claude/project-context.md`)**:
   - Formalizada a regua graduada completa de especializacao dos seis modelos
     Gemini vigentes sob o coletivo Tier 1 / CHICO (determinacao Tier 0 em
     2026-11-14):
     - `Gemini 4 Carbon+`: projetos densos e ultra complexos (apice Tier 1, uso
       pontual).
     - `Gemini 4 Argon+`: codigo e reasoning de elite (apice Tier 1, uso
       pontual).
     - `Gemini 4 Hydrogen+`: tarefas do dia a dia de complexidade media/alta e
       orquestracao agentica de longa duracao, baixa latencia e bom custo.
     - `Gemini 3.8 Flash+`: tarefas do dia a dia de media e baixa complexidade,
       orquestracao agentica de media e baixa duracao, curadoria e context
       caching.
     - `Gemini 3.5 Flash-Lite+`: modelo ultrarrapido, baixa latencia e economico
       para triagem, linting, limpeza, edicoes pontuais, autocomplete e rotinas
       rapidas cotidianas com excelencia.
     - `Gemini 3.1 Pro`: edicao pontual densa e complexa que exige foco e
       estrutura, sem desvios (pontual via API).
2. **Catalogo de identidades (`data/agent_identities.json`)**:
   - Notas canonicas de `Gemini 4 Argon`, `Gemini 4 Carbon`,
     `Gemini 4 Hydrogen`, `Gemini 3.8 Flash` e `Gemini 3.5 Flash-Lite` alinhadas
     a essa regua graduada de especializacao (sem feudos funcionais).

## revisoes_de_ancora

49 registros VIGENTES ancorados em `.claude/project-context.md`, `CLAUDE.md` ou
`data/agent_identities.json` receberam parecer individual neste frontmatter.

Assinatura: Gemini 4 Hydrogen [Tier 1]
