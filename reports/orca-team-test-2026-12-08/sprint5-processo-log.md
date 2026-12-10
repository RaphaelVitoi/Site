---
id: sprint5-processo-log
tipo: processo
escopo: Site
ecossistema: nexus-sota
autor:
  "Tinsel Alpha Free [Tier 1] -- modelo=tinsel-alpha-free condutor=opencode"
criado_em: 2026-12-10T00:00:00-03:00
atualizado_em: 2026-12-10T00:00:00-03:00
classes: [interno, medido]
verificado:
  - "Sprint 5 F0-F6 executada e verificada hop a hop pela Virtus (ids no corpo)"
  - "Suite targeted 99 passed via .venv do Site (Tier 1, 2026-12-10)"
  - "Validador benchmarks-v2 exit 0 pos-errata (86 linhas, 0 violacoes)"
nao_verificado:
  - "Precisao do estimador (F4 reprovou os limiares globais sobre n=3)"
  - "started_at de origem runtime (ausente nas fontes; fila/execucao
    prospectivos dependem de R-OBS-1)"
  - "Geracao extra do drill F6 da Sprint 4 (causa nao verificada nos records)"
config_medida:
  congelada_em: "2026-12-10"
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  python_da_suite: "3.15.3"
caminhos:
  - reports/orca-team-test-2026-12-08/sprint5-processo-log.md
