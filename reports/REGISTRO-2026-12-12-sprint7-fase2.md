---
id: registro-2026-12-12-sprint7-fase2
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T10:16:57-03:00
commit: 58f5b7b8
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - ".gitignore"
  - "scripts/utils/ingest_rag.py"
  - "docs/epics/aula-icm-rp/archived/SPEC.md"
  - "docs/epics/aula-icm-rp/scenarios_toygame.js"
  - "docs/orca-team-report-2026-12-08.md"
verificado:
  - "Sprint 7 Fase 2 executada pela equipe Orca sob gate do Ars (consolidado em reports/orca-team-test-2026-12-08/sprint7-fase2-consolidado.md): censos integrais (2975 tracked), duplicatas profundas, routing dinamico por crawl, runtime sem bug reproduzido; re-gate EX-4 aprovado por grupo com residuo no item 8"
  - "B1 lazy guard em scripts/utils/ingest_rag.py re-medido pelo Tier 1: py_compile OK, ruff limpo, pyright 0 erros, import do modulo sem chromadb OK (guarda so dispara no uso)"
  - "N1 Ramo B: hash SHA256 identico docs/epics/aula-icm-rp/scenarios_toygame.js == frontend/src/content/interativo/scenarios_toygame.js (746A43AF...)"
  - ".gitignore: unica linha nova engine/avatars/server_state.local.json; server_state movido do tracked para .local ignorado na execucao"
  - "record_gate: 11 registros vigentes ancorados reconciliados pelas revisoes_de_ancora deste registro central"
nao_verificado:
  - "superficies nao verificadas das delecoes (servicos Windows, registro Run, IDE/navegador, WSL) + server_state (leitura na proxima subida do engine) + prova.txt (consumidor por listagem, ramo nao executado)"
  - "V4 do B1 com chromadb real nao verificado (nao instalar so para validar); item 8 do re-gate (contagem pyright de projeto nao reproduzida sob invocacao diversa)"
  - "backlog nomeado da Fase 2 (E1 montagem dinamica residual, gitlinks A2', 12 alvos nao re-sondados do A3', autenticado, fonte morta saude_mcp, N1 Ramo A); CI pos-push em watch"
revisoes_de_ancora:
  - registro: "handoff-2026-09-10-lint-lighthouse-e-aceite-cve"
    caminhos:
      - "scripts/utils/ingest_rag.py"
    parecer: "Revisado: scripts/utils/ingest_rag.py ganha guarda lazy do chromadb (import dentro de _load_chromadb, RuntimeError com a mesma mensagem [ENTROPIA] no uso em vez de sys.exit na importacao; item B1 da Sprint 7 Fase 2 aprovado no re-gate do Ars; pyright/ruff limpos e import do modulo sem a dependencia re-medidos pelo Tier 1)."
  - registro: "registro-2026-09-04-lighthouse-certificado-e-o-certificado-que-nao-viajava"
    caminhos:
      - ".gitignore"
    parecer: "Revisado: a unica mudanca no .gitignore e a linha engine/avatars/server_state.local.json (runtime movido para .local ignorado na Sprint 7 Fase 2, re-gate do Ars aprovado com a ressalva de leitura na proxima subida do engine); nenhuma outra regra alterada."
  - registro: "registro-2026-09-14-benchmark-icm-chipev-em-hand-history-e-next-env"
    caminhos:
      - ".gitignore"
    parecer: "Revisado: a unica mudanca no .gitignore e a linha engine/avatars/server_state.local.json (runtime movido para .local ignorado na Sprint 7 Fase 2, re-gate do Ars aprovado com a ressalva de leitura na proxima subida do engine); nenhuma outra regra alterada."
  - registro: "2026-09-22-auditoria-frontend-4-itens"
    caminhos:
      - ".gitignore"
    parecer: "Revisado: a unica mudanca no .gitignore e a linha engine/avatars/server_state.local.json (runtime movido para .local ignorado na Sprint 7 Fase 2, re-gate do Ars aprovado com a ressalva de leitura na proxima subida do engine); nenhuma outra regra alterada."
  - registro: "registro-2026-10-19-evolucao-telemetria-mcp-s1-e-benchmark-regime"
    caminhos:
      - ".gitignore"
    parecer: "Revisado: a unica mudanca no .gitignore e a linha engine/avatars/server_state.local.json (runtime movido para .local ignorado na Sprint 7 Fase 2, re-gate do Ars aprovado com a ressalva de leitura na proxima subida do engine); nenhuma outra regra alterada."
  - registro: "registro-2026-11-12-gitignore-claude-symlinks"
    caminhos:
      - ".gitignore"
    parecer: "Revisado: a unica mudanca no .gitignore e a linha engine/avatars/server_state.local.json (runtime movido para .local ignorado na Sprint 7 Fase 2, re-gate do Ars aprovado com a ressalva de leitura na proxima subida do engine); nenhuma outra regra alterada."
  - registro: "registro-2026-11-12-gitignore-history-e-extensions"
    caminhos:
      - ".gitignore"
    parecer: "Revisado: a unica mudanca no .gitignore e a linha engine/avatars/server_state.local.json (runtime movido para .local ignorado na Sprint 7 Fase 2, re-gate do Ars aprovado com a ressalva de leitura na proxima subida do engine); nenhuma outra regra alterada."
  - registro: "registro-2026-11-15-harmonizacao-sota-champions-seguranca"
    caminhos:
      - ".gitignore"
    parecer: "Revisado: a unica mudanca no .gitignore e a linha engine/avatars/server_state.local.json (runtime movido para .local ignorado na Sprint 7 Fase 2, re-gate do Ars aprovado com a ressalva de leitura na proxima subida do engine); nenhuma outra regra alterada."
  - registro: "registro-2026-11-17-fases-0-1-portoes-verificacao-e-higiene-doc-real"
    caminhos:
      - ".gitignore"
    parecer: "Revisado: a unica mudanca no .gitignore e a linha engine/avatars/server_state.local.json (runtime movido para .local ignorado na Sprint 7 Fase 2, re-gate do Ars aprovado com a ressalva de leitura na proxima subida do engine); nenhuma outra regra alterada."
  - registro: "registro-2026-12-08-relatorio-equipe-orca"
    caminhos:
      - "docs/orca-team-report-2026-12-08.md"
    parecer: "Revisado: o relatorio oficial ganha o §11 Adendo Sprint 7 Fase 1+2 (2026-12-12) apos o §10; secoes §1-§10 byte-identicas e medicoes historicas preservadas."
  - registro: "registro-2026-12-12-kunstwollen-onboarding"
    caminhos:
      - "docs/orca-team-report-2026-12-08.md"
    parecer: "Revisado: o relatorio oficial ganha o §11 Adendo Sprint 7 Fase 1+2 (2026-12-12) apos o §10; secoes §1-§10 byte-identicas e medicoes historicas preservadas."
---

# Sprint 7 Fase 2 — execucao aprovada no working tree (2026-12-12)

Registro central do commit da Fase 2 da Sprint 7 da equipe Orca (ordem Tier 0 via Tier 1): censos integrais e verificacao dinamica (Bloco A2), vereditos do Ars (Bloco B2/C2-G) e execucao aprovada (EX-1..EX-4) com re-gate final. Evidencia integral no artefato `reports/orca-team-test-2026-12-08/sprint7-fase2-consolidado.md`. Delecoes executadas sem staging pela equipe e aqui commitadas com ciencia expressa do Tier 0, superficies fora-tracked declaradas nao verificadas no `nao_verificado` acima.
