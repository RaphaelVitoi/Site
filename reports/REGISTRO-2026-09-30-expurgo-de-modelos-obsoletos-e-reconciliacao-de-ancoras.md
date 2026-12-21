---
id: registro-2026-09-30-expurgo-de-modelos-obsoletos-e-reconciliacao-de-ancoras
tipo: registro
escopo: Site -- expurgo de modelos legados residuais, harmonizacao da familia Qwen, atualizacao da matriz holografica e reconciliacao formal de ancoras ativas
ecossistema: nexus-sota
autor: Gemini 3.8 Flash <noreply@google.com>
criado_em: '2026-09-30T00:28:00-03:00'
atualizado_em: '2026-09-30T00:28:00-03:00'
commit: HEAD
classes: [interno, medido, governanca, registro, ancoras, llm, roteamento]
caminhos:
  - reports/REGISTRO-2026-09-30-expurgo-de-modelos-obsoletos-e-reconciliacao-de-ancoras.md
  - core/config.py
  - data/routing_map.json
  - data/system_config.json
  - docs/reports/HOLOGRAPHIC_ROUTING_MATRIX.md
  - engine/gemma_server.py
  - engine/llm_api.py
  - frontend/src/app/api/v1/rag/route.ts
  - llm/free_router.py
  - llm/orchestrator.py
  - llm/routing.py
  - scripts/cli/nexus.py
  - scripts/start_model.ps1
  - tools/hybrid_router/app.py
  - tools/hybrid_router/compose.yaml
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  session_id: ccea4505-5546-46e8-b13a-87991e1b1942
  session_started_at: '2026-09-30T00:00:00-03:00'
  condutor: Gemini 3.8 Flash <noreply@google.com>
  modelo: gemini-3.8-flash
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: 2026-09-30
verificado:
  - "expurgo completo de modelos residuais obsoletos: granite, deepseek-r1:free, deepseek-chat, deepseek-coder:1.3b, claude-3-5-haiku, mistral:free e llama-3.1-8b"
  - "matriz holografica de roteamento atualizada com todos os 19 agentes canonicos (incluindo @sequenciador, @historian e @gemma4)"
  - "triade Tier 2 por assinatura (Jules, Stitch, Exa) 100% validada (28/28 testes em test_sota_triad_mesh e test_jules_bridge)"
  - "todos os testes de roteamento, stress e gemma_server passaram com zero erros e zero warnings"
  - "reconciliacao formal das 6 ancoras ativas afetadas pelas alteracoes de saneamento arquitetural"
nao_verificado:
  - "execucao fisica de inferencia em GPU em tempo real durante este registro"
---

# Registro: Expurgo de Modelos Obsoletos e Reconciliacao de Ancoras

Data: 2026-09-30

Este registro formaliza o expurgo cirúrgico de modelos legados e descontinuados de todas as camadas de configuração, fallbacks locais e mapeamentos do ecossistema Site, bem como a reconciliação das 6 âncoras ativas que guardam esses arquivos.
