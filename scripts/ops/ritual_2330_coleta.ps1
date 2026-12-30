# Ritual das 23:30 (skill fractal-delegation, secao 12): coleta transversal do dia
# + checklist de higiene para o Tier 1. Transversal nao bloqueia: toda falha vira
# anomalia registrada no digest e o script sai 0. O ledger das 23:59 le o dia ja
# tratado por este digest.
[CmdletBinding()]
param()

$ErrorActionPreference = 'Continue'
$hoje = Get-Date -Format 'yyyy-MM-dd'
$amanha = (Get-Date).AddDays(1).ToString('yyyy-MM-dd')
$site = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$localDailyDir = Join-Path $site 'reports\agent-calibration\daily'
$privateReportsEnv = $env:NEXUS_PRIVATE_REPORTS_DIR
$parentRelatorios = Join-Path (Split-Path -Parent $site) 'relatorios'
if (-not [string]::IsNullOrWhiteSpace($privateReportsEnv)) {
    $outDir = Join-Path $privateReportsEnv 'site-ops\agent-calibration\daily'
    $isPrivateOut = $true
} elseif (Test-Path -LiteralPath $parentRelatorios) {
    $outDir = Join-Path $parentRelatorios 'site-ops\agent-calibration\daily'
    $isPrivateOut = $true
} else {
    $outDir = $localDailyDir
    $isPrivateOut = $false
}
New-Item -ItemType Directory -Force -Path $outDir | Out-Null
$caminhosPrefix = if ($isPrivateOut) { 'relatorios/site-ops/agent-calibration/daily' } else { 'reports/agent-calibration/daily' }
$mdPath = Join-Path $outDir "ritual-2330-$hoje.md"
$jsonlPath = Join-Path $outDir "ritual-2330-$hoje.jsonl"
$anomalias = [System.Collections.Generic.List[string]]::new()

function Add-Anomalia([string]$texto) { $anomalias.Add($texto) }

# --- Marcos do dia (commits) ---
$marcos = @()
try {
    $log = git -C $site log --since="$hoje 00:00" --until="$amanha 00:00" --format='%h %s' 2>$null
    if ($log) { $marcos = @($log) }
} catch { Add-Anomalia "git log do dia falhou: $($_.Exception.Message)" }

