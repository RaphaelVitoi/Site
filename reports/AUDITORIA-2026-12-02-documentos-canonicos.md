---
id: auditoria-2026-12-02-documentos-canonicos
tipo: auditoria
escopo:
  "Site + raiz multiprojeto -- coerencia, indexacao, qualidade, merito e
  eficiencia dos documentos canonicos indexados, com remediacao aplicada no
  mesmo dia"
autor: "DeepSeek V4.1 Flash Free <noreply@deepseek.com>"
criado_em: "2026-12-02T12:00:00-03:00"
commit: HEAD
ecossistema: nexus-sota
classes:
  - interno
  - governanca
  - documentacao
caminhos:
  - CLAUDE.md
  - README.md
  - .hermes.md
  - docs/INDEX.md
  - docs/architecture/REPOSITORY_TAXONOMY.md
  - docs/governanca/CLAUDE_ANEXO_PLUGINS_E_HISTORICO.md
  - .claude/INDEX_CLAUDE.md
  - .claude/PONTEIROS.md
  - .claude/.ARQUIVE/SUPERSEDED.md
referencias_nao_resolviveis:
  - ../../CLAUDE.md
  - ../../AGENTS.md
  - ../../GEMINI.md
  - ../../WORKSPACE_INDEX.md
  - ../../COSMOVISAO_MALHA_SOTA_v8_GOLD.md
  - ../../MODUS_OPERANDI.md
  - ../../SOUL.md
  - ../../DEVIN.md
  - ../../memoria/HERMES.md
  - ../../nucleo/rules_ssot/manifest.json
  - ../../nucleo/rules_ssot/souls/devin_header.md
  - ../../nucleo/rules_ssot/souls/devin_tail.md
  - ../../scripts/ops/sync_rules_ssot.py
  - memoria/HERMES.md
  - tests/test_rules_ssot.py
  # Caminhos da raiz multiprojeto, fora do git do Site: resolvem no disco a
  # partir de `Site/reports/`, mas nao sao rastreaveis por este repositorio.
supersede: null
verificado:
  - "85 caminhos de codigo, teste e dado citados nos 22 documentos canonicos
    existem; zero ausentes."
  - "Todos os links relativos e ancoras # dos 22 documentos resolvem; o unico
    falso positivo e o placeholder file:///caminho/absoluto/nome_arquivo.py do
    MODUS_OPERANDI."
  - "Duplicacao por 12-gramas antes da remediacao: SOUL.md x DEVIN.md = 96,9%;
    raiz/CLAUDE.md x Site/CLAUDE.md = 0,7%."
  - "DEPOIS: DEVIN.md e gerado por sync_rules_ssot.py a partir de SOUL.md +
    cabecalho + pre-voo; --verificar retorna OK e verify_targets() = []."
  - "test_rules_ssot.py: 5 passed. test_governanca_agents.py +
    test_governanca_kernel_ponteiro.py + test_model_catalog.py: 30 passed."
  - "Site/.hermes.md fechou em 7.995 B contra o teto de 8.000 B do
    test_hermes_md_continua_slot_enxuto_e_integro."
  - "config/config.json tinha 2 entradas de globalPermissionGrants.allow com a
    chave Ollama em claro (linhas 2095-2096, indices 1723-1724); substituidas
    por leitura de HKCU, JSON valido e 1.832 entradas preservadas."
  - "Exposicao da chave: 77 arquivos, 536 ocorrencias (71 alvos nas superficies
    de agente + opencode.db e um .out + 4 logs do Devin em %TEMP%); substituidas
    por [REDACTED], com VACUUM nos SQLite tocados. Depois: 0 nos 71 alvos e nas
    raizes varridas. 35 SQLite com integrity_check=ok; 5 JSON/BAK validos."
  - "Schema de frontmatter medido em 626 relatorios com bloco YAML valido: os 7
    campos de CAMPOS_OBRIGATORIOS aparecem em 622; classes 597, ecossistema 576,
    caminhos 574, config_medida 557, atualizado_em 502, commit 291, supersede
    102."
