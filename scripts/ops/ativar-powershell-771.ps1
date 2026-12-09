# Ativa o PowerShell 7.7.1.0 registrado a partir do pacote MSIX staged.
# Idempotente: se a versao registrada ja e >= 7.7.1.0, sai 0 sem tocar em nada.
# Exit 2 = hosts pwsh em uso (0x80073D02): rode de novo com os terminais fechados
# ou no proximo logon (a tarefa SOTA-AtivarPowerShell771 chama este script).
[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$alvo = [version]'7.7.1.0'
$manifest = 'C:\Program Files\WindowsApps\Microsoft.PowerShell_7.7.1.0_x64__8wekyb3d8bbwe\AppxManifest.xml'

$atual = Get-AppxPackage -Name Microsoft.PowerShell -ErrorAction SilentlyContinue
if ($atual -and $atual.Version -ge $alvo) {
    Write-Output "PowerShell $($atual.Version) ja registrado (alvo $alvo)."
    exit 0
}
if (-not (Test-Path -LiteralPath $manifest)) {
    Write-Warning "Manifesto nao encontrado: $manifest (pacote 7.7.1.0 nao staged)."
    exit 3
}
try {
    Add-AppxPackage -Register $manifest -DisableDevelopmentMode -ErrorAction Stop
} catch {
    Write-Warning "Registro adiado: $($_.Exception.Message)"
    exit 2
}
$depois = Get-AppxPackage -Name Microsoft.PowerShell
Write-Output "Registrado: $($depois.Version). Novos terminais abrem em $($depois.Version)."
exit 0
