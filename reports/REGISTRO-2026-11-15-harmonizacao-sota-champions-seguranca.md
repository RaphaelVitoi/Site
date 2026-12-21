---
id: registro-2026-11-15-harmonizacao-sota-champions-seguranca
tipo: registro
escopo: Site -- hardening anti DNS-rebinding/DOM-injection em core/mcp_routing.py e enriquecimento SOTA das skills site-session-handoff e sota-quality-gate
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen <noreply@google.com>
criado_em: '2026-11-15T13:42:00-03:00'
atualizado_em: '2026-11-15T13:42:00-03:00'
classes:
- interno
- medido
- governanca
config_medida:
  congelada_em: '2026-11-15'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-15'
caminhos:
- .gitignore
- core/mcp_routing.py
- tests/test_mcp_addon_routing.py
- .agents/skills/site-session-handoff/SKILL.md
- .agents/skills/sota-quality-gate/SKILL.md
- reports/REGISTRO-2026-11-15-harmonizacao-sota-champions-seguranca.md
verificado:
  - Ruff check e format check em core/mcp_routing.py e tests/test_mcp_addon_routing.py (All checks passed, 2 files already formatted)
  - Suite direcionada tests/test_mcp_addon_routing.py e tests/test_record_index.py (62 passed, 0 errors, 0 warnings)
  - Varredura estatica SkillSpector v2.13.4 --no-llm em site-session-handoff e sota-quality-gate (Score 0/100 LOW SAFE, Coverage 100%)
  - Validacao dos portoes scripts/ops/record_gate.py e scripts/ops/record_anchor_gate.ps1 sobre o staged tree
nao_verificado:
  - Analise semantica LLM do SkillSpector sem --no-llm (requer provedor/chave LLM configurado para SkillSpector)
  - Suite completa integral do repositorio Site fora do escopo direcionado
referencias_nao_resolviveis:
  - tests/test_mcp_addon_routing.py
---

# Registro de Harmonizacao SOTA, Champions e Hardening

- `core/mcp_routing.py` e `tests/test_mcp_addon_routing.py`: adiciona `_extract_host_without_port`, `validate_localhost_origin_and_host` e `strip_hidden_dom_injection_markers` com teste unitario dedicado, preservando os 3 addons canonicos em modo lazy.
- `.agents/skills/site-session-handoff/SKILL.md`: acrescenta secao 4.5 com contrato de handoff tipado claimed-once e deliverables verificaveis.
- `.agents/skills/sota-quality-gate/SKILL.md`: acrescenta secao 2.1 com invariantes multi-agente, seguranca estatica de skills via SkillSpector e leis matematicas de invariancia.