nao_verificado:
  - "Rotacao no provedor: confirmada pelo Tier 0 em 2026-12-02; o agente nao
    acessou o painel do provedor, apenas mediu HKCU/HKLM e os residuos."
  - "Suite completa (suite_verde.py, cwv_gate.ps1, record_gate.py) nao
    executada; rodaram apenas os testes de governanca e de rules SSOT citados
    acima."
  - "Historico Git dos anexos nao foi comparado com git log; a auditoria mediu o
    estado atual, nao a acuracia historica."
  - "test_nucleo_compartilhado.py::test_hospedeiros_batem_com_a_fonte falha por
    divergencia pre-existente de vscode + antigravity-2.0 (pendencia
    2026-12-02), nao por esta remediacao."
revisoes_de_ancora:
  - registro: auditoria-2026-09-03-trabalho-do-gemini-3-8-flash
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/AUDITORIA-2026-09-03-trabalho-do-gemini-3-8-flash.md.
  - registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/AUDITORIA-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media.md.
  - registro: auditoria-2026-09-12-proveniencia-executavel-do-feedback
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/AUDITORIA-2026-09-12-proveniencia-executavel-do-feedback.md.
  - registro: auditoria-2026-09-22-paridade-config-identidade
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/AUDITORIA-2026-09-22-paridade-config-identidade.md.
  - registro: auditoria-2026-09-24-mcp-gateway-compartilhado-e-persistencia
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/AUDITORIA-2026-09-24-mcp-gateway-compartilhado-e-persistencia.md.
  - registro: auditoria-2026-11-09-governanca-contexto-memoria-routing-cosmovisao
    caminhos:
      - .hermes.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/AUDITORIA-2026-11-09-governanca-contexto-memoria-routing-cosmovisao.md.
  - registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
    caminhos:
      - CLAUDE.md
      - docs/INDEX.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/AUDITORIA-2026-11-18-pools-chaves-observatorio-e-roteamento.md.
  - registro: checkpoint-2026-06-14-infrastructure-hardening
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/CHECKPOINT-2026-06-14-infrastructure-hardening.md.
  - registro: handoff-2026-09-12-reconciliacao-calibracao-e-proveniencia
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/HANDOFF-2026-09-12-reconciliacao-calibracao-e-proveniencia.md.
  - registro: handoff-2026-09-22-integracao-system1-llm-dashboard
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/HANDOFF-2026-09-22-integracao-system1-llm-dashboard.md.
  - registro: handoff-2026-09-22-paridade-config-identidade
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/HANDOFF-2026-09-22-paridade-config-identidade.md.
  - registro: handoff-2026-09-25-governanca-pools-openrouter-e-impacto
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/HANDOFF-2026-09-25-governanca-pools-openrouter-e-impacto.md.
  - registro: handoff-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/HANDOFF-2026-09-29-contraste-acessibilidade-e-identidade-de-condutor.md.
  - registro: handoff-2026-10-20-harmonizacao-tier1-gemini-38
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/HANDOFF-2026-10-20-elevacao-tier1-argon-haiku55-e-reconciliacao.md.
  - registro: handoff-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/HANDOFF-2026-11-18-deps-openrouter-free-worker-hud-e-calibracao.md.
  - registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
    caminhos:
      - CLAUDE.md
      - docs/INDEX.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/HANDOFF-2026-11-18-observatorio-chaves-roteamento-e-calibracao.md.
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/HANDOFF-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao.md.
  - registro: handoff-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/HANDOFF-2026-11-26-arquitetura-gemini4-llamacpp-a2ui-antigravity-2351.md.
  - registro: registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-01-ancora-de-merge-e-instrucao-indexada.md.
  - registro: registro-2026-09-02-correcao-de-escala-e-timestamp-no-ledger
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-02-correcao-de-escala-e-timestamp-no-ledger.md.
  - registro: registro-2026-09-02-portao-de-calibracao-por-sessao
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/REGISTRO-2026-09-02-portao-de-calibracao-por-sessao.md.
  - registro: registro-2026-09-03-triade-fronteira-chico-e-concorrencia
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-03-triade-fronteira-chico-e-concorrencia.md.
  - registro: registro-2026-09-05-regua-para-agente-autonomo-de-nuvem
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-05-regua-para-agente-autonomo-de-nuvem.md.
  - registro: registro-2026-09-07-integracao-gpt6-astra-e-retirada-do-fable
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-07-integracao-gpt6-astra-e-retirada-do-fable.md.
  - registro: registro-2026-09-08-arbitragem-soberana-sobre-a-lei-de-concorrencia
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-08-arbitragem-soberana-sobre-a-lei-de-concorrencia.md.
  - registro: registro-2026-09-09-saneamento-medicao-datada-identificacao-agentes
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-09-saneamento-medicao-datada-identificacao-agentes.md.
  - registro: registro-2026-09-12-preludio-o-instrumento-que-sabia-abrir-e-nao-fechar
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-12-preludio-o-instrumento-que-sabia-abrir-e-nao-fechar.md.
  - registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias.md.
  - registro: registro-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-14-harmonizacao-canonicos-astra-luna-gemini-anthropic.md.
  - registro: registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
    caminhos:
      - docs/architecture/REPOSITORY_TAXONOMY.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada.md.
  - registro: registro-2026-09-22-skill-handoff-e-calibracao
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/REGISTRO-2026-09-22-skill-handoff-e-calibracao.md.
  - registro: registro-2026-09-24-mcp-gateway-compartilhado-e-persistencia
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-24-mcp-gateway-compartilhado-e-persistencia.md.
  - registro: registro-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-25-precedencia-economica-assinaturas-pro-e-nuvem-free.md.
  - registro: registro-2026-09-25-skill-avaliacao-impacto-sessao
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/REGISTRO-2026-09-25-skill-avaliacao-impacto-sessao.md.
  - registro: registro-2026-09-25-soberania-commit-push-e-staging-perpetuo
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-09-25-soberania-commit-push-e-staging-perpetuo.md.
  - registro: registro-2026-09-25-teto-de-commits-e-push-obrigatorio
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/REGISTRO-2026-09-25-teto-de-commits-e-push-obrigatorio.md.
  - registro: registro-2026-10-09-auditoria-governanca-e-remediacao-sota-v8-gold
    caminhos:
      - README.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-10-09-auditoria-governanca-e-remediacao-sota-v8-gold.md.
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
      - CLAUDE.md
      - README.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-10-20-elevacao-tier1-gemini-argon-claude-5-5-e-gpt-6-0.md.
  - registro: registro-2026-11-08-otimizacao-timesfm-zero-skipped-e-headings
    caminhos:
      - .claude/.ARQUIVE/SUPERSEDED.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-08-otimizacao-timesfm-zero-skipped-e-headings.md.
  - registro: registro-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado
    caminhos:
      - .hermes.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado.md.
  - registro: registro-2026-11-12-anatomia-assinatura-5-campos
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/REGISTRO-2026-11-12-anatomia-assinatura-5-campos.md.
  - registro: registro-2026-11-12-governanca-identidades-e-assinaturas
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-12-governanca-identidades-e-assinaturas.md.
  - registro: registro-2026-11-12-pool-multimodal-e-refactors-sonar
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/REGISTRO-2026-11-12-pool-multimodal-e-refactors-sonar.md.
  - registro: registro-2026-11-12-pools-chaves-reposicao-e-doc-consolidada
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-12-pools-chaves-reposicao-e-doc-consolidada.md.
  - registro: registro-2026-11-12-preferencia-devin-e-data-governanca
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-12-preferencia-devin-e-data-governanca.md.
  - registro: registro-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-14-correcao-devin-e-entrypoints-gemini-3-1-pro.md.
  - registro: registro-2026-11-14-identidade-e-governanca-gemini-4-hydrogen
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-14-identidade-e-governanca-gemini-4-hydrogen.md.
  - registro: registro-2026-11-14-regua-graduada-familia-gemini-tier1
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-14-regua-graduada-familia-gemini-tier1.md.
  - registro: registro-2026-11-15-blindagem-calibracao-presencial-tier0
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-15-blindagem-calibracao-presencial-tier0.md.
  - registro: registro-2026-11-17-arbitragem-soberana-bypass-portao
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/REGISTRO-2026-11-17-arbitragem-soberana-bypass-portao.md.
  - registro: registro-2026-11-17-auto-configuracao-harness-devin-swe2
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-17-auto-configuracao-harness-devin-swe2.md.
  - registro: registro-2026-11-17-fase-4-governanca-estrutural-sota
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/REGISTRO-2026-11-17-fase-4-governanca-estrutural-sota.md.
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
      - README.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/REGISTRO-2026-11-17-fase-5-evolucao-das-forcas-sota.md.
  - registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
    caminhos:
      - README.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real.md.
  - registro: registro-2026-11-18-escopo-causal-reteste-e-arbitragem-tier0
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-18-escopo-causal-reteste-e-arbitragem-tier0.md.
  - registro: registro-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-18-worker-hud-governanca-argon-hydrogen-e-handoff.md.
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao.md.
  - registro: registro-2026-11-21-reconciliacao-15-avisos-suspeito
    caminhos:
      - docs/architecture/REPOSITORY_TAXONOMY.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/REGISTRO-2026-11-21-reconciliacao-15-avisos-suspeito.md.
  - registro: registro-2026-11-22-icm-rules-ssot-e-roi-s1
    caminhos:
      - .hermes.md
      - CLAUDE.md
      - docs/governanca/CLAUDE_ANEXO_PLUGINS_E_HISTORICO.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/REGISTRO-2026-11-22-icm-rules-ssot-e-roi-s1.md.
  - registro: registro-2026-11-24-gpu-cuda124-llamacpp-e-sanitizacao-binarios
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-24-gpu-cuda124-llamacpp-e-sanitizacao-binarios.md.
  - registro: registro-2026-11-28-saneamento-governanca-piramide-devin-cloud
    caminhos:
      - .hermes.md
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-28-saneamento-governanca-piramide-devin-cloud.md.
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
      - .claude/INDEX_CLAUDE.md
      - .claude/PONTEIROS.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/REGISTRO-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar.md.
  - registro: relatorio-2026-06-16-auditoria-e-harmonizacao-v8-gold
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem: reports/RELATORIO-2026-06-16-auditoria-e-harmonizacao-v8-gold.md.
  - registro: validacao-2026-09-12-a-grade-que-nao-cabia-e-o-aviso-que-virou-bloqueio
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/VALIDACAO-2026-09-12-a-grade-que-nao-cabia-e-o-aviso-que-virou-bloqueio.md.
  - registro: validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
    caminhos:
      - CLAUDE.md
    parecer: >-
      Auditoria de 2026-12-02: revisao documental do caminho citado; nenhuma
      regra, contrato, numero medido ou conclusao deste registro foi alterada.
      Origem:
      reports/VALIDACAO-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa.md.