# --- Artefatos criados hoje em reports/ ---
$artefatos = @()
try {
    $artefatos = @(Get-ChildItem (Join-Path $site 'reports') -Recurse -File -ErrorAction SilentlyContinue |
        Where-Object { $_.CreationTime.ToString('yyyy-MM-dd') -eq $hoje } |
        ForEach-Object { $_.FullName.Replace($site + '\', '') })
} catch { Add-Anomalia "varredura de reports falhou: $($_.Exception.Message)" }

# --- Memorias da equipe (alvo da higiene das 23:30) ---
$memorias = @()
try {
    $memorias = @(Get-ChildItem (Join-Path $site '.claude/agent-memory') -Recurse -Filter 'MEMORY.md' -ErrorAction SilentlyContinue |
        ForEach-Object {
            $linhas = (Get-Content $_.FullName -ErrorAction SilentlyContinue | Measure-Object -Line).Lines
            [pscustomobject]@{ caminho = $_.FullName.Replace($site + '\', ''); linhas = $linhas; bytes = $_.Length }
        })
} catch { Add-Anomalia "varredura de memorias falhou: $($_.Exception.Message)" }

# --- Anomalias de encadeamento: evidencia das 23:59 de ontem ---
$ontem = (Get-Date).AddDays(-1).ToString('yyyy-MM-dd')
$ontemPrivado = Join-Path $outDir "$ontem.json"
$ontemLocal = Join-Path $localDailyDir "$ontem.json"
if (-not (Test-Path -LiteralPath $ontemPrivado) -and -not (Test-Path -LiteralPath $ontemLocal)) {
    Add-Anomalia "evidencia diaria de $ontem ausente (ledger 23:59 nao rodou ou falhou)"
}
try {
    $info = Get-ScheduledTaskInfo -TaskName 'NexusSOTA-AgentCalibrationDailyEvaluation' -ErrorAction Stop
    if ($info.LastTaskResult -ne 0) { Add-Anomalia "ledger 23:59 com LastTaskResult=$($info.LastTaskResult)" }
} catch { Add-Anomalia "nao consegui ler a tarefa das 23:59: $($_.Exception.Message)" }

# --- Digest (MD humano + JSONL compacto) ---
$md = [System.Text.StringBuilder]::new()
[void]$md.AppendLine('---')
[void]$md.AppendLine("id: ritual-2330-$hoje")
[void]$md.AppendLine('tipo: registro')
[void]$md.AppendLine("escopo: Site -- coleta transversal mecanica das 23:30 ($hoje)")
[void]$md.AppendLine('autor: NexusSOTA-Ritual2330')
[void]$md.AppendLine("criado_em: '$hoje'")
[void]$md.AppendLine("atualizado_em: '$hoje'")
[void]$md.AppendLine('caminhos:')
[void]$md.AppendLine("- $caminhosPrefix/ritual-2330-$hoje.md")
[void]$md.AppendLine("- $caminhosPrefix/ritual-2330-$hoje.jsonl")
[void]$md.AppendLine('verificado:')
[void]$md.AppendLine("- 'coleta mecanica de marcos git, artefatos e memorias executada'")
[void]$md.AppendLine('nao_verificado:')
[void]$md.AppendLine("- 'higienizacao qualitativa das memorias -- atribuicao do Tier 1 na sessao seguinte'")
[void]$md.AppendLine('---')
[void]$md.AppendLine('')
[void]$md.AppendLine("# Ritual 23:30 — coleta de $hoje")
[void]$md.AppendLine('')
[void]$md.AppendLine('> Coleta transversal mecanica (Aeris/§12): marcos, artefatos e memorias do dia.')
[void]$md.AppendLine('> O Tier 1 higieniza sobre este digest na sessao seguinte; o ledger das 23:59 le o dia tratado.')
[void]$md.AppendLine('')
[void]$md.AppendLine("## Marcos do dia ($($marcos.Count) commit(s))")
if ($marcos.Count) { $marcos | ForEach-Object { [void]$md.AppendLine("- $_") } } else { [void]$md.AppendLine('- (nenhum commit hoje)') }
[void]$md.AppendLine('')
[void]$md.AppendLine("## Artefatos criados hoje em reports/ ($($artefatos.Count))")
if ($artefatos.Count) { $artefatos | Select-Object -First 40 | ForEach-Object { [void]$md.AppendLine("- $_") } } else { [void]$md.AppendLine('- (nenhum)') }
[void]$md.AppendLine('')
[void]$md.AppendLine('## Memorias da equipe (alvo da higiene)')
if ($memorias.Count) {
    $memorias | ForEach-Object { [void]$md.AppendLine("- $($_.caminho) — $($_.linhas) linhas, $($_.bytes) bytes") }
} else { [void]$md.AppendLine('- (nenhuma encontrada)') }
[void]$md.AppendLine('')
[void]$md.AppendLine("## Anomalias ($($anomalias.Count))")
if ($anomalias.Count) { $anomalias | ForEach-Object { [void]$md.AppendLine("- $_") } } else { [void]$md.AppendLine('- (nenhuma)') }
[void]$md.AppendLine('')
[void]$md.AppendLine('## Checklist do Tier 1 (sessao seguinte)')
[void]$md.AppendLine('- [ ] Distilar fatos repetidos/inchados das memorias listadas (comecar pela da lider).')
[void]$md.AppendLine('- [ ] Tratar cada anomalia acima como tratamento na sessao, nao comentario arquivado.')
[void]$md.AppendLine('- [ ] Registrar o fato do dia na memoria episodica do condutor.')
($md.ToString().TrimEnd()) | Set-Content -LiteralPath $mdPath -Encoding utf8

$registro = [ordered]@{
    data = $hoje; marcos = $marcos.Count; artefatos = $artefatos.Count
    memorias = @($memorias | ForEach-Object { "$($_.caminho):$($_.linhas)L" })
    anomalias = @($anomalias)
}
($registro | ConvertTo-Json -Compress) | Set-Content -LiteralPath $jsonlPath -Encoding utf8

Write-Output "ritual 23:30: $mdPath (marcos=$($marcos.Count) anomalias=$($anomalias.Count))"
exit 0
