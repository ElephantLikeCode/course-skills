"""Check selected rehearsal clips against an ordered plan using integer milliseconds."""
import argparse
from collections import defaultdict
import json
from pathlib import Path


def label(value):
    return isinstance(value, str) and value and value == value.strip()


def unique_fields(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Duplicate timing field {key!r}.")
        obj[key] = value
    return obj


def check(plan):
    if not isinstance(plan, dict):
        raise ValueError("Expected a plan object.")
    budget = plan.get("budget_ms")
    if type(budget) is not int or budget <= 0:
        raise ValueError("budget_ms must be a positive integer.")
    required = plan.get("required")
    if not isinstance(required, list) or not required or not all(map(label, required)):
        raise ValueError("List the required part IDs in order, without blank or padded IDs.")
    order = {part: n for n, part in enumerate(required)}
    if len(order) != len(required):
        raise ValueError("Give every required part a unique ID.")
    clips = plan.get("clips")
    if not isinstance(clips, list):
        raise ValueError("Provide a clips list, even if empty.")

    durations = {}
    intervals = defaultdict(list)
    previous = -1
    for n, clip in enumerate(clips, 1):
        if not isinstance(clip, dict):
            raise ValueError(f"Clip {n} must be an object.")
        part, take = clip.get("part"), clip.get("take")
        if not label(part) or part not in order or not label(take):
            raise ValueError(f"Clip {n} needs a declared part ID and a recording ID.")
        if order[part] <= previous:
            raise ValueError(f"Clip {n} repeats a part or breaks the required order.")
        previous = order[part]
        start, end = clip.get("start_ms"), clip.get("end_ms")
        if type(start) is not int or type(end) is not int or not 0 <= start < end:
            raise ValueError(f"Clip {n} needs integer times with 0 <= start_ms < end_ms.")
        durations[part] = end - start
        intervals[take].append((start, end))

    for cuts in intervals.values():
        cuts.sort()
        if any(b[0] < a[1] for a, b in zip(cuts, cuts[1:])):
            raise ValueError("Intervals overlap within a recording. Check the cut points.")

    missing = [part for part in required if part not in durations]
    total = sum(durations.values())
    return {
        "part_ms": durations,
        "selected_ms": total,
        "budget_ms": budget,
        "balance_ms": budget - total,
        "missing": missing,
        "fits": not missing and total <= budget,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.plan.read_bytes(), object_pairs_hook=unique_fields))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
    return 0 if result["fits"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
