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
revisoes_de_ancora:
- registros:
  - registro-2026-11-03-sincronizacao-e-correcao-frontmatter-skills-sota
  - registro-2026-12-05-calibracao-skills-sota
  caminhos:
  - .agents/skills/google-stitch-design/SKILL.md
  parecer: 'Frontmatter (name: google-stitch-design) preservado; apenas description e cabecalho atualizados para Stitch Design (stitch_StitchMCP) marcando MCP legado como obsoleto.'
- registros:
  - auditoria-2026-09-22-paridade-config-identidade
  - handoff-2026-09-22-paridade-config-identidade
  caminhos:
  - .agents/skills/google-stitch-design/SKILL.md
  - CLAUDE.md
  parecer: 'Paridade e identidade preservadas; apenas referencia ao Stitch atualizada para plugin oficial Stitch Design (stitch_StitchMCP) e obsolescencia do MCP legado/google-jules.'
- registros:
  - agent-calibration-daily-2026-11-21
  - auditoria-2026-09-07-preludio-jules-astra-e-correcao-da-delegacao
  - handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - AGENTS.md
  parecer: 'AGENTS.md permanece ponteiro unico para CLAUDE.md, ../CLAUDE.md, ../memoria/HERMES.md, .hermes.md, seq 101 e §10; apenas comprimido de 2006 para 671 B LF.'
- registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
  caminhos:
  - AGENTS.md
  - CLAUDE.md
  - GEMINI.md
  - data/system_config.json
  parecer: 'Piramide de governanca preservada; ponteiros AGENTS/GEMINI comprimidos, Stitch Design promovido no §0 e data/system_config.json ressincronizado ao nucleo minimo de 4 MCPs.'
- registros:
  - registro-2026-09-18-saneamento-token-budget-e-harmonizacao-timesfm30
  - registro-2026-12-15-links-reconciliacao
  caminhos:
  - AGENTS.md
  - GEMINI.md
  parecer: 'Links relativos validados e economia de tokens reforçada; AGENTS.md (671 B LF) e GEMINI.md (440 B LF) apontam diretamente ao canonico CLAUDE.md.'
- registros:
  - auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  - auditoria-2026-09-12-proveniencia-executavel-do-feedback
  - auditoria-2026-09-24-mcp-gateway-compartilhado-e-persistencia
  - auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  - auditoria-2026-12-02-documentos-canonicos
  - auditoria-2026-12-13-trilogia-tier1-e-realocacao-devin-1b
  - checkpoint-2026-06-14-infrastructure-hardening
  - handoff-2026-09-12-reconciliacao-calibracao-e-proveniencia
  - handoff-2026-09-22-integracao-system1-llm-dashboard
  - handoff-2026-09-25-governanca-pools-openrouter-e-impacto
  - handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor
  - handoff-2026-10-20-harmonizacao-tier1-gemini-38
  - handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
  - handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  - handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
  - handoff-2026-12-17-fleuma-casa-nod-e-pulso
  - registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
  - registro-2026-09-02-correcao-de-escala-e-timestamp-no-ledger
  - registro-2026-09-02-portao-de-calibracao-por-sessao
  - registro-2026-09-03-triade-fronteira-chico-e-concorrencia
  - registro-2026-09-05-regua-para-agente-autonomo-de-nuvem
  - registro-2026-09-07-integracao-gpt6-astra-e-retirada-do-fable
  - registro-2026-09-08-arbitragem-soberana-sobre-a-lei-de-concorrencia
  - registro-2026-09-09-saneamento-medicao-datada-identificacao-agentes
  - registro-2026-09-12-preludio-o-instrumento-que-sabia-abrir-e-nao-fechar
  - registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  - registro-2026-09-22-skill-handoff-e-calibracao
  - registro-2026-09-24-mcp-gateway-compartilhado-e-persistencia
  - registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free
  - registro-2026-09-25-skill-avaliacao-impacto-sessao
  - registro-2026-09-25-soberania-commit-push-e-staging-perpetuo
  - registro-2026-09-25-teto-de-commits-e-push-obrigatorio
  - registro-2026-11-12-anatomia-assinatura-5-campos
  - registro-2026-11-12-governanca-identidades-e-assinaturas
  - registro-2026-11-12-pool-multimodal-e-refactors-sonar
  - registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada
  - registro-2026-11-12-preferencia-devin-e-data-governanca
  - registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen
  - registro-2026-11-14-regua-graduada-familia-gemini-tier1
  - registro-2026-11-15-blindagem-calibracao-presencial-tier0
  - registro-2026-11-17-arbitragem-soberana-bypass-portao
  - registro-2026-11-17-auto-configuracao-harness-devin-swe2
  - registro-2026-11-17-fase-4-governanca-estrutural-sota
  - registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff
  - registro-2026-12-07-claude-otimizacao-classes-relogio-substrato
  - registro-2026-12-08-emenda-e-tier1-orca
  - registro-2026-12-08-relatorio-equipe-orca
  - registro-2026-12-13-devin-tier1b-e-trilogia-fronteira
  - registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  - registro-2026-12-13-trilogia-sessao-e-calibracao-seq114
  - registro-2026-12-13-trilogia-tier1-denso-e-refinamentos
  - registro-2026-12-15-deps-md032-reconciliacao
  - registro-2026-12-16-auditoria-canonicos-cosmovisao-modus-claude
  - registro-2026-12-16-claude-coletivos
  - registro-2026-12-16-claude-piramide-tier7
  - registro-2026-12-16-claude-refino-entropia
  - registro-2026-12-16-migracao-gemini-decision-2
  - registro-2026-12-16-reconciliacao-ancoras-fleuma
  - registro-2026-12-17-elevacao-insumo-consumo-e-reconciliacao
  - registro-2026-12-17-fleuma-casa-nod-e-pulso
  - registro-2026-12-20-helium-record-gate-deps-cwv-verde
  - registro-2026-12-20-helium-verificado-impacto-v2-e-matriz-fastops
  - relatorio-2026-06-16-auditoria-e-harmonizacao-v8-gold
  - taxonomia-canonica-de-documentacao-e-relatorios
  - validacao-2026-09-12-a-grade-que-nao-cabia-e-o-aviso-que-virou-bloqueio
  - validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
  caminhos:
  - CLAUDE.md
  parecer: 'Alteracao cirurgica de 2 linhas em §0 de CLAUDE.md promovendo Stitch Design (stitch_StitchMCP) e marcando stitch MCP legado/google-jules como obsoletos; numeracao, contratos e demais secoes intactos.'
