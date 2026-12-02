---
id: registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint
tipo: registro
escopo: "Site -- scripts/ops/suite_verde.py e scripts/ops/record_gate.py; decomposicao do watchdog e das pendencias, com higiene de lint apontada pela IDE"
autor: "DeepSeek V4.1 Flash Free <noreply@deepseek.com>"
criado_em: "2026-12-02T09:00:00-03:00"
commit: HEAD
classes:
  - interno
  - engenharia
caminhos:
  - scripts/ops/suite_verde.py
  - scripts/ops/record_gate.py
verificado:
  - "ruff check e ruff format --check limpos em scripts/ops/suite_verde.py e scripts/ops/record_gate.py."
  - "pyright --project pyproject.toml: 0 errors, 0 warnings, 0 informations nos dois arquivos."
  - "pytest dirigido: 111 passed em tests/test_suite_verde.py, tests/test_suite_isolada.py, tests/test_record_gate_merge.py, tests/test_record_gate_remocao_citada.py e tests/test_record_index.py."
  - "pytest tests/test_record_index.py::test_o_corpus_resolve_tambem_sem_o_repositorio_irmao e test_o_corpus_prescritivo_nao_tem_referencia_morta: 2 passed com a secao 4.3 reescrita; antes disso o proprio texto do relatorio mantinha dois caminhos multiprojeto."
  - "pytest tests/test_record_anchor_gate_scope.py: 1 passed."
  - "Complexidade cognitiva aproximada por AST, antes e depois: _ler_saida_processo 15 -> 9; _executar_pytest_com_watchdog 31 -> 6; main 16 -> 9; coletar_pendencias 15 -> 2. Os tres primeiros foram os achados S3776 da IDE em suite_verde.py; o quarto, o achado em record_gate.py."
  - "O literal 'reports/' ocorre uma unica vez em scripts/ops/record_gate.py, como a constante _PREFIXO_REPORTS. O achado S1192 ja estava resolvido antes deste commit."
  - "Leitura integral do diff: nenhuma mensagem, codigo de saida (124 freeze, 125 worker crash) ou ordem de decisao do watchdog foi alterada."
  - "Portoes de ancora e de registro aprovados sobre a arvore staged que gerou este commit."
nao_verificado:
  - "SonarQube local: nao instalado nesta maquina. A metrica de complexidade e reproducao por AST, nao o medidor oficial; os numeros servem para comparar antes e depois, nao como valor absoluto do Sonar."
  - "Suite integral: executada pelo pre-commit deste commit, nao por esta revisao. A prova e o selo de arvore gravado pelo proprio pre-commit."
  - "Freeze real de 6 workers sob carga: os cenarios de watchdog sao simulados pelos testes (execucao normal, CPU ociosa, worker caido e heartbeat sem quebra de linha), nao reproduzidos em producao nesta rodada."
  - "Equivalencia formal das extracoes por teste de mutacao: a equivalencia foi verificada por leitura do diff e pela suite existente, nao por prova mecanica."
  - "Push e check-head remoto: o pre-push roda depois da publicacao e nao foi executado no momento em que este texto foi escrito."
