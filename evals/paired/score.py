"""Recount the stored judgments. No model calls or external packages."""
from collections import Counter
from pathlib import Path
import json


def recount(filename, n, middle):
    rows = json.loads(Path(__file__).with_name(filename).read_text(encoding="utf-8"))
    arms = ("plain", middle, "fixed")
    if len(rows) != n or len({row["id"] for row in rows}) != n:
        raise ValueError(f"{filename} has missing or duplicate tasks")
    print(filename)
    for r in rows:
        if any(not r[k].strip() for k in ("material", "question", "K", "U", "reason")):
            raise ValueError(f"Incomplete task {r['id']}")
        if {r[a]["hidden"] for a in arms} != set("XYZ"):
            raise ValueError(f"Check the presentation order on {r['id']}")
        for arm in arms:
            a = r[arm]
            if a["grade"] not in {"00", "01", "10", "11"} or not a["reply"].strip():
                raise ValueError(f"Incomplete reply {r['id']} {arm}")
    for arm in arms:
        core = sum(r[arm]["grade"][0] == "1" for r in rows)
        both = sum(r[arm]["grade"] == "11" for r in rows)
        chars = sum(len(r[arm]["reply"]) for r in rows)
        print(f"  {arm:<8} core {core}/{n}   both {both}/{n}   reply characters {chars}")
    for baseline in arms[:2]:
        pairs = Counter((r[baseline]["grade"] == "11", r["fixed"]["grade"] == "11") for r in rows)
        ids = [r["id"] for r in rows if (r[baseline]["grade"] == "11") != (r["fixed"]["grade"] == "11")]
        print(f"  fixed vs {baseline}   wins {pairs[False, True]}   losses {pairs[True, False]}   "
              f"ties {n - len(ids)}   changed {', '.join(ids) or '-'}")


if __name__ == "__main__":
    recount("cases.json", 20, "skill")
    recount("translation.json", 6, "before")
    recount("one-line.json", 12, "brief")
