---
id: registro-2026-12-15-feeder-reconciliacao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-15T15:58:04-03:00"
atualizado_em: "2026-12-15T15:58:04-03:00"
classes:
  - interno
  - medido
verificado:
  - "duas regeneracoes consecutivas do bundle identicas em bundle_sha256/digest_amostra (verificacao independente do Tier1), veredictos H1-H12 estaveis"
nao_verificado:
  - "semantic de elegibilidade por uniao (qualquer summary nao-NLHE exclui) vs intencao original do feeder: registrada como decisao de determinismo conservadora"
caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md
  - data/pmev_evidence_bundle.v1.json
  - data/pmev_hypotheses.json
  - engine/pmev_empirical_feeder.py
---

# Registro 2026-12-15 — feeder deterministico: reconciliacao de ancoras

Fix de determinismo do feeder empirico PMev (execucao Artifex, integracao
e verificacao do Tier1): any_value substituido por agregacoes
deterministicas; bundle regenerado bit-estavel entre reruns.
