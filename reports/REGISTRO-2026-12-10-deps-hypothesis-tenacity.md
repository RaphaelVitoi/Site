---
id: registro-2026-12-10-deps-hypothesis-tenacity
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor:
  "Tinsel Alpha Free [Tier 1] -- modelo=tinsel-alpha-free condutor=opencode"
criado_em: 2026-12-10T00:00:00-03:00
atualizado_em: 2026-12-10T00:00:00-03:00
classes: [interno, medido]
verificado:
  - "uv lock --upgrade-package hypothesis: 6.170.36 -> 6.170.40 resolvido e
    sincronizado na .venv do Site"
  - "tenacity 9.1.4 mantido: google-genai 3.9.0 (latest) declara Requires-Dist
    tenacity<9.2.0,>=8.2.3 (medido via PyPI)"
  - "Testes targeted dos consumidores verdes sob hypothesis 6.170.40 via .venv
    do Site"
nao_verificado:
  - "tenacity 9.2.1 nao adotavel ate upstream afrouxar o teto (diagnostico
    uv-pypi persiste por desenho)"
  - "Reprodutibilidade da .venv: pacotes ad-hoc fora do lock foram removidos por
    um uv sync simples e restaurados via uv pip — divida nomeada"
config_medida:
  congelada_em: "2026-12-10"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  python_da_suite: "3.15.3"
caminhos:
  - pyproject.toml
  - uv.lock
