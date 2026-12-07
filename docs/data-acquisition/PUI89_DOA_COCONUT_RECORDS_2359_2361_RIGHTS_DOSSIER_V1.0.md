# DOA Coconut Research Records 2359 and 2361 — Primary-Source and Commercial ML Rights Dossier
**Version:** 1.0 | **Reviewed:** 2026-12-08 | **Decision:** HOLD — no commercial ML permission verified

## Executive finding

Two relevant Department of Agriculture (DOA) research records have been confirmed, and the official outcome reports are discoverable from the DOA research archive. Record 2361 contains a particularly relevant coconut-quality imaging workflow and reports a 2,000-fruit evaluation. These are **research leads, not cleared datasets**. The public reports do not establish that original image/video files are downloadable, that PUI89 can obtain them, or that DOA/funder/individual researchers have granted commercial ML rights.

No files were ingested, copied into PUI89, used for training, or redistributed. No outreach was sent.

## 1. Confirmed project records

### DOA record 2359 — Coconut for sustainable agricultural and industrial value addition
- Official record: https://info.doa.go.th/research/?act=view_detail&id=2359
- Year: 2565 (2022); record type: research outcome report.
- Named researcher on the public record: Thipaya Kraithong (ทิพยา ไกรทอง).
- Scope: coconut variety improvement, germplasm conservation, production technologies, biotechnology, and automated machinery for industrial post-harvest processing. The abstract describes 11 subprojects.
- Relevance to PUI89: potentially useful for agronomic context, cultivar and orchard metadata, and post-harvest engineering. The record does not, by itself, confirm a four-stage maturity image dataset, orchard RGB video, fruit-instance annotations, or 3D geometry.
- Report link exposed by the archive: https://info.doa.go.th/research/pdf/2565/40_2565.pdf
- Access note: the archive's report link was identified, but the PDF endpoint was not readable in the current verification pass. Do not infer that the report contains an exportable raw media archive.

### DOA record 2361 — Quality measurement and automatic machinery for agricultural produce
- Official record: https://info.doa.go.th/research/?act=view_detail&id=2361
- Year: 2565 (2022); record type: research outcome report.
- Named project lead: Sanong Amaroek (สนอง อมฤกษ์).
- Public report PDF: https://info.doa.go.th/research/pdf/2565/42_2565.pdf
- The report describes an RGB imaging system capturing the coconut stem-end area under controlled lighting, including an imaging enclosure/tunnel and image-analysis software.
- It describes testing aromatic green-shell coconuts in four internal flesh-thickness categories (one layer, one-and-a-half layers, two layers, and two-and-a-half layers or more), with three test rounds and 2,000 fruits. Samples were also evaluated by cutting open the fruit, tasting, and measuring water sweetness and flesh thickness.
- Important distinction: these are post-harvest internal-quality/flesh-thickness categories, **not automatically equivalent** to PUI89's orchard-facing Young Green / Mature Green / Yellow / Brown maturity labels.
- The archive abstract also reports preliminary prototypes using specific gravity, image processing, and acoustic analysis. The report is a research outcome, not a data licence.
- Report evidence indicates an imaging experiment and sample evaluation, but does not prove that original image files, videos, annotations, metadata, or consent/rights records are publicly downloadable.

## 2. What is and is not verified

| Item | Record 2359 | Record 2361 |
|---|---|---|
| Official project record | CONFIRMED | CONFIRMED |
| Named lead on archive record | Thipaya Kraithong | Sanong Amaroek |
| Public report URL | Identified; PDF endpoint not verified in this pass | Opened and text inspected |
| Coconut image acquisition described | Not confirmed from accessible record | CONFIRMED: RGB stem-end imaging under controlled lighting |
| Approximate sample scale | Not established from accessible record | CONFIRMED: 2,000 fruits, three rounds |
| Original raw images/videos downloadable | NOT CONFIRMED | NOT CONFIRMED |
| Original annotations/metadata available | NOT CONFIRMED | NOT CONFIRMED |
| Commercial ML training/fine-tuning/evaluation/deployment rights | NOT CONFIRMED | NOT CONFIRMED |
| Rights holder / authorised licensor identified | NOT CONFIRMED | NOT CONFIRMED |
| PUI89 use decision | HOLD | HOLD |

## 3. Exact asset request to route through the authorised institution

