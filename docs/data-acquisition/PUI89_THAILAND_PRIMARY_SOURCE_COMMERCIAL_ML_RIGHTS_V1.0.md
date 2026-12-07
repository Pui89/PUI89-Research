# PUI89 Thailand Primary-Source Data & Commercial ML Rights Investigation v1.0

Status: DISCOVERY / RIGHTS-UNVERIFIED  
Scope: Department of Agriculture (DOA), Kasetsart University (KU), and Thai university repositories; all six PUI89 products.  
Policy: Commercial-use-only. No asset may enter training, fine-tuning, evaluation or deployment until rights and provenance are documented as PASS. China-origin or China-controlled sources, tools, infrastructure and suppliers are excluded.

## 1. Decision rule

Public access, a downloadable PDF, an open thesis, or a researcher's informal permission does not prove commercial ML rights. For every asset, establish:
1. Original creator/camera operator and chain of custody.
2. Copyright owner and data controller.
3. Project, employment, grant and collaboration terms governing IP/data.
4. Explicit permission for commercial AI training, fine-tuning, evaluation, derived datasets, deployment, redistribution and sublicensing as applicable.
5. Property/participant releases, privacy basis, third-party content restrictions.
6. Data origin, ownership/control, hosting, processing and supplier screening under PUI89's China-exclusion policy.

A PI, corresponding author, repository administrator, department head or funder is a contact lead, not automatically the authorized licensor.

## 2. Primary discovery portals