---

# Auditoria dos documentos canônicos — 2026-12-02

## Veredito

O conjunto estava tecnicamente acima da média — 85/85 caminhos citados existem,
100% dos links relativos resolvem, `§N` é endereço testado — com três
contradições que mudavam comportamento, seis documentos disputando o papel de
índice e uma credencial em texto claro no arquivo que a governança chama de
canônico. As três classes foram corrigidas na fonte; a credencial foi
rotacionada pelo Tier 0 e expurgada em 2026-12-02.

## O que foi corrigido

| #   | Achado                                                                                                                           | Correção aplicada                                                                                                                                                                                                         |
| :-- | :------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| F1  | "Nenhum harness tem tier" convivia com "Devin é condutor Tier 1" em `MODUS_OPERANDI.md` §1.5, `Site/CLAUDE.md:25` e `.hermes.md` | Três frases passaram a dizer "condutor **dos modelos** Tier 1 `swe-*`"; o tier ficou no modelo, nunca no container                                                                                                        |
| F2  | Chave Ollama em claro em `config/config.json` (2 entradas de auto-aprovação)                                                     | Literal substituído por `[Environment]::GetEnvironmentVariable('OLLAMA_API_KEY','User')`; JSON válido; chave rotacionada pelo Tier 0 e expurgada em 2026-12-02 (0 restantes); `pendencias/` fechadas                      |
| F3  | `config/config.json` era citado como fonte **e** é destino do gerador                                                            | `Site/CLAUDE.md` §8.0 e o anexo passaram a declarar: fonte = `nucleo_compartilhado.json`; `config.json` = estado aplicado, reescrito por `sincronizar_nucleo.py`                                                          |
| F4  | Quatro ordens de carga concorrentes                                                                                              | `.hermes.md` passou a declarar HERMES → CLAUDE → adaptador, citando `../AGENTS.md`; todas as variantes agora começam por HERMES                                                                                           |
| F5  | `docs/INDEX.md` dizia que a ordem de autoridade estava no `CLAUDE.md` "como a Pirâmide de 8 Tiers declara"                       | Índice declara que autoridade é `governance/KERNEL.md` e que a Pirâmide classifica **modelos**, não documentos                                                                                                            |
| F6  | Seis índices sem papel declarado                                                                                                 | `docs/INDEX.md` (documental), `INDEX_CLAUDE.md` (árvore `.claude/`), `PONTEIROS.md` (caminhos), `WORKSPACE_INDEX.md` (workspace) e `KERNEL.md` (autoridade) declaram papel e limite; cada um aponta o dono do outro papel |
| F7  | `WORKSPACE_INDEX.md` atribuía "Execution Code Policy" ao `GEMINI.md` e dizia que `Site/GEMINI.md` apontava para `../GEMINI.md`   | Duas linhas corrigidas contra o conteúdo real; o carimbo "Auditado em 2026-11-05" virou verificação de conteúdo em 2026-12-02                                                                                             |
| F8  | `README.md` promovia `routing_map.json` a canônico                                                                               | Linha passou a apontar `system_config.json` como config viva e `routing_map.json` como fallback sombreado (`CLAUDE.md` §3)                                                                                                |
| F9  | Anexo com rótulo `../../nucleo/...` e href `../../../nucleo/...`; frontmatter declarava os mesmos alvos como não resolvíveis     | Rótulos alinhados ao href; a declaração passou a explicar que são caminhos do host, fora do git do Site                                                                                                                   |
| F10 | `memoria/HERMES.md` §3 dizia "os quatro condutores" e omitia Devin/OpenCode                                                      | Passou a citar a fonte (`M.O.` §1.5) e os sete condutores, sem contagem em prosa                                                                                                                                          |
| F11 | `README.md` com versão 2026-10-09 e "Gemini 3.1" (aposentado)                                                                    | Data 2026-12-02; a linha de `llm/` deixou de enumerar modelos                                                                                                                                                             |
| F12 | `CLAUDE.md` da raiz dizia que `SOUL.md` era "compilada de `nucleo/rules_ssot/`"                                                  | Passou a distinguir: `SOUL.md` é fonte; Hermes é espelho exato; `DEVIN.md` é composição pelo mesmo compilador                                                                                                             |
| F13 | `DEVIN.md` era fork manual de `SOUL.md` (96,9% de 12-gramas iguais)                                                              | `DEVIN.md` virou alvo `soul_adapter` do manifesto: cabeçalho + corpo de `SOUL.md` + pré-voo, gerado por `sync_rules_ssot.py` e coberto por `--verificar`                                                                  |
| F14 | `.ARQUIVE/` poluía buscas com governança superada                                                                                | `SUPERSEDED.md` virou índice explícito de "arquivo morto, não é fonte", com substituto vivo por caminho                                                                                                                   |
| F15 | Dois tetos para o mesmo harness (46.000 B vs 48.000 B)                                                                           | `.hermes.md` declara: 46.000 é alvo operacional, 48.000 é limite de truncamento — folga, não divergência                                                                                                                  |
| F16 | "Antigravity 2.0" vs "2.35.1 / 2.9.0 / 1.5.17 / v0.1.24" sem dizer que são camadas                                               | `Site/CLAUDE.md` §0 declara: linha de produto `2.0`; os quatro números são builds por componente                                                                                                                          |
| F17 | `COSMOVISAO_MALHA` declarava verificação contra revisão 2026-11-25                                                               | Atualizada para a revisão vigente (2026-12-02); numeração de subtítulos da seção V corrigida (3/4 → 1/2)                                                                                                                  |
| F18 | `REPOSITORY_TAXONOMY.md` e `Site/CLAUDE.md` §9 exigiam "13 campos canônicos verificados por `record_gate.py`"                    | O portão verifica **7** (`CAMPOS_OBRIGATORIOS`); medido: 622/626 relatórios têm os 7, nenhum campo de contexto alcança 600. As duas frases passaram a separar obrigatórios de recomendados                                |

