---
id: registro-2026-12-13-sonarlint-deps-e-reconciliacao-ancoras
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: Gemini 4 Hydrogen
criado_em: '2026-12-13T01:25:23-03:00'
atualizado_em: '2026-12-13T01:25:23-03:00'
classes:
- interno
- medido
verificado:
- 'npx tsc --noEmit em frontend/ com exactOptionalPropertyTypes=true: exit 0 apos correcao typescript:S4782 em gemma/page.tsx'
- 'py_compile e ruff check em scripts/ops/orca_worktree_housekeeping.py e scripts/utils/ingest_rag.py: exit 0'
- uv lock resolveu 281 pacotes (vl-convert-python==1.9.0.post1; google-genai==3.9.0 mantem teto tenacity<9.2.0, piso >=9.1.4
  preservado)
- npm ls rimraf --depth=0 confirmou rimraf@6.1.5 com package-lock.json sincronizado
nao_verificado:
- execucao completa da suíte Playwright/SSR em frontend/ e execucao viva de scripts/utils/ingest_rag.py contra chromadb externo
caminhos:
- .claude/agent-memory/tinsel-alpha/NOTEPAD.md
- frontend/src/app/(lab)/templo/gemma/page.tsx
- package-lock.json
- package.json
- pyproject.toml
- requirements.txt
- scripts/ops/orca_worktree_housekeeping.py
- scripts/utils/ingest_rag.py
- uv.lock
revisoes_de_ancora:
- registro: spec-2026-12-06-code-mode-gateway
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: plan-dependency-boundary-reconciliation-2026-09-01
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: relatorio-fusao-cerebro-claude-quality-gate-2026-09-01
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: auditoria-cwv-lighthouse-2026-09-01
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: auditoria-2026-09-08-o-que-esta-em-aberto-na-malha
  caminhos:
  - requirements.txt
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: auditoria-2026-10-08-integralidade-backend
  caminhos:
  - pyproject.toml
  - requirements.txt
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
  caminhos:
  - pyproject.toml
  - scripts/utils/ingest_rag.py
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; remocao do import nao utilizado Metadata
    em _load_chromadb (Sonar python:S117/S1481) sem alterar o comportamento de ingestao.'
- registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: handoff-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - package-lock.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: handoff-2026-10-24-auditoria-sota-gemma-health-check-e-estabilidade
  caminhos:
  - frontend/src/app/(lab)/templo/gemma/page.tsx
  parecer: 'Mantido vigente: remocao de ''| undefined'' redundante (Sonar typescript:S4782) com spread condicional compativel
    com exactOptionalPropertyTypes preserva integralmente tipos e comportamento.'
- registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: handoff-2026-12-07-tinsel-nascimento-soul-blindagens
  caminhos:
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  parecer: 'Mantido vigente: anexo append-only de notas operacionais no NOTEPAD.md sem reescrita dos achados historicos ancorados.'
- registro: handoff-2026-12-09-biblioteca-formato
  caminhos:
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas; anexo append-only de notas
    operacionais no NOTEPAD.md sem reescrita dos achados historicos ancorados.'
- registro: plano-frentes-abertas-2026-09-08
  caminhos:
  - requirements.txt
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: plano-laya-integracao-s1s2-pmev-2026-09-20
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-09-02-fast-uri-alto-e-contrato-de-evidencia-pmev
  caminhos:
  - package-lock.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-09-07-padronizacao-sistemica-markdownlint
  caminhos:
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-09-08-adaptacao-gemini-flash-e-saneamento-amostragem
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-09-09-actionlint-e-a-fronteira-do-submodulo
  caminhos:
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-09-09-prisma-generate-e-o-typecheck-do-ci
  caminhos:
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-09-09-remediacao-dependabot-httpx2
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-09-10-importacao-visivel-hh-hrc
  caminhos:
  - package-lock.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-09-10-publicacao-inputs-mtt
  caminhos:
  - package-lock.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-09-11-teoria-sota-e-saneamento-multimodal
  caminhos:
  - frontend/src/app/(lab)/templo/gemma/page.tsx
  parecer: 'Mantido vigente: remocao de ''| undefined'' redundante (Sonar typescript:S4782) com spread condicional compativel
    com exactOptionalPropertyTypes preserva integralmente tipos e comportamento.'
- registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-09-14-auditoria-e-refinamento-settings-e-configuracoes
  caminhos:
  - package-lock.json
  - package.json
  - requirements.txt
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-09-14-correcoes-pos-auditoria-handoff-tier-e-dependencias
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-09-18-decisoes-delegadas-sobre-as-pendencias
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-10-04-remediacao-dependabot-pypdf
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
  caminhos:
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-10-08-auditoria-e-remediacao-backend
  caminhos:
  - package-lock.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
  caminhos:
  - package-lock.json
  - package.json
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
  caminhos:
  - frontend/src/app/(lab)/templo/gemma/page.tsx
  parecer: 'Mantido vigente: remocao de ''| undefined'' redundante (Sonar typescript:S4782) com spread condicional compativel
    com exactOptionalPropertyTypes preserva integralmente tipos e comportamento.'
