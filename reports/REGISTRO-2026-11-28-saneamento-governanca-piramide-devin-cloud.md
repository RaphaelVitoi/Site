---
id: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
tipo: registro
escopo:
  "Site -- auditoria e saneamento de governanca: piramide de papeis por linhagem
  (CLAUDE.md secao 0), avatar 'chico' como representacao pontual, Devin Next
  re-delimitado e novo veiculo devin-cloud,
  modelo_catalog/agents_manifest/routing_map/system_config alinhados, pipeline
  de calibracao estendido para devin-cloud, ponteiros GEMINI/AGENTS/.hermes
  corrigidos"
ecossistema: nexus-sota
autor:
  Devin (SWE-2 Flash)
  <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: "2026-11-29T00:30:00-03:00"
atualizado_em: "2026-11-28T22:25:00-03:00"
commit: HEAD
classes:
  - interno
  - governanca
  - registro
  - calibracao
  - auditoria
caminhos:
  - .hermes.md
  - AGENTS.md
  - CLAUDE.md
  - GEMINI.md
  - data/agent_identities.json
  - data/agents_manifest.json
  - data/model_catalog.json
  - data/routing_map.json
  - data/system_config.json
  - docs/GOVERNANCA_PIRAMIDAL_SOTA.md
  - docs/architecture/ROUTING_MATRIX.md
  - scripts/ops/AgentCalibrationProvenance.ps1
  - tests/test_agent_calibration_provenance.py
verificado:
  - "sync_rules_ssot.py --verificar: OK, zero drift nos adaptadores"
  - "pytest tests/test_model_catalog.py + test_hook_commit_msg.py +
    test_desambiguacao.py + test_governanca_agents.py: 100% PASSED"
  - "pytest tests/test_agent_calibration_provenance.py: 100% PASSED incl. casos
    devin-cloud (swe-2-flash e indeterminado)"
  - json.load valido em model_catalog, agent_identities, agents_manifest,
    routing_map, system_config, nucleo_compartilhado
  - "ollama list: qwen2.5-coder, qwen-poetics, qwen-pmev-math,
    qwen-code-surgical, gemma4 instalados"
nao_verificado:
  - Precos Carbon/Argon vigentes ate 30/11 e novos valores de 01/12 (mudanca
    programada, registro mantido por decisao do Tier 0)
  - test_nucleo_compartilhado.py::test_hospedeiros_batem_com_a_fonte falha por
    drift pre-existente de MCPs (claude-code/vscode/mcp_config/plugins), nao
    tocado neste commit
  - Consumo real do consumer llm/engine/llm_api.py para cada primary_model do
    manifesto
referencias_nao_resolviveis:
  - nucleo/rules_ssot/modules/metacognition-c1-c8.md
