---
id: registro-2026-12-19-pulso-fleuma-smoke
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-19T12:45:00-03:00"
atualizado_em: "2026-12-19T12:45:00-03:00"
classes:
  - interno
verificado:
  - "veredito SUCESSO em 20.349,7 ms (orcamento 90 s); seis nos chamados
    (phlegma, scintilla, acies, cauter, crux, cinis); prova exit 0;
    changed_files=[calc.py]; rolled_back=false"
  - "duas tentativas anteriores deram FALHOU porque o `python` da prova resolvia
    para o Python315 base sem pytest; o rollback restaurou calc.py nas duas,
    byte a byte"
nao_verificado:
  - "pulso no Site de producao com objetivo real: o smoke rodou em repo scratch
    no TEMP"
  - "caminho MCP fleuma-bridge vivo e Nod remoto; o LLM respondeu por
    gemini-3.5-flash-lite e qwen3.5:4b local"
caminhos:
  - engine/fleuma_pulse.py
  - scripts/ops/fleuma_pulse.py
---

# Registro 2026-12-19 - primeiro pulso Fleuma SUCESSO pos-hardening

Depois do endurecimento do `fleuma_pulse.py` (caps do Cauter, `max_key_tries`
menor e retry compacto sem persona), medi um pulso completo com o cliente LLM
real, em repo scratch isolado (`%TEMP%\opencode\fleuma_smoke_20261219`): uma
funcao `soma` com `-` em vez de `+` e um teste que reprova antes da correcao.

Resultado: `verdict=SUCESSO`, 20.349,7 ms, `nodes_called` com os seis papeis,
prova `python -m pytest test_calc.py -q` exit 0, apenas `calc.py` alterado e
nenhum rollback. Duas tentativas anteriores com a mesma maquina deram FALHOU
porque o `python` da prova resolvia para o Python315 base (sem pytest); o
rollback restaurou o arquivo nas duas, o que tambem confirma a seguranca.

Nao e um pulso de producao: nao houve objetivo real no Site nem uso do gateway
MCP fleuma-bridge. E a prova de que o braco executa o ciclo completo apos o
hardening.