## O que não se deve quebrar

1. **`§N` é endereço testado**: `test_secoes_do_claude_sao_unicas`,
   `_monotonicas`, `test_nenhum_endereco_citado_externamente_sumiu` e
   `test_todo_ref_interno_aponta_para_secao_existente`.
2. **`KERNEL.md`**: registra o defeito medido, por que foi rebaixado, o que foi
   rejeitado e por quê; teto de 6.000 B com teste. É o padrão do conjunto.
3. **Tetos com teste**: 2.500 B (`AGENTS.md`), 8.000 B (`.hermes.md`), 6.000 B
   (`KERNEL.md`). O `.hermes.md` fechou em 7.995 B — o guarda funciona e o
   arquivo está no limite; a próxima edição precisa remover, não acrescentar.
4. **Contagem em prosa que confere**: 17 skills / 6 domínios / 6 cookbooks no
   `M.O.` batem com `skills_library/index.json → stats`.
5. **`model_catalog.json` recusa enumerar**: `aposentados._nota` delega a
   enumeração a `llm/model_registry.py`.

## Pendências que continuam abertas

- **`test_nucleo_compartilhado.py::test_hospedeiros_batem_com_a_fonte`**:
  divergência pré-existente de `vscode` e `antigravity-2.0`
  (`config/mcp_config.json`), já registrada em `pendencias/` em 2026-12-02.
