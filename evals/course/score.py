"""Recount saved judgments. Does not invoke or grade a model."""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = ("learn", "notes", "project")
GROUPS = ("A", "B")
EXPECTED = {(g, r) for g in GROUPS for r in (1, 2, 3)}


def read(stem):
    return json.loads((HERE / (stem + ".json")).read_text(encoding="utf-8"))


def load(batches):
    """Validate completeness and rubric references before counting anything."""
    cases = {}
    for name in batches:
        prompts = read(name)
        checks = read(name + "-checks")
        saved = read(name + "-replies")
        if set(prompts) != set(checks) or set(prompts) != set(saved):
            raise ValueError(f"{name}: unmatched task IDs")
        for key, prompt in prompts.items():
            answers = saved[key]["replies"]
            if key in cases or len(answers) != 6 or {
                (a["condition"], a["repeat"]) for a in answers
            } != EXPECTED:
                raise ValueError(f"{key}: missing or duplicate run")
            if not prompt["request"].strip() or not checks[key]:
                raise ValueError(f"{key}: missing task or rubric")
            for row in answers:
                if not row["reply"].strip():
                    raise ValueError(f"{key}: empty reply")
                for grader in ("primary", "second"):
                    missed = row["failed_" + grader]
                    if len(set(missed)) != len(missed) or any(
                        type(i) is not int or not 1 <= i <= len(checks[key]) for i in missed
                    ):
                        raise ValueError(f"{key}: invalid criterion")
            cases[key] = (prompt["skill"], answers)
    return cases


def count(cases, grader="primary", ignore=None):
    skills = defaultdict(Counter)
    wins, stable = Counter(), Counter()
    agreement = total = 0
    rows = {}
    for key, (skill, answers) in cases.items():
        passed = Counter()
        for a in answers:
            missed = set(a["failed_" + grader]) - (ignore or {}).get(key, set())
            passed[a["condition"]] += int(not missed)
            agreement += int(bool(a["failed_primary"]) == bool(a["failed_second"]))
            total += 1
        for g in GROUPS:
            skills[skill][g] += passed[g]
            stable[g] += int(passed[g] == 3)
        skills[skill]["n"] += 3
        wins["tie" if passed["A"] == passed["B"] else max(GROUPS, key=passed.get)] += 1
        rows[key] = passed
    return skills, rows, stable, wins, agreement, total


def report(names, title, grader, verbose):
    cases = load(names)
    skills, rows, stable, wins, agreement, total = count(cases, grader)
    print(f"\n{title}   |   {grader} grader")
    print(f"{'skill':24} {'A':>8} {'B':>8}")
    for skill, s in skills.items():
        print(f"{skill:24} {s['A']:>5}/{s['n']}  {s['B']:>5}/{s['n']}")
    if verbose:
        for k, p in rows.items():
            print(f"{k:24} {p['A']:>5}/3  {p['B']:>5}/3")
    totals = [sum(s[g] for s in skills.values()) for g in GROUPS]
    print("All checks passed:", "  ".join(f"{g} {n}/{total // 2}" for g, n in zip(GROUPS, totals)))
    print("Tasks passing all three times:", *(f"{g} {stable[g]}/{len(cases)}" for g in GROUPS))
    print(f"More passes by prompt: A {wins['A']}, tied {wins['tie']}, B {wins['B']}")
    print(f"Grader agreement on pass/fail: {agreement}/{total}")
    if names == MAIN:
        for label, skip in [("Ignore the debated hint criterion", {"L4": {1}}),
                            ("Exclude four workflow-sensitive prompts", None)]:
            pool = cases if skip else {k: v for k, v in cases.items() if k not in {"L5","L6","L7","N3"}}
            recounted = count(pool, grader, skip)[1]
            print(label + ":", *(f"{g} {sum(p[g] for p in recounted.values())}/{len(pool)*3}"
                                 for g in GROUPS))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grader", choices=["primary", "second"], default="primary")
    parser.add_argument("--by-task", action="store_true")
    args = parser.parse_args()
    report(MAIN, "Main | A: plain, B: routed skill", args.grader, args.by_task)
    report(("hints",), "Pilot | A: old hints, B: first revision", args.grader, args.by_task)
    report(("transfer",), "Retest | A: old hints, B: second revision", args.grader, args.by_task)
    report(("final",), "Final | A: old hints, B: third revision", args.grader, args.by_task)
