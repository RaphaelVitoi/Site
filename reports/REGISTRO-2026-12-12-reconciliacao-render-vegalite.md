---
id: registro-2026-12-12-reconciliacao-render-vegalite
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T13:40:00-03:00
commit: 8c6f60d2
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - "pyproject.toml"
  - "uv.lock"
  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado.py"
  - ".agents/skills/montecarlo-integrado/SKILL.md"
verificado:
  - "vl-convert-python 1.9.0 instalado no venv e declarado no pyproject (uv
    lock: 281 pacotes, +1); specs renderizadas em PNG/SVG pelos dois scripts do
    pipeline com conferencia visual das 3 figuras"
  - "scripts degradam sem a biblioteca (specs JSON permanecem artefato, ausencia
    declarada na secao de saidas)"
nao_verificado:
  - "nenhuma — reconciliacao restrita as ancoras enumeradas pelo portao nesta
    rodada"


---

# Reconciliacao de ancoras — renderizacao Vega-Lite (2026-12-12)

Registro central gerado a partir da enumeracao do proprio `record_gate.py`: a
adicao aditiva de `vl-convert-python>=1.9.0` ao pyproject (+ uv.lock
regenerado), a renderizacao PNG/SVG nos dois scripts de predicao e os ajustes de
texto na skill `montecarlo-integrado` tocam os registros acima. Nenhuma
declaracao anterior e invalidada: nenhuma dependencia removida ou alterada em
versao, pontos S311 intactos, estrutura da skill preservada.