revisoes_de_ancora:
  - registro: taxonomia-canonica-de-documentacao-e-relatorios
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
    caminhos:
    - scripts/ops/record_gate.py
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py, scripts/ops/suite_verde.py; este commit toca scripts/ops/record_gate.py, scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`), remocao do `int()` redundante em `io_counters()` e decomposicao de `coletar_pendencias`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: auditoria-2026-09-29-elo-de-autonomia-entre-politica-e-runtime
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: handoff-2026-09-17-interceptacao-da-reincidencia-e-uniao-da-evidencia
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: handoff-2026-09-23-nucleo-mcp-curadoria-codex
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-09-01-ancora-de-merge-e-instrucao-indexada
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-09-01-resolucao-de-skill-e-referencia-por-ponto-de-partida
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-09-08-alternancia-de-extensoes-no-portao-de-registro
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
    caminhos:
    - scripts/ops/record_gate.py
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py, scripts/ops/suite_verde.py; este commit toca scripts/ops/record_gate.py, scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`), remocao do `int()` redundante em `io_counters()` e decomposicao de `coletar_pendencias`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-09-13-g2-so-bloqueia-registro-vigente
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-09-13-portoes-enxutos-e-horizontais
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-09-17-uniao-da-evidencia-aula12-com-o-motor-bayesiano
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-09-18-saneamento-geral-de-linters-e-gate-remocao-citada
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
    caminhos:
    - scripts/ops/suite_verde.py
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py, scripts/ops/record_gate.py; este commit toca scripts/ops/suite_verde.py, scripts/ops/record_gate.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`), remocao do `int()` redundante em `io_counters()` e decomposicao de `coletar_pendencias`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-09-25-fechamento-pendencia-ci-ram
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-11-07-otimizacao-ux-portao-registro-e-congelamento-medicoes
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-11-13-avisos-do-portao-e-saude-da-malha
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-11-14-deps-refatoracoes-sonar-e-submodulos
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-11-17-suite-verde-loadfile-contra-flake-write-tree
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-11-24-ci-verde-e-otimizacao-suites
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-11-24-scrypt-sonarlint-codeql-schemathesis-exa
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-12-02-deps-watchdog-suite-calibracao-e-roadmap
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
    caminhos:
    - scripts/ops/record_gate.py
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py, scripts/ops/suite_verde.py; este commit toca scripts/ops/record_gate.py, scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`), remocao do `int()` redundante em `io_counters()` e decomposicao de `coletar_pendencias`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: validacao-2026-09-12-a-identidade-de-autoria-deixa-de-ser-prosa
    caminhos:
    - scripts/ops/record_gate.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/record_gate.py; este commit toca scripts/ops/record_gate.py. Natureza da mudanca: decomposicao de `coletar_pendencias` em `_acumular_pendencias`, `_varrer_pendencias_do_corpus` e `_pendencias_abertas`; a primeira declaracao de cada id, as resolucoes, o vencimento e a ordenacao permanecem. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
  - registro: agent-calibration-daily-2026-12-02
    caminhos:
    - scripts/ops/suite_verde.py
    parecer: 'Ancora reconferida em 2026-12-02. O registro ancora em scripts/ops/suite_verde.py; este commit toca scripts/ops/suite_verde.py. Natureza da mudanca: decomposicao do watchdog (`_marcador_no_buffer`, `_PoliticaWatchdog`, `_decidir_por_silencio` e acoes de `main`) e remocao do `int()` redundante em `io_counters()`; nenhuma mensagem, codigo de saida ou ordem de decisao mudou. Revisao de ancora, nao de merito; o registro historico nao foi reescrito.'
---
# Refatoracao do watchdog da suite e higiene de lint

## Resumo

Este commit fecha os quatro achados que a IDE apontou em `scripts/ops/suite_verde.py` e `scripts/ops/record_gate.py`, com uma excecao que ja estava resolvida: a constante de `"reports/"` existia desde antes. O diff e de refatoracao e higiene; nao ha mudanca de contrato, de mensagem ou de codigo de saida.

O commit anterior (`af75bcdb`) publicou a auditoria de referencias e reconciliou 70 ancoras. Este e o commit seguinte, aprovado na ordem de trabalho: remover o `int()` redundante, decompor as funcoes de complexidade alta e registrar a verificacao. A constante `_PREFIXO_REPORTS` foi conferida e mantida; nada foi extraido porque nada faltava extrair.

## 1. Achados da IDE e triagem

Os numeros de linha abaixo sao os da arvore anterior a esta refatoracao (`180019b9` para `record_gate.py`, `5b6860e4` para `suite_verde.py`).

