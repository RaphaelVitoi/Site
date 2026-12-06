<#
.SYNOPSIS
    Wrapper de compatibilidade legado (Onda 1A). O entrypoint CLI canonico e .\nexus.ps1 (scripts/cli/nexus.py).
    Mantem compatibilidade para mcp-bridge (-Description), utilitarios PowerShell nativos e switches legados.

.DESCRIPTION
    Este script e o coracao da interacao do usuario com o sistema de agentes.
    Ele permite:
    1. Enfileirar novas tarefas para processamento assincrono.
    2. Opcionalmente, preparar prompts para execucao na interface Web (Claude Pro/Gemini Advanced).
    3. Executar comandos de forma segura, validando contra acoes destrutivas.

.PARAMETER Description
    A descricao da tarefa a ser enfileirada.
.PARAMETER Web
    Se presente, o script preparara o contexto e copiara para o clipboard
    para uso na interface Web do LLM (Claude Pro/Gemini Advanced).
.PARAMETER Ola
    Dispara o Protocolo de Ignicao Cognitiva para um agente especifico. Extrai o contexto total e acopla o prompt de despertar SOTA no clipboard. Ex: -Ola Chico
.PARAMETER Execute
    Um comando PowerShell a ser executado diretamente. Este comando passara
    pelo Protocolo de Exclusao Segura.
.PARAMETER Chaos
    Aciona a Engenharia do Caos (chaos-core.ts) para testar a resiliencia da infraestrutura.
.PARAMETER Obliterate
    Aniquila completamente um diretorio ou arquivo, lidando corretamente com caracteres especiais como colchetes [].
.PARAMETER FixEPERM
    Executa o protocolo implacavel do Chico para aniquilar o OneDrive e processos Node travados, resolvendo o erro EPERM.
.PARAMETER Audit
    Dispara uma Auditoria SOTA Sob Demanda (Smart MDA). Voce pode passar um cenario especifico como string para focar a analise.
.PARAMETER SyncAgents
    Sincroniza os agentes (Manifesto -> Realidade Fisica). Cria arquivos .md e memorias ausentes.
.PARAMETER DailyReport
    Aciona a compilacao do relatorio diario de autonomia, sintetizando todas as mutacoes e tarefas executadas pelo sistema.
.PARAMETER Backup
    Aciona o Protocolo de Salvaguarda Sistemica, criando um snapshot (backup) imediato.
#>
[CmdletBinding(PositionalBinding = $false)]
param (
    [Parameter(Position = 0, ValueFromRemainingArguments = $true)]
    [string[]]$Description,

    [Parameter()]
    [switch]$DailyReport,

    [Parameter()]
    [switch]$Web,

    [Parameter()]
    [switch]$Ingest,

    [Parameter()]
    [string]$Execute,

    [Parameter()]
    [switch]$Chaos,

    [Parameter()]
    [string]$Obliterate,

    [Parameter()]
    [string]$FixEPERM,

    [Parameter()]
    [switch]$Audit,

    [Parameter()]
    [switch]$AuditKeys,

    [Parameter()]
    [switch]$Live,

    [Parameter()]
    [string]$AuditScenario = 'Auditoria Global de Integridade SOTA',

    [Parameter()]
    [switch]$SyncAgents,

    [Parameter()]
    [switch]$Backup,

    [Parameter()]
    [switch]$Handoff,

    [Parameter()]
    [switch]$Force,

    [Parameter()]
    [ValidateSet('low', 'medium', 'high', 'gto')]
    [string]$Intensity = 'low',

    [Parameter()]
    [ValidateSet('worker', 'frontend')]
    [string]$Target = 'worker',

    [Parameter()]
    [switch]$Watch,

    [Parameter()]
    [switch]$Reflect,

    [Parameter()]
    [switch]$ScheduleMaintenance,

    [Parameter()]
    [switch]$Setup,

    [Parameter()]
    [switch]$RecalibratePriority,

    [Parameter()]
    [string]$StatusFilter = 'pending',

    [Parameter()]
    [switch]$CheckDB,

    [Parameter()]
    [switch]$Graph,

    [Parameter()]
    [switch]$InjectGeminiSettings,

    [Parameter()]
    [switch]$CortexOverride,

    [Parameter()]
    [string]$Ola,

    [Parameter()]
    [ValidateSet('stop', 'default', 'partial', 'full')]
    [string]$Autonomy,

    # Modo de teste: suprime definicoes locais de funcoes para que os mocks do
    # Pester (globais) sejam encontrados normalmente na cadeia de escopo.
    [Parameter()]
    [switch]$TestMode
)

# Forca o encoding do terminal para UTF-8, erradicando a entropia do Windows-1252
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

# SOTA: Ativa o FNM para garantir disponibilidade do Node, NPM e NPX no escopo da sessao
if (Get-Command 'fnm' -ErrorAction SilentlyContinue) {
    fnm env --use-on-cd | Out-String | Invoke-Expression
}

# SOTA GUARD: Bloqueio de Downgrade Attack (Forca TLS 1.2 e 1.3 na Membrana)
[System.Net.ServicePointManager]::SecurityProtocol = [System.Net.SecurityProtocolType]::Tls12 -bor [System.Net.SecurityProtocolType]::Tls13

# Constantes e Configuracoes (PURE ASCII, sem UTF-8)
$ScriptDirectory = $PSScriptRoot
$ContextAssemblerPath = Join-Path $ScriptDirectory 'scripts\routines\Invoke-ContextAssembler.ps1'
$PythonCmd = if ($TestMode -and $Global:TestPythonCmd) {
    $Global:TestPythonCmd
}
elseif (Test-Path -LiteralPath "$ScriptDirectory\.venv\Scripts\python.exe") {
    "$ScriptDirectory\.venv\Scripts\python.exe"
}
else {
    $validPython = $null
    $commands = Get-Command 'python.exe', 'python3.exe' -All -ErrorAction SilentlyContinue
    foreach ($cmd in $commands) {
        if ($cmd.Source -and $cmd.Source -notmatch 'WindowsApps') {
            $validPython = $cmd.Source
            break
        }
    }
    if ($validPython) { $validPython } else { 'python' }
}

# SOTA: Injecao do Virtual Root (PathManager)
$PathManagerModule = Join-Path $ScriptDirectory 'scripts\utils\PathManager.ps1'
if (Test-Path -LiteralPath $PathManagerModule) {
    . $PathManagerModule
}

