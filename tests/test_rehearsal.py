"""Exercise the timing checker with synthetic edit decisions."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/presentation-coach/scripts/timing.py"
EXAMPLE = ROOT / "examples/rehearsal.json"


def run(plan):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "plan.json"
        path.write_text(json.dumps(plan), encoding="utf-8")
        job = subprocess.run([sys.executable, str(SCRIPT), str(path)],
                             capture_output=True, encoding="utf-8")
        return job.returncode, json.loads(job.stdout) if job.stdout else None


class RehearsalTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def test_missing_caveat_and_already_over_budget(self):
        code, report = run(self.plan)
        self.assertEqual(code, 1)
        self.assertEqual(report["missing"], ["5.limit"])
        self.assertEqual(report["selected_ms"], 47500)
        self.assertEqual(report["balance_ms"], -2500)
        self.assertEqual(report["part_ms"]["5.result"], 30000)
        self.assertFalse(report["fits"])

    def test_incomplete_even_with_time_left(self):
        self.plan["clips"] = []
        code, report = run(self.plan)
        self.assertEqual(code, 1)
        self.assertEqual(report["missing"], self.plan["required"])
        self.assertFalse(report["fits"])

    def test_touching_cuts_and_independent_take_timelines(self):
        self.plan["clips"][1]["end_ms"] = 22000
        self.plan["clips"].insert(2, {"part":"5.limit", "take":"B",
                                      "start_ms":22000, "end_ms":29500})
        code, report = run(self.plan)
        self.assertEqual((code, report["balance_ms"], report["fits"]), (0, 0, True))
        self.plan["budget_ms"] -= 1
        self.assertEqual(run(self.plan)[0], 1)

    def test_ambiguous_selection_or_invalid_measurement(self):
        for change in ({"start_ms": True}, {"end_ms": 0}, {"start_ms": -1},
                       {"start_ms": 0.5}, {"part": "4.intro"}, {"part": "outside"},
                       {"take": "A"}, {"take": ""}):
            with self.subTest(change=change):
                clips = self.plan["clips"].copy()
                clips[1] = dict(clips[1], **change)
                self.assertEqual(run(dict(self.plan, clips=clips)), (2, None))
        self.assertEqual(run(dict(self.plan, clips=self.plan["clips"][::-1])), (2, None))


if __name__ == "__main__":
    unittest.main()