revisoes_de_ancora:
  - registro: auditoria-2026-09-12-o-ci-vermelho-que-nenhum-portao-local-media
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: handoff-2026-09-23-ci-ram-e-rustfmt-staged
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: handoff-2026-09-23-nucleo-mcp-curadoria-codex
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: handoff-2026-10-05-fechamento-do-ciclo-medicoes-cwv-e-cacheabilidade
    caminhos:
      - scripts/ops/suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-09-01-cobertura-nao-executada-declarada
    caminhos:
      - tests/conftest.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-09-13-append-em-jsonl-e-suite-em-todos-os-nucleos
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-09-14-saneamento-linter-e-tipagem-tests-e-skills
    caminhos:
      - tests/test_suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-09-18-dream-rsi-ligado-aula12-localizada-e-bounty-a-iniciar
    caminhos:
      - tests/conftest.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-09-19-refatoracao-sonar-python-e-icm
    caminhos:
      - scripts/ops/suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-09-23-otimizacao-cache-suite-verde-e-paralelismo
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-09-25-fechamento-pendencia-ci-ram
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-10-04-http-metrics-correlation-e-worker-shutdown
    caminhos:
      - scripts/ops/suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-10-18-resolucao-sonarqube-e-saneamento-global
    caminhos:
      - scripts/ops/suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-10-20-harmonizacao-tier1-e-gemini-38
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-10-26-saneamento-tipagem-linters-e-reconciliacao-de-ancoras
    caminhos:
      - tests/test_guard_memoria.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-11-01-saneamento-ascii-e-higiene-testes-timesfm
    caminhos:
      - tests/conftest.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
      - scripts/ops/suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-11-17-suite-verde-loadfile-contra-flake-write-tree
    caminhos:
      - scripts/ops/suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
    caminhos:
      - scripts/ops/suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-12-02-otimizacao-suite-batch-cache-pread-prepush
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/conftest.py
      - tests/test_suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-12-02-refatoracao-watchdog-suite-verde-e-higiene-de-lint
    caminhos:
      - scripts/ops/suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-12-09-pos-handoff-sonar-calibracao
    caminhos:
      - scripts/ops/suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-12-09-suite-verde-gitcommon
    caminhos:
      - scripts/ops/suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: agent-calibration-daily-2026-12-02
    caminhos:
      - scripts/ops/suite_verde.py
      - tests/test_suite_verde.py
    parecer: >-
      Ancora revisada na Sprint 5 (2026-12-10): mudanca aditiva nos caminhos
      decla rados tocados por este commit (guarda de interpretador em
      suite_verde.py/tes t_suite_verde.py; guarda de coleta em
      tests/conftest.py; mock de leitura no 
      teste --once de test_guard_memoria.py, conforme o caminho). Nenhuma
      afirmaca o datada deste registro e alterada: o que ele afirmou sobre esses
      arquivos c ontinua verdadeiro nos pontos e datas em que afirmou; a revisao
      registra a m udanca sobancora para o portao.
  - registro: registro-2026-12-08-canal-direto-aeris
    caminhos:
      - .agents/skills/fractal-delegation/SKILL.md
    parecer: >-
      Ancora revisada na formalizacao Sprint 5 (2026-12-10): acrescimo aditivo
      no 
      paragrafo 12 da skill fractal-delegation (Aeris estimador-consultor),
      aprova do no veredito F5 do Ars + ordem expressa do Tier 0; nenhuma linha
      preexiste nte alterada no significado. As afirmacoes datadas deste
      registro seguem ver dadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-08-criterio-skill-metacognicao
    caminhos:
      - .agents/skills/fractal-delegation/SKILL.md
    parecer: >-
      Ancora revisada na formalizacao Sprint 5 (2026-12-10): acrescimo aditivo
      no 
      paragrafo 12 da skill fractal-delegation (Aeris estimador-consultor),
      aprova do no veredito F5 do Ars + ordem expressa do Tier 0; nenhuma linha
      preexiste nte alterada no significado. As afirmacoes datadas deste
      registro seguem ver dadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-08-emenda-e-tier1-orca
    caminhos:
      - .agents/skills/fractal-delegation/SKILL.md
    parecer: >-
      Ancora revisada na formalizacao Sprint 5 (2026-12-10): acrescimo aditivo
      no 
      paragrafo 12 da skill fractal-delegation (Aeris estimador-consultor),
      aprova do no veredito F5 do Ars + ordem expressa do Tier 0; nenhuma linha
      preexiste nte alterada no significado. As afirmacoes datadas deste
      registro seguem ver dadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-08-farol-guarda-aeris
    caminhos:
      - .agents/skills/fractal-delegation/SKILL.md
    parecer: >-
      Ancora revisada na formalizacao Sprint 5 (2026-12-10): acrescimo aditivo
      no 
      paragrafo 12 da skill fractal-delegation (Aeris estimador-consultor),
      aprova do no veredito F5 do Ars + ordem expressa do Tier 0; nenhuma linha
      preexiste nte alterada no significado. As afirmacoes datadas deste
      registro seguem ver dadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-08-reforco-calibrado
    caminhos:
      - .agents/skills/fractal-delegation/SKILL.md
    parecer: >-
      Ancora revisada na formalizacao Sprint 5 (2026-12-10): acrescimo aditivo
      no 
      paragrafo 12 da skill fractal-delegation (Aeris estimador-consultor),
      aprova do no veredito F5 do Ars + ordem expressa do Tier 0; nenhuma linha
      preexiste nte alterada no significado. As afirmacoes datadas deste
      registro seguem ver dadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-08-ritual-2330-aeris
    caminhos:
      - .agents/skills/fractal-delegation/SKILL.md
    parecer: >-
      Ancora revisada na formalizacao Sprint 5 (2026-12-10): acrescimo aditivo
      no 
      paragrafo 12 da skill fractal-delegation (Aeris estimador-consultor),
      aprova do no veredito F5 do Ars + ordem expressa do Tier 0; nenhuma linha
      preexiste nte alterada no significado. As afirmacoes datadas deste
      registro seguem ver dadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-08-skill-fractal-delegation
    caminhos:
      - .agents/skills/fractal-delegation/SKILL.md
    parecer: >-
      Ancora revisada na formalizacao Sprint 5 (2026-12-10): acrescimo aditivo
      no 
      paragrafo 12 da skill fractal-delegation (Aeris estimador-consultor),
      aprova do no veredito F5 do Ars + ordem expressa do Tier 0; nenhuma linha
      preexiste nte alterada no significado. As afirmacoes datadas deste
      registro seguem ver dadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-08-snapshot-saude-e-paralelismo
    caminhos:
      - .agents/skills/fractal-delegation/SKILL.md
    parecer: >-
      Ancora revisada na formalizacao Sprint 5 (2026-12-10): acrescimo aditivo
      no 
      paragrafo 12 da skill fractal-delegation (Aeris estimador-consultor),
      aprova do no veredito F5 do Ars + ordem expressa do Tier 0; nenhuma linha
      preexiste nte alterada no significado. As afirmacoes datadas deste
      registro seguem ver dadeiras nos pontos e datas em que as afirmou.
  - registro: registro-2026-12-09-orca-fechamento
    caminhos:
      - reports/orca-team-test-2026-12-08/marionetista-t20-skeleton-draft.md
    parecer: >-
      Ancora revisada na formalizacao Sprint 5 (2026-12-10): a regra 7 do
      rascunho
       T20 ganhou a clausula de vice-lideranca do Ars (pacote F5 aprovado com
      cond
      icoes pelo Ars + ordem expressa do Tier 0); demais regras intactas. As
      afirm acoes datadas deste registro seguem verdadeiras nos pontos e datas
      em que as
       afirmou.
