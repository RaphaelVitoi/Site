---
title: "Runbook — restart monitorado do SO (harness Orca+OpenCode+servicos)"
type: runbook
status: active
executed_at: "2026-12-15"
owner: tinsel-alpha
updated_at: 2026-12-15
---

# Restart monitorado do SO — runbook

Preparado em 2026-12-15 (sessao Tinsel Alpha Free, ordem Tier0). Cobre o harness
Orca+OpenCode e todos os servicos locais que precisam voltar apos um reboot
completo do Windows. Ler ANTES de reiniciar; executar a sequencia pos-boot na
ordem.

> **Instancia 2026-12-15 EXECUTADA e validada pos-boot** (ver MEMORY.md):
> servicos restaurados no logon, Store pwsh removido apos probe verde. Este
> documento permanece como procedimento para futuros restarts — revalidar o
> estado atual antes de qualquer passo destrutivo; o passo 4 NAO deve ser
> replayado cegamente.

## Estado deixado pronto (pre-restart, verificado 15/12)

| Componente                    | Estado                                                                                                                                                                                                                                                                                                                                   |
| :---------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| pwsh canonico                 | `AppData\Local\Programs\PowerShell\7\pwsh.exe` 7.7.1 (ZIP oficial, hash conferido), #1 do PATH de usuario                                                                                                                                                                                                                                |
| pwsh Store                    | REMOVIDO em 2026-12-15 apos probe verde (fonte unica: canonico)                                                                                                                                                                                                                                                                          |
| Tasks (11, todas no canonico) | lote 1 pre-restart: SOTA_Shared_MCP_Gateway, SharedMcpGateway, SOTA_Shared_Playwright_MCP; lote 2 pos-boot: NexusSOTA-AgentCalibrationDailyEvaluation, NexusSOTA-Ritual2330Higiene, SOTA_Autopoietic_MCP_Sentinel, SOTA_Chrome_CDP_Watchdog, SOTA_Ecosystem_AutoStart, SOTA_Resource_Monitor, SOTA_Site_Watchdog, SOTA_WeeklyMaintenance |
| Ollama autostart              | religado (`Startup\Ollama.lnk`)                                                                                                                                                                                                                                                                                                          |
| Orca terminal-host            | env `ORCA_TERMINAL_HOST_BIN` (usuario) + copias em `runtime\bun-aot\1.4.310\` — se o Orca atualizar de versao, a pasta muda: o env cobre                                                                                                                                                                                                 |
| Whisper                       | restaurado hash-verificado; engine ja era whisper no `profile-state.db`                                                                                                                                                                                                                                                                  |
| Supervisor dead-man           | ATIVO como bot automation sob Fio `1a44462c` (diaria 09:00; alerta no Home Chat do Fio + linha datada em MEMORY.md); antiga workspace-run `76f6a230` desabilitada e marcada `[OBSOLETO]`                                                                                                                                                 |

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
4. **Remover pwsh Store (so apos o passo 3 verde) — FEITO em 2026-12-15, nao
   replayar sem re-medir**: antes de qualquer futura remocao de pacote pwsh,
   re-medir o probe de terminal + `(Get-Command pwsh).Source` em shell NOVO no
   mesmo procedimento (nota de timing sozinha nao basta).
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
  heartbeat e supervisor dead-man ativos; a workspace-run antiga `76f6a230`
  ficou desabilitada/`[OBSOLETO]`).
- `supervisor-bot-prompt.txt` (neste diretorio) e snapshot datado de 2026-12-20
  do prompt da automacao viva `1a44462c-2102-4fcf-b0d8-00292ced3af1`
  ("Supervisor dead-man v2.2 (Fio bot)"); regenerar a partir dela, nao editar o
  snapshot como canonico.
- `Llama.lnk.bak-20261215-versioned` (neste diretorio) e untracked intencional:
  artefato binario de rollback local do atalho, fora do git por design.
- Hermes Gateway (`Startup\Hermes_Gateway.vbs`) e demais Run keys: intocados.
