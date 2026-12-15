import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import warnings
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "skills/lecture-coverage/scripts/pages.py"
PACKAGE = ROOT / "skills/audit-submission/scripts/inventory.py"


def run_cli(script, *args):
    result = subprocess.run([sys.executable, str(script), *map(str, args)],
                            capture_output=True, encoding="utf-8")
    return result.returncode, json.loads(result.stdout) if result.stdout else None


class LocalTools(unittest.TestCase):
    def test_mapped_page_can_have_open_questions(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "review.json"
            questions = [
                {"source": "Lecture 1", "page": 2, "question": "为什么要加权？"},
                {"source": "Lecture 1", "page": 2, "question": "What if the groups are equal?"},
            ]
            plan = {
                "sources": {"Lecture 1": 2},
                "spans": [{"source": "Lecture 1", "first": 1, "last": 2,
                           "status": "mapped", "note": "Handout §2"}],
                "questions": questions,
            }
            p.write_text(json.dumps(plan, ensure_ascii=False), encoding="utf-8")
            code, result = run_cli(PAGES, "check", p)
            self.assertEqual(code, 1)
            self.assertEqual(result["pages"], 2)
            self.assertEqual(result["counts"], {"mapped": 2, "open": 0, "skip": 0, "gap": 0})
            self.assertEqual(result["unresolved"], [])
            self.assertEqual(result["questions"], questions)

            plan["questions"] = []
            p.write_text(json.dumps(plan), encoding="utf-8")
            self.assertEqual(run_cli(PAGES, "check", p)[0], 0)

    def test_questions_need_a_valid_source_page_and_text(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "review.json"
            row = {"source": "A", "page": 1, "question": "Why?"}
            for questions in (None, row, [None], [dict(row, source="B")],
                              [dict(row, page=0)], [dict(row, page=True)],
                              [dict(row, page=2)], [dict(row, question="  ")]):
                with self.subTest(questions=questions):
                    plan = {"sources": {"A": 1}, "spans": [], "questions": questions}
                    p.write_text(json.dumps(plan), encoding="utf-8")
                    self.assertEqual(run_cli(PAGES, "check", p), (2, None))

    def test_utf16_review_from_windows_editor(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "review.json"
            plan = {"sources": {"第 3 讲": 3}, "spans": []}
            p.write_text(json.dumps(plan, ensure_ascii=False), encoding="utf-16")
            code, report = run_cli(PAGES, "check", p)
            self.assertEqual(code, 1)
            self.assertEqual(report["unresolved"][0]["source"], "第 3 讲")
            self.assertEqual(report["counts"]["gap"], 3)
            self.assertEqual(report["questions"], [])

    def test_review_cannot_hide_unknown_pages(self):
        code, result = run_cli(PAGES, "check", ROOT / "examples/review.json")
        self.assertEqual(code, 1)
        self.assertEqual(result["counts"], {"mapped": 8, "gap": 1, "open": 1, "skip": 1})
        self.assertEqual([(x["first"],x["status"]) for x in result["unresolved"]],
                         [(5,"gap"),(8,"open")])
        self.assertIn("subscript", result["unresolved"][1]["note"])

    def test_page_boundaries_and_overlaps(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "state.json"
            item = {"source":"book","status":"mapped","note":"Handout §3","first":1,"last":3}
            def check(items):
                p.write_text(json.dumps({"sources":{"book":3},"spans":items}),encoding="utf-8")
                return run_cli(PAGES,"check",p)
            self.assertEqual(check([item])[0],0)
            self.assertEqual(check([])[1]["counts"]["gap"],3)
            self.assertEqual(check([item,item])[0],2)
            for edits in [{"first":0},{"last":4},{"first":True},{"status":"done"},
                          {"source":"other"},{"note":"  "},{"first":3,"last":2}]:
                self.assertEqual(check([dict(item,**edits)])[0],2)
            p.write_text('{"sources":{"book":2,"book":3},"spans":[]}',encoding="utf-8")
            self.assertEqual(run_cli(PAGES,"check",p)[0],2)

    def test_counts_stay_separate_for_different_decks(self):
        plan = {
            "sources": {"A": 3, "B": 3},
            "spans": [
                {"source":"B","first":2,"last":2,"status":"skip","note":"agenda"},
                {"source":"A","first":1,"last":2,"status":"mapped","note":"table"},
                {"source":"A","first":3,"last":3,"status":"open","note":"check"},
            ],
            "questions": [{"source":"A","page":2,"question":"Why?"}],
        }
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "pages.json"
            path.write_text(json.dumps(plan), encoding="utf-8")
            code, report = run_cli(PAGES, "check", path)
        self.assertEqual(code, 1)
        self.assertEqual(report["by_source"]["A"], {"mapped": 2, "skip": 0, "open": 1, "gap": 0})
        self.assertEqual(report["by_source"]["B"], {"mapped": 0, "skip": 1, "open": 0, "gap": 2})
        for key, value in report["counts"].items():
            self.assertEqual(value, sum(c[key] for c in report["by_source"].values()))

    def test_extras_only_flagged_for_an_exhaustive_rule(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "exercise.zip"
            with zipfile.ZipFile(path, "w") as z:
                z.writestr("main.txt", "example")
                z.writestr("notes/draft.md", "notes")
            code, normal = run_cli(PACKAGE, path, "--require", "main.txt")
            self.assertEqual(code, 0)
            self.assertNotIn("unexpected", normal)
            code, strict = run_cli(PACKAGE, path, "--require", "main.txt", "--exact")
            self.assertEqual(code, 1)
            self.assertEqual(strict["unexpected"], ["notes/draft.md"])
            self.assertEqual(run_cli(PACKAGE, path, "--exact")[0], 2)
            code, valid = run_cli(PACKAGE, path, "--exact", "--require", "main.txt",
                                  "--require", "notes/draft.md")
            self.assertEqual(code, 0)
            self.assertEqual(valid["unexpected"], [])

    def test_misplaced_file_can_also_be_empty_and_ambiguous(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "exercise.zip"
            with warnings.catch_warnings(), zipfile.ZipFile(path, "w") as z:
                warnings.simplefilter("ignore", UserWarning)
                z.writestr("sub/run.py", "")
                z.writestr("sub/run.py", "content")
                z.writestr("old/RUN.PY", "older")
            code, report = run_cli(PACKAGE, path, "--require", "run.py")
            self.assertEqual(code, 1)
            self.assertEqual(report["missing"], ["run.py"])
            self.assertEqual(report["possible_matches"]["run.py"], ["old/RUN.PY", "sub/run.py"])
            self.assertCountEqual(report["match_issues"]["sub/run.py"], ["empty", "duplicate"])
            self.assertNotIn("old/RUN.PY", report["match_issues"])

    def test_submission_has_a_misplaced_readme(self):
        code, result = run_cli(PACKAGE,ROOT/"examples/submission.zip","--require","README.md",
                               "--require","report.md","--require","rehearsal.json")
        self.assertEqual(code,1)
        self.assertEqual(result["missing"],["README.md"])
        self.assertEqual(result["possible_matches"],{"README.md":["docs/README.md"]})
        self.assertNotIn("files",result)

    def test_empty_duplicate_and_case_only(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "candidate.zip"
            with warnings.catch_warnings(), zipfile.ZipFile(p,"w") as z:
                warnings.simplefilter("ignore",UserWarning)
                for name,data in [("a",""),("b","1"),("b","2"),("c","3")]:
                    z.writestr(name,data)
            code, result = run_cli(PACKAGE,p,"--require","a","--require","b","--require","C")
            self.assertEqual(code,1)
            self.assertEqual(result["empty"],["a"])
            self.assertEqual(result["duplicates"],["b"])
            self.assertEqual(result["possible_matches"]["C"],["c"])
            self.assertEqual(list(Path(d).iterdir()),[p])

    def test_folder_and_invalid_zip(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "Notes.txt"
            p.write_text("A",encoding="utf-8")
            self.assertEqual(run_cli(PACKAGE,d,"--require","Notes.txt")[0],0)
            self.assertEqual(run_cli(PACKAGE,p)[0],2)
            self.assertEqual(run_cli(PACKAGE,d,"--require","../x")[0],2)

    def test_required_paths_cannot_include_a_windows_drive(self):
        with tempfile.TemporaryDirectory() as d:
            for name in ("C:/report.pdf", "D:report.pdf"):
                with self.subTest(name=name):
                    self.assertEqual(run_cli(PACKAGE, d, "--require", name), (2, None))


if __name__ == "__main__":
    unittest.main()
