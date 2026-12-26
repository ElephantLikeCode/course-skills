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
    def test_study_sheet_instructions_leave_the_example_unsolved(self):
        row = next(r for r in read_catalog() if r["id"] == "exam-lookup")
        # The guide is pasted above the student's material in regular chat.
        # Do not put this example's solution or the classmate's result in it.
        lesson = row["materials"]["lecture.md"]
        groups = re.findall(r"(\d+) observations with an average of (\d+)", lesson)
        self.assertEqual(len(groups), 2, "Update this check if the example changes")
        counts = [(int(n), int(mean)) for n, mean in groups]
        pooled = sum(n * value for n, value in counts) / sum(n for n, _ in counts)
        unweighted = sum(value for _, value in counts) / len(counts)
        self.assertNotEqual(pooled, unweighted)
        for value in (pooled, unweighted):
            pattern = rf"(?<![\d.]){re.escape(format(value, 'g'))}(?!\d)"
            self.assertNotRegex(row["guide"], pattern)
            for request in row["ask"]:
                self.assertNotRegex(request, pattern)

    def test_docs_link_to_the_current_picker(self):
        rows = read_catalog()
        self.assertEqual(rows[0]["id"], "study-session")
        version = re.search(r'· (\d+\.\d+\.\d+)</a>', (ROOT / "Course-Skills.html").read_text(encoding="utf-8"))[1]
        release = (ROOT / f"docs/releases/{version}.md").read_text(encoding="utf-8")
        for index, filename, lang, copy, mode in [
            (0, "README.md", "en", "Copy for AI chat", "No installation"),
            (1, "README.zh-CN.md", "zh", "复制到 AI 对话", "直接使用（免安装）"),
        ]:
            doc = (ROOT / filename).read_text(encoding="utf-8")
            base = "https://skills.100elephants.top/?lang=" + lang + "#"
            self.assertLess(doc.index(base + "study-session"), doc.index("npx skills"))
            for row in rows:
                self.assertIn(f"[{row['label'][index]}]({base}{row['id']})", doc)
            for fragment in (base + "study-session", base + "group-project-review", copy, mode):
                self.assertIn(fragment, doc)
                self.assertIn(fragment, release)

    def test_localized_quickstarts_open_matching_tasks(self):
        rows = read_catalog()
        for index, code in enumerate(("es", "ja"), start=2):
            guide = (ROOT / f"docs/quickstart.{code}.md").read_text(encoding="utf-8")
            for row in rows:
                link = "https://skills.100elephants.top/?lang=" + code + "#" + row["id"]
                self.assertIn(f"[{row['label'][index]}]({link})", guide)
            self.assertIn("https://skills.100elephants.top/install?lang=" + code, guide)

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

    def test_each_skill_has_a_case_in_every_language(self):
        rows = read_catalog()
        skills = {file.parent.name: file for file in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertCountEqual([item["id"] for item in rows], list(skills))
        for item in rows:
            with self.subTest(skill=item["id"]):
                for key in ("label", "own", "ask", "follow", "help", "outcome"):
                    self.assertEqual(len(item[key]), 4)
                    self.assertTrue(all(text.strip() for text in item[key]))
                    self.assertEqual(len(set(item[key])), 4)
                if item["options"]:
                    self.assertIn(item["follow"], [o["text"] for o in item["options"] if not o.get("local")])
                    for option in item["options"]:
                        for texts in (option["label"], option["text"]):
                            self.assertEqual(len(texts), 4)
                            self.assertTrue(all(s.strip() for s in texts))
                            self.assertEqual(len(set(texts)), 4)
                guide = skills[item["id"]].read_text(encoding="utf-8").split("\n---\n", 1)[1]
                self.assertEqual(item["guide"], guide.strip())
                self.assertTrue(item["materials"])
                for name, text in item["materials"].items():
                    self.assertTrue(text.strip())
                    if not name.startswith("submission.zip / "):
                        path = (ROOT / "examples" / name).resolve()
                        self.assertTrue(path.is_relative_to((ROOT / "examples").resolve()))
                        self.assertEqual(text, path.read_text(encoding="utf-8").strip())

    def test_parallel_sources_are_complete_and_match_their_files(self):
        rows = read_catalog()
        for code in ("zh", "es", "ja"):
            key = code + "Materials"
            self.assertCountEqual([row["id"] for row in rows if row[key]],
                                  ["exam-simulator", "study-session", "math-walkthrough", "exam-lookup"])
            for row in rows:
                if not row[key]:
                    continue
                with self.subTest(skill=row["id"], language=code):
                    self.assertEqual(list(row["materials"]), list(row[key]))
                    for name, source in row[key].items():
                        expected = (ROOT / "examples" / code / name).read_text(encoding="utf-8").strip()
                        self.assertEqual(source, expected)
                        self.assertNotEqual(source, row["materials"][name])
                        # Numbers, references and exercise IDs are shared across editions.
                        for pattern in (r"[0-9]+", r"[ASD][0-9]+"):
                            self.assertCountEqual(re.findall(pattern, source),
                                                  re.findall(pattern, row["materials"][name]))

    def test_english_examples_do_not_mix_in_chinese_instructions(self):
        # The regular-chat preview combines the guide, request and sample files.
        # Check those inputs, leaving the translated UI and user edits alone.
        for row in read_catalog():
            with self.subTest(skill=row["id"]):
                inputs = [row["guide"], row["ask"][0], row["own"][0], row["follow"][0]]
                inputs.extend(row["materials"].values())
                inputs.extend(option["text"][0] for option in row["options"])
                text = "\n".join(inputs)
                self.assertNotRegex(text, r"[\u3400-\u9fff]")
                self.assertNotRegex(text, r"(?i)\b(?:in|into) Chinese\b|\bChinese translation\b")

    def test_starters_leave_translation_and_bilingual_output_optional(self):
        for row in read_catalog():
            if row["id"] not in {"exam-lookup", "lecture-translator"}:
                continue
            with self.subTest(skill=row["id"]):
                agent = ROOT / "skills" / row["id"] / "agents" / "openai.yaml"
                shortcut = next(line for line in agent.read_text(encoding="utf-8").splitlines()
                                if line.strip().startswith("default_prompt:"))
                # A target selected in the picker must not compete with an old
                # target in the editable question, sample, or installed shortcut.
                defaults = [shortcut, *row["ask"], *row["own"], *row["materials"].values()]
                self.assertNotRegex("\n".join(defaults), r"(?i)\b(?:Chinese|bilingual)\b|中英|译成中文|翻译成中文")

    def test_course_notes_stay_out_of_the_download(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            inputs = {"LICENSE", "docs/course-skills.svg", "tools/starter/build.py",
                      "tools/starter/template.html"}
            for code in ("en", "zh", "es", "ja"):
                inputs.add(f"tools/starter/locales/{code}.json")
            for item in read_catalog():
                inputs.update("examples/" + name.split(" / ")[0] for name in item["materials"])
                for code in ("zh", "es", "ja"):
                    inputs.update(f"examples/{code}/" + name for name in item[code + "Materials"])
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