- registro: registro-2026-10-24-auditoria-geral-saneamento-e-reconciliacao
  caminhos:
  - package-lock.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-10-24-resolucao-health-check-gemma-e-estabilidade-dev
  caminhos:
  - frontend/src/app/(lab)/templo/gemma/page.tsx
  parecer: 'Mantido vigente: remocao de ''| undefined'' redundante (Sonar typescript:S4782) com spread condicional compativel
    com exactOptionalPropertyTypes preserva integralmente tipos e comportamento.'
- registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
  caminhos:
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-10-27-harmonizacao-dependencias-ci-e-wasm
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-10-27-harmonizacao-dependencias-katex-e-ci
  caminhos:
  - package-lock.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
  caminhos:
  - package-lock.json
  - package.json
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-08-harmonizacao-r-4-6-1-jules-e-saneamento-ancoras
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-10-ai-sdk-google-4-0-117-ai-7-0-169
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-10-google-genai-3-1-0
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-10-lock-bundle-analyzer-16-4-6
  caminhos:
  - package-lock.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-12-review-sweeps-endurecimento-sota
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
  caminhos:
  - pyproject.toml
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
  caminhos:
  - package.json
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-17-elevacao-deps-google-genai-openai
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-17-fase-2-saneamento-estrutural-frontend
  caminhos:
  - package-lock.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-11-17-fase-3-backend-estrutural-sota
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
  caminhos:
  - package.json
  - pyproject.toml
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
  caminhos:
  - package-lock.json
  - package.json
  - pyproject.toml
  - requirements.txt
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados; bump pontual de rimraf 6.1.4->6.1.5
    em devDependencies com lockfile sincronizado sem alteracao funcional nas ancoras historicas.'
- registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-12-07-auditoria-quinzenal-integral
  caminhos:
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  parecer: 'Mantido vigente: anexo append-only de notas operacionais no NOTEPAD.md sem reescrita dos achados historicos ancorados.'
- registro: registro-2026-12-07-identidade-tinsel-alpha-free
  caminhos:
  - .claude/agent-memory/tinsel-alpha/NOTEPAD.md
  parecer: 'Mantido vigente: anexo append-only de notas operacionais no NOTEPAD.md sem reescrita dos achados historicos ancorados.'
- registro: registro-2026-12-07-sonarlint-12achados-deps
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-12-08-google-genai-3-8-0
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-12-08-sonar-a11y-deps
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-12-08-sonar-s1940-bundle-analyzer-16-5-1
  caminhos:
  - package-lock.json
  - package.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-12-09-lobster-hop-s33
  caminhos:
  - requirements.txt
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-12-09-python3153-sonar-automacoes
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-12-10-deps-hypothesis-tenacity
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-12-11-deps-bumps-guard-cp315
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-12-12-lockfile-pr139-reconciliacao-ancoras
  caminhos:
  - package-lock.json
  parecer: 'Mantido vigente: bump pontual de rimraf 6.1.4->6.1.5 em devDependencies com lockfile sincronizado sem alteracao
    funcional nas ancoras historicas.'
- registro: registro-2026-12-12-openai-3-68-0
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-12-12-reconciliacao-render-vegalite
  caminhos:
  - pyproject.toml
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
- registro: registro-2026-12-12-sprint7-bloco-c
  caminhos:
  - frontend/src/app/(lab)/templo/gemma/page.tsx
  parecer: 'Mantido vigente: remocao de ''| undefined'' redundante (Sonar typescript:S4782) com spread condicional compativel
    com exactOptionalPropertyTypes preserva integralmente tipos e comportamento.'
- registro: registro-2026-12-12-sprint7-fase2
  caminhos:
  - scripts/utils/ingest_rag.py
  parecer: 'Mantido vigente: remocao do import nao utilizado Metadata em _load_chromadb (Sonar python:S117/S1481) sem alterar
    o comportamento de ingestao.'
- registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
  caminhos:
  - pyproject.toml
  - requirements.txt
  - uv.lock
  parecer: 'Mantido vigente: bump de vl-convert-python>=1.9.0.post1 (ja instalado na .venv) e re-medicao de tenacity>=9.1.4
    (teto <9.2.0 do google-genai 3.9.0) preservam integralmente os contratos ancorados.'
---

# Registro — Saneamento SonarLint, Bumps de Dependências e Reconciliação de Âncoras

## Escopo entregue
1. **SonarLint (`Site`):**
   - `frontend/src/app/(lab)/templo/gemma/page.tsx` (`typescript:S4782`): removido `| undefined` redundante nas interfaces `ChatAttachment` e `Message`, com spread condicional compativel com `exactOptionalPropertyTypes`.
   - `scripts/ops/orca_worktree_housekeeping.py` (`python:S3516`): retorno dinamico (`1 if failures else 0`) rastreando falhas de `orca worktree rm`.
   - `scripts/utils/ingest_rag.py` (`python:S117`/`S1481`): removido o import nao utilizado `Metadata` de `_load_chromadb()`.
2. **Dependências (`Site`):**
   - `pyproject.toml`, `requirements.txt` e `uv.lock`: `vl-convert-python>=1.9.0.post1` e re-medicao de `tenacity>=9.1.4` (`google-genai==3.9.0` mantem `<9.2.0`).
   - `package.json` e `package-lock.json`: bump de `rimraf` `6.1.4 -> 6.1.5`.
3. **Memórias & Calibração 2026-12-12:** consolidados no mesmo commit os registros e anexos de `tinsel-alpha` e auditoria/ritual de `2026-12-12`.
