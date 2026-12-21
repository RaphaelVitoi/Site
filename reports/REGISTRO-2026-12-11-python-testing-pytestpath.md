---
id: registro-2026-12-11-python-testing-pytestpath
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-11T15:52:28-03:00
commit: 68773ec8
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-11
verificado:
  - "runtime Python integro pos-reboot: .venv e PATH em 3.15.3, pyvenv.cfg consistente, pytest 9.2.0 importa, api.v1.server importa (exit 0)"
  - "falha da extensao ms-python isolada no log 20261211T123506: TypeError untildify(undefined) em P.update ao resolver this.testing.pytestPath (12:36:03 e 15:39:59); na sessao pre-reboot (09:34:57) a extensao ativava e resolvia o .venv"
  - ".vscode/settings.json declara python.testing.pytestPath='pytest' (JSON valido, 293 chaves); nenhuma outra chave alterada"
nao_verificado:
  - "ativacao da extensao apos reload da janela (requer reload pelo usuario no Antigravity IDE; criterio: novo Python.log sem 'extension activation failed')"
  - "CI remoto do push"
---

# REGISTRO — python.testing.pytestPath explícito (ativação da extensão Python)

Pós-reboot, a extensão `ms-python.python` do Antigravity IDE passou a falhar
na ativação (`extension activation failed [TypeError: Cannot read properties
of undefined (reading 'replace')]` em `untildify`, via `P.update` →
`resolveActiveInterpreter`/`activateComponents`). O runtime está íntegro
(.venv e PATH em CPython 3.15.3, `pyvenv.cfg` consistente, pytest 9.2.0 e
imports do Nexus OK) — o defeito é da inicialização da extensão: o workspace
declarava `python.testing.pytestEnabled`/`pytestArgs` mas nunca
`python.testing.pytestPath`, e o caminho de resolução
(`_(resolveAny(this.testing.pytestPath))`) recebe `undefined` quando o
default não chega, o que `untildify` não tolera. Correção: declarar
`python.testing.pytestPath: "pytest"` (o próprio default da extensão) no
`.vscode/settings.json`. Na sessão pré-reboot (09:34:57) a extensão ativava
e resolvia o `.venv` normalmente, então o gatilho é a corrida de
inicialização pós-boot, não mudança de código.

Evidência (comandos literais desta rodada):

```text
.venv python --version                 -> Python 3.15.3 (PATH e pyvenv.cfg consistentes)
check_python_venv.py (venv)            -> pytest OK 9.2.0; api.v1.server import OK; EXIT 0
Python.log 20261211T123506             -> 12:36:03/15:39:59 activation failed (untildify)
Python.log 20261211T093311 (pre-reboot)-> 09:34:57 packages checker id=.venv/Scripts/python.exe (ativou)
settings.json apos edicao               -> JSON OK 293 chaves; pytestPath='pytest'
```
