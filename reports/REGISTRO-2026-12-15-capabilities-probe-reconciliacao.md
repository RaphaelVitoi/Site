---
id: registro-2026-12-15-capabilities-probe-reconciliacao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-15T19:04:46-03:00"
atualizado_em: "2026-12-15T19:04:46-03:00"
classes:
  - interno
  - medido
verificado:
  - "diff deste commit (probe de weights por engine no handler + badge/probe no painel) conferido contra os 26 registros ancora revisados; pytest registry+parity 13 passed e jest painel/capabilities/laya 34 passed na sessao"
nao_verificado:
  - "commit seguinte (raiz-multiprojeto) fora deste registro; sondagem de pesos e presenca em cache/pacote, nao carga de modelo"
caminhos:
  - api/v1/handlers.py
  - tests/test_engine_capability_registry.py
  - frontend/src/components/analytics/EngineCapabilitiesPanel.tsx
revisoes_de_ancora:
  - registro: auditoria-2026-10-08-integralidade-backend
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: auditoria-2026-11-18-pools-chaves-observatorio-e-roteamento
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
    caminhos:
      - tests/test_engine_capability_registry.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (registry test ganha contrato do weights_probe por engine sem sobrescrever a declaracao estatica), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: handoff-2026-09-19-documentos-loopback-sonar-e-download
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: handoff-2026-09-22-integracao-system1-llm-dashboard
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: handoff-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: handoff-2026-11-18-observatorio-chaves-roteamento-e-calibracao
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-01-fronteira-http-e-portao-independente-de-perfil
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-07-procedencia-do-timesfm-e-json-do-cli
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-08-auditoria-de-tipagem-e-recorte-do-fingerprint
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-09-appkey-lida-por-string-e-a-fronteira-de-autoridade
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-12-teoria-canonica-chen-janda-e-convergencia-cfr
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-13-contrato-de-capacidades-e-paridade-de-engines
    caminhos:
      - api/v1/handlers.py
      - tests/test_engine_capability_registry.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: weights_probe por engine no handler, sem download/carga e sem sobrescrever a declaracao estatica; registry test cobre o contrato), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
    caminhos:
      - tests/test_engine_capability_registry.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (registry test ganha contrato do weights_probe por engine sem sobrescrever a declaracao estatica), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-19-loopback-e-visualizador-pdf-chrome
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-19-universal-document-viewer-e-seguranca-csp-pdf
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-10-19-saneamento-sonarqube-timesfm-e-a11y
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-10-19-verificacao-neural-timesfm-e-evolucao-ecossistema
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-11-17-fase-3-backend-estrutural-sota
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
  - registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
    caminhos:
      - api/v1/handlers.py
    parecer:
      "Revisao append-only/corretiva de 2026-12-15 (probe de capabilities: handle_engine_capabilities reporta weights_probe barato por engine — find_spec + snapshot em cache HF local, sem download/carga — sem sobrescrever a declaracao estatica runtime_availability), revisada contra o diff deste commit; o achado historico segue ancorado nos mesmos caminhos."
---

# Registro 2026-12-15 — capabilities probe: reconciliacao de ancoras

Commit do probe de weights por engine em
`handle_engine_capabilities` + badge/probe medido no painel, com
reconciliacao append-only dos registros ancora vigentes tocados
pelo diff.
