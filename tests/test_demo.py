"""Integration tests for the offline walkthrough and its packaged data."""
import os
from pathlib import Path
import subprocess
import sys
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class DemoTests(unittest.TestCase):
    def test_standalone_rehearsal_matches_archived_plan(self):
        with ZipFile(ROOT / "examples/submission.zip") as z:
            self.assertCountEqual(z.namelist(), ["docs/README.md", "report.md", "rehearsal.json"])
            self.assertEqual(z.read("rehearsal.json"), (ROOT / "examples/rehearsal.json").read_bytes())

    def test_end_to_end_findings_in_both_languages(self):
        for language in ("en", "zh"):
            job = subprocess.run([sys.executable, str(ROOT / "demo.py"), "--lang", language],
                                 cwd=ROOT / "tests", env={**os.environ, "PATH": ""},
                                 capture_output=True, encoding="utf-8")
            self.assertEqual(job.returncode, 0, job.stderr)
            for expected in ("p.5", "p.8", "p.3", "larger groups", "docs/README.md", "47.5 s / 45 s", "2.5 s", "5.limit"):
                self.assertIn(expected, job.stdout)
            self.assertIn("超时" if language == "zh" else "Over by", job.stdout)


if __name__ == "__main__":
    unittest.main()
