"""Count verbatim matches in saved replies. No model calls or semantic grading."""

import argparse
import json
from pathlib import Path


def normalize(text):
    return " ".join(text.split())


def read_stem(bank, item):
    rows = [line.strip().strip("|").split("|") for line in bank.splitlines()
            if line.lstrip().startswith("|")]
    matches = [row[-1].strip() for row in rows if row[0].strip() == item]
    if len(matches) != 1 or not matches[0]:
        raise ValueError(f"Expected one non-empty question for {item}")
    return normalize(matches[0])


def compare(stem, trials):
    counts = {"bank": [], "skill": []}
    seen = set()
    for run in trials:
        key = (run["condition"], run["trial"])
        if key[0] not in counts or key in seen or not run["reply"].strip():
            raise ValueError(f"Unknown group, duplicate or empty trial: {key}")
        seen.add(key)
        match = stem in normalize(run["reply"])
        counts[key[0]].append(match)
        print(f"{key[0]:5}  {key[1]}  {'present' if match else 'absent'}")
    if not all(counts.values()):
        raise ValueError("Include both bank and skill trials")
    for name, results in counts.items():
        print(f"{name}: {sum(results)}/{len(results)} contain the exact question")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path, nargs="?",
                        default=Path(__file__).with_name("first-turn.json"))
    args = parser.parse_args()
    data = json.loads(args.results.read_text(encoding="utf-8"))
    bank = Path(__file__).resolve().parents[1] / "examples" / "practice.md"
    question = read_stem(bank.read_text(encoding="utf-8"), data["item"])
    compare(question, data["trials"])
