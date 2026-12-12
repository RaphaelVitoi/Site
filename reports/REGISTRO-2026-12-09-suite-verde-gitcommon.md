---
id: registro-2026-12-09-suite-verde-gitcommon
tipo: registro
escopo:
  Site -- suite_verde resolve lock e marcador pelo git-common-dir para funcionar
  em worktree linkado (filho Orca), onde .git e arquivo-ponteiro
ecossistema: nexus-sota
autor: "Tinsel Alpha Free <noreply@opencode.ai>"
criado_em: "2026-12-09T18:06:56-03:00"
atualizado_em: "2026-12-09T18:06:56-03:00"
commit: HEAD
classes:
  - interno
  - medido
caminhos:
  - scripts/ops/suite_verde.py
verificado:
  - tests/test_suite_verde.py -- 43 passed apos o fix
  - ruff check e ruff format --check limpos em scripts/ops/suite_verde.py
  - reproducao do defeito -- FileNotFoundError no lock em worktree linkado
    (lobster) antes do fix
nao_verificado:
  - suite integral em worktree filho apos o fix (validada no commit do lobster
    via hook)
  - CI remoto apos o push
revisoes_de_ancora:
  - registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: handoff-2026-09-23-nucleo-mcp-curadoria-codex
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-09-25-fechamento-pendencia-ci-ram
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-11-17-suite-verde-loadfile-contra-flake-write-tree
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: registro-2026-12-09-pos-handoff-sonar-calibracao
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
  - registro: agent-calibration-daily-2026-12-02
    caminhos:
      - scripts/ops/suite_verde.py
    parecer:
      "Lock e marcador da suite passam a resolver pelo git-common-dir; comportamento na arvore principal inalterado, registro preservado."
---

# REGISTRO 2026-12-09 — suite_verde em worktree linkado (git-common-dir)

`MARCADOR`, `MARCADOR_BUCKETS` e `ARQUIVO_TRAVA` derivavam de
`RAIZ / ".git" / ...`. Em worktree linkado (ex.:
`orca/workspaces/Site/lobster`), `.git` é um arquivo-ponteiro (`gitdir: ...`) e
o lock `sota-suite-verde.lock` não pode ser aberto — o pre-commit quebrava com
`FileNotFoundError` ao tentar commitar na branch do filho.

Fix: os três caminhos derivam de `git rev-parse --git-common-dir` (com fallback
para `RAIZ/.git`), compartilhados entre árvore principal e filhos — um só selo
de suíte por repositório, como o desenho já previa. Comportamento na árvore
principal inalterado (mesmo diretório resolvido); validado por
`tests/test_suite_verde.py` (43/43).
