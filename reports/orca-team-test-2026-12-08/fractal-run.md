# Protocolo Fractal em Exercício — Inventário vivo das superfícies de entrada (2026-12-08)

Líder coordenador: Virtus. Run da equipe: run_bbf114af4bce.
Despachos até este rascunho: Argus msg_cbc51a0bf513 (reply msg_f10c3b816fbc); Artifex msg_318aae8191bf (reply msg_e6884ea99dfb). Validação, veredito e conclusão registrados nas seções seguintes à medida que forem concluídos.

## 1. Evidência bruta do Argus

Método do Argus: pwsh Get-Date; netstat -ano (Get-NetTCPConnection tentado e retornou permission.rejected); Get-CimInstance Win32_Process; git status/rev-parse. Somente-leitura, sem síntese.

| ID | Horário | Verificação/comando | Resultado |
| --- | --- | --- | --- |
| [I1] | 2026-12-08T09:32:31.5246967-03:00 | `Get-Date -Format o` | 2026-12-08T09:32:31.5246967-03:00 |
| [I2] | 2026-12-08T09:32:31.5246967-03:00 (medição iniciada em I1; netstat executado logo após) | `netstat -ano`, linhas LISTENING das portas 17042,3000,8933,8931,9222,9223 | 127.0.0.1:17042 LISTENING PID 17764; 0.0.0.0:3000 LISTENING PID 20816; [::]:3000 LISTENING PID 20816; 127.0.0.1:8933 LISTENING PID 21316; 127.0.0.1:8931 LISTENING PID 16992; 127.0.0.1:9222 LISTENING PID 20052; 127.0.0.1:9223 LISTENING PID 23980. Nenhuma das seis portas constou ausente na saída netstat. |
| [I3] | 2026-12-08T09:32:59.1405491-03:00 | `Get-CimInstance Win32_Process` para PIDs 17764,20816,21316,16992,20052,23980 (Name,ExecutablePath) | 17764 python.exe C:\Users\rapha\AppData\Roaming\uv\python\cpython-3.14-windows-x86_64-none\python.exe; 20816 node.exe C:\Program Files\nodejs\node.exe; 21316 python.exe C:\Users\rapha\AppData\Roaming\uv\python\cpython-3.14-windows-x86_64-none\python.exe; 16992 node.exe C:\Program Files\nodejs\node.exe; 20052 chrome.exe C:\Program Files\Google\Chrome Dev\Application\chrome.exe; 23980 chrome.exe C:\Program Files\Google\Chrome Dev\Application\chrome.exe |
| [I4] | 2026-12-08T09:33:01.8558152-03:00 | `git -C C:\Users\rapha\.gemini\Site status --porcelain; rev-parse --abbrev-ref HEAD; rev-parse HEAD` | porcelain: M .claude/agent-memory/tinsel-alpha/MEMORY.md (com espaço inicial no código); branch master; HEAD 8184db62cca01a7179078f8ccf9e47b860d6e81c |
| [I5] | 2026-12-08T09:33:01.8711263-03:00 | `git -C C:\Users\rapha\.gemini status --porcelain; rev-parse --abbrev-ref HEAD; rev-parse HEAD` | porcelain saída vazia (nenhuma linha); branch main; HEAD b0778dfa6ea45564c862b929900e3a8b90eb8e4c |
| [I6] | NÃO VERIFICADO para as tentativas | `Get-NetTCPConnection -State Listen` filtrado nas mesmas portas, tentado duas vezes | permission.rejected / Permission denied: shell nas duas tentativas; dado de portas reportado vem de netstat -ano em I2. NÃO VERIFICADO além de I6: nenhum outro item além dos comandos acima foi medido nesta missão. |

## 2. Síntese do Artifex

