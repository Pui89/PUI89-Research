# PUI89 local daily G1-first research and model discovery runner
# Metadata-only: no dataset files, model weights or third-party code are downloaded/executed.
$ErrorActionPreference = "Stop"
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$modelScript = Join-Path $repoRoot "research_tools\novelty_watch.py"
$sourceScript = Join-Path $repoRoot "research_tools\research_source_watch.py"
$modelOutput = Join-Path $repoRoot "artifacts\novelty-watch"
$sourceOutput = Join-Path $repoRoot "artifacts\research-source-watch"
$logDir = Join-Path $modelOutput "logs"
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$stamp = Get-Date -Format "yyyyMMdd_HHmmss"
$logPath = Join-Path $logDir "daily_$stamp.log"
try {
    if (-not (Test-Path $modelScript)) { throw "Cannot find model watcher: $modelScript" }
    if (-not (Test-Path $sourceScript)) { throw "Cannot find research source watcher: $sourceScript" }
    Push-Location $repoRoot
    try {
        $pyLauncher = Get-Command "py.exe" -ErrorAction SilentlyContinue
        if ($pyLauncher) {
            # G1 paper/dataset discovery first so Q1 evidence collection is not delayed by model scans.
            & $pyLauncher.Source -3 $sourceScript --source all --workers 5 --out $sourceOutput 2>&1 | Tee-Object -FilePath $logPath
            $runExit = $LASTEXITCODE
            if ($runExit -eq 0) {
                & $pyLauncher.Source -3 $modelScript --mode all --out $modelOutput 2>&1 | Tee-Object -FilePath $logPath -Append
                $runExit = $LASTEXITCODE
            }
        } else {
            $python = Get-Command "python.exe" -ErrorAction Stop
            & $python.Source $sourceScript --source all --workers 5 --out $sourceOutput 2>&1 | Tee-Object -FilePath $logPath
            $runExit = $LASTEXITCODE
            if ($runExit -eq 0) {
                & $python.Source $modelScript --mode all --out $modelOutput 2>&1 | Tee-Object -FilePath $logPath -Append
                $runExit = $LASTEXITCODE
            }
        }
    } finally { Pop-Location }
    if ($runExit -ne 0) { throw "A discovery watcher exited with code $runExit. See $logPath" }
    Write-Output "PUI89 daily G1-first research and model discovery completed. Log: $logPath"
    exit 0
} catch {
    $_ | Out-String | Tee-Object -FilePath $logPath -Append | Write-Output
    exit 1
}
