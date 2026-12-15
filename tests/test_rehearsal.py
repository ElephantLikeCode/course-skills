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


def run_json(text, encoding="utf-8"):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "plan.json"
        path.write_text(text, encoding=encoding)
        job = subprocess.run([sys.executable, str(SCRIPT), str(path)],
                             capture_output=True, encoding="utf-8")
        return job.returncode, json.loads(job.stdout) if job.stdout else None


def run(plan):
    return run_json(json.dumps(plan))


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

    def test_conflicting_fields_cannot_create_a_false_pass(self):
        plan = ('{"budget_ms":3000,"required":["A"],"clips":['
                '{"part":"A","take":"R","start_ms":0,"end_ms":2000}]}')
        self.assertEqual(run_json(plan)[0], 0)
        for key, original in (("budget_ms", "1000"), ("required", '["A","B"]'),
                              ("end_ms", "4000")):
            with self.subTest(key=key):
                field = f'"{key}":'
                conflict = plan.replace(field, f"{field}{original},{field}")
                self.assertEqual(run_json(conflict), (2, None))

    def test_utf16_plan_from_windows_editor(self):
        self.plan["clips"][0]["take"] = "第 2 次"
        self.assertEqual(run_json(json.dumps(self.plan, ensure_ascii=False), "utf-16"),
                         run(self.plan))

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

    def test_intentional_replays_count_all_audio(self):
        plan = {
            "budget_ms": 12000, "required": ["part", "repeat", "closing"],
            "clips": [
                {"take": "A", "part": "part", "start_ms": 0, "end_ms": 10000},
                {"take": "A", "part": "repeat", "start_ms": 500, "end_ms": 1500},
                {"take": "A", "part": "closing", "start_ms": 7000, "end_ms": 8000},
            ],
        }
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "clips.json"
            path.write_text(json.dumps(plan), encoding="utf-8")
            args = [sys.executable, str(SCRIPT), str(path)]
            warning = subprocess.run(args, capture_output=True, encoding="utf-8")
            self.assertEqual(warning.returncode, 2)
            self.assertIn("[500, 1500)", warning.stderr)
            self.assertIn("12000 ms", warning.stderr)
            job = subprocess.run([*args, "--count-replays"], capture_output=True,
                                 encoding="utf-8", check=True)
        result = json.loads(job.stdout)
        self.assertTrue(result["fits"])
        self.assertEqual((result["selected_ms"], result["balance_ms"]), (12000, 0))
        self.assertEqual([(i["start_ms"], i["end_ms"]) for i in result["replays"]],
                         [(500, 1500), (7000, 8000)])

    def test_replays_still_require_every_part(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "plan.json"
            path.write_text(json.dumps(self.plan), encoding="utf-8")
            job = subprocess.run([sys.executable, str(SCRIPT), str(path), "--count-replays"],
                                 capture_output=True, encoding="utf-8")
        self.assertEqual(job.returncode, 1)
        report = json.loads(job.stdout)
        self.assertEqual(report["missing"], ["5.limit"])
        self.assertEqual(report["replays"], [])
        self.assertFalse(report["fits"])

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
