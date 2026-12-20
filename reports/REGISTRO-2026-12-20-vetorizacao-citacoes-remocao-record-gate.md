---
id: registro-2026-12-20-vetorizacao-citacoes-remocao-record-gate
tipo: registro
escopo: Vetorizacao de citacoes_ao_que_o_commit_remove() em scripts/ops/record_gate.py (git grep em lote + fast-path da lapide
  canonica)
ecossistema: site
autor: Gemini 4 Neon <noreply@google.com>
criado_em: '2026-12-20T15:21:00-03:00'
atualizado_em: '2026-12-20T15:21:00-03:00'
classes:
- interno
- medido
- governanca
caminhos:
- scripts/ops/record_gate.py
- tests/test_record_gate_remocao_citada.py
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  commit_base: 8ed0c9366aa943b1eb5797e95f9f2180ff4ebbdc
  session_id: f4cfd115-d1be-4dc8-b270-b8cfc548ffff
  condutor: Gemini 4 Neon <noreply@google.com>
  modelo: gemini-4-neon
  veiculo: antigravity
  tier: 1
  supervisao: assistida
  data_das_medicoes: '2026-12-20'
verificado:
- 'Benchmark 101 remocoes fora da lapide no repo real: 73.218 ms -> 498.3 ms (147x mais rapido)'
- Remocoes ja registradas em docs/governanca/LAPIDE_OBSOLESCENCIA.md realizam 0 spawns de git grep
- 'tests/test_record_gate_remocao_citada.py: 6/6 passed em 5.07s (+2 testes de regressao)'
- ruff check e ruff format --check limpos nos 2 arquivos
nao_verificado:
- CI remoto pos-push em RaphaelVitoi/Site
pendencias: []
pendencias_resolvidas: []
revisoes_de_ancora:
- registros:
  - auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
  - auditoria-2026-09-29-elo-de-autonomia-entre-politica-e-runtime
  - handoff-2026-09-17-interceptacao-da-reincidencia-e-uniao-da-evidencia
  - registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
  - registro-2026-09-01-resolucao-de-skill-e-referencia-por-ponto-de-partida
  - registro-2026-09-08-alternancia-de-extensoes-no-portao-de-registro
  - registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
  - registro-2026-09-13-g2-so-bloqueia-registro-vigente
  - registro-2026-09-13-portoes-enxutos-e-horizontais
  - registro-2026-09-17-uniao-da-evidencia-aula12-com-o-motor-bayesiano
  - registro-2026-09-19-refatoracao-sonar-python-e-icm
  - registro-2026-11-07-otimizacao-ux-portao-registro-e-congelamento-medicoes
  - registro-2026-11-13-avisos-do-portao-e-saude-da-malha
  - registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
  - registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
  - registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint
  - registro-2026-12-20-ciclo-obsolescencia-lapide-e-reclassificacao
  - registro-2026-12-20-helium-record-gate-deps-cwv-verde
  - taxonomia-canonica-de-documentacao-e-relatorios
  - validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
  caminhos:
  - scripts/ops/record_gate.py
  parecer: Vetorizacao de citacoes_ao_que_o_commit_remove() em lote (-e, chunks de 100) + fast-path para itens ja registrados
    na lapide canonica (73.2s -> 0.50s em 101 remocoes, 147x). Contrato e mensagens de erro preservados integralmente.
- registro: registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
  caminhos:
  - scripts/ops/record_gate.py
  - tests/test_record_gate_remocao_citada.py
  parecer: Vetorizacao de citacoes_ao_que_o_commit_remove() em lote (-e, chunks de 100) + fast-path para itens ja registrados
    na lapide canonica (73.2s -> 0.50s em 101 remocoes, 147x). Contrato e mensagens de erro preservados integralmente.
---

# Registro — Vetorização de `citacoes_ao_que_o_commit_remove()` (2026-12-20)

| Cenário (101 arquivos removidos) | Antes | Depois | Speedup |
| :--- | :--- | :--- | :--- |
| Fora da lápide | `73.218 ms` (`101` spawns `git grep`) | **`498.3 ms`** (`2` chunks `-e` + lote) | **147×** |
| Na lápide (`LAPIDE_OBSOLESCENCIA.md`) | `73.218 ms` | **`0` spawns `git grep`** | — |
