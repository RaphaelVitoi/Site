# benchmarks-v2-validator-prospectivo.ps1 - versao prospectiva R2 (F2 Sprint 6): valida dataset prospectivo 3-carimbos.
# Herda V1-V5 de benchmarks-v2-validator.ps1 (F3 Sprint 4) e adiciona:
#   V6 prospectivo: t_dispatch/t_start/t_reply + ids estruturados; fila/exec so com 3 carimbos; t_start null exige motivo.
# Classes de violacao (derivadas do brief da missao F3 + design sec.5/schema v2):
#   V1 schema campos/tipos obrigatorios do schema v2
#   V2 ids citados: hop_ref/msg_id/task_id coerentes entre si
#   V3 identidade fila+execucao ~= parede (tol 1s) onde os tres existem
#   V4 todo campo-chave null tem motivo em unknown_motivos (codigo+motivo+fonte_tentada)
#   V5 coerencia do estimador: fallback=>nao previsto_antes; compromisso!=prev exige
#      motivo_divergencia; OOD recomputado por celula (classe x executor) e taxonomia
# Uso: powershell -File benchmarks-v2-validator.ps1 [-DatasetPath <jsonl>]
# Saida: linhas VIOLATION + SUMMARY por classe. Exit: 0 sem violacoes, 2 com
# violacoes, 1 falha de execucao (erro exato em stderr). PS 5.1 compativel, ASCII.
[CmdletBinding()]
param(
    [string]$DatasetPath = ''
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Test-Prop {
    param($Obj, [string]$Name)
    if ($null -eq $Obj) { return $false }
    return $null -ne $Obj.PSObject.Properties[$Name]
}

function Test-NumOrNull {
    param($Value)
    if ($null -eq $Value) { return $true }
    return ($Value -is [int] -or $Value -is [long] -or $Value -is [double] -or $Value -is [decimal])
}

function Test-Bool {
    param($Value)
    return ($Value -is [bool])
}

try {
    if ([string]::IsNullOrWhiteSpace($DatasetPath)) {
        $DatasetPath = Join-Path -Path $PSScriptRoot -ChildPath 'benchmarks-v2-prospectivo-2026-12-10.jsonl'
    }
    if (-not (Test-Path -LiteralPath $DatasetPath -PathType Leaf)) {
        [Console]::Error.WriteLine("Dataset nao encontrado: $DatasetPath")
        exit 1
    }
    $lines = @(Get-Content -LiteralPath $DatasetPath)
    $violations = New-Object System.Collections.Generic.List[string]
    $identityNA = 0
    $identityChecked = 0
    $rows = @()
    $lineNo = 0
    foreach ($line in $lines) {
        $lineNo++
        if ([string]::IsNullOrWhiteSpace($line)) { continue }
        $row = $null
        try { $row = $line | ConvertFrom-Json -ErrorAction Stop }
        catch {
            $violations.Add("V1 line=$lineNo detail=json-invalido $($_.Exception.Message)")
            continue
        }
        $rows += $row
        $hop = ''
        if ((Test-Prop $row 'hop_ref') -and $row.hop_ref -is [string]) { $hop = $row.hop_ref }
        $tag = "hop_ref=$hop line=$lineNo"
        # V1: campos obrigatorios do schema v2 e tipos
        $required = @('hop_ref','run_id','missao','classe','executor','servidor','fila_s','execucao_s','parede_s','prev_aeris_s','faixa_s','metodo','eta_executor_s','compromisso_virtus_s','motivo_divergencia','fallback_usado','ood','previsto_antes','anomalia','arquivos_declarados','bloqueia','desbloqueia','janela_ate','atualizado_em')
        foreach ($field in $required) {
            if (-not (Test-Prop $row $field)) { $violations.Add("V1 $tag detail=campo-ausente $field") }
        }
        if ((Test-Prop $row 'hop_ref') -and (-not ($row.hop_ref -is [string]) -or [string]::IsNullOrWhiteSpace($row.hop_ref))) { $violations.Add("V1 $tag detail=hop_ref-invalido") }
        foreach ($nf in @('fila_s','execucao_s','parede_s','prev_aeris_s','eta_executor_s','compromisso_virtus_s')) {
            if ((Test-Prop $row $nf) -and -not (Test-NumOrNull $row.$nf)) { $violations.Add("V1 $tag detail=tipo-nao-numerico $nf") }
        }
        foreach ($bf in @('fallback_usado','ood','previsto_antes','anomalia')) {
            if ((Test-Prop $row $bf) -and -not (Test-Bool $row.$bf)) { $violations.Add("V1 $tag detail=tipo-nao-booleano $bf") }
        }
        if ((Test-Prop $row 'faixa_s') -and $null -ne $row.faixa_s) {
            $faixa = @($row.faixa_s)
            if ($faixa.Count -ne 2 -or -not (Test-NumOrNull $faixa[0]) -or -not (Test-NumOrNull $faixa[1]) -or $null -eq $faixa[0] -or $null -eq $faixa[1]) {
                $violations.Add("V1 $tag detail=faixa_s-invalida")
            }
        }
        if ((Test-Prop $row 'servidor') -and @('quente','frio','desconhecido') -notcontains $row.servidor) { $violations.Add("V1 $tag detail=servidor-fora-do-dominio $($row.servidor)") }
        # V2: ids citados coerentes
        if ((Test-Prop $row 'msg_id') -and $row.msg_id -is [string] -and $row.hop_ref -is [string] -and $row.hop_ref.StartsWith('msg_')) {
            if ($row.msg_id -ne $row.hop_ref) { $violations.Add("V2 $tag detail=msg_id-divergente msg_id=$($row.msg_id)") }
        }
        if ((Test-Prop $row 'task_id') -and $row.task_id -is [string] -and $row.hop_ref -is [string] -and $row.hop_ref.StartsWith('task_')) {
            if ($row.task_id -ne $row.hop_ref) { $violations.Add("V2 $tag detail=task_id-divergente task_id=$($row.task_id)") }
        }
        # V3: identidade temporal onde os tres existem
        if ($null -ne $row.fila_s -and $null -ne $row.execucao_s -and $null -ne $row.parede_s) {
            $identityChecked++
            $sum = [double]$row.fila_s + [double]$row.execucao_s
            if ([Math]::Abs($sum - [double]$row.parede_s) -gt 1.0) { $violations.Add("V3 $tag detail=fila+execucao!=parede soma=$sum parede=$($row.parede_s)") }
        } else { $identityNA++ }
        # V4: null chave sem motivo em unknown_motivos
        $um = $null
        if (Test-Prop $row 'unknown_motivos') { $um = $row.unknown_motivos }
        $retroativo = ($row.metodo -is [string] -and $row.metodo.StartsWith('retroativo'))
        $keyNulls = @(
            @{ Field = 'fila_s'; Keys = @('fila_s','fila_execucao','execucao_s') },
            @{ Field = 'execucao_s'; Keys = @('execucao_s','fila_execucao','fila_s') },
            @{ Field = 'parede_s'; Keys = @('parede_s','parede') },
            @{ Field = 'eta_executor_s'; Keys = @('eta_executor_s','eta_executor') }
        )
        foreach ($kn in $keyNulls) {
            if ((Test-Prop $row $kn.Field) -and $null -eq $row.$($kn.Field)) {
                $covered = $false
                foreach ($key in $kn.Keys) {
                    if ($null -ne $um -and (Test-Prop $um $key)) {
                        $entry = $um.$key
                        if ((Test-Prop $entry 'codigo') -and (Test-Prop $entry 'motivo') -and (Test-Prop $entry 'fonte_tentada')) { $covered = $true }
                    }
                }
                if (-not $covered) { $violations.Add("V4 $tag detail=null-sem-motivo $($kn.Field)") }
            }
        }
        if (-not $retroativo) {
            foreach ($nf in @('prev_aeris_s','compromisso_virtus_s','faixa_s')) {
                if ((Test-Prop $row $nf) -and $null -eq $row.$nf) {
                    $covered = $false
                    if ($null -ne $um -and (Test-Prop $um $nf)) { $covered = $true }
                    if (-not $covered) { $violations.Add("V4 $tag detail=null-sem-motivo $nf") }
                }
            }
        }
        # V5: coerencia do estimador (parte por linha; OOD por celula abaixo)
        if ($row.fallback_usado -eq $true -and $row.previsto_antes -eq $true) { $violations.Add("V5 $tag detail=fallback-com-previsto_antes-true") }
        if ($null -ne $row.prev_aeris_s -and $null -ne $row.compromisso_virtus_s) {
            if ([double]$row.compromisso_virtus_s -ne [double]$row.prev_aeris_s -and [string]::IsNullOrWhiteSpace([string]$row.motivo_divergencia)) {
                $violations.Add("V5 $tag detail=compromisso-divergente-sem-motivo")
            }
        }
        # V6: prospectivo (R2) - 3 carimbos + ids estruturados (so linhas com t_dispatch)
        if (Test-Prop $row 't_dispatch') {
            foreach ($tf in @('t_dispatch','t_start','t_reply')) {
                if (-not (Test-Prop $row $tf)) { $violations.Add("V6 $tag detail=campo-prospectivo-ausente $tf") }
                elseif ($null -ne $row.$tf -and -not ($row.$tf -is [string])) { $violations.Add("V6 $tag detail=tipo-nao-string $tf") }
            }
            if (-not (Test-Prop $row 'ids')) { $violations.Add("V6 $tag detail=ids-ausente") }
            else {
                foreach ($idf in @('dispatch_id','task_id','reply_msg_id')) {
                    if (-not (Test-Prop $row.ids $idf)) { $violations.Add("V6 $tag detail=ids-sem-$idf") }
                }
            }
            if ($null -ne $row.fila_s -or $null -ne $row.execucao_s) {
                if ($null -eq $row.t_start -or $null -eq $row.t_dispatch -or $null -eq $row.t_reply) { $violations.Add("V6 $tag detail=fila-ou-execucao-sem-3-carimbos") }
            }
            if ($null -eq $row.t_start) {
                $coveredT = $false
                if ($null -ne $um -and (Test-Prop $um 't_start')) {
                    $entryT = $um.t_start
                    if ((Test-Prop $entryT 'codigo') -and (Test-Prop $entryT 'motivo') -and (Test-Prop $entryT 'fonte_tentada')) { $coveredT = $true }
                }
                if (-not $coveredT) { $violations.Add("V6 $tag detail=t_start-null-sem-motivo") }
            }
        }
    }
    # V5b: OOD recomputado por celula classe x executor e taxonomia v1
    $taxonomy = @('inventario','correcao-disjunta','validacao','gate','consolidacao','telemetria','integracao')
    $cells = @{}
    foreach ($row in $rows) {
        $key = "$($row.classe)|$($row.executor)"
        if (-not $cells.ContainsKey($key)) { $cells[$key] = @{ total = 0; parede = 0 } }
        $cells[$key].total++
        if ($null -ne $row.parede_s) { $cells[$key].parede++ }
    }
    foreach ($row in $rows) {
        $key = "$($row.classe)|$($row.executor)"
        $expectOod = ($cells[$key].parede -lt 5) -or ($taxonomy -notcontains $row.classe)
        if ($expectOod -and $row.ood -ne $true) { $violations.Add("V5 hop_ref=$($row.hop_ref) detail=ood-esperado-true celula=$key n_parede=$($cells[$key].parede)") }
        if ((-not $expectOod) -and $row.ood -eq $true) { $violations.Add("V5 hop_ref=$($row.hop_ref) detail=ood-esperado-false celula=$key n_parede=$($cells[$key].parede)") }
    }
    foreach ($v in $violations) { Write-Output "VIOLATION $v" }
    $byClass = @{}
    foreach ($v in $violations) {
        $cls = ($v -split ' ')[0]
        if (-not $byClass.ContainsKey($cls)) { $byClass[$cls] = 0 }
        $byClass[$cls]++
    }
    foreach ($cls in @('V1','V2','V3','V4','V5','V6')) {
        $n = 0
        if ($byClass.ContainsKey($cls)) { $n = $byClass[$cls] }
        Write-Output "SUMMARY class=$cls violations=$n"
    }
    Write-Output "SUMMARY rows=$($rows.Count) violations_total=$($violations.Count) identity_checked=$identityChecked identity_na=$identityNA"
    if ($violations.Count -gt 0) { exit 2 }
    exit 0
}
catch {
    [Console]::Error.WriteLine($_.Exception.Message)
    exit 1
}
