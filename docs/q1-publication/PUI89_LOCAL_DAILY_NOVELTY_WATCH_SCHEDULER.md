# PUI89 Local Daily Model Discovery & Novelty Watch

**Status:** IMPLEMENTED IN REPOSITORY; LOCAL SCHEDULER NOT YET INSTALLED OR VERIFIED.

## Purpose

Run the topic-mapped Hugging Face model watcher plus paper and dataset discovery once per day for the canonical 11 active PUI89 research topics. The objective is to discover model repositories and create a claim-collision review queue so potentially overlapping methods and contributions can be investigated before paper claims are finalized.

This is a discovery aid, not an automatic novelty detector. A model appearing in the feed does not prove a new publication, and a feed result cannot declare a PUI89 topic novel or non-novel.

## Zero-cost design

- Windows Task Scheduler on the user's own computer; no hosted scheduler.
- Public Hugging Face Models API, OpenAlex, Crossref, DataCite and Zenodo APIs; standard-library Python only.
- Metadata-only: no model weights, datasets, or third-party code are downloaded or executed.
- No GitHub Actions, paid API, cloud runtime, secrets, or elevated privileges.
- The task runs under the installing Windows account and only while that account is logged on.
- Default schedule: daily at 08:00 local Windows time. This can be changed during installation.
- If the computer is off at the scheduled time, Task Scheduler is configured to start the task when it becomes available.

## Install

1. Clone or update Pui89/PUI89-Research on the branch containing these files.
2. Open a normal PowerShell window (administrator rights are not required).
3. Change directory to research_tools\windows.
4. Run:

   powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Install-PUI89DailyNoveltyWatch.ps1

Optional custom local time:

powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Install-PUI89DailyNoveltyWatch.ps1 -DailyAt "19:30"

The installer registers a task named PUI89-Daily-HuggingFace-Novelty-Watch. It does not run until the installer is executed on the user's computer.

## Test and monitor

Start a scan immediately:

Start-ScheduledTask -TaskName "PUI89-Daily-HuggingFace-Novelty-Watch"

Check task status:

Get-ScheduledTaskInfo -TaskName "PUI89-Daily-HuggingFace-Novelty-Watch"

Output files are written under artifacts/novelty-watch/:

- latest.json: most recent model scan.\n- ../research-source-watch/latest.json: most recent paper/dataset metadata scan.\n- ../research-source-watch/research_source_review_queue.csv: paper and dataset review queue.
- Timestamped hf_model_discovery_*.json: scan history.
- model_first_seen.json: persistent first-seen history; keep this file between runs.
- claim_collision_review_queue.csv: editable claim-level review queue.
- logs/daily_*.log: local run logs.

Keep the same repository checkout and output directory so first-seen history is retained. Back up the output directory if its history matters. The task needs internet access to reach all configured public APIs. A failure from either watcher makes the scheduled run fail and is recorded in the daily log.

## Remove

From research_tools\windows, run:

powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Install-PUI89DailyNoveltyWatch.ps1 -Uninstall

Uninstalling the task does not delete scan reports or first-seen history.

## Research review gate

For each potentially relevant model, manually inspect the model card and exact revision, associated paper/report, methods, assumptions, ground-truth generation, datasets, evaluation, code and weight licences, provenance, and PUI89 technology-origin restrictions. Record claim-level evidence in the CSV. Keep collision and rights fields as NOT_ASSESSED until reviewed. Do not infer novelty from model release dates or repository metadata.

## Verification boundary

Repository scripts and documentation are added, but this task has not been installed on the user's PC, and no local scheduled execution or live API run is claimed. Python availability, network access, Task Scheduler registration, and a successful first scan must be verified on that PC.
