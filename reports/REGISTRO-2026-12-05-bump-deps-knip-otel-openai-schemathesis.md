---
id: registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis
tipo: registro
escopo:
  Site -- bump de dependencias apontadas pela auditoria uv-pypi (schemathesis,
  opentelemetry-sdk, opentelemetry-exporter-otlp, openai, knip),
  ressincronizacao de uv.lock e package-lock.json e harmonizacao da equacao E
  v8.1 em .claude/GOVERNANCA/COSMOVISAO.md
ecossistema: nexus-sota
autor: DeepSeek V4.1 Flash Free <noreply@deepseek.com>
criado_em: "2026-12-05T08:41:00-03:00"
atualizado_em: "2026-12-05T09:30:00-03:00"
commit: HEAD
classes:
  - interno
  - registro
  - dependencias
  - governanca
caminhos:
  - .claude/GOVERNANCA/COSMOVISAO.md
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  - reports/REGISTRO-2026-12-05-bump-deps-knip-otel-openai-schemathesis.md
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  python: 3.14.9
  so: Windows
  condutor: DeepSeek V4.1 Flash Free
  veiculo: opencode
  tier: 1
  supervisao: assistida
  data_das_medicoes: "2026-12-05"
verificado:
  - "uv lock: 14 pacotes atualizados (jsonschema-rs 0.64.1, openai 3.65.0,
    opentelemetry-api/sdk/exporter-otlp 1.46.1, opentelemetry-proto 1.46.1,
    semantic-conventions 0.67b1, schemathesis 4.35.0, exporter-otlp-common
    0.67b1, exporter-http-transport 0.67b1); uv lock --check sem divergencia."
  - "uv sync --all-groups --all-extras --frozen: 14 pacotes instalados no .venv,
    nexus-orchestrator 0.2.0 ressincronizado."
  - "Import smoke no .venv novo: opentelemetry.sdk (+trace, +metrics), exporter
    OTLP HTTP, openai 3.65.0, schemathesis 4.35.0 e anthropic 2.17.0 --
    IMPORTS_OK."
  - "npm install --package-lock-only --ignore-scripts: knip 6.51.1 e
    @oxc-project/types 0.161.0 no lock; npm audit --audit-level=low: found 0
    vulnerabilities."
  - "npm run python:audit (pip-audit): No known vulnerabilities found, 5
    ignored; nexus-orchestrator fora do PyPI, nao auditavel."
  - "Versoes conferidas contra os index antes de escrever: PyPI schemathesis
    4.35.0, opentelemetry-sdk 1.46.1, opentelemetry-exporter-otlp 1.46.1, openai
    3.65.0; npm knip 6.51.1 -- os quatro pisos batem com a ultima publicacao."
  - "COSMOVISAO.md conferida contra o canonico
    ../COSMOVISAO_MALHA_SOTA_v8_GOLD.md (v8.1, 2026-12-05): P_eff saturado,
    eta_SNR, lambda 0.5, beta 0.25, piso 10/10 E>=1.30 com A>=0.75 e aritmetica
    1.30625, tau_tier e veto de mutacao fora do Target Lock -- identicos."
  - "OpenTelemetry 1.46.1 introduziu um DeprecationWarning upstream
    (opentelemetry._logs, importado por fastapi.telemetry): 6 warnings novos
    medidos na suite. Filtro por MENSAGEM acrescentado a filterwarnings em
    pyproject.toml e remedido: 0 warnings no mesmo teste."
  - "audit:entropy com knip 6.51.1 reproduz EXATAMENTE os 3 achados de 6.50.0
    (unused @codemirror/view, unlisted @codemirror/state, unused type
    InputMode): o bump nao introduz achado novo nem fecha nenhum."
  - "npm run python:audit, npm audit --audit-level=low e pip check -- sem
    divergencia de dependencia."
  - "suite_verde integral VERDE na arvore medida: 0 erros e 0 warnings no SOTA
    Guard, cobertura 68.61% (piso 60%), incluindo os tres testes que haviam
    reprovado nas rodadas anteriores sob carga (calibracao, ledger e Ollama)."
nao_verificado:
  - "sota:audit (cwv_gate.ps1) -- executado pelo portao do pre-commit, fora
    desta medicao manual."
  - "As duas rodadas anteriores da suite reprovaram em flake de PowerShell sob
    carga paralela (test_calibracao_fechamento_do_ciclo e
    test_agent_calibration_feedback); ambos passam isolados e seriais, e a
    terceira rodada integral fechou verde sem cache."
  - "sota:audit:production (Lighthouse) -- nao executado: nao ha mudanca de
    frontend neste commit."
