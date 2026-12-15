"""Check the downloadable page against live skill files and synthetic examples."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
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

    def test_installed_skill_names_match_picker(self):
        # The picker builds $name from the catalog ID. A renamed skill must
        # still be callable from both the copied text and the agent shortcut.
        for item in read_catalog():
            name = item["id"]
            with self.subTest(skill=name):
                self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                folder = ROOT / "skills" / name
                guide = (folder / "SKILL.md").read_text(encoding="utf-8")
                header = guide.split("\n---\n", 1)[0]
                names = re.findall(r"^name:[ \t]*(.+)$", header, re.MULTILINE)
                self.assertEqual([n.strip().strip("'\"") for n in names], [name])

                agent = (folder / "agents/openai.yaml").read_text(encoding="utf-8")
                prompts = re.findall(r"^[ \t]+default_prompt:[ \t]*(.+)$", agent, re.MULTILINE)
                self.assertEqual(len(prompts), 1)
                self.assertEqual(re.findall(r"\$([\w-]+)", prompts[0]), [name])

    def test_each_skill_has_a_usable_bilingual_case(self):
        rows = read_catalog()
        skills = {file.parent.name: file for file in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertCountEqual([item["id"] for item in rows], list(skills))
        for item in rows:
            with self.subTest(skill=item["id"]):
                for key in ("label", "own", "ask", "follow"):
                    en, zh = item[key]
                    self.assertTrue(en.strip() and zh.strip() and en != zh)
                if item["options"]:
                    self.assertIn(item["follow"], [o["text"] for o in item["options"] if not o.get("local")])
                    for option in item["options"]:
                        for en, zh in (option["label"], option["text"]):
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

    def test_course_notes_stay_out_of_the_download(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            inputs = {"LICENSE", "docs/course-skills.svg", "tools/starter/build.py",
                      "tools/starter/template.html"}
            for item in read_catalog():
                inputs.update("examples/" + name.split(" / ")[0] for name in item["materials"])
            for name in inputs:
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, root / name)
            for skill in (ROOT / "skills").glob("*/SKILL.md"):
                target = root / skill.relative_to(ROOT)
                target.parent.mkdir(parents=True)
                shutil.copyfile(skill, target)
            for folder in (root, root / "examples"):
                (folder / "study-progress.md").write_text("Private revision notes", encoding="utf-8")
            subprocess.run([sys.executable, str(root / "tools/starter/build.py")],
                           cwd=root, check=True)
            self.assertEqual((root / "Course-Skills.html").read_text(encoding="utf-8"),
                             (ROOT / "Course-Skills.html").read_text(encoding="utf-8"))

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
