# Run from src-tree after checking out a reviewed local revision.
param([Parameter(Mandatory)][string]$Fonts,[Parameter(Mandatory)][string]$Evidence,[Parameter(Mandatory)][string]$Python)
$ErrorActionPreference = "Stop"
$env:CRAFT_FONTS_DIR = (Resolve-Path -LiteralPath $Fonts).Path
$env:CRAFT_FONTS_REQUIRED = "1"
$env:ALT_PPTX_REQUIRE_WINRES = "1"
$env:CARGO_BUILD_JOBS = "4"
$env:CARGO_TARGET_DIR = [IO.Path]::GetFullPath("$PWD/../target")
$rev = git rev-parse HEAD
if ($LASTEXITCODE -or (git status --porcelain)) { throw "A clean source revision is required" }
$out = Join-Path $Evidence $rev
New-Item -ItemType Directory -Force $out | Out-Null
function Invoke-Check([string]$Name,[string[]]$Arguments) {
    & cargo @Arguments *> "$out/$Name.log"
    $code = $LASTEXITCODE
    Add-Content "$out/status.txt" "$Name $code"
    return $code
}
$results = @(
    Invoke-Check "fmt" @("fmt","--all","--","--check")
    Invoke-Check "desktop" @("test","--locked","--offline","-j","4","-p","alt-pptx","--bins")
    Invoke-Check "mcp" @("test","--locked","--offline","-j","4","-p","alt-pptx-mcp","--lib")
    Invoke-Check "workspace" @("test","--workspace","--locked","--offline","-j","4","--no-fail-fast")
    Invoke-Check "clippy" @("clippy","--workspace","--all-targets","--locked","--offline","-j","4","--","-D","warnings")
)
if ($results | Where-Object { $_ -ne 0 }) { throw "Checks failed. See $out/status.txt" }
if (Invoke-Check "release" @("build","--release","--locked","--offline","-j","4","-p","alt-pptx","-p","alt-pptx-cli")) { throw "Release build failed" }
if ((git rev-parse HEAD) -ne $rev -or (git status --porcelain)) { throw "Source changed during build" }
$candidate = "../dist/candidate-$rev"
New-Item -ItemType Directory $candidate | Out-Null
& $Python tools/windows/font_notices.py $env:CRAFT_FONTS_DIR "$candidate/font-notices"
if ($LASTEXITCODE) { throw "Font verification failed" }
Copy-Item NOTICE,LICENSE-MIT,LICENSE-APACHE -Destination $candidate
foreach ($name in "alt-pptx.exe","alt-pptx-cli.exe") {
    Copy-Item "$env:CARGO_TARGET_DIR/release/$name" -Destination $candidate
    $hash = (Get-FileHash "$candidate/$name").Hash
    Add-Content "$candidate/SHA256.txt" "$hash  $name"
}
Set-Content "$candidate/SOURCE.txt" $rev
& $Python tools/windows/check_icon.py "$candidate/alt-pptx.exe" > "$out/icon-check.txt"
if ($LASTEXITCODE) { throw "JEWEL verification failed" }
& $Python tools/windows/check_mcp.py "$candidate/alt-pptx-cli.exe" > "$out/mcp-acceptance.json"
if ($LASTEXITCODE) { throw "MCP acceptance failed" }
