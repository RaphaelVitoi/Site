# S6-F1 Censo de schemas + resolucao de interpretador (Argus lead; Artifex co-executor ambiente/xdist — reply citado no worker_done)

- Freeze/extracao: inicio 2026-12-10T19:40:20.4355137-03:00 fim
  2026-12-10T19:41:01.9589173-03:00
- HEAD: 175c3d7c786280c52ee29820bb04abdacf9d02a1 | porcelain_count=1
- Runs amostrados (task-list --full): run run_36f6d6ef80dd tasks=5
  sha256_snapshot=704d30c6beebd1775187ca8fff02f639a45a1fb9950e79acfecde2173d05f524
  | run run_a1d74d387766 tasks=7
  sha256_snapshot=626723914ee2190af789f263e654504a07f46a6eceb3fce5b209a754d919a6f0
  | run run_0807ed12c04b tasks=5
  sha256_snapshot=04c7e4161399552d85e217b99a27c37f61ca38832510c456475b60984bb6ae50
  | run run_7d4f2e28b308 tasks=5
  sha256_snapshot=066744e90bab623d5e7f961e662842de3f9a8674ea0833a524cff83d337d7084
- Denominadores: tasks=22 (4 runs), dispatches com registro=17, worker-shows=17,
  mailbox worker_done (runs run_36/run_a1d/run_0807)=16, run-show=4.

## Censo por fonte (presenca nao-nula n/denominador; formato/tz do exemplo)

### task (task-list --full)