revisoes_de_ancora:
  - registro: plan-dependency-boundary-reconciliation-2026-09-01
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: auditoria-cwv-lighthouse-2026-09-01
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: auditoria-2026-10-08-integralidade-backend
    caminhos:
      - pyproject.toml
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: auditoria-2026-11-09-governanca-contexto-memoria-routing-cosmovisao
    caminhos:
      - .claude/GOVERNANCA/COSMOVISAO.md
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
    caminhos:
      - pyproject.toml
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: handoff-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - package-lock.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
    caminhos:
      - package-lock.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: handoff-2026-11-29-deps-calibracao-e-hub-files
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: handoff-2026-12-01-cosmovisao-modus-operandi-skills-hygiene
    caminhos:
      - .claude/GOVERNANCA/COSMOVISAO.md
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: plano-laya-integracao-s1s2-pmev-2026-09-20
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-07-padronizacao-sistemica-markdownlint
    caminhos:
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-09-actionlint-e-a-fronteira-do-submodulo
    caminhos:
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-09-prisma-generate-e-o-typecheck-do-ci
    caminhos:
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-09-remediacao-dependabot-httpx2
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-10-importacao-visivel-hh-hrc
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-10-publicacao-inputs-mtt
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-04-remediacao-dependabot-pypdf
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
    caminhos:
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - package-lock.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
    caminhos:
      - package-lock.json
      - package.json
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
    caminhos:
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
    caminhos:
      - package-lock.json
      - package.json
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
    caminhos:
      - pyproject.toml
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-08-refinamento-sonarlint-e-code-review-triage
    caminhos:
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-08-saneamento-code-review-triage
    caminhos:
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-09-saneamento-governanca-memoria-e-contexto-auditado
    caminhos:
      - .claude/GOVERNANCA/COSMOVISAO.md
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-10-google-genai-3-1-0
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-10-lock-bundle-analyzer-16-4-6
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
    caminhos:
      - pyproject.toml
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-12-review-sweeps-endurecimento-sota
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
    caminhos:
      - pyproject.toml
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
    caminhos:
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-17-elevacao-deps-google-genai-openai
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-17-fase-3-backend-estrutural-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
      - package.json
      - pyproject.toml
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - package-lock.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-24-seguranca-github-codeql-dependabot-knip
    caminhos:
      - package-lock.json
      - package.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
    caminhos:
      - package-lock.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-11-29-files-hub-crud-viewers-busca-e-scrollbar
    caminhos:
      - .claude/GOVERNANCA/COSMOVISAO.md
      - package-lock.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
    caminhos:
      - package-lock.json
      - package.json
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-12-03-next-16-5-e-analyzer-turbopack
    caminhos:
      - package-lock.json
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
  - registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Revisado em 2026-12-05 (DeepSeek V4.1 Flash Free): bump de patch/minor em
      pyproject.toml, package.json e lockfiles correspondentes -- schemathesis
      >=4.34.4 -> >=4.35.0, opentelemetry-sdk e opentelemetry-exporter-otlp
      >=1.45.3 -> >=1.46.1, openai >=3.63.0 -> >=3.65.0, knip ^6.50.0 ->
      ^6.51.1. Nenhum pacote novo, nenhuma remocao, nenhuma mudanca de extra ou
      de grupo; uv.lock e package-lock.json ressincronizados. Ancora e
      invariantes preservados."
---

# Registro -- bump de dependencias de 2026-12-05

## O que mudou

| Pacote                        | Antes      | Depois     | Canal                              |
| :---------------------------- | :--------- | :--------- | :--------------------------------- |
| `schemathesis`                | `>=4.34.4` | `>=4.35.0` | `dev` (extras e dependency-groups) |
| `opentelemetry-sdk`           | `>=1.45.3` | `>=1.46.1` | `monitoring`, `all`                |
| `opentelemetry-exporter-otlp` | `>=1.45.3` | `>=1.46.1` | `monitoring`, `all`                |
| `openai`                      | `>=3.63.0` | `>=3.65.0` | `llm-sdks`, `all`                  |
| `knip`                        | `^6.50.0`  | `^6.51.1`  | `devDependencies` (raiz)           |

As duas listas `dev` (PEP 735 em `[dependency-groups]` e extra pip em
`[project.optional-dependencies]`) foram elevadas juntas, preservando a
invariante de pareamento declarada em `pyproject.toml`.

## Por que

- `schemathesis` 4.35.0 era o unico achado vivo do `uv-pypi` no editor
  (`schemathesis is outdated. Latest version is 4.35.0`).
- OpenTelemetry 1.46.1 e a linha corrente do SDK/exporter OTLP; o par
  `semantic-conventions`/`exporter-otlp-common` acompanha em `0.67b1`.
- `openai` 3.65.0 fecha a distancia desde o piso 3.63.0 (extra opcional; o
  runtime continua em REST direto via aiohttp).
- `knip` 6.51.1 substitui 6.50.0 no `audit:entropy`; ele sobe `oxc-parser` para
  `^0.161.0`, que aninha `@oxc-project/types` 0.161.0. A copia 0.160.0 continua
  na raiz porque `rolldown` a fixa em `=0.160.0` -- duas versoes convivem no
  lock, nao e residuo (medido em 2026-12-05).

## Como foi medido

1. Versoes de destino lidas dos index antes de editar
   (`pypi.org/pypi/<pkg>/json` e `npm view`), nao do aviso do editor.
