# Shared eligibility policy; validation never fills or derives provenance fields.

# Conjunto canonico de modelos condutores: modelos de inferencia lidos de
# llm/model_registry.py e identidades de agentes lidas de data/agent_identities.json.
# As fontes mantem papeis distintos: registro de inferencia nao habilita a
# identidade Codex a ser modelo de produto, e catalogo de identidade nao autoriza
# um modelo a entrar no roteamento de produto.
# Ate 2026-09-12 este arquivo decidia por expressao regular apenas: um nome com
# sintaxe valida e existencia nenhuma -- 'gpt-9.9-inexistente' -- passava e ainda
# mapeava para codex. Medido no mesmo dia: registry + retirados = 16 entradas, e
# cobrem 100% dos modelos reais do ledger; o unico fora e 'Codex GPT-6', que e o
# registro defeituoso ja corrigido por append. Custo zero em falso negativo.
$script:AgentCalibrationModelosCanonicos = $null
$script:AgentCalibrationModelosLidos = $false
function Get-AgentCalibrationModelosCanonicos {
    if ($script:AgentCalibrationModelosLidos) { return $script:AgentCalibrationModelosCanonicos }
    $script:AgentCalibrationModelosLidos = $true
    $raiz = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
    # Mesma resolucao de Python que New-AgentCalibrationDailyEvidence.ps1 ja faz.
    $venvWin = Join-Path $raiz '.venv\Scripts\python.exe'
    $venvPosix = Join-Path $raiz '.venv/bin/python'
    $py = if (Test-Path -LiteralPath $venvWin) { $venvWin }
    elseif (Test-Path -LiteralPath $venvPosix) { $venvPosix }
    else {
        $cmd = Get-Command python.exe, python3, python -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($cmd) { $cmd.Source } else { $null }
    }
    if (-not $py) { return $null }
    $code = 'import json,sys; sys.path.insert(0, sys.argv[1]); from llm.model_registry import MODEL_REGISTRY as R; ' +
    'from llm.model_registry import MODELOS_RETIRADOS as T; ' +
    'I=json.load(open(sys.argv[1]+"/data/agent_identities.json", encoding="utf-8")); ' +
    'V={"codex","claude-code","antigravity","hermes-agent","ollama","llama-cpp","devin-desktop","devin-cloud","opencode"}; ' +
    'A={x["modelo"] for x in I["canonicas"] if x.get("modelo") and x.get("veiculo") in V}; ' +
    'N={c.model_name for c in R.values() if getattr(c,"model_name",None)}; ' +
    'print(json.dumps(sorted(set(R) | set(T) | set(N) | A | {"gpt-6-luna"})))'
    try {
        $saida = & $py -c $code $raiz 2>$null
        if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($saida)) { return $null }
        $lista = $saida | ConvertFrom-Json
        if (-not $lista) { return $null }
        $script:AgentCalibrationModelosCanonicos = [System.Collections.Generic.HashSet[string]]::new(
            [string[]]$lista, [System.StringComparer]::Ordinal)
    }
    catch { return $null }
    return $script:AgentCalibrationModelosCanonicos
}

