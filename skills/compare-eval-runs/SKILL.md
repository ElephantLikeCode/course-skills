---
name: compare-eval-runs
description: Compare two single-label classification prediction CSVs by ID. Use for model accuracy claims, mismatched test coverage, regressions, and PR summaries. Supports 中英文评测对比、漏测核查和排名反转.
---

# Compare evaluation runs

Keep the baseline as A and the candidate as B. Use the user's language. If only aggregate scores are available, explain which denominators differ and request per-ID predictions before claiming a paired result.

## Run locally

Use Node.js 18.3+ and the bundled script, resolving its path relative to this skill. Use absolute CSV paths when the files are elsewhere.

```sh
node scripts/compare.js A.csv B.csv
node scripts/compare.js A.csv B.csv --lang zh --a "key,gold,prediction,text" --b "sample_id,label,out,input"
```

Each file needs a unique ID, a reference label and a prediction. The script recognizes `id` or `sample_id`, `truth` or `label`, `pred` or `prediction`, and optional `input`. Map custom or ambiguous headers with `--a` and `--b` in that order of fields. Custom names are case-sensitive and cannot include commas. Select input text in both files when available. Explicit three-field mappings skip the input check, so first confirm that IDs identify equivalent samples. Keep the original data intact. Do not drop conflicts or fill missing predictions to force a comparison.

Use comma-separated UTF-8, one header row, up to 50,000 data rows and 8 MiB per file. Labels match exactly after trimming. Missing rows and blank predictions count as missing. Literal strings such as `NA` are predictions.

## State the decision

- Lead with the paired difference in percentage points and the number of paired cases. Flag a reversal if the leader changes. When no cases are paired, say so.
- Treat disagreements in labels or mapped text as blockers. Recommend checking dataset versions and mappings before comparing again.
- Explain if missing outcomes could change the result. Bounds assume the observed union contains all intended IDs. Cases absent from both files are invisible. Bounds do not quantify sampling uncertainty. Apply any explicit benchmark policy for unscored cases separately.
- Use the aggregate Markdown for drafts. Keep raw data, IDs and file paths out of the summary. Mention unverified preprocessing or grading differences when relevant.
