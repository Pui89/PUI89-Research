# PUI89 Intake Execution Log — 2026-12-12

## Outcome

**Execution status: BLOCKED — no media bytes acquired.**  
The acquisition path was tested for a small, legally licensed MDDRobots archive. The execution environment could not resolve the Zenodo host, so the download failed before any file transfer. No dataset file was created, no quarantine was populated, and no hash was computed.

This is an implementation attempt and a recorded blocker, not a successful media intake.

## Candidate tested: MDDRobots v3

- Official record: https://zenodo.org/records/15340287
- DOI: 10.5281/zenodo.15340287
- Licence: CC BY 4.0, attribution required.
- Data: 89,550 real RGB images, five camera groups, four splits per camera group.
- Archive selected for a bounded intake test: `DataSet_P40PRO_RGB_test3.zip`, 578.8 MB, publisher MD5 `d063fc911cf5c611137b6d247b51af27`.
- Reason for selecting test3: smallest published image archive. It is an evaluation split and must remain evaluation-only; it is not a training candidate.
- Privacy statement: publisher reports manually blurred faces. This still requires sample-level residual privacy QA after acquisition.
- Record discrepancy: description says 34.3 GB total while the file table is labelled 36.3 GB. Preserve this discrepancy until reconciled against the pinned record and actual files.

## Attempt result

- Target URL: `https://zenodo.org/records/15340287/files/DataSet_P40PRO_RGB_test3.zip?download=1`
- Runtime result: DNS lookup failure for `zenodo.org` (`Could not resolve host`).
- Transfer: failed before download; 0 bytes acquired.
- Local output archive: absent.
- SHA-256: not available; do not fabricate.
- Quarantine: not populated.
- Annotation/training/testing/validation: not performed.

## Gate decision

**INT-039 remains CONDITIONAL.** Rights are compatible with commercial reuse under CC BY 4.0, subject to attribution, but operational acquisition is blocked by unavailable network egress in this runtime. Do not relabel this source as downloaded, quarantined, or training-approved.

The selected test archive, if acquired later, is for evaluation-only integrity and privacy inspection. Any future training must use the publisher's training split, not this test archive, and must pass all PUI89 gates independently.

## FZI-AURA

- Official dataset card: https://huggingface.co/datasets/fzi-forschungszentrum-informatik/FZI-AURA
- Licence: CC BY-SA 4.0; third-party OSM/OpenWeather terms apply to contextual metadata.
- Repository size: 6.77 TB; official SDK supports split/layer selection and dry-run size estimation.
- No SDK installation, authentication, dry-run or data transfer was performed because this runtime has no outbound DNS/network access.
- Keep CONDITIONAL; no copying or training authorization. Do not attempt full-repository download.

## Required next execution environment

To proceed without violating PUI89's zero-cost rule, use an already available, no-cost execution/storage environment with outbound access to the official dataset host. Do not purchase storage, cloud compute, GPU, API access, or subscriptions. If no such environment is available, retain the candidates at D0.5 and do not require the Founder to use a personal laptop.

After successful acquisition:
1. Pin the exact DOI/version and file inventory.
2. Verify publisher MD5 and compute SHA-256.
3. Inspect ZIP integrity and a small, permission-compliant image sample.
4. Verify image dimensions, corruption, face-blur quality, camera/session metadata and duplicate rates.
5. Keep test3 frozen as evaluation-only.
6. Create an immutable manifest with source URL, licence, attribution, file hashes, capture domain, split, purpose and gate status.
7. Seek separate annotation and training approval for eligible training-split files only.

## PUI89 status snapshot

| Stage | This execution |
|---|---:|
| Metadata and rights review | Completed for MDDRobots v3 |
| Media bytes received | 0 |
| Quarantine files | 0 |
| File SHA-256 hashes | 0 |
| Annotation | Not performed |
| Training | Not performed |
| Testing / validation | Not performed |