| Achado | Local | Veredito | Tratamento |
| :--- | :--- | :--- | :--- |
| S1192, literal `"reports/"` repetido | `record_gate.py` | Ja resolvido | `_PREFIXO_REPORTS` ja era a unica ocorrencia do literal; nenhuma alteracao necessaria |
| `int()` redundante em `io_counters()` | `suite_verde.py:434` | Confirmado | `read_bytes` e `write_bytes` ja sao inteiros; chamada removida |
| S3776, complexidade cognitiva | `suite_verde.py:438` (`_ler_saida_processo`) | Confirmado | Deteccao de marcador extraida para `_marcador_no_buffer` |
| S3776, complexidade cognitiva | `suite_verde.py:486` (`_executar_pytest_com_watchdog`) | Confirmado | Politica em `_PoliticaWatchdog`; decisao em `_decidir_por_silencio`; abortos e heartbeat em funcoes nomeadas |
| S3776, complexidade cognitiva | `suite_verde.py:827` (`main`) | Confirmado | `_interpretar_argv` e uma funcao `_acao_*` por acao |
| S3776, complexidade cognitiva | `record_gate.py:512` (`coletar_pendencias`) | Confirmado | Varredura, acumulacao e selecao extraidas para tres funcoes |

O `int()` foi o unico achado com efeito funcional nulo: a conversao era redundante, nao errada. Os achados S3776 e S1192 sao de estilo e nao sao portao do projeto; foram tratados porque estavam no escopo aprovado, nao porque bloqueassem o commit.

## 2. O que mudou em `suite_verde.py`

### 2.1 Leitura da saida

`_marcador_no_buffer(texto, buf_linha)` concentra a regra que estava no meio do laco de leitura:

- acumula o chunk na janela de 1024 caracteres;
- procura qualquer marcador de `_WORKER_CRASH_MARKERS` no acumulado em minusculas;
- corta a cauda em `\n` ou `\r` quando o chunk contem quebra de linha.

A janela e o corte sao os mesmos de antes. O que mudou e que a regra agora tem nome e pode ser testada sem abrir um processo.

### 2.2 Politica do watchdog

`_PoliticaWatchdog` e um `NamedTuple` com `stall`, `hard`, `poll`, `passo`, `limite_ociosas` e `intervalo_heartbeat`. O classmethod `derivada()` reconstroi a regra que antes estava espalhada em quatro variaveis no corpo do laco:

- `passo = min(poll, 0.2 se stall < 2.0, senao poll)`;
- `limite_ociosas = 1 se stall < 2.0, senao 2`;
- `intervalo_heartbeat = max(30.0, stall / 2.0)`.

NamedTuple, e nao dataclass, por um motivo medido: `tests/test_suite_verde.py` carrega o modulo por `exec_module` sem registra-lo em `sys.modules`, e `@dataclass` resolve o modulo pelo nome. A primeira tentativa com `@dataclass` quebrou a coleta com `AttributeError: 'NoneType' object has no attribute '__dict__'`. O `NamedTuple` nao tem essa dependencia.

### 2.3 Decisao por silencio

`_decidir_por_silencio()` devolve `(codigo, sondas_ociosas, ultimo_heartbeat)`, com tres estados:

- `None`: continua o laco;
- `_ENCERRADO`: o processo terminou durante a sonda de atividade, e o laco deve sair;
- qualquer outro inteiro: codigo de saida do aborto.

A sentinela `_ENCERRADO = -1` existe porque `-1` nao e codigo de saida possivel: sem ela, o laco nao distinguiria "processo encerrou" de "abortar com -1". A ordem das decisoes foi preservada:

1. crash de worker;
2. teto duro de silencio;
3. silencio abaixo do limite (zera sondas ociosas);
4. sonda de CPU/IO/filhos;
5. processo encerrado durante a sonda (sai do laco);
6. arvore ativa (heartbeat) ou ociosa (aborta depois do limite de sondas).

As mensagens e os codigos tambem foram preservados: `124` para freeze duro e freeze por CPU ociosa, `125` para worker crash. `_abortar_por_crash`, `_abortar_por_freeze` e `_anunciar_progresso` mantem o texto e o `flush=True` que o pre-commit ja exibia.

### 2.4 Dispatch de `main`

`_interpretar_argv()` separa acao e argumentos com a mesma regra de antes: primeiro argumento sem `-` e acao; caso contrario, `ensure`. Cada acao virou uma funcao (`_acao_invalidar`, `_acao_check`, `_acao_check_head`), e o bloco de mensagem de acao desconhecida ficou no mesmo lugar. `os.environ.setdefault("SOTA_SUITE_WORKERS", "6")` continua sendo a primeira linha de `main`.

