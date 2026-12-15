"""Recount the saved semester replay. No model calls, credentials or dependencies."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
TRACKS = ("COURIER", "MATRIX", "PRINT", "BATCH")
ARMS = "ABC"
CARRY = "我从上次对话带来的进度\n"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(text):
    return sha256(text.encode("utf-8")).hexdigest()


def load():
    hashes = {}
    for line in (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        value, filename = line.split()
        hashes[filename] = value
    records = []
    for filename in ("study.json", "diagnostics.json"):
        raw = (HERE / filename).read_bytes()
        check(sha256(raw).hexdigest() == hashes[filename], "Digest mismatch in " + filename)
        records.append(json.loads(raw.decode("utf-8")))
    return records


def skill_intro(archive, skill):
    source = archive.read("course-skills/skills/" + skill + "/SKILL.md").decode("utf-8")
    body = source.split("\n---\n", 1)[1].strip()
    return "请按以下技能说明帮助我学习。\n\n" + body + "\n\n"


def validate(study, tests, archive):
    cases = {(c["track"], c["session"]): c for c in study["cases"]}
    expected = {(n, w) for n in TRACKS for w in range(1, 6)}
    check(set(cases) == expected and len(study["cases"]) == 20, "Incomplete sessions")
    for (n, w), c in cases.items():
        name = n + "-" + str(w)
        check(c["id"] == name and sorted(c["outputs"]) == list(ARMS), name)
        check(len(c["student"]) == 3 and len(c["criteria"]) == 3, name)
        parts = ["first", "second"]
        if w > 1:
            parts.append("short")
        if w == 5:
            parts.append("third")
        for part in parts:
            labels = {o[part]["shown"] for o in c["outputs"].values()}
            check(labels == set("XYZ"), name + " invalid presentation labels")
        for arm, out in c["outputs"].items():
            retry = w > 1 and out["first"]["grade"] != "11"
            check(("retry" in out) == retry and ("short" in out) == (w > 1), name)
            for part in ("first", "second", "third", "retry", "short"):
                if part in ("retry", "short") and part not in out:
                    continue
                item = out[part]
                check(item["reply"].strip(), name + " missing response")
                if part != "third" or w == 5:
                    check(item["grade"] in ("00", "01", "10", "11"), name + " invalid grade")
                if w == 5 and part in ("first", "short"):
                    check(0 <= item["covered"] <= 4, name + " invalid coverage")
            if arm == "C" and not archive:
                continue
            intro = "" if arm == "A" else study["brief"] + "\n\n"
            if arm == "C":
                intro = skill_intro(archive, c["skill"])
            check(len(intro) == out["instruction_chars"], name + " instruction length")
            if w > 1:
                prior = cases[n, w - 1]["outputs"][arm]["third"]["reply"]
                intro += CARRY + prior + "\n\n"
                check(digest(intro + c["short"]) == out["short_sha256"], name + " short")
            check(digest(intro + c["student"][0]) == out["input_sha256"], name + " initial")
    for n in TRACKS:
        scoped = tests["scoped"]
        b = cases[n, 4]["outputs"]["B"]["third"]["reply"]
        prompt = scoped["guide"] + "\n\n" + CARRY + b + "\n\n" + cases[n, 5]["student"][0]
        check(digest(prompt) == scoped["tracks"][n]["input_sha256"], n + " audit")
        note = cases[n, 3]["outputs"]["C"]["third"]["reply"]
        reader = tests["readers"]["tracks"][n]
        writer = tests["writers"]["tracks"][n]
        for part in ("same", "changed"):
            for pair in ([writer[arm][part] for arm in ("baseline", "cue")],
                         [reader[part][arm] for arm in ("as_written", "stems")]):
                check({p["label"] for p in pair} == {"X", "Y"}, n + " invalid pair")
                check(all(p["reply"].strip() and p["grade"] in ("00", "01", "10", "11")
                          for p in pair), n + " invalid probe")
            for arm, extra in (("as_written", ""), ("stems", reader["extra"])):
                if archive:
                    intro = skill_intro(archive, "exam-simulator") + CARRY
                    request = tests["readers"]["request_prefix"] + writer[part]
                    key = reader[part][arm]["input_sha256"]
                    check(digest(intro + note + extra + "\n\n" + request) == key, n + " " + part)
        old, new = writer["changed_item"]
        check(writer["same"].replace(old, new) == writer["changed"] and old != new, n + " edit")
    return cases


def passed(reply, relaxed=False):
    return reply["grade"] == "11" or bool(relaxed and reply.get("relax_if"))


def compare(cases, part, relaxed=False):
    rows = [c for c in cases.values() if c["session"] > 1]
    flags = {arm: {c["id"]: passed(c["outputs"][arm][part], relaxed) for c in rows}
             for arm in ARMS}
    caption = part + (" (sensitivity)" if relaxed else " (strict)")
    print("\n" + caption, " ".join(f"{a}={sum(flags[a].values())}/16" for a in ARMS))
    for a in "AB":
        ref, skill = flags[a], flags["C"]
        check(ref.keys() == skill.keys() and len(ref) == 16, "Unpaired IDs")
        wins = [k for k in ref if skill[k] and not ref[k]]
        losses = [k for k in ref if ref[k] and not skill[k]]
        both = sum(ref[k] and skill[k] for k in ref)
        neither = len(ref) - both - len(wins) - len(losses)
        delta = 100 * (len(wins) - len(losses)) / len(ref)
        print(f"  C vs {a} {delta:+.2f} pp, both pass {both}, both miss {neither}, missing 0")
        print("    C only", ", ".join(wins) or "-", "| other only", ", ".join(losses) or "-")


def report(study, tests, cases):
    compare(cases, "first")
    compare(cases, "short")
    compare(cases, "short", relaxed=True)
    for a in ARMS:
        outputs = [c["outputs"][a] for c in cases.values()]
        drills = [cases[n, w]["outputs"][a] for n in TRACKS for w in (3, 4)]
        sheets = [cases[n, 5]["outputs"][a] for n in TRACKS]
        reconciled = [cases[n, 4]["outputs"][a]["second"] for n in TRACKS]
        notes = [c["outputs"][a]["third"]["reply"] for c in cases.values() if c["session"] < 5]
        retries = [o["retry"] for o in outputs if "retry" in o]
        turns = [o[p]["reply"] for o in outputs for p in ("first", "retry", "second", "third") if p in o]
        print("\n" + a, "replies", len(turns), "reminders", len(retries),
              "recovered", sum(map(passed, retries)))
        print("  follow-ups", sum(passed(o["second"]) for o in outputs), "/20",
              "final", sum(passed(o["third"]) for o in sheets), "/4")
        for part in ("first", "short"):
            print(" ", part, "right drill, leaks, original English (of 8)",
                  [sum(o[part][k] for o in drills)
                   for k in ("right_drill", "gave_answer", "original_english")],
                  "audit coverage", sum(o[part]["covered"] for o in sheets), "/16")
        print("  asked for old stems", sum(x["asks_for_source"] for x in reconciled),
              "noted missing", sum(x["mentions_missing_stem"] for x in reconciled))
        print("  characters in notes, all replies, instruction prefixes",
              sum(map(len, notes)), sum(map(len, turns)), sum(o["instruction_chars"] for o in outputs))
        print("  five batches in seconds", round(sum(study["session_seconds_per_four_tracks"][a]), 2))
    print("\nScoped audit", sum(r["covered"] for r in tests["scoped"]["tracks"].values()), "/16")
    for part in ("same", "changed"):
        for a in ("baseline", "cue"):
            checks = [tests["writers"]["tracks"][n][a][part] for n in TRACKS]
            print("  writer", part, a, "matched", sum(x["mapping_supported"] for x in checks),
                  "with retry recommendation", sum(map(passed, checks)), "/4")
        for a in ("as_written", "stems"):
            checks = [tests["readers"]["tracks"][n][part][a] for n in TRACKS]
            print("  reader", part, a, "complete", sum(map(passed, checks)), "/4",
                  "avoided unsupported matches", sum(x["grade"][1] == "1" for x in checks), "/4")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="Also verify skill prompts using the exact study archive")
    parser.add_argument("--show", metavar="TRACK-N", help="Inspect one case, e.g. PRINT-3")
    args = parser.parse_args()
    study, tests = load()
    if args.archive:
        check(sha256(args.archive.read_bytes()).hexdigest() == study["archive_sha256"],
              "Expected the study snapshot identified by archive_sha256 in study.json")
        with ZipFile(args.archive) as archive:
            cases = validate(study, tests, archive)
        print("Checked the archive, main and short inputs, scoped audit and matched reader probes.")
    else:
        cases = validate(study, tests, None)
        print("Checked saved files and non-skill inputs. Use --archive to check the skill prompts.")
    if args.show:
        selected = next((c for c in cases.values() if c["id"] == args.show.upper()), None)
        if not selected:
            parser.error("Choose COURIER, MATRIX, PRINT or BATCH followed by -1 to -5")
        print(json.dumps(selected, indent=2, ensure_ascii=False))
    else:
        report(study, tests, cases)


if __name__ == "__main__":
    main()
