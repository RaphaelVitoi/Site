---
id: registro-2026-12-21-saneamento-rules-mcps-stitch-design
tipo: registro
escopo: Comprime ponteiros AGENTS.md/GEMINI.md, promove Stitch Design (stitch_StitchMCP) no lugar do legado stitch MCP e google-jules em CLAUDE.md/SKILL.md e sincroniza data/system_config.json
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-21T14:04:00-03:00'
atualizado_em: '2026-12-21T14:04:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- .agents/skills/google-stitch-design/SKILL.md
- AGENTS.md
- CLAUDE.md
- GEMINI.md
- data/system_config.json
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: f1b65afed73845fddaad86fca480bfcbfea73436
  session_id: 040f6c9f-ba13-4fe1-99e4-df792598372f
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-21'
verificado:
- 'AGENTS.md comprimido de 2006 para 671 bytes LF (-66,6%) e GEMINI.md para 440 bytes LF; test_governanca_agents.py e test_governanca_kernel_ponteiro.py aprovados.'
- 'CLAUDE.md (§0) e .agents/skills/google-stitch-design/SKILL.md atualizados para Stitch Design (stitch_StitchMCP), marcando antigo stitch MCP e google-jules como obsoletos (2026-12-21).'
- 'Site/CLAUDE.md reancorado em nucleo/limites_de_contexto.json (34359 -> 34443 chars LF) e Site/AGENTS.md (2006 -> 671 bytes LF); test_limites_de_contexto.py aprovado.'
- 'data/system_config.json sincronizado por sincronizar_nucleo.py --aplicar com --verificar verde (todos os hospedeiros batem com o nucleo).'
- 'test_nucleo_compartilhado.py + test_nucleo_aditivo.py + test_limites_de_contexto.py (38 passed); test_governanca_agents.py + test_governanca_kernel_ponteiro.py + test_governanca_skills.py (36 passed).'
nao_verificado:
- 'Suite completa de testes de aplicacao (backend/frontend/E2E) nao executada: alteracoes restritas a governanca, ponteiros e sincronizacao de configuracao.'
- 'Contagem final pos-reinicio no painel de UI Plugins -> Rules do Antigravity (depende de recarregar a sessao pelo Tier 0).'
---

# Registro — Saneamento de Rules, MCPs e Promoção do Stitch Design

- **Objetivo:** reduzir gasto de tokens em `Rules` e `Other Customizations`, promover o plugin oficial **Stitch Design** (`stitch_StitchMCP`) no lugar do antigo `stitch` MCP e `google-jules` obsoletos, e sincronizar o núcleo compartilhado entre hospedeiros.
- **Mudanças no `Site`:** compressão de `AGENTS.md` (2006 → 671 B LF) e `GEMINI.md` (440 B LF), atualização de `CLAUDE.md` (§0) e `.agents/skills/google-stitch-design/SKILL.md` para Stitch Design, e regeneração de `data/system_config.json` via `sincronizar_nucleo.py --aplicar`.
- **Reconciliação:** 94 âncoras históricas revisadas em lote via `record_gate.py --plano-reconciliacao`.
