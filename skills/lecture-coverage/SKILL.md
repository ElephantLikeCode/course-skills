---
name: lecture-coverage
description: Audit which slides are covered across study notes, account for deliberate skips and track unresolved questions by page. For continuing a lesson or answering a concept question use study-session.
---

# Lecture Coverage

Use the requested language or the language of the learner's question. Keep technical terms in the source language alongside translations when that helps lookup.

## Find the right source

- Identify the requested lectures, exam scope and output constraints. Inventory only the selected materials. Treat handouts and old summaries as candidates to check.
- Prefer instructor originals. Use visible classroom corrections. A clean copy may suggest hidden wording, but keep unverified content open when editions differ. Align by topic or slide title before transferring a citation. Physical PDF pages can shift.
- Cite a short source ID and **1-based PDF page**. Include the printed slide number separately when it differs. Inspect a rendered page for diagrams, equations and handwriting. Mark anything unreadable or unavailable as unresolved.
- Keep instructor claims, your explanations and independent corrections distinct. Do not treat past practice questions as a promise of exam coverage.

## Map the evidence

For a handout audit, map each substantive topic to a precise destination such as “quick sheet p2, right column, PCA” or “worked examples §4”. Check the **union** of all permitted handouts. Verify the destination actually explains the topic. A repeated title alone is weak evidence. Record deliberate omissions separately with reasons. A user question can be unresolved even if its page is mapped.

## Check the page accounting

For a multi-page audit use the bundled script from this skill directory. Use absolute paths to the user's inputs. It reads local files and prints JSON. Save progress only to a new or user-designated working file.

```sh
python scripts/pages.py init lecture.pdf
python scripts/pages.py check review.json
```

`init` reads page counts using pypdf or PyMuPDF. If neither is available, supply confirmed counts manually. `check` uses only the standard library. The input is a JSON object like this one.

```json
{
  "sources": {"Lecture 1": 4},
  "spans": [
    {"source":"Lecture 1","first":1,"last":1,"status":"skip","note":"Title page"},
    {"source":"Lecture 1","first":2,"last":3,"status":"mapped","note":"Guide p2 §3 and Workbook p6"},
    {"source":"Lecture 1","first":4,"last":4,"status":"open","note":"Check the handwritten formula"}
  ],
  "questions": [
    {"source":"Lecture 1","page":2,"question":"Why does the denominator change here?"}
  ]
}
```

Use one disposition per page. Split a span when the destination or status changes. Use `open` for unverified coverage. If the page is mapped but the learner still has a doubt, keep `mapped` and record the doubt in the optional top-level `questions` list. Use a one-based page and one entry per question. Report these separately, even when every page is accounted for. Include both destinations in one note if needed. Use `by_source` for per-deck counts. Reconcile totals after a revised deck. For a quick gap check, lead with missing pages and list open questions separately. Include a full tally only when useful. Exit 0 means every declared page is mapped or explicitly skipped with no pending questions. Exit 1 flags unfinished coverage or questions. Exit 2 indicates invalid input. Accounting never proves factual completeness. Keep a short resume pointer to the first uncertainty or next requested topic.
