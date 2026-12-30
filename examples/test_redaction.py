"""Run with python examples/test_redaction.py after installing marimo."""
import ast
from itertools import product
from pathlib import Path
import unittest

from redaction import app


class Exercise(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.outputs, cls.values = app.run()

    def test_all_combinations(self):
        for bits in product((False, True), repeat=5):
            dates, inbox, case, link, question = bits
            lines, hint = self.values["practice_note"](*bits)
            self.assertEqual(len(lines), sum(bits))
            self.assertEqual(hint.startswith("Ready"), dates and question and not (inbox or case or link))
            self.assertEqual(hint.startswith("Keep"), inbox or case or link)
            if hint.startswith("Ready"):
                self.assertIn("May 4", lines[0])
                self.assertEqual(lines[-1], "Which email preference should I check next?")

    def test_only_fixed_inputs(self):
        code = Path(__file__).with_name("redaction.py").read_text(encoding="utf-8")
        self.assertEqual(code.count("mo.ui.checkbox("), 5)
        self.assertEqual(code.count("mo.ui."), 5)
        self.assertEqual(code.count("https://"), 1)
        self.assertIn("#local-evidence-checklist", code)
        imports = [x for x in ast.walk(ast.parse(code)) if isinstance(x, (ast.Import, ast.ImportFrom))]
        self.assertTrue(all(isinstance(x, ast.Import) and x.names[0].name == "marimo" for x in imports))
        self.assertIn("A and E", Path(__file__).with_name("print-practice.txt").read_text(encoding="utf-8"))

    def test_start_empty(self):
        for field in ["dates", "inbox", "case", "link", "question"]:
            self.assertIs(self.values[field].value, False)
        self.assertGreaterEqual(len(self.outputs), 4)


if __name__ == "__main__":
    unittest.main()
