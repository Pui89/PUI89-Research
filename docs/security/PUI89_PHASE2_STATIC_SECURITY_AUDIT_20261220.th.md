# รายงานตรวจสอบความปลอดภัย PUI89 ระยะที่ 2 — 20 ธันวาคม 2026

**สถานะ:** DOCUMENTED / STATIC REVIEW ONLY — ตรวจสอบซอร์สและ workflow เท่านั้น ไม่ได้รัน GitHub Actions, penetration test, secret-store inspection, branch-protection inspection, live asset scan หรือ production validation  
**ขอบเขต:** 11 repositories ของ PUI89 โดยตรวจ workflow inventory และเลือกอ่าน security, CodeQL, dependency review, Pages deployment และ media intake  
**เป้าหมาย:** เปลี่ยนมาตรการ post-patch persistence recovery ให้เป็นงาน hardening ที่ระบุหลักฐานและเจ้าของงานได้

## ผลสรุป

- พบ workflow files ใน repository trees รวม **112 ไฟล์** จาก 11 repositories
- ตรวจเนื้อหา source ของ workflow ที่เกี่ยวข้องกับ security, CodeQL, dependency review, Pages deployment และ media intake
- เตรียมแก้ไขจุดส่ง input จาก workflow เข้าสู่ shell ใน Research PR branch
- การตรวจครั้งนี้ไม่พบหลักฐานว่า PUI89 ใช้งาน FortiWeb เหตุการณ์ FortiWeb เป็นกรณีศึกษาเพื่อออกแบบมาตรการ ไม่ใช่ข้อกล่าวอ้างว่า PUI89 ถูกโจมตีหรือได้รับผลกระทบ

## Inventory ของ GitHub Actions

| Repository | จำนวน workflow files | ข้อสังเกต |
|---|---:|---|
| PUI89-Shared-AI-Core | 9 | มี repository security monitor และ shared-core checks |
| PUI89-Research | 1 | มีเฉพาะ manual internal media intake |
| Pui89.github.io | 23 | มี Pages build/deploy, security audit และ portfolio validation |
| Coconut-Harvest-AI | 27 | มี security, CodeQL, dependency และ product verification |
| PUI89-All-Terrain-Inspection-Robot | 29 | มี security, CodeQL, dependency review และ robot validation |
| AI-Home-Safety-Robot | 4 | มี read-only security audit |
| AI-Mobile-Assistant-Robot (AI NOMAD) | 9 | มี dependency, CodeQL, Gitleaks และ security checks |
| PUI89-AI-Global-SUV | 4 | มี read-only security audit |
| AI-Step-Through-Scooter | 5 | มี read-only security audit |
| PUI89-MOS | 1 | มี CPU-only tests; ยังไม่พบ dedicated security-audit workflow ใน tree |
| Pui89 umbrella | 0 | เป็น repository ด้าน governance/documentation; ไม่พบ Actions workflow |

จำนวนข้างต้นเป็นผลจาก repository tree เท่านั้น ไม่ใช่หลักฐานว่า workflow เปิดใช้งาน สำเร็จ หรือถูกบังคับเป็น branch protection

## ข้อสังเกตจาก source ที่ตรวจจริง

### 1. Research media-intake: ขอบเขต input ที่ส่งเข้า shell

workflow เดิมนำ dispatch inputs ไปแทรกในคำสั่ง shell โดยตรง แม้ Python จะตรวจชนิดตัวเลขและ hard cap แต่การตรวจเกิดหลัง shell parse คำสั่งแล้ว จึงเป็นขอบเขต command-injection ที่หลีกเลี่ยงได้

**การแก้ไขใน Draft PR #315:** ส่งค่าผ่าน step-level environment variables และใช้การอ้างอิงตัวแปรแบบ quoted ในคำสั่ง โดยคงการตรวจ integer และ hard caps ใน Python เป็นชั้นที่สอง การแก้ไขนี้ไม่ได้เปิดการดาวน์โหลด workflow ยังคงเป็น manual-only และโปรแกรมยังทำงานแบบ metadata-only เว้นแต่มี explicit download flag และ exact-asset approval ครบถ้วน

