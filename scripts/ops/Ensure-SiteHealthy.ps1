<#
.SYNOPSIS
    Sonda, higienizacao de porta 3000, build opcional e startup idempotente do Site (:17042 + :3000).
#>
[CmdletBinding()]
param(
    [switch]$CleanBuild,
    [switch]$ForceRestart,
    [switch]$ProbeOnly
)

$ErrorActionPreference = 'Stop'
$SiteRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
Push-Location $SiteRoot
try {
    function Test-Backend17042 {
        try {
            $resp = Invoke-RestMethod -Uri 'http://127.0.0.1:17042/ping' -TimeoutSec 2
            return ($resp.status -eq 'PONG')
        } catch {
            return $false
        }
    }

    function Test-Frontend3000 {
        try {
            $resp = Invoke-WebRequest -UseBasicParsing -Uri 'http://localhost:3000/api/auth/session' -TimeoutSec 2
            return ($resp.StatusCode -eq 200)
        } catch {
            return $false
        }
    }

    $beOk = Test-Backend17042
    $feOk = Test-Frontend3000

    if ($ProbeOnly) {
        [pscustomobject]@{
            backend_17042 = $beOk
            frontend_3000 = $feOk
            healthy       = ($beOk -and $feOk)
        } | ConvertTo-Json -Compress
        if ($beOk -and $feOk) { exit 0 } else { exit 1 }
    }

    if ($beOk -and $feOk -and -not $CleanBuild -and -not $ForceRestart) {
        Write-Output 'SAUDAVEL: backend :17042 e frontend :3000 OK (nenhuma acao necessaria).'
        exit 0
    }

    if ($CleanBuild) {
        & npm --workspace frontend exec -- tsc -b tsconfig.worker.json
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
        & npm --workspace frontend run build
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    }

    if ($ForceRestart -or $CleanBuild) {
        $conns = Get-NetTCPConnection -LocalPort 3000 -State Listen -ErrorAction SilentlyContinue
        if ($conns) {
            $conns | Select-Object -ExpandProperty OwningProcess -Unique | ForEach-Object {
                Stop-Process -Id $_ -Force -ErrorAction SilentlyContinue
            }
            Start-Sleep -Milliseconds 500
        }
        $feOk = $false
    }

    if (-not $beOk) {
        & node scripts/ops/ensure-dev-backend.mjs
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    }

    if (-not $feOk) {
        & node scripts/ops/ensure-dev-frontend.mjs
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    }

    $beAfter = Test-Backend17042
    $feAfter = Test-Frontend3000
    if ($beAfter -and $feAfter) {
        Write-Output 'SAUDAVEL: backend :17042 e frontend :3000 operacionais.'
        exit 0
    }
    Write-Error "FALHA DE PRONTIDAO: backend_17042=$beAfter frontend_3000=$feAfter"
    exit 1
} finally {
    Pop-Location
}