## 3. O que mudou em `record_gate.py`

`coletar_pendencias()` agora e so orquestracao:

```python
declaradas, resolvidas = _varrer_pendencias_do_corpus()
abertas = _pendencias_abertas(declaradas, resolvidas, hoje)
return abertas, sorted(resolvidas - set(declaradas))
```

As tres funcoes extraidas preservam as regras:

- `_acumular_pendencias`: a primeira declaracao de um id vence (`if pid not in declaradas`), e toda resolucao vista entra no conjunto, mesmo de registro posterior;
- `_varrer_pendencias_do_corpus`: ignora frontmatter ausente e percorre o mesmo `_corpus_do_indice()`;
- `_pendencias_abertas`: descarta resolvidas, marca `vencida`, ordena por `(not vencida, prazo ou 9999-12-31, id)`.

`_PREFIXO_REPORTS` foi conferido: o literal `"reports/"` aparece uma unica vez no arquivo, na propria constante. O achado S1192 nao se aplicava mais ao estado atual.

## 4. Verificacoes

### 4.1 Rodadas nesta revisao

| Verificacao | Comando | Resultado |
| :--- | :--- | :--- |
| Lint | `ruff check scripts/ops/suite_verde.py scripts/ops/record_gate.py` | limpo |
| Formato | `ruff format --check` nos dois arquivos | limpo |
| Tipos | `pyright --project pyproject.toml` nos dois arquivos | 0 errors, 0 warnings, 0 informations |
| Testes do watchdog | `pytest tests/test_suite_verde.py tests/test_suite_isolada.py` | 50 passed |
| Testes do portao | `pytest tests/test_record_gate_merge.py tests/test_record_gate_remocao_citada.py tests/test_record_index.py` | 61 passed |
| Escopo da ancora | `pytest tests/test_record_anchor_gate_scope.py` | 1 passed |
| Complexidade | medidor AST proprio, antes e depois | ver tabela abaixo |

| Funcao | Antes | Depois |
| :--- | ---: | ---: |
| `_ler_saida_processo` | 15 | 9 |
| `_executar_pytest_com_watchdog` | 31 | 6 |
| `main` | 16 | 9 |
| `coletar_pendencias` | 15 | 2 |

O medidor e uma aproximacao: conta `if`, `for`, `while`, `except`, `if` ternario, `assert`, compreensoes e operadores booleanos, sem a distincao fina de aninhamento do Sonar. Ele reproduziu os mesmos alvos que a IDE apontou e serve para comparar antes e depois; nao e o valor oficial do Sonar.

### 4.2 Nao rodadas nesta revisao

- SonarQube local: nao instalado.
- Suite integral: roda no `pre-commit` deste commit. O selo de arvore e a evidencia.
- Freeze real de 6 workers: os testes simulam os cenarios; nao houve reproducao em producao nesta rodada.
- Teste de mutacao para provar equivalencia das extracoes: a equivalencia e por leitura e pela suite existente.
- `pre-push` e `check-head` remoto: rodam depois da publicacao.

### 4.3 Correcao depois da primeira medicao

O primeiro `pre-commit` desta arvore reprovou em `test_o_corpus_resolve_tambem_sem_o_repositorio_irmao`. A causa nao era o codigo refatorado: o proprio relatorio citava dois caminhos do diretorio `nucleo` (o kernel e o arquivo compartilhado) como se fossem do Site, mas eles existem apenas na raiz multiprojeto ao lado. No clone, os dois nao resolvem.

A correcao nao foi "citar com cuidado". O principio e outro: caminho que so resolve porque a raiz multiprojeto esta no disco ao lado nao pertence a um documento deste repositorio. O guard resolve cada caminho citado contra o clone, e a narrativa faz parte do documento -- por isso a regra vale igual para a prosa e para a tabela. O campo `referencias_nao_resolviveis` cobre o caso oposto: o autor precisa citar de proposito um caminho que sabe que aqui nao resolve. Nao era o caso.

