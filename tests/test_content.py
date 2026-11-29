"""Tests for the skill-specific content check in scripts/validate.py."""

import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

import test_validate as tv

validate = tv.validate
SKILL = validate.SKILL


class ContentTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        for rel in tv.tracked_files():
            if (tv.ROOT / rel).is_file():
                (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(tv.ROOT / rel, self.root / rel)

    def tearDown(self):
        self._tmp.cleanup()

    def edit(self, rel, old, new):
        path = self.root / rel
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text, f"fixture text not found in {rel}")
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def errors(self, check):
        with contextlib.redirect_stdout(io.StringIO()):
            return check(self.root)

    def assertReports(self, check, fragment):
        errors = self.errors(check)
        self.assertTrue(any(fragment in e for e in errors), errors)

    def test_repository_passes(self):
        self.assertEqual([], self.errors(validate.check_questions))

    def test_missing_question_fails(self):
        self.edit(SKILL, "8. **If so", "8. If so")
        self.assertReports(validate.check_questions, "numbered 1-8")

    def test_out_of_order_fails(self):
        self.edit(SKILL, "3. **What did you do?**", "4. **What did you do?**")
        self.assertReports(validate.check_questions, "numbered 1-8")

    def test_ninth_question_fails(self):
        self.edit(SKILL, "## 3. Honesty rules", "9. **Anything else?** No.\n\n## 3. Honesty rules")
        self.assertReports(validate.check_questions, "numbered 1-8")