| campo                               | presenca | exemplo                                                      |
| ----------------------------------- | -------- | ------------------------------------------------------------ |
| task.id                             | 22/22    | task_4e029a9f816a                                            |
| task.run_id                         | 22/22    | run_36f6d6ef80dd                                             |
| task.parent_id                      | 0/22     |                                                              |
| task.created_by_terminal_handle     | 0/22     |                                                              |
| task.created_by_pane_key            | 0/22     |                                                              |
| task.created_by_process_incarnation | 0/22     |                                                              |
| task.created_by_run_generation      | 1/22     | 3                                                            |
| task.task_title                     | 22/22    | S2.2-EVIDENCIA markdown-url-policy caracterizacao (Argus)    |
| task.display_name                   | 22/22    | S2.2-EVIDENCIA markdown-url-policy caracterizacao (Argus)    |
| task.spec                           | 22/22    | S2.2-EVIDENCIA — Micro-missao piloto Sprint 2 (DAG no; posic |
| task.status                         | 22/22    | completed                                                    |
| task.deps                           | 22/22    | []                                                           |
| task.result                         | 17/22    | {"provenance":"worker_report","outcome":"succeeded","message |
| task.created_at                     | 22/22    | 2026-12-08 23:41:15                                          |
| task.completed_at                   | 17/22    | 2026-12-08T23:47:15.137Z                                     |

### dispatch (dispatch-show por task com dispatch)

| campo                             | presenca | exemplo                              |
| --------------------------------- | -------- | ------------------------------------ |
| dispatch.dispatched_at            | 17/17    | 2026-12-08 23:45:52                  |
| dispatch.brief_fetched_at         | 7/17     | 2026-12-08T23:50:31.724Z             |
| dispatch.completed_at             | 16/17    | 2026-12-08T23:47:15.135Z             |
| dispatch.created_at               | 17/17    | 2026-12-08 23:45:52                  |
| dispatch.last_heartbeat_at        | 0/17     |                                      |
| dispatch.progress_updated_at      | 0/17     |                                      |
| dispatch.capability_revoked_at    | 16/17    | 2026-12-08T23:47:15.135Z             |
| dispatch.follow_up_mail_at        | 1/17     | 2026-12-10 11:00:42                  |
| dispatch.assignee_orca_session_id | 17/17    | 905afca9-968e-49f0-bf41-52a373fef924 |
| dispatch.creator_orca_session_id  | 17/17    | 62df11ee-c58b-4bdf-b9b9-a9601431303d |
| dispatch.status                   | 17/17    | completed                            |
| dispatch.failure_count            | 17/17    | 0                                    |

### worker (worker-show por dispatch)

| campo                 | presenca | valores                                      |
| --------------------- | -------- | -------------------------------------------- |
| worker.state          | 17/17    | valores: succeeded; unsupervised             |
| worker.stage          | 17/17    | valores: context_only; settled               |
| worker.liveness       | 17/17    | valores: exited; live                        |
| worker.activity       | 16/17    | valores: ; idle; working                     |
| worker.lastActivity   | 16/17    | valores: ; 16m ago; 2m ago; 4m ago; just now |
| worker.waitingOnHuman | 17/17    | valores: unknown                             |

### mailbox worker_done (inbox --full dos 3 runs)

| campo                                     | presenca | exemplo                                                                                    |
| ----------------------------------------- | -------- | ------------------------------------------------------------------------------------------ |
| mailbox.worker_done.created_at            | 16/16    | 2026-12-08T23:54:07Z                                                                       |
| mailbox.worker_done.delivered_at          | 16/16    | 2026-12-08T23:54:07Z                                                                       |
| mailbox.worker_done.thread_id             | 0/16     |                                                                                            |
| mailbox.worker_done.run_id                | 16/16    | run_36f6d6ef80dd                                                                           |
| mailbox.worker_done.payload.taskId        | 16/16    | "task_cc9d8824d99a"                                                                        |
| mailbox.worker_done.payload.dispatchId    | 16/16    | "ctx_6852d6faa9c3"                                                                         |
| mailbox.worker_done.payload.outcome       | 16/16    | "succeeded"                                                                                |
| mailbox.worker_done.payload.filesModified | 5/16     | ["frontend/src/lib/markdown-url-policy.ts","frontend/src/lib/markdown-url-policy.test.ts"] |
| mailbox.worker_done.payload.reportPath    | 1/16     | "C:\\Users\\rapha\\.orca\\bots\\aeris\\memory\\benchmarks-2026-12-08.md"                   |

### run-show (4 runs)

| run                       | campos                                                                                                             |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| run-show run_36f6d6ef80dd | created_at=2026-12-08T23:40:37Z updated_at=2026-12-09T00:08:10Z coordinator_handle= consumer_generation=2 legacy=0 |
| run-show run_a1d74d387766 | created_at=2026-12-09T00:08:00Z updated_at=2026-12-10T10:10:03Z coordinator_handle= consumer_generation=4 legacy=0 |
| run-show run_0807ed12c04b | created_at=2026-12-10T10:55:54Z updated_at=2026-12-10T10:55:54Z coordinator_handle= consumer_generation=1 legacy=0 |
| run-show run_7d4f2e28b308 | created_at=2026-12-10T22:36:15Z updated_at=2026-12-10T22:36:15Z coordinator_handle= consumer_generation=1 legacy=0 |

## Resolucao de interpretador por contexto (probe TEMP argus-s6f1-context-probe.py: cwd/exe/VIRTUAL_ENV/PYTHONPATH/version/file/sys.path)

| contexto                                          | resultado                                      |
| ------------------------------------------------- | ---------------------------------------------- |
| A venv-Site cwd=Site                              | cwd=C:\Users\rapha\.gemini\Site                | exe=C:\Users\rapha\.gemini\Site\.venv\Scripts\python.exe              | PYTHONPATH= VIRTUAL_ENV=                                               | version=0.6.0  | file=C:\Users\rapha\.gemini\Site\.venv\Lib\site-packages\laya\__init__.py |
| B PATH-python cwd=Site                            | cwd=C:\Users\rapha\.gemini\Site                | exe=C:\Users\rapha\.gemini\.venv\Scripts\python.exe                   | PYTHONPATH= VIRTUAL_ENV=                                               | version=0.5.13 | file=C:\Users\rapha\.gemini\.venv\Lib\site-packages\laya\__init__.py      |
| C base-Python315 cwd=Site                         | cwd=C:\Users\rapha\.gemini\Site                | exe=C:\Users\rapha\AppData\Local\Programs\Python\Python315\python.exe | PYTHONPATH= VIRTUAL_ENV=                                               | version=ERROR  | file=                                                                     |
| D venv cwd=TEMP                                   | cwd=C:\Users\rapha\AppData\Local\Temp\opencode | exe=C:\Users\rapha\.gemini\Site\.venv\Scripts\python.exe              | PYTHONPATH= VIRTUAL_ENV=                                               | version=0.6.0  | file=C:\Users\rapha\.gemini\Site\.venv\Lib\site-packages\laya\__init__.py |
| E venv+PYTHONPATH=raiz-venv-sp cwd=Site           | cwd=C:\Users\rapha\.gemini\Site                | exe=C:\Users\rapha\.gemini\Site\.venv\Scripts\python.exe              | PYTHONPATH=C:\Users\rapha\.gemini\.venv\Lib\site-packages VIRTUAL_ENV= | version=0.5.13 | file=C:\Users\rapha\.gemini\.venv\Lib\site-packages\laya\__init__.py      |
| F venv+VIRTUAL_ENV=raiz (sem PYTHONPATH) cwd=Site | cwd=C:\Users\rapha\.gemini\Site                | exe=C:\Users\rapha\.gemini\Site\.venv\Scripts\python.exe              | PYTHONPATH= VIRTUAL_ENV=C:\Users\rapha\.gemini\.venv                   | version=0.6.0  | file=C:\Users\rapha\.gemini\Site\.venv\Lib\site-packages\laya\__init__.py |

- sys.path (extraidos integrais registrados na execucao desta rodada): A/D/F
  identicos a [scriptdir TEMP, Python315.zip, DLLs, Lib, raiz-Py315, Site\.venv,
  Site\.venv\Lib\site-packages, win32, win32\lib, pythonwin, editable-hook]; B =
  idem trocando Site\.venv pela raiz .gemini\.venv; C = base Python315 sem venv
  (site-packages do sistema); E = PYTHONPATH da raiz inserido em sys.path[1],
  antes da base e da .venv do Site.
- Targeted sob a .venv declarada (cwd=Site, sem PYTHONPATH):
  "============================= FIM DO SUMARIO SOTA
  ============================= ====================== 1 passed, 23 deselected
  in 1.63s =======================" exit=0 (esperado 1 passed 0.6)
- Targeted sob a .venv + PYTHONPATH=<raiz>\.venv\Lib\site-packages:
  "============================= FIM DO SUMARIO SOTA
  ============================= =========================== short test summary
  info =========================== FAILED
  tests/test_laya_bridge.py::TestLayaMultilingualSOTA::test_laya_060_version_jev_confidence_and_shortlist
  ====================== 1 failed, 23 deselected in 2.12s
  =======================" exit=1 (anomalia 0.5.13 reproduzida sob o executavel
  da .venv)

## Hashes das fontes de codigo/config (medidos nesta sessao)

- llm/laya_bridge.py
  DB8C757A8D2DE04D83EC9324F6AF2CF57DA4F14446C005148C0BE46B59F43D81
- tests/test_laya_bridge.py
  A7E406F66A712FDC79ECA51E5F3B612A7BB63B4222424EDCD3E45D4565FEF928D
- pyproject.toml
  B44DD1F1B5CBD38F160D97E3E10F29AE2E77BCEB4000E16BDF3DAC14B1A30B38
- requirements.txt
  0624ABB9284874CBA5537C56710CCF444478DA95A02D067FEF1C4999EDE8EBD7

## t_start legitimo (nomeado por fonte, somente onde nao-null medido)

- dispatch.dispatched_at (formato "YYYY-MM-DD HH:MM:SS" sem tz): semantica =
  envio do dispatch. E o carimbo de inicio do salto estruturado (parede
  dispatch->completed usada nas medicoes de estimador).
- mailbox question.created_at (formato BR "DD/MM/YYYY HH:MM:SS" sem tz no
  --full; ISO-Z na longitudinal): semantica = criacao da mensagem-dispatch no
  mailbox.
- task.created_at (sem tz): semantica = criacao do registro da task (anterior ao
  dispatch; NAO e inicio de execucao).
- dispatch.brief_fetched_at: candidato SOMENTE onde nao-null (presenca na tabela
  dispatch acima); semantica = leitura do brief pelo worker (intermediario, nao
  inicio do hop como um todo).
- worker.lastActivity: formato relativo ("just now") — nao e carimbo ISO, nao
  serve como t_start auditavel.
- NUNCA deducao de checkpoint/note ou completed_at para inicio.
- Arbitragem residual (qual fonte vale p/ a parede do estimador entre
  dispatched_at estruturado e created_at mailbox quando divergem): registrada
  como decisao do coordinator/Aeris pela definicao de parede dispatch->completed
  ja usada nas medicoes (msg_dde7f29d01de); este censo nomeia os candidatos e
  nao escolhe sozinho alem dessa definicao registrada.

## Sessao xdist (probe TEMP 4 testes -n2 sob .venv)

- resultados por worker (arquivo TEMP): idx=2 worker=gw1 version=0.6.0
  file=C:\Users\rapha\.gemini\Site\.venv\Lib\site-packages\laya\__init__.py;
  idx=0 worker=gw0 version=0.6.0
  file=C:\Users\rapha\.gemini\Site\.venv\Lib\site-packages\laya\__init__.py;
  idx=3 worker=gw1 version=0.6.0
  file=C:\Users\rapha\.gemini\Site\.venv\Lib\site-packages\laya\__init__.py;
  idx=1 worker=gw0 version=0.6.0
  file=C:\Users\rapha\.gemini\Site\.venv\Lib\site-packages\laya\__init__.py

## Co-execucao Artifex — tabela contexto x invocacao (reply msg_c562d69e74ed a question msg_7adb4a6a5db5)

| Contexto                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | Executavel                                            | PYTHONPATH | VIRTUAL_ENV                                     | laya version                           | laya.**file**                                                     |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- | ---------- | ----------------------------------------------- | -------------------------------------- | ----------------------------------------------------------------- |
| 1 .venv do Site (cwd Site)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Site\.venv\Scripts\python.exe (3.15.3)                | None       | .gemini\.venv (herdado, ignorado pelo launcher) | 0.6.0                                  | Site\.venv\Lib\site-packages\laya                                 |
| 2 python do PATH (cwd Site)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | .gemini\.venv\Scripts\python.exe (Get-Command python) | None       | .gemini\.venv                                   | 0.5.13                                 | .gemini\.venv\Lib\site-packages\laya                              |
| 3 xdist gw0/gw1 via .venv (-n2, 4 passed)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Site\.venv (herdado do lancador)                      | None       | .gemini\.venv herdado                           | 0.6.0 ambos                            | Site\.venv (identico gw0/gw1; site-packages posicao 7 sob pytest) |
| 4 targeted re-medida (.venv, cwd Site, PYTHONPATH ausente)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Site\.venv                                            | None       | .gemini\.venv herdado                           | 1 passed 3.75s (sem reproduzir 0.5.13) | —                                                                 |
| Artifex conclui: variavel divergente = executavel resolvido (PATH -> venv raiz sombreando); VIRTUAL_ENV herdado ignorado pelo launcher venv; xdist nao muda resolucao quando lancado pela .venv; xdist lancado pelo PATH nao medido por ele (declarado).                                                                                                                                                                                                                                                                                                                    |
| Contexto adicional medido pelo Argus nesta rodada (probe proprio, alem da tabela dele): E) .venv do Site + PYTHONPATH=<raiz>\.venv\Lib\site-packages (cwd Site) -> version=0.5.13 file=raiz (PYTHONPATH entra em sys.path[1], antes da .venv), e a targeted test_laya_060 sob esse contexto FALHA na linha 322 (exit 1) enquanto sem PYTHONPATH passa (exit 0). F) VIRTUAL_ENV=raiz sozinho -> 0.6.0 (sem efeito). D) cwd=TEMP com .venv -> 0.6.0 (cwd sem efeito).                                                                                                         |
| ARBITRAGEM (os dois lados): hipotese = RESOLUCAO SOMBREADA pela invocacao — duas variaveis medidas suficientes p/ o 0.5.13/fallback: (i) executavel do PATH resolvendo a venv raiz .gemini (0.5.13), (ii) PYTHONPATH apontando o site-packages da raiz sob o executavel da .venv. Nao e ambiente atrasado do Site (.venv=0.6.0, lock/pin 0.6) nem teste adiantado (pin+teste co-entraram em ed054995). Lado correto em uma linha: invocar a suite pelo interpretador da .venv do Site com PYTHONPATH limpo (sem o site-packages da raiz); teste e pin 0.6 ficam como estao. |

## Adendo pos-fechamento — complemento do Artifex (reply msg_8c120f0542c8, apos o worker_done msg_b7ea40b9182d lifecycle=completed)

Artifex reenviou a tabela com complemento medido por ele: (iii)
`uv run --no-sync` com a env do host resolve a venv RAIZ (0.5.13) mesmo com cwd
no Site e mesmo com --project Site, porque UV_PROJECT_ENVIRONMENT presente no
host (= C:\Users\rapha\.gemini\.venv, conferido tambem no shell do Argus nesta
data) e honrada pelo uv; removidas UV_PROJECT_ENVIRONMENT e VIRTUAL_ENV no
shell, o mesmo uv run resolve a .venv do Site (0.6.0, VIRTUAL_ENV sai como
Site\.venv setada pelo uv). Ele corrobora ainda a anomalia central: targeted sob
.venv+PYTHONPATH=site-packages-da-raiz = 1 failed exit 1 (re-medido por ele), e
targeted sob .venv limpa = 1 passed. Terceira variavel suficiente de
sombreamento registrada sem alterar a arbitragem: o lado correto passa a incluir
nao honrar UV_PROJECT_ENVIRONMENT de host ao invocar via uv (limpar a variavel
ou usar o executavel da .venv diretamente).
