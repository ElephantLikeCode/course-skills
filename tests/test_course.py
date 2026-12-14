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


if __name__ == "__main__":
    unittest.main()