---

# Processo Sprint 5 — envelope log (acompanhamento do Tier 1)

- Início: 2026-12-10, por ordem direta do Tier 0 ("Inicie").
- Missão: `task-sprint5-laya-determinismo-formalizacao-2026-12-10.md` @
  `9e09c271` (contrato laya 0.6 + determinismo da suíte + piloto prospectivo +
  formalização).
- Coordenação: Virtus (despacha hops; membros retornam a ela). Gate: Ars.
  Estimador: Aeris prevê cada hop antes do dispatch (template prospectivo R2
  ativo; `t_start` null declarado enquanto o runtime não expuser fonte não-null
  — spec `observability-runtime-asks-2026-12-10.md` R-OBS-1).
- Canal de retorno: mailbox do remetente
  `term_a59e0b88-bff7-44ef-8076-46506719886b` (terminal `TINSEL-DESIGN-AERIS`).
- Vigia orientada a evento (otimização Sprint 4): status por marco da Virtus é o
  timer primário; leitura do mailbox abre todo turno do Tier 1; zero polling e
  nenhum timer de parede fingido entre turnos.

## Fases

| Fase                                  | Dono                   | Estado       | Evidência (ids)    |
| :------------------------------------ | :--------------------- | :----------- | :----------------- |
| F0 envelope Virtus (coordenação)      | Tinsel → Virtus        | enviado      | `msg_42b21248c57c` |
| F0 envelope Ars (moldura + gates)     | Tinsel → Ars           | enviado      | `msg_318fad2e50f7` |
| F0 moldura Sprint 5                   | Ars/Virtus             | fechado      | `msg_8e71ffcccaa0` |
| F0 critérios de aceite                | Sentinela (via Virtus) | fechado      | `msg_e24eb2373b8f` |
| F0 template prospectivo ativo (R2)    | Aeris (via Virtus)     | fechado (S4) | `msg_a838bbf8a250` |
| F1 Diagnóstico do contrato laya       | Argus+Artifex (Virtus) | fechado      | `msg_325842e7465e` |
| F2 Correção TDD no lado arbitrado     | Artifex (via Virtus)   | fechado      | `msg_adb9116366b1` |
| F3 Determinismo da suíte              | Artifex+Sentinela      | fechado      | `msg_b8f324e3a625` |
| F4 Piloto prospectivo (backtest vivo) | Aeris/Virtus           | fechado      | `msg_5b0487d60c5d` |
| F5 Pacote de formalização             | Virtus → Ars (gate)    | fechado      | `msg_67304c2ef15a` |

## Checkpoints

- 2026-12-10 (início): envelopes F0 enviados — Virtus `msg_42b21248c57c`, Ars
  `msg_318fad2e50f7`; ambos iniciaram turno.
- 2026-12-10T10:54:50Z (Ars `msg_8e71ffcccaa0`): F0 do Ars formalizado — moldura
  = brief @`9e09c271` (ausência de plano Sprint 5 próprio declarada; spot de
  partida conferido por ele) + gates por fase registrados.
- 2026-12-10T10:55:20Z (Virtus `msg_aa92293129a4`): status intermediário —
  moldura formalizada, template R2 satisfeito com limitação nomeada, critérios
  despachados à Sentinela (`msg_514a62b173ee`); nenhum hop ainda.
- 2026-12-10T10:57:08Z (Virtus `msg_bfbf2560d404`): **F0 FECHADO (3/3)** —
  critérios da Sentinela publicados (`msg_e24eb2373b8f`); run
  `run_0807ed12c04b` + DAG F1 `task_100215500c03` → F2 `task_0b01f58eee1f` → F3
  `task_dff319ada10c` → F4 `task_63cc91bed20c` → F5 `task_ef3087c1893f`.
  Consulta de previsão do F1 ao Aeris: `msg_a50527c03e94`.
