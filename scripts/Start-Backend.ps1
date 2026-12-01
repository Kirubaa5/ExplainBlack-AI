$ErrorActionPreference = 'Stop'
Write-Output "Starting ExplainBack AI Backend..."
$root = Split-Path $PSScriptRoot -Parent
Set-Location (Join-Path $root "backend")
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
