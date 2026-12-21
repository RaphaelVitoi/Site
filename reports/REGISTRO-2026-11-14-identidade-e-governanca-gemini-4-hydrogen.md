---
id: registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: "2026-11-14T05:15:00-03:00"
atualizado_em: "2026-11-14T05:15:00-03:00"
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
    tests/test_agent_calibration_provenance.py (inclui caso parametrizado
    'Gemini 4 Hydrogen' / gemini-4-hydrogen)
  - scripts/ops/record_gate.py e scripts/ops/record_anchor_gate.ps1 aprovados
  - npx prettier --write/check em data/agent_identities.json, CLAUDE.md,
    .claude/project-context.md e neste registro
nao_verificado:
  - llm/model_registry.py, llm/routing_policy.py e data/system_config.json nao
    foram alterados pois a solicitacao abrangeu estritamente o catalogo de
    identidades de agentes e os documentos de governanca
---

# REGISTRO - Identidade e Governanca Tier 1 do Gemini 4 Hydrogen (2026-11-14)

## O que mudou

1. **Catalogo de identidades (`data/agent_identities.json`)**:
   - Adicionada a identidade canonica `Gemini 4 Hydrogen` (`noreply@google.com`,
     veiculo `antigravity`, modelo `gemini-4-hydrogen`, `tier: "1"`),
     especializada em orquestracao agentica de longa duracao, baixa latencia e
     bom custo.
2. **Governanca canonica (`CLAUDE.md` e `.claude/project-context.md`)**:
   - Incluido `Gemini 4 Hydrogen+` na definicao do Tier 1 / Coletivo CHICO
     (secoes 0 e 7 de `CLAUDE.md`), na lista da familia Gemini conduzida pelo
     Antigravity CLI e na tabela da piramide de Tiers de
     `.claude/project-context.md`, com registro explicito de sua especializacao
     operacional (orquestracao agentica de longa duracao, baixa latencia e bom
     custo).

## revisoes_de_ancora

48 registros VIGENTES ancorados em `.claude/project-context.md`, `CLAUDE.md` ou
`data/agent_identities.json` receberam parecer individual neste frontmatter.

Assinatura: Gemini 4 Hydrogen [Tier 1]