revisoes_de_ancora:
  - registro: auditoria-2026-09-02-integridade-do-projeto-e-piso-de-transformers
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: auditoria-2026-10-08-integralidade-backend
    caminhos:
      - pyproject.toml
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-08-30-auditoria-malha-agentica-e-trava-de-lfs
    caminhos:
      - pyproject.toml
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-08-30-sanitizacao-linter-e-homeostase-total
    caminhos:
      - pyproject.toml
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-08-31-saneamento-linters-e-estabilizacao-core-e-api
    caminhos:
      - pyproject.toml
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-09-10-lint-lighthouse-e-aceite-cve
    caminhos:
      - pyproject.toml
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-09-13-integracao-de-engines-wasm-e-economia-de-gate
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-10-24-remediacao-dependabot-e-integridade-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-11-15-translategemma-timesfm-laya-roi
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-11-26-dependencias-sota-mcp-runtime-e-saneamento
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-11-29-deps-calibracao-e-hub-files
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-12-06-code-mode-e-turbo-2-11-14
    caminhos:
      - pyproject.toml
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: handoff-2026-12-09-biblioteca-formato
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: plano-laya-integracao-s1s2-pmev-2026-09-20
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-09-09-remediacao-dependabot-httpx2
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-09-13-ci-typecheck-e-fronteira-de-capacidades
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-04-remediacao-dependabot-pypdf
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-04-remediacao-dependabot-sentence-transformers-e-urllib3
    caminhos:
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-08-auditoria-e-remediacao-backend
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-13-remediacao-dependabot-e-offload-strata
    caminhos:
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-14-saneamento-tipagem-config-ide-e-dependencias
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-18-remediacao-dependabot-e-renovacao-axe
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-24-remediacao-integral-74-vulnerabilidades-dependabot
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-26-unificacao-ssot-dependencias-e-pwsh-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-27-elevacao-dependencias-python-openai-pyspark-pytest
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-27-evolucao-project-context-e-reconciliacao-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-27-remediacao-dependabot-submodulo-e-integracao-sota
    caminhos:
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-28-atualizacao-laya-e-estabilizacao-playwright-smoke
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-28-saneamento-reconciliacao-e-elevacao-dependencias-triade-montecarlo
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-10-31-estabilizacao-lifecycle-warmup-turbopack
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-01-integracao-ai-mesh-sdk-e-otimizacao-jules
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-03-elevacao-dependencias-pyarrow-openai-anthropic-laya
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-03-otimizacao-agentes-watchdog-e-calibracao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-03-remediacao-dependabot-pypdf-pyasn1-minimatch
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-04-otimizacao-layout-header-e-elevacao-dependencias
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-05-saneamento-customizations-e-elevacao-dependencias
    caminhos:
      - pyproject.toml
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-06-reparo-manifestos-e-declaracao-chrysalis
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-07-auditoria-integral-dependabot-github-e-code-scanning
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-07-elevacao-dependencias-fastapi-regex-types-aiofiles
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-08-elevacao-dependencias-regex-e-laya
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-08-elevacao-polars-2-1-e-consumo-integral-engines-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-08-elevacao-pypdf-7-0-torchvision-e-ecossistema-npm
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-08-integracao-sota-triade-stitch-exa-jules
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-08-otimizacao-pyproject-dependencias-extras-e-reconciliacao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-10-bump-deps-e-extra-paths-pylance
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-10-google-genai-3-1-0
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-11-elevacao-fastapi-playwright-e-bump-deep-research
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-11-elevacao-pypdf-turbo-ai-sdk-google
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-11-elevacao-sentence-transformers-genai-prettier-exa-mcp
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-11-elevacao-typer-types-knip-harmonizacao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-11-nota-pareamento-dev-dependency-groups
    caminhos:
      - pyproject.toml
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-13-elevacao-deps-e-saneamento-configs-ide
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-13-revisao-ancora-pyproject-extra-path-cockpit
    caminhos:
      - pyproject.toml
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-14-laya-pylint-e-refactors-sonar
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-14-roteamento-pools-transporte-e-validacao-hrc
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-14-sync-uvlock-ollama-cloud-circuit-e-ci
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-16-elevacao-deps-anthropic-laya-accelerate-e-deps-sync
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-17-elevacao-deps-google-genai-openai
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-17-fase-3-backend-estrutural-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
      - pyproject.toml
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real
    caminhos:
      - pyproject.toml
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-17-saneamento-deps-lint-typecheck-build
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-18-elevacao-deps-google-genai-regex-turbo
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-18-elevacao-deps-vitest-typescript-eslint-openai
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-18-saneamento-sonarlint-pyright-e-deps
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-19-auditoria-evolucao-frontend-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-21-deps-sota-roi-neon-orchestrator-e-calibracao
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-21-laya-052-watchdog-711-e-calibracao-seq101
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-22-higgsfield-mcp-deps-e-saneamento-sota
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-24-laya-053-regex-20261123-schemathesis-4341
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-24-overlay-s3776-e-deps-polars-openai-anthropic
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-25-elevacao-deps-vitest-512-e-calibracao-20261124
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-27-harmonizacao-ide-rust-deps-submodulos
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-11-28-pdfjs-fontawesome-deps-e-hmr
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-01-calibracao-seq107-otel-java-filter
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-01-seguranca-github-dependabot-codeql-e-lints
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-03-bump-deps-docs-e-revisao-de-ancoras
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-03-bump-pydantic-settings-prettier-e-revisao-de-ancoras
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-04-s1-cascade-evolucao-4-pilares
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-05-bump-deps-knip-otel-openai-schemathesis
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-06-deps-sonarlint-knip-e-calibracao-2026-12-05
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-06-fase1-modularizacao-e-deps
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-06-lint-e-deps-2026-12-06
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-07-sonarlint-12achados-deps
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-08-google-genai-3-8-0
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-08-sonar-a11y-deps
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-09-python3153-sonar-automacoes
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: validacao-2026-11-27-omnikernel-v1-1-ab-benchmark
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile
      re-resolvido 
      (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque
      google-ge nai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity
      corrigido no 
      pyproject; nenhuma spec de dependencia alterada. As afirmacoes datadas
      deste
       registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: spec-2026-12-06-code-mode-gateway
    caminhos:
      - pyproject.toml
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile re-resolvid
      o (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque googl
      e-genai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity corrigi
      do no pyproject; nenhuma spec de dependencia alterada. As afirmacoes datad
      as deste registro seguem verdadeiras nos pontos e datas em que as afirmou.
  - registro: plan-dependency-boundary-reconciliation-2026-09-01
    caminhos:
      - pyproject.toml
      - uv.lock
    parecer: >-
      Ancora revisada na atualizacao de deps de 2026-12-10: lockfile re-resolvid
      o (hypothesis 6.170.36 -> 6.170.40; tenacity mantido em 9.1.4 porque googl
      e-genai 3.9.0 declara tenacity<9.2.0) e comentario do pin tenacity corrigi
      do no pyproject; nenhuma spec de dependencia alterada. As afirmacoes datad
      as deste registro seguem verdadeiras nos pontos e datas em que as afirmou.
---

# REGISTRO 2026-12-10 — Deps: hypothesis sobe, tenacity retido por teto upstream

Diagnósticos uv-pypi tratados por medição:

- **hypothesis 6.170.36 → 6.170.40** no lock (a diagnosticada 6.170.39 já havia
  sido superada pela 6.170.40 na resolução). Specs são pisos (`>=`), sem mudança
  de contrato.
- **tenacity: diagnóstico não adotável.** A última é 9.2.1, mas
  `google-genai 3.9.0` (latest) declara `tenacity<9.2.0,>=8.2.3` — medido via
  PyPI em 2026-12-10; `chromadb 1.5.9` declara `>=8.2.3` sem teto. O resolver
  segura 9.1.4 corretamente; o comentário do pin afirmava afrouxamento upstream
  que não existe nessa versão e foi corrigido.

Validação: consumidores de hypothesis verdes sob 6.170.40 na `.venv` do Site;
metadata confere tenacity 9.1.4 / hypothesis 6.170.40. Nota de ambiente:
`uv sync` simples remove pacotes ad-hoc instalados fora do lock (42 restaurados
via `uv pip` nas versões removidas, + hipótese reinstalada pinada) — a venv do
Site não é reproduzível só pelo lock enquanto esses pacotes não virarem extras
declarados.

Reconciliação: as `revisoes_de_ancora` acima cobrem cada registro vigente que
ancora em `pyproject.toml`/`uv.lock` tocados por este commit (varredura dos
frontmatters reais); nenhum registro histórico foi editado.
