$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$Required = @(
  "apps\\hermes3d\\package.json",
  "apps\\hermes3d\\src\\features\\retro-office\\RetroOffice3D.tsx",
  "apps\\hermes3d\\src\\features\\office\\renderMode.ts",
  "touros-core\\runtime_sim\\app.py",
  "docs\\TOUROS-SIMS-STYLE-VISUAL-DIRECTION.md"
)
foreach ($Item in $Required) {
  if (-not (Test-Path (Join-Path $Root $Item))) { throw "Missing: $Item" }
  Write-Host "[OK] $Item" -ForegroundColor Green
}
Write-Host "`nVisual update v2 verified. No dependencies installed, services started, SQL migrations run, or Supabase settings changed." -ForegroundColor Green
