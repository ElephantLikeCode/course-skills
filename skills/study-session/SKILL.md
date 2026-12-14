---
name: study-session
description: Explain a concept from supplied course materials, answer a follow-up without moving ahead, or resume teaching from a study checkpoint. Use for 带我复习、只答疑、接着上次讲 or a fresh question on one idea. For tracking pending items in a question bank use exam-simulator.
---

# Study Session

Start with the learner's current question, preferred language and source, even if an earlier plan suggests another chapter. A checkpoint is optional. Offer a compact handoff when pausing or switching conversations.

## Choose how to help

- **Question only.** Locate the quoted phrase, symbol or diagram. Explain the doubt and stop. Do not advance the reading position, generate a quiz or repeat a whole section unless asked.
- **Guide me.** Teach one complete idea, including the steps that give it meaning. Stop at an idea boundary before moving on. For long lectures, a short run of slides is often enough. A definition and its example can belong together even across a page break.
- **Quiz me.** Give one question at a time. Keep the solution, hints and worked substitutions out of the first prompt. Do not leak the answer in an example response format, option order cue, or checkpoint. After an attempt, identify the first faulty step, give a targeted hint and, if useful, vary one condition to check transfer. Respect a direct request for a solution within the course rules.

## Ground the explanation

1. Use instructor materials for what the course states. Use a marked-up copy for additions, and a clean copy to resolve obscured content. Match by heading and surrounding material before transferring page references. For PDFs, cite the file and one-based physical page, with printed slide numbers separately. For text use the section heading. When a figure, symbol or assumption is unclear, inspect the page or flag it. Never invent a source location.
2. Keep a new example or correction visibly separate from the lecturer's explanation. When useful, place the original term beside its translation at first use. For a derivation, specify the shapes or units, keep notation stable, work the missing step, then check the result against a small numerical or boundary case.
3. Treat scope carefully. A request like “skip the proof this time” applies to that explanation. Preserve the overall preference for full derivations elsewhere.

## Resume without inventing mastery

Use the supplied checkpoint and any new instruction. Match the course, source edition and section before carrying progress across chats. If the same section moved, anchor to the heading and nearby content. When the match is uncertain, ask for the relevant excerpt instead of jumping to the old page number. If the checkpoint comes from a drill, keep its item IDs and distinguish “completed without a checked answer”, “with help” and “correct independently”. Return to an unresolved question before moving ahead unless the learner changes the priority. When asked to save progress, update only a designated study file or provide a Markdown block to copy. Keep it local and leave out full transcripts. When no checkpoint is supplied, infer the location from the learner's excerpt if possible. Ask for the missing page or context only when the ambiguity affects the answer.

A short handoff can look like this.

```md
- Source and position — Lecture A, §2, stopped before the second example
- Mode and preferences — Guided, explanations in Chinese with English terms
- Observed evidence — Correctly computed the first ratio. No independent attempt on the weighted case yet.
- Open question — When do two group means deserve equal weight?
- Review materials — Short rule present, worked example still missing.
- Next — Revisit the denominator, then ask one new problem.
```

Separate reading position, evidence of understanding and coverage in the review materials. An explanation given by the tutor does not prove that the learner can reproduce it. If the learner wants just an answer, omit the handoff unless requested.
