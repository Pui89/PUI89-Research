# PUI89 12-Topic Performance Non-Regression Benchmark Protocol

**Version:** 1.0  
**Date:** 22 December 2026  
**Status:** DOCUMENTED / PROPOSED. Comparator code and unit tests are added; no topic model benchmark has been run by this protocol.

## 1. Objective

Prevent any resource optimization or technology integration from reducing required task quality. Compare a baseline and candidate for all twelve canonical research IDs using the same evaluation manifest, split manifest, evidence class and hardware profile.

This protocol complements the canonical registry and each topic's approved research protocol. It does not rename, expand, merge or transfer ground truth between topics. The six products and twelve research topics remain unchanged.

## 2. Hard acceptance policy

- **REJECT** if any declared task-quality metric regresses, or any applicable safety gate fails.
- **HOLD** if evidence is incomplete, evaluation data/splits/hardware are not comparable, metric definitions change, or no resource benefit is demonstrated.
- **PASS_POINT_ESTIMATE_NON_REGRESSION** only when every topic has complete comparable evidence, all declared quality metrics are no worse, every safety gate is PASS or consistently NOT_APPLICABLE, and at least one resource metric improves.
- Do not trade one topic's gain against another topic's regression. Every topic must pass independently.
- The comparator uses strict point-estimate comparisons (zero allowed degradation). It does not establish statistical non-inferiority. Scientific or release acceptance additionally requires repeated paired runs, uncertainty/confidence intervals, predeclared statistical analysis and independent review.

## 3. Paired-comparison controls

Baseline and candidate must use identical:
1. evaluation_manifest_sha256 — exact evaluation asset/record manifest;
2. split_manifest_sha256 — exact locked split manifest;
3. hardware_profile_id — same CPU/hardware profile for resource comparison;
4. evidence_class — both SYNTHETIC_ONLY or both PHYSICAL_MEASURED;
5. canonical topic IDs and metric names, directions and units.

A changed model, algorithm, precision, quantization or software implementation is allowed; a changed test set, split, hardware profile or metric definition invalidates the comparison. Record the candidate's software/model/checkpoint revision separately in the submitted report and experiment record.

## 4. Metric rules

Each topic must predeclare its own quality metrics in its existing topic protocol before inspecting candidate results. Do not invent or change metrics after seeing results.

Illustrative task-appropriate examples (not an approval to change canonical protocols):

| Topic | Candidate task-quality metrics to select from the approved protocol |
|---|---|
| C01 | Macro-F1, per-group recall, calibration/error rate |
| C02 | 3D centre/range error, geometric reconstruction error, valid localization coverage |
| S01 | Traversability classification quality, risk-coverage, calibration |
| S02 | Vibration-source macro-F1, anomaly recall, false-alarm rate |
| H01 | Occupancy count error, occupancy F1, privacy leakage checks |
| H02 | Hazard recall, false-negative rate, evidence/abstention quality |
| N01 | Handling-event macro-F1, event-boundary timing error |
| N02 | Cooling-degradation recall/F1, thermal prediction residual, control constraint violations |
| V01 | Water-depth error, road/water-hazard recall and calibration |
| V02 | Risk-estimation quality, calibration, fault-aware abstention and missed-risk rate |
| M01 | Flood-depth error, mobility-hazard recall and calibration |
| M02 | Instability recall, false-alarm rate, sensor-fault discrimination quality |

For every metric, encode direction as higher or lower and include a fixed unit. For example, F1 is higher-is-better; MAE, false-negative rate and false-alarm rate are lower-is-better. Safety-critical metrics must be included in quality_metrics; do not hide them in an average.

Resource metrics use lower-is-better: energy per task, peak RAM, peak CPU time, model/storage size, idle power, peak temperature, or measured BOM/mass where applicable. Only include metrics actually measured with a documented method. At least one resource metric must strictly improve across the portfolio; no claimed benefit may be estimated or inferred from model size alone.

## 5. Input JSON schema (logical contract)

Provide two JSON files, baseline and candidate, each shaped as follows:

~~~json
{
  "schema_version": "1.0",
  "evidence_class": "SYNTHETIC_ONLY",
  "evaluation_manifest_sha256": "<64-character SHA-256>",
  "split_manifest_sha256": "<64-character SHA-256>",
  "hardware_profile_id": "cpu-model-os-runtime-v1",
  "topics": {
    "C01": {
      "safety_gate": "NOT_APPLICABLE",
      "quality_metrics": {
        "macro_f1": {"value": 0.91, "direction": "higher", "unit": "score"}
      },
      "resource_metrics": {
        "energy_per_task": {"value": 2.4, "direction": "lower", "unit": "J/task"},
        "peak_ram": {"value": 180, "direction": "lower", "unit": "MB"}
      }
    }
  }
}
~~~

The example shows one topic only. A valid report must include exactly C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01 and M02. safety_gate must be PASS, NOT_APPLICABLE, HOLD or FAIL; HOLD/FAIL rejects acceptance. NOT_APPLICABLE must be justified in the topic's evidence record and remain consistent between paired reports.

## 6. Run locally (standard library only)

From repository root:

~~~bash
python -m unittest discover -s research_tools -p 'test_pui89_non_regression_benchmark.py' -v
python research_tools/pui89_non_regression_benchmark.py \
  --baseline reports/benchmarks/baseline_metrics.json \
  --candidate reports/benchmarks/candidate_metrics.json \
  --output reports/benchmarks/non_regression_report.json
~~~

Exit codes: 0 = point-estimate PASS; 1 = valid comparison but REJECT/HOLD; 2 = invalid or incomplete input. The tool never starts GitHub Actions, downloads data, trains a model, installs dependencies or transmits RF.

## 7. Synthetic-data and evidence boundaries

The comparator may first be exercised using clearly labelled synthetic protocol fixtures to verify its logic. Such fixtures test only the comparison software; they are not measurements of any PUI89 model or product. Existing synthetic dataset generators and classical baselines remain separate upstream tools. Their synthetic labels are not physical ground truth.

Maintain the project's no-human-annotation, no-manual-label-correction and no-AI-pseudo-label rules. Unsupported labels remain UNKNOWN. Keep synthetic and physical ground truth separate. Do not promote a synthetic-only PASS to real-world performance, safety, certification, novelty or Q1-readiness claims.

## 8. Required report and evidence

Retain:
- baseline and candidate JSON plus SHA-256 hashes;
- exact evaluation/split manifests and topic protocol revisions;
- source revision, model/checkpoint hash, runtime configuration and CPU/hardware profile;
- raw per-seed results, repeated paired runs and measurement method;
- regression list, resource improvements, failure cases and limitations;
- independent review and Founder decision.

The tool's PASS_POINT_ESTIMATE_NON_REGRESSION is a preliminary software gate only. Product release remains blocked until applicable safety, cybersecurity, reliability, privacy, physical/field and regulatory gates have been independently satisfied.

## 9. Current implementation status

- Comparator: IMPLEMENTED in research_tools/pui89_non_regression_benchmark.py.
- Unit-test cases: IMPLEMENTED in research_tools/test_pui89_non_regression_benchmark.py.
- Protocol: DOCUMENTED here.
- Unit tests executed: NOT YET VERIFIED in this remote GitHub-only implementation session.
- Twelve-topic baseline/candidate reports: NOT YET PROVIDED / NOT RUN.
- Product validation and safety certification: NOT PERFORMED.
