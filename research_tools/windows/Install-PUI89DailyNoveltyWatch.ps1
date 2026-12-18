# Install or remove the PUI89 daily novelty-discovery task.
param(
    [switch]$Uninstall,
    [string]$TaskName = "PUI89-Daily-HuggingFace-Novelty-Watch",
    [string]$DailyAt = "08:00"
)
$ErrorActionPreference = "Stop"
if ($Uninstall) {
    $existing = Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue
    if ($existing) {
        Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
        Write-Output "Removed scheduled task: $TaskName"
    } else { Write-Output "Scheduled task not found: $TaskName" }
    exit 0
}
try {
    $runTime = [datetime]::ParseExact($DailyAt, "HH:mm", [Globalization.CultureInfo]::InvariantCulture)
} catch { throw "DailyAt must use 24-hour HH:mm format, for example 08:00." }
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$runner = Join-Path $PSScriptRoot "Run-PUI89DailyNoveltyWatch.ps1"
$watcher = Join-Path $repoRoot "research_tools\novelty_watch.py"
if (-not (Test-Path $watcher)) { throw "Watcher not found at $watcher. Run this installer from the PUI89-Research checkout." }
if (-not (Get-Command "py.exe" -ErrorAction SilentlyContinue) -and -not (Get-Command "python.exe" -ErrorAction SilentlyContinue)) {
    throw "Python 3 is required. Install Python 3, then rerun this installer."
}
$powerShellExe = Join-Path $PSHOME "powershell.exe"
$arguments = '-NoProfile -ExecutionPolicy Bypass -File "' + $runner + '"'
$action = New-ScheduledTaskAction -Execute $powerShellExe -Argument $arguments
$trigger = New-ScheduledTaskTrigger -Daily -At $runTime
$principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Hours 2) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger -Principal $principal -Settings $settings -Description "Runs the PUI89 metadata-only Hugging Face novelty discovery watcher for all 11 active research topics." -Force | Out-Null
Write-Output "Installed: $TaskName"
Write-Output "Runs daily at $DailyAt using this Windows account's local time."
Write-Output "Repository: $repoRoot"
Write-Output "Output: $repoRoot\artifacts\novelty-watch"
Write-Output "The task runs only while this user is logged on. No administrator rights or cloud scheduler are used."
Write-Output "To test now: Start-ScheduledTask -TaskName '$TaskName'"
Write-Output "To remove: .\Install-PUI89DailyNoveltyWatch.ps1 -Uninstall"
