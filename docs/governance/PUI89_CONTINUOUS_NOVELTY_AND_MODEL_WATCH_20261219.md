# PUI89 Continuous Novelty & Model Watch

**Date:** 19 December 2026  
**Status:** PROPOSED MONITORING SPECIFICATION — NOT RUNNING / NOT AUTOMATED  
**Applies to:** All six PUI89 products and canonical 11 research topics. First active pilot: AI NOMAD N01.

## 1. Objective

Reduce the risk that a PUI89 paper repeats a newly published method, model, benchmark, dataset, patent claim or technical contribution. Monitor Hugging Face model creation and updates continuously, but do not treat a new checkpoint as proof that a research idea is no longer novel.

This system is a research surveillance and triage aid. It cannot guarantee novelty, patentability, journal acceptance or freedom to operate.

## 2. Two separate watches

### A. Model and artifact watch — daily

Use the public Hugging Face Hub API / huggingface_hub to discover new and updated model repositories. Query by task and concept rather than only model names:

- image classification, object detection, segmentation, tracking;
- video understanding, temporal action recognition, event detection;
- depth estimation, 3D reconstruction, point clouds, SLAM;
- IMU, accelerometer, gyroscope, contact sensing, time-series;
- sensor fusion, asynchronous multimodal learning, uncertainty;
- robotics policy, imitation learning, VLA, navigation, manipulation;
- anomaly detection, fault diagnosis, edge/TinyML, quantization.

For each result, retain: repository ID, createdAt, lastModified, immutable commit SHA, pipeline_tag, tags, base model, datasets, model-card text, licence metadata, parameter count (if available), files/sizes and source URL. Snapshot the model card and relevant metadata at a fixed revision. Compare snapshots to detect not only new repositories but also materially changed model cards, weights, licences, base models and datasets.

Hugging Face supports listing/filtering models and retrieving model metadata including createdAt, lastModified, cardData, baseModels, pipeline_tag and SHA. Its webhooks can notify about repository create/update events. A webhook requires a configured endpoint and must be explicitly set up; this specification does not create one.

### B. Research and prior-art watch — weekly, with monthly deep review

Search and record:
- peer-reviewed papers and preprints (Crossref, OpenAlex, Semantic Scholar, arXiv, publisher/indexed databases);
- patents and applications (WIPO PATENTSCOPE, Espacenet, Google Patents and relevant national offices);
- benchmarks, datasets, technical reports, conference proceedings, theses and open-source implementations.

Search exact research questions, technical components, synonyms, claim phrases, architectures, sensor combinations and evaluation protocols. Follow backward and forward citations. Model cards are leads; they do not replace papers, patents or claim analysis.

## 3. Novelty decomposition and comparison

Every active topic must be decomposed into atomic contribution claims:

1. problem and target output;
2. physical/system setting and operating envelope;
3. input modalities and sensor placement;
4. temporal/spatial representation;
5. algorithm/model architecture;
6. supervision and ground-truth generation;
7. robustness/generalisation conditions;
8. uncertainty, abstention and failure handling;
9. evaluation protocol, baselines and metrics;
10. demonstrated result and practical significance.

For each newly discovered artifact, compare these elements against the topic. Do not score novelty from title/abstract similarity alone. Inspect model cards, paper methods, patent claims and implementation details where accessible. Distinguish:
- same task and same method;
- same task but different method;
- same method but different domain;
- incremental checkpoint/quantisation/retraining;
- genuinely different problem formulation or evidence;
- insufficient information.

## 4. Triage states and triggers

- NEW_LEAD: newly created or materially updated model/paper/patent.
- RELEVANT: shares one or more technical elements with an active topic.
- HIGH_OVERLAP: potentially discloses a core claimed contribution; immediate review required.
- SCOPE_COLLISION: appears to cover the same problem/method/result combination; pause novelty claim and revise.
- DIFFERENTIATED: reviewed and documented technical distinctions; not a legal novelty guarantee.
- INSUFFICIENT_EVIDENCE: full text, claims, code or model details unavailable.
- NO_MATERIAL_CHANGE: update does not alter the novelty comparison.

Triggers:
- Any high-overlap or scope-collision item → create a dated alert and block a Novelty PASS until reviewed.
- New checkpoint with unchanged architecture/task → model-selection update, not automatically a research-topic novelty collision.
- New paper/patent disclosing the same core technical contribution → reopen G1 and update the claim chart.
- Licence, base model, dataset, owner/control or dependency change → reopen model admission screening even if research novelty is unaffected.

