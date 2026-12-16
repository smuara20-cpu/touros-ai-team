$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Write-Host "TOUROS-HERMES3D workspace verification" -ForegroundColor Cyan
$Required = @(
  "apps\hermes3d\package.json",
  "apps\hermes3d\LICENSE",
  "apps\hermes3d\src\lib\runtime\custom\provider.ts",
  "touros-core\runtime_sim\app.py",
  "touros-core\runtime_sim\engine.py",
  "touros-core\agents",
  "touros-core\database\migrations\001_core.sql",
  "integration\fastapi-adapter\CONTRACT.md"
)
$Missing = @()
foreach ($Item in $Required) {
  $Path = Join-Path $Root $Item
  if (Test-Path $Path) { Write-Host "[OK] $Item" -ForegroundColor Green }
  else { Write-Host "[MISSING] $Item" -ForegroundColor Red; $Missing += $Item }
}
if ($Missing.Count -gt 0) { throw "Workspace incomplete: $($Missing -join ', ')" }
if (Test-Path (Join-Path $Root "touros-core\.env")) {
  throw "Unexpected .env found. Remove it and store secrets locally outside the shared package."
}
Write-Host "`nSource workspace verified. No services started and no database changes made." -ForegroundColor Green
