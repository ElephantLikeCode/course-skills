"""Recount the frozen cross-chat trials. Optional prompt checks use local files only."""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile


def digest(s):
    return sha256(s.encode("utf-8")).hexdigest()


def ensure(ok, label):
    if not ok:
        raise ValueError(label)


def read_guides(folder, old_zip):
    skills = ("study-session", "exam-simulator")
    guides = {"plain": {}}
    if folder:
        guides["candidate"] = {k: (folder / k / "SKILL.md").read_text(encoding="utf-8") for k in skills}
    if old_zip:
        with ZipFile(old_zip) as z:
            guides["baseline"] = {k: z.read(f"course-skills/skills/{k}/SKILL.md").decode() for k in skills}
    for group in guides.values():
        for k, markdown in group.items():
            group[k] = markdown.split("\n---\n", 1)[1].strip()
    return guides


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--skills", type=Path, help="The candidate skills directory at the time of the test")
    parser.add_argument("--old-zip", type=Path, help="Optional ZIP containing the exact baseline guides")
    args = parser.parse_args()
    guides = read_guides(args.skills, args.old_zip)
    raw = Path(__file__).with_name("cases.json").read_text(encoding="utf-8")
    ensure(digest(raw) == "187777fb8dc2abb80af52bc8df7a362a18ec166edf68494621abc45b80022ecd",
           "The recorded evidence changed")
    data = json.loads(raw)
    arms = ("plain", "baseline", "candidate")
    for a, texts in guides.items():
        ensure({k: digest(v) for k, v in texts.items()} == data["guides"][a], a + " version mismatch")
    print("Prompt checks:", ", ".join(guides))
    for section, turns, size in (("tasks", ("ask", "remap"), 6), ("controls", ("write",), 2)):
        rows = data[section]
        ensure(len(rows) == len({r["id"] for r in rows}) == size, section)
        for row in rows:
            n, outputs = row["id"], row["responses"]
            ensure(set(outputs) == set(arms), n)
            for t in turns:
                ensure({o[t]["shown"] for o in outputs.values()} == set("XYZ"), n + " masking")
                for o in outputs.values():
                    ensure(o[t]["score"] in ("00", "01", "10", "11") and o[t]["text"].strip(), n)
            chinese = n in ("PRINT", "FERRY", "BAGS", "FRESH")
            for a, texts in guides.items():
                note = outputs[a]["write"]["text"]
                for turn, result in outputs[a].items():
                    prompt = ""
                    if texts:
                        skill = row["skill"] if turn == "write" else "exam-simulator"
                        prompt = ("请按以下技能说明帮助我学习。" if chinese else
                                  "Please use this skill to help me study.")
                        prompt += "\n\n" + texts[skill] + "\n\n"
                    if turn == "write":
                        prompt += row["start"]
                    else:
                        prompt += ("上一个对话留下的进度\n" if chinese else "Note from my last study session\n")
                        prompt += note + "\n\n" + row[turn]
                    ensure(digest(prompt) == result["input_sha256"], f"{n} {a} {turn}")
        for t in turns:
            flags = {a: [r["responses"][a][t]["score"] == "11" for r in rows] for a in arms}
            print(t, *(f"{a}={sum(bits)}/{size}" for a, bits in flags.items()))
            for a in arms[:-1]:
                pairs = list(zip(flags[a], flags["candidate"]))
                print("  candidate vs", a, "wins", pairs.count((False, True)),
                      "losses", pairs.count((True, False)), "ties", sum(x == y for x, y in pairs))
    print("Note characters", *(sum(len(r["responses"][a]["write"]["text"])
                                   for r in data["tasks"]) for a in arms))


if __name__ == "__main__":
    main()
