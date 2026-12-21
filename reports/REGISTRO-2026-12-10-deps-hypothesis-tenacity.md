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
