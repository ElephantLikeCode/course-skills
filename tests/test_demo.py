"""Integration tests for the offline walkthrough and its packaged data."""
from pathlib import Path
import subprocess
import sys
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class DemoTests(unittest.TestCase):
    def test_csv_mirrors_are_identical_to_the_submitted_files(self):
        with ZipFile(ROOT / "examples/submission.zip") as z:
            for name in ("A.csv", "B.csv"):
                self.assertEqual(z.read("results/" + name), (ROOT / "examples/predictions" / name).read_bytes())

    def test_end_to_end_findings_in_both_languages(self):
        for language in ("en", "zh"):
            job = subprocess.run([sys.executable, str(ROOT / "demo.py"), "--lang", language],
                                 cwd=ROOT / "tests", capture_output=True, encoding="utf-8")
            self.assertEqual(job.returncode, 0, job.stderr)
            for expected in ("p.5", "p.8", "docs/README.md", "72/80", "68/80", "+5", "−5", "−12", "+8"):
                self.assertIn(expected, job.stdout)
            self.assertIn("排名反转" if language == "zh" else "ranking flips", job.stdout)
            self.assertNotIn("Q001", job.stdout)


if __name__ == "__main__":
    unittest.main()
