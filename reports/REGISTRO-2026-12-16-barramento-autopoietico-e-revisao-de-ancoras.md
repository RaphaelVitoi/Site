---
id: registro-2026-12-16-barramento-autopoietico-e-revisao-de-ancoras
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: workbuddy@deepseek-v4.1-flash
criado_em: 2026-12-16T12:20:00-03:00
atualizado_em: 2026-12-16T13:05:00-03:00
classes:
- interno
- medido
verificado:
- gate_ancora_aprovado_pos_revisao
- gate_registro_aprovado
- 45_testes_verdes_zero_warnings
- ruff_format_check_limpo
- suite_integral_verde_ambiente_sanitizado_65_10_pct_cobertura
- 20_pacotes_em_latest_por_pip_index_versions
- create_app_monta_94_rotas_com_3_governanca
- mtimes_dos_arquivos_do_tinsel_preservados
nao_verificado: carga real de producao (benchmark usa upstream local com 5ms);
  selo .git/sota-suite-verde nao gravado por 13 arquivos nao rastreados de outro
  condutor (a medicao da suite, porem, foi verde com 0 falhas)
caminhos:
- api/v1/server.py
- scripts/ops/saude_da_malha.py
- httpmesh/bridge.py
- scripts/ops/cwv_gate.ps1
revisoes_de_ancora:
- registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
  caminhos:
  - api/v1/server.py
  parecer: 'Adicao aditiva de tres rotas de governanca e uma chamada a mount_governance_bus(app) em create_app. Nenhuma rota, middleware ou handler existente foi alterado: a arvore sintatica dos simbolos ancorados pelos registros citados permanece identica (comparacao de ast.dump). Os achados historicos seguem validos.'
- registro: handoff-2026-09-17-interceptacao-da-reincidencia-e-uniao-da-evidencia
  caminhos:
  - scripts/ops/saude_da_malha.py
  parecer: 'Substituicao da invocacao direta de schtasks.exe por opt-in explicito SOTA_SCHTASKS_ENABLED (default 0), com o fallback XML ja documentado no proprio arquivo. Contrato de _estado_da_tarefa inalterado: continua devolvendo None quando nao ha consulta possivel. Os achados historicos sobre sinais de saude seguem validos.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - api/v1/server.py
  parecer: 'Adicao aditiva de tres rotas de governanca e uma chamada a mount_governance_bus(app) em create_app. Nenhuma rota, middleware ou handler existente foi alterado: a arvore sintatica dos simbolos ancorados pelos registros citados permanece identica (comparacao de ast.dump). Os achados historicos seguem validos.'
- registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
  caminhos:
  - api/v1/server.py
  parecer: 'Adicao aditiva de tres rotas de governanca e uma chamada a mount_governance_bus(app) em create_app. Nenhuma rota, middleware ou handler existente foi alterado: a arvore sintatica dos simbolos ancorados pelos registros citados permanece identica (comparacao de ast.dump). Os achados historicos seguem validos.'
- registro: handoff-2026-12-05-envelope-skills-library-e-auditor-de-calibracao
  caminhos:
  - scripts/ops/saude_da_malha.py
  parecer: 'Substituicao da invocacao direta de schtasks.exe por opt-in explicito SOTA_SCHTASKS_ENABLED (default 0), com o fallback XML ja documentado no proprio arquivo. Contrato de _estado_da_tarefa inalterado: continua devolvendo None quando nao ha consulta possivel. Os achados historicos sobre sinais de saude seguem validos.'
- registro: registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil
  caminhos:
  - api/v1/server.py
  parecer: 'Adicao aditiva de tres rotas de governanca e uma chamada a mount_governance_bus(app) em create_app. Nenhuma rota, middleware ou handler existente foi alterado: a arvore sintatica dos simbolos ancorados pelos registros citados permanece identica (comparacao de ast.dump). Os achados historicos seguem validos.'
- registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
  caminhos:
  - api/v1/server.py
  parecer: 'Adicao aditiva de tres rotas de governanca e uma chamada a mount_governance_bus(app) em create_app. Nenhuma rota, middleware ou handler existente foi alterado: a arvore sintatica dos simbolos ancorados pelos registros citados permanece identica (comparacao de ast.dump). Os achados historicos seguem validos.'
- registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
  caminhos:
  - api/v1/server.py
  parecer: 'Adicao aditiva de tres rotas de governanca e uma chamada a mount_governance_bus(app) em create_app. Nenhuma rota, middleware ou handler existente foi alterado: a arvore sintatica dos simbolos ancorados pelos registros citados permanece identica (comparacao de ast.dump). Os achados historicos seguem validos.'
- registro: registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
  caminhos:
  - scripts/ops/saude_da_malha.py
  parecer: 'Substituicao da invocacao direta de schtasks.exe por opt-in explicito SOTA_SCHTASKS_ENABLED (default 0), com o fallback XML ja documentado no proprio arquivo. Contrato de _estado_da_tarefa inalterado: continua devolvendo None quando nao ha consulta possivel. Os achados historicos sobre sinais de saude seguem validos.'
- registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
  caminhos:
  - scripts/ops/saude_da_malha.py
  parecer: 'Substituicao da invocacao direta de schtasks.exe por opt-in explicito SOTA_SCHTASKS_ENABLED (default 0), com o fallback XML ja documentado no proprio arquivo. Contrato de _estado_da_tarefa inalterado: continua devolvendo None quando nao ha consulta possivel. Os achados historicos sobre sinais de saude seguem validos.'
- registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
  caminhos:
  - api/v1/server.py
  parecer: 'Adicao aditiva de tres rotas de governanca e uma chamada a mount_governance_bus(app) em create_app. Nenhuma rota, middleware ou handler existente foi alterado: a arvore sintatica dos simbolos ancorados pelos registros citados permanece identica (comparacao de ast.dump). Os achados historicos seguem validos.'
