# Resolve-TinselMailbox.ps1
# Contrato: resolve o terminal TINSEL-CLI reutilizável ou cria um novo.
[CmdletBinding()]
param(
    [AllowEmptyString()]
    [string]$OrcaPath
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
$TargetPaneTitle = 'TINSEL-CLI'
$TargetWorktreePath = 'C:/Users/rapha/.gemini'
$ListTimeoutSeconds = 30
$CreateTimeoutSeconds = 60

function Resolve-OrcaExecutable {
    param(
        [AllowEmptyString()]
        [string]$PathValue,
        [bool]$HasPath
    )
    if ($HasPath) {
        if ([string]::IsNullOrWhiteSpace($PathValue)) {
            throw 'OrcaPath inválido: caminho vazio ou em branco informado em -OrcaPath.'
        }
        if (-not (Test-Path -LiteralPath $PathValue -PathType Leaf)) {
            throw "OrcaPath inválido: '$PathValue' inexistente ou não é arquivo."
        }
        return (Get-Item -LiteralPath $PathValue).FullName
    }
    $localAppData = [Environment]::GetEnvironmentVariable('LOCALAPPDATA')
    if (-not [string]::IsNullOrWhiteSpace($localAppData)) {
        $candidate = Join-Path -Path $localAppData -ChildPath 'Programs\orca\resources\bin\orca.exe'
        if (Test-Path -LiteralPath $candidate -PathType Leaf) {
            return (Get-Item -LiteralPath $candidate).FullName
        }
    }
    $command = Get-Command -Name 'orca' -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($null -eq $command) {
        throw 'Executável orca não resolvido: -OrcaPath não informado, padrão em LOCALAPPDATA\Programs\orca\resources\bin\orca.exe inexistente e Get-Command orca sem Application.'
    }
    return $command.Source
}

function Invoke-OrcaChild {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Executable,
        [Parameter(Mandatory = $true)]
        [string[]]$Arguments,
        [Parameter(Mandatory = $true)]
        [int]$TimeoutSeconds,
        [Parameter(Mandatory = $true)]
        [string]$OperationName
    )
    $suffix = [Guid]::NewGuid().ToString('N')
    $stdoutFile = [System.IO.Path]::Combine([System.IO.Path]::GetTempPath(), "Resolve-TinselMailbox-$suffix.stdout.txt")
    $stderrFile = [System.IO.Path]::Combine([System.IO.Path]::GetTempPath(), "Resolve-TinselMailbox-$suffix.stderr.txt")
    try {
        $process = Start-Process -FilePath $Executable -ArgumentList $Arguments -NoNewWindow -PassThru -RedirectStandardOutput $stdoutFile -RedirectStandardError $stderrFile
        if (-not $process.WaitForExit($TimeoutSeconds * 1000)) {
            $processId = $process.Id
            try {
                Stop-Process -Id $processId -Force -ErrorAction Stop
            }
            catch {
                throw "Timeout após $TimeoutSeconds s em orca ${OperationName}; falha ao terminar o processo cliente PID ${processId}: $($_.Exception.Message)"
            }
            $null = $process.WaitForExit()
            throw "Timeout após $TimeoutSeconds s em orca ${OperationName}; processo cliente PID $processId terminado."
        }
        $stdout = ''
        if (Test-Path -LiteralPath $stdoutFile -PathType Leaf) {
            $stdout = [System.IO.File]::ReadAllText($stdoutFile)
        }
        $stderr = ''
        if (Test-Path -LiteralPath $stderrFile -PathType Leaf) {
            $stderr = [System.IO.File]::ReadAllText($stderrFile)
        }
        return [pscustomobject]@{
            ExitCode = [int]$process.ExitCode
            Stdout   = $stdout
            Stderr   = $stderr
        }
    }
    finally {
        if (Test-Path -LiteralPath $stdoutFile -PathType Leaf) {
            Remove-Item -LiteralPath $stdoutFile -Force -ErrorAction SilentlyContinue
        }
        if (Test-Path -LiteralPath $stderrFile -PathType Leaf) {
            Remove-Item -LiteralPath $stderrFile -Force -ErrorAction SilentlyContinue
        }
    }
}