## 5. N01 watch profile

Canonical title remains: **Luggage Handling-Event Reconstruction from Multimodal Sensor Data**.

Monitor at minimum:
- luggage/baggage handling event recognition and sequence reconstruction;
- object-level physical event segmentation vs airport process/event-log mining;
- IMU/contact/force sensor fusion for baggage, packages, containers and mobile objects;
- impact/contact impulse estimation and handling exposure;
- payload mass, centre-of-gravity and orientation generalisation;
- asynchronous timestamps, jitter, missing sensors and calibration;
- event boundary supervision from physics/simulation/contact states;
- uncertainty calibration and selective prediction / UNKNOWN;
- synthetic benchmark and simulator validity for physical handling events.

A new generic IMU classifier or VLA checkpoint does not by itself invalidate N01. A paper or patent that already combines the same event reconstruction, contact-grounded temporal supervision, payload/orientation generalisation and timing/fault-aware uncertainty would be a high-priority collision.

## 6. Daily pipeline (designed, not yet implemented)

1. Fetch model listings by task/concept using Hub API; capture creation/update metadata and immutable revisions.
2. Diff against the previous local snapshot; deduplicate by repository + revision SHA.
3. Extract model-card claims, tasks, datasets, base models, licence fields, parameter size and dependencies.
4. Rank by topic-specific semantic and technical overlap; preserve the matched evidence snippets and URLs.
5. Generate a review queue; do not auto-approve novelty or model use.
6. Weekly, search literature/preprints and patent sources; monthly, manually verify high-impact records and citation chains.
7. Produce a dated report per topic: new leads, changed records, overlap explanation, unresolved evidence, and recommended action.
8. Keep immutable historical snapshots so a later reviewer can reproduce what was known at the paper's submission date.

## 7. Novelty gates and paper freeze

Novelty status is time-stamped and scoped to a specific claim set and search coverage:

- PRELIMINARY: initial keyword/model scan only.
- PROVISIONAL: multi-source screening and claim decomposition complete.
- HOLD: unresolved high-overlap or incomplete evidence.
- DIFFERENTIATED: documented distinctions against identified closest prior art; not legal advice.
- REOPENED: new evidence changes the prior comparison.

Before submission, freeze:
- final claim/contribution set and version;
- search date and database coverage;
- model/paper/patent snapshot IDs and revisions;
- closest-prior-art claim chart;
- unresolved limitations and search gaps.

Continue monitoring after the freeze. If a relevant work appears before submission, reopen the review and update the manuscript. After submission, assess whether the editor/journal should be notified under its policies.

## 8. Operational constraints

- Public metadata discovery only unless separate rights approval is granted.
- Do not download model weights merely because they appear in the watch.
- No paid APIs, paid cloud, paid databases, purchases or Kaggle.
- No China-origin/China-controlled AI models/weights, infrastructure or dependencies in the PUI89 approved stack.
- Model-card licence metadata is a lead, not a substitute for the actual licence and file-level review.
- No human annotation, manual label correction or pseudo-labels for PUI89 ground truth.
- No automatic GitHub Actions, deployments, merges or releases without Founder approval.
- If free/public sources do not provide full coverage, report the gap; do not claim exhaustive surveillance.

## 9. Status

- Monitoring design: DOCUMENTED.
- Hugging Face API capabilities: DISCOVERED.
- Daily scanner: NOT IMPLEMENTED.
- Webhook endpoint: NOT CONFIGURED.
- Literature/patent scheduled search: NOT AUTOMATED.
- Baseline snapshot/history store: NOT CREATED.
- Novelty alerts: NOT RUNNING.
- N01 novelty: remains HOLD pending full claim-level prior-art review.

## 10. Technical references

- Hugging Face Hub API / model metadata: https://huggingface.co/docs/huggingface_hub/en/package_reference/hf_api
- Hugging Face model listing CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
- Hugging Face webhooks: https://huggingface.co/docs/hub/en/webhooks
- Hugging Face model cards: https://huggingface.co/docs/hub/model-cards
- Patent novelty assessment limitations and claim-level comparison: https://doi.org/10.1016/j.eswa.2023.120839

**Decision principle:** Monitor continuously, compare technical claims, preserve evidence, and reopen novelty when necessary. A daily model feed alone cannot guarantee a non-duplicative Q1 paper.