| Superfície | Endereço:porta | PID/processo (snapshot Argus [I2]/[I3]) | HEAD/status em duas camadas temporais |
| --- | --- | --- | --- |
| Porta 17042 | 127.0.0.1:17042 LISTENING [I2] | PID 17764 python.exe C:\Users\rapha\AppData\Roaming\uv\python\cpython-3.14-windows-x86_64-none\python.exe [I3] | Snapshot Argus: sem HEAD/status [I6]; depois GET /ping 200 [V4] (sem HEAD, sem timestamp, sem re-associação a PID) |
| Porta 3000 | 0.0.0.0:3000 LISTENING e [::]:3000 LISTENING [I2] | PID 20816 node.exe C:\Program Files\nodejs\node.exe [I3] | Snapshot Argus: sem HEAD/status [I6]; depois GET /api/auth/session 200 [V5] e headers em GET / [V10] (sem HEAD, sem timestamp, sem re-associação a PID) |
| Porta 8933 | 127.0.0.1:8933 LISTENING [I2] | PID 21316 python.exe C:\Users\rapha\AppData\Roaming\uv\python\cpython-3.14-windows-x86_64-none\python.exe [I3] | Snapshot Argus: sem HEAD/status [I6]; depois GET /status 200 [V6] (sem HEAD, sem timestamp, sem re-associação a PID) |
| Porta 8931 | 127.0.0.1:8931 LISTENING [I2] | PID 16992 node.exe C:\Program Files\nodejs\node.exe [I3] | Snapshot Argus: sem HEAD/status [I6]; depois GET / 400 [V7] (sem HEAD, sem timestamp, sem re-associação a PID) |
| Porta 9222 | 127.0.0.1:9222 LISTENING [I2] | PID 20052 chrome.exe C:\Program Files\Google\Chrome Dev\Application\chrome.exe [I3] | Snapshot Argus: sem HEAD/status [I6]; depois GET /json/version 200 [V8] (sem HEAD, sem timestamp, sem re-associação a PID) |
| Porta 9223 | 127.0.0.1:9223 LISTENING [I2] | PID 23980 chrome.exe C:\Program Files\Google\Chrome Dev\Application\chrome.exe [I3] | Snapshot Argus: sem HEAD/status [I6]; depois GET /json/version 200 [V9] (sem HEAD, sem timestamp, sem re-associação a PID) |

[A1] O horário de referência registrado por Get-Date foi 2026-12-08T09:32:31.5246967-03:00 [I1]

[A2] A medição de portas foi iniciada nesse horário e o netstat foi executado logo após, com as linhas LISTENING medidas em [I2] também datadas de 2026-12-08T09:32:31.5246967-03:00 [I1][I2]

[A3] Nenhuma das seis portas 17042, 3000, 8933, 8931, 9222 e 9223 constou ausente na saída netstat [I2]

[A4] A porta 3000 apareceu em duas linhas LISTENING, 0.0.0.0:3000 e [::]:3000, ambas com PID 20816 [I2]

[A5] O mapeamento de processos medido foi PID 17764 python.exe, PID 20816 node.exe, PID 21316 python.exe, PID 16992 node.exe, PID 20052 chrome.exe e PID 23980 chrome.exe, com os ExecutablePath registrados na tabela [I3]

[A6] No repositório Site, o porcelain registrou M .claude/agent-memory/tinsel-alpha/MEMORY.md com espaço inicial no código, branch master e HEAD 8184db62cca01a7179078f8ccf9e47b860d6e81c [I4]

[A7] No repositório .gemini, a saída porcelain foi vazia, sem nenhuma linha, com branch main e HEAD b0778dfa6ea45564c862b929900e3a8b90eb8e4c [I5]

[A8] HEAD/status em duas camadas temporais: no snapshot do Argus, nenhum HEAD (método) ou status HTTP foi medido [I6]; nos probes posteriores da Sentinela houve GETs [V4]-[V10], ainda sem método HEAD, sem timestamp registrado e sem re-associação aos PIDs de [I2]/[I3].

[A9] Identidade de serviço ou semântica de cada porta além de Name e ExecutablePath do PID: NÃO VERIFICADO item a item nesta evidência [I3]

[A10] Persistência de portas, PIDs e processos fora dos instantes de [I1]-[I3]: NÃO VERIFICADO [I1][I2][I3]

[A11] Get-NetTCPConnection falhou nas duas tentativas com permission.rejected e Permission denied: shell, com horário das tentativas NÃO VERIFICADO, e o dado de portas reportado vem de netstat -ano [I6][I2]

[A12] Nenhum outro item além dos comandos registrados foi medido nesta missão [I6]

## 3. Validação da Sentinela

Validado sobre o rascunho (seções 1-2), somente-leitura, sem editar arquivos do projeto, sem reiniciar servidores, sem commit/push, sem credenciais e sem imprimir valores sensíveis. Despacho msg_72cb0b7ed157; reply msg_142b09f7abef.

