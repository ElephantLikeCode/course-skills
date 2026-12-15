---
name: audit-submission
description: Check a final ZIP, code, experiment results and report against an assignment brief or rubric. Use for missing evidence, inconsistent claims and pre-submission reviews.
---

# Submission Audit

Give the student a short decision about the exact candidate they are about to submit. Use the requested language or the language of the student's question. Stay in review mode unless they ask for changes. Keep originals intact. Never submit work as part of a review.

## Identify the authoritative versions

Select the supplied brief, later official clarifications, rubric, and the exact final artifact. When the instructions disagree, cite both and state the effect. If a brief is unavailable, limit the conclusion to visible gaps and consistency checks. Treat old drafts, team working folders and local test results as supporting context only. Files outside the submitted package count only if the instructions permit separate uploads.

## Reconcile requirements and evidence

1. Split mandatory clauses into independently verifiable items. Keep optional advice separate. Preserve exact constraints such as file names, directory level, word limits, dataset split, metric definition and whether a team or an individual must provide evidence.
2. For a ZIP or folder, run the local inventory helper from the skill folder. Use the required paths relative to the package root, with forward slashes and no drive letters. Omit the flags when no names are mandated. Never invent a naming rule.

```sh
python scripts/inventory.py submission.zip --require report.pdf --require src/main.py
```

The script reads the ZIP directory or file tree without extraction or execution. It returns counts, missing, empty, duplicated or unverified required paths, and possible nested or case-only matches. Check `match_issues` before recommending a move. A misplaced file can also be empty. Add `--exact` only when the brief forbids other files and the required path list is exhaustive. Otherwise allow extras. Use `--list` for a local inventory. Exit 1 flags a path issue, 2 indicates invalid input. An inventory cannot prove that files are readable, compliant or correct.

3. Inspect the relevant contents directly. For a single blocker give the path, evidence and fix together. Use a checklist or table for a full audit. Combine related findings without dropping a separate requirement. Use **supported**, **missing**, **conflict** or **unverified**. Check cited code, result files and report figures belong to the same version. State explicitly which items were checked only by inspection.
4. Recompute important numbers from the submitted data when possible. Check versions, units, rounding and denominators against the brief. For experiments, confirm the data split and scoring rule. For a timed presentation include all required parts and handoffs. A correct sum can still describe an incomplete submission. When only a summary is available, say what can be checked and what evidence is missing. Keep team deliverables separate from individual evidence.

## Deliver the result

Lead with blockers and cite both sides of every contradiction. Stop after the requested decision and necessary evidence. Distinguish a missing file from a missing explanation. If an expected artifact is in the working tree but absent from the ZIP, name that mismatch. If the evidence is incomplete, qualify the verdict. Do not predict a grade. Avoid exposing personal names, full machine paths or raw samples in a shareable report. After requested fixes, recheck the actual rebuilt package.