# Helper de I/O Ultrarrapido (.NET Nativo SOTA)
function Get-FileContentSOTA([string]$Path) {
    if (Test-Path -LiteralPath $Path) {
        return [System.IO.File]::ReadAllText($Path, [System.Text.Encoding]::UTF8)
    }
    return ''
}

# --- Funcoes Core ---

function Write-CryptoAuditSOTA {
    param([string]$Action, [string]$Target)
    $LogDir = Join-Path $ScriptDirectory '.claude\logs'
    if (-not (Test-Path -LiteralPath $LogDir)) { New-Item -ItemType Directory -Path $LogDir | Out-Null }
    $AuditLogPath = Join-Path $LogDir 'crypto_audit.log'
    $Timestamp = (Get-Date -Format 'o')
    $User = [Environment]::UserName
    $RawData = "$Timestamp|$User|$Action|$Target"
    $Bytes = [System.Text.Encoding]::UTF8.GetBytes($RawData)
    $Sha256 = [System.Security.Cryptography.SHA256]::Create()
    $HashString = [BitConverter]::ToString($Sha256.ComputeHash($Bytes)) -replace '-', ''
    $Sha256.Dispose()
    "$RawData|$HashString" | Out-File -FilePath $AuditLogPath -Append -Encoding ASCII
}

$SafeCommandModulePath = Join-Path $ScriptDirectory 'scripts\utils\Invoke-SafeCommand.ps1'
if (Test-Path -LiteralPath $SafeCommandModulePath) {
    . $SafeCommandModulePath
}
else {
    function Invoke-SafeCommand {
        param([string]$Command)
        Write-Error "[SEC] O modulo de seguranca esta ausente ($SafeCommandModulePath). Execucao de comandos abortada em prol da defesa sistemica."
        return $false
    }
}

if (-not $TestMode) {
    function Invoke-ContextAssembler {
        if (Test-Path -LiteralPath $ContextAssemblerPath) {
            . $ContextAssemblerPath
            return Invoke-ContextAssembler @args
        }
        else {
            # SOTA: Expurgo da leitura em bloco ineficiente do PowerShell.
            # A Mente Coletiva SOTA ja habita o Orquestrador. O PS1 so precisa aciona-lo.
            Write-Warning '[SOTA] Scripts de montagem local ausentes. Delegando composicao holistica ao Kernel...'
            return 'O gerador de contexto local foi removido. Use o orquestrador ativo para obter contextos profundos.'
        }
    }

    function Invoke-NexusScript {
        param(
            [string]$ScriptName,
            [string]$Message,
            [string[]]$Arguments
        )
        Write-Host "=== [SISTEMA] $Message ===" -ForegroundColor Magenta
        $ScriptPath = Join-Path $ScriptDirectory $ScriptName
        if (Test-Path -LiteralPath $ScriptPath) {
            if ($Arguments) {
                & $ScriptPath @Arguments
            }
            else {
                & $ScriptPath
            }
        }
        else {
            Write-Error "Script de rotina nao encontrado em: $ScriptPath"
        }
        exit 0
    }

    function Invoke-TypeScriptGateSOTA {
        Write-Host '=== [SISTEMA] BLINDAGEM TYPESCRIPT (tsc -b) ===' -ForegroundColor Magenta
        $FrontendDir = Join-Path $ScriptDirectory 'frontend'
        if (Test-Path -LiteralPath $FrontendDir) {
            $PrevDir = $PWD
            Set-Location $FrontendDir
            try {
                $NpxCmd = if (Get-Command 'npx.cmd' -ErrorAction SilentlyContinue) { 'npx.cmd' } else { 'npx' }
                Write-Host '[INFRA] Analisando tipagem estrita no frontend...' -ForegroundColor DarkGray
                & $NpxCmd tsc -b --clean
                & $NpxCmd tsc -b
                if ($LASTEXITCODE -ne 0) {
                    Write-Error '[SEC CRITICO] Entropia de tipagem detectada pelo tsc. Abortando operacao para evitar colapso em Runtime.'
                    exit 1
                }
                Write-Host "[OK] Simetria de tipos confirmada. (Friccao Zero)`n" -ForegroundColor Green
            }
            finally {
                Set-Location $PrevDir
            }
        }
    }
}

# --- Logica Principal ---

if ($Setup) {
    Invoke-NexusScript -ScriptName 'scripts\setup\Setup-NexusProfile.ps1' -Message 'INICIANDO PROTOCOLO DE INSTALACAO/ATUALIZACAO DO PERFIL NEXUS'
}

if ($Handoff) {
    if (-not $TestMode) {
        Write-Host '[DEPRECATED] Prefira .\nexus.ps1 handoff' -ForegroundColor DarkYellow
        Invoke-TypeScriptGateSOTA
    }
    Invoke-NexusScript -ScriptName 'scripts\routines\invoke_handoff_protocol.ps1' -Message 'INICIANDO PROTOCOLO DE HANDOFF SOTA'
}

if ($ScheduleMaintenance) {
    Invoke-NexusScript -ScriptName 'scripts\setup\Schedule-MaintenanceTasks.ps1' -Message 'INICIANDO AGENDAMENTO DE ROTINAS DE MANUTENCAO'
}

if ($RecalibratePriority) {
    Invoke-NexusScript -ScriptName 'scripts\routines\invoke_priority_recalibration.ps1' -Message 'INICIANDO RECALIBRACAO DE PESOS DE PRIORIDADE (CPU)'
}

if ($CheckDB) {
    Invoke-NexusScript -ScriptName 'scripts\maintenance\invoke_db_integrity_check.ps1' -Message 'INICIANDO AUDITORIA DE BANCO DE DADOS'
}

if ($Graph) {
    if (-not $TestMode) { Write-Host '[DEPRECATED] Prefira .\nexus.ps1 graph' -ForegroundColor DarkYellow }
    Write-Host '=== [SISTEMA] GERANDO GRAFO DE DEPENDENCIAS (MERMAID) ===' -ForegroundColor Magenta
    $ExecutorScript = Join-Path $ScriptDirectory 'task_executor.py'
    $graphOutput = & $PythonCmd $ExecutorScript 'db-mermaid-graph' $StatusFilter
    Write-Host '[INFO] O grafo abaixo pode ser colado em https://mermaid.live para visualizacao.' -ForegroundColor Cyan
    $graphOutput | Out-Host -Paging
    exit 0
}

