---
id: registro-2026-12-15-deps-md032-reconciliacao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-15T19:24:42-03:00"
atualizado_em: "2026-12-15T19:24:42-03:00"
classes:
  - interno
  - medido
verificado:
  - "diff deste commit (MD032 em CLAUDE.md + bump de 4 deps via uv lock, pisos espelhados em requirements.txt) conferido contra os registros ancora revisados; markdownlint CLAUDE.md exit 0 e pytest parity+registry+api+hypothesis+requirements_sync verdes na sessao"
nao_verificado:
  - "tenacity permanece em 9.1.4 ate o upstream google-genai afrouxar o teto <9.2.0 (re-medido via PyPI em 2026-12-15); diagnostico uv-pypi outdated persistente e esperado"
caminhos:
  - CLAUDE.md
  - pyproject.toml
  - uv.lock
  - requirements.txt
---

# Registro 2026-12-15 — deps/MD032: reconciliacao de ancoras

Commit do fix MD032 em CLAUDE.md + bump de deps via uv lock
(multidict, google-genai, hypothesis, types-PyYAML; tenacity retido
pelo teto upstream), com reconciliacao append-only dos registros
ancora vigentes tocados pelo diff.
