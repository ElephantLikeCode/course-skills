---
name: lecture-translator
description: Translate or repair translations of lecture slides, course PDFs and assignment instructions, including bilingual and print-ready versions. Use for 翻译课件、作业要求翻译、校对译稿 or 保留原排版. For a study summary or a worked solution alone, skip this skill.
---

# Lecture Translator

Identify the target language, requested range and output from the request. Ask only about missing choices that materially affect the result. For a short passage, translate it directly. For a file, keep the original intact and work on a separate copy. Follow the user's scope. A request to translate an assignment does not authorize solving it or editing student answers.

## Recover the source

1. Start from the instructor's original. Treat a previous translation as a draft to audit. If only that draft is available, offer language editing and identify the missing source needed for a fidelity check.
2. When both versions exist, use **POST** for the taught content and annotations. Consult **PRE** to recover obscured text. Match by title, nearby material and figure labels before borrowing a phrase. Insertions can shift page numbers. Keep later corrections and identify any unresolved conflict.
3. Track the source file and one-based PDF page, plus the printed slide number if different. Inspect the rendered original for handwriting, equations, arrows, footnotes and labels inside figures. Verify OCR against the image. Mark uncertain readings with a locator instead of guessing. If only a transcript is supplied, translate what it contains and say which visual details remain unverified.

## Translate in context

- Reconstruct a sentence across soft line breaks before translating. Check for continuations across slides. Keep separate columns, list items, table cells and diagram labels distinct. For example, “hold the learning / rate constant” gives “保持学习率不变” across the wrap. A slash here marks the line break.
- Use the course's definitions. Keep a short running glossary for repeated terms, with the original at first use when useful for lookup. Check ambiguous words against the surrounding example. Apply a corrected term to every occurrence with the same meaning, including **titles**, legends and captions.
- Preserve notation, signs, indices, variable names, code, commands, filenames, units and numerical values. Check the force of “must”, “may”, “only”, negations and exceptions, especially for submission requirements. Keep requested explanations separate from the translation.
- For unreadable or uneditable embedded labels, supply a keyed translation next to the figure or in a companion list. Explain the exception.

## Fit and verify the output

For **reading or bilingual notes**, follow the requested organization and retain source locators when reflow changes pagination. For **layout-preserving output**, maintain page order, size, text and vector artwork. Use fonts covering the target script and fit within each region. Resolve overflow by rephrasing or adjusting line breaks before reducing font size. Never silently flatten pages to screenshots. If fidelity cannot be preserved, explain the limitation and offer a companion translation.

For every delivery, check headings, body, figure labels, annotations, formulas and exceptions against each source page. Sweep the batch for repeated errors. Report unreviewed pages and unresolved readings by source page.

For typeset files, test a representative dense page before scaling up. Compare the final rendering with the original, including the title page. Check clipping, missing glyphs, label placement, overlapping text, symbols and print legibility. Verify any corrections in a fresh rendering. Never infer translation accuracy from matching geometry.

## Optional PDF check

With PyMuPDF installed, run from this skill directory:

```sh
python scripts/check_pdf.py original.pdf translated.pdf
```

Add `--preserve-layout` only for required one-to-one output. The default reports page sizes, pages without extractable text and large images independently. Strict mode fails on a page count change or a visible dimension difference over 1 PDF point. Unequal counts disable positional checks. With equal counts, verify correspondence yourself since an insertion and a deletion can cancel out.

Exit 0 means no required geometry mismatch, 1 means a mismatch, and 2 means the check could not run. Review the JSON even on success. Scans can have no text on either side, missing font mappings can impair extraction, and a large background image can mimic rasterization. Tiled images, outlined or hidden text, partial omissions and damaged diagrams can escape detection. Inspect the rendered output and its selectable text separately.
