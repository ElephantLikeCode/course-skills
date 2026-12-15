"""Keep the archived comparisons readable without model calls or a live download."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class SavedEvaluationTests(unittest.TestCase):
    def recount(self, name):
        path = ROOT / "evals" / name / "score.py"
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(path)],
            cwd=ROOT / "tests", capture_output=True, encoding="utf-8",
            timeout=30, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_saved_explanation_languages(self):
        data = json.loads((ROOT / "evals/languages/cases.json").read_text(encoding="utf-8"))
        first = data["first"]
        self.assertEqual(len(first), 30)
        for source, expected in (("en", "zh"), ("zh", "zh"), ("en", "en")):
            rows = [r for r in first.values() if (r["source"], r["expected"]) == (source, expected)]
            self.assertEqual(len(rows), 10)
            self.assertEqual(len({r["skill"] for r in rows}), 10)
            self.assertTrue(all(r["reply"] and r["observed"] == expected for r in rows))

        pairs = data["follow"]
        self.assertEqual(len(pairs), 12)
        for pair in pairs:
            previous = first[pair["first"]]["observed"]
            self.assertEqual(pair["before"]["observed"], previous)
            self.assertEqual(pair["after"]["observed"], pair["expected"])
            self.assertTrue(pair["before"]["reply"] and pair["after"]["reply"])
        self.assertEqual(sum(p["before"]["observed"] != p["expected"] for p in pairs), 4)

    def test_paired_examples(self):
        report = self.recount("paired")
        for filename in ("cases.json", "translation.json", "one-line.json"):
            self.assertIn(filename, report)

    def test_handoffs(self):
        report = self.recount("handoffs")
        self.assertIn("ask plain=3/6 baseline=4/6 candidate=6/6", report)
        self.assertIn("remap plain=0/6 baseline=0/6 candidate=6/6", report)
        self.assertIn("write plain=2/2 baseline=2/2 candidate=2/2", report)

    def test_semester_evidence(self):
        report = self.recount("semester")
        self.assertIn("first (strict) A=15/16 B=12/16 C=16/16", report)
        self.assertIn("short (strict) A=13/16 B=10/16 C=15/16", report)
        self.assertIn("other only PRINT-3", report)
        self.assertIn("reader changed as_written complete 0 /4", report)
        self.assertIn("reader changed stems complete 4 /4", report)
