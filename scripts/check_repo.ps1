#Requires -Version 5.1
# Windows wrapper for the cross-platform Python checker.
$ErrorActionPreference = 'Stop'
python (Join-Path $PSScriptRoot 'check_repo.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