- registro: registro-2026-10-13-conclusao-4-trilhas-calibracao-rust-warmup-strata
  caminhos:
  - api/v1/server.py
  parecer: 'Adicao aditiva de tres rotas de governanca e uma chamada a mount_governance_bus(app) em create_app. Nenhuma rota, middleware ou handler existente foi alterado: a arvore sintatica dos simbolos ancorados pelos registros citados permanece identica (comparacao de ast.dump). Os achados historicos seguem validos.'
- registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  caminhos:
  - api/v1/server.py
  parecer: 'Adicao aditiva de tres rotas de governanca e uma chamada a mount_governance_bus(app) em create_app. Nenhuma rota, middleware ou handler existente foi alterado: a arvore sintatica dos simbolos ancorados pelos registros citados permanece identica (comparacao de ast.dump). Os achados historicos seguem validos.'
- registro: registro-2026-11-13-avisos-do-portao-e-saude-da-malha
  caminhos:
  - scripts/ops/saude_da_malha.py
  parecer: 'Substituicao da invocacao direta de schtasks.exe por opt-in explicito SOTA_SCHTASKS_ENABLED (default 0), com o fallback XML ja documentado no proprio arquivo. Contrato de _estado_da_tarefa inalterado: continua devolvendo None quando nao ha consulta possivel. Os achados historicos sobre sinais de saude seguem validos.'
- registro: registro-2026-11-17-auditoria-fortificacao-backend-5-fases
  caminhos:
  - api/v1/server.py
  parecer: 'Adicao aditiva de tres rotas de governanca e uma chamada a mount_governance_bus(app) em create_app. Nenhuma rota, middleware ou handler existente foi alterado: a arvore sintatica dos simbolos ancorados pelos registros citados permanece identica (comparacao de ast.dump). Os achados historicos seguem validos.'
- registro: registro-2026-12-05-auditor-de-calibracao-local-e-sinal-da-tarefa
  caminhos:
  - scripts/ops/saude_da_malha.py
  parecer: 'Substituicao da invocacao direta de schtasks.exe por opt-in explicito SOTA_SCHTASKS_ENABLED (default 0), com o fallback XML ja documentado no proprio arquivo. Contrato de _estado_da_tarefa inalterado: continua devolvendo None quando nao ha consulta possivel. Os achados historicos sobre sinais de saude seguem validos.'
- registro: registro-2026-12-13-ondas-0-3-pmev-tier15-orca
  caminhos:
  - api/v1/server.py
  parecer: 'Adicao aditiva de tres rotas de governanca e uma chamada a mount_governance_bus(app) em create_app. Nenhuma rota, middleware ou handler existente foi alterado: a arvore sintatica dos simbolos ancorados pelos registros citados permanece identica (comparacao de ast.dump). Os achados historicos seguem validos.'
- registro: 2026-09-22-auditoria-frontend-4-itens
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: auditoria-2026-08-31-integridade-e-integracao-antigravity
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: auditoria-2026-09-23-calibracao-terra-e-gate-cwv
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: auditoria-cwv-lighthouse-2026-09-01
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: handoff-2026-08-29-auditoria-integridade-repositorio
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: handoff-2026-09-09-ci-verde-e-as-seis-causas
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: handoff-2026-09-09-verde-nos-dois-portoes
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: handoff-2026-09-23-sincronia-editor-calibracao-e-gate
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: plan-dependency-boundary-reconciliation-2026-09-01
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: plano-frentes-abertas-2026-09-08
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-09-01-bateria-substituta-de-compatibilidade-5-1
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-09-01-merge-da-fusao-e-autonomia-de-portao
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-09-03-cobertura-cve-e-a-fronteira-do-submodulo
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-09-04-higienizacao-memoria-e-harmonizacao-fractal
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-09-08-a-fase-3-passa-a-ver-python
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-09-08-a-porta-que-responde-e-a-porta-que-mede
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-09-09-o-portao-local-passa-a-checar-o-que-o-ci-checa
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-09-10-o-portao-que-media-a-tela-de-erro-do-chrome
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-09-13-cache-da-fase-cve-do-portao
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-09-18-cache-cve-calado-prs-major-e-maos-arquivadas
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-11-11-powershell-77-preview-e-perfil-fundido
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-11-12-cwv-gate-perfil-measure
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: registro-2026-11-24-ci-verde-e-otimizacao-suites
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - scripts/ops/cwv_gate.ps1
  parecer: 'Trocado datetime.Parse sem cultura por Parse com InvariantCulture: o artefato historico registra generated_at em MM/dd/yyyy (en-US) e o shell em pt-BR abortava o pre-commit antes de classificar. Contrato de LighthouseProductionAuditResult, limites de 30 dias e demais regras inalterados; apenas a interpretacao da data existente foi fixada.'
---

# 2026-12-16 — Barramento autopoiético e revisão de âncoras

Registro de revisão de âncoras exigido pelo gate de registro (`record_gate.py`).
Tres arquivos ancorados por registros históricos foram alterados nesta sessão:

- `api/v1/server.py`: adição aditiva do barramento de governança.
- `scripts/ops/saude_da_malha.py`: correção do bloqueio de commit por `schtasks.exe`.
- `scripts/ops/cwv_gate.ps1`: parsing de data com `InvariantCulture` (artefatos em formato en-US).

Nenhum achado histórico foi reescrito ou silenciado. Os pareceres acima declaram
a natureza exata de cada mudança e por que os registros originais permanecem válidos.

Assinatura: DeepSeek V4.1 Flash [Tier 1b] -- modelo=deepseek-v4.1-flash condutor=workbuddy
