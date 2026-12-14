---
name: audit-submission
description: Reconcile an assignment brief or project rubric with the final ZIP, code, experiment results and report. Use for a student's pre-submission check, missing evidence, inconsistent claims, 作业提交前检查 or 项目交付核对.
---

# Submission Audit

Give the student a short decision about the exact candidate they are about to submit. Respond in the user's language. Stay in review mode unless they ask for changes. Keep originals intact. Never submit work as part of a review.

## Identify the authoritative versions

Select the supplied brief, later official clarifications, rubric, and the exact final artifact. When the instructions disagree, cite both and state the effect. If a brief is unavailable, limit the conclusion to visible gaps and consistency checks. Treat old drafts, team working folders and local test results as supporting context only. Files outside the submitted package count only if the instructions permit separate uploads.

## Reconcile requirements and evidence

1. Split mandatory clauses into independently verifiable items. Keep optional advice separate. Preserve exact constraints such as file names, directory level, word limits, dataset split, metric definition and whether a team or an individual must provide evidence.
2. For a ZIP or folder, run the local inventory helper from the skill folder. Supply the names that the brief explicitly requires as exact relative paths. Omit the flags when no names are mandated. Never invent a naming rule.

```sh
python scripts/inventory.py submission.zip --require report.pdf --require src/main.py
```

The script reads the ZIP directory or file tree without extraction or execution. It returns counts, missing, empty, duplicated or unverified required paths, and possible nested or case-only matches. Add `--list` only for a local inventory. Exit 1 means at least one required path needs attention, 2 means invalid input. An inventory cannot prove that files are readable, compliant or correct.

3. Inspect the relevant contents directly. Record one row per requirement with source location, status, evidence location and the smallest useful fix. Use **supported**, **missing**, **conflict** or **unverified**. Check cited code, result files and report figures belong to the same version. State explicitly which items were checked only by inspection.
4. Check quantitative claims against available outputs. Match split, scoring rule, units, rounding, denominator and sample IDs before declaring improvement. For two single-label prediction CSVs, use `$compare-eval-runs` if available or recompute from unique IDs with consistent reference labels. Compare accuracy on shared answers and count missing cases separately. When only summary numbers exist, distinguish arithmetic consistency from a verified comparison. If data or a run is unavailable, identify the exact evidence needed. Keep team deliverables separate from evidence of individual work.

## Deliver the result

Lead with blockers and cite both sides of every contradiction. Distinguish a missing file from a missing explanation. If an expected artifact is in the working tree but absent from the ZIP, name that mismatch. If the evidence is incomplete, qualify the verdict. Do not predict a grade. Avoid exposing personal names, full machine paths or raw samples in a shareable report. After requested fixes, recheck the actual rebuilt package.
