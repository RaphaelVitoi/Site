---
id: registro-2026-09-09-saneamento-medicao-datada-identificacao-agentes
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: "Gemini 3.8 Flash [Tier 1.A] -- sessao gemini-site-2026-09-09-saneamento-claude"
criado_em: 2026-09-09T10:44:00-03:00
atualizado_em: 2026-09-09T10:44:00-03:00
classes: [interno, medido, governanca]
caminhos:
  - CLAUDE.md
config_medida:
  congelada_em: '2026-11-13'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  python: '3.14.6'
  pwsh: '7.6.5'
objetivo: >-
  Remover medicao datada e contagens transitorias (8, 59, 12) de CLAUDE.md,
  mantendo a regra permanente de identificacao distinta dos agentes e o apontador
  para o relatorio datado com as evidencias historicas.
classe_tarefa: saneamento-governanca
criterio_de_aceite:
  - Medicao datada e contagens transitorias removidas da prosa prescritiva de CLAUDE.md.
  - Regra permanente de identificacao distinta e nao retroatividade preservadas.
  - Referencia formal mantida ao relatorio datado de evidencia.
  - Portao de integridade SOTA v8.0 GOLD e record_gate aprovados com zero erros e zero warnings.
verificado:
  - >-
    CLAUDE.md editado cirurgicamente substituindo o bloco historico em 593-604
    pela regra permanente e apontador de evidencia.
  - >-
    markdownlint CLAUDE.md executado com zero avisos.
  - >-
    referencias_mortas('CLAUDE.md') executado com zero ocorrencias.
  - >-
    Suites de governanca e record index aprovadas (45 testes verdes).
  - >-
    Portao de 5 fases (sota:audit) executado com dev server (3000) e CDP (9222)
    ativos, com zero erros e zero warnings.
nao_verificado:
  - >-
    Execucao sob Windows PowerShell 5.1 nao realizada nesta sessao (executado via
    pwsh 7.6.5).
---

# Saneamento de Medicao Datada e Identificacao de Agentes em CLAUDE.md

Auditoria e remocao cirurgica de contagens transitorias e medicao datada em
`CLAUDE.md`, preservando a regra permanente de identificacao individual distinta
de agentes e o historico publicado.