- **`.hermes.md` no teto**: 7.995/8.000 B. Qualquer acréscimo exige remoção
  equivalente; o teste reprova o crescimento.

## Limites

As notas por dimensão do relatório de auditoria são juízo calibrado; as linhas
de "verificado" são medição. Não afirmei nada sobre acurácia histórica dos
anexos, sobre o corpus de `reports/` nem sobre o runtime (portas, gateway,
calibração). Verificação não executada não é aprovação.

## Encerramento do achado F2 (2026-12-02/03)

O Tier 0 confirmou a rotação das chaves para HKCU/HKLM e autorizou o expurgo dos
registros. Medição:

- **77 arquivos, 536 ocorrências** substituídas por `[REDACTED]`: 71 alvos nas
  superfícies Antigravity/Devin/backups/conversas (524 ocorrências) +
  `opencode.db` e um `.out` de shell (4) + 4 logs de download do Devin em
  `%TEMP%` (8).
- **35 SQLite** com `PRAGMA integrity_check = ok`; **5 JSON/BAK** válidos;
  contagens de linhas preservadas. Dois `state.vscdb` sem linha viva mantinham 4
  ocorrências em páginas livres, zeradas por `VACUUM`.
- Depois: **0 ocorrências** nos 71 alvos, na varredura ampla das raízes de
  agente, no storage do OpenCode e nos logs de `%TEMP%`.