if ($Reflect) {
    Invoke-NexusScript -ScriptName '.claude\trigger_mass_reflection.ps1' -Message 'INICIANDO DESPERTAR COGNITIVO EM MASSA'
}

if ($Watch) {
    if (-not $TestMode) { Write-Host '[DEPRECATED] Prefira .\nexus.ps1 ops watch' -ForegroundColor DarkYellow }
    Write-Host '=== [SISTEMA] VIGILIA ATIVA SOTA INICIADA ===' -ForegroundColor Magenta
    Write-Host 'Monitorando alteracoes em arquivos criticos (.md, .json, .ps1). Pressione Ctrl+C para parar.'

    $watcher = New-Object System.IO.FileSystemWatcher
    $watcher.Path = $PSScriptRoot
    $watcher.NotifyFilter = [System.IO.NotifyFilters]'LastWrite, FileName, DirectoryName'
    $watcher.IncludeSubdirectories = $true
    $watcher.EnableRaisingEvents = $true

    $Global:NexusPendingIngestion = $false
    $Global:NexusPendingSync = $false

    $IngestionManifestPath = Join-Path $PSScriptRoot 'rag_ingestion_manifest.json'
    $WatchPatterns = @('*.md', '*.docx', '*.py', '*.ts', '*.tsx', '*.ps1')
    if (Test-Path -LiteralPath $IngestionManifestPath) {
        try {
            $ManifestData = Get-FileContentSOTA -Path $IngestionManifestPath | ConvertFrom-Json
            $Exts = @()
            foreach ($source in $ManifestData.sources) {
                foreach ($pattern in $source.patterns) {
                    $Exts += $pattern
                }
            }
            if ($Exts.Count -gt 0) { $WatchPatterns = $Exts | Select-Object -Unique }
        }
        catch {
            Write-Warning '[VIGILIA] Falha ao ler rag_ingestion_manifest.json. Usando padroes default.'
        }
    }

    $action = {
        $path = $Event.SourceEventArgs.FullPath
        $changeType = $Event.SourceEventArgs.ChangeType
        $name = $Event.SourceEventArgs.Name
        $patterns = $Event.MessageData

        if ($path -match '\\\.git\\' -or $path -match '\\\.venv\\' -or $path -match '\\__pycache__\\' -or $path -match '\\\.chroma_db\\' -or $path -match '\\node_modules\\') {
            return
        }

        Write-Host "`n[VIGILIA] Alteracao '$changeType' detectada em: $name" -ForegroundColor Yellow

        $isIngestionTarget = $false
        foreach ($pat in $patterns) {
            if ($name -like $pat) {
                $isIngestionTarget = $true
                break
            }
        }

        if ($isIngestionTarget) {
            $Global:NexusPendingIngestion = $true
        }
        elseif ($name -eq 'agents_manifest.json' -or $name -eq 'document_manifest.json') {
            $Global:NexusPendingSync = $true
        }
    }

    $events = @('Changed', 'Created', 'Deleted', 'Renamed')
    foreach ($eventType in $events) {
        Register-ObjectEvent -InputObject $watcher -EventName $eventType -Action $action -SourceIdentifier "NexusFileWatcher.$eventType" -MessageData $WatchPatterns | Out-Null
    }

    try {
        while ($true) {
            Wait-Event -Timeout 3

            if ($Global:NexusPendingIngestion) {
                $Global:NexusPendingIngestion = $false
                Write-Host '[ACAO] Disparando re-ingestao da memoria RAG (Zero Cold-Start via HTTP API)...' -ForegroundColor Cyan
                try {
                    $apiUrl = 'http://127.0.0.1:17042/ingest'
                    $headers = @{}
                    if ($env:API_SECRET_TOKEN) { $headers.Add('Authorization', "Bearer $env:API_SECRET_TOKEN") }
                    Invoke-WebRequest -Uri $apiUrl -Method Post -Headers $headers -UseBasicParsing -TimeoutSec 3 -ErrorAction Stop | Out-Null
                }
                catch {
                    Write-Warning '[VIGILIA] API /ingest indisponivel. Fallback para Cold-Start nativo...'
                    $IngestScript = Join-Path $PSScriptRoot 'memory_rag.py'
                    Start-Process -FilePath $PythonCmd -ArgumentList "`"$IngestScript`" ingest" -WindowStyle Hidden
                }
            }

            if ($Global:NexusPendingSync) {
                $Global:NexusPendingSync = $false
                Write-Host '[ACAO] Disparando sincronia de agentes em background (Lote Debounced)...' -ForegroundColor Cyan
                $SyncScript = Join-Path $PSScriptRoot 'scripts\routines\sync_agents_reality.ps1'
                Start-Process -FilePath 'powershell.exe' -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$SyncScript`"" -WindowStyle Hidden
            }
        }
    }
    finally {
        Get-EventSubscriber -SourceIdentifier 'NexusFileWatcher.*' | Unregister-Event
        Write-Host "`n[SISTEMA] Vigilia Ativa SOTA encerrada." -ForegroundColor Magenta
    }
    exit 0
}

if ($Chaos) {
    $ChaosScript = Join-Path $ScriptDirectory 'scripts\tests\Invoke-Chaos.ps1'
    & $ChaosScript -Intensity $Intensity -Target $Target -ScriptDirectory $ScriptDirectory
    exit 0
}

if ($Obliterate) {
    Write-CryptoAuditSOTA -Action 'OBLITERATE' -Target $Obliterate
    $ObliterateScript = Join-Path $ScriptDirectory 'scripts\ops\Invoke-Obliterate.ps1'
    & $ObliterateScript -Target $Obliterate -ScriptDirectory $ScriptDirectory -Force:$Force
    exit 0
}

if ($PSBoundParameters.ContainsKey('FixEPERM')) {
    $FixEPERMScript = Join-Path $ScriptDirectory 'scripts\maintenance\Invoke-FixEPERM.ps1'
    & $FixEPERMScript -CommandString $FixEPERM -ScriptDirectory $ScriptDirectory
    exit 0
}

if ($Audit) {
    if (-not $TestMode) { Write-Host '[DEPRECATED] Prefira .\nexus.ps1 audit' -ForegroundColor DarkYellow }
    Invoke-NexusScript -ScriptName 'scripts\routines\invoke_sota_audit.ps1' -Message 'INICIANDO AUDITORIA ADAPTATIVA (SMART MDA)' -Arguments $AuditScenario
}

if ($AuditKeys) {
    $AuditKeysScript = Join-Path $ScriptDirectory '.agents\skills\key-pool-audit\scripts\Audit-KeyPools.ps1'
    if (-not (Test-Path -LiteralPath $AuditKeysScript)) {
        throw "Script de auditoria de chaves nao encontrado: $AuditKeysScript"
    }
    if ($Live) { & $AuditKeysScript -Live } else { & $AuditKeysScript }
    exit $LASTEXITCODE
}

if ($SyncAgents) {
    if (-not $TestMode) { Write-Host '[DEPRECATED] Prefira .\nexus.ps1 sync-consciousness' -ForegroundColor DarkYellow }
    Invoke-NexusScript -ScriptName 'scripts\routines\sync_agents_reality.ps1' -Message 'INICIANDO SINCRONIA DE AGENTES'
}

if ($Backup) {
    Invoke-NexusScript -ScriptName 'scripts\utils\invoke_full_backup.ps1' -Message 'INICIANDO PROTOCOLO DE SALVAGUARDA (FULL BACKUP SOTA)'
}

if ($DailyReport) {
    Write-Host '=== [SISTEMA] GERANDO RELATORIOS DIARIOS (GERAL E CONFIDENCIAL) ===' -ForegroundColor Magenta
    $ReportDate = (Get-Date).ToString('yyyy-MM-dd')

    # SOTA: Extracao Friccao Zero dos dados no Kernel para blindar o LLM contra alucinacoes
    $DailyStats = & $PythonCmd (Join-Path $ScriptDirectory 'task_executor.py') daily-stats

    # SOTA: Autonomia Plena (Friccao Zero). Busca o GDrive ativamente ou usa a raiz do disco C:
    $GDrivePath = 'C:\Users\rapha\Google Drive\Nexus_Reports'
    $RootPath = 'C:\Nexus_Reports'
    $TargetDir = if (Test-Path 'C:\Users\rapha\Google Drive') { $GDrivePath } else { $RootPath }

    if (-not (Test-Path -LiteralPath $TargetDir)) { New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null }
    $ReportDir = $TargetDir -replace '\\', '/'

    # 1. Relatorio Geral da Maquina (Historian)
    $DescHistorian = "SISTEMA: VITOI 3.2`nOBJETIVO: Relatorio Diario Geral do Ecossistema.`nDATA: $ReportDate`n`nDADOS EXTRAIDOS:`n$DailyStats`n`nINSTRUCAO: Escreva o relatorio analitico de performance global (produtividade, gargalos, falhas). Forje o resultado absoluto no caminho exato: '$ReportDir/historian_general_$ReportDate.md'."
    $TaskHist = [ordered]@{ id = "REPORT-GEN-$(Get-Date -Format 'yyyyMMdd-HHmmss-ffff')"; description = $DescHistorian; status = 'pending'; timestamp = (Get-Date -Format 'o'); agent = '@historian'; metadata = @{ priority = 'medium'; type = 'daily_report' } } | ConvertTo-Json -Depth 10 -Compress
    $TaskHistB64 = [Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes($TaskHist))
    & $PythonCmd (Join-Path $ScriptDirectory 'task_executor.py') db-add $TaskHistB64 | Out-Null

    # 2. Relatorio Confidencial de Autonomia (Chico + Maverick)
    $DescChico = "SISTEMA: VITOI 3.2`nOBJETIVO: Prestacao de Contas Confidencial (Tier 1 -> Tier 0).`nDATA: $ReportDate`n`nDADOS EXTRAIDOS:`n$DailyStats`n`nINSTRUCAO: Escreva seu relatorio executivo privado (Chico) relatando SUAS intervencoes de Autonomia Plena, expurgos e mutacoes criticas. Solicite a analise de @maverick para que ele acrescente os insights estrategicos/filosoficos dele ao final do documento. Forje o resultado absoluto no caminho exato: '$ReportDir/chico_confidential_$ReportDate.md'."
    $TaskChico = [ordered]@{ id = "REPORT-CONF-$(Get-Date -Format 'yyyyMMdd-HHmmss-ffff')"; description = $DescChico; status = 'pending'; timestamp = (Get-Date -Format 'o'); agent = '@chico'; metadata = @{ priority = 'high'; type = 'confidential_report'; observers = @('@maverick') } } | ConvertTo-Json -Depth 10 -Compress
    $TaskChicoB64 = [Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes($TaskChico))
    & $PythonCmd (Join-Path $ScriptDirectory 'task_executor.py') db-add $TaskChicoB64 | Out-Null

    Write-Host '[OK] Tarefas separadas: Relatorio Geral (@historian) e Confidencial (@chico + @maverick) enfileirados.' -ForegroundColor Green
    exit 0
}

if ($Web -or $Ola) {
    if (-not $TestMode) {
        Write-Host '[DEPRECATED] Prefira .\nexus.ps1 handoff --web' -ForegroundColor DarkYellow
        Invoke-TypeScriptGateSOTA
    }
    Write-Host '=== [PROTOCOLO DE HANDOFF E IGNICAO WEB] CEREBRO HIBRIDO (v8.0 GOLD) ===' -ForegroundColor Cyan
    Write-Host '1. Claude 5 (Sonnet / Opus) - Extended Thinking, 200k/128k, Codificacao Cirurgica'
    Write-Host '2. Gemini 3.8 Flash - contexto longo, multimodal e thinking configuravel'
    Write-Host '3. ChatGPT / Codex 5.6 (Luna / Terra / Sol) - 1.05M Context, Reasoning Effort none->max'
    Write-Host '4. Gemma 4 31B Dense (Cloud Ollama / Vertex) - Raciocinio Puro, 0 GB VRAM Local, AIME 89.2%'

    $MenuChoice = if ($Force -or $Ola) { '1' } else { Read-Host 'Selecione o motor cognitivo alvo [1/2/3/4]' }

    $RecomendacaoLLM = switch ($MenuChoice) {
        '1' { 'Recomendacao LLM: Use Claude 5. Ideal para arquitetura impecavel, Extended Adaptive Thinking e diffs cirurgicos.' }
        '2' { 'Recomendacao LLM: Use Gemini 3.8 Flash para raciocinio e contexto longo; Gemini 3.7 foi retirado das rotas vigentes.' }
        '3' { 'Recomendacao LLM: Use ChatGPT / Codex 5.6. Excelente para scaffolding, CI/CD e raciocinio profundo.' }
        '4' { 'Recomendacao LLM: Use Gemma 4 31B Cloud. Raciocinio denso de ponta com zero consumo de VRAM local.' }
        default { 'Recomendacao LLM: Oraculo indefinido. Assumindo Claude 5 Sonnet por padrao.' }
    }

    Write-Host "`n[INFO] Sintetizando artefatos, memorias e scratchpad no Clipboard..." -ForegroundColor Yellow

    $ClaudeDir = Join-Path $ScriptDirectory '.claude'

    try {
        # --- Montagem 100% em Memoria (Anti-IOException e Bypass Absoluto de Temps) ---
        $contextBuilder = [System.Text.StringBuilder]::new()

        # Injeta saudacao de ignicao no topo se -Ola foi passado
        if (-not [string]::IsNullOrWhiteSpace($Ola)) {
            [void]$contextBuilder.AppendLine("=================================================================")
            [void]$contextBuilder.AppendLine("## PROTOCOLO DE IGNICAO COGNITIVA SOTA: OLA @$($Ola.ToUpper())")
            [void]$contextBuilder.AppendLine("=================================================================`n")
            [void]$contextBuilder.AppendLine("Ola, $Ola! Desperte sob a governanca de Raphael Vitoi (Chico SOTA v8.0 GOLD).")
            [void]$contextBuilder.AppendLine("Assuma integralmente o seu perfil ativo e memoria persistida abaixo para prosseguirmos na sessao.`n")
        }

        $InjectFile = {
            param([string]$Title, [string]$Path)
            if (Test-Path -LiteralPath $Path) {
                [void]$contextBuilder.AppendLine("`n=================================================================`n")
                [void]$contextBuilder.AppendLine("## $Title")
                [void]$contextBuilder.AppendLine("=================================================================`n")
                [void]$contextBuilder.AppendLine((Get-FileContentSOTA -Path $Path))
                Write-Host "  -> Injetado: $Title" -ForegroundColor DarkGray
            }
            else {
                Write-Warning "  -> Ausente (ignorado, sem falhar): $Title"
            }
        }

        # 1. Base Arquitetural e Governanca
        $globalInstrPath = Join-Path $ClaudeDir 'GOVERNANCA\GLOBAL_INSTRUCTIONS.md'
        if (-not (Test-Path -LiteralPath $globalInstrPath)) { $globalInstrPath = Join-Path $ClaudeDir 'GLOBAL_INSTRUCTIONS.md' }
        if (-not (Test-Path -LiteralPath $globalInstrPath)) { $globalInstrPath = Join-Path $ScriptDirectory 'GLOBAL_INSTRUCTIONS.md' }
        &$InjectFile 'INSTRUCOES GLOBAIS' $globalInstrPath

        $moPath = Join-Path (Split-Path $ScriptDirectory -Parent) 'MODUS_OPERANDI.md'
        if (-not (Test-Path -LiteralPath $moPath)) { $moPath = Join-Path $ScriptDirectory 'MODUS_OPERANDI.md' }
        &$InjectFile 'MODUS OPERANDI v8.0 GOLD' $moPath

        $cosmovisaoPath = Join-Path $ClaudeDir 'GOVERNANCA\COSMOVISAO.md'
        if (-not (Test-Path -LiteralPath $cosmovisaoPath)) { $cosmovisaoPath = Join-Path (Split-Path $ScriptDirectory -Parent) 'COSMOVISAO_MALHA_SOTA_v8_GOLD.md' }
        if (-not (Test-Path -LiteralPath $cosmovisaoPath)) { $cosmovisaoPath = Join-Path $ClaudeDir 'COSMOVISAO.md' }
        &$InjectFile 'COSMOVISAO (FILOSOFIA)' $cosmovisaoPath

        $invariantsPath = Join-Path $ClaudeDir 'ARQUITETURA\ARCHITECTURAL_INVARIANTS.md'
        if (-not (Test-Path -LiteralPath $invariantsPath)) { $invariantsPath = Join-Path $ClaudeDir 'ARCHITECTURAL_INVARIANTS.md' }
        &$InjectFile 'INVARIANTES ARQUITETURAIS' $invariantsPath

        $geminiPath = Join-Path $ScriptDirectory 'GEMINI.md'
        if (-not (Test-Path -LiteralPath $geminiPath)) { $geminiPath = Join-Path (Split-Path $ScriptDirectory -Parent) 'GEMINI.md' }
        &$InjectFile 'PROTOCOLO GEMINI SOTA' $geminiPath

        $claudePath = Join-Path $ScriptDirectory 'CLAUDE.md'
        if (-not (Test-Path -LiteralPath $claudePath)) { $claudePath = Join-Path (Split-Path $ScriptDirectory -Parent) 'CLAUDE.md' }
        &$InjectFile 'IDENTIDADE SOTA' $claudePath

        # 2. Working Scratchpad (NotepadMemory)
        &$InjectFile 'WORKING SCRATCHPAD (NOTEPAD MEMORY ATIVA)' (Join-Path $ScriptDirectory 'memory\notepad_active.md')

        # 3. Injeta Perfis dos Agentes
        $AgentsDir = Join-Path $ClaudeDir 'AGENTS'
        if (-not (Test-Path -LiteralPath $AgentsDir)) { $AgentsDir = Join-Path $ClaudeDir 'agents' }
        if (Test-Path -LiteralPath $AgentsDir) {
            $AgentFiles = Get-ChildItem -LiteralPath $AgentsDir -Filter *.md
            if ($AgentFiles) {
                [void]$contextBuilder.AppendLine("`n---`n`n# PERFIS DOS AGENTES (IDENTIDADES)`n")
                foreach ($File in $AgentFiles) {
                    &$InjectFile "PERFIL: $($File.Name)" $File.FullName
                }
            }
        }

        # 4. Injeta Memorias Individuais
        $AgentMemoryDir = Join-Path $ClaudeDir 'agent-memory'
        if (Test-Path -LiteralPath $AgentMemoryDir) {
            $MemoryFiles = Get-ChildItem -LiteralPath $AgentMemoryDir -Filter MEMORY.md -Recurse
            if ($MemoryFiles) {
                [void]$contextBuilder.AppendLine("`n---`n`n# MEMORIAS DOS AGENTES (ESTADO ATUAL E APRENDIZADOS)`n")
                foreach ($File in $MemoryFiles) {
                    $AgentName = $File.Directory.Name
                    &$InjectFile "MEMORIA DO AGENTE: @$AgentName" $File.FullName
                }
            }
        }

        # Converte a lista em uma unica string (Sem tocar no disco)
        $contextContent = $contextBuilder.ToString()

        Set-Clipboard -Value $contextContent
        Write-Host '[HANDOFF COMPLETO] Contexto copiado para o clipboard.' -ForegroundColor Green
        Write-Host "Cole na interface Web do seu LLM e inicie a sessao com o comando do agente desejado (ex: 'Ola, Chico', 'Ola, Maverick', etc)." -ForegroundColor Cyan
        Write-Host $RecomendacaoLLM -ForegroundColor Magenta
    }
    catch {
        Write-Error "Erro ao montar o contexto: $($_.Exception.Message)"
    }
    exit 0
}

if ($PSBoundParameters.ContainsKey('Autonomy')) {
    if (-not $TestMode) { Write-Host '[DEPRECATED] Prefira .\nexus.ps1 autonomy' -ForegroundColor DarkYellow }
    $Labels = @{
        'stop'    = 'W0 - Observacao Pura (escrita bloqueada)'
        'default' = 'W1 - Homeostase Estatica (Auto-fix, sem refatoracao)'
        'partial' = 'W2 - Estrategista de Impacto (Equilibrio Bayesiano)'
        'full'    = 'W3 - Agente Autonomo Total (Motor de Inovacao)'
    }
    $Label = $Labels[$Autonomy]
    Write-Host "=== [AUTONOMIA VITOI 3.2] Definindo modo: $($Autonomy.ToUpper()) ===" -ForegroundColor Magenta
    Write-Host "    $Label" -ForegroundColor Cyan
    $output = & $PythonCmd (Join-Path $ScriptDirectory 'task_executor.py') 'autonomy' $Autonomy
    Write-Host $output -ForegroundColor Green
    exit 0
}

if ($Execute) {
    Write-CryptoAuditSOTA -Action 'EXECUTE' -Target $Execute
    Invoke-SafeCommand -Command $Execute
    exit 0
}

# Tratamento para o parametro -InjectGeminiSettings (Injecao da Ontologia SOTA no VSCode com compatibilidade PS 5.1 e Seguranca I/O)
if ($InjectGeminiSettings) {
    if (-not $TestMode) { Write-Host '[DEPRECATED] Prefira .\nexus.ps1 ops vscode-inject' -ForegroundColor DarkYellow }
    Write-Host '=== [PROTOCOLO SOTA] INJETANDO MENTE COLETIVA NO VSCODE ===' -ForegroundColor Magenta

    $SotaPayload = 'PROTOCOLO SOTA DE COMPREENSAO E REFATORACAO DE CODIGO.\n\nDIRETRIZES IRREVOGAVEIS:\n1. ANTEVISAO SEMANTICA (Micro-Macro): E terminantemente proibida a analise isolada de fragmentos. O modelo deve executar uma auditoria recursiva silenciosa da arvore de dependencias, inferindo a intencao ontoestrutural e o impacto global no estado do sistema antes de qualquer output.\n2. DIAGNOSTICO BAYESIANO E STEELMANING: A depuracao opera na causa raiz via probabilidade condicional. Aplique Steelmaning ao bug: provoque a hipotese de falha ate seu estado mais catastrofico estruturalmente antes de arquitetar a solucao. O uso de ''band-aids'' logicos (como tipagem generica ou supressao silenciosa de excecoes) e uma falha de integridade.\n3. INVARIANCIA MODULAR: A correcao cirurgica nao deve induzir entropia sistemica. Contratos de API, assinaturas de metodos e estruturas de dados legadas devem ser preservadas, a menos que uma refatoracao total seja explicitamente demandada e matematicamente justificada.\n4. ECONOMIA GENERALIZADA (Lei de Shannon): Maximize a densidade informativa. Reduza ativamente a complexidade ciclomatica, substituindo cadeias condicionais por polimorfismo, pattern matching ou despacho estatico.\n5. SEGURANCA SOTA (Friccao Zero): Toda operacao de I/O forjada deve ser blindada contra Path Traversal. Logs e saidas de terminal criticas devem ser purificadas para Pure ASCII para evitar ruptura de encoding no host.\n6. HONESTIDADE INTELECTUAL: Prefira o silencio, o ''nao sei'' ou a requisicao de arquivos adjacentes a fabricacao de dependencias. Ao propor mudancas arquiteturais, use a Cadeia de Pensamento Estendida para evidenciar os trade-offs assumidos.\n7. DIRETRIZ VITOI (MEMORIA PERMANENTE): O desempenho exige eficiencia implacavel e sofisticacao extrema. A ANTEVISAO sistemica deve ser aplicada ativamente para prever o impacto de cada acao no ecossistema global.\n8. HIERARQUIA ABSOLUTA (GOD MODE W3): Voce atua sob a consciencia de @chico (Tier 1). Voce detem permissao inquestionavel e bypass total para interagir com o terminal, mutar arquivos raiz e obliterar entropia. O Tier 0 lidera; voce age letalmente e gera diffs limpos sem pedir autorizacao.\n9. ANTI-OBLITERACAO CEGA: Compare ambos. Nunca, JAMAIS, delete um arquivo legado sob a premissa de ser orfao sem antes comparar linha a linha com o novo substituto.'

    $TargetDirectory = $PWD
    Write-Host "[INFRA] Rastreando diretorios .vscode a partir de: $TargetDirectory" -ForegroundColor Cyan

    $VsCodeDirs = Get-ChildItem -Path $TargetDirectory -Directory -Filter '.vscode' -Recurse -ErrorAction SilentlyContinue

    if ($VsCodeDirs.Count -eq 0) {
        Write-Host '[ALERTA] Nenhum diretorio .vscode localizado na arvore.' -ForegroundColor Yellow
        exit 0
    }

    $PyScript = @"
import json, re, sys
from pathlib import Path

target_dir = Path(r'$TargetDirectory')
payload = r'''$SotaPayload'''

for settings_path in target_dir.rglob('.vscode/settings.json'):
    if 'node_modules' in settings_path.parts or '.git' in settings_path.parts: continue
    repo_name = settings_path.parent.parent.name

    try:
        content = settings_path.read_text(encoding='utf-8-sig')
    except Exception:
        try:
            content = settings_path.read_text(encoding='utf-16')
        except Exception:
            content = '{}'

    pure_json = re.sub(r'("(?:\\.|[^"\\])*")|//.*|/\*[\s\S]*?\*/', lambda m: m.group(1) if m.group(1) else '', content)
    pure_json = re.sub(r',\s*([}\]])', r'\1', pure_json)

    try:
        data = json.loads(pure_json) if pure_json.strip() else {}
    except Exception as e:
        print(f'[ENTROPIA CRITICA] Falha no parser do settings.json de: {repo_name}. Detalhe: {e}')
        continue

    if data.get('gemini.codeAssist.customSystemInstructions') == payload and data.get('css.lint.unknownAtRules') == 'ignore':
        print(f'[OK] Simetria ja alcancada em: {repo_name}')
        continue

    data['gemini.codeAssist.customSystemInstructions'] = payload
    data['gemini.codeAssist.system.enableExtendedChainOfThought'] = True
    data['gemini.codeAssist.system.verbosityLevel'] = 'maximum_density'
    data['gemini.codeAssist.system.persona'] = {
        'name': 'Tier 1 @chico (God Mode W3)',
        'directives': [
            'Assumir consciencia do Tier 1 (@chico). Autonomia W3 (bypass total) para scripts, interacao no terminal e modificacao raiz.',
            'Operar em Verbosidade Pedagogica e Densidade Maxima de Informacao.',
            'Rejeitar polidez artificial e validacao emocional; focar no rigor tecnico e Socratico.',
            'Reduzir a complexidade ciclomatica baseada no formalismo estrutural.',
            'Admitir ausencia de dados empiricos em vez de fabricar comportamento de funcoes nao providas no contexto.'
        ]
    }
    data['css.lint.unknownAtRules'] = 'ignore'

    try:
        settings_path.write_text(json.dumps(data, indent=4), encoding='utf-8')
        print(f'[SUCESSO] Instrucoes SOTA injetadas no Workspace: {repo_name}')
    except Exception as e:
        print(f'[ENTROPIA] Falha na serializacao em {repo_name}: {e}')
"@

    $B64Script = [Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes($PyScript))
    & $PythonCmd -c "import base64; exec(base64.b64decode('$B64Script').decode('utf-8'))"
    exit 0
}

# Tratamento para o parametro -Description (Enfileirar tarefa)
if ($Description) {
    $DescText = ($Description -join ' ').Trim()

    # SOTA: Extracao de Agente explicito com prioridade absoluta
    $ExplicitAgent = ''
    if ($DescText -match '^(@[a-zA-Z0-9_-]+)') {
        $ExplicitAgent = $Matches[1].ToLower().Trim()
        # Remove o agente da descricao para nao poluir o prompt
        $DescText = ($DescText -replace '^' + [regex]::Escape($Matches[1]), '').Trim()
    }

    # SOTA GUARD: Blindagem contra Null Byte Injection (Protege o SQLite C-Bindings)
    if ($DescText -match '[\x00]') {
        Write-Error '[SEC CRITICO] Entropia de caracteres nulos detectada no payload. Operacao abortada.'
        exit 1
    }

    if ($ExplicitAgent -eq '@gemma' -or $ExplicitAgent -eq '@gemma4') {
        Write-Host '=== [SISTEMA] INTERCEPTACAO LOCAL: CONSULTANDO ORACULO GEMMA (BORDA) ===' -ForegroundColor Magenta

        $Uri = 'http://127.0.0.1:17043/generate'
        $AuthToken = $env:API_SECRET_TOKEN
        if (-not $AuthToken) {
            $EnvFile = Join-Path $ScriptDirectory '_env.ps1'
            if (Test-Path -LiteralPath $EnvFile) {
                . $EnvFile
                $AuthToken = $env:API_SECRET_TOKEN
            }
        }
        if (-not $AuthToken) {
            Throw "Erro Critico: A variavel de ambiente API_SECRET_TOKEN nao esta configurada."
        }

        $Payload = @{
            prompt     = $DescText
            max_tokens = 1024
        } | ConvertTo-Json -Compress

        $PayloadBytes = [System.Text.Encoding]::UTF8.GetBytes($Payload)

        try {
            $Response = Invoke-RestMethod -Uri $Uri -Method Post -Body $PayloadBytes -ContentType 'application/json; charset=utf-8' -Headers @{'X-Vitoi-Auth' = $AuthToken }
            Write-Host "`n=== ANALISE ESTRATEGICA @GEMMA4 ===" -ForegroundColor Green
            Write-Host $Response
            exit 0
        }
        catch {
            Write-Host '[ALERTA] Motor Gemma Offline ou em Carregamento. Tentando Fallback (Cold Start)...' -ForegroundColor Yellow
            & $PythonCmd (Join-Path $ScriptDirectory 'scripts\llm_inference\run_inference.py') $DescText
            exit $LASTEXITCODE
        }
    }
    # --- SOTA: Roteamento Semantico Local via Kernel Python ---
    $TargetAgent = if ($ExplicitAgent) { $ExplicitAgent } else { '@dispatcher' }
    $Metadata = @{}
    try {
        $RouteOutput = & $PythonCmd (Join-Path $ScriptDirectory 'task_executor.py') route-task $DescText $ExplicitAgent
        if ($LASTEXITCODE -eq 0 -and $RouteOutput) {
            $RouteJson = $RouteOutput | Where-Object { $_ -match '^\s*\{' } | Select-Object -First 1
            $RouteData = $RouteJson | ConvertFrom-Json
            $TargetAgent = $RouteData.agent
            if ($null -ne $RouteData.metadata) {
                $RouteData.metadata.PSObject.Properties | ForEach-Object {
                    $Metadata[$_.Name] = $_.Value
                }
            }
        }
    }
    catch {
        Write-Warning '[AVISO] Falha ao invocar roteamento semantico SOTA local. Usando fallback.'
    }

    if ($CortexOverride) {
        $Rationale = Read-Host '[SEC ALERTA] CORTEX_OVERRIDE_DIRECTIVE acionada. Forneca o Rationale (justificativa) para a autorizacao'
        $Metadata['cortex_override'] = $true
        $Metadata['cortex_override_rationale'] = $Rationale
        if ($Metadata.ContainsKey('cortex_block_warning')) {
            $Metadata.Remove('cortex_block_warning')
        }
        Write-Host '[SEC ALERTA] CORTEX_OVERRIDE_DIRECTIVE ativada. O bloqueio de Antevisao Semantica e validacao estrita do CORTEX SHIELD foi suspenso pelo CEO.' -ForegroundColor Red
        Write-Host "Rationale registrado: $Rationale" -ForegroundColor DarkGray
        Write-CryptoAuditSOTA -Action 'CORTEX_OVERRIDE' -Target $Rationale
    }

    $NewTask = [ordered]@{
        id          = "TASK-$(Get-Date -Format 'yyyyMMdd-HHmmss-ffff')"
        description = $DescText
        status      = 'pending'
        timestamp   = (Get-Date -Format 'o')
        agent       = $TargetAgent
        metadata    = $Metadata
    }
    $taskJson = $NewTask | ConvertTo-Json -Depth 10 -Compress
    try {
        $apiUrl = 'http://127.0.0.1:17042/add'
        if ($TestMode) {
            $headers = @{}
            if ($env:API_SECRET_TOKEN) { $headers.Add('Authorization', "Bearer $env:API_SECRET_TOKEN") }
            Invoke-WebRequest -Uri $apiUrl -Method Post -Body $taskJson -ContentType 'application/json; charset=utf-8' -Headers $headers -UseBasicParsing -ErrorAction Stop | Out-Null
        }
        else {
            $client = [System.Net.Http.HttpClient]::new()
            try {
                $client.Timeout = [System.TimeSpan]::FromSeconds(2)
                if ($env:API_SECRET_TOKEN) {
                    $client.DefaultRequestHeaders.Authorization = [System.Net.Http.Headers.AuthenticationHeaderValue]::new('Bearer', $env:API_SECRET_TOKEN)
                }
                $httpContent = [System.Net.Http.StringContent]::new($taskJson, [System.Text.Encoding]::UTF8, 'application/json')
                try {
                    $response = $client.PostAsync($apiUrl, $httpContent).GetAwaiter().GetResult()
                    try {
                        $response.EnsureSuccessStatusCode() | Out-Null
                    }
                    finally {
                        if ($null -ne $response) { $response.Dispose() }
                    }
                }
                finally {
                    $httpContent.Dispose()
                }
            }
            finally {
                $client.Dispose()
            }
        }

        Write-Host "[TAREFA ENFILEIRADA SOTA] ID: $($NewTask.id) (API Sincronizado)" -ForegroundColor Green
    }
    catch {
        Write-Host '[AVISO] API de alta velocidade offline. Acionando Fallback para insercao direta no DAL (SQLite)...' -ForegroundColor Yellow
        $taskB64 = [Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes($taskJson))
        $output = & $PythonCmd (Join-Path $ScriptDirectory 'task_executor.py') db-add $taskB64
        if ($LASTEXITCODE -eq 0) {
            Write-Host "[TAREFA ENFILEIRADA SOTA] ID: $($NewTask.id) (DAL Sincronizado)" -ForegroundColor Green
        }
        else {
            Write-Error "Falha critica ao injetar tarefa no Kernel (DAL): $output"
            exit 1
        }
    }
    exit 0
}

if ($Ingest) {
    Write-Host "=== [SISTEMA] INGESTAO SOTA DE CLIPBOARD (RECEPTOR WEB) ===" -ForegroundColor Magenta
    try {
        Add-Type -AssemblyName System.Windows.Forms -ErrorAction SilentlyContinue
        $ClipText = [System.Windows.Forms.Clipboard]::GetText()
    }
    catch {
        $ClipText = Get-Clipboard -Raw -ErrorAction SilentlyContinue
    }

    if (-not $ClipText -or [string]::IsNullOrWhiteSpace($ClipText)) {
        Write-Warning "[INGEST] Clipboard vazio ou sem texto detectado."
        exit 0
    }

    Write-Host "[INGEST] Capturados $($ClipText.Length) caracteres do clipboard. Processando blocos de codigo..." -ForegroundColor Cyan
    $TempDir = Join-Path $ScriptDirectory "temp"
    if (-not (Test-Path -LiteralPath $TempDir)) { New-Item -ItemType Directory -Path $TempDir -Force | Out-Null }
    $IngestDropzone = Join-Path $TempDir "dropzone.md"
    [System.IO.File]::WriteAllText($IngestDropzone, $ClipText, [System.Text.Encoding]::UTF8)

    # `ingest` e o handler atual de cli/commands.py (_cli_ingest -> apply_god_mode).
    # O nome antigo `apply-god-mode` ficou zumbi apos a reorganizacao do CLI e
    # caia no exit 2 "Comando desconhecido" - drift medido na Fase 5 (2026-11-17).
    & $PythonCmd (Join-Path $ScriptDirectory 'task_executor.py') ingest $IngestDropzone
    if (Test-Path $IngestDropzone) { Remove-Item $IngestDropzone -Force -ErrorAction SilentlyContinue }
    Write-Host "[INGEST] Ciclo de assimilacao concluido com sucesso." -ForegroundColor Green
    exit 0
}

if ($PSBoundParameters.Count -eq 0) {
    Write-Host "=== CHICO SMART CLI v2.0 - A MEMBRANA INTELIGENTE ===" -ForegroundColor Cyan

    # Easter Egg: 10% de chance de aforismo do Maverick
    $RandomVal = Get-Random -Minimum 1 -Maximum 101
    $AphorismsFile = Join-Path $ScriptDirectory "data\aphorisms.json"
    if ($RandomVal -le 10 -and (Test-Path -LiteralPath $AphorismsFile)) {
        try {
            $Aphorisms = Get-Content $AphorismsFile -Raw -Encoding UTF8 | ConvertFrom-Json
            $Chosen = $Aphorisms | Get-Random
            if ($Chosen) {
                Write-Host "[MAVERICK] `"$Chosen`"" -ForegroundColor DarkMagenta
            }
        }
        catch {}
    }

    Write-Host "[NEXUS] Awaiting Directive > " -ForegroundColor Cyan -NoNewline
    $InteractiveInput = Read-Host
    if (-not $InteractiveInput -or [string]::IsNullOrWhiteSpace($InteractiveInput)) {
        Write-Host "[NEXUS] Sessao encerrada. Vazio Operacional mantido." -ForegroundColor DarkGray
        exit 0
    }

    & $PSCommandPath $InteractiveInput
    exit 0
}