For record 2361, request an inventory before requesting transfer:
1. Original RGB images captured at the coconut stem end, including all 2,000 samples if retained.
2. Any original video, burst sequence, or intermediate image files.
3. Image-to-sample identifiers and the three-round acquisition log.
4. Fruit-level labels and measurements: internal flesh-thickness class, water sweetness, cut-open inspection, specific-gravity result, and any relevant harvest/collection metadata.
5. Camera, lens, resolution, lighting, enclosure, calibration, and capture-protocol metadata.
6. Annotation files, spreadsheets, database exports, code, and documentation used in the analysis.
7. Retention location, file formats, file counts, checksums, and whether any files are held by the Engineering Research Institute, Horticultural Research Institute, a research station, or a collaborating grower.
8. Rights and consent records: photographer/creator, employer, project/funder agreement, ownership/assignment, third-party rights, grower/property permission, and any restrictions.

For record 2359, request the subproject-level deliverables and inventory separately; do not assume that the programme lead personally controls all subproject assets.

## 4. Authorised rights route — do not treat a researcher as the licensor

The DOA archive identifies the research leads, but does not identify a commercial ML licensor. The DOA's official TRIUP information explains that project completion, disclosure of research results, ownership requests, the recipient institution, and funder approval can affect ownership of research and innovation outputs. Therefore, the PI, author, archive administrator, or laboratory must not be presumed to have unilateral licensing authority.

Official DOA TRIUP process information:
https://www.doa.go.th/plan/?p=18522

Recommended routing sequence:
1. Ask DOA's research-utilisation coordination group to identify the responsible project owner and the office/delegate authorised to decide IP and data licensing.
2. Ask for the grant/funder agreement and any ownership/assignment decision covering the specific images, videos, annotations, software and metadata.
3. Obtain written confirmation from the legally authorised rights holder/delegate that PUI89 may use the named assets for commercial AI/ML training, validation, fine-tuning, derivative models, product deployment and any intended redistribution/sublicensing.
4. Obtain separate permissions for photographer/creator, grower/property, people appearing in media, and any third-party components where applicable.
5. Complete privacy, provenance, retention, security, origin/control and hosting/processing-location review before transfer.

A public report or a reply from a researcher is not sufficient unless that person is the documented authorised licensor or has delegated authority.

## 5. Official DOA routing contacts found

The DOA FY2026 research-utilisation manual lists:
- Group: Research Utilisation Analysis Group, Planning and Technical Division, Department of Agriculture.
- Telephone: 02 579 1306.
- Email: apr.doa@gmail.com.
- The manual lists the responsible group and current coordination personnel in its contact section.

Source: https://doa.go.th/plan/wp-content/uploads/2025/11/คู่มือ-Agri-Map-ปี69_กวป.pdf (contact section, printed page 76).

DOA Research Information and Budget System contact page also lists the research system group at Planning and Technical Division, telephone 0 2561 4671:
https://doa-ribs.doa.go.th/loginID

These are **routing contacts**, not a verified IP licensing office. Ask them to identify the legally authorised decision-maker for records 2359 and 2361. No email or phone call has been made.

## 6. PUI89 use decision and product fit

### Coconut Harvest AI / P01
- Record 2361 is a strong technical lead for post-harvest coconut image analysis and quality labels.
- It is not a substitute for orchard images of whole fruit/bunches, four-stage maturity, long-range views, multi-fruit detection, or 3D harvest-target localisation.
- The report's internal flesh-thickness categories must not be relabelled as the PUI89 maturity classes without agronomic evidence and expert review.
- PUI89 status remains: candidate source only; rights HOLD; no data ingested.

### Other products
These two records do not establish relevant datasets for Sentinel, AI HOME, NOMAD, Global SUV, or Scooter. Do not broaden their relevance without a separate source and rights review.

## 7. Rights decision checklist

A candidate can become PASS only when the file-level inventory and the following are documented:
- Named legal owner/rightsholder and evidence of authority to license.
- Exact licence or signed permission, with version/date and signatory authority.
- Commercial AI/ML training, fine-tuning, validation, evaluation and deployment expressly allowed.
- Rights to create and use derived annotations, embeddings, trained weights and models.
- Redistribution, sublicensing, hosting and customer-product use terms understood.
- Copyright, database rights, confidentiality, personal data, consent, grower/property and third-party rights cleared.
- Provenance, country of origin, beneficial ownership/control, storage and processing locations pass PUI89's restrictions.
- Retention, deletion, security, audit and incident obligations documented.

**Current decision: HOLD.** No data use, transfer, ingestion, model training, or public claim of a cleared dataset is authorised by this dossier.