[V1] PASS artefato existe: Test-Path do fractal-run.md retornou True e a leitura cobriu as linhas 1-71.
[V2] PASS ExecutablePaths de [I3] existem: Test-Path retornou True para C:\Users\rapha\AppData\Roaming\uv\python\cpython-3.14-windows-x86_64-none\python.exe, C:\Program Files\nodejs\node.exe e C:\Program Files\Google\Chrome Dev\Application\chrome.exe, os três paths distintos repetidos nos seis PIDs de [I3].
[V3] PASS repositórios de [I4]/[I5] existem: Test-Path retornou True para C:\Users\rapha\.gemini\Site e True para C:\Users\rapha\.gemini.
[V4] PASS probe GET http://127.0.0.1:17042/ping via fetch direto Code Mode: status 200, ok true, contentType application/json; charset=utf-8, bodyLength 51, chaves status e timestamp, statusField do tipo string sem valor expandido.
[V5] PASS probe GET http://127.0.0.1:3000/api/auth/session via fetch direto Code Mode: status 200, ok true, contentType application/json, bodyLength 4, bodyEqualsNull true e tipo JSON null.
[V6] PASS probe GET http://127.0.0.1:8933/status via fetch direto Code Mode: status 200, ok true, contentType application/json, bodyLength 364, chaves api_last_activity, active_sse_connections e server_instances.
[V7] PASS probe GET http://127.0.0.1:8931/ via fetch direto Code Mode com comportamento esperado medido: status 400, ok false, contentType null, bodyLength 15 e corpo Invalid request.
[V8] PASS probe GET http://127.0.0.1:9222/json/version via fetch direto Code Mode: status 200, ok true, contentType application/json; charset=UTF-8, bodyLength 451, chaves Browser, File-Path-Style, Protocol-Version, User-Agent, V8-Version, WebKit-Version e webSocketDebuggerUrl, Browser Chrome/161.0.8198.0, Protocol-Version 1.3, webSocketDebuggerUrl presente com comprimento 73 e valor não impresso.
[V9] PASS probe GET http://127.0.0.1:9223/json/version via fetch direto Code Mode: status 200, ok true, contentType application/json; charset=UTF-8, bodyLength 451, mesmas sete chaves de [V8], Browser Chrome/161.0.8198.0, Protocol-Version 1.3, webSocketDebuggerUrl presente com comprimento 73 e valor não impresso.
[V10] PASS headers em GET http://127.0.0.1:3000/ via fetch direto Code Mode: status 200, bodyLength 164639, 17 nomes cache-control, connection, content-encoding, content-security-policy, content-type, cross-origin-embedder-policy, cross-origin-opener-policy, date, keep-alive, link, permissions-policy, referrer-policy, strict-transport-security, transfer-encoding, vary, x-content-type-options e x-frame-options; valores não sensíveis cache-control no-store, content-type text/html; charset=utf-8, cross-origin-embedder-policy require-corp, cross-origin-opener-policy same-origin, permissions-policy camera=() geolocation=() payment=() usb=(), referrer-policy strict-origin-when-cross-origin, strict-transport-security max-age=63072000; includeSubDomains; preload, x-content-type-options nosniff, x-frame-options SAMEORIGIN; CSP presente com comprimento 538 e diretivas default-src, script-src, style-src, font-src, img-src, connect-src, worker-src, frame-src, object-src, base-uri, form-action e frame-ancestors; ausentes cross-origin-resource-policy, x-dns-prefetch-control e set-cookie.
[V11] PASS formato e legibilidade via read e grep: seções em ordem na linha 6 seção 1, linha 19 seção 2, linha 54 seção 3, linha 58 seção 4, linha 62 seção 5 e linha 66 Apêndice; tabela de evidência [I1]-[I6] íntegra nas linhas 12-17; tabela de inventário da seção 2 íntegra nas linhas 21-28 com as seis portas; afirmações [A1]-[A12] íntegras e sequenciais nas linhas 30-52 sem lacuna; placeholders claros em Pendente na linha 56 seção 3, linha 60 seção 4 e linha 64 seção 5; contagem por split no separador de tabela retornou 6 partes em cada uma das 8 linhas da primeira tabela e em cada uma das 8 linhas da tabela de inventário, equivalentes a 4 colunas preservadas.
Método por item: [V1]-[V3] e [V11] read, grep e pwsh Test-Path/Get-Content; [V4]-[V9] fetch direto via Code Mode por endpoint, sem Playwright porque são respostas HTTP/JSON e o CDP foi medido no endpoint version; [V10] fetch direto via Code Mode com headers transformados em runtime para diretivas CSP, valores seguros e comprimentos. Mudou: nada em arquivos do projeto, servidores ou credenciais. NÃO VERIFICADO: persistência atual dos mesmos PIDs e processos de [I2]/[I3], pois só os endpoints foram probados agora e não houve nova medição de processo; valores de User-Agent, V8-Version, WebKit-Version e webSocketDebuggerUrl nos probes CDP além de presença e comprimento; conexão efetiva ao websocket CDP; enforcement efetivo dos headers no navegador; identidade semântica completa de cada serviço além dos endpoints medidos.