- Os `.jsonl` editados continuam válidos por linha; as linhas inválidas são
  cortes de chunk, não JSON quebrado pela substituição.
- As duas pendências de superfície foram fechadas em `pendencias/` e no índice.

Risco remanescente: o host Antigravity pode regravar `config/config.json` com o
literal; a correção só sobrevive se o gerador do host gravar a referência à env.

## Estado publicado e mapa dos índices (2026-12-03)

Os dois repositórios foram publicados:

| Repositório      | Branch   | Commit     | Remoto          |
| :--------------- | :------- | :--------- | :-------------- |
| `Site`           | `master` | `9ac37b10` | `origin/master` |
| raiz `~/.gemini` | `main`   | `5c342f6`  | `origin/main`   |

### Papel de cada índice

| Documento                   | Papel                                                                   | Limite                                           |
| :-------------------------- | :---------------------------------------------------------------------- | :----------------------------------------------- |
| `docs/INDEX.md`             | índice documental do Site; delega a autoridade a `governance/KERNEL.md` | não é árvore de `.claude/` nem lista de caminhos |
| `governance/KERNEL.md`      | autoridade canônica; registra o que foi rejeitado                       | não é índice documental                          |
| `.claude/INDEX_CLAUDE.md`   | árvore do diretório `.claude/`                                          | não é autoridade                                 |
| `.claude/PONTEIROS.md`      | caminhos e ponteiros                                                    | não é índice documental                          |
| `WORKSPACE_INDEX.md` (raiz) | mapa do workspace multiprojeto                                          | não é autoridade do Site                         |