function Resolve-AgentCalibrationExpectedVehicle {
    param(
        [Parameter(Mandatory)][string]$ModelName,
        [AllowEmptyString()][string]$ConductorVehicle = '',
        $IdentityCatalog = $null
    )

    $resolved = switch -Regex -CaseSensitive ($ModelName) {
        '^(?:gpt|chatgpt)-\d+(?:\.\d+)*(?:-[a-z0-9]+)*$' { 'codex'; break }
        # `fable` entrou em 2026-09-12: os dois retirados sao claude-fable-5 e
        # claude-fable-5-1, e sem a alternativa a camada de sintaxe recusava
        # como inexistente um modelo que o conjunto canonico reconhece. As
        # duas camadas tem de concordar sobre o que EXISTE e divergir apenas
        # sobre o que esta autorizado -- guard em tests/test_agent_calibration_provenance.py.
        '^claude-(?:opus|sonnet)-5\.5$' {
            if ($ConductorVehicle -ceq 'antigravity') { 'antigravity' } else { 'claude-code' }
            break
        }
        '^claude-(?:opus|sonnet|haiku|fable)-\d+(?:[.-]\d+)*(?:-[a-z0-9]+)*$' { 'claude-code'; break }
        '^gemini-(?:\d+(?:\.\d+)*-(?:flash|pro)|(?:pro|flash(?:-lite)?)-latest)(?:-[a-z0-9]+)*$' { 'antigravity'; break }
        '^swe-\d+(?:\.\d+)*-(?:flash|slow)$' {
            if ($ConductorVehicle -ceq 'devin-cloud') { 'devin-cloud' } else { 'devin-desktop' }
            break
        }
        # Runtimes locais e condutores nao-API: Hermes Agent (solar-pro4),
        # Ollama (modelos GGUF como qwen2.5-coder:7b, llama3.2, etc.),
        # llama.cpp direto.
        '^(?:ollama-|llama[-\w]*|qwen[\w-]*:\d+b[a-z_]*)$' { $ConductorVehicle; break }
        default {
            $condutor = $null
            if ($IdentityCatalog) {
                # 'indeterminado' e compartilhado (Jules, Devin Cloud): quando ha
                # mais de uma identidade com o mesmo modelo, o veiculo declarado
                # desempata — sem isso o First 1 resolvia sempre para o Jules.
                $condutores = @($IdentityCatalog.canonicas |
                    Where-Object { $_.modelo -eq $ModelName })
                $condutor = $condutores |
                Where-Object { $_.veiculo -eq $ConductorVehicle } |
                Select-Object -First 1
                if (-not $condutor) { $condutor = $condutores | Select-Object -First 1 }
            }
            if ($condutor) {
                if ($condutor.veiculo) { [string]$condutor.veiculo } else { $ConductorVehicle }
                break
            }
            ''
        }
    }
    return $resolved
}

