$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

if (-not (Test-Path ".\agents")) {
    throw "Folder agents tidak ditemukan. Jalankan dari repository TOUROS."
}

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    python -m venv .venv
}

& ".\.venv\Scripts\python.exe" -m pip install -r ".\runtime_sim\requirements.txt"
& ".\.venv\Scripts\python.exe" -m uvicorn runtime_sim.app:app --host 127.0.0.1 --port 8091
