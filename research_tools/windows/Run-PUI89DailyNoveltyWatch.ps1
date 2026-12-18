# PUI89 local daily Hugging Face novelty-discovery runner
# Metadata-only: does not download weights/datasets or execute model code.
$ErrorActionPreference = "Stop"
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$pythonScript = Join-Path $repoRoot "research_tools\novelty_watch.py"
$outputDir = Join-Path $repoRoot "artifacts\novelty-watch"
$logDir = Join-Path $outputDir "logs"
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$stamp = Get-Date -Format "yyyyMMdd_HHmmss"
$logPath = Join-Path $logDir "daily_$stamp.log"
try {
    if (-not (Test-Path $pythonScript)) { throw "Cannot find model watcher: $pythonScript" }\n    if (-not (Test-Path $sourceScript)) { throw "Cannot find research source watcher: $sourceScript" }
    Push-Location $repoRoot
    try {
        $pyLauncher = Get-Command "py.exe" -ErrorAction SilentlyContinue
        if ($pyLauncher) {
            & $pyLauncher.Source -3 $pythonScript --mode all --out $outputDir 2>&1 | Tee-Object -FilePath $logPath
            $runExit = $LASTEXITCODE
            if ($runExit -eq 0) {
                & $pyLauncher.Source -3 $sourceScript --source all --out $sourceOutputDir 2>&1 | Tee-Object -FilePath $logPath -Append
                $runExit = $LASTEXITCODE
            }
        } else {
            $python = Get-Command "python.exe" -ErrorAction Stop
            & $python.Source $pythonScript --mode all --out $outputDir 2>&1 | Tee-Object -FilePath $logPath
            $runExit = $LASTEXITCODE
            if ($runExit -eq 0) {
                & $python.Source $sourceScript --source all --out $sourceOutputDir 2>&1 | Tee-Object -FilePath $logPath -Append
                $runExit = $LASTEXITCODE
            }
        }
    } finally { Pop-Location }
    if ($runExit -ne 0) { throw "Novelty watcher exited with code $runExit. See $logPath" }
    Write-Output "PUI89 daily model, paper and dataset discovery completed. Log: $logPath"
    exit 0
} catch {
    $_ | Out-String | Tee-Object -FilePath $logPath -Append | Write-Output
    exit 1
}
