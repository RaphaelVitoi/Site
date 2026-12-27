<#
.SYNOPSIS
    Pede a Anthropic API key de forma segura e chama POST /v1/messages via curl.exe.

.DESCRIPTION
    Equivalente PowerShell do curl de teste da Anthropic. A chave nunca e
    embutida neste arquivo:

    - Se ANTHROPIC_API_KEY ja existir (Process/User), ela e reutilizada.
    - Caso contrario (ou com -PromptKey), pede com Read-Host -AsSecureString
      (nao aparece na tela nem no historico).
    - Por padrao fica so na sessao. Com -Persist, grava tambem em
      HKCU:\Environment (escopo User), mesmo padrao de
      scripts/ops/Set-EcosystemCredential.ps1.

.EXAMPLE
    .\scripts\ops\Invoke-AnthropicTest.ps1

.EXAMPLE
    .\scripts\ops\Invoke-AnthropicTest.ps1 -PromptKey -Persist -Message "Hello, world"

.EXAMPLE
    .\scripts\ops\Invoke-AnthropicTest.ps1 -Model claude-opus-5-5 -MaxTokens 1024 -DryRun
#>
[CmdletBinding()]
param(
    [string] $Model = 'claude-opus-5-5',
    [string] $Message = 'Hello, world',
    [int] $MaxTokens = 1024,
    [string] $AnthropicVersion = '2026-10-21',
    [switch] $PromptKey,
    [switch] $Persist,
    [switch] $DryRun
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Get-AnthropicApiKey {
    if (-not $PromptKey) {
        foreach ($scope in 'Process', 'User', 'Machine') {
            $existing = [Environment]::GetEnvironmentVariable('ANTHROPIC_API_KEY', $scope)
            if (-not [string]::IsNullOrWhiteSpace($existing)) {
                $resolved = $existing.Trim()
                if ($Persist) {
                    [Environment]::SetEnvironmentVariable('ANTHROPIC_API_KEY', $resolved, 'User')
                    [Environment]::SetEnvironmentVariable('ANTHROPIC_API_KEY', $resolved, 'Process')
                    Write-Host 'OK. ANTHROPIC_API_KEY existente gravada em HKCU:\Environment (User) e na sessao.' -ForegroundColor Green
                }
                return $resolved
            }
        }
    }

    Write-Host 'Cole a Anthropic API key. Ela nao aparece na tela nem no historico.' -ForegroundColor Cyan
    $secure = Read-Host -Prompt 'ANTHROPIC_API_KEY' -AsSecureString

    $ptr = [IntPtr]::Zero
    try {
        $ptr = [Runtime.InteropServices.Marshal]::SecureStringToGlobalAllocUnicode($secure)
        $plain = [Runtime.InteropServices.Marshal]::PtrToStringUni($ptr)
    }
    finally {
        if ($ptr -ne [IntPtr]::Zero) {
            [Runtime.InteropServices.Marshal]::ZeroFreeGlobalAllocUnicode($ptr)
        }
    }

    if ([string]::IsNullOrWhiteSpace($plain)) {
        throw 'API key vazia. Nada foi enviado.'
    }
    $plain = $plain.Trim()

    if ($Persist) {
        [Environment]::SetEnvironmentVariable('ANTHROPIC_API_KEY', $plain, 'User')
        [Environment]::SetEnvironmentVariable('ANTHROPIC_API_KEY', $plain, 'Process')
        Write-Host 'OK. ANTHROPIC_API_KEY gravada em HKCU:\Environment (User) e na sessao.' -ForegroundColor Green
    }
    else {
        $env:ANTHROPIC_API_KEY = $plain
        Write-Host 'OK. Chave apenas na sessao. Use -Persist para gravar em HKCU:\Environment.' -ForegroundColor Green
        Write-Host 'Persistencia canonica alternativa: .\scripts\ops\Set-EcosystemCredential.ps1 -Nome ANTHROPIC_API_KEY' -ForegroundColor DarkGray
    }

    return $plain
}

$apiKey = Get-AnthropicApiKey

$body = @{
    model      = $Model
    max_tokens = $MaxTokens
    messages   = @(@{ role = 'user'; content = $Message })
} | ConvertTo-Json -Depth 5 -Compress

if ($DryRun) {
    Write-Host ''
    Write-Host 'DryRun: nenhuma chamada de rede sera feita.' -ForegroundColor Yellow
    Write-Host 'POST https://api.anthropic.com/v1/messages'
    Write-Host ("x-api-key: <redacted:{0} chars>" -f $apiKey.Length)
    Write-Host "anthropic-version: $AnthropicVersion"
    Write-Host 'content-type: application/json'
    Write-Host "--data-raw $body"
    return
}

$curl = Get-Command curl.exe -ErrorAction Stop
$prevOutputEncoding = $OutputEncoding

try {
    $OutputEncoding = [System.Text.UTF8Encoding]::new($false)
    $body | & $curl.Source -sS --fail-with-body -X POST 'https://api.anthropic.com/v1/messages' `
        -H "x-api-key: $apiKey" `
        -H "anthropic-version: $AnthropicVersion" `
        -H 'content-type: application/json' `
        --data-binary '@-'

    if ($LASTEXITCODE -ne 0) {
        throw "curl.exe falhou com codigo $LASTEXITCODE"
    }
}
finally {
    $OutputEncoding = $prevOutputEncoding
    Remove-Variable -Name apiKey -ErrorAction SilentlyContinue
}
