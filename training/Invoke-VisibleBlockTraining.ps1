#Requires -Version 7
<#
.SYNOPSIS
Runs one phase of the local visible-block workflow.
.DESCRIPTION
Capture launches or resumes the native plan and exits when capture stops.
CheckPilot verifies a visible-block-training-review/v1 receipt. The receipt
records decision=pass, reviewer, capture_plan_sha256, and an evidence map.
Evidence entries overfit, pilot_freeze, validation, and front100 each give
path and sha256. The validation entry adds fixtures_path and score_path.
The front100 entry adds fixtures_path. Paths can be relative to the receipt.
CheckPilot emits the verified digests. Full fitting needs a streaming trainer
using the reviewed pilot configuration before any later sealed score.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidateSet('Status','Capture','CheckPilot')][string] $Phase,
    [Parameter(Mandatory)][string] $CaptureRoot,
    [string] $Python = 'python',
    [string] $Workspace,
    [ValidateRange(1,4)][int] $CaptureWorkers = 4,
    [ValidateRange(1,2147483647)][int] $LimitBatches,
    [string] $ReviewReceipt
)

$ErrorActionPreference = 'Stop'
$checkout = Split-Path -Parent $PSScriptRoot
$root = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($CaptureRoot)
if ($Workspace) { $Workspace = (Resolve-Path -LiteralPath $Workspace).ProviderPath }
if ($ReviewReceipt) { $ReviewReceipt = (Resolve-Path -LiteralPath $ReviewReceipt).ProviderPath }

function Read-Json([string] $Path) {
    Get-Content -LiteralPath $Path -Raw | ConvertFrom-Json -AsHashtable
}

