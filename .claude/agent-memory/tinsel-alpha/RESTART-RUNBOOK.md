---
title: "Runbook — restart monitorado do SO (harness Orca+OpenCode+servicos)"
type: runbook
status: active
owner: tinsel-alpha
updated_at: 2026-12-15
---

# Restart monitorado do SO — runbook

Preparado em 2026-12-15 (sessao Tinsel Alpha Free, ordem Tier0). Cobre o harness
Orca+OpenCode e todos os servicos locais que precisam voltar apos um reboot
completo do Windows. Ler ANTES de reiniciar; executar a sequencia pos-boot na
ordem. Nada aqui foi executado ainda — o reboot e ato do Tier0.

## Estado deixado pronto (pre-restart, verificado 15/12)

| Componente               | Estado                                                                                                                                   |
| :----------------------- | :--------------------------------------------------------------------------------------------------------------------------------------- |
| pwsh canonico            | `AppData\Local\Programs\PowerShell\7\pwsh.exe` 7.7.1 (ZIP oficial, hash conferido), #1 do PATH de usuario                                |
| pwsh Store               | ainda instalado (sombra) — remocao pos-boot no passo 4                                                                                   |
| Tasks gateway/playwright | actions repointadas p/ pwsh canonico (elevado, exit 0) — independem do Store                                                             |
| Ollama autostart         | religado (`Startup\Ollama.lnk`)                                                                                                          |
| Orca terminal-host       | env `ORCA_TERMINAL_HOST_BIN` (usuario) + copias em `runtime\bun-aot\1.4.310\` — se o Orca atualizar de versao, a pasta muda: o env cobre |
| Whisper                  | restaurado hash-verificado; engine ja era whisper no `profile-state.db`                                                                  |
| Supervisor dead-man      | desabilitado (ROI: nao recriar bot agora — ver MEMORY.md)                                                                                |

## Pos-boot — sequencia obrigatoria

1. **Logon => gateway sobem sozinhos**: tasks `SOTA_Shared_MCP_Gateway` (:8933)
   e `SOTA_Shared_Playwright_MCP` (:8931) disparam no logon via pwsh canonico
   (scripts `~/.gemini/scripts/ops/Start-*.ps1`). Conferir:
   `Get-NetTCPConnection -State Listen` portas 8933/8931. Se ausentes: skill
   `shared-mcp-gateway` (diagnostico/recuperacao).
2. **Ollama :11434**: autostart no Startup. Conferir listener; se ausente, abrir
   `Programs\Ollama\ollama app.exe`.
3. **Orca manual** (sem autostart): abrir o app. Runtime deve vir `ready`
   (`orca status --json`). Probe de terminal:
   `orca terminal create --keep-open --command "Write-Host OK"` + `read` +
   `close`. Se falhar com "terminal-host binary is missing... standalone Bun":
   copiar `resources\bin\orca-terminal-host.exe` para
   `Roaming\orca\runtime\bun-aot\<versao>\` (e `\bin\`) — o env tambem resolve.
4. **Remover pwsh Store (so apos o passo 3 verde)**:
   `Get-AppxPackage -Name Microsoft.PowerShell | Remove-AppxPackage` Conferir em
   shell NOVO: `(Get-Command pwsh).Source` deve ser
   `Programs\PowerShell\7\pwsh.exe`. NUNCA remover antes do passo 3:
   Orca/OpenCode vivos resolvem pwsh pelo PATH congelado (medido). Nota:
   `Startup\Llama.lnk` (desktop LlamaApp, parte do ecossistema) foi convertido
   p/ lancamento via AUMID `shell:AppsFolder\...` (version-agnostic); backup do
   atalho versionado em `Llama.lnk.bak-20261215-versioned`.
5. **Chrysalis :8788** (sem autostart por design): se necessario,
   `& "$env:APPDATA\npm\chrysalis.CMD" start --port 8788 --open-browser false --lan false`
   (sobe supervisor pwsh hidden + bun). Nao matar o par existente sem ordem.
6. **Site dev :3000/:17042**: via skill `sota-server-lifecycle-warmup` (medir
   listener antes de encerrar qualquer processo — :3000 pode ser do autor).
7. **Chrome CDP :9222**: manual (perfil "Chrome Dev" SOTA), quando necessario.

## Rollback

- Store pwsh: reinstalavel (Store/MSIX). Tasks ja apontam o canonico — funcionam
  com ou sem Store.
- Ollama autostart: renomear `Startup\Ollama.lnk` -> `.disabled.bak`.
- Terminal-host: apagar env de usuario `ORCA_TERMINAL_HOST_BIN` e as copias na
  pasta do runtime (volta ao bug do 1.4.310 ate o fix upstream #68045 shippar).

## Fora de escopo deste runbook

- Automacoes do Orca: herdam o estado do `profile-state.db` (Aeris, CI, Fio
  heartbeat ativas; supervisor desabilitada por decisao ROI registrada).
- Hermes Gateway (`Startup\Hermes_Gateway.vbs`) e demais Run keys: intocados.
