# บันทึกการตรวจสอบ P0 แบบออฟไลน์ — 2026-12-17

**ขอบเขต:** ตรวจสอบ repository แบบอ่านอย่างเดียว และทดลองเริ่มทดสอบโดยไม่เสียค่าใช้จ่าย  
**Commit ฐานที่ตรวจสอบ:** `9d80ade098127f82f7a017ec9b3944618d473d66` (`main`)  
**Branch:** `feat/p0-offline-verification-evidence-20261217`  
**ข้อกำหนด:** ไม่เรียก GitHub Actions ไม่ดาวน์โหลด dataset ไม่ฝึกโมเดล ไม่ใช้บริการแบบชำระเงิน ไม่ merge และไม่ deploy

## 1. ข้อเท็จจริงที่ตรวจสอบได้

| รายการ | หลักฐานที่พบ | ผล |
|---|---|---|
| main branch | `main` ชี้ไปยัง merge commit ของ PR #158 | VERIFIED |
| การตั้งค่าทดสอบ | `pyproject.toml` กำหนด pytest, `pythonpath = ["src"]`, `testpaths = ["tests"]` | VERIFIED |
| รายการ test | พบไฟล์ทดสอบ Python 21 โมดูลใน `tests/` บน `main` | ตรวจนับแล้ว แต่ยังไม่รัน |
| C01 image colourimetry บน main | ไม่พบ `research_tools/coconut_colorimetry.py` | ยังไม่มีบน main |
| ไฟล์ทดสอบ C01 บน main | ไม่พบ `test_coconut_colorimetry.py` และ `test_counterfactual_metamorphic.py` บน main | ยังไม่มีบน main |
| ข้อเสนอ implementation C01 | PR #134 มีโค้ด colourimetry, counterfactual และไฟล์ทดสอบ 2 ไฟล์ โดย PR ยังเปิดอยู่ | OPEN PR; ยังไม่รวมเข้า main |
| สถานะ checks ของ PR #134 | GitHub ส่งกลับ check-runs = 0 และ commit status เป็น pending โดยไม่มี status | ไม่มีหลักฐาน automated checks |
| checks ของ main merge commit | GitHub ส่งกลับ check-runs = 0 และ commit status เป็น pending โดยไม่มี status | ไม่มีหลักฐาน automated checks |

## 2. ผลการพยายามรันและข้อจำกัด

ได้ทดลอง shallow clone repository เพื่อรันทดสอบในเครื่องโดยไม่ใช้ Actions แต่สภาพแวดล้อมนี้ไม่สามารถ resolve DNS ของ `github.com` ได้ จึง clone ไม่สำเร็จก่อนดาวน์โหลดหรือรันโค้ดใด ๆ

ดังนั้น:

- ยังไม่ได้รัน pytest หรือ unittest ในสภาพแวดล้อมนี้
- ไม่อ้างผล PASS/FAIL ของ test suite บน `main`
- ผลทดสอบ synthetic fixture 9 tests ที่ระบุในคำอธิบาย PR #134 เป็นเพียงผลที่ PR รายงานไว้ ยังไม่ได้ทำซ้ำโดยอิสระในการตรวจสอบครั้งนี้
- การอ่าน source code จาก GitHub ไม่เท่ากับการรันทดสอบจริง

## 3. เงื่อนไขการรวม C01

PR #134 มีไฟล์:
- `research_tools/coconut_colorimetry.py`
- `research_tools/counterfactual_metamorphic.py`
- `research_tools/test_coconut_colorimetry.py`
- `research_tools/test_counterfactual_metamorphic.py`

ไฟล์เหล่านี้ยังไม่อยู่บน `main` ณ commit ฐานที่ตรวจสอบ ห้ามเปลี่ยนสถานะ C01 image-colourimetry เป็น integrated หรือ tested on main จนกว่าจะตรวจสอบ PR และรันทดสอบจาก commit ที่รวมจริงแล้ว

คำอธิบาย PR #134 รายงานว่า local synthetic-fixture unit tests ผ่าน 9 tests ให้เก็บเป็นเพียง reported evidence เท่านั้น ไม่ใช่หลักฐานด้านภาพจริง ความแม่นยำของการสอบเทียบสี การใช้งานทั่วไปในสวน ความสุกทางชีวภาพ ความพร้อมเก็บเกี่ยว หรือโมเดลที่ผ่าน validation

## 4. คำสั่งทดสอบที่ปลอดภัย (รันในเครื่อง ไม่ใช้ Actions)

เมื่อมี clean checkout ของ branch/commit ที่อนุมัติแล้ว ให้รัน:

```bash
python -m pip install -e .
python -m pytest -q
```

สำหรับ C01 research-tools หลัง PR #134 ถูกรวมแล้วหรือ checkout branch นั้นโดยตรง:

```bash
cd research_tools
python -m unittest test_coconut_colorimetry.py test_counterfactual_metamorphic.py
```

ให้บันทึก commit SHA, Python version, dependency versions, คำสั่ง, exit code, จำนวน tests และ error output ทั้งหมด ห้ามติดตั้ง optional dependencies หรือดึง dataset โดยไม่ผ่านการตรวจสอบและอนุมัติแยกต่างหาก หากยังไม่มี network ให้ใช้ local checkout ที่มีอยู่และบันทึก commit SHA ให้ชัดเจน

## 5. สถานะที่บันทึกนี้อนุญาตให้อัปเดต

- การตั้งค่า repository และรายการ test: **VERIFIED / INVENTORIED**
- การรัน test บน main ปัจจุบัน: **NOT YET VERIFIED**
- C01 colourimetry และ counterfactual บน main ปัจจุบัน: **NOT PRESENT**
- โค้ด PR #134: **OPEN / AWAITING RECONCILIATION**
- สิทธิ์ข้อมูลจริง การทดลองจริง การฝึกโมเดล และ physical validation: **คงสถานะเดิม / HOLD ตามเงื่อนไข**

บันทึกนี้เป็นผลตรวจสอบและการทดลองรันที่ติดข้อจำกัดเครือข่าย ไม่ได้แก้ source code ไม่ได้ merge PR และไม่ได้อนุมัติให้เริ่ม training ขั้นต่อไป