function Get-ChildFailureMessage {
    param(
        [Parameter(Mandatory = $true)]
        [object]$Child,
        [Parameter(Mandatory = $true)]
        [string]$OperationName
    )
    if (-not [string]::IsNullOrWhiteSpace($Child.Stderr)) {
        return $Child.Stderr.TrimEnd()
    }
    return "orca $OperationName falhou com exit code $($Child.ExitCode) e stderr vazio."
}

function Convert-ChildJson {
    param(
        [Parameter(Mandatory = $true)]
        [object]$Child,
        [Parameter(Mandatory = $true)]
        [string]$OperationName
    )
    if ($Child.ExitCode -ne 0) {
        throw (Get-ChildFailureMessage -Child $Child -OperationName $OperationName)
    }
    try {
        $parsed = $Child.Stdout | ConvertFrom-Json -NoEnumerate -ErrorAction Stop
    }
    catch {
        throw "JSON inválido em orca ${OperationName}: $($_.Exception.Message)"
    }
    Write-Output -InputObject $parsed -NoEnumerate
}

function Test-JsonProperty {
    param(
        [object]$Object,
        [Parameter(Mandatory = $true)]
        [string]$Name
    )
    if ($null -eq $Object) {
        return $false
    }
    return $null -ne $Object.PSObject.Properties[$Name]
}

function Get-UsableTerminalHandles {
    param(
        [object]$Parsed,
        [Parameter(Mandatory = $true)]
        [string]$OperationName
    )
    if ($null -eq $Parsed -or -not (Test-JsonProperty -Object $Parsed -Name 'ok')) {
        throw "Shape inválido em orca ${OperationName}: caminho esperado ok."
    }
    if ($Parsed.ok -isnot [bool] -or -not $Parsed.ok) {
        throw "Shape inválido em orca ${OperationName}: caminho esperado ok=true."
    }
    if (-not (Test-JsonProperty -Object $Parsed -Name 'result') -or $null -eq $Parsed.result) {
        throw "Shape inválido em orca ${OperationName}: caminho esperado result."
    }
    $result = $Parsed.result
    if (-not (Test-JsonProperty -Object $result -Name 'terminals') -or $result.terminals -isnot [System.Array]) {
        throw "Shape inválido em orca ${OperationName}: caminho esperado result.terminals array."
    }
    if (-not (Test-JsonProperty -Object $result -Name 'truncated')) {
        throw "Shape inválido em orca ${OperationName}: caminho esperado result.truncated."
    }
    if ($result.truncated -isnot [bool]) {
        throw "Shape inválido em orca ${OperationName}: caminho esperado result.truncated bool."
    }
    if ($result.truncated) {
        throw "Shape inválido em orca ${OperationName}: caminho esperado result.truncated=false; recebido truncated=true."
    }
    foreach ($terminal in $result.terminals) {
        if ($null -eq $terminal) {
            continue
        }
        if (-not (Test-JsonProperty -Object $terminal -Name 'handle')) {
            continue
        }
        $handle = $terminal.handle
        if ($handle -isnot [string] -or [string]::IsNullOrWhiteSpace($handle)) {
            continue
        }
        if (-not (Test-JsonProperty -Object $terminal -Name 'paneTitle')) {
            continue
        }
        $paneTitle = $terminal.paneTitle
        if ($paneTitle -isnot [string] -or $paneTitle -cne $TargetPaneTitle) {
            continue
        }
        if (-not (Test-JsonProperty -Object $terminal -Name 'worktreePath')) {
            continue
        }
        $worktreePath = $terminal.worktreePath
        if ($worktreePath -isnot [string] -or $worktreePath -cne $TargetWorktreePath) {
            continue
        }
        if (-not (Test-JsonProperty -Object $terminal -Name 'connected')) {
            continue
        }
        if ($terminal.connected -isnot [bool] -or -not $terminal.connected) {
            continue
        }
        if (-not (Test-JsonProperty -Object $terminal -Name 'writable')) {
            continue
        }
        if ($terminal.writable -isnot [bool] -or -not $terminal.writable) {
            continue
        }
        if (-not (Test-JsonProperty -Object $terminal -Name 'orphaned')) {
            continue
        }
        if ($terminal.orphaned -isnot [bool] -or $terminal.orphaned) {
            continue
        }
        $handle
    }
}

