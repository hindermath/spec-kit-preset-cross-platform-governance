#Requires -Version 7.0
<#
.SYNOPSIS
Prüft Ausführungsbelege / Checks execution evidence.
.DESCRIPTION
DE: Liest Vorgaben und Laufprotokoll mit unabhängig bestätigten Prüfsummen.
EN: Reads the plan and run record with independently confirmed digests.
.EXAMPLE
./Test-ExecutionEvidence.ps1 --help
#>
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$python = if ($IsWindows) { 'python' } else { 'python3' }
& $python -I -B (Join-Path $PSScriptRoot 'check_execution.py') @args
exit $LASTEXITCODE
