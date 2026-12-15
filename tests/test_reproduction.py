"""Check the synthetic report against a fresh fit without relying on saved outputs."""

import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest


EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "reproduction"


class ReproductionTests(unittest.TestCase):
    def fresh_fit(self, cache=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copyfile(EXAMPLE / "fit.py", root / "fit.py")
            if cache is not None:
                (root / "saved.json").write_text(json.dumps(cache), encoding="utf-8")
            run = subprocess.run([sys.executable, "-I", "-B", "fit.py"], cwd=root,
                                 capture_output=True, check=True, text=True)
            return json.loads(run.stdout)

    def test_observed_result_differs_from_report(self):
        report = (EXAMPLE / "report.md").read_text(encoding="utf-8")
        self.assertIn("Table 1 · V2", report)
        self.assertIn("| Threshold classifier | 100% | 5 |", report)
        saved = json.loads((EXAMPLE / "saved.json").read_text(encoding="utf-8"))
        self.assertEqual((saved["split"], saved["accuracy"]), ("V1", 1.0))
        self.assertEqual(self.fresh_fit(), {
            "split": "V2", "fit_rows": 6, "threshold": 1,
            "correct": 4, "total": 5, "accuracy": 0.8,
        })

    def test_stale_output_cannot_replace_fitting(self):
        self.assertEqual(self.fresh_fit({"split": "V2", "threshold": 99, "accuracy": 1}),
                         self.fresh_fit())
        fit = runpy.run_path(str(EXAMPLE / "fit.py"))["fit"]
        self.assertEqual(fit([(0, 0), (1, 0), (2, 1)]), 2)
        self.assertEqual(fit([(0, 0), (3, 1)]), 1)  # Three thresholds tie.

    def test_input_overlap_and_label_disagreement(self):
        sample = runpy.run_path(str(EXAMPLE / "fit.py"))
        train = dict(sample["TRAIN"])
        test = dict(sample["V2"])
        self.assertTrue(test.keys() <= train.keys())
        self.assertEqual([x for x in test if train[x] != test[x]], [2])


if __name__ == "__main__":
    unittest.main()