A troca dos dois caminhos por nomes de arquivo sem barra -- `kernel.md` e `nucleo_compartilhado.json`, morando na raiz multiprojeto -- foi consequencia do principio, nao o principio. A primeira tentativa falhou porque corrigiu uma ocorrencia e deixou a outra na secao que narrava a falha; a segunda, que reescreveu esta secao, passou nos dois testes. E o mesmo modo de falha que barrou o commit anterior: caminho que so resolve pela vizinhanca do disco nao e caminho deste repositorio.

## 5. Envelope padrao ouro

O envelope deste commit, na ordem em que os portoes rodam:

1. `record_anchor_gate.ps1` sobre o conteudo em stage: frontmatter obrigatorio, supressores e credenciais.
2. `record_gate.py`: ancoras dos registros, ampliacoes e pendencias.
3. `sota:audit` / `cwv_gate.ps1`: performance, acessibilidade, CVE e SRI contra `http://localhost:3000`.
4. `suite_verde.py ensure`: suite integral com cobertura e gravacao do selo da arvore.
5. `pre-push`: `suite_verde.py check-head` contra `HEAD^{tree}`.

O commit so existe se os quatro primeiros passarem. O push so acontece se o quinto passar. Nenhum deles foi executado com `--no-verify` ou variavel de bypass.

## 6. Protocolo de handoff

### Estado ao final deste commit

- Repositorio: `Site`, branch `master`.
- Antes deste commit: `af75bcdb` (auditoria de referencias), com `origin/master` uma publicacao atras.
- Este commit: refatoracao do watchdog e das pendencias, sem mudanca de contrato.
- Arvore de trabalho: limpa depois do commit, exceto por artefatos de medicao que o proprio `suite_verde.py` sabe isentar.

### O que o proximo condutor deve fazer

1. Confirmar o hash e o selo: `git log -1 --oneline` e `uv run --no-sync python scripts/ops/suite_verde.py check-head`.
2. Publicar: `git push origin master`. O `pre-push` valida o selo contra `HEAD^{tree}` e falha se ele nao existir.
3. Se o push for recusado, nao usar `--no-verify`: medir a suite de novo e investigar o motivo.
4. Conferir que nao sobrou `.coverage.*` nao rastreado fora de `reports/cwv/`; `cacheavel()` reprova a gravacao do selo nesse caso.

### O que nao tocar

- o diretorio `nucleo`, o arquivo `kernel.md`, o `nucleo_compartilhado.json`, o `SOUL.md` e os adaptadores gerados (esses moram na raiz multiprojeto, nao no Site).
- `.claude/GOVERNANCA`, `governance`, `vscode`, `antigravity*`, `.codex` e `.claude`.
- Hooks em `.husky/`: a regra e investigar o achado, nunca desligar o portao.

### Reversao

O commit e refatoracao pura. `git revert <sha>` devolve o comportamento anterior sem migracao de dados. Se apenas o watchdog precisar voltar, os pontos de entrada sao `_executar_pytest_com_watchdog` e `_decidir_por_silencio`; se apenas as pendencias, `coletar_pendencias`.

## 7. Revisoes de ancora

Os 33 registros declarados em `revisoes_de_ancora` sao a uniao dos que ancoram em `scripts/ops/suite_verde.py` e `scripts/ops/record_gate.py`. Cada entrada foi incluida porque o caminho ancorado mudou neste commit, nao porque o merito do registro tenha sido reavaliado. Nenhum registro historico foi reescrito. A distincao importa: revisao de ancora atesta que o contrato citado continua vivo; revisao de merito exigiria reler o conteudo e esta fora do escopo.

## 8. Limites conhecidos

- A metrica de complexidade e aproximada; o Sonar oficial nao rodou.
- `_validar_arvore_contra_marcador` continua sendo a funcao mais complexa do `suite_verde.py` pela metrica aproximada, mas nao estava entre os achados da IDE e nao foi tocada para nao ampliar o diff sem necessidade.
- O teste do watchdog usa processos curtos e tempos artificiais; ele cobre a logica de decisao, nao a latencia real de uma suite de oito minutos.
- A suite integral e o pre-push sao a evidencia final; este texto nao antecipa o resultado deles.