2. `uv lock` -- atualizacao cirurgica, sem `--upgrade` global: 14 pacotes, todos
   da cadeia OpenTelemetry ou os quatro alvos.
3. `uv sync --all-groups --all-extras --frozen` -- `.venv` realinhado ao lock.
4. `npm install --package-lock-only --ignore-scripts` -- lock atualizado sem
   disparar `postinstall` (prisma generate).
5. `npm audit --audit-level=low` e `python -m pip_audit` -- zero achados.
6. Espelho normativo: `.claude/GOVERNANCA/COSMOVISAO.md` §11.2 passou a declarar
   a forma v8.1 (`P_eff` saturado, `eta_SNR`, `tau_tier`, veto de mutacao fora
   do Target Lock) e foi conferido linha a linha contra
   `../COSMOVISAO_MALHA_SOTA_v8_GOLD.md` §V.

## Invariantes

- Nenhum pacote novo, nenhuma remocao, nenhum extra ou grupo criado.
- `requirements.txt` intocado: e o recorte de runtime e nao lista nenhum dos
  cinco pacotes.
- Pisos de seguranca de transitivas (`[tool.uv] constraint-dependencies`)
  inalterados -- o resolvedor nao precisou de override.

## O que o bump expos (e como foi tratado)

1. **Warning novo, de terceiro.** `opentelemetry-sdk` 1.46.1 depreciou o alias
   `opentelemetry._logs`, e quem o importa e `fastapi.telemetry._api`. O filtro
   que ja existia (`ignore::DeprecationWarning:opentelemetry.*`) casa o modulo
   **de origem**, nao o importador, entao nao pegava: a suite passou a acusar 6
   warnings. A correcao e upstream; ate la o filtro e por **mensagem**, o mais
   estreito que ainda funciona, com o motivo escrito ao lado.
2. **`knip` nao esta em zero, e ja nao estava.** 6.51.1 devolve os mesmos tres
   achados de 6.50.0. Nao foram corrigidos aqui de proposito: os tres vivem em
   `frontend/` (dependencia morta, dependencia nao declarada e tipo exportado
   sem consumidor) e ficam fora do Target Lock de um bump de versao. Ficam
   medidos e enderecados, nao silenciados.
3. **Flake de PowerShell sob carga paralela.**
   `test_calibracao_preserva_a_cadeia` e
   `test_feedback_ledger_non_binary_decimal_verifies_hash_chain` falharam em
   duas rodadas paralelas e passam isolados (`2 passed`). O defeito e de
   hermeticidade do bucket de outliers, nao das versoes elevadas. A terceira
   rodada integral fechou verde na mesma arvore, com `-n 6`: o flake e de carga,
   nao de dependencia.

## O que este registro nao cobre

- `record_anchor_gate.ps1`, `record_gate.py`, `sota:audit` e `suite_verde.py`
  rodam no portao de pre-commit, no ato do commit -- nao foram executados a mao
  aqui. O resultado medido fica no corpo do commit.
- `sota:audit:production` (Lighthouse): nao ha mudanca de frontend neste commit.
- Os tres achados de `knip`: ficam medidos e enderecados, nao corrigidos aqui,
  porque vivem em `frontend/` e sao de outro Target Lock.
- O flake de PowerShell nao foi consertado: o defeito e de hermeticidade do
  bucket de outliers e segue aberto. Este registro so prova que ele nao veio
  das versoes elevadas.

## Validacao independente (2026-12-05 09:30)

Reconferido por DeepSeek V4.1 Flash (harness WorkBuddy), que nao participou da
medicao original:

- `uv lock --check`: `Resolved 280 packages`, sem divergencia (exit 0).
- `package-lock.json`: `knip` 6.51.1; `@oxc-project/types` 0.160.0 na raiz
  (fixado por `rolldown =0.160.0`) e 0.161.0 aninhado em `oxc-parser ^0.161.0`.
  As duas versoes convivem de proposito -- a frase original dizia que a arvore
  "arrasta 0.160.0 -> 0.161.0", o que nao e o que o lock mostra.
- `Site/.claude/GOVERNANCA/COSMOVISAO.md` e identico byte a byte ao alvo gerado
  `antigravity/.claude/COSMOVISAO.md` (mesmo md5); `sync_rules_ssot.py
  --verificar` = 0 na raiz, com o canonico v8.1 em stage.
- Aritmetica da secao 11.2 conferida: `1.0 * 0.95 * (1 + 0.5 * 0.75) = 1.30625`
  (>= 1.30); `P = 2 -> P_eff = 1 + 0.25 * ln 2 = 1.1733`, `* 0.68 = 0.798`
  (a tabela do anexo diz `0.80`), e a forma v8.0 daria `2 * 0.68 = 1.36`.
- `criado_em` corrigido de `12:00` para `08:41`: 12:00 era placeholder herdado
  do registro de 2026-12-03 e estava no futuro -- o relogio marcava 09:11 quando
  a correcao foi feita. `08:41` e o primeiro mtime medido da arvore tocada.
