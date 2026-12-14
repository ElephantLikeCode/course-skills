---
name: lecture-coverage
description: Map original lecture slides to study notes, locate missing coverage across multiple handouts, and resume a source-grounded review. Use for course revision, slide-to-note audits, or 复习查漏补缺、按课件续讲.
---

# Lecture Coverage

Work in the learner's language. Keep technical terms in the source language alongside translations when that helps lookup.

## Find the right source

- Identify the requested lectures, exam scope and output constraints. Inventory only the selected materials. Treat handouts and old summaries as candidates to check.
- Prefer instructor originals. When there are pre/post copies, use the annotated copy for additions and the clean copy to clarify obscured text. Align by topic or slide title before transferring a citation. Physical PDF pages can shift.
- Cite a short source ID and **1-based PDF page**. Include the printed slide number separately when it differs. Inspect a rendered page for diagrams, equations and handwriting. Mark anything unreadable or unavailable as unresolved.
- Keep instructor claims, your explanations and independent corrections distinct. Do not treat past practice questions as a promise of exam coverage.

## Fit the session

For a single question, locate the relevant slide, answer it, and stop. For a guided review, group complete ideas together. Explain notation, work through one representative calculation when it helps, then pause at the requested boundary. A question the learner did not ask is no evidence of mastery.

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
  ]
}
```

Use one disposition per page. Split a span when the destination or status changes. If part of a page is unresolved, use `open` and name the part. Include both destinations in one note if needed. Reconcile source totals after a revised deck. Report gaps and open items before covered counts. Exit 0 means every declared page is mapped or explicitly skipped, 1 means unfinished, 2 means invalid input. Accounting never proves factual completeness. Keep a short resume pointer to the first uncertainty or next requested topic.
