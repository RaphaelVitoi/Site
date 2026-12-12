# Get-SiteHealthSnapshot.ps1
# Read-only one-line JSON health snapshot for the local Site ecosystem.
[CmdletBinding()]
param()

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
$TargetPorts = @(17042, 3000, 8933, 8931)
$ExternalTimeoutSeconds = 10
$TimestampFormat = 'yyyy-MM-ddTHH:mm:ss.fffffffK'
$InvariantCulture = [System.Globalization.CultureInfo]::InvariantCulture

function Invoke-CapturedProcess {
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
    $stdoutFile = [System.IO.Path]::Combine([System.IO.Path]::GetTempPath(), "Get-SiteHealthSnapshot-$suffix.stdout.txt")
    $stderrFile = [System.IO.Path]::Combine([System.IO.Path]::GetTempPath(), "Get-SiteHealthSnapshot-$suffix.stderr.txt")
    try {
        $process = Start-Process -FilePath $Executable -ArgumentList $Arguments -NoNewWindow -PassThru -RedirectStandardOutput $stdoutFile -RedirectStandardError $stderrFile
        if (-not $process.WaitForExit($TimeoutSeconds * 1000)) {
            $processId = $process.Id
            $timeoutMessage = "Timeout apos $TimeoutSeconds s em $OperationName; processo cliente PID $processId terminado."
            try {
                Stop-Process -Id $processId -Force -ErrorAction Stop
            }
            catch {
                $timeoutMessage = "Timeout apos $TimeoutSeconds s em $OperationName; falha ao terminar o processo cliente PID ${processId}: $($_.Exception.Message)"
            }
            $null = $process.WaitForExit(5000)
            $stdout = ''
            if (Test-Path -LiteralPath $stdoutFile -PathType Leaf) {
                $stdout = [System.IO.File]::ReadAllText($stdoutFile)
            }
            $stderr = ''
            if (Test-Path -LiteralPath $stderrFile -PathType Leaf) {
                $stderr = [System.IO.File]::ReadAllText($stderrFile)
            }
            if (-not [string]::IsNullOrWhiteSpace($stderr)) {
                if (-not $stderr.EndsWith("`n")) {
                    $stderr += [Environment]::NewLine
                }
                $stderr += $timeoutMessage
            }
            else {
                $stderr = $timeoutMessage
            }
            return [pscustomobject]@{
                ExitCode     = -1
                Stdout       = $stdout
                Stderr       = $stderr
                TimedOut     = $true
                LaunchFailed = $false
                ProcessId    = $processId
            }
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
            ExitCode     = [int]$process.ExitCode
            Stdout       = $stdout
            Stderr       = $stderr
            TimedOut     = $false
            LaunchFailed = $false
            ProcessId    = [int]$process.Id
        }
    }
    catch {
        return [pscustomobject]@{
            ExitCode     = -1
            Stdout       = ''
            Stderr       = $_.Exception.Message
            TimedOut     = $false
            LaunchFailed = $true
            ProcessId    = 0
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

function Get-CapturedFailureMessage {
    param(
        [Parameter(Mandatory = $true)]
        [object]$Child,
        [Parameter(Mandatory = $true)]
        [string]$OperationName
    )
    if (-not [string]::IsNullOrWhiteSpace($Child.Stderr)) {
        return $Child.Stderr.TrimEnd()
    }
    return "$OperationName falhou com exit code $($Child.ExitCode) e stderr vazio."
}

function Get-Listeners {
    $child = Invoke-CapturedProcess -Executable 'netstat.exe' -Arguments @('-ano') -TimeoutSeconds $ExternalTimeoutSeconds -OperationName 'netstat -ano'
    if ($child.LaunchFailed -or $child.TimedOut -or $child.ExitCode -ne 0) {
        throw (Get-CapturedFailureMessage -Child $child -OperationName 'netstat -ano')
    }
    if ([string]::IsNullOrWhiteSpace($child.Stdout)) {
        throw 'Saida netstat impossivel de interpretar: saida vazia.'
    }
    $entries = @()
    $seen = @{}
    $lines = @($child.Stdout -split '\r\n|\n|\r')
    foreach ($line in $lines) {
        $trimmedLine = $line.Trim()
        if ($trimmedLine -eq '') {
            continue
        }
        $tokens = @($trimmedLine -split '\s+' | Where-Object { $_ -ne '' })
        if ($tokens -notcontains 'LISTENING') {
            continue
        }
        if ($tokens.Count -ne 5) {
            throw "Saida netstat impossivel de interpretar: linha LISTENING fora do formato esperado: $trimmedLine"
        }
        if ($tokens[3] -cne 'LISTENING') {
            throw "Saida netstat impossivel de interpretar: linha LISTENING fora do formato esperado: $trimmedLine"
        }
        $localAddress = $tokens[1]
        $colonIndex = $localAddress.LastIndexOf(':')
        if ($colonIndex -lt 0 -or $colonIndex -eq ($localAddress.Length - 1)) {
            throw "Saida netstat impossivel de interpretar: endereco local sem porta inteira: $trimmedLine"
        }
        $portText = $localAddress.Substring($colonIndex + 1)
        $port = 0
        if (-not [int]::TryParse($portText, [ref]$port)) {
            throw "Saida netstat impossivel de interpretar: porta nao inteira: $trimmedLine"
        }
        $pidValue = 0
        if (-not [int]::TryParse($tokens[4], [ref]$pidValue)) {
            throw "Saida netstat impossivel de interpretar: PID nao inteiro: $trimmedLine"
        }
        if ($TargetPorts -notcontains $port) {
            continue
        }
        $key = "$port/$pidValue"
        if ($seen.ContainsKey($key)) {
            continue
        }
        $seen[$key] = $true
        $entries += [pscustomobject]@{ Port = $port; Pid = $pidValue }
    }
    $sortedEntries = @($entries | Sort-Object -Property Port, Pid)
    $processCache = @{}
    foreach ($entry in $sortedEntries) {
        $pidKey = [string]$entry.Pid
        if (-not $processCache.ContainsKey($pidKey)) {
            $process = $null
            $executablePath = $null
            $cimProcesses = @(Get-CimInstance -ClassName Win32_Process -Filter ("ProcessId = " + $entry.Pid) -ErrorAction SilentlyContinue | Select-Object -First 1)
            if ($cimProcesses.Count -gt 0) {
                $cimProcess = $cimProcesses[0]
                if ($cimProcess.Name -is [string] -and -not [string]::IsNullOrWhiteSpace($cimProcess.Name) -and $cimProcess.ExecutablePath -is [string] -and -not [string]::IsNullOrWhiteSpace($cimProcess.ExecutablePath)) {
                    $process = [string]$cimProcess.Name
                    $executablePath = [string]$cimProcess.ExecutablePath
                }
            }
            $processCache[$pidKey] = [pscustomobject]@{ Process = $process; ExecutablePath = $executablePath }
        }
        $cached = $processCache[$pidKey]
        [pscustomobject][ordered]@{
            port           = [int]$entry.Port
            pid            = [int]$entry.Pid
            process        = $cached.Process
            executablePath = $cached.ExecutablePath
        }
    }
}

function Invoke-Probe {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Name,
        [Parameter(Mandatory = $true)]
        [string]$Url
    )
    $stopwatch = [System.Diagnostics.Stopwatch]::StartNew()
    $status = 0
    $response = $null
    try {
        $response = Invoke-WebRequest -Uri $Url -Method Get -UseBasicParsing -TimeoutSec 5 -ErrorAction Stop
        if ($null -ne $response -and $null -ne $response.StatusCode) {
            $status = [int]$response.StatusCode
        }
    }
    catch {
        $response = $_.Exception.Response
        if ($null -ne $response -and $null -ne $response.StatusCode) {
            $status = [int]$response.StatusCode
        }
        else {
            $status = 0
        }
    }
    finally {
        $stopwatch.Stop()
    }
    return [pscustomobject][ordered]@{
        name      = $Name
        url       = $Url
        status    = [int]$status
        latencyMs = [int]$stopwatch.ElapsedMilliseconds
    }
}

function Get-WatchdogSnapshot {
    $state = $null
    $lastResult = $null
    $nextRun = $null
    $tasks = @(Get-ScheduledTask -TaskName 'SOTA_Site_Watchdog' -ErrorAction SilentlyContinue)
    if ($tasks.Count -gt 0) {
        $task = $tasks[0]
        if ($null -ne $task.State) {
            $state = [string]$task.State
        }
        try {
            $info = Get-ScheduledTaskInfo -TaskName 'SOTA_Site_Watchdog' -ErrorAction Stop
            if ($null -ne $info) {
                if ($null -ne $info.LastTaskResult) {
                    $lastResult = [int]$info.LastTaskResult
                }
                if ($null -ne $info.NextRunTime -and $info.NextRunTime -ne [DateTime]::MinValue) {
                    $nextRun = ([DateTimeOffset]$info.NextRunTime).ToString($TimestampFormat, $InvariantCulture)
                }
            }
        }
        catch {
            $lastResult = $null
            $nextRun = $null
        }
    }
    return [pscustomobject][ordered]@{
        state      = $state
        lastResult = $lastResult
        nextRun    = $nextRun
    }
}

function Get-GitRepositorySnapshot {
    param(
        [Parameter(Mandatory = $true)]
        [string]$RepoPath
    )
    $head = $null
    $porcelainCount = $null
    $headOperation = "git -C $RepoPath rev-parse HEAD"
    $headChild = Invoke-CapturedProcess -Executable 'git' -Arguments @('-C', $RepoPath, 'rev-parse', 'HEAD') -TimeoutSeconds $ExternalTimeoutSeconds -OperationName $headOperation
    if ($headChild.LaunchFailed -or $headChild.TimedOut -or $headChild.ExitCode -ne 0) {
        [Console]::Error.WriteLine((Get-CapturedFailureMessage -Child $headChild -OperationName $headOperation))
    }
    else {
        $headParts = @($headChild.Stdout.Trim() -split '\s+' | Where-Object { $_ -ne '' })
        if ($headParts.Count -eq 1) {
            $head = [string]$headParts[0]
        }
        else {
            [Console]::Error.WriteLine("Saida git rev-parse HEAD inesperada para ${RepoPath}: esperada uma unica linha com um token.")
        }
    }
    $statusOperation = "git -C $RepoPath status --porcelain"
    $statusChild = Invoke-CapturedProcess -Executable 'git' -Arguments @('-C', $RepoPath, 'status', '--porcelain') -TimeoutSeconds $ExternalTimeoutSeconds -OperationName $statusOperation
    if ($statusChild.LaunchFailed -or $statusChild.TimedOut -or $statusChild.ExitCode -ne 0) {
        [Console]::Error.WriteLine((Get-CapturedFailureMessage -Child $statusChild -OperationName $statusOperation))
    }
    else {
        $statusLines = @($statusChild.Stdout -split '\r\n|\n|\r' | Where-Object { $_.Length -gt 0 })
        $porcelainCount = [int]$statusLines.Count
    }
    return [pscustomobject][ordered]@{
        head           = $head
        porcelainCount = $porcelainCount
    }
}

try {
    $timestampIso = [DateTimeOffset]::Now.ToString($TimestampFormat, $InvariantCulture)
    $listeners = @(Get-Listeners)
    $probeSpecs = @(
        [pscustomobject][ordered]@{ Name = '17042-ping'; Url = 'http://127.0.0.1:17042/ping' },
        [pscustomobject][ordered]@{ Name = '3000-auth-session'; Url = 'http://127.0.0.1:3000/api/auth/session' },
        [pscustomobject][ordered]@{ Name = '8933-status'; Url = 'http://127.0.0.1:8933/status' },
        [pscustomobject][ordered]@{ Name = '8931-root'; Url = 'http://127.0.0.1:8931/' }
    )
    $probes = @()
    foreach ($probeSpec in $probeSpecs) {
        $probes += Invoke-Probe -Name $probeSpec.Name -Url $probeSpec.Url
    }
    $watchdog = Get-WatchdogSnapshot
    $siteGit = Get-GitRepositorySnapshot -RepoPath 'C:\Users\rapha\.gemini\Site'
    $rootGit = Get-GitRepositorySnapshot -RepoPath 'C:\Users\rapha\.gemini'
    $snapshot = [ordered]@{
        timestamp_iso = $timestampIso
        listeners     = [object[]]$listeners
        probes        = [object[]]$probes
        watchdog      = $watchdog
        git           = [ordered]@{
            site = $siteGit
            raiz = $rootGit
        }
    }
    $json = $snapshot | ConvertTo-Json -Compress -Depth 10
    [Console]::Out.WriteLine($json)
    exit 0
}
catch {
    [Console]::Error.WriteLine($_.Exception.Message)
    exit 1
}
