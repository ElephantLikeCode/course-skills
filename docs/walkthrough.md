# Four things to try

[English overview](../README.md) · [中文说明](../README.zh-CN.md) · [Six more practice cases](./practice-cases.md)

All examples are synthetic. Open the repository root in an agent that can read local files. Use each named skill if installed, or give the agent the path to its `SKILL.md`. For a quick test without a model, run `python demo.py` or `python demo.py --lang zh`. The script checks the fixtures in exercises 3 and 4, including the presentation timing in the submission. The teaching and indexing examples need an agent.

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

## 4. Check the final submission and rehearsal

[Submission Audit](../skills/audit-submission/SKILL.md) · [Presentation Coach](../skills/presentation-coach/SKILL.md) · [Brief](../examples/brief.md) · [Final ZIP](../examples/submission.zip)

```text
Use $audit-submission and $presentation-coach to review examples/submission.zip
against examples/brief.md. Check the timing in the archive. Keep the opening
and handoff. What needs to change? Leave all files intact.
```

| Requirement | Evidence in the ZIP | What to do |
| --- | --- | --- |
| Three nonempty root files | `report.md` and `rehearsal.json` are at the root. The README is under `docs/`. | Move the README to the root. |
| All four parts | The report claims a complete plan, but no selected clip is assigned to `5.limit`. | Listen to the takes and choose a clip for the limitation. |
| At most 45 seconds | The three chosen intervals total 10 + 30 + 7.5 = 47.5 seconds. | Keep the opening and handoff. Allow at most 27.5 seconds for result and limitation together. |
| Accurate report | The report says the edit fits. | Recheck the final plan, then update the report and rebuild the ZIP. |

```sh
python skills/audit-submission/scripts/inventory.py examples/submission.zip --require README.md --require report.md --require rehearsal.json
python skills/presentation-coach/scripts/timing.py examples/rehearsal.json
```

The standalone [edit plan](../examples/rehearsal.json) is a copy of the one in the ZIP. `demo.py` reads the archived plan. These two individual commands and the ledger check above each exit with code 1 to signal findings. The combined demo prints the findings and exits successfully. Use the recording to verify what was actually said.
