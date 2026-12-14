# PUI89 Founder Policy Override — Non-China Resources Across the Entire Stack

**Effective:** 2026-12-14  
**Authority:** Current Founder-approved operating constraints.  
**Status:** Policy clarification; must be applied to every intake, model, data, dependency, and execution decision.

## Supersession

This directive supersedes any older repository wording that permits China-origin media or limits the China exclusion only to technology. In particular, older statements such as “China-origin media may be considered” or “media origin is deliberately not restricted by country” are no longer operative for PUI89.

## Mandatory exclusion

Do not use, download, train on, test with, integrate, purchase, or depend on resources that are China-origin or China-controlled. Apply the screen to:

- Images, videos, audio, datasets, annotations, and metadata.
- Models, model weights, checkpoints, pretraining assets, and training corpora where provenance is material.
- Code, SDKs, libraries, packages, APIs, hosted services, cloud/compute, and registries where origin/control is China-linked.
- Cameras, sensors, processors, robots, robot platforms, vehicles, communication modules, and hardware.
- Mirrors, repackagers, resellers, subsidiaries, and intermediaries where beneficial ownership/control is China-linked.

For media, separately record capture/origin country, publisher/rightsholder country, and controlling/beneficial-owner country. Any China value is REJECT. Any missing, ambiguous, or unverifiable field is HOLD. A non-China hosting location does not cure China-origin or China-controlled provenance.

## Commercial-use gate

Every exact asset, model/weight revision, code package, dependency, and tool must have documented commercial-use permission for the intended use. Public availability, an open-source label, repository presence, a research paper licence, or a collection-level statement is not enough to approve an exact file.

## Execution gates

- Discovery is not rights approval.
- Rights approval is not download evidence.
- Download is not training authorization.
- A training preflight is not a training run.
- A training loss is not a verified checkpoint or independent validation.
- No pseudo-label or model prediction may be represented as ground truth.
- No human image annotation. Use deterministic rules, physical/sensor measurements, geometry, physics, or independently verifiable metadata; otherwise UNKNOWN.
- No Kaggle, paid services, paid cloud GPU, purchases, or unapproved GitHub Actions.
- No main-branch edits, merges, deployments, or physical build actions without explicit Founder approval.

## Fail-closed country fields

Required for every media asset and relevant technology supplier:
- `origin_country`
- `publisher_country`
- `control_country`

Allowed values: evidenced non-China country.  
Missing/unknown: HOLD.  
China/PRC/CN/CHN: REJECT.

## Repository maintenance

When updating older documents, preserve their historical content where needed but add a clear supersession note and update active operational registers and validators. Do not silently downgrade this policy in any workflow or manifest.
