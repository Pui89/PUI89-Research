import unittest

from translation_integrity import validate_pair


class TranslationIntegrityTests(unittest.TestCase):
    def test_preserves_ids_numbers_units_and_code(self):
        source = "C01 uses 30 m range and `sha256` with https://example.org/data"
        target = "หัวข้อ C01 ใช้ระยะ 30 m และ `sha256` จาก https://example.org/data"
        self.assertEqual(validate_pair(source, target), [])

    def test_detects_changed_numeric_value(self):
        errors = validate_pair("Battery: 700 V", "แบตเตอรี่: 750 V")
        self.assertTrue(any("700" in error or "700 V" in error for error in errors))

    def test_detects_missing_stable_identifier(self):
        errors = validate_pair("Topic S01 requires OOD review", "หัวข้อนี้ต้องตรวจสอบ OOD")
        self.assertTrue(any("S01" in error for error in errors))

    def test_detects_missing_extra_protected_phrase(self):
        errors = validate_pair("Do not enable training", "เปิดการฝึก", ["Do not"])
        self.assertTrue(any("Do not" in error for error in errors))

    def test_rejects_empty_translation(self):
        self.assertTrue(validate_pair("Ground truth", " "))

    def test_allows_translation_without_protected_spans(self):
        self.assertEqual(validate_pair("Please review this sentence.", "โปรดตรวจสอบข้อความนี้"), [])


if __name__ == "__main__":
    unittest.main()
