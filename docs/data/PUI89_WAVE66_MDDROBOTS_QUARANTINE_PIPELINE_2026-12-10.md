# PUI89 Wave 66 — MDDRobots quarantine pipeline

**Status:** IMPLEMENTED ON FEATURE BRANCH; NOT EXECUTED  
**Dataset:** MDDRobots, Zenodo record 15340287, DOI 10.5281/zenodo.15340287, v3  
**Publisher licence:** CC BY 4.0

## Verified source structure
The publisher's v3 record lists 89,550 RGB PNG images in 20 ZIP archives, divided among five camera groups. This pipeline selects only the robot-mounted Pi Camera group and preserves its four publisher-defined sequence subsets:
- Train: 7,200 images.
- Test 1: 5,400 images.
- Test 2: 5,400 images.
- Test 3: 5,400 images.

The publisher describes Test 2 as the more difficult set with people moving through scenes and Test 3 as a changed-condition/domain-shift set. Faces in images containing people are reported as manually blurred. These facts do not replace PUI89's own privacy review. Source: https://zenodo.org/records/15340287 and https://www.nature.com/articles/s41597-025-05124-3.

## One-command workflow
Default command performs metadata preflight only:
```bash
python tools/data_intake/run_mddrobots_quarantine_pipeline.py \
  --out-root /absolute/path/outside/PUI89-Research/quarantine/mddrobots
```

Download the four pinned public archives:
```bash
python tools/data_intake/run_mddrobots_quarantine_pipeline.py \
  --out-root /absolute/path/outside/PUI89-Research/quarantine/mddrobots \
  --acquire
```

After archives are present, extract into isolated folders and run technical image/hash audit:
```bash
python tools/data_intake/run_mddrobots_quarantine_pipeline.py \
  --out-root /absolute/path/outside/PUI89-Research/quarantine/mddrobots \
  --inspect
```

Combined acquisition plus extraction/audit:
```bash
python tools/data_intake/run_mddrobots_quarantine_pipeline.py \
  --out-root /absolute/path/outside/PUI89-Research/quarantine/mddrobots \
  --acquire --inspect
```

The pipeline uses the pinned Zenodo downloader, existing safe ZIP intake utility and existing quarantined-media auditor. It does not install dependencies. Pillow is optional; if absent, image decoding is reported NOT_INSPECTED. Video probing is not relevant to this RGB-only archive.

## Outputs
- Four original ZIP archives, if acquisition is explicitly selected.
- Four extracted sequence folders, if inspection is selected.
- Four SHA-256 intake manifests.
- Four image technical-audit reports.
- One consolidated pipeline report.
All outputs stay outside Git.

## Important interpretation
- Train/Test 1/Test 2/Test 3 separation is preserved. Do not randomly shuffle frames across splits.
- Image decode and hashes are technical integrity checks, not semantic annotation, privacy clearance, or task validation.
- Room labels support indoor visual place recognition research; they are not hazard, object, person, or home-safety ground truth.
- Dataset represents a university building, not private homes or all PUI89 operating environments.
- CC BY 4.0 requires attribution; retain the citation and licence notices for lawful reuse.
- No model training is triggered by this pipeline.

## Evidence boundary
The pipeline and five tests are authored but NOT RUN. No ZIP files have been downloaded or inspected in the current environment because outbound DNS to zenodo.org is unavailable. No images have been decoded. No legal rights, provenance, privacy, or training approvals are asserted. No training/testing/validation/evaluation, paid service, cloud GPU, GitHub Actions, main-branch write, merge or deployment was performed by this Wave.