## 4. Veredito do Ars

Veredito do Ars (primeira passada; despacho msg_24b6e0158c67, reply msg_5da02da2d95b). Método do Ars: read integral de fractal-run.md (84 linhas) e grep somente-leitura por "NÃO VERIFICADO:" (1 ocorrência agrupada, linha 69); sem playwright, chrome-devtools ou icm-skills-router; sem re-medição de netstat, processos/PIDs, git, endpoints, headers ou Test-Path. Os probes [V4]-[V10] são da Sentinela via fetch direto Code Mode (linha 69), posteriores ao snapshot do Argus e sem timestamp nem nova medição de PID/processo registrados.

Auditoria por item, com escopo exato: tabela de inventário (seis linhas) — endereço:porta LISTENING e PID/processo ACEITOS somente no snapshot do Argus ([I2] iniciado em 2026-12-08T09:32:31.5246967-03:00; [I3] processos às 09:32:59.1405491-03:00); a coluna "HEAD/status" ACEITA apenas como registro da missão do Argus ("nenhum HEAD HTTP medido") e BLOQUEADA se lida como estado do run inteiro após a Sentinela, porque [V4]-[V10] depois probejaram GETs (ainda nenhum método HEAD); respostas posteriores por linha: 17042 [V4], 3000 [V5][V10], 8933 [V6], 8931 [V7], 9222 [V8], 9223 [V9] — sem re-associar esses probes aos PIDs de [I2]/[I3]. [A1] ACEITA. [A2] ACEITA. [A3] ACEITA no escopo da saída filtrada. [A4] ACEITA. [A5] ACEITA no instante [I3]; [V2] só confirma que os 3 ExecutablePaths distintos existem, sem re-medir processo. [A6] ACEITA no instante [I4] 09:33:01.8558152-03:00. [A7] ACEITA no instante [I5]. [A8] ACEITA somente restrita à missão/seções 1-2 do Argus; BLOQUEADA como afirmação do run completo após a seção 3 — correção exigida e aplicada nesta versão separando as duas camadas temporais. [A9] ACEITA. [A10] ACEITA. [A11] ACEITA com o erro exato de [I6]. [A12] ACEITA restrita à missão do Argus/seção 2.

Bloqueado por falta de prova (não exigido para a frase aprovada; bloqueia inflar além dela): identidade semântica completa de cada serviço além de Name/ExecutablePath e do comportamento do endpoint; persistência atual e vínculo probe↔PID (falta medição de processo datada nos instantes dos probes [V4]-[V10], também sem timestamp no registro); método HEAD em qualquer superfície; conexão efetiva ao websocket CDP em 9222/9223; valores User-Agent/V8-Version/WebKit-Version/webSocketDebuggerUrl além de presença/comprimento; enforcement efetivo dos headers no navegador.

Decisão do Ars: BLOQUEIO parcial de redação ([A8] e a coluna HEAD/status como leitura pós-Sentinela) e APROVAÇÃO somente da frase exata seguinte para o inventário vivo: "APROVADO SOMENTE NESTE ESCOPO: no snapshot do Argus iniciado em 2026-12-08T09:32:31.5246967-03:00, com processos medidos às 09:32:59.1405491-03:00, netstat registrou LISTENING em 127.0.0.1:17042 PID 17764 python.exe, 0.0.0.0:3000 e [::]:3000 PID 20816 node.exe, 127.0.0.1:8933 PID 21316 python.exe, 127.0.0.1:8931 PID 16992 node.exe, 127.0.0.1:9222 PID 20052 chrome.exe (Chrome Dev) e 127.0.0.1:9223 PID 23980 chrome.exe (Chrome Dev), com os ExecutablePaths de [I3]; em probes GET posteriores da Sentinela, sem timestamp e sem nova medição de PID/processo no registro, 17042/ping, 3000/api/auth/session, 8933/status, 9222/json/version e 9223/json/version responderam 200 nos corpos/chaves de [V4]-[V9], 8931/ respondeu 400 com corpo Invalid request [V7], e GET 3000/ retornou 200 com os 17 headers, valores e CSP de comprimento 538 de [V10]."