### Governança atualizada

- `Site/CLAUDE.md`: §0 separa a linha `2.0` dos builds; §8.0 declara
  `nucleo_compartilhado.json` como fonte e `config/config.json` como estado
  aplicado; §9 separa os 7 campos obrigatórios dos campos de contexto.
- `.hermes.md`: ordem HERMES → CLAUDE → adaptador; 46.000 B é alvo e 48.000 B é
  limite; fechou em 7.995 B.
- `MODUS_OPERANDI.md` §1.5: tier é do modelo, não do harness; os sete condutores
  são citados da fonte.
- `DEVIN.md`: gerado de `SOUL.md` pelo alvo `soul_adapter`; `--verificar` OK.
- `README.md`: `routing_map.json` é fallback; `system_config.json` é a config
  viva.
- `REPOSITORY_TAXONOMY.md`: 7 campos obrigatórios verificados por
  `record_gate.py`, não 13.
- `COSMOVISAO_MALHA_SOTA_v8_GOLD.md`: revisão vigente de 2026-12-02.
- `CLAUDE_ANEXO_PLUGINS_E_HISTORICO.md`: rótulos do host alinhados aos hrefs;
  `referencias_nao_resolviveis` explicadas como caminhos do host.

### Verificação publicada

- `test_governanca_agents` + `test_governanca_kernel_ponteiro` +
  `test_model_catalog`: **30 passed**.
- `tests/test_rules_ssot.py`: **5 passed**.
- Portão de âncoras e portão de registro: **aprovados** no pre-commit do Site.
- Links dos 19 documentos alterados: **0 quebrados**.
- Varredura da chave: **77 arquivos, 536 ocorrências, 0 restantes**.
- `.hermes.md`: **7.995 / 8.000 B**.

### Notas pós-remediação

| Dimensão   |   Antes |  Depois |        Δ | Base da nota                                                                                                                                             |
| :--------- | ------: | ------: | -------: | :------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Coerência  |     6,5 |     9,0 |     +2,5 | 18 achados fechados; tier/modelo, fonte/estado, ordem de carga e 7 campos agora dizem a mesma coisa. Desconto: o host ainda pode regravar `config.json`. |
| Indexação  |     7,0 |     9,0 |     +2,0 | Cinco índices com papel declarado; 85/85 caminhos; 0 links quebrados; 65 âncoras. Desconto: a navegação continua distribuída por cinco documentos.       |
| Qualidade  |     8,5 |     9,0 |     +0,5 | 30 + 5 testes; portões aprovados; frontmatter de 14 campos; 0 links quebrados. Desconto: suíte completa e acurácia histórica não medidas.                |
| Mérito     |     8,5 |     9,0 |     +0,5 | Remediação substancial: contradições que mudavam comportamento e credencial em claro, não só forma. Desconto: risco externo do host.                     |
| Eficiência |     6,0 |     7,5 |     +1,5 | `DEVIN.md` virou fonte única gerada; papéis separados; 46k/48k. Desconto: `.hermes.md` em 7.995/8.000 B, sem folga.                                      |
| **Média**  | **7,3** | **8,7** | **+1,4** | Juízo calibrado sobre a medição acima; não é média de testes.                                                                                            |

### Pendências e riscos

- `.hermes.md` no teto: a próxima edição precisa remover, não acrescentar.
- `test_nucleo_compartilhado.py::test_hospedeiros_batem_com_a_fonte` falha por
  divergência pré-existente de `vscode` + `antigravity-2.0`.
- O host Antigravity pode regravar o literal em `config/config.json`.
- Caches de navegador e arquivos binários de `%TEMP%` não foram varridos; a
  varredura de `%TEMP%` cobriu 46.813 arquivos de texto/SQLite.