- 2026-12-10T10:57:56Z (Virtus `msg_d682ff97c934`): **F1 despachado** — Aeris
  previu **83s** [42,166] σ42 (célula inventario×Argus n=5 direta, OOD=false);
  Virtus comprometeu **130s divergente com motivo** (fator de coordenação
  dual-executor distinto do qualificador embutido — regra calibrada da Sprint 4
  aplicada na estreia); timer 88–214s; dispatch `ctx_c4cc990cf9ed` às 10:57:37Z
  ao Argus, com medições do Artifex por question direta.
- 2026-12-10T11:09:22Z (Virtus `msg_325842e7465e`): **F1 fechado** — hipótese
  arbitrada: **resolução sombreada pela invocação** (não ambiente atrasado do
  Site, não teste adiantado). `.venv` do Site resolve laya 0.6.0; o `python` do
  PATH resolve a venv raiz (0.5.13) — probe re-executado nos dois
  interpretadores, idêntico ao inventário. Histórico: pin ≥0.6.0 + teste 0.6.
  entraram juntos em `ed054995` (com 24 verdes em 0.6.0; `uv sync` não executado
  por limitação de wheel); fallback 0.5.4 de `3215dcd5`. Lado certo: rodar a
  suíte pelo interpretador da `.venv` do Site, preservando teste e pin. Real do
  F1: **185s** — dentro do timer do compromisso (88–214s) mas **acima de
  previsto+2σ (167s): anomalia nomeada** pela definição do design, sem
  escondê-la atrás do timer. Nota prospectiva: `brief_fetched_at` não-null neste
  dispatch (10:57:58Z) — a fonte (2) do template existe aqui (fila≈21s,
  exec≈164s se o F4 a adotar).
- 2026-12-10T11:10:11Z (Virtus `msg_291cf2d78ea6`): **F2 despachado** — Aeris
  100s [50,200] σ50 (célula correcao-disjunta×Artifex n=5 direta, OOD=false);
  Virtus **aceitou 100s sem divergir** (nenhum fator medido distinto do
  qualificador embutido — regra calibrada aplicada no sentido inverso); dispatch
  `ctx_ecda1d62964d` às 11:09:50Z ao Artifex (vermelho via PATH, verde via
  `.venv` do Site; teste+pin preservados). Timer 50–200s.
- 2026-12-10T11:12:18Z (Virtus `msg_adb9116366b1`): **F2 fechado** — único
  arquivo `tests/conftest.py` (+25): guarda de interpretador na coleta que falha
  com `RuntimeError` nomeando atual vs esperado; teste 0.6, pin e
  `laya_bridge.py` intactos. Re-medições da Virtus: `.venv` do Site → 24 passed
  (exit 0); `python` do PATH → ImportError de coleta (exit 4) nomeando
  `.gemini\.venv` vs `Site\.venv`. Real do F2: **98s** vs Aeris/ Virtus 100s
  (desvio −2s), sem anomalia.
- 2026-12-10T11:13:12Z (Virtus `msg_7df2494bb768`): **F3 despachado** — Aeris
  240s [120,600] σ120 (classe **nova** determinismo-suíte n=0; base = piso
  observado integral ancorado em 240s **sem somar componentes** — regra
  classe-nova da Sprint 4 aplicada; OOD, contagem 5/9); Virtus aceitou 240s sem
  divergir. Timer 120–480s; dispatch `ctx_162adb96233f` às 11:12:51Z com aceite
  travado (2 integrais consecutivas verdes verbatim + targeted nas duas,
  contagens idênticas, 6 skips nomeados, freeze explicado/reproduzido sob
  controle, processo novo/cache declarado).

## Otimização de permissões (aprovada pelo Tier 0, 2026-12-10)

- Diagnóstico: a cada início a Virtus pedia ao Tier 0 duas aprovações de edição
  — causa medida nas regras `ask` do `~/.config/opencode/opencode.json`:
  `external_directory: ask` (escrever na árvore do Site, fora do workspace
  dela) + `shell: ask` (comandos `orca orchestration` fora da allowlist git).
  `edit` já era `allow` global; o substrato dela não instrui pedir aprovação.
