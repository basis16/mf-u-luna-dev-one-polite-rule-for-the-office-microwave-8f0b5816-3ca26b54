"""Tests for the office-microwave rule entry."""

import importlib.util
import os
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = importlib.util.spec_from_file_location("entry_main", os.path.join(HERE, "main.py"))
entry_main = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(entry_main)


class RuleTests(unittest.TestCase):
    def test_gate_length_and_content(self):
        self.assertTrue(1 <= len(entry_main.RULE) <= 160)
        self.assertTrue(entry_main.RULE.strip())
        self.assertIn("microwave", entry_main.RULE)
        self.assertIn("Thank you", entry_main.RULE)
        self.assertIn("covering", entry_main.RULE)

    def test_writes_utf8_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            entry_main.write_entry(path)
            with open(path, encoding="utf-8") as handle:
                written = handle.read()
        self.assertEqual(written, entry_main.RULE + "\n")
        self.assertLessEqual(len(written.strip()), 160)


if __name__ == "__main__":
    unittest.main()