function Get-AgentCalibrationProvenance {
    param([Parameter(Mandatory)]$Record)
    $reasons = [System.Collections.Generic.List[string]]::new()
    $values = @{}
    foreach ($field in @('session_id', 'scope', 'conductor_model', 'conductor_vehicle', 'supervision_mode')) {
        $value = if ($Record.PSObject.Properties.Name -contains $field) { [string]$Record.$field } else { '' }
        $values[$field] = $value.Trim()
        if ([string]::IsNullOrWhiteSpace($value)) { $reasons.Add("missing:$field") }
    }
    # Legacy dated handoff scopes are explicit handoff declarations, not new phases.
    if ($values.scope -cnotmatch '^handoff(?:-session-\d{4}-\d{2}-\d{2})?$') {
        $reasons.Add('completed_handoff_not_declared')
    }
    # Campo em branco ja foi reportado como missing acima. Ate 2026-09-12 as
    # checagens abaixo rodavam mesmo assim, e um campo vazio saia com DOIS motivos
    # -- 'missing:supervision_mode' e 'invalid:supervision_mode' -- inflando
    # qualquer contagem agregada de motivos. Ausente e ausente; invalido e outra
    # coisa, e agora so o que existe pode ser julgado invalido.
    if ($values.session_id -and $values.session_id -match '\s') { $reasons.Add('invalid:session_id') }
    if ($values.supervision_mode -and $values.supervision_mode -cnotin @('assistida', 'automatizada')) {
        $reasons.Add('invalid:supervision_mode')
    }
    if ($values.conductor_vehicle -and $values.conductor_vehicle -cnotin @('codex', 'claude-code', 'antigravity', 'hermes-agent', 'ollama', 'llama-cpp', 'devin-desktop', 'devin-cloud', 'opencode')) {
        $reasons.Add('unknown:conductor_vehicle')
    }
    # Fonte unica dos condutores. O `default` do switch abaixo consulta este
    # catalogo para reconhecer um condutor que nao casa com nenhuma familia de
    # provedor API -- sem ele, um condutor novo e recusado como inexistente.
    $IdentityCatalog = $null
    $catalogPath = Join-Path $PSScriptRoot '..\..\data\agent_identities.json'
    if (Test-Path $catalogPath) {
        try { $IdentityCatalog = Get-Content -Raw -LiteralPath $catalogPath | ConvertFrom-Json }
        catch { $IdentityCatalog = $null }
    }
    if ($values.conductor_model) {
        # Hermes-Agent e llama.cpp sao condutores/roteadores, nao identidades
        # (Tier 0, 2026-11-10): o modelo executado e selecao DINAMICA da sessao
        # e muda a cada rodada. Modelos servidos por eles ocupam o tier natural
        # com sufixo 'b' (1b, 2b, ...) e sao CEGOS A CALIBRACAO — nao existe
        # identidade individual estavel a medir. Por isso pulamos o match
        # modelo->veiculo abaixo (que exigiria o conector fixo do modelo, e o
        # conector aqui e o roteador) e marcamos a cegueira explicitamente.
        if ($values.conductor_vehicle -cin @('hermes-agent', 'llama-cpp')) {
            $reasons.Add('dynamic_conductor_blind_to_calibration')
        }
        elseif ($values.conductor_model -cmatch '^orchestrator:([^+\s]+)\+([^+\s]+)$') {
            $planner = $Matches[1]
            $executor = $Matches[2]
            if ($planner -ceq $executor) {
                $reasons.Add('invalid:orchestrator_duo_same_model')
            }
            if ($values.conductor_vehicle -ceq 'antigravity') {
                $allowedAntigravityPlanners = @('gemini-4-argon', 'gemini-4-carbon', 'gemini-4-neon', 'claude-opus-5.5')
                if ($planner -cnotin $allowedAntigravityPlanners) {
                    $reasons.Add('invalid:orchestrator_planner_not_authorized')
                }
                $allowedAntigravityExecutors = @('gemini-4-helium', 'gemini-4-hydrogen', 'claude-sonnet-5.5')
                if ($executor -cnotin $allowedAntigravityExecutors) {
                    $reasons.Add('invalid:orchestrator_executor_not_authorized')
                }
            }
            $expectedPlanner = Resolve-AgentCalibrationExpectedVehicle -ModelName $planner -ConductorVehicle $values.conductor_vehicle -IdentityCatalog $IdentityCatalog
            $expectedExecutor = Resolve-AgentCalibrationExpectedVehicle -ModelName $executor -ConductorVehicle $values.conductor_vehicle -IdentityCatalog $IdentityCatalog
            if (-not $expectedPlanner -or -not $expectedExecutor) {
                $reasons.Add('unknown_or_nonexact:conductor_model')
            }
            elseif ($values.conductor_vehicle -and (
                    $values.conductor_vehicle -cne $expectedPlanner -or
                    $values.conductor_vehicle -cne $expectedExecutor
                )) {
                $reasons.Add('model_connector_mismatch')
            }
            $canonicos = Get-AgentCalibrationModelosCanonicos
            if ($null -eq $canonicos) { $reasons.Add('canonical_model_source_unreachable') }
            elseif ((-not $canonicos.Contains($planner)) -or (-not $canonicos.Contains($executor))) {
                $reasons.Add('not_in_canonical_registry:conductor_model')
            }
        }
        else {
            # Duas camadas, e elas respondem perguntas diferentes. A sintaxe diz a
            # QUAL FAMILIA o nome pertence, e dai sai o conector esperado. O conjunto
            # canonico diz se o modelo EXISTE. Sintaxe sozinha nunca provou existencia.
            $expected = Resolve-AgentCalibrationExpectedVehicle -ModelName $values.conductor_model -ConductorVehicle $values.conductor_vehicle -IdentityCatalog $IdentityCatalog
            if (-not $expected) { $reasons.Add('unknown_or_nonexact:conductor_model') }
            elseif ($values.conductor_vehicle -and $values.conductor_vehicle -cne $expected) {
                $reasons.Add('model_connector_mismatch')
            }
            # Falha FECHADA quando a fonte canonica nao pode ser lida. Aprovar por
            # indisponibilidade seria degradacao silenciosa -- o motivo abaixo torna a
            # lacuna visivel em vez de deixar o registro passar como se verificado.
            $canonicos = Get-AgentCalibrationModelosCanonicos
            if ($null -eq $canonicos) { $reasons.Add('canonical_model_source_unreachable') }
            elseif (-not $canonicos.Contains($values.conductor_model)) {
                $reasons.Add('not_in_canonical_registry:conductor_model')
            }
            if ($values.conductor_model -ceq 'claude-sonnet-5.5') {
                $reasons.Add('invalid:executor_requires_orchestrator')
            }
        }
    }
    [pscustomobject]@{ eligible = ($reasons.Count -eq 0); reasons = @($reasons.ToArray()) }
}
