---
id: registro-2026-12-19-destilacao-memoria-tinsel
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: "2026-12-19T12:30:00-03:00"
atualizado_em: "2026-12-19T12:30:00-03:00"
classes:
  - interno
verificado:
  - "MEMORY.md 81648 -> 14696 chars (-82,0%), abaixo do teto HAC de 20000; backup MEMORY.md.bak-20261219-pre-destilacao"
  - "HAC evaluate_admissibility_gates com oversized_memories vazio para tinsel-alpha"
nao_verificado:
  - "meta de 11000 chars nao atingida: exigiria cortar fatos duraveis; o teto HAC de 20000 e o portao funcional"
  - "implementor/MEMORY.md (18020 chars, 90,1% do teto): memoria de outro condutor, nao editada por mim"
caminhos:
  - .claude/agent-memory/tinsel-alpha/MEMORY.md


---

# Registro 2026-12-19 - destilacao da memoria de tinsel-alpha

A memoria episodica estava em 81.648 chars (4,08x o teto HAC de 20.000) e
bloqueava qualquer `--promote` do ciclo autopoietico. Destilei preservando:

- licoes permanentes de substrato (permissions, scanner, record_gate, EOL,
  ruff, uv e afins);
- a cronologia em forma curta, com os numeros que sao ancora (nao logs);
- as decisoes com o porque e os caminhos/IDs que custam caro redescobrir.

Saiu o detalhe efemero ja superado. Backup integral em
`MEMORY.md.bak-20261219-pre-destilacao` (fora do git por `*.bak-*`).

O vetor de memoria do HAC fica zerado; o `--promote` segue bloqueado apenas
pelo ledger RL, cuja janela recente ainda nao tem 16 medidos.