- Correção aplicada pelo Tier 1 no feudo de configuração, com guardrails
  pontuais: `external_directory` allow **só** para
  `C:/Users/rapha/.gemini/Site/**` (duas grafias de caminho) e `shell` allow
  **só** para `orca orchestration *`. Todo o resto segue `ask`; os denies
  posteriores (secrets, hooks, `iex`, `ExecutionPolicy`, sudo, firewall,
  operações git destrutivas) continuam prevalecendo por ordem. JSON validado.
- Roteamento de críticos: operação fora dessas allowlists ou de outra forma
  crítica (commit/push, escrita fora da árvore do Site) **passa pelo Tier 1 por
  mailbox antes de executar** — não ao Tier 0. Commit/push e escrita em charter
  seguem exigindo ordem expressa do Tier 0 (inalterado).
- Efeito: sessões já abertas podem manter o comportamento anterior até
  recarregar a configuração; vale a partir das próximas sessões/turnos com
  config recarregada. Acompanhamento confirma na prática nos próximos inícios.

## Checkpoints F3–F5 (continuação)

- 2026-12-10T11:26:43Z (Virtus `msg_7efa1139f5f5`): acuse da otimização de
  permissões — roteamento de críticos ao Tier 1 aceito; commit/push intacto na
  ordem expressa do Tier 0.
- 2026-12-10T11:35:13Z (Virtus `msg_999bce4e4928`, após status-question do Tier
  1 `msg_4842cee7f919`): **anomalia de timer do F3 nomeada** — ETA+2σ (480s)
  cruzou 11:20:51Z e a faixa superior (600s) às 11:22:51Z sem `worker_done`;
  decorrido 1.327s. A Virtus registra o atraso como dela (não checou o
  dispatch-show no cruzamento). Estado: integral 1 = 2.675 passed / 6 skipped /
  1 failed (watchdog timing sob xdist); duas pontas de investigação (margem do
  watchdog; guard `--once`). ETA revisado dela: checkpoint 11:45Z, conclusão
  estimada 11:42–11:50Z se a margem for a causa.
- 2026-12-10T11:44:17Z (Virtus `msg_b8f324e3a625`): **F3 fechado** — duas causas
  medidas corrigidas na raiz em 2 arquivos de teste (+15/−3, zero produção):
  `test_suite_verde.py` (margens do watchdog — falso freeze por margem sob carga
  xdist) e `test_guard_memoria.py` (leitura mockada abaixo dos tetos no teste
  `--once`; sem ela, pressão viva disparava ações reais no CliRunner). Aceite
  re-conferido: integrais 6 e 7 consecutivas verdes, contagens idênticas
  2.676/0/6, targeted laya 24 passed após cada uma, watchdog isolado 3/3, guard
  28/28, freeze de 99s **não reproduzido** sob condições controladas declaradas.
  Real: **1.846s** (anomalia por desenho: 5 integrais até as duas consecutivas).
- 2026-12-10T11:47:00Z (Virtus `msg_5b0487d60c5d`): **F4 fechado** — tabela viva
  sobre F1–F3: cobertura prévia 3/3, fallback 0/3; viés mediano 0,449 **FAIL**,
  erro mediano 0,551 **FAIL**, dentro-da-faixa 1/3, anomalia 2/3 (previsto+2σ) —
  limiares globais reprovados sobre n=3 com denominadores explícitos, retroativo
  não fundido. F1 único hop com fila/execução (via `brief_fetched_at`); F2/F3
  null declarados. Real do F4: 89s vs 137s, sem anomalia.
- 2026-12-10T11:48:19Z (Virtus `msg_ca0e0f87998f`): **F5 despachado ao Ars** —
  pacote `sprint5-f5-pacote-formalizacao.md` (não commitado); Aeris 64s [32,128]
  σ32 (gate×Ars n=7 direta); Virtus 100s divergente com motivo de volume
  material do pacote (timer 68–164s; dispatch 11:47:57Z). Escrita em charter só
  com veredito favorável + ordem do Tier 0.
