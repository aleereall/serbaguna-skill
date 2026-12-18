# Creates a new cartoon short project (Windows / PowerShell). No network needed except `npm i playwright-core`.
#   powershell -NoProfile -File "<kit>\tools\setup.ps1" -Project "<workspace>\shorts\<slug>"
# Needs: Node 18+, Python 3 + numpy + Pillow, ffmpeg, and Chrome or Edge installed (used headless; no Chromium download).
param([Parameter(Mandatory = $true)][string]$Project)
$ErrorActionPreference = 'Stop'
$Kit = Split-Path -Parent $PSScriptRoot
New-Item -ItemType Directory -Force "$Project\web\lib", "$Project\work", "$Project\stills", "$Project\out", "$Project\frames" | Out-Null

Copy-Item "$Kit\engine\*.js", "$Kit\engine\index.html" "$Project\web\" -Force
if (-not (Test-Path "$Project\web\story.js")) { Copy-Item "$Kit\example\soldier\story.js" "$Project\web\story.js" }  # starting point: rewrite for the new story
if (-not (Test-Path "$Project\audio.py")) { Copy-Item "$Kit\example\soldier\audio.py" "$Project\audio.py" }        # starting point: rewrite the cue table
if (-not (Test-Path "$Project\checks.spec.mjs")) { Copy-Item "$Kit\example\soldier\checks.spec.mjs" "$Project\checks.spec.mjs" }  # starting point: rewrite for the new set
Copy-Item "$Kit\tools\render.mjs", "$Kit\tools\timing.py", "$Kit\tools\sheet.py", "$Kit\tools\mix.py", "$Kit\tools\finish.py", "$Kit\tools\checks.mjs", "$Kit\tools\checklib.mjs" "$Project\" -Force

# vendored three.js r160 + the Pen/head/face library (types already stripped) from mromidev/claude-animated-shorts (MIT)
Copy-Item "$Kit\vendor\three.module.js" "$Project\web\lib\three.module.js" -Force
Copy-Item "$Kit\vendor\toonbase.js" "$Project\web\toonbase.js" -Force
Get-Content "$Project\web\toonbase.js", "$Project\web\roman.js" -Encoding UTF8 | Set-Content "$Project\web\toon.js" -Encoding UTF8

# playwright-core drives the locally installed Chrome/Edge
Push-Location $Project
try {
  if (-not (Test-Path "package.json")) { '{ "name": "cartoon-short", "private": true, "type": "module" }' | Set-Content package.json -Encoding ASCII }
  if (-not (Test-Path "node_modules\playwright-core")) { npm i --no-audit --no-fund playwright-core@1 | Out-Null }
} finally { Pop-Location }

Write-Host "ready: $Project"
Write-Host "after editing web\story.js run:  node checks.mjs   (must end in RESULT: PASS before stills and the full render)"
Write-Host "after editing cast code run:  Get-Content web\toonbase.js, web\roman.js -Encoding UTF8 | Set-Content web\toon.js -Encoding UTF8"
