param(
    [switch]$Clean
)

$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location $projectRoot

if ($Clean) {
    if (Test-Path ".\\build") { Remove-Item -Recurse -Force ".\\build" }
    if (Test-Path ".\\dist") { Remove-Item -Recurse -Force ".\\dist" }
}

if (-not (Test-Path ".\\.venv\\Scripts\\python.exe")) {
    throw "Missing .venv. Create it with: python -m venv .venv"
}

& .\\.venv\\Scripts\\python -m PyInstaller `
    --noconfirm `
    --clean `
    --onefile `
    --name "VideoDL" `
    --windowed `
    main.py

Write-Host "Build complete: dist\\VideoDL.exe"
