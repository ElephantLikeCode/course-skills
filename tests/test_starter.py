"""Check the downloadable page against live skill files and synthetic examples."""
import json
from pathlib import Path
import subprocess
import sys
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def read_catalog():
    page = (ROOT / "Course-Skills.html").read_text(encoding="utf-8")
    data = page.split('<script type="application/json" id="data">', 1)[1].split("</script>", 1)[0]
    return json.loads(data)


class StarterTests(unittest.TestCase):
    def test_download_matches_sources(self):
        subprocess.run([sys.executable, str(ROOT / "tools/starter/build.py"), "--check"],
                       cwd=ROOT / "tests", check=True)

    def test_each_skill_has_a_usable_bilingual_case(self):
        rows = read_catalog()
        skills = {file.parent.name: file for file in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertCountEqual([item["id"] for item in rows], list(skills))
        for item in rows:
            with self.subTest(skill=item["id"]):
                for key in ("label", "own", "ask", "follow"):
                    en, zh = item[key]
                    self.assertTrue(en.strip() and zh.strip() and en != zh)
                guide = skills[item["id"]].read_text(encoding="utf-8").split("\n---\n", 1)[1]
                self.assertEqual(item["guide"], guide.strip())
                self.assertTrue(item["materials"])
                for name, text in item["materials"].items():
                    self.assertTrue(text.strip())
                    if not name.startswith("submission.zip / "):
                        path = (ROOT / "examples" / name).resolve()
                        self.assertTrue(path.is_relative_to((ROOT / "examples").resolve()))
                        self.assertEqual(text, path.read_text(encoding="utf-8").strip())

    def test_submission_preview_lists_exact_archive(self):
        row = next(x for x in read_catalog() if x["id"] == "audit-submission")
        prefix = "submission.zip / "
        actual = {k[len(prefix):]: v for k, v in row["materials"].items() if k.startswith(prefix)}
        with ZipFile(ROOT / "examples/submission.zip") as archive:
            self.assertCountEqual(list(actual), archive.namelist())
            for name, text in actual.items():
                self.assertEqual(text, archive.read(name).decode("utf-8").strip())


if __name__ == "__main__":
    unittest.main()
