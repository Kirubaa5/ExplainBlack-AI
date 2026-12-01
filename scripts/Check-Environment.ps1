$ErrorActionPreference = 'Stop'
Write-Output "PowerShell: $($PSVersionTable.PSVersion)"
$missing = @()
foreach ($name in @('git','python','node','npm','docker','gh')) {
    $command = Get-Command $name -ErrorAction SilentlyContinue
    if (-not $command) { $missing += $name; Write-Output "$name : NOT FOUND"; continue }
    & $name --version
    if ($LASTEXITCODE -ne 0) { $missing += $name; Write-Output "$name : NOT FUNCTIONAL" }
}
if ($missing.Count) { Write-Output "Blocked tooling: $($missing -join ', ')"; exit 1 }
Write-Output 'Tool presence verified; package compatibility and authentication still require separate checks.'
