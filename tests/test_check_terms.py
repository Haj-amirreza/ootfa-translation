import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("translation_check", Path(__file__).resolve().parents[1] / "tools/check.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TermContextTests(unittest.TestCase):
    def test_large_shield_is_not_great_fairy(self):
        self.assertEqual(list(module.TERM_RE.finditer("سپری بزرگ و سنگین")), [])

    def test_old_fairy_name_remains_a_warning(self):
        self.assertEqual([m.group() for m in module.TERM_RE.finditer("از پری بزرگ بپرس")], ["پری بزرگ"])

    def test_currency_inflection_is_still_reported(self):
        self.assertEqual([m.group() for m in module.TERM_RE.finditer("نقاب ۱۰ روپیه‌ای")], ["روپیه"])

    def test_old_place_name_is_still_reported(self):
        self.assertEqual([m.group() for m in module.TERM_RE.finditer("به های‌رول برو")], ["های‌رول"])


if __name__ == "__main__":
    unittest.main()