| Portal | What it offers | Investigation use | Rights caution |
|---|---|---|---|
| [DOA Research Repository](https://doa.go.th/research/) | Full research reports, progress and achievement reports | Find DOA project records and report PDFs | Access is not a commercial ML licence |
| [DOA research detail system](https://info.doa.go.th/research/) | Project details, researchers, years and downloadable reports | Resolve project IDs and named researchers | Confirm ownership and delegated authority with DOA |
| [KU Knowledge Repository](https://kukr.lib.ku.ac.th/kukr/Search) | KU works, digital files, theses, multimedia and datasets | Search full-text and asset records | Check item-level licence and third-party content |
| [KU Agriculture repository](https://kukr.lib.ku.ac.th/BKN_AGRI/Index) | Agriculture collection, including multimedia and dataset categories | Priority agricultural search surface | Collection access does not establish file rights |
| [KU Research Data Repository](https://kukr.lib.ku.ac.th/dataset/) | Research-data discovery and upstream catalogues | Find datasets and originating owners | KU states use is subject to data-owner authorization |
| [KUforest](https://research.ku.ac.th/forest/) | Projects, investigators, outputs and funders | Identify PI, collaborators and related outputs | Names are leads, not licensing authority |
| [TNRR](https://tnrr.nriis.go.th/) | Thai research projects, outputs, researchers and theses | Cross-institution project discovery | Trace each item to its originating institution |
| [Thai Digital Collections](https://discoverytool.thailis.or.th/) | Full text from 100+ Thai academic libraries | Search theses and reports nationally | Full-text access is not ML permission |
| [Thai repository directory](https://snc.lib.su.ac.th/sncfaq/) | Directory of university repositories | Expand search to Chula, CMU, PSU, MJU, SUT, TU and others | Verify rights at source institution |

## 3. Project-level candidate register

These are public project leads, not verified datasets and not permissions. Original image/video availability must be confirmed directly.

### PUI89-01 Coconut Harvest AI

| Candidate | Publicly identified lead | Original material to request | Status |
|---|---|---|---|
| DOA, “Coconut for sustainable agricultural and industrial value addition” (2022, record 2359) | Researcher listed: Thipaya Kraithong; report covers germplasm, varieties, orchard trials and production | Original orchard/fruit images, four-stage maturity images, trial videos, plot metadata, capture logs and expert labels | Project found; media unconfirmed; rights unverified |
| DOA, “Quality measurement and automatic machinery for agricultural produce” (2022, record 2361) | Researcher listed: Sanong Amruek; report describes image-processing prototypes for aromatic coconut quality | Raw RGB images/video, camera setup, sample IDs, calibration, labels, annotations and prototype test footage | Project found; media unconfirmed; rights unverified |
| KU, Thai coconut genetic-resource conservation in field plantations (2019) | KUforest lists project leader Assoc. Prof. Dr. Siwaret Arreekij; co-investigators Dr. Ratree Boonruangrod and Assoc. Prof. Dr. Krisana Krisanapook; ARDA funding listed | Germplasm orchard, fruit/canopy photographs, phenotyping and location/time metadata | Project found; media unconfirmed; rights unverified |
| KU, coconut bunch transportation innovation for orchard collection (2022) | KUforest lists project leader Asst. Prof. Dr. Piyapong Sriwongrach; collaborators Assoc. Prof. Dr. Supakit Saisunthorn and Asst. Prof. Dr. Anusorn Chueasamakorn; PMUC funding listed | Orchard video, bunch/fruit images, transport footage, prototype media and field tests | Project found; media unconfirmed; rights unverified |
| KU, aromatic coconut genomics / fruit-trait projects (2015, 2022–2023) | KUforest lists Dr. Siwaret Arreekij and collaborators | Fruit phenotyping images and linked field records; separate lab molecular files from visual data | Project found; media unconfirmed; rights unverified |

PUI89 data needs: Young Green / Mature Green / Yellow / Brown; fruit-instance detection; bunch counting; 3D localisation; canopy/occlusion; operator-view footage. Colour alone is not maturity ground truth; maturity and harvest readiness require separate expert labels.

### PUI89-02 Sentinel quadruped inspection robot

| Candidate | Publicly identified lead | Original material to request | Status |
|---|---|---|---|
| KU, autonomous mobile robot for smart agriculture (budget years 2021–2022) | KUforest lists Asst. Prof. Panya Lao-anantana as PI | RGB/RGB-D/LiDAR, ROS bags, point clouds, traversability labels, terrain/slip logs and test videos | Project found; media unconfirmed; rights unverified |
| KU, autonomous mobile robot (2013) | KUforest lists Asst. Prof. Dr. Hataithep Wongsuwan as PI | Navigation camera footage, sensor logs, maps, obstacle labels and experiments | Project found; media unconfirmed; rights unverified |
| KU publication, “Point Cloud Based Guidance for Autonomous Mobile Robot in Sugarcane Plantation” | KUforest lists S. Rodsai, A. Iamrurksiri, Assoc. Prof. Dr. Chowarit Mitsantisuk and A. Takahashi | Sugarcane point clouds, RGB, pose/trajectory, vegetation/terrain annotations and field video | Publication found; source data unconfirmed; rights unverified |

Use: terrain/obstacle perception, uneven-ground traversability, vegetation, wet/loose terrain, slip and recovery cues. Wheeled agricultural robotics is adjacent data, not quadruped validation.

### PUI89-03 AI HOME indoor assistant

| Candidate | Publicly identified lead | Original material to request | Status |
|---|---|---|---|
| KU publication, “ROS based Autonomous Mobile Robot Navigation using 2D LiDAR and RGB-D Camera” | KUforest lists S. Gatesichapakorn, J. Takamatsu and Assoc. Prof. Dr. Miti Ruchanurucks | RGB-D sequences, 2D LiDAR, ROS bags, maps, pose/odometry, corridor/door/obstacle labels and privacy records | Publication found; source data unconfirmed; rights unverified |
| KU publication, “ROS Based mobile robot pose planning for a good view onboard camera using costmap” | KUforest lists Sukkpranhachai Gatesichapakorn, Assoc. Prof. Dr. Miti Ruchanurucks, Pished Bunnun and Tsuyoshi Isshiki | Camera streams, costmaps, navigation logs and indoor test recordings | Publication found; source data unconfirmed; rights unverified |
| KU Agriculture / Science repository multimedia and dataset collections | Collection-level search surface | Indoor geometry, depth sequences and non-identifying obstacle data | Portal found; item-level search required |

Use: identity-free lobby/corridor/door/elevator/obstacle perception and human-aware navigation. Identifiable people require valid consent or another lawful basis plus commercial ML permission. Blurring does not create copyright or training rights.

### PUI89-04 AI NOMAD compact four-wheel assistant

| Candidate | Publicly identified lead | Original material to request | Status |
|---|---|---|---|
| KU mobile-robot and ROS navigation projects/publications (2010–2015 onward) | Leads include Dr. Hataithep Wongsuwan and Assoc. Prof. Dr. Miti Ruchanurucks | Four-wheel platform footage, wheel odometry, RGB-D/LiDAR, indoor/outdoor routes, ramps, thresholds, curb transitions and wheel-slip logs | Adjacent projects found; NOMAD-matching data unconfirmed |
| KU autonomous mobile robot for smart agriculture (2021–2022) | Asst. Prof. Panya Lao-anantana | Outdoor paths and sensor logs for mobility perception | Project found; data/rights unverified |

Use: free-space, obstacle and traversability perception; ramps/thresholds/rough floors; wheel-terrain interaction and mobility-failure prediction. Similar robot form does not imply reusable rights.

### PUI89-05 AI Global SUV

| Candidate | Publicly identified lead | Original material to request | Status |
|---|---|---|---|
| KU, laser ranging for autonomous vehicle control in agricultural areas (2014) | KUforest lists Asst. Prof. Dr. Pawin Thanapatranon; collaborators Asst. Prof. Supachai Kunmutiwat and Assoc. Prof. Dr. Sirinat Noipithak | Outdoor vehicle camera/LiDAR, range measurements, terrain/obstacle labels and calibration | Project found; media unconfirmed; rights unverified |
| KU mobile robot / 2D LiDAR / RGB-D navigation research | KUforest lists Dr. Miti Ruchanurucks and collaborators | Raw sensor sequences and route-adjacent recordings, if any | Adjacent research found; road data unconfirmed |
| TDC / TNRR university repositories | Cross-university search portals | Thai road, flood, pothole, rain/night visibility and vehicle-mounted camera projects | Portals found; project-level search required |

Use: road hazards, flood/water scenes, road-edge/obstacle perception, temporal world modelling and advisory risk. Agricultural robot data is not road-vehicle validation. Dedicated road/fleet research must be found.

### PUI89-06 AI Step-Through Scooter

| Candidate | Publicly identified lead | Original material to request | Status |
|---|---|---|---|
| KU laser-ranging for autonomous vehicles in agricultural areas (2014) | Asst. Prof. Dr. Pawin Thanapatranon and collaborators | Vehicle-mounted camera/range data, rough ground and obstacle scenes | Adjacent project found; motorcycle data unconfirmed |
| TDC / TNRR / university transport-safety repositories | Thai university repositories | Motorcycle POV, rain/wet-road/flood video, road-surface/hazard labels and IMU/GPS where consented | Portals found; source projects unverified |
| DOA machinery/field-operation reports | DOA repository | Only genuinely two-wheel/road mobility scenes; do not assume agricultural machinery equals scooter data | Search surface found; scooter media unconfirmed |

Use: rider-view flood/water-depth perception, wet-road hazards and two-wheeler temporal dynamics. Prioritize road-safety institutes, transport departments and consented motorcycle fleets.

## 4. Who may authorize commercial ML?

| Right | Party to identify | Required evidence |
|---|---|---|
| Original photo/video | Photographer, videographer, employer, commissioning party or assignee | Copyright assignment, employment/commission terms or licence proving authority |
| Research dataset and annotations | Institution and/or creator under employment, grant and project agreements | Project contract, institutional IP policy, data management plan and creator declarations |
| DOA project media | DOA legal/IP or delegated authority, relevant research centre; PI as custodian/contact | Written ownership and delegated-authority confirmation; government/funder terms |
| KU project media | KU Research/Innovation/IP or legal office, relevant faculty/department; PI as technical contact | KU IP policy, project/funder agreement and licence signed by authorized representative |
| Funded outputs | Funder only if grant terms give ownership, joint rights, approval or licensing authority | Grant agreement and IP/data clauses; do not assume funder owns every output |
| Farm/building/road capture | Property owner/operator, data controller and identifiable participants | Site permission, releases/consent and applicable privacy documentation |
| Third-party images in reports/theses | Original photographer, publisher, stock provider or other rights holder | Separate licence or replace the asset |

Contact order: (1) PI/data custodian to locate originals and provenance; (2) institutional research/IP/legal office to confirm ownership and licensing authority; (3) funder/partner if contract requires; (4) photographer, property owner and participants for separate rights. PI email permission alone is insufficient until authority is verified.

## 5. Targeted request package (not a mass email campaign)

For each selected project, request:
- Project title, grant/contract number, period, PI and host institution.
- Confirmation that original image/video/sensor files exist, not just figures embedded in a PDF.
- File inventory and a small controlled/watermarked sample for inspection only (not training).
- Capture date/site/device, creator/operator, geographic origin and chain of custody.
- Labels, annotation guide, metadata, calibration, splits and limitations.
- Copyright owner, data controller, funder, partners and relevant contract/IP clauses.
- Written permission explicitly covering commercial ML training, fine-tuning, evaluation, derived datasets, model deployment and any necessary redistribution/sublicensing.
- Participant/property releases and third-party exclusions.
- Delivery/security/retention terms and any price. No purchase without separate PUI89 approval.

## 6. PUI89 asset approval workflow

DISCOVERED → PROJECT IDENTIFIED → ORIGINAL FILES LOCATED → CREATOR/OWNER TRACED → AUTHORITY VERIFIED → RIGHTS REVIEW → PRIVACY/CONSENT REVIEW → CHINA-ORIGIN & CONTROL SCREEN → APPROVED → INGESTED → ANNOTATED → VALIDATED

Any unclear or failed gate becomes HOLD or REJECT. Required metadata:
- asset_id, product_id, research_topic_id, project_title, project_id, institution, PI_contact_role
- source_url, original_file_uri, sha256, file_type, capture_date, capture_location_country
- creator, copyright_owner, data_controller, funder, contract_reference, repository_item_id
- licence_name/version/evidence_uri; commercial_training, fine_tuning, evaluation, derived_dataset, deployment, redistribution, sublicensing
- people_release, property_release, third_party_content, PDPA_review
- origin_country, ownership_control_screen, hosting_and_processing_country, supplier_screen
- rights_status, reviewer, review_date, restrictions, approval_document_uri

Allowed status values: DISCOVERED, HOLD, REJECTED, RIGHTS_REVIEW, APPROVED, INGESTED, ANNOTATED, VALIDATED. Only APPROVED assets may enter ML workflows.

## 7. Initial findings

- DOA exposes a large research-report catalogue. The coconut programme and image-processing quality-machine project are the strongest initial leads, but neither public page proves that original media exist or can be commercially licensed.
- KU repositories expose multimedia and dataset categories; KUforest identifies coconut and robotics project leaders, collaborators and funders. These records enable precise inquiries but do not prove dataset existence or ownership.
- KU's research-data discovery page explicitly makes use subject to the data owner's permission.
- TNRR and TDC are discovery layers; licensing must be confirmed with the originating institution.
- Public evidence is strongest for Coconut Harvest, followed by adjacent mobile-robot/indoor-navigation research for Sentinel, HOME and NOMAD. SUV and Scooter need dedicated Thai road/motorcycle/flood project searches.
- No candidate is APPROVED. No original image/video archive has been verified as received.

## 8. Source register

1. DOA repository: https://doa.go.th/research/
2. DOA coconut record 2359: https://info.doa.go.th/research/?act=view_detail&id=2359
3. DOA quality-machine record 2361: https://info.doa.go.th/research/?act=view_detail&id=2361
4. DOA 2022 research PDF (includes strawberry-harvesting robot subproject): https://info.doa.go.th/research/pdf/2565/38_2565.pdf
5. KUforest coconut search: https://research.ku.ac.th/forest/Search.aspx?keyword=coconut
6. KUforest mobile-robot search: https://research.ku.ac.th/forest/Search.aspx?keyword=mobile-robot
7. KU smart-agriculture robot project: https://research.ku.ac.th/forest/Project.aspx?BudgetYear=2021&ProjectNumber=2030226000
8. KUforest autonomous-vehicle search: https://research.ku.ac.th/forest/Search.aspx?keyword=Autonomous%20vehicles
9. KU KUKR: https://kukr.lib.ku.ac.th/kukr/Search
10. KU Agriculture repository: https://kukr.lib.ku.ac.th/BKN_AGRI/Index
11. KU data repository: https://kukr.lib.ku.ac.th/dataset/
12. TNRR: https://tnrr.nriis.go.th/
13. TDC: https://discoverytool.thailis.or.th/
14. Thai repository directory: https://snc.lib.su.ac.th/sncfaq/

## 9. Safeguards and non-goals

- This is a discovery/rights register, not evidence that any institution endorses PUI89 or is a partner.
- No authenticated scraping, access-control bypass, bulk restricted downloads or mass outreach.
- No government assets, official work time/equipment, non-public records or privileged access without formal authorization and conflict-of-interest review.
- Never train on figures embedded in a public thesis/report solely because the PDF is accessible.
- No purchase, subscription, paid API or data order is authorized.
- No China-origin/China-controlled data, models, tools, cloud, storage, hardware or suppliers.
- This document does not claim model training, benchmark performance, field testing, partnership or commercial-use approval.

Next gate: start with DOA coconut record 2359 or 2361; request the report and original-file inventory, then verify the DOA licensing authority before any asset transfer.