function Get-Sha256([string] $Path) {
    (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}

function Read-VerifiedPath([string] $Directory, [string] $Path, [string] $Sha256, [string] $Description) {
    if (!$Path -or $Sha256 -notmatch '^[0-9a-f]{64}$') { throw "Missing evidence for $Description." }
    $resolved = [IO.Path]::GetFullPath($Path, $Directory)
    if ((Get-Sha256 $resolved) -ne $Sha256) { throw "Evidence changed for $Description." }
    $resolved
}

function Invoke-V1([string[]] $Arguments, [switch] $AllowStop) {
    $PSNativeCommandUseErrorActionPreference = $false
    & $Python -m training.visible_block_v1 @Arguments
    $code = $LASTEXITCODE
    if ($code -ne 0 -and !($AllowStop -and $code -eq 130)) {
        throw "Visible-block workflow exited with code $code."
    }
}

function Assert-PairedComparison($Summary, $Fixtures, [string] $Description) {
    if ($Summary.source_ruler -ne $true -or !$Summary.groups.all.arms -or $Summary.groups.all.frames -le 0 -or
        $Summary.groups.all.frames -ne @($Fixtures.cases).Count) {
        throw "The $Description comparison needs paired cases and source ruler scores."
    }
    foreach ($arm in 'appearance_grid','source_ruler','learned') {
        if (!$Summary.groups.all.arms[$arm]) { throw "Missing $arm scores in the $Description comparison." }
    }
}

function Read-ReviewedPilot([string] $ReceiptPath, [string] $PlanSha) {
    $receiptFile = (Resolve-Path -LiteralPath $ReceiptPath).ProviderPath
    $directory = Split-Path -Parent $receiptFile
    $review = Read-Json $receiptFile
    if ($review.schema -ne 'visible-block-training-review/v1' -or $review.decision -ne 'pass' -or
        [string]::IsNullOrWhiteSpace($review.reviewer) -or $review.capture_plan_sha256 -ne $PlanSha -or
        $review.evidence -isnot [System.Collections.IDictionary]) {
        throw 'A passing pilot review against this frozen capture plan is required.'
    }
    $files = @{}
    foreach ($name in 'overfit','pilot_freeze','validation','front100') {
        $entry = $review.evidence[$name]
        $files[$name] = Read-VerifiedPath $directory $entry.path $entry.sha256 $name
    }

    $overfit = Read-Json $files.overfit
    if ($overfit.passed -isnot [bool] -or !$overfit.passed -or $overfit.target_count -lt 16 -or
        $overfit.target_count -gt 32 -or @($overfit.selected_walls).Count -ne $overfit.target_count) {
        throw 'A passing tiny overfit with 16 to 32 selected wall targets is required.'
    }
    $targets = @($overfit.selected_walls | ForEach-Object { "$($_.id)/$($_.wall)" } | Sort-Object -Unique)
    $metrics = $overfit.metrics
    $acceptance = $overfit.acceptance
    if ($targets.Count -ne $overfit.target_count -or
        ($overfit.selected_walls | Where-Object { !$_.id -or !$_.wall }) -or
        $metrics.valid -ne $overfit.target_count -or
        !$acceptance.exact_dimensions_fraction -or !$acceptance.median_corner_reprojection_px -or
        !$acceptance.occupancy_precision -or !$acceptance.occupancy_recall -or
        $null -eq $metrics.reprojection_median_px -or
        ($metrics.both_exact / $overfit.target_count) -lt $acceptance.exact_dimensions_fraction -or
        $metrics.reprojection_median_px -gt $acceptance.median_corner_reprojection_px -or
        $metrics.occupancy_precision -lt $acceptance.occupancy_precision -or
        $metrics.occupancy_recall -lt $acceptance.occupancy_recall) {
        throw 'The tiny-overfit metrics must satisfy the recorded acceptance on distinct wall targets.'
    }
    $null = Read-VerifiedPath (Split-Path -Parent $files.overfit) 'reader.pt' $overfit.checkpoint_sha256 'tiny-overfit checkpoint'
    $selection = Read-Json $files.validation
    if ($selection.passed -isnot [bool] -or !$selection.passed -or !$selection.selected) {
        throw 'The same-assembler validation selection must pass.'
    }
    $pilot = Read-Json $files.pilot_freeze
    $pilotFolder = Split-Path -Parent $files.pilot_freeze
    $null = Read-VerifiedPath $pilotFolder 'reader.pt' $selection.selected.checkpoint_sha256 'selected pilot checkpoint'
    if ($pilot.checkpoint_sha256 -ne $selection.selected.checkpoint_sha256 -or
        $pilot.threshold -ne $selection.selected.threshold) {
        throw 'The pilot freeze must match the selected checkpoint and threshold.'
    }

    $validation = $review.evidence.validation
    $valFixturesPath = Read-VerifiedPath $directory $validation.fixtures_path $selection.validation_fixtures_sha256 'validation fixtures'
    $valScorePath = Read-VerifiedPath $directory $validation.score_path $selection.selected.score_sha256 'selected validation scores'
    $valFixtures = Read-Json $valFixturesPath
    $valScore = Read-Json $valScorePath
    Assert-PairedComparison $valScore $valFixtures 'validation'
    if ($valFixtures.capture_plan_sha256 -ne $PlanSha -or $valFixtures.split -ne 'validation' -or
        ($valFixtures.cases | Where-Object { $_.split -ne 'validation' }) -or
        $valScore.fixtures_sha256 -ne $selection.validation_fixtures_sha256 -or
        $valScore.predictions_sha256 -ne $selection.selected.proposals_sha256 -or
        $valScore.baseline_revision -ne $selection.baseline_revision) {
        throw 'The selected scores must use paired fixtures from the frozen validation split.'
    }

    $frontScore = Read-Json $files.front100
    $frontPath = Read-VerifiedPath $directory $review.evidence.front100.fixtures_path $frontScore.fixtures_sha256 'Front 100 fixtures'
    $frontFixtures = Read-Json $frontPath
    Assert-PairedComparison $frontScore $frontFixtures 'Front 100'
    if (($frontFixtures.cases | Where-Object { $_.dataset -ne 'floating-front-100-v1' }) -or
        $frontScore.frozen_receipt_sha256 -ne $review.evidence.pilot_freeze.sha256 -or
        !$valScore.scorer_sha256 -or $frontScore.scorer_sha256 -ne $valScore.scorer_sha256 -or
        $frontScore.baseline_revision -ne $valScore.baseline_revision) {
        throw 'The Front 100 comparison must use the frozen pilot and the same scorer and incumbent revision as validation.'
    }
    [ordered]@{
        status = 'pilot_review_verified'
        capture_plan_sha256 = $PlanSha
        review_sha256 = Get-Sha256 $receiptFile
        overfit_sha256 = $review.evidence.overfit.sha256
        pilot_freeze_sha256 = $review.evidence.pilot_freeze.sha256
        validation_score_sha256 = $selection.selected.score_sha256
        front100_score_sha256 = $review.evidence.front100.sha256
    }
}

Push-Location -LiteralPath $checkout
try {
    $planPath = Join-Path $root 'plan.json'
    switch ($Phase) {
        Status {
            Invoke-V1 @('status','--out',$root)
        }
        Capture {
            if (!$Workspace) {
                for ($ancestor = Get-Item -LiteralPath $checkout; $ancestor; $ancestor = $ancestor.Parent) {
                    $candidate = Join-Path $ancestor.FullName 'workspace'
                    if (Test-Path -LiteralPath (Join-Path $candidate 'Invoke-MinecraftCheck.ps1')) {
                        $Workspace = $candidate
                        break
                    }
                }
            }
            if (!$Workspace) { throw 'Supply the Minecraft workspace path with -Workspace.' }
            $command = if (Test-Path -LiteralPath $planPath) { 'resume' } else { 'capture' }
            $capture = @($command,'--out',$root,'--workers',"$CaptureWorkers",'--max-attempts','3')
            if ($command -eq 'capture') { $capture += '--ready-settle' }
            if ($LimitBatches) { $capture += @('--limit-batches',"$LimitBatches") }
            & (Join-Path $Workspace 'Invoke-MinecraftCheck.ps1') -Kind ScriptedClient -IsolatedRun -Checkout $checkout -Run {
                Invoke-V1 $capture -AllowStop
            }
        }
        CheckPilot {
            if (!$ReviewReceipt) { throw 'Supply -ReviewReceipt for the pilot check.' }
            Read-ReviewedPilot $ReviewReceipt (Get-Sha256 $planPath) | ConvertTo-Json
        }
    }
} finally {
    Pop-Location
}