function Get-PrimaryHandle {
    param(
        [object]$Parsed
    )
    if ($null -eq $Parsed -or -not (Test-JsonProperty -Object $Parsed -Name 'ok')) {
        return $null
    }
    if ($Parsed.ok -isnot [bool] -or -not $Parsed.ok) {
        return $null
    }
    if (-not (Test-JsonProperty -Object $Parsed -Name 'result') -or $null -eq $Parsed.result) {
        return $null
    }
    if (-not (Test-JsonProperty -Object $Parsed.result -Name 'handle')) {
        return $null
    }
    $handle = $Parsed.result.handle
    if ($handle -isnot [string] -or [string]::IsNullOrWhiteSpace($handle)) {
        return $null
    }
    return $handle
}

function Write-SuccessJson {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Handle,
        [Parameter(Mandatory = $true)]
        [bool]$Created
    )
    $json = [ordered]@{ handle = $Handle; created = $Created } | ConvertTo-Json -Compress
    [Console]::Out.WriteLine($json)
}

try {
    $hasOrcaPath = $PSBoundParameters.ContainsKey('OrcaPath')
    $resolvedOrca = Resolve-OrcaExecutable -PathValue $OrcaPath -HasPath $hasOrcaPath
    $listChild = Invoke-OrcaChild -Executable $resolvedOrca -Arguments @('terminal', 'list', '--json') -TimeoutSeconds $ListTimeoutSeconds -OperationName 'terminal list'
    $listParsed = Convert-ChildJson -Child $listChild -OperationName 'terminal list'
    $usableHandles = @(Get-UsableTerminalHandles -Parsed $listParsed -OperationName 'terminal list')
    if ($usableHandles.Count -gt 1) {
        throw "Mais de um terminal utilizável TINSEL-CLI encontrado: $($usableHandles.Count) handles [$($usableHandles -join ', ')]."
    }
    if ($usableHandles.Count -eq 1) {
        Write-SuccessJson -Handle $usableHandles[0] -Created $false
        exit 0
    }
    $createArguments = @('terminal', 'create', '--worktree', ('path:' + $TargetWorktreePath), '--title', $TargetPaneTitle, '--keep-open', '--json')
    $createChild = Invoke-OrcaChild -Executable $resolvedOrca -Arguments $createArguments -TimeoutSeconds $CreateTimeoutSeconds -OperationName 'terminal create'
    if ($createChild.ExitCode -ne 0) {
        throw (Get-ChildFailureMessage -Child $createChild -OperationName 'terminal create')
    }
    $primaryHandle = $null
    try {
        $createParsed = Convert-ChildJson -Child $createChild -OperationName 'terminal create'
        $primaryHandle = Get-PrimaryHandle -Parsed $createParsed
    }
    catch {
        $primaryHandle = $null
    }
    $postListChild = Invoke-OrcaChild -Executable $resolvedOrca -Arguments @('terminal', 'list', '--json') -TimeoutSeconds $ListTimeoutSeconds -OperationName 'terminal list'
    $postListParsed = Convert-ChildJson -Child $postListChild -OperationName 'terminal list'
    $postUsableHandles = @(Get-UsableTerminalHandles -Parsed $postListParsed -OperationName 'terminal list')
    if ($postUsableHandles.Count -ne 1) {
        $handleList = '<nenhum>'
        if ($postUsableHandles.Count -gt 0) {
            $handleList = $postUsableHandles -join ', '
        }
        throw "Relistagem pós-create inválida: esperados exatamente 1 terminal utilizável TINSEL-CLI, encontrados $($postUsableHandles.Count); handles [$handleList]."
    }
    if ($null -ne $primaryHandle -and $postUsableHandles[0] -cne $primaryHandle) {
        throw "Divergência pós-create: handle primário '$primaryHandle' difere do único utilizável '$($postUsableHandles[0])'."
    }
    Write-SuccessJson -Handle $postUsableHandles[0] -Created $true
    exit 0
}
catch {
    [Console]::Error.WriteLine($_.Exception.Message)
    exit 1
}
