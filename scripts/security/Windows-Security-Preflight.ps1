# PUI89 Security Intelligence - Windows preflight
# Read-only inventory only. Does not install software, change settings, or scan networks.
[CmdletBinding()]
param(
    [string]$OutputDirectory = ".\\security-evidence"
)

$ErrorActionPreference = "Stop"
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$target = Join-Path $OutputDirectory $stamp
New-Item -ItemType Directory -Force -Path $target | Out-Null

function Get-CommandVersion([string]$Name, [string[]]$Args = @("--version")) {
    $cmd = Get-Command $Name -ErrorAction SilentlyContinue
    if (-not $cmd) { return [ordered]@{ installed = $false; path = $null; version = $null } }
    $version = $null
    try { $version = (& $Name @Args 2>&1 | Select-Object -First 3) -join " " } catch { $version = "version-check-failed" }
    return [ordered]@{ installed = $true; path = $cmd.Source; version = $version }
}

$wsl = Get-CommandVersion "wsl.exe" @("--version")
$docker = Get-CommandVersion "docker" @("--version")
$trivy = Get-CommandVersion "trivy" @("--version")
$vuls = Get-CommandVersion "vuls" @("version")

$distros = @()
if ($wsl.installed) {
    try { $distros = @(& wsl.exe --list --quiet 2>&1 | ForEach-Object { "$_".Trim() } | Where-Object { $_ }) }
    catch { $distros = @("Unable to enumerate WSL distributions") }
}

$report = [ordered]@{
    schema = "pui89.security.preflight.v1"
    scan_type = "environment_preflight_only"
    generated_at = (Get-Date).ToString("o")
    computer_alias = $env:COMPUTERNAME
    windows = [ordered]@{
        product_name = (Get-ItemProperty "HKLM:\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion").ProductName
        display_version = (Get-ItemProperty "HKLM:\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion").DisplayVersion
        build = [Environment]::OSVersion.Version.ToString()
    }
    tools = [ordered]@{ wsl = $wsl; docker = $docker; trivy = $trivy; vuls = $vuls }
    wsl_distributions = $distros
    limitations = @(
        "This report does not scan for CVEs.",
        "No network, host, container, cloud, or repository scan was performed.",
        "WSL distribution names and local tool paths may be sensitive; redact before sharing."
    )
}
$jsonPath = Join-Path $target "preflight.json"
$report | ConvertTo-Json -Depth 8 | Set-Content -Encoding UTF8 $jsonPath
$hash = (Get-FileHash -Algorithm SHA256 $jsonPath).Hash
"$hash  preflight.json" | Set-Content -Encoding ASCII (Join-Path $target "SHA256SUMS.txt")

Write-Host "Preflight report: $jsonPath"
Write-Host "SHA-256: $hash"
Write-Host "No scanner was run and no system settings were changed."
