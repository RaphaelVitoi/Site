<#
.SYNOPSIS
    Arquivamento controlado e 100% reversivel (git mv) do legado Nexus v8 e 20 agentes.
.DESCRIPTION
    Phase 3B1: Move apenas os 2 arquivos de codigo morto com 0 importadores apos Wave 3A
               (llm/antigravity_sdk_bridge.py e llm/free_router.py — 1,395 LOC).
    Phase 3B2: Move o daemon Nexus, orquestracao/shims legados em llm/, CLI commands acoplados
               e os 20 perfis legados de agentes para archive/nexus_v8/ com SUPERSEDED.md.
    Usa SupportsShouldProcess (-WhatIf) e git mv — nunca usa Remove-Item.
.EXAMPLE
    pwsh scripts/ops/Archive-NexusLegacy.ps1 -Phase 3B1 -WhatIf
    pwsh scripts/ops/Archive-NexusLegacy.ps1 -Phase 3B1
    pwsh scripts/ops/Archive-NexusLegacy.ps1 -Phase 3B2 -WhatIf
#>
[CmdletBinding(SupportsShouldProcess = $true, ConfirmImpact = 'Medium')]
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet('3B1', '3B2')]
    [string]$Phase,

    [string]$ArchiveRoot = 'archive/nexus_v8',

    [switch]$IncludeLegacyAgentProfiles
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

# Garante execucao na raiz do repositorio Git
$repoRoot = (git rev-parse --show-toplevel).Trim()
if (-not $repoRoot) {
    throw "Repositorio Git nao encontrado. Execute a partir da raiz de Site."
}
Set-Location $repoRoot

$phase3B1Files = @(
    'llm/antigravity_sdk_bridge.py',
    'llm/free_router.py',
    'scripts/cli/commands/antigravity.py'
)

$phase3B2Files = @(
    # 16 modulos legados de orquestracao/providers em llm/ (7,214 LOC)
    'llm/orchestrator.py',
    'llm/providers.py',
    'llm/routing.py',
    'llm/routing_policy.py',
    'llm/adapters.py',
    'llm/openrouter.py',
    'llm/gemini.py',
    'llm/anthropic.py',
    'llm/ollama_cloud.py',
    'llm/gemma_local.py',
    'llm/local_llama_client.py',
    'llm/local_engine_client.py',
    'llm/splash_client.py',
    'llm/search.py',
    # 4 shims transitorios da Etapa 2 (729 LOC)
    'llm/openrouter_pool.py',
    'llm/gemini_pool.py',
    'llm/decision_pool.py',
    # Daemon Nexus + malha antiga (7,784 LOC)
    'agents/__init__.py',
    'agents/autonomy.py',
    'agents/context_builder.py',
    'agents/dispatcher.py',
    'agents/execution.py',
    'agents/fallback.py',
    'agents/prompts.py',
    'worker/__init__.py',
    'worker/loop.py',
    'worker/routines.py',
    'worker/startup.py',
    'core/subagents_mesh.py',
    'task_executor.py',
    'engine/cognitive.py',
    'engine/llm_api.py',
    'scripts/cli/nexus.py',
    'scripts/cli/nexus_voice.py',
    # 9 subcomandos CLI acoplados a scripts.cli.nexus (4,981 LOC)
    'scripts/cli/commands/__init__.py',
    'scripts/cli/commands/agent_audit_routine.py',
    'scripts/cli/commands/control_and_code_mode.py',
    'scripts/cli/commands/core.py',
    'scripts/cli/commands/db_stats.py',
    'scripts/cli/commands/ops.py',
    'scripts/cli/commands/timesfm.py',
    'scripts/cli/commands/web_triad.py',
    # Manifesto legado de 20 agentes (448 LOC)
    'data/agents_manifest.json'
)

# 20 perfis legados (opt-in via -IncludeLegacyAgentProfiles para nao colidir com v9)
$legacyAgentProfiles = @(
    '.claude/agents/architect.md',
    '.claude/agents/auditor.md',
    '.claude/agents/bibliotecario.md',
    '.claude/agents/chico.md',
    '.claude/agents/curator.md',
    '.claude/agents/dispatcher.md',
    '.claude/agents/gemma4.md',
    '.claude/agents/historian.md',
    '.claude/agents/implementor.md',
    '.claude/agents/maverick.md',
    '.claude/agents/organizador.md',
    '.claude/agents/pesquisador.md',
    '.claude/agents/planner.md',
    '.claude/agents/prompter.md',
    '.claude/agents/securitychief.md',
    '.claude/agents/sequenciador.md',
    '.claude/agents/skillmaster.md',
    '.claude/agents/validador.md',
    '.claude/agents/verifier.md',
    '.claude/agents/virtus.md'
)

# Whitelist inviolavel (defesa em profundidade)
$protectedPaths = @(
    'data/credential_registry.json',
    'data/model_catalog.json',
    'llm/key_pool.py',
    'llm/client.py',
    'llm/key_observatory.py',
    'llm/session.py',
    'llm/model_registry.py',
    'engine/pmev_pipeline.py',
    'memory_rag.py',
    'control_plane/benchmark_ab.py',
    'api/v1/handlers.py'
)

$targets = if ($Phase -eq '3B1') {
    $phase3B1Files
} else {
    if ($IncludeLegacyAgentProfiles) {
        $phase3B2Files + $legacyAgentProfiles
    } else {
        $phase3B2Files
    }
}

foreach ($rel in $targets) {
    if ($protectedPaths -contains $rel) {
        throw "ABORTADO: tentativa de mover caminho protegido pela whitelist: $rel"
    }
}

# Cria marcador SUPERSEDED.md (ignorado por memory_rag.py:60)
$supersededFile = Join-Path $ArchiveRoot 'SUPERSEDED.md'
if (-not (Test-Path $supersededFile)) {
    if ($PSCmdlet.ShouldProcess($supersededFile, 'Criar marcador SUPERSEDED.md para exclusao RAG')) {
        New-Item -ItemType Directory -Path $ArchiveRoot -Force | Out-Null
        @(
            '# SUPERSEDED — Nexus v8 Legado',
            '',
            'Arquivamento reversivel via `git mv`. Substituido por Coletivo MAVERICK + Equipe Fleuma (`llm/key_pool.py`, `llm/client.py`, `llm/key_observatory.py`).',
            'A presenca deste arquivo exclui este diretorio da indexacao de `memory_rag.py` (`MARCADOR_SUPERADO = "SUPERSEDED.md"`).'
        ) | Set-Content -Path $supersededFile -Encoding UTF8
    }
}

$moved = 0
$skipped = 0

foreach ($rel in $targets) {
    if ($protectedPaths -contains $rel) {
        throw "ABORTADO: tentativa de mover caminho protegido pela whitelist: $rel"
    }
    if (-not (Test-Path $rel)) {
        Write-Verbose "Ausente (ja movido ou inexistente): $rel"
        $skipped++
        continue
    }
    $dest = Join-Path $ArchiveRoot $rel
    $destDir = Split-Path $dest -Parent
    if ($PSCmdlet.ShouldProcess($rel, "git mv -> $dest")) {
        if (-not (Test-Path $destDir)) {
            New-Item -ItemType Directory -Path $destDir -Force | Out-Null
        }
        git mv $rel $dest
        if ($LASTEXITCODE -ne 0) {
            throw "git mv falhou para $rel -> $dest (exit=$LASTEXITCODE)"
        }
        $moved++
    }
}

Write-Host "[Archive-NexusLegacy] Phase=$Phase concluida: moved=$moved, skipped=$skipped, archive=$ArchiveRoot" -ForegroundColor Cyan