- registro: registro-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic
  caminhos:
  - CLAUDE.md
  - GEMINI.md
  parecer: 'Hierarquia canonica intacta; CLAUDE.md recebeu apenas ajuste de Stitch Design em §0 e GEMINI.md foi comprimido a ponteiro enxuto.'
- registro: auditoria-2026-09-03-trabalho-do-gemini-3-8-flash
  caminhos:
  - CLAUDE.md
  - GEMINI.md
  - data/system_config.json
  parecer: 'Ajuste pontual de Stitch Design no §0, compressao de GEMINI.md e ressincronizacao aditiva de data/system_config.json sem regressao de contratos.'
- registros:
  - handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  - registro-2026-10-20-harmonizacao-tier1-e-gemini-38
  - registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
  caminhos:
  - CLAUDE.md
  - data/system_config.json
  parecer: 'Mudanca alinhada ao saneamento MCP aprovado pelo Tier 0 (Stitch Design em §0 e data/system_config.json sincronizado apos quarentena de neon/sequential-thinking/playwright/stitch).'
- registros:
  - registro-2026-09-07-padronizacao-sistemica-markdownlint
  - registro-2026-09-19-refatoracao-sonar-python-e-icm
  - registro-2026-10-31-indexacao-ssot-gemini-protocolo-chico
  - registro-2026-12-07-coherence-estado-arte-arquivados
  caminhos:
  - GEMINI.md
  parecer: 'GEMINI.md mantido valido como adaptador enxuto (440 B LF) apontando para AGENTS.md, CLAUDE.md, ../CLAUDE.md e ../nucleo/rules_ssot/kernel.md.'
- registros:
  - auditoria-2026-09-02-curadoria-mcp-e-processos-residuais
  - handoff-2026-09-02-curadoria-mcp-quarentena-e-roteamento-lazy
  - handoff-2026-09-30-expurgo-de-modelos-obsoletos-harmonizacao-qwen-e-calibracao
  - registro-2026-09-30-expurgo-de-modelos-obsoletos-e-reconciliacao-de-ancoras
  - registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  - registro-2026-11-15-laya-0432-failover-arquitetura-s1
  - registro-2026-11-15-malha-agentica-rotacao-hkcu-hklm
  - registro-2026-11-18-disjuntor-404-e-modelos-free-openrouter
  - relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - data/system_config.json
  parecer: 'data/system_config.json regenerado deterministicamente por sincronizar_nucleo.py --aplicar apos promocao de quarentena em nucleo/overlays.json.'
---

# Registro — Saneamento de Rules, MCPs e Promoção do Stitch Design

- **Objetivo:** reduzir gasto de tokens em `Rules` e `Other Customizations`, promover o plugin oficial **Stitch Design** (`stitch_StitchMCP`) no lugar do antigo `stitch` MCP e `google-jules` obsoletos, e sincronizar o núcleo compartilhado entre hospedeiros.
- **Mudanças no `Site`:** compressão de `AGENTS.md` (2006 → 671 B LF) e `GEMINI.md` (440 B LF), atualização de `CLAUDE.md` (§0) e `.agents/skills/google-stitch-design/SKILL.md` para Stitch Design, e regeneração de `data/system_config.json` via `sincronizar_nucleo.py --aplicar`.
- **Reconciliação:** 94 âncoras históricas revisadas em lote via `record_gate.py --plano-reconciliacao`.