- 2026-12-10T11:49:24Z (Virtus `msg_67304c2ef15a`): **F5 fechado — cadeia 5/5
  [completed]** no run `run_0807ed12c04b`; escrita em charter **não** executada
  (aguarda veredito incorporado + ordem expressa do Tier 0). Veredito do Ars por
  item (`msg_594ad6e76df4`): §1 evidência viva aprovada como registro honesto,
  **precisão NÃO aprovada** (viés 0,449 / erro 0,551 / dentro-da-faixa 1/3 /
  anomalia 2/3 reprovam os limiares como estimador calibrado; com n=3 reprova-se
  a alegação de precisão, não o circuito); §2 retroativo aprovado (consistente
  com S4/F5); §3 destino das 7 lições aprovado itemizado; §4 texto **APROVADO
  COM CONDIÇÕES** — duas frases exatas inseridas pelo Ars no pacote (precisão
  não garantida no §12; gate sobre acting-coordinator exige validação
  independente prévia + declaração no cabeçalho na regra 7) — aprovado como
  **processo/papéis, não como garantia de acurácia**; §5 fila de observabilidade
  aprovada como insumo não implementado; §6 condições aprovadas (zero edição em
  skill/substrato/T20 conferido por porcelain). Real do F5: **56s** vs Aeris 64
  (desvio −8s) / Virtus 100 divergente (−44s — a divergência para cima não se
  pagou neste hop, registrado sem suavizar). Resíduos: precisão do estimador não
  provada (calibração continuada); `started_at` ausente; `answered_at` de ask;
  `coordinator_handle` null + geração extra do drill; escrita em charter aguarda
  as duas condições do §6.

## Formalização executada (2026-12-10)

- Ordem do Tier 0 ("prossiga") após o veredito favorável do Ars no F5 —
  condições do §6 do pacote cumpridas (veredito por item + ordem expressa).
- Escrita aplicada exatamente nos dois pontos do pacote (com as frases do Ars
  incorporadas): acréscimo do Aeris estimador-consultor no §12 de
  `.agents/skills/fractal-delegation/SKILL.md` (precisão pontual não garantida;
  n=3 declarado; limiares como calibração continuada) e acréscimo da
  vice-liderança do Ars na regra 7 do rascunho T20 (consulta registrada +
  failover regulado; gate sobre acting-coordinator exige validação independente
  prévia + declaração no cabeçalho). Design atualizado para v1.6. Nenhum outro
  ponto de skill/substrato tocado.

## Correções e otimizações pós-Sprint 5 (Tier 1, 2026-12-10)

Ordem do Tier 0: "Corrija os desvios, otimize o processo e a arquitetura, dps
valide, commit e push." Desvios medidos → correções aplicadas:

1. **Estimador subestimou hops com estrutura não-modelada** (F1 dual-executor:
   83s→185s; F3 aceite repetitivo: piso 240s→1.846s em 5 integrais). Correção de
   arquitetura do estimador (design v1.5, §5): fator dual-executor ≥1,6×
   provisório com termo nomeado no `metodo`; hops com aceite de repetição
   preveem total = piso × tentativas declaradas.
2. **Anomalia de timer nomeada tarde pela coordinator** (F3: cruzamento das 480s
   sem dispatch-show; progress_note passivo não acorda). Correção de processo
   (design §4): conferência nos marcos ETA e ETA+2σ é dever explícito da
   coordinator, com nomeação no cruzamento — não sob demanda do Tier 1.
3. **Resolução de interpretador dependente de invocação** (F1: `.venv` do Site =
   laya 0.6.0; `python` do PATH = venv raiz 0.5.13). Correção de arquitetura na
   suíte: guarda `erro_interpretador` em `scripts/ops/suite_verde.py` — toda
   ação exceto `invalidate` falha cedo nomeando atual vs esperado quando há
   `.venv` no repo e o interpretador não é ela (sem `.venv` no disco, nada
   bloqueia — clones/CI sem ambiente pinado intactos). O import de `psutil` é
   tolerante para a guarda disparar também sob o `python` do PATH (erro nomeado,
   não `ModuleNotFoundError` cru — prova negativa executada pelo Tier 1). Testes
   unitários da guarda em `tests/test_suite_verde.py`. A guarda de coleta da F2
   (`tests/conftest.py`) segue como segunda linha no pytest direto.
4. **Log do processo com checkpoints duplicados** (acuse + anomalia do F3
   registrados duas vezes por appends em seções distintas): bloco duplicado
   removido nesta revisão.
5. **Divergência de compromisso para cima sem fator novo segue proibida** pela
   regra calibrada da Sprint 4 (Sprint 5: acertou em F3 por fator novo; errou em
   F5 por volume qualitativo já embutido) — sem mudança de regra, tabela
   julgável mantida pela chave dupla.
