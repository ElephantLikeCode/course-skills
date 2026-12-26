"""Build the offline picker from an explicit list of synthetic materials and locales."""
import argparse
import json
from pathlib import Path
from string import Formatter
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUTPUT = ROOT / "Course-Skills.html"
EXAMPLES = ROOT / "examples"
LANGS = ("en", "zh", "es", "ja")
PARALLEL = {"practice.md", "lecture.md", "checkpoint.md", "orientation.md"}
SOURCES = {
    "study-session": ["lecture.md", "checkpoint.md"],
    "lecture-translator": ["translation.md"],
    "math-walkthrough": ["orientation.md"],
    "lecture-coverage": ["review.json"],
    "exam-lookup": ["lecture.md", "checkpoint.md"],
    "exam-simulator": ["practice.md"],
    "group-project-review": ["team-handoff.md"],
    "presentation-coach": ["rehearsal.json"],
    "audit-submission": ["brief.md", "submission.zip"],
    "paper-reproduce": ["reproduction/report.md", "reproduction/saved.json", "reproduction/fit.py"],
}


def read(path):
    return path.read_text(encoding="utf-8").strip()


def validate(reference, value, path):
    """Require the same messages and interpolation fields in every language."""
    if isinstance(reference, dict):
        if not isinstance(value, dict) or value.keys() != reference.keys():
            raise ValueError(f"Unmatched translation keys in {path}")
        for key, child in reference.items():
            validate(child, value[key], f"{path}.{key}")
    else:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Missing text in {path}")

        def fields(text):
            return sorted(k for _, k, _, _ in Formatter().parse(text) if k)

        if fields(reference) != fields(value):
            raise ValueError(f"Unmatched placeholders in {path}")


def locales():
    data = {code: json.loads(read(HERE / "locales" / f"{code}.json")) for code in LANGS}
    for code, translation in data.items():
        validate(data["en"], translation, code)
        if set(translation["tasks"]) != set(SOURCES):
            raise ValueError(f"Missing or extra tasks in {code}")
    return data


def case(skill, files, data):
    guide = read(ROOT / "skills" / skill / "SKILL.md").split("\n---\n", 1)[1].strip()
    materials = {}
    for name in files:
        if name == "submission.zip":
            with ZipFile(EXAMPLES / name) as archive:
                for entry in ("report.md", "docs/README.md", "rehearsal.json"):
                    materials["submission.zip / " + entry] = archive.read(entry).decode("utf-8").strip()
        else:
            materials[name] = read(EXAMPLES / name)

    # Explicit inputs only. A learner's working files must never enter a release.
    row = dict(id=skill, guide=guide, materials=materials, options=[])
    for code in LANGS[1:]:
        row[code + "Materials"] = ({name: read(EXAMPLES / code / name) for name in files}
                                   if set(files) <= PARALLEL else {})
    tasks = [data[code]["tasks"][skill] for code in LANGS]
    for field in ("label", "ask", "own", "follow", "help", "outcome"):
        row[field] = [task[field] for task in tasks]
    for key in tasks[0].get("actions", {}):
        actions = [task["actions"][key] for task in tasks]
        row["options"].append(dict(
            id=key, local=key == "save",
            label=[action["label"] for action in actions],
            text=[action.get("text", task["follow"]) for task, action in zip(tasks, actions)]
        ))
    return row


def catalog(data=None):
    data = data or locales()
    return [case(skill, files, data) for skill, files in SOURCES.items()]


def embedded(value):
    # A literal closing script tag in text must never terminate a JSON block.
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def render():
    data = locales()
    items = catalog(data)
    if sorted(SOURCES) != sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")):
        raise ValueError("Every published skill needs one starter")
    strings = {code: {k: v for k, v in locale.items() if k != "tasks"}
               for code, locale in data.items()}
    banner = read(ROOT / "docs/course-skills.svg")
    elephant = banner.split("<!-- Reading elephant -->", 1)[1].rsplit("</g>", 1)[0].strip()
    return (read(HERE / "template.html").replace("<!--MASCOT-->", elephant)
            .replace("<!--LICENSE-->", "<!--\n" + read(ROOT / "LICENSE") + "\n-->")
            .replace("<!--STRINGS-->", embedded(strings))
            .replace("<!--CATALOG-->", embedded(items)) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="detect stale examples without changing files")
    result = render()
    if parser.parse_args().check:
        if OUTPUT.read_text(encoding="utf-8") != result:
            raise SystemExit("Run python tools/starter/build.py to refresh Course-Skills.html")
    else:
        OUTPUT.write_bytes(result.encode("utf-8"))
