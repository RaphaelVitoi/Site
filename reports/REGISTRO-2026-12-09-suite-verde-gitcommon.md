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