### 2. GitHub Actions ที่อ้างอิงด้วย mutable tags

workflow บางไฟล์ที่ตรวจพบใช้ tag เช่น `actions/checkout@v4`, `actions/setup-python@v5`, `actions/upload-artifact@v4`, `github/codeql-action/init@v4` และ `actions/dependency-review-action@v4` ขณะที่ security workflows บางส่วนใช้ full commit-SHA pin แล้ว

**ความเสี่ยง:** tag อาจชี้ไปยังโค้ดคนละชุดในอนาคต  
**แนวทางแก้:** ตรวจสอบ upstream release และ provenance แล้ว pin ด้วย full commit SHA ที่ยืนยันได้ ห้ามเดา SHA รายงานนี้ระบุเป็นรายการที่ต้องตรวจ ไม่ได้สรุปว่า tag ทุกตัวถูกโจมตีหรือเป็นอันตราย

### 3. CodeQL action versions

security workflows ของ Coconut, Sentinel และ NOMAD ใช้ immutable commit SHA แต่เป็น pin รุ่นเก่าจาก source ที่ตรวจพบ และมี Dependabot update PR ใน Coconut

**แนวทางแก้:** ตรวจ Dependabot PR และ release notes ของ CodeQL แล้วอัปเดต init และ analyze ให้เป็น SHA ที่เข้ากันได้ โดยตรวจสอบ upstream ก่อน

### 4. Least-privilege permissions

หลาย workflow กำหนด top-level `contents: read` และจำกัด job-level permission สำหรับ CodeQL SARIF upload ซึ่งเป็นแนวทางที่ดี ส่วน NOMAD dependency-review job ให้ `pull-requests: write` ควรตรวจว่าจำเป็นสำหรับการเขียน comment หรือไม่ หากไม่จำเป็นให้ลดสิทธิ์ Pages deployment workflow ให้ `pages: write` และ `id-token: write` เฉพาะ deploy job และใช้ `github-pages` environment แต่การตั้งค่า environment protection ยังตรวจไม่ได้

### 5. ข้อจำกัดของ security scanning

สคริปต์ standard-library audit ที่ตรวจพบสแกน tracked files และ credential patterns จำนวนจำกัด ตรวจชื่อไฟล์ที่ดูอ่อนไหว และตรวจ workflow บางเงื่อนไขพื้นฐาน แต่ไม่ได้ตรวจ Git history, GitHub Actions secret stores, organization secrets, ระบบภายนอก, malware, token formats ทุกชนิด หรือ runtime state ดังนั้นผล scan ที่สะอาดไม่ใช่หลักฐานว่าไม่มีการบุกรุก

### 6. Research media-intake rights gate

โค้ด intake ปฏิเสธกรณี provenance ไม่ครบ และต้องมี exact-asset PUI89 human review record ก่อนดาวน์โหลด การตรวจสิทธิ์และ provenance นี้ไม่ใช่ human annotation หรือการทำ ground-truth labeling ต้องแยกสองเรื่องนี้ออกจากกัน ปัจจุบัน workflow เรียกใช้ metadata-only mode เพราะไม่ได้ส่ง explicit `--download-approved` flag

## ทะเบียนงานแก้ไขตามลำดับความสำคัญ

