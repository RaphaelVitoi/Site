---
id: registro-2026-12-08-google-genai-3-8-0
tipo: registro
escopo:
  Site -- bump cirurgico google-genai 3.7.0 para 3.8.0 (release do dia), por
  ordem do Tier 0, com detalhamento do changelog oficial aplicado
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-08T06:28:23-03:00"
atualizado_em: "2026-12-08T06:28:23-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  - reports/agent-calibration/daily/2026-12-08.json
  - reports/agent-calibration/daily/2026-12-08.md
verificado:
  - uv lock --upgrade-package google-genai cirurgico (somente o pacote e hashes;
    8 linhas no lock)
  - venv em 3.8.0 com smoke de tipos novos -- ImageConfig.background/task,
    Part.image_metadata, GenerateContentResponseUsageMetadata.service_tier e
    Candidate.finish_message presentes
  - pytest tests/test_gemini_decisions.py verde (44 testes, unico consumidor
    direto de google.genai)
  - pip-audit -r requirements.txt limpo (sem vulnerabilidades conhecidas)
  - constraint tenacity<9.2.0 do upstream mantida na 3.8.0 (conferido no
    Requires-Dist do PyPI; comentario do pin atualizado para a nova versao)
nao_verificado:
  - retry de HTTP 529 da 3.8.0 so e efetivo apos 15/01/2027 (nota do changelog
    -- habilitacao server-side)
  - tools/hybrid_router/requirements.txt mantem piso >=3.6.1 (ambiente separado,
    fora do escopo citado pelo Tier 0)
  - suite completa (pre-commit cobre no commit)
revisoes_de_ancora:
  - registro: spec-2026-12-06-code-mode-gateway
    caminhos:
      - pyproject.toml
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: plan-dependency-boundary-reconciliation-2026-09-01
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
    caminhos:
      - requirements.txt
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: auditoria-2026-10-08-integralidade-backend
    caminhos:
      - pyproject.toml
      - requirements.txt
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
    caminhos:
      - pyproject.toml
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: handoff-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: handoff-2026-11-29-deps-calibracao-e-hub-files
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: handoff-2026-12-06-code-mode-e-turbo-2-11-14
    caminhos:
      - pyproject.toml
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: plano-frentes-abertas-2026-09-08
    caminhos:
      - requirements.txt
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: plano-laya-integracao-s1s2-pmev-2026-09-20
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-09-09-remediacao-dependabot-httpx2
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
    caminhos:
      - requirements.txt
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-04-remediacao-dependabot-pypdf
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
    caminhos:
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
    caminhos:
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
    caminhos:
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
    caminhos:
      - pyproject.toml
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-10-google-genai-3-1-0
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
    caminhos:
      - pyproject.toml
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
    caminhos:
      - pyproject.toml
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-17-elevacao-deps-google-genai-openai
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-17-fase-3-backend-estrutural-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
      - pyproject.toml
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
    caminhos:
      - pyproject.toml
      - requirements.txt
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-12-06-fase1-modularizacao-e-deps
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: registro-2026-12-07-sonarlint-12achados-deps
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
  - registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
    caminhos:
      - pyproject.toml
      - requirements.txt
      - uv.lock
    parecer:
      "Bump cirurgico google-genai 3.7.0 para 3.8.0 (ordem do Tier 0,
      2026-12-08): somente pin e hashes no lock, campos novos aditivos
      conferidos por smoke, pytest do consumidor direto e pip-audit verdes;
      nenhum call site alterado."
---

# REGISTRO 2026-12-08 — google-genai 3.7.0 para 3.8.0

Ordem do Tier 0: atualizar `google-genai>=3.7.0` para a linha 3.8 e detalhar as
novidades. A 3.8.0 foi publicada hoje (2026-12-08, GitHub 02:53Z / PyPI 03:14Z)
e e a unica versao apos a 3.7.0 instalada. Sem breaking changes declarados;
Requires-Dist essencialmente identico (tenacity segue <9.2.0; httpx2 segue
default).

## Novidades da 3.8.0 (changelog oficial googleapis/python-genai)

Features:

- `ImageConfig.background`, `ImageConfig.task` e `Part.image_metadata` --
  configuracao e metadados de imagem mais ricos no generate_content.
- Campos de configuracao, metadados e citacao de imagem levados tambem para a
  Interactions API (`client.interactions.create`).
- **Retry de HTTP 529 por padrao**: 529 (overloaded) passa a ser tratado como
  erro de servidor e retentado como o 429 ja era. A nota do changelog ressalva
  prontidao apos 15/01/2027 (habilitacao server-side) -- o cliente ja sabe
  retentar; o efeito prático comeca la.

Bug fixes:

- `service_tier` exposto em `GenerateContentResponseUsageMetadata`.
- `Candidate.finishMessage` preservado nas respostas da Gemini Developer API
  (antes se perdia na desserializacao).

Documentacao:

- Campos `index` documentados em `StepStart`/`StepDelta`/`StepStop` (streaming
  da Interactions API).
- Sintaxe dos exemplos `from_uri` no README corrigida.

## Aplicacao no Site

Pins `google-genai>=3.7.0` para `>=3.8.0` em `pyproject.toml` e
`requirements.txt`; lock atualizado com `--upgrade-package` (diff de 8 linhas:
versao + hashes do pacote, nenhum transitivo). Nenhum call site precisa mudar:
os campos novos sao aditivos e o codigo atual nao usa os caminhos de imagem da
Interactions API. Smoke em runtime confirmou os cinco campos novos nos tipos
instalados.