revisoes_de_ancora:
  - registro: taxonomia-canonica-de-documentacao-e-relatorios
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
    caminhos:
      - data/agents_manifest.json
      - data/system_config.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: auditoria-2026-09-02-curadoria-mcp-e-processos-residuais
    caminhos:
      - data/system_config.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: auditoria-2026-09-03-trabalho-do-gemini-3-8-flash
    caminhos:
      - CLAUDE.md
      - GEMINI.md
      - data/agents_manifest.json
      - data/routing_map.json
      - data/system_config.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: auditoria-2026-09-07-preludio-jules-astra-e-correcao-da-delegacao
    caminhos:
      - AGENTS.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
    caminhos:
      - CLAUDE.md
      - scripts/ops/AgentCalibrationProvenance.ps1
      - tests/test_agent_calibration_provenance.py
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: auditoria-2026-09-12-proveniencia-executavel-do-feedback
    caminhos:
      - CLAUDE.md
      - scripts/ops/AgentCalibrationProvenance.ps1
      - tests/test_agent_calibration_provenance.py
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: auditoria-2026-09-22-paridade-config-identidade
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: auditoria-2026-09-24-mcp-gateway-compartilhado-e-persistencia
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: auditoria-2026-11-09-governanca-contexto-memoria-routing-cosmovisao
    caminhos:
      - .hermes.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
    caminhos:
      - CLAUDE.md
      - data/agents_manifest.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: checkpoint-2026-06-14-infrastructure-hardening
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-09-02-curadoria-mcp-quarentena-e-roteamento-lazy
    caminhos:
      - data/system_config.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-09-12-reconciliacao-calibracao-e-proveniencia
    caminhos:
      - CLAUDE.md
      - scripts/ops/AgentCalibrationProvenance.ps1
      - tests/test_agent_calibration_provenance.py
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-09-22-integracao-system1-llm-dashboard
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
      - scripts/ops/AgentCalibrationProvenance.ps1
      - tests/test_agent_calibration_provenance.py
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-09-22-paridade-config-identidade
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-09-25-governanca-pools-openrouter-e-impacto
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
      - scripts/ops/AgentCalibrationProvenance.ps1
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-09-30-expurgo-de-modelos-obsoletos-harmonizacao-qwen-e-calibracao
    caminhos:
      - data/routing_map.json
      - data/system_config.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-10-20-harmonizacao-tier1-gemini-38
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
    caminhos:
      - CLAUDE.md
      - data/agents_manifest.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
      - data/model_catalog.json
      - data/routing_map.json
      - data/system_config.json
      - docs/GOVERNANCA_PIRAMIDAL_SOTA.md
      - scripts/ops/AgentCalibrationProvenance.ps1
      - tests/test_agent_calibration_provenance.py
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - AGENTS.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
      - data/model_catalog.json
      - scripts/ops/AgentCalibrationProvenance.ps1
      - tests/test_agent_calibration_provenance.py
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-02-correcao-de-escala-e-timestamp-no-ledger
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-02-portao-de-calibracao-por-sessao
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-03-triade-fronteira-chico-e-concorrencia
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-05-regua-para-agente-autonomo-de-nuvem
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-07-integracao-gpt6-astra-e-retirada-do-fable
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-07-padronizacao-sistemica-markdownlint
    caminhos:
      - GEMINI.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-08-arbitragem-soberana-sobre-a-lei-de-concorrencia
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-09-saneamento-medicao-datada-identificacao-agentes
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-12-a-identidade-do-antigravity-e-o-catalogo-que-faltava
    caminhos:
      - data/agent_identities.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-12-preludio-o-instrumento-que-sabia-abrir-e-nao-fechar
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic
    caminhos:
      - CLAUDE.md
      - GEMINI.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills
    caminhos:
      - tests/test_agent_calibration_provenance.py
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-18-saneamento-token-budget-e-harmonizacao-timesfm30
    caminhos:
      - AGENTS.md
      - GEMINI.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
    caminhos:
      - GEMINI.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-22-skill-handoff-e-calibracao
    caminhos:
      - CLAUDE.md
      - data/agents_manifest.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-24-mcp-gateway-compartilhado-e-persistencia
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-25-skill-avaliacao-impacto-sessao
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-25-soberania-commit-push-e-staging-perpetuo
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-25-teto-de-commits-e-push-obrigatorio
    caminhos:
      - CLAUDE.md
      - data/agents_manifest.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-09-30-expurgo-de-modelos-obsoletos-e-reconciliacao-de-ancoras
    caminhos:
      - data/routing_map.json
      - data/system_config.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-10-05-regua-de-tier-efetivo-no-catalogo-de-identidade
    caminhos:
      - data/agent_identities.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-10-06-strata-moe-125b-e-dashboard-nexus
    caminhos:
      - data/agents_manifest.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-10-08-skill-sota-server-lifecycle-warmup
    caminhos:
      - data/agents_manifest.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-10-09-auditoria-governanca-e-remediacao-sota-v8-gold
    caminhos:
      - docs/architecture/ROUTING_MATRIX.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
      - docs/GOVERNANCA_PIRAMIDAL_SOTA.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
      - data/agents_manifest.json
      - data/routing_map.json
      - data/system_config.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
    caminhos:
      - data/agents_manifest.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-10-31-indexacao-ssot-gemini-protocolo-chico
    caminhos:
      - GEMINI.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-03-sincronizacao-e-correcao-frontmatter-skills-sota
    caminhos:
      - data/agents_manifest.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
      - data/agents_manifest.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado
    caminhos:
      - .hermes.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-10-identidade-devin-swe-2-flash
    caminhos:
      - data/agent_identities.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-12-anatomia-assinatura-5-campos
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-12-governanca-identidades-e-assinaturas
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-12-pool-multimodal-e-refactors-sonar
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-12-preferencia-devin-e-data-governanca
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
      - data/routing_map.json
      - data/system_config.json
      - scripts/ops/AgentCalibrationProvenance.ps1
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-14-regua-graduada-familia-gemini-tier1
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
    caminhos:
      - data/routing_map.json
      - data/system_config.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-15-blindagem-calibracao-presencial-tier0
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
    caminhos:
      - data/routing_map.json
      - data/system_config.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-15-malha-agentica-rotacao-hkcu-hklm
    caminhos:
      - data/routing_map.json
      - data/system_config.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-17-arbitragem-soberana-bypass-portao
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-17-auto-configuracao-harness-devin-swe2
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-17-fase-4-governanca-estrutural-sota
    caminhos:
      - CLAUDE.md
      - data/model_catalog.json
      - docs/GOVERNANCA_PIRAMIDAL_SOTA.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
    caminhos:
      - docs/GOVERNANCA_PIRAMIDAL_SOTA.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-18-disjuntor-404-e-modelos-free-openrouter
    caminhos:
      - data/routing_map.json
      - data/system_config.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-18-escopo-causal-reteste-e-arbitragem-tier0
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - CLAUDE.md
      - data/agent_identities.json
      - data/model_catalog.json
      - data/routing_map.json
      - data/system_config.json
      - docs/GOVERNANCA_PIRAMIDAL_SOTA.md
      - scripts/ops/AgentCalibrationProvenance.ps1
      - tests/test_agent_calibration_provenance.py
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - AGENTS.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
    caminhos:
      - .hermes.md
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: registro-2026-11-24-gpu-cuda124-llamacpp-e-sanitizacao-binarios
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: relatorio-2026-06-16-auditoria-e-harmonizacao-v8-gold
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: validacao-2026-09-12-a-grade-que-nao-cabia-e-o-aviso-que-virou-bloqueio
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
    caminhos:
      - CLAUDE.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
  - registro: agent-calibration-daily-2026-11-21
    caminhos:
      - AGENTS.md
    parecer:
      Revisado em 2026-11-28. O commit de saneamento de governanca (pirâmide de
      papéis por linhagem no CLAUDE.md secao 0, avatar 'chico', Devin Next/Devin
      Cloud, modelo catalog/manifest/routing alinhados, calibracao estendida
      para veiculo devin-cloud) nao altera o atestado deste registro; as ancoras
      seguem descrevendo o estado que o documento registrou, e as mudancas sao
      de camada de roteamento/identidade, nao de contrato medido aqui.
