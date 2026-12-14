# Five things to try

[English overview](../README.md) · [中文说明](../README.zh-CN.md) · [Six more practice cases](./practice-cases.md)

All examples are synthetic. Open the repository root in an agent that can read local files. Use each named skill if installed, or give the agent the path to its `SKILL.md`. For a quick test without a model, run `python demo.py` or `python demo.py --lang zh`. The script checks the fixtures shown in exercises 3–5. The teaching and indexing examples need an agent.

## 1. Return to one question

[Study Session](../skills/study-session/SKILL.md) · [Mini lecture](../examples/lecture.md) · [Checkpoint](../examples/checkpoint.md)

```text
Use $study-session with examples/lecture.md and examples/checkpoint.md.
Answer my open question only. Keep the English terms in the Chinese explanation.
Finish with a checkpoint for my next chat.
```

**Check the behavior.** The lesson should stop at §2. Each observation gets equal weight, so the group sizes matter. The overall mean is 74. Seeing the explanation should leave independent practice unassessed. If you ask for a quiz instead, the first turn should give a question without an answer key or a sample answer that gives the solution away.

## 2. Turn the question into something easy to find

[Exam Lookup](../skills/exam-lookup/SKILL.md)

```text
Use $exam-lookup with examples/lecture.md and examples/checkpoint.md.
Make a bilingual quick reference and one worked example for the open question.
Use stable section IDs. I am studying at home and have no fixed print layout.
```

**Check the behavior.** Try to find the calculation using either “combine group averages” or “加权平均数”. The short rule and the worked example should share a stable ID. The original §2 is a source, not a page number in a document that has yet to be printed.

## 3. Check two handouts together

[Lecture Coverage](../skills/lecture-coverage/SKILL.md) · [Example ledger](../examples/review.json)

```text
Use $lecture-coverage on examples/review.json.
Where should I resume? Distinguish missing records from unanswered questions.
```

The ledger is a separate exercise. It covers 11 source pages. Eight have destinations, one is intentionally skipped, Lecture A page 5 has no recorded destination, and page 8 needs a notation check. Without the actual notes you cannot tell if page 5 was omitted or just left out of the ledger.

```sh
python skills/lecture-coverage/scripts/pages.py check examples/review.json
```

## 4. Inspect the exact submission

[Submission Audit](../skills/audit-submission/SKILL.md) · [Brief](../examples/brief.md) · [Final ZIP](../examples/submission.zip)

```text
Use $audit-submission to compare examples/submission.zip with examples/brief.md.
Work from the archive. Cite each blocker. Do not change files or submit anything.
```

| Requirement | Evidence | Verdict |
| --- | --- | --- |
| Root-level report and README | The report is present. The README is at `docs/README.md`. | Move the README to the root. |
| Two predictions | Both CSV files are under `results/`. | Required paths present. |
| Comparable accuracy | The report says both models answered 100 cases. Only 80 rows exist for B. | Recalculate before making a recommendation. |
| Reproduction | The README uses each run's own denominator. | Explain how to align IDs and score the shared cases. |

```sh
python skills/audit-submission/scripts/inventory.py examples/submission.zip --require README.md --require report.md --require results/A.csv --require results/B.csv
```

The CLI checks only the paths. Both this check and the ledger check intentionally exit with code 1 to report findings. The agent inspects the report and brief for meaning.

## 5. Recompute the result

[Compare Evaluation Runs](../skills/compare-eval-runs/SKILL.md) · [Run A](../examples/predictions/A.csv) · [Run B](../examples/predictions/B.csv)

```text
Use $compare-eval-runs on examples/predictions/A.csv and examples/predictions/B.csv.
Check the model claim and give my team a short summary without sample IDs.
```

The standalone prediction files match the two CSVs in the ZIP byte for byte. The demo reads the archived copies. It never runs code from the archive.

| Scoring set | A | B | B minus A |
| --- | ---: | ---: | ---: |
| Each model's answers | 80/100 | 68/80 | +5 percentage points |
| Same 80 answered IDs | 72/80 | 68/80 | −5 percentage points |

B fixes three errors and introduces seven. To tie A on all 100 cases, B needs 12 more correct answers out of the 20 remaining. Anything from 68% to 88% is possible under this exercise's rules. No full-set winner can be established yet.

```sh
node skills/compare-eval-runs/scripts/compare.js examples/predictions/A.csv examples/predictions/B.csv --lang zh
```

For your own work, check reference labels, dataset versions, scoring rules and whether the files include every intended ID. Two runs can omit the same case, so a separate roster may be needed.