Correções de redação exigidas e estado: (1) [A8]/coluna HEAD/status reescritos separando as duas camadas temporais — aplicada nesta versão; (2) PID/processo rotulados como medidos somente em [I2]/[I3], nunca como atuais nos probes — aplicada nesta versão (cabeçalho da coluna e [A8]); (3) [A9]/[A10] e a linha de limites mantidos — mantidos. Cumpridas essas redações, nenhuma nova medição é exigida para a frase aprovada. Reverificação do Ars (despacho msg_23fb8fb1d5b9, reply msg_ced1f2ed90e3). Método do Ars: read somente-leitura das linhas 19-94 do fractal-run.md corrigido (tabela da seção 2, [A1]-[A12], seção 3 com [V1]-[V11], seção 4 e início do Apêndice), sobre a leitura integral de 84 linhas feita na auditoria anterior; sem playwright, chrome-devtools ou icm-skills-router; sem re-medição de netstat, PIDs/processos, git, endpoints, headers ou Test-Path. Correções 1, 2 e 3 ATENDIDAS: [A8] linha 44 separa as duas camadas temporais (snapshot Argus sem HEAD/status [I6]; probes GET posteriores [V4]-[V10] ainda sem HEAD, sem timestamp e sem re-associação aos PIDs de [I2]/[I3]); cabeçalho da linha 21 rotula "PID/processo (snapshot Argus [I2]/[I3])" nas seis linhas; [A9]/[A10] mantidas e limites da Sentinela mantidos. A frase exata aprovada na auditoria permanece APROVADA para o relatório final neste escopo, tal como reproduzida na seção 4; nenhuma nova correção de redação exigida. Registro de escopo da reverificação: [V11] permanece o registro da validação sobre o rascunho, conforme o cabeçalho da seção 3, e esta reverificação não aprova as referências de linha de [V11] como descrição do arquivo compilado atual; a conclusão da líder não deve citá-las como contagem de linhas corrente.

## 5. Conclusão da líder (Virtus)

Conclusão da líder (Virtus), após a reverificação do Ars: o exercício comprova a delegação fractal operante neste ambiente local — a cadeia desceu do Tier 1 a Virtus e aos membros por papel, subiu comprimida com ponteiros de evidência ([I#], [A#], [V#]) a cada salto, passou pelo gate do Ars com bloqueio parcial de redação, correção aplicada e reverificação aprovando a frase no escopo exato. Reproduzo somente a frase aprovada pelo Ars na seção 4 e mantenho os bloqueios dela: sem HEAD medido por método, sem persistência/vínculo probe↔PID, sem identidade semântica completa, sem conexão CDP efetiva e sem enforcement de headers. As referências de linha de [V11] são registro histórico da validação sobre o rascunho e não são citadas aqui como contagem de linhas corrente.

## Apêndice de método

- Argus: pwsh Get-Date; netstat -ano (Get-NetTCPConnection retornou permission.rejected); Get-CimInstance Win32_Process; git status/rev-parse.
- Artifex: síntese somente a partir da evidência [I1]-[I6] do Argus, sem novas medições.
- Virtus (interina): primeira tentativa de reply intermediário direto ao remetente recusada pelo shell com erro exato "permission.rejected Permission denied: shell" antes da entrega; reenviado por --body-file (msg_b536fdb5ec56), mesmo destinatário e conteúdo.
- Sentinela: read, grep e pwsh Test-Path/Get-Content ([V1]-[V3], [V11]); fetch direto via Code Mode por endpoint ([V4]-[V9], CDP medido no endpoint version, sem Playwright); fetch direto via Code Mode com headers transformados em runtime ([V10]); sem icm-skills-router.
- Ars (auditoria): read integral do fractal-run.md (84 linhas) e grep somente-leitura; sem playwright, chrome-devtools ou icm-skills-router; sem re-medição de netstat, processos/PIDs, git, endpoints, headers ou Test-Path.
- Ars (reverificação): read somente-leitura das linhas 19-94 do fractal-run.md corrigido, sobre a leitura integral anterior; sem playwright, chrome-devtools ou icm-skills-router; sem re-medição de netstat, PIDs/processos, git, endpoints, headers ou Test-Path.
- Sentinela, Ars e métrica de compressão: métodos registrados nas respectivas etapas.