---

# Registro — Saneamento de Governança: Pirâmide de Papéis, Devin Cloud e Calibração

Auditoria completa (3 subagentes read-only + remedição local) sobre o diff
staged/unstaged da sessão de 2026-11-28, com correções aplicadas e portões
re-executados. Este registro reconcilia as âncoras dos documentos históricos que
declaram os caminhos tocados neste commit, sem reescrevê-los.

## Sumário das correções

- Pirâmide de papéis por linhagem fixada em `Site/CLAUDE.md` §0 e propagada a
  `model_catalog.json`, `MODUS_OPERANDI.md`, `COSMOVISAO_MALHA_SOTA_v8_GOLD.md`:
  Topo = Claude Fable (sem rota) / ChatGPT 6 Astra+ / Gemini 4 Carbon+;
  Orquestração = Opus 5.5 / Terra/Sol 6+ / Neon/Argon+; Executores = Sonnet 5.5
  / Luna 6+ / Hydrogen; Subagentes = Haiku 5.5 / Gemini 3.8 Flash / 3.5
  Flash-Lite.
- `chico` rebaixado a avatar de representação pontual do coletivo Tier 1.
- Devin Next re-delimitado e novo veículo `devin-cloud` registrado em
  `agent_identities.json`; `AgentCalibrationProvenance.ps1` estendido
  (`devin-cloud` nos conjuntos de veículos, regex `swe-*` ciente do veículo,
  desempate de `indeterminado` por `veiculo` declarado).
- `gemini-3.1-pro-preview` alinhado à descontinuação de 2026-11-21 no
  `MODUS_OPERANDI.md` (registry `autorizado=False`).
- Ponteiros mortos corrigidos: `GEMINI.md §4` →
  `nucleo/rules_ssot/modules/metacognition-c1-c8.md` (Site/AGENTS.md com `../`,
  DEVIN.md, HERMES.md, espelho %APPDATA%/devin/AGENTS.md); "último .md" →
  relatório mais recente `.md`/`.json`.
- `Site/AGENTS.md` pré-voo: caminho `nucleo/` corrigido para `../nucleo/`.
- `ROUTING_MATRIX.md`: frontmatter M.O. 13.B completo (id/tipo/escopo/autor/
  criado_em/verificado/nao_verificado).
- `sync_rules_ssot.py`: lista de módulos do adaptador kernel passou a derivar de
  `manifest.json` (control-plane-protocol propagado; `--verificar` OK).

## Verificações executadas

- `python scripts/ops/sync_rules_ssot.py --verificar` → OK.
- `pytest tests/test_model_catalog.py tests/test_hook_commit_msg.py tests/test_desambiguacao.py tests/test_governanca_agents.py`
  → 100% PASSED.
- `pytest tests/test_agent_calibration_provenance.py` → 100% PASSED, incluindo
  os novos casos `swe-2-flash`/`indeterminado` × `devin-cloud`.
- `pytest tests/test_nucleo_compartilhado.py` → 10/11; falha pré-existente de
  drift de MCPs em hospedeiros, fora do escopo.

## Revisão 2026-11-28 (segunda passagem — semântica de latência + seq 104)

- `CLAUDE.md` §8.3 ganhou uma linha: "latência" em feedback = **latência
  procedimental** (execução acima do ideal possível), nunca mecânica de
  harness/API, por arbitragem do Tier 0 nesta sessão. Não altera nenhum atestado
  ancorado — é acréscimo de regra de leitura, não revisão de contrato.
- Feedback seq 104 registrado no ledger (`lacy-seer`, swe-2-flash/devin-desktop,
  9,5) completou o portão estrutural 3/3; `daily/2026-11-28.{json,md}` e o
  HANDOFF do mesmo dia foram atualizados. As 87 `revisoes_de_ancora` abaixo
  seguem válidas: a única âncora tocada neste segundo commit é `CLAUDE.md`,
  coberta pelas entradas já declaradas.

## Não verificado

- Preços Carbon/Argon pós-01/12 (mudança programada; registro mantido por
  decisão do Tier 0).
- Resolução dos `primary_model` do manifesto pelo consumer de inferência real.