| Priority | ขอบเขต | งานที่ต้องทำ | สถานะ |
|---|---|---|---|
| P0 | FortiWeb หากพบว่ามีใช้งานจริงในระบบ PUI89 | ทำ inventory รุ่นและการเปิด management; อัปเดต fixed release; เก็บ logs; ตรวจบัญชี admin/config; หมุนเวียน credentials/keys; ตรวจ downstream access | NOT APPLICABLE จนกว่า inventory จะพบ asset |
| P1 | Research media intake | ส่ง input ผ่าน environment variables; คง numeric bounds และ metadata-only default | IMPLEMENTED IN Draft PR #315; NOT TESTED |
| P1 | GitHub organization/repository administration | ตรวจ owners/admins, collaborators, GitHub Apps, OAuth, deploy keys, PATs, branch rules, environment protection, Actions settings และ secret scopes | NOT YET VERIFIED |
| P1 | Mutable action refs | ตรวจและ pin third-party actions ทุกตัวด้วย full SHA ที่ยืนยันได้ | PARTIAL: pin checkout ใน Draft PR #415 (Coconut) และ #295 (Sentinel); refs อื่นยัง REVIEW REQUIRED |
| P1 | CodeQL pins | ตรวจและอัปเดต CodeQL pins เก่าใน Coconut, Sentinel และ NOMAD เมื่อยืนยัน upstream SHA แล้ว | REVIEW REQUIRED |
| P1 | Secret exposure | รัน secret scan ที่ได้รับอนุญาตรวม Git history; หากพบ credential จริงต้อง revoke/rotate และตรวจ downstream | NOT RUN |
| P2 | Dependency health | ตรวจ Dependabot alerts/PRs และ lockfile coverage ของแต่ละ repository; สร้าง SBOM เมื่อทำได้ | NOT YET VERIFIED |
| P2 | Security workflow coverage | พิจารณาเพิ่ม read-only audit workflow ให้ MOS และตัดสินใจว่า umbrella repo ต้องมี CI หรือเป็น documentation-only | PROPOSED |
| P2 | Pages publishing | ตรวจ reviewers/branch restrictions ของ `github-pages` environment และจำกัด deploy permissions เฉพาะ deploy job | NOT YET VERIFIED |

## ความเกี่ยวข้องกับเหตุการณ์ FortiWeb

ประกาศ Fortinet FG-IR-26-280 ระบุรุ่น FortiWeb ที่ได้รับผลกระทบและรุ่นที่แก้ไขแล้ว รายงานจากหน่วยงานภาครัฐและบริษัทด้านความปลอดภัยเตือนว่าการอัปเกรดไม่ได้ลบบัญชีผู้ดูแลที่ผู้โจมตีสร้างไว้ก่อนแพตช์โดยอัตโนมัติ หาก environment ที่ PUI89 ดูแลมี FortiWeb ที่ได้รับผลกระทบ ต้องใช้ post-patch compromise recovery checklist ไม่ใช่ตรวจเพียง version upgrade

- 8.0.2–8.0.5 → fixed 8.0.6 หรือใหม่กว่าใน branch นั้น
- 7.6.5–7.6.9 → fixed 7.6.10 หรือใหม่กว่าใน branch นั้น
- 7.4.10–7.4.13 → fixed 7.4.14 หรือใหม่กว่าใน branch นั้น
- 7.2.12 → fixed 7.2.13 หรือใหม่กว่าใน branch นั้น

ต้องตรวจประกาศ vendor และ branch ของผลิตภัณฑ์ให้ตรงก่อนเปลี่ยน production

## หลักฐานและข้อจำกัด

- ตรวจ repository tree และ source ของ workflow ที่เลือก
- ไม่ได้ trigger GitHub Actions run
- ไม่ได้เข้าถึงหรือแสดงค่า credential, token หรือ secret
- ยังไม่ได้ตรวจ GitHub secret-store values, organization audit logs, branch-protection settings, environment reviewers และ Dependabot alert state
- ไม่มี FortiWeb asset inventory ที่ส่งมา หรือพบใน repository scope ที่ตรวจ
- ไม่อ้างว่า IMPLEMENTED, TESTED หรือ VALIDATED สำหรับมาตรการที่มีเพียงเอกสารหรือ static review

## References

- Fortinet PSIRT FG-IR-26-280: https://fortiguard.fortinet.com/psirt/FG-IR-26-280
- GovCERT Hong Kong (อัปเดต 18 ธ.ค. 2026): https://www.govcert.gov.hk/en/alerts_detail.php?id=2247
- Field Effect incident analysis: https://fieldeffect.com/blog/fortinet-vulnerability-enables-admin-access
- Thailand SEC cyber alert PDF: https://www.sec.or.th/TH/Documents/CyberResilience/cyber-alert-111269.pdf

**เกณฑ์ยอมรับ:** static source review ไม่ใช่ live security audit จะยกระดับสถานะ control ได้เมื่อมี configuration, logs, test output และ owner approval ที่เกี่ยวข้อง
