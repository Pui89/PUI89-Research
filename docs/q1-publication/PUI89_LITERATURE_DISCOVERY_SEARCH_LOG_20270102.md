# PUI89 — Literature Discovery and Source Verification Log
**Snapshot date:** 2027-01-02  
**Repository:** Pui89/PUI89-Research  
**Scope:** Exactly the 12 canonical topics in `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**Status:** Targeted discovery and bibliographic verification log — NOT a completed PRISMA systematic review, exhaustive patent landscape, novelty clearance, or Q1 journal-quartile audit.

## 1. Search and verification protocol

The current pass used topic-specific keyword searches for recent and foundational work, followed by source-level checks against publisher pages, DOI records, PubMed, IEEE Xplore, institutional repositories, and publisher-hosted full text where accessible. Searches targeted the exact research task, modality, ground truth, method, fault/uncertainty condition and physical-validation context.

The pass prioritized 2024–2027 papers where available, while retaining foundational studies when they define established prior art. Records were included in the companion DOI ledger when a title/author/venue/year/DOI record could be matched to a publisher, PubMed, institutional or recognized scholarly source. A source was marked full-text inspected only where the actual article body/PDF was accessible and examined; otherwise the record is metadata/abstract verified only.

**Important limitations:** This was a public-web discovery pass, not a direct exhaustive search of subscription databases such as Scopus or Web of Science. Exact database query histories, export files, duplicate counts, title/abstract screening decisions, full-text exclusion reasons, citation-snowballing counts and a PRISMA flow diagram have not yet been completed. Search-result counts are not retained as screening counts. Consequently, no claim of systematic-review completeness or novelty clearance is made.

## 2. Query log — exact discovery queries used

The following query strings were issued during the 2027-01-02 pass. They are reproduced verbatim to support repeatability.

### Cross-topic first-pass queries
1. `2024 2025 2026 identity-free occupancy estimation privacy preserving sensor occupancy detection linkability attack smart home DOI`
2. `2024 2025 2026 smart home multimodal sensor fault detection hazard detection degradation-aware fusion DOI`
3. `2024 2025 2026 luggage handling event reconstruction accelerometer impact tracking baggage handling event detection DOI`
4. `2024 2025 2026 portable battery thermal fault diagnosis workload conditioned thermal model fan degradation residual DOI`
5. `2024 2025 2026 rider view floodwater depth estimation motorcycle two-wheel road water hazard perception DOI`
6. `2024 2025 2026 motorcycle two-wheel stability anomaly detection roll yaw sensor fault diagnosis tire dynamics DOI`
7. `2024 2025 2026 quadruped terrain traversability uncertainty estimation contact dynamics false safe DOI`
8. `2024 2025 2026 autonomous vehicle asynchronous multimodal sensor fusion fault aware abstention risk estimation DOI`

### Coconut, orchard, mobility and baggage queries
9. `2024 2025 2026 smart luggage impact detection sensor baggage handling monitoring accelerometer luggage tracking peer reviewed DOI`
10. `2024 2025 2026 luggage tracking impact monitoring baggage handling sensor inertial time series DOI`
11. `2024 2025 2026 motorcycle roll angle estimation sensor fusion stability control fault diagnosis DOI`
12. `2024 2025 2026 two-wheeler motorcycle stability dynamics tire rider model roll yaw estimation IMU DOI`
13. `2024 2025 2026 rider view flood depth estimation camera road reference submerged vehicle wheel geometry DOI`
14. `2024 2025 2026 coconut 3D fruit localization occlusion RGB-D multi-view reconstruction harvesting DOI`
15. `2024 2025 2026 coconut maturity classification external appearance image occlusion lighting deep learning DOI`
16. `2024 2025 2026 robot vibration source separation terrain excitation actuator anomaly diagnosis quadruped DOI`

### Exact-title / DOI verification queries
17. `"Learning Policy-Dependent Traversability for Terrain-Aware Quadruped Navigation" DOI authors journal`
18. `"Luggage Handling-Event Reconstruction" baggage handling sensor IMU accelerometer smart luggage impact monitoring research`
19. `baggage handling monitoring shock logger accelerometer luggage impact tracking sensor research DOI`
20. `luggage tracking handling events accelerometer sensor baggage transport event classification paper DOI`
21. `"IoT-Based Hazard Detection Utilizing Degradation-Aware Learned Multimodal Fusion" authors DOI 10.3390/s26237472`
22. `"A two-stage privacy-preserving framework for occupancy and internal heat gain estimation in buildings using deep learning" authors 10.1016/j.enbuild.2026.117817`
23. `"Coconut Bunch Intelligence System: Image-Based Maturity Classification and Nut Count Prediction" authors DOI 10.1109/ICIPRoB69625.2026.11497814`
24. `"Lean angle estimation for single-track vehicles using inertial drift compensation" authors 10.1080/00423114.2026.2682933`
25. `"Privacy-preserving labeling-free occupancy counting sensor based on ToF camera and clustering" authors ETRI Journal 47 5 841 854 2025`
26. `10.1016/j.compag.2025.111221 fruit localization RGB-D occlusion Hu`

## 3. Source-level verification and appraisal register

The companion file `PUI89_12_TOPIC_LITERATURE_DOI_EVIDENCE_LEDGER_20270101.md` has been updated with the additional records below. The ledger states the exact verification depth and topic-specific relevance/boundary.

| Topic | Added or rechecked direct comparator | Verification depth in this pass | Novelty implication |
|---|---|---|---|
| C01 | Rajapaksha et al. (2026), coconut bunch maturity classification and nut counting, DOI 10.1109/ICIPRoB69625.2026.11497814 | IEEE publisher metadata/abstract | Four-class coconut imagery exists; C01 must defend its non-maturity ontology, not four-class classification. |
| C02 | Liu et al. (2025), occlusion-avoidance dual-view fruit localization, DOI 10.1016/j.compag.2025.110634 | Publisher metadata/abstract | Strong direct overlap with occlusion-aware orchard fruit localization. |
| H01 | Mah & Tzempelikos (2026), privacy-preserving occupancy and local DP, DOI 10.1016/j.enbuild.2026.117817; Jeong & Park (2025), ToF occupancy, DOI 10.4218/etrij.2025-0022 | Publisher metadata/abstract for first; accessible full text for second | Identity-free occupancy and privacy-aware sensing are established; formal privacy/linkability tests remain absent in H01. |
| H02 | Heng et al. (2026), degradation-aware multimodal hazard fusion, DOI 10.3390/s26237472 | PubMed/MDPI metadata and abstract | Physical degradation testing and embedded multimodal fusion are established; H02 remains synthetic-only. |
| N01 | Koenig et al. (2019), baggage equipment vibration monitoring, DOI 10.1108/JQME-03-2018-0014 | Publisher record/abstract | Baggage infrastructure vibration monitoring is established; N01 needs event-sequence and object-level distinction. |
| N02 | Naguib et al. (2025), integrated physics/DNN thermal fault detection, DOI 10.1038/s44172-025-00409-2 | Nature publisher full text and PubMed metadata | Very close thermal cooling-fault prior art; N02 remains proposed-only and novelty HOLD. |
| S01 | Yan et al. (2026), policy-dependent quadruped traversability, DOI 10.1109/TASE.2026.3696520 | IEEE publisher metadata/abstract | Direct collision with generic robot-/policy-conditioned traversability claims. |
| S02 | Existing Brooks (2005), Hoffmann et al. (2014), Pookkuttath et al. (2023) records re-examined in the manuscript | Bibliographic records and prior targeted appraisals | Vibration terrain classification and robot condition monitoring are established; source-separation novelty unproven. |
| V01 | Existing vehicle-as-flood-gauge and vehicle-image flood-depth records cross-checked against M01's 2026 full-text appraisal | Publisher metadata/abstract | Generic vehicle flood-depth inference is established; V01 lacks temporal trajectories. |
| V02 | Lu et al. (2026), multisensor fault-resilient driving, DOI 10.1109/JSYST.2026.3720665; Razm & Olawoyin (2027), asynchronous Bayesian fusion, DOI 10.1016/j.ress.2026.113375 | IEEE/Elsevier publisher metadata/abstract | Fault-resilient and asynchronous fusion are established; risk-specific selective abstention remains untested. |
| M01 | Chen et al. (2026), vehicle-image flood-depth retrieval, DOI 10.1016/j.ijdrr.2026.106541 | ScienceDirect full text inspected | Direct metric flood-depth image prior art; rider-view/two-wheel distinction remains untested. |
| M02 | Nogueira et al. (2026), single-track lean-angle estimation, DOI 10.1080/00423114.2026.2682933; IEEE TCST (2025), DOI 10.1109/TCST.2025.3570866 | Publisher metadata/abstract | Motorcycle roll/lean estimation is established; M02 needs distinct fault-aware instability evidence. |

## 4. Screening and exclusion accounting

A complete PRISMA count is **NOT AVAILABLE** for this discovery pass. The following fields must remain unreported until the full search is executed and logged:

- Total records retrieved by database.
- Duplicates removed.
- Titles/abstracts screened.
- Full texts assessed.
- Full-text exclusions with reasons.
- Final included studies per topic.
- Patent families and claims screened.

Do not infer these counts from web result pages or the number of references in a manuscript.

## 5. Next systematic-review gate

For each topic, run a separate reproducible search in the available scholarly indexes and publisher platforms; save the exact query, platform, date, filters, export and deduplication key. Complete title/abstract screening, full-text appraisal, backward/forward citation searching, relevant patent-family review and claim-level comparison. Only then produce a PRISMA flow diagram and a defensible G1 novelty decision.

**Portfolio decision:** All 12 topics retain novelty HOLD. This log improves traceability and prior-art awareness but does not advance any paper to evidence-complete, G6, Professor Review Ready or Submission-ready.
