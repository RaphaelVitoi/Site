---
id: registro-2026-11-11-nota-pareamento-dev-dependency-groups
tipo: registro
escopo: pyproject-dependency-groups
autor: "Devin (swe-2-flash) [Tier 1]"
criado_em: '2026-11-11'
classes:
  - interno
  - medido
  - governanca
  - registro
verificado:
  - "Comentario adicionado em pyproject.toml documentando que [dependency-groups] dev/all espelha propositalmente [project.optional-dependencies] (pip vs PEP 735/uv)"
  - "Drift requirements.txt vs pyproject.toml medido em 2026-11-11: zero divergencias de nomes"
nao_verificado:
  - "CI remoto -- pendencia pend-2026-11-10-ci-remoto"
caminhos:
  - pyproject.toml
  - reports/REGISTRO-2026-11-11-nota-pareamento-dev-dependency-groups.md
---

# Registro — nota de pareamento dev/all no pyproject (2026-11-11)

Conductor: Devin (swe-2-flash) [Tier 1]. Supervisão: assistida.

Auditoria de dependências pedida pelo Tier 0 concluiu que a aparente
duplicação `dev`/`all` entre `[project.optional-dependencies]` e
`[dependency-groups]` é estrutural (pip extras vs PEP 735/uv), não entropia.
Este commit adiciona apenas comentário explicativo; nenhum pin alterado.
